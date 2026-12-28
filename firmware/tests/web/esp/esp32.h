// Just enough of the ESP32 to run the web page of the Smart Web Server on a Mac: clock, locks, Wi-Fi, memory.
// The serial port is a network connection to the simulated mount.
#pragma once
#include <chrono>
#include <mutex>
#include <string>
#include <thread>
#include <ctype.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <strings.h>

#define ESP32 1
#define F(x) x
#define HIGH 1
#define LOW 0
#define SERIAL_8N1 0
typedef uint8_t byte;

unsigned long millis();
inline void delay(unsigned long ms) { std::this_thread::sleep_for(std::chrono::milliseconds(ms)); }
inline void digitalWrite(int, int) {}

struct FakeSemaphore { std::mutex m; };
typedef FakeSemaphore *SemaphoreHandle_t;
#define portMAX_DELAY 0xffffffffUL
inline SemaphoreHandle_t xSemaphoreCreateMutex() { return new FakeSemaphore; }
inline void xSemaphoreTake(SemaphoreHandle_t s, unsigned long) { s->m.lock(); }
inline void xSemaphoreGive(SemaphoreHandle_t s) { s->m.unlock(); }
typedef std::mutex portMUX_TYPE;
#define portMUX_INITIALIZER_UNLOCKED {}
#define portENTER_CRITICAL(m) (m)->lock()
#define portEXIT_CRITICAL(m) (m)->unlock()

struct String { std::string s; const char *c_str() const { return s.c_str(); } };
class IPAddress {
  public:
    IPAddress() {}
    IPAddress(const uint8_t *p) { memcpy(b, p, 4); }
    IPAddress(int a, int c, int d, int e) { b[0] = a; b[1] = c; b[2] = d; b[3] = e; }
    uint8_t operator[](int i) const { return b[i]; }
    bool fromString(const char *t) {
      int v[4], n = 0;
      if (sscanf(t, "%d.%d.%d.%d%n", &v[0], &v[1], &v[2], &v[3], &n) != 4 || t[n]) return false;
      for (int i = 0; i < 4; i++) { if (v[i] < 0 || v[i] > 255) return false; b[i] = v[i]; }
      return true;
    }
    String toString() const { char t[20]; snprintf(t, 20, "%d.%d.%d.%d", b[0], b[1], b[2], b[3]); return {t}; }
  private:
    uint8_t b[4] = {0, 0, 0, 0};
};
#define WL_CONNECTED 3
struct FakeWiFi {
  int status() { return WL_CONNECTED; }
  int RSSI() { return -58; }
  IPAddress localIP() { return IPAddress(127, 0, 0, 1); }
  IPAddress softAPIP() { return IPAddress(192, 168, 0, 1); }
  String macAddress() { return {"02:00:00:00:00:01"}; }
  String softAPmacAddress() { return {"02:00:00:00:00:02"}; }
  const char *getHostname() { return "HEMY-SWS"; }
};
extern FakeWiFi WiFi;
struct FakeEsp { unsigned getFreeHeap() { return 180000; } void restart(); };
extern FakeEsp ESP;

// the serial port between the module and the mount
class FakeSerial {
  public:
    void begin(long, int, int, int) {}
    void updateBaudRate(long) {}
    int available();
    int read();
    size_t readBytes(char *to, size_t n);
    void print(const char *s);
};
extern FakeSerial Serial1;
