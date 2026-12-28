// HEMY v2.1: the Polar Base Light behind the mount. See BaseLink.h
//
// The pins that the link board can reach (H1) have no serial port of their own in the Teensy MicroMod:
//  - receiving: the crossbar of the chip takes pin 2 to Serial7, a real serial port with its FIFO. The own pins of Serial7
//    (28 and 29) go nowhere on the HEMY main board. An answer of the base fits into the buffer, whatever OnStepX is doing
//  - sending: pin 33 is moved by FlexIO1, with the library FlexIO_t4 that comes with the Teensy boards
// Nothing here waits, and the interrupts of both have a lower priority than the timers of the motors (0).

#include "BaseLink.h"

#if HEMY_BASE_LINK == ON

// Config.h chooses the pins of the home sensors for this board. A sensor on a wire of the link would never change
#if AXIS1_SENSE_HOME_PIN == BASE_LINK_RX_PIN || AXIS1_SENSE_HOME_PIN == BASE_LINK_TX_PIN || AXIS2_SENSE_HOME_PIN == BASE_LINK_RX_PIN || AXIS2_SENSE_HOME_PIN == BASE_LINK_TX_PIN
  #error "Configuration (Config.h): a home sensor is on a pin of the link to the Polar Base Light. Leave the pins as HEMY_V21 sets them."
#endif

#include <FlexSerial.h>
#include "../../lib/tasks/OnTask.h"

#define fromBase Serial7
static FlexSerial toBase(-1, BASE_LINK_TX_PIN);
static uint8_t receiveMemory[512];

void baseLinkPoll() { baseLink.poll(); }

void BaseLink::init() {
  VF("MSG: Plugins, starting: baseLink... ");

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

  // The line was low until now: two empty lines give the base an idle line to start from. It does not answer them
  toBase.begin(BASE_LINK_BAUD);
  toBase.write((const uint8_t *)"\n\n", 2);

  // lowest priority, with the system services: the mount always comes first
  if (tasks.add(2, 0, true, 7, baseLinkPoll, "BasLink")) { VLF("success"); } else { VLF("FAILED!"); }
}

void BaseLink::poll() {
  uint8_t bytes[64];

  // Nobody has the port open: what the base says then is thrown away, it must not come out as an old answer later.
  // Some programs open a port without this signal: a computer that speaks is there, too
  bool open = SerialUSB1.dtr();
  if (open != dtr) { dtr = open; listening = open; }

  // computer to base: only as much as there is room for, the rest waits in the USB port
  int count = min(min(SerialUSB1.available(), toBase.availableForWrite()), (int)sizeof(bytes));
  if (count > 0) {
    listening = true;
    count = SerialUSB1.readBytes((char *)bytes, count);
    toBase.write(bytes, count);
  }

  // base to computer. A base that is switched off or on pulls the line down for a moment, and this reads as a zero:
  // the protocol of the base is text, it has none
  count = min(fromBase.available(), (int)sizeof(bytes));
  int length = 0;
  while (count-- > 0) {
    uint8_t c = fromBase.read();
    if (c != 0) bytes[length++] = c;
  }
  // a computer that does not read would hold up the write by 0.12 s: throw the bytes away instead
  if (length > 0 && listening && SerialUSB1.availableForWrite() >= length) SerialUSB1.write(bytes, length);
}

BaseLink baseLink;

#endif
