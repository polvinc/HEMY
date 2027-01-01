// A small part of the Arduino core of the RP2040, for the simulated board of ../board.h: a clock that the test moves, a timer
// whose interrupts belong to the second core, pins that are watched.
#pragma once
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>

typedef unsigned int uint;
#define __not_in_flash_func(f) f
#define GPIO_IN false
#define GPIO_OUT true

void tick(uint64_t us);               // time goes on: for the board and for the world around it
uint64_t simNow();                    // the clock of the core that asks
inline uint64_t time_us_64() { return simNow(); }
inline uint32_t time_us_32() { return static_cast<uint32_t>(simNow()); }
inline uint32_t millis() { return static_cast<uint32_t>(simNow() / 1000); }
inline void delay(unsigned long ms) { tick(ms * 1000ull); }
inline void delayMicroseconds(unsigned us) { tick(us); }
inline void busy_wait_us_32(uint32_t us) { tick(us); }
inline void noInterrupts() {}         // of the first core only: the timer of the second one goes on, as on the real board
inline void interrupts() {}
#undef __dmb
#undef __wfi
#define __dmb() ((void)0)
#define __wfi() ((void)0)

struct Stream {
  std::string in, out;
  bool uart = false;                  // the slow line of the mount: 87 us for a character, 32 of them wait in the chip
  bool full = false;                  // nobody reads at the other end
  double busyUntil = 0;
  char sign = 0;                     // the mount says it every 20 ms, whatever the base is doing. 0 = a silent mount
  uint32_t signMs = 0;
  void begin(unsigned long) {}
  void setTX(int) {}
  void setRX(int) {}
  void setFIFOSize(size_t) {}
  void ignoreFlowControl(bool) {}
  int available() {
    if (sign != 0) for (const uint32_t now = millis(); now - signMs >= 20; signMs += 20) in += sign;
    return static_cast<int>(in.size());
  }
  void says(char s) { if (sign == 0) signMs = millis() - 20; if (s != 0 && s != sign) in += s; sign = s; }
  int read() { if (in.empty()) return -1; const unsigned char c = in[0]; in.erase(0, 1); return c; }
  int availableForWrite();
  size_t write(const uint8_t *d, size_t n);
};
inline Stream Serial, Serial2;
struct Rp2040 {
  const char *getChipID() { return "E6605838833B2A2C"; }
  void wdt_begin(uint32_t ms);
  void wdt_reset();
};
inline Rp2040 rp2040;
