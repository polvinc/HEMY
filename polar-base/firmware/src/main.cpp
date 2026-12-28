/**
 * HEMY Polar Base. Fork of the OAPA reference firmware 1.3.7 by Michele Bergo (MIT, see
 * LICENSE-OAPA). Places changed for HEMY are marked "HEMY:"; the new parts are in src/hemy.
 * The text below is the original one.
 *
 * OAPA reference firmware - FYSETC E4 (ESP32 + dual TMC2209), or any ESP32
 * with plain STEP/DIR drivers (see DRIVER_TMC2209 below)
 *
 * Implements the OAPA wire protocol for the NINA Three Point Polar Alignment
 * plugin. Protocol home and documentation:
 *   https://github.com/michelebergo/oapa-firmware
 *
 * Wire discipline (fixed by the plugin, do not change):
 *   - "?"  -> exactly two lines: status frame, then "ok"
 *   - any other non-empty command -> exactly one reply line
 *   - empty input -> no reply
 *   - commands are newline-terminated text at 115200 baud
 *
 * 1.2.1: the F feed value in $J= jogs now sets the max speed for that move
 * (clamped, steps/s; absent -> default 2000), and "!" decelerates both axes
 * to a stop.
 *
 * Status frame format (verbatim):
 *   <Status|MPos:x.xx,y.yy,0.00|V:FW_VERSION|>
 * where Status is Idle, Run or Home. The plugin polls "?" every ~300 ms and
 * detects motion completion by watching MPos converge - positions reported
 * here must always be the stepper's real position, never a cached value.
 *
 * Axis convention: X = azimuth, Y = altitude (as the N.I.N.A. plugin uses them). Endstops are optional per
 * axis (see the endstop section): an axis with one homes against it on $H,
 * an axis without one zeroes in place. The board measures its own steps per
 * arcminute and backlash (calibration) and runs the alignment itself on the
 * polar error it is given (by N.I.N.A.'s TPPA plugin or by ASIAIR).
 *
 * 1.3.0: the board runs the alignment. Error sources: N.I.N.A. over USB or
 * WiFi (TCP 2323, bridge commands $E= $F= $A= $B= $T= $M= $C= $K? $L?) and
 * ASIAIR's polar alignment; automatic calibration of factors and backlash;
 * phone web page; firmware update over WiFi. The 1.2.3 protocol region
 * (src/oapa_protocol.inc) is unchanged, STEP/DIR driver builds included.
 */

#include <Arduino.h>
#include <AccelStepper.h>
#include <WiFi.h>
#include <lwip/sockets.h>

// Driver family. 1 (default) = TMC2209 in UART mode as on the FYSETC E4: run
// current, hold current and microsteps are set by the host over the serial
// link. 0 = plain STEP/DIR drivers (A4988, DRV8825, LV8729 and the like): the
// TMCStepper library is not needed, current comes from the Vref trimmer and
// microsteps from the MS jumpers on the driver, and the C/H/S commands are
// still acknowledged with "ok" but have no effect. Motion is identical: it
// goes through STEP/DIR pulses either way.
#ifndef DRIVER_TMC2209
#define DRIVER_TMC2209 1
#endif

#if DRIVER_TMC2209
#include <TMCStepper.h>
#endif

// Which build this is, reported in /api/status so the page offers the matching update
// image from the installer site. The names are the PlatformIO envs.
// HEMY: a name of our own, so that a page never offers the public firmware as an update.
// Its own names: the board refuses the file of another base (the old large Polar Base).
#define HEMY_BASE_NAME "HEMY polar base light"
#define FW_IMAGE "hemy_light_e4_v"
#if HEMY_LINK
#define FW_LINK "_link"  // a base behind the mount refuses an update that would cut it off
#else
#define FW_LINK ""
#endif
#if HEMY_E4_BOARD == 10
#define FW_BOARD FW_IMAGE "10" FW_LINK
#else
#define FW_BOARD FW_IMAGE "13" FW_LINK
#endif

// Reported in the status frame (V: field). Must stay purely numeric: the
// plugin's status regex rejects any suffix.
#define FW_VERSION "2.4.0"

// Verbatim 1.2.3 protocol region - guarded by tools/check_verbatim.py.
// HEMY: it stays as its author wrote it. Its "AccelStepper" is our guarded axis, and its motor
// driver class is ours too, so every move and every current goes through src/hemy.
#include "hemy/e4_board.h"
#include "hemy/base_service.h"
#define AccelStepper hemy::BaseAxis
#define TMC2209Stepper hemy::BoardDriver
#include "oapa_protocol.inc"
#undef AccelStepper
#undef TMC2209Stepper
#include "nina_bridge.h"

#include "web_bridge.h"
#include "web_dispatch.inc"
#include "status_json.h"
#include "shared_state.h"
#include "net.h"
#include "web_server.h"
#include "loop_service.h"
#include "device_config.h"
#include "device_state.h"
#include "asiair_client.h"

// ---------------------------------------------------------------------------
// 1.3.0 web side, serviced from loop() on core 1
// ---------------------------------------------------------------------------

bool anySerialByte = false;       // N.I.N.A. (or a terminal) has spoken since boot
unsigned long lastSerialMs = 0;   // millis() of the last received serial byte
unsigned long lastServiceMs = 0;
unsigned long lastPublishMs = 0;
const unsigned long PUBLISH_EVERY_MS = 20;
unsigned long lastLoopTickMs = 0;
bool appliedInvert[2] = {false, false};

// The saved motor direction reaches an axis only while it stands still: flipping DIR
// mid-move would turn the motor back on the spot.
void applyMotorDirection() {
  Axis *axes[2] = {&xAxis, &yAxis};
  for (int i = 0; i < 2; ++i) {
    // HEMY: the two shafts turn opposite ways for "+"
    bool wanted = device::motorInverted(i == 0 ? 'X' : 'Y') != (i == 0 ? hemy::kReversedX : hemy::kReversedY);
    if (wanted == appliedInvert[i] || axes[i]->stepper.isRunning()) continue;
    axes[i]->stepper.setPinsInverted(wanted, false, false);
    appliedInvert[i] = wanted;
  }
}
const unsigned long LOOP_TICK_MS = 50;
bool lastNinaActive = false;

// At most once per millisecond, so the step loop stays as tight as in 1.2.2.
void serviceWebSide() {
  unsigned long now = millis();
  if (now == lastServiceMs) return;
  lastServiceMs = now;

  if (shared::takeStopRequest()) runWebCommand("!");

  char cmd[web::kCommandLen];
  if (shared::popCommand(cmd)) {
    String reply;
    if (base::command(cmd, false, reply)) {
      // HEMY: "I am in the middle" and the settings come from the page also while a PC is connected.
      if (!reply.startsWith("ok")) device::logEvent("refused", "%s", reply.c_str());
    } else if (!web::ninaActive(anySerialByte, now, lastSerialMs)) {
      // Re-checked here: N.I.N.A. may have taken over after the page queued it.
      base::beginCommand();
      runWebCommand(cmd);
      base::endCommand();
    }
  }

  bool nina = web::ninaActive(anySerialByte, now, lastSerialMs);
  if (nina != lastNinaActive) {
    lastNinaActive = nina;
    device::logEvent("pc", nina ? "A PC is controlling OAPA" : "The PC released OAPA");
  }

  if (now - lastLoopTickMs >= LOOP_TICK_MS) {
    lastLoopTickMs = now;
    applyMotorDirection();
    const char *loopCommand = loopservice::tick(now, web::ninaActive(anySerialByte, now, lastSerialMs),
                                                xAxis.stepper.currentPosition(), yAxis.stepper.currentPosition(),
                                                xAxis.stepper.isRunning(), yAxis.stepper.isRunning());
    if (loopCommand) {
      base::beginCommand();
      runWebCommand(loopCommand);
      if (const char *why = base::endCommand()) loopservice::motionRefused(why);  // HEMY: soft limit or unknown position
      else if (uint32_t silence = loopservice::pcSilenceMs()) base::hostAskedMove(silence);
    }
  }

  if (now - lastPublishMs >= PUBLISH_EVERY_MS) {
    lastPublishMs = now;
    StatusSnapshot s;
    s.x = xAxis.stepper.currentPosition();
    s.y = yAxis.stepper.currentPosition();
    s.running = xAxis.stepper.isRunning() || yAxis.stepper.isRunning();
    s.homing = homingInProgress;
    s.ninaActive = web::ninaActive(anySerialByte, now, lastSerialMs);
    shared::publish(s);
    devset::DriverConfig activeX, activeY;
    activeX.runMa = xAxis.runCurrent_mA;
    activeX.holdPct = static_cast<int>(lround(xAxis.holdMultiplier * 100));
    activeX.microsteps = xAxis.microsteps;
    activeY.runMa = yAxis.runCurrent_mA;
    activeY.holdPct = static_cast<int>(lround(yAxis.holdMultiplier * 100));
    activeY.microsteps = yAxis.microsteps;
    device::publishActiveDrivers(activeX, activeY);
  }
}

bool lineRefused = false;    // HEMY: the last line was no order at all
bool hostMoveAsked = false;  // HEMY: a PC has asked for a move: it must stay there until the end

// Serial lines from N.I.N.A.: the bridge commands first (nina_bridge.h), then
// the 1.2.2 dispatcher, untouched. A jog or STOP from N.I.N.A. ends a run that
// N.I.N.A. is feeding: the user took the axes back.
String dispatchSerialLine(String line, bool fromUsb) {
  line.trim();
  lineRefused = false;
  // HEMY: the commands of this base, then the motor settings that a host pushes: they are not applied.
  String baseReply;
  if (base::command(line.c_str(), fromUsb, baseReply)) {
    applyMotorDirection();
    return baseReply;
  }
  if (const char *reply = hemy::hostDriverReply(line.c_str())) return reply;
  if (line.startsWith("$H")) return "error: use $BASE=middle";
  ninabridge::Command command = ninabridge::parse(line.c_str());
  switch (command.kind) {
    case ninabridge::Kind::None:
      break;
    case ninabridge::Kind::Reading:
      loopservice::ninaReading(command.a, command.b, millis());
      return "ok";
    case ninabridge::Kind::Factors:
      loopservice::ninaFactors(command.a, command.b);
      return "ok";
    case ninabridge::Kind::CalibrateStart:
      loopservice::ninaCalibrateStart(millis());
      return "ok";
    case ninabridge::Kind::CalibrateOnly:
      loopservice::ninaCalibrateStart(millis(), false);
      return "ok";
    case ninabridge::Kind::CalibrateStop:
      loopservice::ninaCalibrateStop();
      return "ok";
    case ninabridge::Kind::CalibrationQuery: {
      char status[400];
      loopservice::ninaCalibrationStatus(status, sizeof status);
      return String(status);
    }
    case ninabridge::Kind::Tolerance:
      loopservice::ninaTolerance(command.a);
      return "ok";
    case ninabridge::Kind::MoveCap:
      loopservice::ninaMoveCap(command.a);
      return "ok";
    case ninabridge::Kind::Backlash:
      loopservice::ninaBacklash(command.axis, command.mode, command.a, command.b);
      return "ok";
    case ninabridge::Kind::Start:
      loopservice::ninaStart();
      return "ok";
    case ninabridge::Kind::Stop:
      loopservice::ninaStop();
      return "ok";
    case ninabridge::Kind::StatusQuery: {
      char status[400];
      loopservice::ninaStatus(status, sizeof status);
      return String(status);
    }
    case ninabridge::Kind::ProtocolQuery: {
      char line[32];
      ninabridge::formatProtocol(line, sizeof line);
      return String(line);
    }
    case ninabridge::Kind::RelativeMove: {
      const char *refused = loopservice::ninaRelativeMove(command.a, command.b, millis());
      if (refused != nullptr) device::logEvent("move", "relative move refused: %s", refused);
      else hostMoveAsked = true;
      return refused == nullptr ? "ok" : "error";
    }
    case ninabridge::Kind::RelativeQuery: {
      char line[200];
      loopservice::ninaRelativeStatus(line, sizeof line);
      return String(line);
    }
    case ninabridge::Kind::IdentityQuery: {
      char line[96];
      ninabridge::formatIdentity(WiFi.macAddress().c_str(), FW_BOARD, FW_VERSION, line, sizeof line);
      return String(line);
    }
    case ninabridge::Kind::MoveCapQuery: {
      char line[48];
      ninabridge::formatMoveCapLimit(device::loopConfig().userCapArcmin, line, sizeof line);
      return String(line);
    }
    case ninabridge::Kind::EventQuery: {
      EventLog::Item item;
      uint32_t lastSeq = 0;
      bool found = device::readEvents(command.seq, &item, 1, lastSeq) == 1;
      char line[200];
      ninabridge::formatEvent(found ? &item : nullptr, lastSeq, line, sizeof line);
      return String(line);
    }
    case ninabridge::Kind::Invalid:
      return "error";
  }
  // HEMY: only the orders of OAPA pass.
  hemy::LineKind kind = hemy::lineKind(line.c_str());
  lineRefused = kind == hemy::LineKind::Unknown;
  if (lineRefused) return "error: unknown command";
  if (kind == hemy::LineKind::Stop) {
    line = "!";
    loopservice::stoppedByPerson();
  }
  bool directMove = line.length() > 1 && axisByLetter(line.charAt(0)) != nullptr &&
                    (isdigit(line.charAt(1)) || line.charAt(1) == '-');
  if (line.startsWith("$J=") || line.startsWith("!") || directMove) loopservice::ninaUserMotion();
  // HEMY: a refused move answers "error: <reason>", and KStars shows the reason in its log.
  base::beginCommand();
  String reply = dispatchCommand(line);
  if (const char *why = base::endCommand()) return String("error: ") + why;
  if (line.startsWith("$J=") || directMove) hostMoveAsked = true;
  return reply;
}

// HEMY: from now on, silence of the PC stops this move.
void noteHostMove() {
  if (hostMoveAsked) base::hostAskedMove();
  hostMoveAsked = false;
}
const size_t USB_LINE_MAX = 160;  // HEMY: noise on the line must not fill the memory
String dispatchUsbLine(const String &line) { return dispatchSerialLine(line, true); }

// The same line protocol over WiFi, TCP port 2323, for a plugin that connects
// by address instead of by COM port. One client at a time and the newest
// connection wins: a client that vanished without closing (WiFi drop) must not
// keep the board unreachable. Serviced from loop(), once per millisecond, so
// commands run on the same thread as the USB ones.
const uint16_t NINA_TCP_PORT = 2323;
const size_t NINA_TCP_LINE_MAX = 128;
WiFiServer ninaTcpServer(NINA_TCP_PORT);
WiFiClient ninaTcpClient;
String ninaTcpLine = "";
bool ninaTcpListening = false;
unsigned long lastNinaTcpMs = 0;

// "?" and "$H" print their replies to USB inside the 1.2.2 region, so the TCP
// link answers them itself; everything else takes the USB path.
String dispatchTcpLine(String line) {
  line.trim();
  if (line.startsWith("?")) {
    const char *state = homingInProgress ? "Home"
                        : (xAxis.stepper.isRunning() || yAxis.stepper.isRunning()) ? "Run" : "Idle";
    char frame[96];
    ninabridge::formatStatusFrame(state, xAxis.stepper.currentPosition(), yAxis.stepper.currentPosition(), FW_VERSION,
                                  frame, sizeof frame);
    return String(frame) + "\r\nok";
  }
  return dispatchSerialLine(line, false);
}

// HEMY: never waits for a slow network, because loop() also makes the steps of the motors.
bool sendTcp(const String &text) {
  return ::send(ninaTcpClient.fd(), text.c_str(), text.length(), MSG_DONTWAIT) == static_cast<int>(text.length());
}

void serviceNinaTcp() {
  unsigned long now = millis();
  if (now == lastNinaTcpMs) return;
  lastNinaTcpMs = now;

  if (!ninaTcpListening) {
    // HEMY: also on the network of the base itself, for a field without any other network.
    if (WiFi.status() != WL_CONNECTED && !net::inSetupMode()) return;
    ninaTcpServer.begin();
    ninaTcpServer.setNoDelay(true);
    ninaTcpListening = true;
  }
  if (ninaTcpServer.hasClient()) {
    WiFiClient incoming = ninaTcpServer.available();
    if (ninaTcpClient) {
      ninaTcpClient.stop();
      base::hostClosed();
    }
    ninaTcpClient = incoming;
    ninaTcpClient.setNoDelay(true);
    ninaTcpLine = "";
    device::logEvent("pc", "TCP client %s connected", ninaTcpClient.remoteIP().toString().c_str());
  }
  if (!ninaTcpClient) return;
  if (!ninaTcpClient.connected()) {
    ninaTcpClient.stop();
    base::hostClosed();
    return;
  }

  // Bounded per pass, so a flood cannot starve the steppers.
  for (int budget = 64; budget > 0 && ninaTcpClient.available(); --budget) {
    char c = ninaTcpClient.read();
    anySerialByte = true;  // N.I.N.A. over WiFi counts as N.I.N.A. for the page
    lastSerialMs = millis();
    base::hostHeard(lastSerialMs);
    if (c == '\n' || c == '\r') {
      if (ninaTcpLine.length() > 0) {
        String reply = dispatchTcpLine(ninaTcpLine);
        noteHostMove();
        ninaTcpLine = "";
        bool sent = reply.length() == 0 || sendTcp(reply + "\r\n");
        // HEMY: a web page can make the browser write here, its own lines after those of HTTP.
        // The first of them is no order: the link is closed before the next one is read.
        if (!sent || lineRefused) {
          ninaTcpClient.stop();
          base::hostClosed();
          return;
        }
      }
    } else if (ninaTcpLine.length() < NINA_TCP_LINE_MAX) {
      ninaTcpLine += c;
    }
  }
}

#if HEMY_LINK
// HEMY: the line of the computer that comes through the mount (HEMY v2.1). Same orders and same rights as the USB
// port, and it works beside it. The base never speaks there without a question.
const unsigned long LINK_PAUSE_MS = 1000;  // a program sends a line in one go: what stands still for longer is a rest
String linkLine = "";
unsigned long lastLinkMs = 0;

void beginLink() {
  Serial2.setTxBufferSize(1024);  // as for USB: a long answer must not hold up the steps
  Serial2.begin(115200, SERIAL_8N1, HEMY_LINK_RX, HEMY_LINK_TX);
}

// "?" prints its answer to USB inside the 1.2.2 region: the function of the TCP link answers it as a text
String dispatchLinkLine(const String &line) {
  return line.startsWith("?") ? dispatchTcpLine(line) : dispatchSerialLine(line, true);
}

// One character per pass of loop(), like the USB port.
void serviceLink() {
  if (linkLine.length() > 0 && millis() - lastLinkMs > LINK_PAUSE_MS) linkLine = "";
  if (!Serial2.available()) return;
  char c = Serial2.read();
  bool end = c == '\n' || c == '\r';
  // A mount that starts or is switched off pulls the line down: this reads as zeros, or as nonsense. It is no computer.
  if (end ? linkLine.length() == 0 : (c < ' ' || c > '~')) return;
  lastLinkMs = millis();
  anySerialByte = true;
  lastSerialMs = lastLinkMs;
  base::hostHeard(lastLinkMs);
  if (!end) {
    if (linkLine.length() < USB_LINE_MAX) linkLine += c;
    return;
  }
  String reply = dispatchLinkLine(linkLine);
  noteHostMove();
  if (reply.length() > 0) Serial2.println(reply);
  linkLine = "";
}
#endif

// ---------------------------------------------------------------------------
// Arduino entry points
// ---------------------------------------------------------------------------

// HEMY: all the settings of both drivers. Written again before each move, because a driver that
// has lost its 12 V has forgotten them.
void configureDrivers(int maX, int maY) {
  xAxis.runCurrent_mA = maX;
  yAxis.runCurrent_mA = maY;
  for (Axis *axis : {&xAxis, &yAxis}) {
    axis->microsteps = hemy::kMicrosteps;
    axis->holdMultiplier = hemy::kHoldPercent / 100.0f;
    axis->driver.begin();
    axis->driver.I_scale_analog(false);  // the current must not depend on the voltage of the VREF pin
    axis->driver.toff(5);
    axis->driver.pwm_autoscale(true);
    applyDriverMicrosteps(*axis);
    applyDriverCurrent(*axis);
  }
}

const char kImageMark[] = "HEMY-IMAGE:" FW_BOARD;  // HEMY: see ota::lookForMark(). Never change it: older firmware looks for it

void setup() {
  base::motorsOff(ENABLE_PIN);  // HEMY: first of all, no current in the motors
  // ESP-IDF components (WiFi, NVS) log to UART0 too; the USB line belongs to
  // N.I.N.A., so they stay silent. Diagnostics live on the web page instead.
  esp_log_level_set("*", ESP_LOG_NONE);
  Serial.setTxBufferSize(1024);  // HEMY: a long answer must not hold up the steps
  Serial.begin(115200);
  DRIVER_SERIAL.begin(115200, SERIAL_8N1, HEMY_UART_RX, HEMY_UART_TX);
#if HEMY_LINK
  beginLink();
#endif
  // Plain INPUT: GPIO34/35 have no internal pulls (see endstop note above) -
  // the external pull resistor defines the idle level.
  for (Axis *axis : {&xAxis, &yAxis}) {
    if (axis->endstopEnabled) pinMode(axis->endstopPin, INPUT);
  }

  // Boot banner. The plugin discards and retries past this (it clears the
  // input buffer before probing), but a human on a terminal gets oriented.
  Serial.println("\n--- " HEMY_BASE_NAME " ready ---");
  Serial.print("firmware ");
  Serial.print(FW_VERSION);
  Serial.println(" | protocol: github.com/michelebergo/oapa-firmware");
  Serial.println(HEMY_BASE_NAME ", commands: $BASE? and $BASE=...");

  shared::begin();
  net::begin();
  device::begin();
  device::logEvent("boot", "firmware %s, boot %lu, reset %s", FW_VERSION, static_cast<unsigned long>(net::bootCount()),
                   net::resetReasonName());
  base::begin({&stepX, &stepY, configureDrivers, &DRIVER_SERIAL, X_DRIVER_ADDR, Y_DRIVER_ADDR,
               HEMY_UART_RX == HEMY_UART_TX ? HEMY_UART_TX : -1});
  applyMotorDirection();  // HEMY: before the first order can come in
  if (net::enabled()) {
    webserver::begin(FW_VERSION, FW_BOARD, kImageMark);
    asiairclient::begin();
  }
  Serial.println(net::describe(false));  // the key only when asked for: KStars may write this line in its log
  Serial.println("Waiting for commands...");
  enableLoopWDT();  // HEMY: if loop() ever hangs, the board restarts with the motors off
}

void loop() {
  // Soft-limit guard (opt-in, see ENDSTOP_GUARD_ENABLED): stop an axis that
  // is moving toward its triggered endstop. Requires verified wiring with an
  // external pull resistor - a floating GPIO34/35 would false-trigger.
#if ENDSTOP_GUARD_ENABLED
  if (!homingInProgress) {
    for (Axis *axis : {&xAxis, &yAxis}) {
      if (endstopTriggered(*axis) &&
          axis->stepper.speed() * axis->homingDirection > 0) {
        axis->stepper.stop();
      }
    }
  }
#endif

  // AccelStepper generates steps from run(): the protocol layer must never
  // starve it. That is why serial input is consumed one character per pass
  // instead of blocking on a full line.
  xAxis.stepper.run();
  yAxis.stepper.run();
  base::service(millis());  // HEMY
  unsigned long passStartUs = micros();
  serviceWebSide();
  loopservice::notePassMicros(static_cast<uint32_t>(micros() - passStartUs));
  serviceNinaTcp();
#if HEMY_LINK
  serviceLink();
#endif

  if (Serial.available()) {
    anySerialByte = true;
    lastSerialMs = millis();
    base::hostHeard(lastSerialMs);
    char c = Serial.read();
    if (c == '\n' || c == '\r') {
      if (lineBuffer.length() > 0) {
        String reply = dispatchUsbLine(lineBuffer);
        noteHostMove();
        if (reply.length() > 0) Serial.println(reply);
        lineBuffer = "";
      }
    } else if (lineBuffer.length() < USB_LINE_MAX) {
      lineBuffer += c;
    }
  }
}
