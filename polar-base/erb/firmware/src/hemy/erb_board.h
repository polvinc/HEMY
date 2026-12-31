// Pins of the FYSETC ERB V2.0, read in the schematic of its maker (see polar-base/erb/README.md).
// Azimuth = socket GEAR MOTOR, altitude = socket SELECTOR MOTOR. Each driver has its own wire, and both have the address 0.
#pragma once
#include <cstdint>

namespace board {

struct AxisPins { uint8_t enable, dir, step, wire; };                    // enable: low = the motor has current
constexpr AxisPins kPins[2] = {{8, 9, 10, 11}, {14, 15, 16, 17}};        // azimuth, altitude
constexpr uint8_t kLinkTx = 4, kLinkRx = 5;                              // UART1, the line of the mount
constexpr uint8_t kLed = 20;                                             // lights when its pin is low
constexpr char kName[] = "hemy_base_erb_v20";                            // in the answer to $I?

}  // namespace board
