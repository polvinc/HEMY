// The calculations of the bench test, without any hardware: they are tested on a PC, see tests/.
#pragma once
#include <cmath>
#include <cstddef>
#include <cstdint>

#include "hemy/tmc_link.h"

namespace bench {

constexpr int kMicrosteps = 16, kStepsPerTurn = 200 * kMicrosteps;
constexpr float kSense = 0.11f;      // ohm, R46 to R49 in the schematic of the board
constexpr float kClock = 12e6f;      // Hz, clock inside the TMC2209

// ---- one wire to each driver ---------------------------------------------------------------
// The board has a 20 k resistor from this wire to GROUND, and the wire must be high at rest. So nobody knows what it does
// between our question and the answer. The answer is therefore recorded as a picture, one sample each microsecond, and read
// afterwards. It is found in all three cases: wire high, wire low, or low and then high just before the answer.
constexpr unsigned kBitUs = 8;       // 125 000 baud: the driver measures the speed by itself
constexpr size_t kSamples = 1100;    // 1.1 ms: a delay of 24 bits, then 80 bits, and some spare

// One byte whose start bit begins at sample t. next = where the next start bit is expected.
inline bool readByte(const uint8_t *s, size_t n, size_t t, uint8_t &byte, size_t &next) {
  auto at = [&](unsigned bit) { size_t i = t + bit * kBitUs + kBitUs / 2; return i < n ? s[i] : uint8_t(2); };
  if (at(0) != 0 || at(9) != 1) return false;
  byte = 0;
  for (unsigned b = 0; b < 8; ++b) {
    if (at(b + 1) > 1) return false;
    byte |= at(b + 1) << b;
  }
  // the driver's clock is not ours: start again from the edge of each byte
  next = t + 10 * kBitUs;
  for (size_t i = next > 4 ? next - 4 : 0; i < next + 5 && i + 1 < n; ++i)
    if (s[i] == 1 && s[i + 1] == 0) { next = i + 1; break; }
  return true;
}

struct Answer {
  bool found = false;
  uint32_t value = 0;
  size_t start = 0;                  // first sample of the answer
  int idleHigh = -1;                 // percent of the time that the wire was high while we waited
};

inline Answer findAnswer(const uint8_t *s, size_t n, uint8_t reg) {
  Answer a;
  for (size_t i = 0; i + 1 < n && !a.found; ++i) {
    size_t t;
    if (s[i] == 1 && s[i + 1] == 0) t = i + 1;                                    // the wire was high: start bit
    else if (s[i] == 0 && s[i + 1] == 1 && i + 1 >= kBitUs) t = i + 1 - kBitUs;   // it was low: the first bit is a 1
    else continue;
    uint8_t frame[8];
    size_t at = t;
    bool ok = true;
    for (int k = 0; k < 8 && ok; ++k) ok = readByte(s, n, at, frame[k], at);
    if (ok && hemy::tmcParseReply(frame, 8, reg, a.value)) { a.found = true; a.start = t; }
  }
  size_t end = a.found ? a.start : n, high = 0;
  for (size_t i = 0; i < end; ++i) high += s[i];
  if (end > 0) a.idleHigh = static_cast<int>(100 * high / end);
  return a;
}

// ---- settings of the driver ----------------------------------------------------------------
// IRUN for a current in mA (effective value), rounded down: never more than asked.
inline int currentScale(int mA) {
  int cs = static_cast<int>(std::floor(32 * std::sqrt(2.0f) * mA / 1000 * (kSense + 0.02f) / 0.325f - 1 + 1e-3f));
  return cs < 0 ? 0 : cs > 31 ? 31 : cs;
}
inline int milliamps(int cs) { return static_cast<int>(std::lround((cs + 1) / 32.0f * 0.325f / (kSense + 0.02f) / std::sqrt(2.0f) * 1000)); }
// TSTEP of the driver at this speed: clocks for 1/256 step. StallGuard works while TCOOLTHRS >= TSTEP.
inline uint32_t tstep(float stepsPerSecond) { return static_cast<uint32_t>(std::lround(kClock / (stepsPerSecond * 256 / kMicrosteps))); }
// Rule of thumb of the data sheet for StallGuard4: this voltage should be above 0.05 V. Motor 17HS15-1504S-X1.
inline float signalVolts(float stepsPerSecond) {
  return 0.45f / (2 * 1.5f) * 6.2832f * stepsPerSecond / kStepsPerTurn / (2.3f + 0.34f) * 0.34f;
}

// ---- steps with a ramp ---------------------------------------------------------------------
class Ramp {
 public:
  static constexpr float kStart = 300;                    // steps/s
  void begin(long steps, float speed, float accel) {
    left_ = steps; done_ = 0; top_ = speed < kStart ? kStart : speed; a2_ = 2 * accel; v2_ = kStart * kStart;
  }
  // Microseconds until the next step. 0 = the move is over.
  float next() {
    if (left_ <= 0) return 0;
    float down2 = kStart * kStart + a2_ * (left_ - 1), top2 = top_ * top_;
    v2_ += a2_;
    if (v2_ > top2) v2_ = top2;
    if (v2_ > down2) v2_ = down2;
    --left_; ++done_;
    speed_ = std::sqrt(v2_);
    return 1e6f / speed_;
  }
  void slowDown() {                                       // stop with the ramp
    long need = static_cast<long>((v2_ - kStart * kStart) / a2_) + 1;
    if (need < left_) left_ = need;
  }
  bool atTop() const { return speed_ >= top_ * 0.999f; }
  long done() const { return done_; }

 private:
  long left_ = 0, done_ = 0;
  float top_ = kStart, a2_ = 1, v2_ = 0, speed_ = 0;
};

struct Stats {
  int low = 1 << 30, high = -1, count = 0;
  long sum = 0;
  void add(int v) { if (v < low) low = v; if (v > high) high = v; sum += v; ++count; }
  int mean() const { return count ? static_cast<int>(sum / count) : -1; }
};

}  // namespace bench
