// Reading the two TMC2209 drivers without ever stopping the motors. Pure, tested on the PC.
// The library waits 4 to 18 ms for each answer: too long while a motor turns. Here a question is
// 4 bytes in the send buffer, and the answer is picked up some milliseconds later.
#pragma once
#include <cstddef>
#include <cstdint>

namespace hemy {

constexpr uint8_t kRegGstat = 0x01, kRegIoin = 0x06, kRegDrvStatus = 0x6F;

inline uint8_t tmcCrc(const uint8_t *data, size_t len) {
  uint8_t crc = 0;
  for (size_t i = 0; i < len; ++i) {
    uint8_t byte = data[i];
    for (int bit = 0; bit < 8; ++bit) {
      crc = ((crc >> 7) ^ (byte & 1)) ? static_cast<uint8_t>((crc << 1) ^ 0x07) : static_cast<uint8_t>(crc << 1);
      byte >>= 1;
    }
  }
  return crc;
}

inline void tmcReadRequest(uint8_t address, uint8_t reg, uint8_t out[4]) {
  out[0] = 0x05;
  out[1] = address;
  out[2] = reg;
  out[3] = tmcCrc(out, 3);
}

inline void tmcWriteRequest(uint8_t address, uint8_t reg, uint32_t value, uint8_t out[8]) {
  out[0] = 0x05;
  out[1] = address;
  out[2] = reg | 0x80;
  for (int i = 0; i < 4; ++i) out[3 + i] = static_cast<uint8_t>(value >> (24 - 8 * i));
  out[7] = tmcCrc(out, 7);
}

// Finds the answer in what was received. On a one-wire link our own question comes back first:
// it carries the driver's address where the answer carries 0xFF, so it is skipped.
inline bool tmcParseReply(const uint8_t *data, size_t len, uint8_t reg, uint32_t &value) {
  for (size_t i = 0; i + 8 <= len; ++i) {
    const uint8_t *r = data + i;
    if (r[0] != 0x05 || r[1] != 0xFF || r[2] != reg || tmcCrc(r, 7) != r[7]) continue;
    value = static_cast<uint32_t>(r[3]) << 24 | static_cast<uint32_t>(r[4]) << 16 | static_cast<uint32_t>(r[5]) << 8 | r[6];
    return true;
  }
  return false;
}

struct DriverStatus {
  bool hotWarning = false;    // the driver is above about 120 degrees
  bool offByItself = false;   // too hot or short circuit: the driver has cut its motor
};

inline DriverStatus decodeDrvStatus(uint32_t v) {
  DriverStatus s;
  s.hotWarning = v & 0x01;
  s.offByItself = v & 0x3E;  // ot, s2ga, s2gb, s2vsa, s2vsb
  return s;
}

inline bool gstatHasReset(uint32_t gstat) { return gstat & 0x01; }  // the driver has lost its 12 V since the flag was cleared
inline bool isTmc2209(uint32_t ioin) { return (ioin >> 24) == 0x21; }

}  // namespace hemy
