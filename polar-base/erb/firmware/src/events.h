// The last 100 events, read by a PC with $G=. Lost when the board restarts.
#pragma once
#include <cstddef>
#include <cstdint>

#include "device_logs.h"

namespace events {

void add(const char *code, const char *fmt, ...) __attribute__((format(printf, 2, 3)));
bool next(uint32_t afterSeq, EventLog::Item &item, uint32_t &lastSeq);  // the oldest one after afterSeq

}  // namespace events
