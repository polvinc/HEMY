// HEMY v2.1: the Polar Base behind the mount. See BaseLink.h
//
// ERB V2.0: UART1 of the RP2040, a real serial port on both pins.
// HEMY main board: the pins that the link board can reach (H1) have no serial port of their own in the Teensy MicroMod:
//  - receiving: the crossbar of the chip takes pin 2 to Serial7, a real serial port with its FIFO. The own pins of Serial7
//    (28 and 29) go nowhere on the HEMY main board. An answer of the base fits into the buffer, whatever OnStepX is doing
//  - sending: pin 33 is moved by FlexIO1, with the library FlexIO_t4 that comes with the Teensy boards
// Nothing here waits, and the interrupts of both have a lower priority than the timers of the motors (0).

#include "BaseLink.h"

#if HEMY_BASE_LINK == ON

// Config.h chooses the pins of the home sensors for this board. A sensor on a wire of the link would never change
#if AXIS1_SENSE_HOME_PIN == BASE_LINK_RX_PIN || AXIS1_SENSE_HOME_PIN == BASE_LINK_TX_PIN || AXIS2_SENSE_HOME_PIN == BASE_LINK_RX_PIN || AXIS2_SENSE_HOME_PIN == BASE_LINK_TX_PIN
  #error "Configuration (Config.h): a home sensor is on a pin of the link to the Polar Base. Leave the pins as HEMY_V21 sets them."
#endif

#include "../../lib/tasks/OnTask.h"
#include "../../telescope/mount/Mount.h"
#include "../../telescope/mount/goto/Goto.h"
#include "../../telescope/mount/guide/Guide.h"

#if HEMY_ERB == ON && defined(ARDUINO_ARCH_RP2040)
  #include <Adafruit_TinyUSB.h>
  extern Adafruit_USBD_CDC hemyBasePort;     // src/HemyErb.cpp
  #define computer hemyBasePort
  #define fromBase Serial2
  // The serial port of this core has no memory for what it sends, it would wait for each byte: keep them here
  class Queue {
    public:
      int availableForWrite() { return (int)sizeof(bytes) - 1 - count(); }
      void write(const uint8_t *data, int n) { while (n-- > 0 && availableForWrite() > 0) { bytes[in] = *data++; in = (in + 1) % sizeof(bytes); } pump(); }
      void pump() { while (out != in && Serial2.availableForWrite() > 0) { Serial2.write(bytes[out]); out = (out + 1) % sizeof(bytes); } }
    private:
      int count() { return (in + (int)sizeof(bytes) - out) % (int)sizeof(bytes); }
      uint8_t bytes[256];
      int in = 0, out = 0;
  };
  static Queue toBase;
#else
  #include <FlexSerial.h>
  #define computer SerialUSB1
  #define fromBase Serial7
  static FlexSerial toBase(-1, BASE_LINK_TX_PIN);
  static uint8_t receiveMemory[512];
#endif

void baseLinkPoll() { baseLink.poll(); }

void BaseLink::init() {
  VF("MSG: Plugins, starting: baseLink... ");

  #if HEMY_ERB == ON && defined(ARDUINO_ARCH_RP2040)
    Serial2.setTX(BASE_LINK_TX_PIN);
    Serial2.setRX(BASE_LINK_RX_PIN);
    Serial2.setFIFOSize(1024);
    Serial2.begin(BASE_LINK_BAUD);
    gpio_pull_up(BASE_LINK_RX_PIN);          // no base, or a base without power: the line stays at rest
  #else
    fromBase.begin(BASE_LINK_BAUD);
    fromBase.addMemoryForRead(receiveMemory, sizeof(receiveMemory));
    #ifdef LPUART7_CTRL
      // the input may only be changed while the serial port is off
      uint32_t control = LPUART7_CTRL;
      LPUART7_CTRL = 0;
      fromBase.setRX(BASE_LINK_RX_PIN);
      LPUART7_CTRL = control;
    #else
      fromBase.setRX(BASE_LINK_RX_PIN);
    #endif
    toBase.begin(BASE_LINK_BAUD);
  #endif

  // The line was low until now: two empty lines give the base an idle line to start from. It does not answer them
  toBase.write((const uint8_t *)"\n\n", 2);

  // lowest priority, with the system services: the mount always comes first
  if (tasks.add(2, 0, true, 7, baseLinkPoll, "BasLink")) { VLF("success"); } else { VLF("FAILED!"); }
}

void BaseLink::poll() {
  uint8_t bytes[64];

  #if HEMY_ERB == ON && defined(ARDUINO_ARCH_RP2040)
    toBase.pump();
  #endif

  beat();

  // Nobody has the port open: what the base says then is thrown away, it must not come out as an old answer later.
  // Some programs open a port without this signal: a computer that speaks is there, too
  bool open = computer.dtr();
  if (open != dtr) { dtr = open; listening = open; }
  if (listening && !open && millis() - spoken > 10000) listening = false;      // it went away without a word

  // computer to base: only as much as there is room for, the rest waits in the USB port
  int count = min(min((int)computer.available(), (int)toBase.availableForWrite()), (int)sizeof(bytes));
  if (count > 0) {
    listening = true;
    spoken = millis();
    own = false;
    count = computer.readBytes((char *)bytes, count);
    toBase.write(bytes, count);
  }

  // base to computer. A base that is switched off or on pulls the line down for a moment, and this reads as a zero:
  // the protocol of the base is text, it has none
  count = min((int)fromBase.available(), (int)sizeof(bytes));
  int length = 0;
  while (count-- > 0) {
    uint8_t c = fromBase.read();
    if (c != 0) { bytes[length++] = c; hear(c); }
  }
  // a computer that does not read would hold up the write by 0.12 s: throw the bytes away instead
  #if HEMY_ERB == ON && defined(ARDUINO_ARCH_RP2040)
    if (length > 0 && listening && !own) hemyUsbWrite(1, bytes, length);
  #else
    if (length > 0 && listening && !own && (int)computer.availableForWrite() >= length) computer.write(bytes, length);
  #endif

  // for the web page. Never while the computer has the base: it would get answers to questions that it did not ask
  if (page && millis() - pageSeen > BASE_PAGE_TIME) page = false;
  if (page && !listening && millis() - asked > 1000) { if (say("?\n$BASE?")) asked = millis(); }
}

// The mount and the base share one fuse: the base must not move while the mount does. Guiding pulses are no such move
void BaseLink::beat() {
  bool moves = mount.isSlewing() || goTo.state != GS_NONE || guide.state >= GU_HOME_GUIDE;
  if ((moves == beatMoves && millis() - beatTime < BASE_BEAT_TIME) || (int)toBase.availableForWrite() < 1) return;
  beatTime = millis();
  beatMoves = moves;
  uint8_t sign = moves ? 2 : 1;
  toBase.write(&sign, 1);
}

// the lines of the base are also kept for the web page
void BaseLink::hear(uint8_t c) {
  if (c == '\n') { line[lineLength] = 0; lineDone(); lineLength = 0; return; }
  if (c < 32 || c > 126) return;
  if (c == '#') c = ' ';                            // the end of an answer of the mount
  if (lineLength < BASE_LINE_SIZE - 1) line[lineLength++] = c;
}

void BaseLink::lineDone() {
  if (lineLength == 0) return;
  heard = millis();
  everHeard = true;
  if (strncmp(line, "<BASE|", 6) == 0) strcpy(state, line); else
  if (line[0] == '<') {
    // an "ok" follows this line. It must not hide the answer to an order
    if (strstr(line, "|MPos:") != NULL) { strncpy(place, line, BASE_PART_SIZE); place[BASE_PART_SIZE] = 0; placeOk = true; return; }
  } else
  if (line[0] == 'o' || line[0] == 'e') {           // ok, error, error: ...
    if (!placeOk) { strncpy(answer, line, sizeof(answer) - 1); answer[sizeof(answer) - 1] = 0; }
  }
  placeOk = false;
}

// one line to the base, whole or not at all
bool BaseLink::say(const char *text) {
  int length = strlen(text);
  if ((int)toBase.availableForWrite() < length + 1) return false;
  toBase.write((const uint8_t *)text, length);
  toBase.write((const uint8_t *)"\n", 1);
  own = !listening;                                 // the answer is not for the computer
  return true;
}

bool BaseLink::command(char *reply, char *command, char *parameter, bool *supressFrame, bool *numericReply, CommandError *commandError) {
  UNUSED(supressFrame);
  if (command[0] != 'X' || command[1] != 'B') return false;

  switch (parameter[0]) {
    case 'S': {
      page = true;
      pageSeen = millis();
      unsigned long age = (millis() - heard)/100;
      if (age > 9999) age = 9999;
      sprintf(reply, "%d,%d,%d,", everHeard ? (int)age : -1, listening ? 1 : 0, (int)strlen(state));
      strcat(reply, answer);
      *numericReply = false;
      return true;
    }
    case 'R': {
      int at = atoi(&parameter[1])*BASE_PART_SIZE;
      if (at >= 0 && at < (int)strlen(state)) { strncpy(reply, &state[at], BASE_PART_SIZE); reply[BASE_PART_SIZE] = 0; }
      *numericReply = false;
      return true;
    }
    case 'P':
      strcpy(reply, place);
      *numericReply = false;
      return true;
    case 'T':
      if (parameter[1] == 0 || (listening && strcmp(&parameter[1], "!") != 0)) { *commandError = CE_0; return true; }
      strcpy(answer, "");
      // STOP is only read at the beginning of a line: end first the one that a computer may have left unfinished
      if (!say(strcmp(&parameter[1], "!") == 0 ? "\n!" : &parameter[1])) *commandError = CE_0;
      return true;
    default: *commandError = CE_CMD_UNKNOWN; return true;
  }
}

BaseLink baseLink;

#endif
