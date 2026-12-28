#pragma once
#include "esp32.h"
#define U_FLASH 0
struct FakeUpdate {
  std::string data; size_t size = 0;
  bool begin(size_t n, int) { data.clear(); size = n; return n <= 1310720; }
  size_t progress() { return data.size(); }
  size_t write(uint8_t *p, size_t n) { data.append((char *)p, n); return n; }
  void abort() { data.clear(); }
  bool end(bool) { return data.size() == size; }
};
extern FakeUpdate Update;
