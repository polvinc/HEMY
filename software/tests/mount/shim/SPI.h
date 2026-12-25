#pragma once
#include <Arduino.h>
#define SPI_MODE0 0
#define SPI_MODE3 3
struct SPISettings { SPISettings(uint32_t = 0, uint8_t = 0, uint8_t = 0) {} };
struct SPIClass { void begin() {} void end() {} void setMOSI(int) {} void setMISO(int) {} void setSCK(int) {} void beginTransaction(SPISettings) {} void endTransaction() {} uint8_t transfer(uint8_t) { return 0; } };
extern SPIClass SPI, SPI1;
