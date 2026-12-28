// Stand-in for the Arduino core of the ESP32: a clock that the test moves, pins that are watched.
#pragma once
#include <ctype.h>
#include <math.h>

#include <algorithm>
#include <cstdarg>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#define HIGH 1
#define LOW 0
#define INPUT 1
#define OUTPUT 3
#define SERIAL_8N1 0
#define ESP_LOG_NONE 0
typedef bool boolean;
using std::max;
using std::min;
template <typename T, typename L, typename H> T constrain(T v, L lo, H hi) { return v < lo ? (T)lo : (v > hi ? (T)hi : v); }

class String {
 public:
  String(const char *s = "") : s_(s ? s : "") {}
  String(const std::string &s) : s_(s) {}
  unsigned int length() const { return s_.size(); }
  char charAt(unsigned int i) const { return i < s_.size() ? s_[i] : 0; }
  int indexOf(char c) const { return at(s_.find(c)); }
  int indexOf(const char *t) const { return at(s_.find(t)); }
  String substring(unsigned f) const { return f >= s_.size() ? String("") : String(s_.substr(f)); }
  String substring(unsigned f, unsigned t) const {
    if (f > t) std::swap(f, t);
    return f >= s_.size() ? String("") : String(s_.substr(f, t - f));
  }
  bool startsWith(const char *p) const { return s_.rfind(p, 0) == 0; }
  long toInt() const { return std::atol(s_.c_str()); }
  float toFloat() const { return (float)std::atof(s_.c_str()); }
  void trim() {
    size_t b = s_.find_first_not_of(" \t\r\n");
    if (b == std::string::npos) { s_.clear(); return; }
    size_t e = s_.find_last_not_of(" \t\r\n");
    s_ = s_.substr(b, e - b + 1);
  }
  String &operator+=(char c) { s_ += c; return *this; }
  String operator+(const char *t) const { return String(s_ + t); }
  String operator+(const String &t) const { return String(s_ + t.s_); }
  const char *c_str() const { return s_.c_str(); }

 private:
  static int at(size_t p) { return p == std::string::npos ? -1 : (int)p; }
  std::string s_;
};

class Stream {};
class HardwareSerial : public Stream {
 public:
  std::string out, in;
  void (*onWrite)(const uint8_t *, size_t) = nullptr;
  void begin(unsigned long, int = 0, int = -1, int = -1) {}
  void setTxBufferSize(size_t) {}
  int available() { return in.size(); }
  int read() { if (in.empty()) return -1; unsigned char c = in[0]; in.erase(0, 1); return c; }
  size_t write(const uint8_t *d, size_t n) { if (onWrite) onWrite(d, n); else out.append((const char *)d, n); return n; }
  void flush() {}
  void print(const char *s) { out += s; }
  void print(const String &s) { out += s.c_str(); }
  void print(float v, int d) { char b[40]; snprintf(b, sizeof b, "%.*f", d, v); out += b; }
  void println(const char *s = "") { out += s; out += "\r\n"; }
  void println(const String &s) { println(s.c_str()); }
};
void setup();
void loop();
inline HardwareSerial Serial, Serial1, Serial2;  // Serial2: the line through the mount, builds with HEMY_LINK only

inline uint64_t g_us = 0;
void boardTime();  // the test lets the outside world follow the clock
inline uint32_t micros() { return (uint32_t)g_us; }
inline uint32_t millis() { return (uint32_t)(g_us / 1000); }
inline void delay(unsigned long ms) { g_us += ms * 1000ull; }
inline void delayMicroseconds(unsigned us) { g_us += us; }
void boardPin(int pin, int value);
inline int g_pin[64];
inline int digitalRead(int p) { return g_pin[p]; }
inline void pinMode(int, int) {}
inline void digitalWrite(int p, int v) { boardPin(p, v); g_pin[p] = v; }
inline void esp_log_level_set(const char *, int) {}
inline void yield() {}
inline bool g_loopWatched = false;
inline void enableLoopWDT() { g_loopWatched = true; }
struct FakeEsp { bool restarted = false; void restart() { restarted = true; } };
inline FakeEsp ESP;
typedef int portMUX_TYPE;
#define portMUX_INITIALIZER_UNLOCKED 0
#define portENTER_CRITICAL(m) (void)(m)
#define portEXIT_CRITICAL(m) (void)(m)
