// Host (macOS/Linux) replacement for the Teensy 4 Arduino core: just what the HEMY OnStepX sources use.
// Implementation in sim_core.cpp. 32-bit time, like the Teensy.
#pragma once
// Every system header the firmware needs must come first: sim_prefix.h later does "#define long int"
#include <stdint.h>
#include <stddef.h>
#include <stdlib.h>
#include <stdio.h>
#include <stdarg.h>
#include <string.h>
#include <strings.h>
#include <ctype.h>
#include <math.h>
#include <limits.h>
#include <float.h>
#include <time.h>
#include <type_traits>
#include <utility>
#include <algorithm>
#include <functional>
#include <string>
#include <vector>

#define ARDUINO 10819
#define ARDUINO_TEENSY_MICROMOD 1
#define __IMXRT1062__ 1
#define CORE_TEENSY 1
#define TEENSYDUINO 159
#define F_CPU 600000000
#define USB_DISABLED 1          // keeps UsbFullSpeed.cpp (register access) out

#define HIGH 1
#define LOW 0
#define INPUT 0
#define OUTPUT 1
#define INPUT_PULLUP 2
#define INPUT_PULLDOWN 3
#define OUTPUT_OPENDRAIN 4
#define INPUT_DISABLE 5
#define LSBFIRST 0
#define MSBFIRST 1
#define CHANGE 4
#define FALLING 2
#define RISING 3
#define DEC 10
#define HEX 16
#define OCT 8
#define BIN 2
#define PROGMEM
#define PSTR(s) (s)
#define SERIAL_8N1 0
#ifndef PI
#define PI 3.1415926535897932384626433832795
#endif
#define HALF_PI 1.5707963267948966192313216916398
#define TWO_PI 6.283185307179586476925286766559
#define DEG_TO_RAD 0.017453292519943295769236907684886
#define RAD_TO_DEG 57.295779513082320876798154814105
#define constrain(amt, low, high) ({ __typeof__(amt) _amt = (amt); __typeof__(low) _low = (low); __typeof__(high) _high = (high); (_amt < _low) ? _low : ((_amt > _high) ? _high : _amt); })
#define radians(deg) ((deg)*DEG_TO_RAD)
#define degrees(rad) ((rad)*RAD_TO_DEG)
#define sq(x) ({ __typeof__(x) _x = (x); _x * _x; })
#define lowByte(w) ((uint8_t)((w) & 0xFF))
#define highByte(w) ((uint8_t)((w) >> 8))
#define bitRead(value, bit) (((value) >> (bit)) & 0x01)
#define bitSet(value, bit) ((value) |= (1UL << (bit)))
#define bitClear(value, bit) ((value) &= ~(1UL << (bit)))
#define bitWrite(value, bit, bitvalue) ((bitvalue) ? bitSet((value), (bit)) : bitClear((value), (bit)))
#define bit(b) (1UL << (b))
#define stricmp(a, b) strcasecmp(a, b)
typedef uint8_t byte;
typedef unsigned int word;
typedef bool boolean;
template<class A, class B> constexpr auto min(A&& a, B&& b) -> decltype(a < b ? std::forward<A>(a) : std::forward<B>(b)) { return a < b ? std::forward<A>(a) : std::forward<B>(b); }
template<class A, class B> constexpr auto max(A&& a, B&& b) -> decltype(a < b ? std::forward<A>(a) : std::forward<B>(b)) { return a >= b ? std::forward<A>(a) : std::forward<B>(b); }
template<class T> int32_t map(T x, T a, T b, T c, T d) { return (int32_t)((int64_t)(x - a)*(d - c)/(b - a) + c); }

// analog pins of the Teensy 4 numbering
enum { A0 = 14, A1, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13 };

// time (virtual clock)
uint32_t millis();
uint32_t micros();
void delay(uint32_t ms);
void delayMicroseconds(uint32_t us);
inline void delayNanoseconds(uint32_t) {}
void yield();

// interrupts
void sim_irq(bool on);
#define noInterrupts() sim_irq(false)
#define interrupts() sim_irq(true)
#define cli() sim_irq(false)
#define sei() sim_irq(true)
#define digitalPinToInterrupt(p) (p)
void attachInterrupt(uint8_t pin, void (*fn)(), int mode);
void detachInterrupt(uint8_t pin);

// gpio
void pinMode(uint8_t pin, uint8_t mode);
void digitalWrite(uint8_t pin, uint8_t val);
int  digitalRead(uint8_t pin);
#define digitalWriteFast(p, v) digitalWrite(p, v)
#define digitalReadFast(p) digitalRead(p)
#define digitalToggleFast(p) digitalWrite(p, !digitalRead(p))
int  analogRead(uint8_t pin);
void analogWrite(uint8_t pin, int val);
void analogReadResolution(unsigned int);
void analogWriteResolution(unsigned int);
void analogWriteFrequency(uint8_t, float);
void tone(uint8_t, unsigned int, uint32_t = 0);
void noTone(uint8_t);
float tempmonGetTemp();
void randomSeed(uint32_t);
int32_t random(int32_t);
int32_t random(int32_t, int32_t);
char *dtostrf(float val, int width, unsigned int precision, char *buf);

// Teensy IntervalTimer: 24 MHz PIT counter; a new period is used from the NEXT expiry, as in the chip
class IntervalTimer {
  public:
    typedef void (*callback_t)();
    template<typename T> bool begin(callback_t f, T us) { return beginCycles(f, cycles(us)); }
    template<typename T> void update(T us) { uint32_t c = cycles(us); if (c >= 17) updateCycles(c); }
    void end();
    void priority(uint8_t) {}
  private:
    template<typename T> static uint32_t cycles(T p) { if (p < 0 || p > 178956970.0) return 0; if (std::is_integral<T>::value) return 24*(uint32_t)p - 1; return 24.0f*p - 0.5f; }
    bool beginCycles(callback_t, uint32_t); void updateCycles(uint32_t);
    int ch = -1;
};

class __FlashStringHelper;
#define F(s) (reinterpret_cast<const __FlashStringHelper *>(s))
class Print;
class Printable { public: virtual size_t printTo(Print &p) const = 0; };
class String : public std::string { public: using std::string::string; String(const std::string &s) : std::string(s) {} String() {} int toInt() const { return atoi(c_str()); } };

class Print {
  public:
    virtual ~Print() {}
    virtual size_t write(uint8_t) = 0;
    virtual size_t write(const uint8_t *b, size_t n) { size_t c = 0; while (n--) c += write(*b++); return c; }
    virtual int availableForWrite() { return 0; }
    virtual void flush() {}
    size_t write(const char *s) { return s ? write((const uint8_t *)s, strlen(s)) : 0; }
    size_t write(const char *b, size_t n) { return write((const uint8_t *)b, n); }
    size_t print(const String &s) { return write(s.c_str()); }
    size_t print(char c) { return write((uint8_t)c); }
    size_t print(const char s[]) { return write(s); }
    size_t print(const __FlashStringHelper *f) { return write((const char *)f); }
    size_t print(unsigned char n, int b = 10) { return num((unsigned long long)n, b); }
    size_t print(int n, int b = 10) { return snum(n, b); }
    size_t print(unsigned int n, int b = 10) { return num(n, b); }
    size_t print(long n, int b = 10) { return snum(n, b); }
    size_t print(unsigned long n, int b = 10) { return num(n, b); }
    size_t print(long long n, int b = 10) { return snum(n, b); }
    size_t print(unsigned long long n, int b = 10) { return num(n, b); }
    size_t print(double n, int d = 2) { char s[64]; snprintf(s, sizeof s, "%.*f", d, n); return write(s); }
    size_t println() { return write("\r\n"); }
    template<class T> size_t println(T v) { size_t n = print(v); return n + println(); }
    template<class T> size_t println(T v, int b) { size_t n = print(v, b); return n + println(); }
    int printf(const char *f, ...) { char s[512]; va_list a; va_start(a, f); int n = vsnprintf(s, sizeof s, f, a); va_end(a); write(s); return n; }
  private:
    size_t snum(long long n, int b) { if (n < 0 && b == 10) return write((uint8_t)'-') + num(-n, b); return num(b == 10 ? n : (unsigned int)n, b); }
    size_t num(unsigned long long n, int b) { char s[72]; int i = 71; s[i] = 0; if (b < 2) b = 10; do { int d = n % b; s[--i] = d < 10 ? '0' + d : 'A' + d - 10; n /= b; } while (n); return write(&s[i]); }
};

class Stream : public Print {
  public:
    virtual int available() = 0;
    virtual int read() = 0;
    virtual int peek() = 0;
    void setTimeout(uint32_t t) { _timeout = t; }
  protected:
    uint32_t _timeout = 1000;
};

// serial ports: Serial (USB), Serial1 (remote), Serial2 (GPS), Serial4 (Wi-Fi module), and spares
class SimSerial : public Stream {
  public:
    explicit SimSerial(int n) : id(n) {}
    void begin(uint32_t baud, int = 0, int = 0, int = 0);
    void end();
    int available(); int read(); int peek();
    void addMemoryForRead(void *, size_t bytes);
    void setRX(uint8_t pin);
    size_t readBytes(char *b, size_t n) { size_t c = 0; while (c < n && available()) b[c++] = (char)read(); return c; }
    int availableForWrite();
    void flush() {}
    size_t write(uint8_t c);
    size_t write(const uint8_t *b, size_t n) { for (size_t i = 0; i < n; i++) write(b[i]); return n; }
    using Print::write;
    operator bool() { return true; }
    bool dtr();
    const int id;
};
typedef SimSerial HardwareSerial;
extern SimSerial Serial, Serial1, Serial2, Serial3, Serial4, Serial5, Serial6, Serial7, Serial8;
extern SimSerial SerialUSB1;    // HEMY_BASE_LINK: the second USB port. The wire to the base is port 7, on the pins that the firmware asks for

void setup();
void loop();
