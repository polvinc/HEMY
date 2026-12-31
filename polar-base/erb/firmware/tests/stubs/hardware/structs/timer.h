#pragma once
#include <Arduino.h>
struct SimClock { operator uint32_t() const { tick(1); return time_us_32(); } };  // to read the clock takes time, too
struct SimTimer { SimClock timerawl; };
inline SimTimer simTimer;
inline SimTimer *timer_hw = &simTimer;
