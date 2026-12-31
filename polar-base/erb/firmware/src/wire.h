// The one-wire line to each TMC2209 driver. Every call waits for its end: 0.7 ms for an order, 1.6 ms for a question.
// The motors go on meanwhile, see steps.h. Driver 0 = azimuth, 1 = altitude.
#pragma once
#include <cstdint>

namespace wire {

void begin();
void write(int driver, uint8_t reg, uint32_t value);
bool read(int driver, uint8_t reg, uint32_t &value);  // false: no answer, tried several times
bool configure(int driver, int mA);                   // all the settings. true: the driver has counted each of these orders

}  // namespace wire
