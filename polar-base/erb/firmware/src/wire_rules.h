// The answer of a driver found in a recording of its wire, and the values of its registers. Pure, tested on the PC.
// Taken from the bench test (../../firmware-test/src/bench.h): what the test proves on a real board is true here, too.
//
// The board has a 20 k resistor from this wire to GROUND, and the wire must be high at rest. So nobody knows what it does
// between our question and the answer. The answer is therefore recorded as a picture, one sample each microsecond, and read
// afterwards. It is found in all three cases: wire high, wire low, or low and then high just before the answer.
#pragma once
#include <cmath>
#include <cstddef>
#include <cstdint>

#include "hemy/tmc_link.h"

namespace wire {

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

inline bool findAnswer(const uint8_t *s, size_t n, uint8_t reg, uint32_t &value) {
  for (size_t i = 0; i + 1 < n; ++i) {
    size_t t;
    if (s[i] == 1 && s[i + 1] == 0) t = i + 1;                                    // the wire was high: start bit
    else if (s[i] == 0 && s[i + 1] == 1 && i + 1 >= kBitUs) t = i + 1 - kBitUs;   // it was low: the first bit is a 1
    else continue;
    uint8_t frame[8];
    size_t at = t;
    bool ok = true;
    for (int k = 0; k < 8 && ok; ++k) ok = readByte(s, n, at, frame[k], at);
    if (ok && hemy::tmcParseReply(frame, 8, reg, value)) return true;
  }
  return false;
}

constexpr float kSense = 0.11f;            // ohm, R46 to R49 in the schematic of the board
constexpr uint32_t kChopper = 0x14008053;  // 16 microsteps, interpolation to 256, blank time 24 clocks, TOFF 3
constexpr uint32_t kGeneral = 0x1C0;       // quiet mode, set by this wire, current not from the VREF pin

// IRUN for a current in mA (effective value), rounded down: never more than asked.
inline int currentScale(int mA) {
  int cs = static_cast<int>(std::floor(32 * std::sqrt(2.0f) * mA / 1000 * (kSense + 0.02f) / 0.325f - 1 + 1e-3f));
  return cs < 0 ? 0 : cs > 31 ? 31 : cs;
}

}  // namespace wire
