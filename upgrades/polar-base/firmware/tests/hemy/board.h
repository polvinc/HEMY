// The world around the firmware: two motors on their screws, the friction that holds the telescope,
// the two TMC2209, the 12 V, the end switches of the large base, the metal stops of the light one.
// The firmware is the real one, src/main.cpp.
#pragma once
#include <deque>
#include <string>

#include "Arduino.h"
#include "../../src/hemy/geometry.h"
#include "../../src/hemy/tmc_link.h"
#include "numbers.h"

extern std::deque<std::string> g_queue, g_events;
extern bool g_stop, g_loopStop, g_talk;

struct MotorModel {
  int stepPin, dirPin;
  hemy::AxisId id;
  double deadZone;          // raw steps, total
  bool wiredBackward = false;
  long motor = 0;           // raw steps really made, from the zero of the geometry
  long lost = 0;            // steps sent while the motor had no current
  long slipped = 0;         // steps sent while the axis stood against a metal stop: the motor buzzes there
  double loaded = 0;        // where the telescope follows, raw steps
  uint64_t lastUs = 0;
  double degrees() const { return hemy::degreesFromRaw(id, loaded); }
  void follow() {
    double half = deadZone / 2;
    if (motor - loaded > half) loaded = motor - half;
    else if (loaded - motor > half) loaded = motor + half;
  }
  void place(double deg) { loaded = hemy::rawFromDegrees(id, deg); motor = std::lround(loaded); }
};
inline MotorModel g_az{27, 26, hemy::AxisId::Az, kDeadAz}, g_alt{33, 32, hemy::AxisId::Alt, kDeadAlt};
constexpr int kEnable = 25;

inline bool g_vm = true;              // the 12 V of the board
inline bool g_readable = true;        // the drivers can be read (unknown on a real V1.3)
inline bool g_switches = false;       // the end switches cut the 12 V
inline bool g_oneWire = true;
inline int g_rod = kRodInUse;         // the threaded rod that is really in the light base
inline uint32_t g_drvStatus[4], g_gstat[4] = {1, 1, 1, 1};
inline int g_released[4];             // microsteps that a driver has forgotten its settings: 1 = lost
inline double g_togetherS = 0;        // time with both motors turning
inline uint64_t g_lastAz = 0, g_lastAlt = 0;

inline void powerOff() { g_vm = false; for (int a : {1, 3}) { g_gstat[a] = 1; g_released[a] = 1; } }
inline void powerOn() { g_vm = true; }

#if HEMY_BASE_LIGHT
// From the motor to the angle, link by link, without the sign that the firmware uses. +1 = clockwise.
// clockwise: the shaft, seen on its end. Motors and leads wired so that DIR high turns them clockwise.
inline int angleFromShaft(hemy::AxisId id, int clockwise) {
  if (id == hemy::AxisId::Alt) {
    int fromAbove = clockwise;        // the shaft points up: seen from above is seen on its end
    int wheel = fromAbove;            // a belt keeps the direction. The nut turns with the wheel, the rod stands still
    int length = wheel;               // right-hand thread: a nut turned clockwise from above goes down the rod. It is held in the yoke, so the rod goes up
    return -length;                   // and a longer screw lowers the pole
  }
  int fromWest = -clockwise;          // the shaft points east: from the west it is seen from behind
  int screw = fromWest;               // a belt keeps the direction. The screw turns with its wheel, held in the cheek by its bearings
  int length = -screw;                // clockwise screws it into the nut on the tripod plate: the cheek comes nearer
  return length;                      // and a longer screw turns the base clockwise, seen from above
}
// Metal stops, in degrees. Not the limits of the firmware: the real ones, where the axis can go no further.
inline hemy::Range metalStops(hemy::AxisId id) { return id == hemy::AxisId::Az ? hemy::Range{-6.56, 6.56} : hemy::altStops(g_rod); }
inline bool againstStop(hemy::AxisId id, long motor) {
  hemy::Range r = metalStops(id);
  return motor < hemy::rawFromDegrees(id, r.lo) || motor > hemy::rawFromDegrees(id, r.hi);
}
#else
inline int angleFromShaft(hemy::AxisId, int clockwise) { return clockwise; }
inline bool againstStop(hemy::AxisId, long) { return false; }
#endif

inline void pinChanged(int pin, int value) {
  for (MotorModel *m : {&g_az, &g_alt}) {
    if (pin != m->stepPin || !value || g_pin[pin]) continue;
    int dir = angleFromShaft(m->id, (g_pin[m->dirPin] ? 1 : -1) * (m->wiredBackward ? -1 : 1));
    if (g_pin[kEnable] || !g_vm) { m->lost++; continue; }
    if (againstStop(m->id, m->motor + dir) && !againstStop(m->id, m->motor)) { m->slipped++; continue; }
    m->motor += dir;
    m->follow();
    // Turning together: this motor has made a step just before, and the other one in between.
    uint64_t mine = m == &g_az ? g_lastAz : g_lastAlt, other = m == &g_az ? g_lastAlt : g_lastAz;
    if (mine && other > mine && g_us - mine < 3000) g_togetherS += (g_us - mine) / 1e6;
    (m == &g_az ? g_lastAz : g_lastAlt) = g_us;
    if (g_switches) {
      double d = hemy::degreesFromRaw(m->id, m->motor);
      if (m == &g_az ? (d < -7.6 || d > 7.8) : (d < 20.4 || d > 64.7)) powerOff();
    }
  }
}

// The serial line of the drivers.
inline void driverLine(const uint8_t *d, size_t n) {
  if (g_oneWire) Serial1.in.append((const char *)d, n);  // our own question comes back
  if (!g_vm || !g_readable) return;
  if (n == 8 && d[2] == (hemy::kRegGstat | 0x80)) g_gstat[d[1]] = 0;
  if (n != 4) return;
  uint32_t v = d[2] == hemy::kRegIoin ? 0x21000040 : d[2] == hemy::kRegGstat ? g_gstat[d[1]] : d[2] == hemy::kRegDrvStatus ? g_drvStatus[d[1]] : 0;
  uint8_t r[8] = {0x05, 0xFF, d[2], (uint8_t)(v >> 24), (uint8_t)(v >> 16), (uint8_t)(v >> 8), (uint8_t)v, 0};
  r[7] = hemy::tmcCrc(r, 7);
  Serial1.in.append((const char *)r, 8);
}
