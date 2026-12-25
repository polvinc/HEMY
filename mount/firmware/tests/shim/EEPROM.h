#pragma once
#include <Arduino.h>
// not used: HEMY keeps its settings in the FRAM (NV_MB85RC64)
struct EEPROMClass { uint8_t read(int) { return 0; } void write(int, uint8_t) {} void update(int, uint8_t) {} int length() { return 4284; } };
static EEPROMClass EEPROM;
