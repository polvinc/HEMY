// The serial port that FlexIO makes (library FlexIO_t4): here it is the sending side of the wire to the Polar Base Light.
// Like the real one, it holds 63 bytes, and a write into a full buffer waits.
#pragma once
#include <Arduino.h>
class FlexSerial : public Print {
  public:
    FlexSerial(int rx = -1, int tx = -1) : txPin(tx) { (void)rx; }
    void begin(uint32_t baud, uint16_t = 0);
    int availableForWrite();
    size_t write(uint8_t c);
    using Print::write;
  private:
    const int txPin;
};
