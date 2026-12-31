// What the event log is made of. Pure, host-tested. From OAPA 1.3.7.
#pragma once
#include <cstdint>
#include <cstring>

#include "ring_buffer.h"

struct EventEntry {
  uint32_t uptimeMs = 0;
  char code[16] = "";
  char text[81] = "";
};

using EventLog = SeqRing<EventEntry, 100>;

inline EventEntry makeEvent(uint32_t uptimeMs, const char *code, const char *text) {
  EventEntry entry;
  entry.uptimeMs = uptimeMs;
  std::strncpy(entry.code, code, sizeof entry.code - 1);
  std::strncpy(entry.text, text, sizeof entry.text - 1);
  return entry;
}
