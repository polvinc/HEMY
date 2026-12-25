#pragma once
#include "Arduino.h"
#define WL_CONNECTED 3
struct IPAddress { String toString() const { return "10.0.0.2"; } };
struct FakeLink { std::string toBoard, fromBoard; bool open = false, pending = false, full = false; };
inline FakeLink g_tcp;
class WiFiClient {
 public:
  bool ok = false;
  explicit operator bool() { return ok; }
  bool connected() { return ok && g_tcp.open; }
  void stop() { ok = false; g_tcp.open = false; }
  void setNoDelay(bool) {}
  int fd() { return 7; }
  IPAddress remoteIP() { return {}; }
  int available() { return ok ? g_tcp.toBoard.size() : 0; }
  int read() { char c = g_tcp.toBoard[0]; g_tcp.toBoard.erase(0, 1); return c; }
};
class WiFiServer {
 public:
  explicit WiFiServer(uint16_t) {}
  void begin() {}
  void setNoDelay(bool) {}
  bool hasClient() { return g_tcp.pending; }
  WiFiClient available() { g_tcp.pending = false; WiFiClient c; c.ok = true; return c; }
};
inline int g_wifi = WL_CONNECTED;
struct FakeWiFi { int status() { return g_wifi; } String macAddress() { return "A1:B2:C3:D4:E5:F6"; } };
inline FakeWiFi WiFi;
