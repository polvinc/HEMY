// Force-included in front of every firmware file (-include): no change to the firmware sources is needed for this.
#pragma once
#include <Arduino.h>
#include <Wire.h>
#include <SPI.h>
#include <TMCStepper.h>
// "long" is 32 bits on the Teensy and 64 bits on a Mac: make it 32 bits in the firmware too (overflows, NV layout, casts).
// "%ld" then needs the l removed: sim_sprintf() does it.
int sim_sprintf(char *out, const char *fmt, ...);
#define sprintf sim_sprintf
#define long int
#include "src/Common.h"
#undef HAL_RESET
void sim_reset();
#define HAL_RESET() sim_reset()
