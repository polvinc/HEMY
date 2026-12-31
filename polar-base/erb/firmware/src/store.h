// What the board keeps without power: the place of the base and the settings of the owner, in two small files.
// The file system (LittleFS) spreads the writing over the whole area, and a power cut leaves the old file whole.
// The processor stands still while the flash is written: never while a motor turns.
#pragma once
#include <cstdint>

#include "hemy/position_policy.h"

namespace store {

struct Settings {  // saved in flash as it is in memory: a change of the shape needs another magic number
  uint32_t magic = 0x48505331;
  int32_t rodMm = 0;                                 // the threaded rod in use, 0 = never told
  double marksLatitude = 0;
  int32_t maX = 0, maY = 0;                          // 0 = never told: the usual values
  int32_t approachX = 0, reliefX = 0, approachY = 0, reliefY = 0;
  uint8_t startMarks = 0, invertX = 0, invertY = 0, unused = 0;
  uint32_t check = 0;
};

void begin();
void readPlace(hemy::RestRecord &r);                 // left as it is when there is nothing valid
void readSettings(Settings &s);
// Nothing is written when nothing has changed. false: a motor turns, or the memory does not hold what was written.
bool savePlace(const hemy::RestRecord &r);
bool saveSettings(Settings s);

}  // namespace store
