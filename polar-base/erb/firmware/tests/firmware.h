// The complete firmware (src/main.cpp, unchanged) on the simulated board.
#pragma once
#include <new>

#include "board.h"
#include "../src/main.cpp"

// A start of the board: the memory of the processor is empty again, the flash is kept, the motors stand still.
inline void startBoard() {
  base::testReset();
  loopservice::testReset();
  steps::testReset();
  hemy::bus() = hemy::MotorBus();
  hemy::takeRefusal();
  hemy::blocked() = hemy::kPositionUnknown.s;
  new (&base::azimuth) hemy::BaseAxis(hemy::AxisId::Az);
  new (&base::altitude) hemy::BaseAxis(hemy::AxisId::Alt);
  for (Port &p : ports) { p.in.clear(); p.out.clear(); p.sent = 0; p.lastMs = 0; }
  Serial2.uart = true;
  Serial.out.clear();
  Serial2.out.clear();
  g_alarm = {};
  g_watchdog = g_bitten = false;
  g_firstPins.clear();
  for (bool &o : g_isOutput) o = false;
  applyPins();
  g_startUs = g_us;
  setup1();
  setup();
}
