// The complete firmware (src/main.cpp, unchanged) on the simulated board.
#pragma once
#include "Arduino.h"
#include "Preferences.h"
#include "board.h"
#include "../../src/main.cpp"

void boardPin(int pin, int value) { pinChanged(pin, value); }

// A start of the board. The variables of the firmware are set back by hand, the flash is kept.
inline void startBoard() {
  static bool first = true;
  if (!first) {
    for (hemy::BaseAxis *a : {&stepX, &stepY}) { a->stop(); a->forget(); }
    base::testReset();
    loopservice::testReset();
    anySerialByte = false;
    lineBuffer = "";
    ninaTcpClient = WiFiClient();
    ninaTcpLine = "";
#if HEMY_LINK
    linkLine = "";
#endif
  }
  first = false;
  Serial.in.clear(); Serial.out.clear(); Serial1.in.clear();
  Serial2.in.clear(); Serial2.out.clear();
  Serial1.onWrite = driverLine;
  g_tcp = FakeLink();
  g_pin[kEnable] = 1;
  setup();
}
