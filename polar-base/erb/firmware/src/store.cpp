#include "store.h"

#include <LittleFS.h>

#include <cstring>

#include "steps.h"

namespace store {
namespace {

constexpr char kPlace[] = "/place", kSettings[] = "/settings";
static_assert(sizeof(Settings) == 48, "the settings are saved as they are in memory");

uint32_t checkOf(const Settings &s) {
  uint32_t h = 2166136261u;
  const uint8_t *p = reinterpret_cast<const uint8_t *>(&s);
  for (size_t i = 0; i < offsetof(Settings, check); ++i) { h ^= p[i]; h *= 16777619u; }
  return h;
}

bool readFile(const char *name, void *data, size_t n) {
  File f = LittleFS.open(name, "r");
  if (!f) return false;
  const bool ok = f.size() == n && f.read(static_cast<uint8_t *>(data), n) == static_cast<int>(n);
  f.close();
  return ok;
}

bool writeFile(const char *name, const void *data, size_t n) {
  uint8_t there[64];
  auto same = [&] { return readFile(name, there, n) && std::memcmp(there, data, n) == 0; };
  if (same()) return true;
  if (steps::running()) return false;
  File f = LittleFS.open(name, "w");
  if (!f) return false;
  f.write(static_cast<const uint8_t *>(data), n);
  f.close();
  return same();
}

}  // namespace

void begin() { LittleFS.begin(); }  // the first time: makes an empty file system

void readPlace(hemy::RestRecord &r) {
  hemy::RestRecord in;
  if (readFile(kPlace, &in, sizeof in)) r = in;
}

void readSettings(Settings &s) {
  Settings in;
  if (readFile(kSettings, &in, sizeof in) && in.magic == s.magic && in.check == checkOf(in)) s = in;
}

bool savePlace(const hemy::RestRecord &r) { return writeFile(kPlace, &r, sizeof r); }

bool saveSettings(Settings s) {
  s.check = checkOf(s);
  return writeFile(kSettings, &s, sizeof s);
}

}  // namespace store
