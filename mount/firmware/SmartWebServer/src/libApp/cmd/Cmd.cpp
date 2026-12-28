// -----------------------------------------------------------------------------------
// The serial port of OnStep, and commands in the plain LX200 way
// HEMY: only what the command ports (9996 to 9999) need. The web page uses src/web/MountLink.cpp, on the same port

#include "Cmd.h"

int cmdTimeout = TIMEOUT_CMD;

static SemaphoreHandle_t port;

void OnStepCmd::init() {
  if (port) return;
  port = xSemaphoreCreateMutex();
  SERIAL_ONSTEP.begin(SERIAL_BAUD_DEFAULT, SERIAL_8N1, SERIAL_RX, SERIAL_TX);
}

void OnStepCmd::lock() { xSemaphoreTake(port, portMAX_DELAY); }
void OnStepCmd::unlock() { xSemaphoreGive(port); }

void OnStepCmd::setBaud(long baud) { SERIAL_ONSTEP.updateBaudRate(baud); delay(10); serialRecvFlush(); }

const char* OnStepCmd::highSpeedCommsStr(long baud) {
  if (baud == 460800) { return ":SBB#"; }
  if (baud == 230400) { return ":SBA#"; }
  if (baud == 115200) { return ":SB0#"; }
  if (baud == 57600) { return ":SB1#"; }
  if (baud == 38400) { return ":SB2#"; }
  if (baud == 28800) { return ":SB3#"; }
  if (baud == 19200) { return ":SB4#"; } else { return ":SB5#"; }
}

char OnStepCmd::serialRecvFlush() {
  char c = 0;
  while (SERIAL_ONSTEP.available() > 0) c = SERIAL_ONSTEP.read();
  return c;
}

// smart LX200 aware command and response (up to 80 chars) over serial
bool OnStepCmd::processCommand(const char* cmd, char* response, long timeOutMs) {
  lock();

  // clear the read/write buffers
  serialRecvFlush();

  // send the command
  SERIAL_ONSTEP.print(cmd);

  response[0] = 0;
  bool noResponse = false;
  bool shortResponse = false;
  if (cmd[0] == (char)6 && cmd[1] == 0) shortResponse = true;
  if (cmd[0] == ':' || cmd[0] == ';') {
    if (cmd[1] == 'G') {
      if (strchr("RDE", cmd[2])) { if (timeOutMs < 300) timeOutMs = 300; }
      if (cmd[2] == 'X') {
        if ((cmd[3] == 'E' && cmd[4] == 'E') ||
            (cmd[3] == '8' && cmd[4] == '9')) shortResponse = true;
      }
    } else
    if (cmd[1] == 'M') {
      if (strchr("ewnsg", cmd[2])) noResponse = true;
      if (strchr("ADNPS", cmd[2])) shortResponse = true;
    } else
    if (cmd[1] == 'Q') {
      if (strchr("#ewns", cmd[2])) noResponse = true;
    } else
    if (cmd[1] == 'A') {
      if (strchr("W123456789+",cmd[2])) { shortResponse = true; if (timeOutMs < 1000) timeOutMs = 1000; }
    } else
    if ((cmd[1] == 'F') || (cmd[1] == 'f')) {
      if (strchr("123456", cmd[2]) && cmd[3] != '#') {
        // direct focuser select command?
        if (strchr("+-QZHhF", cmd[3])) noResponse = true;
        if (strchr("1234", cmd[3])) noResponse = true;
        if (strchr("Aapc",cmd[3])) shortResponse = true;
      } else {
        // normal command
        if (strchr("+-QZHhF", cmd[2])) noResponse = true;
        if (strchr("1234", cmd[2])) noResponse = true;
        if (strchr("Aapc",cmd[2])) shortResponse = true;
      }
    } else
    if (cmd[1] == 'r') {
      if (strchr("+-PRFC<>Q1234", cmd[2])) noResponse = true;
      if (strchr("~S",cmd[2])) shortResponse = true;
    } else
    if (cmd[1] == 'R') {
      if (strchr("AEGCMS0123456789", cmd[2])) noResponse = true;
    } else
    if (cmd[1] == 'S') {
      if (strchr("CLSGtgMNOPrdhoTBX", cmd[2])) shortResponse = true;
    } else
    if (cmd[1] == 'L') {
      if (strchr("BNCDL!",cmd[2])) noResponse = true;
      if (strchr("o$W", cmd[2])) { shortResponse = true; if (timeOutMs < 1000) timeOutMs = 1000; }
    } else
    if (cmd[1] == 'B') {
      if (strchr("+-", cmd[2])) noResponse = true;
    } else
    if (cmd[1] == 'C') {
      if (strchr("S", cmd[2])) noResponse = true;
    } else
    if (cmd[1] == 'h') {
      if (strchr("FC", cmd[2])) { noResponse = true; if (timeOutMs < 1000) timeOutMs = 1000; }
      if (strchr("QPR", cmd[2])) { shortResponse = true; if (timeOutMs < 300) timeOutMs = 300; }
    } else
    if (cmd[1] == 'T') {
      if (strchr("QR+-SLK", cmd[2])) noResponse = true;
      if (strchr("edrn", cmd[2])) shortResponse = true;
    } else
    if (cmd[1] == 'U') {
      noResponse = true; 
    } else
    if (cmd[1] == 'W') {
      if (strchr("R", cmd[2])) {
        if (strchr("+-", cmd[3])) shortResponse = true; else noResponse = true; // WR+ WR- else WR
      }
      if (strchr("S", cmd[2])) shortResponse = true;  // WS
      if (strchr("0123", cmd[2])) noResponse = true;  // W0 W1 W2 W3
    } else
    if (cmd[1] == '$' && cmd[2] == 'Q' && cmd[3] == 'Z') {
      if (strchr("+-Z/!", cmd[4])) noResponse = true;
    }

    // override for checksum protocol
    if (cmd[0] == ';') { noResponse = false; shortResponse = false; }
  }

  unsigned long timeout = millis() + (unsigned long)timeOutMs;
  if (noResponse) {
    response[0] = 0;
    unlock();
    return true;
  } else
  if (shortResponse) {
    while ((long)(timeout - millis()) > 0) {
      if (SERIAL_ONSTEP.available()) { response[SERIAL_ONSTEP.readBytes(response, 1)] = 0; break; }
    }
    if ((long)(timeout - millis()) <= 0) { DF("WRN: cmd "); D(cmd); DLF(" timed out"); }
    unlock();
    return (response[0] != 0);
  } else {
    // get full response, '#' terminated
    int responsePos = 0;
    char b = 0;
    while ((long)(timeout - millis()) > 0 && b != '#') {
      if (SERIAL_ONSTEP.available()) {
        b = SERIAL_ONSTEP.read();
        response[responsePos] = b;
        responsePos++;
        if (responsePos > 79) responsePos = 79;
        response[responsePos] = 0;
      }
    }
    if ((long)(timeout - millis()) <= 0) { DF("WRN: cmd \""); D(cmd); DLF("\" timed out"); }
    unlock();
    return b == '#';
  }
}

OnStepCmd onStep;
