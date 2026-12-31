// The world around the firmware: the board FYSETC ERB V2.0 with its two TMC2209, two motors on their screws, the friction that
// holds the telescope, the 12 V, the metal stops. The firmware is the real one, all the files of src/.
// It holds the functions that the stubs only name: to be included once in a program.
#pragma once
#include <deque>
#include <vector>

#include <Arduino.h>
#include <LittleFS.h>
#include <hardware/gpio.h>
#include <hardware/timer.h>

#include "../src/hemy/erb_board.h"
#include "../src/hemy/geometry.h"
#include "../src/hemy/tmc_link.h"
#include "../src/steps.h"
#include "numbers.h"

// --- the clock and the two cores -------------------------------------------------------------------
inline uint64_t g_us = 0, g_coreOneUs = 0;     // the second core has its own clock during an interrupt
inline bool g_inAlarm = false;
inline struct { bool armed = false; uint64_t at = 0; hardware_alarm_callback_t callback = nullptr; } g_alarm;
inline unsigned g_alarmLate = 0;               // us before the interrupt really begins
inline bool g_watchdog = false, g_bitten = false;
inline uint64_t g_fedUs = 0, g_longestUs = 0;

uint64_t simNow() { return g_inAlarm ? g_coreOneUs : g_us; }
void tick(uint64_t us) {
  if (g_inAlarm) { g_coreOneUs += us; return; }
  const uint64_t end = g_us + us;
  while (g_alarm.armed && g_alarm.at + g_alarmLate <= end) {
    g_us = std::max(g_us, g_alarm.at + g_alarmLate);
    g_alarm.armed = false;
    g_coreOneUs = g_us;
    g_inAlarm = true;
    g_alarm.callback(0);
    g_inAlarm = false;
  }
  g_us = end;
  if (g_watchdog && g_us - g_fedUs > 4000000) g_bitten = true;
}
int hardware_alarm_claim_unused(bool) { return 0; }
void hardware_alarm_set_callback(uint, hardware_alarm_callback_t c) { g_alarm.callback = c; }
bool hardware_alarm_set_target(uint, absolute_time_t at) {
  if (at <= simNow()) return true;
  g_alarm.at = at;
  g_alarm.armed = true;
  return false;
}
void Rp2040::wdt_begin(uint32_t ms) { g_watchdog = ms == 4000; g_fedUs = g_us; }
void Rp2040::wdt_reset() { if (g_watchdog) g_longestUs = std::max(g_longestUs, g_us - g_fedUs); g_fedUs = g_us; }

int Stream::availableForWrite() {
  if (full) return 0;
  if (!uart) return 256;
  return busyUntil - g_us < 32 * 86.8 ? 1 : 0;
}
size_t Stream::write(const uint8_t *d, size_t n) {
  out.append(reinterpret_cast<const char *>(d), n);
  busyUntil = std::max(busyUntil, static_cast<double>(g_us)) + 86.8 * n;
  return n;
}

// --- the motors ------------------------------------------------------------------------------------
struct MotorModel {
  hemy::AxisId id;
  double deadZone;          // raw steps, total
  bool wiredBackward = false;
  long motor = 0;           // raw steps really made, from the zero of the geometry
  long lost = 0;            // steps sent while the motor had no current
  long slipped = 0;         // steps sent while the axis stood against a metal stop: the motor buzzes there
  double loaded = 0;        // where the telescope follows, raw steps
  uint64_t lastUs = 0;      // the last step
  double degrees() const { return hemy::degreesFromRaw(id, loaded); }
  void follow() {
    const double half = deadZone / 2;
    if (motor - loaded > half) loaded = motor - half;
    else if (loaded - motor > half) loaded = motor + half;
  }
  void place(double deg) { loaded = hemy::rawFromDegrees(id, deg); motor = std::lround(loaded); }
};
inline MotorModel g_az{hemy::AxisId::Az, kDeadAz}, g_alt{hemy::AxisId::Alt, kDeadAlt};
inline MotorModel &motorOf(int i) { return i == 0 ? g_az : g_alt; }
inline int g_rod = kRodInUse;          // the threaded rod that is really in the base
inline bool g_together = false;        // both motors had current at the same time: never
inline bool g_flashWhileMoving = false;  // never
inline int g_flashWrites = 0;
inline std::vector<uint32_t> *g_intervals = nullptr;  // microseconds between the steps, when a test wants them

// --- the drivers on their wire ---------------------------------------------------------------------
enum class Wire { High, Low, Late, OnlyIfHeld, Dead };  // OnlyIfHeld: the driver forgets the question if the wire falls. All the others: see the bench test
inline Wire g_wire = Wire::Low;
inline bool g_vm = true;               // the 12 V
constexpr double kBit = 8;
struct Chip {
  uint32_t reg[128] = {};
  std::deque<std::pair<uint64_t, bool>> edges;
  std::vector<bool> answer;
  double answerAt = 0, released = 0;
  bool enable = true, driven = false, dir = false;   // enable high = no current
  uint32_t status = 0xC0000000;        // what DRV_STATUS says
  bool deaf = false;                   // does not take its settings, but answers
  bool on() const { return driven && !enable && g_vm; }
  int milliamps() const {              // from the register, as in the data sheet of the driver
    return static_cast<int>(std::lround(((reg[0x10] >> 8 & 31) + 1) / 32.0 * 0.325 / 0.13 / std::sqrt(2.0) * 1000));
  }
  void forget() { std::fill(std::begin(reg), std::end(reg), 0u); reg[0x01] = 1; reg[0x10] = 0x1F1F; reg[0x6C] = 0x10000053; }  // after a power-up
};
inline Chip g_chip[2];

inline void powerOff() { g_vm = false; for (Chip &c : g_chip) { c.forget(); c.edges.clear(); c.answer.clear(); } }
inline void powerOn() { g_vm = true; }

inline void listen(Chip &c) {          // what the driver has heard since last time
  if (c.edges.empty()) return;
  auto level = [&](double t) { bool v = true; for (auto &e : c.edges) { if (e.first > t) break; v = e.second; } return v; };
  std::vector<uint8_t> b;
  double t = 0;
  for (auto &e : c.edges) if (!e.second) { t = static_cast<double>(e.first); break; }
  const double end = static_cast<double>(c.edges.back().first) + kBit;
  while (t > 0 && t < end) {
    uint8_t v = 0;
    if (level(t + kBit / 2)) break;
    for (int i = 0; i < 8; ++i) v |= level(t + kBit * (i + 1.5)) << i;
    if (!level(t + kBit * 9.5)) break;
    b.push_back(v);
    t += 10 * kBit;
  }
  c.edges.clear();
  if (!g_vm || (b.size() != 4 && b.size() != 8) || hemy::tmcCrc(b.data(), b.size() - 1) != b.back()) return;
  if (b.size() == 8) {
    if (c.deaf) return;
    const int r = b[2] & 0x7F;
    const uint32_t v = static_cast<uint32_t>(b[3]) << 24 | b[4] << 16 | b[5] << 8 | b[6];
    if (r == 0x01) c.reg[r] &= ~v; else c.reg[r] = v;
    c.reg[0x02] = (c.reg[0x02] + 1) & 0xFF;
    return;
  }
  const uint32_t v = b[2] == hemy::kRegIoin ? 0x21000040 : b[2] == hemy::kRegDrvStatus ? c.status : c.reg[b[2]];
  uint8_t f[8] = {0x05, 0xFF, b[2], uint8_t(v >> 24), uint8_t(v >> 16), uint8_t(v >> 8), uint8_t(v), 0};
  f[7] = hemy::tmcCrc(f, 7);
  c.answer.clear();
  for (uint8_t q : f) { c.answer.push_back(false); for (int i = 0; i < 8; ++i) c.answer.push_back(q >> i & 1); c.answer.push_back(true); }
  const int code = c.reg[0x03] >> 8 & 15;
  c.answerAt = t + (code < 2 ? 8 : (code | 1) * 8) * kBit * 1.02;  // its clock is not ours
}
inline int wireOf(uint pin) { return pin == board::kPins[0].wire ? 0 : pin == board::kPins[1].wire ? 1 : -1; }

// --- the pins --------------------------------------------------------------------------------------
inline bool g_level[32], g_isOutput[32];
inline std::vector<uint> g_firstPins;  // in the order in which they became outputs since the start
inline uint64_t g_startUs = 0;

// From the motor to the angle, link by link, without the sign that the firmware uses. +1 = clockwise.
// clockwise: the shaft, seen on its end. Motors and leads wired so that DIR high turns them clockwise.
inline int angleFromShaft(hemy::AxisId id, int clockwise) {
  const int wheel = clockwise;         // a belt keeps the direction, and both wheels are seen from the side of the shaft end
  if (id == hemy::AxisId::Alt) {
    // The shaft points up. The nut turns with the wheel, the rod stands still.
    const int length = wheel;          // right-hand thread: a nut turned clockwise from above goes down the rod. It is held in the yoke, so the rod goes up
    return -length;                    // and a longer screw lowers the pole
  }
  // The shaft points west. The screw turns with its wheel, held in the cheek by its bearings.
  const int length = -wheel;           // clockwise screws it into the nut on the tripod plate: the cheek comes nearer
  return length;                       // and a longer screw turns the base clockwise, seen from above
}
// Metal stops, in degrees. Not the limits of the firmware: the real ones, where the axis can go no further.
inline hemy::Range metalStops(hemy::AxisId id) { return id == hemy::AxisId::Az ? hemy::Range{-6.56, 6.56} : hemy::altStops(g_rod); }
inline bool againstStop(hemy::AxisId id, long motor) {
  const hemy::Range r = metalStops(id);
  return motor < hemy::rawFromDegrees(id, r.lo) || motor > hemy::rawFromDegrees(id, r.hi);
}

void gpio_init(uint pin) { g_isOutput[pin] = false; g_level[pin] = false; }
inline void applyPins() {
  for (int i : {0, 1}) {
    const board::AxisPins &p = board::kPins[i];
    g_chip[i].driven = g_isOutput[p.enable];
    g_chip[i].enable = g_level[p.enable];
    g_chip[i].dir = g_level[p.dir];
  }
  if (g_chip[0].on() && g_chip[1].on()) g_together = true;
}
void gpio_put(uint pin, bool level) {
  g_level[pin] = level;
  const int w = wireOf(pin);
  if (w < 0) { applyPins(); return; }
  Chip &c = g_chip[w];
  if (!c.edges.empty() && !level && g_us - c.edges.back().first > 11 * kBit) listen(c);
  c.edges.push_back({g_us, level});
}
void gpio_set_dir(uint pin, bool out) {
  g_isOutput[pin] = out;
  if (out) g_firstPins.push_back(pin);
  const int w = wireOf(pin);
  if (w < 0) { applyPins(); return; }
  Chip &c = g_chip[w];
  if (out) { c.answer.clear(); return; }
  listen(c);
  c.released = static_cast<double>(g_us);
  if (!g_vm || g_wire == Wire::Dead || (g_wire == Wire::OnlyIfHeld && c.answerAt - g_us > 12 * kBit)) c.answer.clear();
}
bool gpio_get(uint pin) {
  const int w = wireOf(pin);
  if (w < 0) return g_level[pin];
  Chip &c = g_chip[w];
  const double bit = kBit * 1.02, t = static_cast<double>(g_us) - c.answerAt;
  if (c.answer.empty() || t < 0) {
    if (g_wire == Wire::High) return true;
    return g_us - c.released < 1 || (g_wire == Wire::Late && !c.answer.empty() && t > -3 * bit);
  }
  const size_t i = static_cast<size_t>(t / bit);
  return i < c.answer.size() ? c.answer[i] : i < c.answer.size() + 4 || g_wire == Wire::High;
}
void gpio_set_mask(uint32_t mask) {
  for (int i : {0, 1}) {
    if (mask != 1u << board::kPins[i].step) continue;
    MotorModel &m = motorOf(i);
    const uint64_t now = simNow();
    if (g_intervals != nullptr && m.lastUs != 0) g_intervals->push_back(static_cast<uint32_t>(now - m.lastUs));
    m.lastUs = now;
    const int dir = angleFromShaft(m.id, (g_chip[i].dir ? 1 : -1) * (m.wiredBackward ? -1 : 1));
    if (!g_chip[i].on()) { m.lost++; continue; }
    if (againstStop(m.id, m.motor + dir) && !againstStop(m.id, m.motor)) { m.slipped++; continue; }
    m.motor += dir;
    m.follow();
  }
}
void gpio_clr_mask(uint32_t) {}
inline bool motorHasCurrent() { return g_chip[0].on() || g_chip[1].on(); }

void flashWritten() {
  ++g_flashWrites;
  if (g_alarm.armed || steps::running()) g_flashWhileMoving = true;
  for (int i : {0, 1}) if (motorOf(i).lastUs != 0 && g_us - motorOf(i).lastUs < 3400) g_flashWhileMoving = true;
  tick(60000);
}
