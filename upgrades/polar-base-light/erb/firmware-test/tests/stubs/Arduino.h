// A small part of the Arduino library, for the simulated board of ../sim.cpp
#pragma once
#include <cmath>
#include <cstdarg>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <deque>
#include <string>

#define __not_in_flash_func(f) f
#define LOW 0
#define HIGH 1
#define OUTPUT 1
#define INPUT_PULLDOWN 9
#define GPIO_IN false
#define GPIO_OUT true

struct String : std::string { using std::string::string; };

uint32_t simMicros();                 // reads the clock: time goes on
struct SimClock { operator uint32_t() const { return simMicros(); } };
struct SimTimer { SimClock timerawl; };
extern SimTimer *timer_hw;

void gpio_init(int pin);
void gpio_put(int pin, bool level);
bool gpio_get(int pin);
void gpio_set_dir(int pin, bool out);
void gpio_set_mask(uint32_t mask);
void gpio_clr_mask(uint32_t mask);
inline void gpio_disable_pulls(int) {}
inline void gpio_pull_up(int) {}
inline void pinMode(int, int) {}
inline void digitalWrite(int pin, int level) { gpio_put(pin, level); }
void delay(uint32_t ms);
void delayMicroseconds(uint32_t us);
inline void busy_wait_us_32(uint32_t us) { delayMicroseconds(us); }
uint32_t millis();
inline void noInterrupts() {}
inline void interrupts() {}
inline void __dmb() {}
inline float analogReadTemp() { return 31; }

struct Stream {
  std::deque<char> in;
  std::string text;
  int available();
  int read();
  int peek();
  void print(const char *s) { text += s; }
  void print(char c) { text += c; }
  void println(const char *s = "") { text += s; text += '\n'; }
  void printf(const char *f, ...) __attribute__((format(printf, 2, 3))) {
    char b[400];
    va_list a;
    va_start(a, f);
    vsnprintf(b, sizeof b, f, a);
    va_end(a);
    text += b;
  }
  void begin(int) {}
  void setTX(int) {}
  void setRX(int) {}
};
extern Stream Serial, Serial2;
struct Rp { void wdt_reset(); void wdt_begin(uint32_t) { wdt_reset(); } };
extern Rp rp2040;
