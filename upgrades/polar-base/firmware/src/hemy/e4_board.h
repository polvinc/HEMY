// The two versions of the FYSETC E4 board: chosen in platformio.ini with HEMY_E4_BOARD=10 or 13.
// Step, direction, enable and driver addresses are the same; only the serial line to the motor
// drivers differs. The pins of the V1.3 come from the OAPA source, we have not seen its schematic.
#pragma once
#include <TMCStepper.h>

#ifndef HEMY_E4_BOARD
#define HEMY_E4_BOARD 13
#endif
#if HEMY_E4_BOARD == 10
#define HEMY_UART_RX 21
#define HEMY_UART_TX 22
#elif HEMY_E4_BOARD == 13
#define HEMY_UART_RX 15
#define HEMY_UART_TX 15
#else
#error "HEMY_E4_BOARD must be 10 (board V1.0) or 13 (board V1.3)"
#endif

// Sense resistors of the drivers, in ohms. If yours are 0.22, the motors get half of the current
// with 0.11 here: weak, but safe. The other way round they would get twice the current.
#ifndef HEMY_R_SENSE
#define HEMY_R_SENSE 0.11f
#endif

namespace hemy {
// Same driver class as in OAPA, with the resistor of our own setting.
class BoardDriver : public TMC2209Stepper {
 public:
  BoardDriver(Stream *serial, float, uint8_t address) : TMC2209Stepper(serial, HEMY_R_SENSE, address) {}
};
}  // namespace hemy
