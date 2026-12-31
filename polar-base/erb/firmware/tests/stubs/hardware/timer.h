#pragma once
#include <Arduino.h>
typedef uint64_t absolute_time_t;
typedef void (*hardware_alarm_callback_t)(uint alarm);
inline absolute_time_t from_us_since_boot(uint64_t us) { return us; }
int hardware_alarm_claim_unused(bool required);
void hardware_alarm_set_callback(uint alarm, hardware_alarm_callback_t callback);
bool hardware_alarm_set_target(uint alarm, absolute_time_t at);  // true: too late, there will be no interrupt
