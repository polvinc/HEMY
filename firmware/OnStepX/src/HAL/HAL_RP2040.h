// Platform setup ------------------------------------------------------------------------------------
// HEMY: RP2040 with the core of Earle Philhower. Taken from OnStepX 10.31b, src/HAL/mbed/Rpi2040.h
#pragma once

// 1/100 second resolution
#define HAL_FRACTIONAL_SEC 100.0F

// Analog read and write
#ifndef ANALOG_READ_RANGE
  #define ANALOG_READ_RANGE 1023
#endif
#ifndef ANALOG_WRITE_RANGE
  #define ANALOG_WRITE_RANGE 255
#endif

// Lower limit (fastest) step rate in us for this platform (in SQW mode) and width of step pulse
#define HAL_MAXRATE_LOWER_LIMIT 25
#define HAL_PULSE_WIDTH 500 // in ns, estimated

// New symbol for the default I2C port -------------------------------------------------------------
#include <Wire.h>
#ifndef HAL_Wire
  #define HAL_Wire Wire
#endif
#ifndef HAL_WIRE_CLOCK
  #define HAL_WIRE_CLOCK 100000
#endif

// Non-volatile storage ----------------------------------------------------------------------------
// Never in the flash memory of the processor: a write stops the whole chip for 50 ms or more, and the motors with it
#if NV_DRIVER == NV_DEFAULT
  #error "Configuration (Config.h): this processor needs a separate memory, see NV_DRIVER."
#endif

//--------------------------------------------------------------------------------------------------
// General purpose initialize for HAL
#define HAL_INIT() { \
  analogReadResolution(10); \
  analogWriteResolution(8); \
}

// MCU reset
#define HAL_RESET() { rp2040.reboot(); }

//--------------------------------------------------------------------------------------------------
// Internal MCU temperature (in degrees C)
#define HAL_TEMP() ( analogReadTemp() )

//---------------------------------------------------------------------------------------------------
// Misc. includes to support this processor's operation

// The core has its own types for the mode of a pin and for its level. OnStepX keeps both in plain numbers
#ifdef __COMPAT_H__
  using arduino::pinMode;
  using arduino::digitalWrite;
#else
  inline void pinMode(pin_size_t pin, int mode) { ::pinMode(pin, static_cast<PinMode>(mode)); }
  inline void digitalWrite(pin_size_t pin, int value) { ::digitalWrite(pin, value ? HIGH : LOW); }
#endif
