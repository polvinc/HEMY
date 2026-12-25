// -----------------------------------------------------------------------------------
// non-volatile storage (caching, for 85RC series I2C FRAMS)

#include "NV_MB85RC.h"

#define MSB(i) (i >> 8)
#define LSB(i) (i & 0xFF)

// no wait needed for 85RC series
#ifndef FRAM_WRITE_WAIT
#define FRAM_WRITE_WAIT 0
#endif

bool NonVolatileStorageMB85RC::init(uint16_t size, bool cacheEnable, uint16_t wait, bool checkEnable, TwoWire* wire, uint8_t address) {
  // setup size, cache, etc.
  NonVolatileStorage::init(size, cacheEnable, wait, checkEnable, wire, address);

  this->wire = wire;
  framAddress = address;
  wire->begin();

  wire->beginTransmission(framAddress);
  bool error = wire->endTransmission();
  return !error;
}

bool NonVolatileStorageMB85RC::busy() {
  return (int32_t)(millis() - nextOpMs) < 0;
  // posssibly a better way?
  // wire->beginTransmission(framAddress);
  // return wire->endTransmission() == 0;
}

uint8_t NonVolatileStorageMB85RC::readFromStorage(uint16_t i) {
  while (busy()) {}

  // HEMY: one glitch on the I2C bus read as 0, and a wrong key wipes all the settings: try again, then report it.
  // Only one try while the bus is down, each one may take 17 ms
  int tries = failed ? 1 : 5;
  for (int i2cTry = 0; i2cTry < tries; i2cTry++) {
    if (i2cTry > 0) delayMicroseconds(200);
    wire->beginTransmission(framAddress);
    wire->write(MSB(i));
    wire->write(LSB(i));
    if (wire->endTransmission() == 0 && wire->requestFrom(framAddress, (uint8_t)1) == 1) {
      storageResult(true);
      return wire->read();
    }
  }
  readFault = true;
  storageResult(false);
  return 0;
}

void NonVolatileStorageMB85RC::writeToStorage(uint16_t i,  uint8_t j) {
  while (busy()) {}
    
  wire->beginTransmission(framAddress);
  wire->write(MSB(i));
  wire->write(LSB(i));
  wire->write(j);
  storageResult(wire->endTransmission() == 0);                 // HEMY
  nextOpMs = millis() + FRAM_WRITE_WAIT;
}

