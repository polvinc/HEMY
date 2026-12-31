#include "steps.h"

#include <Arduino.h>
#include <hardware/gpio.h>
#include <hardware/timer.h>

#include "ramp.h"

namespace steps {
namespace {

constexpr int64_t kLateUs = 20;          // a step that comes later than this moves all the next ones: never two steps too close
constexpr uint32_t kStuckUs = 500000;    // the slowest steps are 3.3 ms apart

volatile int alarmNumber = -1;
Ramp ramp;                               // only the interrupt uses it while a move runs
uint64_t due = 0;                        // time of the next step, and the part of a microsecond that is left over
float rest = 0;
bool slowing = false;
struct {
  volatile bool running = false, slow = false, hung = false;
  volatile long done = 0;
  volatile float speed = 0;
  volatile uint32_t mask = 0, lastUs = 0, aliveUs = 0;
} job;

void __not_in_flash_func(onAlarm)(uint) {
  do {
    if (!job.running) return;
    gpio_set_mask(job.mask);
    busy_wait_us_32(2);
    gpio_clr_mask(job.mask);
    job.done = job.done + 1;
    const uint64_t now = time_us_64();
    job.lastUs = static_cast<uint32_t>(now);
    if (!job.slow && static_cast<int32_t>(job.lastUs - job.aliveUs) > static_cast<int32_t>(kHangUs)) {
      job.hung = true;
      job.slow = true;
    }
    if (job.slow && !slowing) { slowing = true; ramp.slowDown(); }
    const float wait = ramp.next();
    job.speed = ramp.speed();
    if (wait <= 0) { __dmb(); job.running = false; return; }
    if (static_cast<int64_t>(now - due) > kLateUs) due = now;
    rest += wait;
    const uint32_t whole = static_cast<uint32_t>(rest);
    rest -= static_cast<float>(whole);
    due += whole;
  } while (hardware_alarm_set_target(alarmNumber, from_us_since_boot(due)));  // true: already too late for the timer
}

}  // namespace

void beginTimer() {
  const int n = hardware_alarm_claim_unused(true);
  hardware_alarm_set_callback(n, onAlarm);
  __dmb();
  alarmNumber = n;
}

void start(uint8_t stepPin, long count, float speed) {
  job.done = 0;
  job.slow = false;
  job.hung = false;
  slowing = false;
  job.mask = 1u << stepPin;
  if (count <= 0) return;
  while (alarmNumber < 0) delay(1);  // the second core starts at the same time as setup()
  ramp.begin(count, speed, kAcceleration);
  rest = ramp.next();
  job.speed = ramp.speed();
  due = time_us_64() + static_cast<uint64_t>(rest);
  rest = 0;
  job.lastUs = time_us_32();
  job.aliveUs = time_us_32();
  __dmb();
  job.running = true;
  while (hardware_alarm_set_target(alarmNumber, from_us_since_boot(due))) due = time_us_64() + 100;
}

void slowDown() { job.slow = true; }
bool running() { return job.running; }
long done() { return job.done; }
float speed() { return job.running ? job.speed : 0; }
void alive() { job.aliveUs = time_us_32(); }
bool hung() { const bool h = job.hung && !job.running; if (h) job.hung = false; return h; }
bool stuck() { return job.running && static_cast<int32_t>(time_us_32() - job.lastUs) > static_cast<int32_t>(kStuckUs); }

#if !defined(ARDUINO)
void testReset() {
  job.running = false;
  job.hung = false;
  alarmNumber = -1;
}
#endif

}  // namespace steps
