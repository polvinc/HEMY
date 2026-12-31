// HEMY: the messages of a TMC2209 on one wire, without any hardware: tested on a computer.
// The ERB V2.0 pulls this wire to ground with 20 kOhm, and it must be high at rest. So the wire may be high or low between
// our question and the answer. The answer is recorded, one sample each microsecond, and found afterwards in both cases.
#pragma once
#include <stdint.h>
#include <stddef.h>

namespace tmc {

#define TMC_WIRE_SAMPLES   1024                          // 1.02 ms: the rest of the delay before the answer, then 80 bits
#define TMC_WIRE_BIT_US    8

inline uint8_t crc(const uint8_t *data, size_t len) {
  uint8_t c = 0;
  for (size_t i = 0; i < len; i++) {
    uint8_t byte = data[i];
    for (int b = 0; b < 8; b++) { c = ((c >> 7) ^ (byte & 1)) ? (uint8_t)((c << 1) ^ 0x07) : (uint8_t)(c << 1); byte >>= 1; }
  }
  return c;
}

// returns the number of bytes: 4 for a question, 8 for an order
inline int question(uint8_t reg, uint8_t frame[8]) {
  frame[0] = 0x05; frame[1] = 0; frame[2] = reg; frame[3] = crc(frame, 3);
  return 4;
}
inline int order(uint8_t reg, uint32_t value, uint8_t frame[8]) {
  frame[0] = 0x05; frame[1] = 0; frame[2] = reg | 0x80;
  for (int i = 0; i < 4; i++) frame[3 + i] = (uint8_t)(value >> (24 - 8*i));
  frame[7] = crc(frame, 7);
  return 8;
}

// the bits of a message as they go out, first one in bit 0. The rest of the last word keeps the wire high:
// 24 bits after a question, 16 after an order. Returns the number of 32 bit words
inline int toBits(const uint8_t *frame, int count, uint32_t words[3]) {
  words[0] = words[1] = words[2] = 0xFFFFFFFF;
  for (int i = 0; i < count; i++) {
    uint32_t ten = (uint32_t)frame[i] << 1 | 1u << 9;    // start bit 0, 8 bits, stop bit 1
    for (int b = 0; b < 10; b++) { int at = i*10 + b; if (!(ten >> b & 1)) words[at >> 5] &= ~(1u << (at & 31)); }
  }
  return (count*10 + 31) >> 5;
}

inline int sampleAt(const uint32_t *s, int i) { return i >= 0 && i < TMC_WIRE_SAMPLES ? (int)(s[i >> 5] >> (i & 31) & 1) : -1; }

// one byte with its start bit at sample t. next = where the start bit of the next one is expected
inline bool readByte(const uint32_t *s, int t, uint8_t &byte, int &next) {
  if (sampleAt(s, t + TMC_WIRE_BIT_US/2) != 0 || sampleAt(s, t + 9*TMC_WIRE_BIT_US + TMC_WIRE_BIT_US/2) != 1) return false;
  byte = 0;
  for (int b = 0; b < 8; b++) if (sampleAt(s, t + (b + 1)*TMC_WIRE_BIT_US + TMC_WIRE_BIT_US/2) == 1) byte |= 1 << b;
  // the clock of the driver is not ours: start again from the edge of each byte
  next = t + 10*TMC_WIRE_BIT_US;
  for (int i = next - 4; i < next + 5; i++) if (sampleAt(s, i) == 1 && sampleAt(s, i + 1) == 0) { next = i + 1; break; }
  return true;
}

inline bool findAnswer(const uint32_t *s, uint8_t reg, uint32_t &value) {
  for (int i = 0; i + 1 < TMC_WIRE_SAMPLES; i++) {
    int now = sampleAt(s, i), then = sampleAt(s, i + 1), t;
    if (now == 1 && then == 0) t = i + 1; else                                       // the wire was high: a start bit
    if (now == 0 && then == 1 && i + 1 >= TMC_WIRE_BIT_US) t = i + 1 - TMC_WIRE_BIT_US; // it was low: the first bit is a 1
    else continue;
    uint8_t f[8];
    bool ok = true;
    for (int k = 0; k < 8 && ok; k++) ok = readByte(s, t, f[k], t);
    if (!ok || f[0] != 0x05 || f[1] != 0xFF || f[2] != reg || f[7] != crc(f, 7)) continue;
    value = (uint32_t)f[3] << 24 | (uint32_t)f[4] << 16 | (uint32_t)f[5] << 8 | f[6];
    return true;
  }
  return false;
}

// current in mA (effective value) to IRUN or IHOLD, rounded down: never more than asked. fine = the low range of the driver
inline int currentScale(float mA, float rSense, bool fine) {
  int cs = (int)(32.0F*1.41421356F*mA/1000.0F*(rSense + 0.02F)/(fine ? 0.180F : 0.325F) - 1.0F + 0.001F);
  return cs < 0 ? 0 : (cs > 31 ? 31 : cs);
}

} // namespace tmc
