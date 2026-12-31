#include "events.h"

#include <Arduino.h>

#include <cstdarg>
#include <cstdio>

namespace events {

static EventLog log_;

void add(const char *code, const char *fmt, ...) {
  char text[81];
  va_list args;
  va_start(args, fmt);
  std::vsnprintf(text, sizeof text, fmt, args);
  va_end(args);
  log_.push(makeEvent(millis(), code, text));
}

bool next(uint32_t afterSeq, EventLog::Item &item, uint32_t &lastSeq) {
  lastSeq = log_.lastSeq();
  return log_.since(afterSeq, &item, 1) == 1;
}

}  // namespace events
