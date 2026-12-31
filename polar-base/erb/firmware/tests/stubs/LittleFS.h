// The file system in the flash memory: files that survive a restart, and a processor that stands still while they are written.
#pragma once
#include <map>

#include <Arduino.h>

void flashWritten();                  // the world looks whether a motor turns
inline std::map<std::string, std::string> g_flash;
inline bool g_flashBroken = false;    // what is written gets lost

class File {
 public:
  File() = default;
  File(const std::string &name, bool writing) : name_(name), open_(true), writing_(writing) { if (!writing) data_ = g_flash[name]; }
  explicit operator bool() const { return open_; }
  size_t size() const { return data_.size(); }
  int read(uint8_t *to, size_t n) { n = std::min(n, data_.size()); std::memcpy(to, data_.data(), n); return static_cast<int>(n); }
  size_t write(const uint8_t *from, size_t n) { data_.append(reinterpret_cast<const char *>(from), n); return n; }
  void close() {
    if (open_ && writing_) { flashWritten(); if (!g_flashBroken) g_flash[name_] = data_; }
    open_ = false;
  }

 private:
  std::string name_, data_;
  bool open_ = false, writing_ = false;
};
struct SimLittleFS {
  bool begin() { return true; }
  File open(const char *name, const char *mode) { return mode[0] == 'w' ? File(name, true) : g_flash.count(name) ? File(name, false) : File(); }
};
inline SimLittleFS LittleFS;
