// The flash memory of the board: kept while the simulated board restarts.
#pragma once
#include <cstring>
#include <map>
#include <string>
#include "Arduino.h"
inline std::map<std::string, std::string> g_flash;
inline int g_flashWrites = 0;
class Preferences {
 public:
  bool begin(const char *ns, bool) { ns_ = std::string(ns) + "/"; return true; }
  template <typename T> T get(const char *k, T d) { auto i = g_flash.find(ns_ + k); if (i == g_flash.end() || i->second.size() != sizeof(T)) return d; T v; std::memcpy(&v, i->second.data(), sizeof v); return v; }
  template <typename T> void put(const char *k, T v) { g_flash[ns_ + k] = std::string((const char *)&v, sizeof v); ++g_flashWrites; }
  double getDouble(const char *k, double d) { return get(k, d); }
  bool getBool(const char *k, bool d) { return get(k, d); }
  int getInt(const char *k, int d) { return get(k, d); }
  void putDouble(const char *k, double v) { put(k, v); }
  void putBool(const char *k, bool v) { put(k, v); }
  void putInt(const char *k, int v) { put(k, v); }
  size_t getBytes(const char *k, void *o, size_t n) { auto i = g_flash.find(ns_ + k); if (i == g_flash.end() || i->second.size() > n) return 0; std::memcpy(o, i->second.data(), i->second.size()); return i->second.size(); }
  void putBytes(const char *k, const void *d, size_t n) { g_flash[ns_ + k] = std::string((const char *)d, n); ++g_flashWrites; }
 private:
  std::string ns_;
};
