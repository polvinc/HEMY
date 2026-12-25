// I2C shim: one MB85RC64 FRAM (8 KB) at address 0x50, kept in RAM and optionally in a file. Nothing else answers.
#pragma once
#include <Arduino.h>
class TwoWire : public Stream {
  public:
    void begin() {} void end() {} void setClock(uint32_t) {} void setTimeOut(uint32_t) {}
    void beginTransmission(uint8_t a) { addr = a; n = 0; }
    size_t write(uint8_t c) { if (n < sizeof(tx)) tx[n++] = c; return 1; }
    size_t write(const uint8_t *b, size_t c) { for (size_t i = 0; i < c; i++) write(b[i]); return c; }
    using Print::write;
    uint8_t endTransmission(bool stop = true);
    uint8_t requestFrom(uint8_t a, uint8_t count, bool stop = true);
    int available() { return rn - ri; }
    int read() { return ri < rn ? rx[ri++] : -1; }
    int peek() { return ri < rn ? rx[ri] : -1; }
  private:
    uint8_t addr = 0, tx[260], rx[260]; size_t n = 0; int rn = 0, ri = 0; uint16_t ptr = 0;
};
extern TwoWire Wire, Wire1, Wire2;
