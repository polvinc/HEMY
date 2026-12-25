// Small rules of the HEMY base. Pure, tested on the PC.
#pragma once
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <initializer_list>

#include "axis_path.h"
#include "position_policy.h"

namespace hemy {

constexpr int kMinRunMa = 400, kMaxRunMa = 1500, kHoldPercent = 10, kMicrosteps = 16;
constexpr int kServiceMa = 600;
constexpr long kMaxApproach = 3000;            // raw steps: with more, a correction of both axes takes longer than KStars allows
constexpr double kServiceTurnMax = 3.0;       // turns of the wheel in one command
constexpr float kServiceRawSpeed = 500;       // raw steps per second

// The load decides the current and the friction of the arc brake.
struct LoadSetting { int runMa; Tuning az, alt; };
inline LoadSetting loadSetting(bool heavy) {
  return heavy ? LoadSetting{1400, {900, 190}, {2000, 430}} : LoadSetting{1000, {900, 190}, {1400, 320}};
}
inline bool validTuning(long approach, long relief) {
  return relief >= 0 && relief <= 1000 && approach >= 200 && approach <= kMaxApproach && approach >= relief + 100;
}

// KStars and N.I.N.A. send their own motor settings at each connection, 600 mA by default. The
// board keeps its own: those commands are acknowledged and not applied, as the protocol allows.
// Returns nullptr when the line is not a motor setting.
inline const char *hostDriverReply(const char *line) {
  if (line == nullptr || line[0] == 0 || line[1] == 0) return nullptr;
  char type = static_cast<char>(line[0] & ~0x20), axis = static_cast<char>(line[1] & ~0x20);
  if ((type != 'C' && type != 'H' && type != 'S') || (axis != 'X' && axis != 'Y')) return nullptr;
  char *end = nullptr;
  long value = std::strtol(line + 2, &end, 10);
  if (end == line + 2 || *end != 0 || value < 0) return "error: not a number";
  if (type == 'C' && value > kMaxRunMa) return "error: more than 1500 mA is refused";
  return "ok";
}

// OAPA answers "ok" to what it does not know, and takes any other word in C, H or S for a setting of
// the altitude motor: the word "stop" did not stop, it changed the microsteps. Here only real orders pass.
enum class LineKind { Order, Stop, Unknown };
inline LineKind lineKind(const char *line) {
  if (line[0] == '$' || line[0] == '?') return LineKind::Order;
  if (line[0] == '!') return LineKind::Stop;
  for (const char *word : {"stop", "halt", "abort"}) {
    size_t i = 0;
    while (word[i] != 0 && (line[i] | 0x20) == word[i]) ++i;
    if (word[i] == 0 && line[i] == 0) return LineKind::Stop;
  }
  char axis = static_cast<char>(line[0] & ~0x20);
  bool number = line[0] != 0 && (line[1] == '-' || (line[1] >= '0' && line[1] <= '9'));
  return (axis == 'X' || axis == 'Y') && number ? LineKind::Order : LineKind::Unknown;
}

// A move that the PC asked for must not outlive the PC.
class LinkGuard {
 public:
  static constexpr uint32_t kSilenceMs = 5000;
  void moveAsked(uint32_t silenceMs = kSilenceMs) { armed_ = true; silenceMs_ = silenceMs; }
  void heard(uint32_t nowMs) { heardMs_ = nowMs; }
  bool mustStop(uint32_t nowMs, bool moving) {
    if (!moving) armed_ = false;
    if (!armed_ || static_cast<uint32_t>(nowMs - heardMs_) < silenceMs_) return false;
    armed_ = false;
    return true;
  }
  // The link was closed: no need to wait for the silence.
  bool closed(bool moving) { bool stop = armed_ && moving; armed_ = false; return stop; }

 private:
  bool armed_ = false;
  uint32_t heardMs_ = 0, silenceMs_ = kSilenceMs;
};

// $BASE=... : the commands of this base, from USB, from the network link or from its page.
enum class BaseVerb {
  Invalid, Middle, Set, Confirm, Forget, Start, Latitude, Load, Current, Tuning, Invert, Service, Turn, Motor, WifiOn, WifiOff, WifiJoin
};
struct BaseCommand {
  BaseVerb verb = BaseVerb::Invalid;
  char axis = 0;             // 'X' azimuth, 'Y' altitude
  double a = 0, b = 0;
  bool hasA = false;
  bool on = false;
  char ssid[33] = "", password[64] = "";
  const char *error = "unknown command of the base";
};

namespace detail {
// Splits "a,b,c" in place; returns the number of fields.
inline int split(char *text, char *fields[], int max) {
  int n = 0;
  char *p = text;
  while (n < max) {
    fields[n++] = p;
    p = std::strchr(p, ',');
    if (p == nullptr) return n;
    *p++ = 0;
  }
  return max + 1;  // too many
}
inline bool number(const char *text, double &out) {
  char *end = nullptr;
  out = std::strtod(text, &end);
  return end != text && *end == 0 && std::isfinite(out);
}
inline char axisOf(const char *text) {
  if (std::strcmp(text, "x") == 0 || std::strcmp(text, "X") == 0 || std::strcmp(text, "az") == 0) return 'X';
  if (std::strcmp(text, "y") == 0 || std::strcmp(text, "Y") == 0 || std::strcmp(text, "alt") == 0) return 'Y';
  return 0;
}
}  // namespace detail

// text: what follows "$BASE=".
inline BaseCommand parseBaseCommand(const char *text) {
  BaseCommand c;
  if (std::strncmp(text, "wifi-join,", 10) == 0) {  // the name may hold anything but a comma, the password anything
    const char *name = text + 10, *comma = std::strchr(name, ',');
    size_t n = comma ? static_cast<size_t>(comma - name) : std::strlen(name);
    size_t p = comma ? std::strlen(comma + 1) : 0;
    c.error = "network name 1 to 32 characters, password empty or 8 to 63";
    if (n < 1 || n > 32 || (p != 0 && (p < 8 || p > 63))) return c;
    std::memcpy(c.ssid, name, n);
    if (p) std::memcpy(c.password, comma + 1, p + 1);
    c.verb = BaseVerb::WifiJoin;
    return c;
  }
  char copy[64];
  if (std::strlen(text) >= sizeof copy) return c;
  std::strcpy(copy, text);
  char *f[4];
  int n = detail::split(copy, f, 4);
  auto is = [&](const char *word, int fields) { return n == fields && std::strcmp(f[0], word) == 0; };

  if (is("middle", 1)) { c.verb = BaseVerb::Middle; return c; }
  if (is("middle", 2) || is("latitude", 2)) {
    c.error = "latitude from 20 to 65 degrees, without sign";
    if (!detail::number(f[1], c.a) || c.a < kMarksLatitudeMin || c.a > kMarksLatitudeMax) return c;
    c.hasA = true;
    c.verb = f[0][0] == 'm' ? BaseVerb::Middle : BaseVerb::Latitude;
    return c;
  }
  if (is("set", 3)) {
    c.error = "azimuth -8 to 8 and altitude 20 to 65 degrees";
    if (!detail::number(f[1], c.a) || !detail::number(f[2], c.b) || std::fabs(c.a) > 8 || c.b < 20 || c.b > 65) return c;
    c.verb = BaseVerb::Set;
    return c;
  }
  if (is("confirm", 1)) { c.verb = BaseVerb::Confirm; return c; }
  if (is("forget", 1)) { c.verb = BaseVerb::Forget; return c; }
  if (is("start", 2)) {
    c.error = "start is marks or ask";
    c.on = std::strcmp(f[1], "marks") == 0;
    if (c.on || std::strcmp(f[1], "ask") == 0) c.verb = BaseVerb::Start;
    return c;
  }
  if (is("load", 2)) {
    c.error = "load is light or heavy";
    c.on = std::strcmp(f[1], "heavy") == 0;
    if (c.on || std::strcmp(f[1], "light") == 0) c.verb = BaseVerb::Load;
    return c;
  }
  if (is("current", 3)) {
    c.error = "current from 400 to 1500 mA";
    if (!detail::number(f[1], c.a) || !detail::number(f[2], c.b)) return c;
    if (c.a < kMinRunMa || c.a > kMaxRunMa || c.b < kMinRunMa || c.b > kMaxRunMa) return c;
    c.verb = BaseVerb::Current;
    return c;
  }
  if (is("deadzone", 4)) {
    c.error = "deadzone,<axis>,<approach 200 to 3000>,<relief 0 to 1000>, approach at least 100 above relief";
    c.axis = detail::axisOf(f[1]);
    if (!c.axis || !detail::number(f[2], c.a) || !detail::number(f[3], c.b)) return c;
    if (std::fabs(c.a) > 1e6 || std::fabs(c.b) > 1e6 || !validTuning(std::lround(c.a), std::lround(c.b))) return c;
    c.verb = BaseVerb::Tuning;
    return c;
  }
  if (is("invert", 3)) {
    c.error = "invert,<axis>,0 or 1";
    c.axis = detail::axisOf(f[1]);
    c.on = std::strcmp(f[2], "1") == 0;
    if (c.axis && (c.on || std::strcmp(f[2], "0") == 0)) c.verb = BaseVerb::Invert;
    return c;
  }
  if (is("service", 2) || is("service", 3)) {
    c.error = "service,on or service,off";
    c.on = std::strcmp(f[1], "on") == 0;
    if (!c.on && std::strcmp(f[1], "off") != 0) return c;
    c.a = kServiceMa;
    if (n == 3 && (!detail::number(f[2], c.a) || c.a < kMinRunMa || c.a > kMaxRunMa)) { c.error = "current from 400 to 1500 mA"; return c; }
    c.verb = BaseVerb::Service;
    return c;
  }
  if (is("turn", 3) || is("motor", 3)) {
    bool motor = f[0][0] == 'm';
    c.error = motor ? "motor,<axis>,<turns>, 10 turns at most" : "turn,<axis>,<turns of the wheel>, 3 at most";
    c.axis = detail::axisOf(f[1]);
    if (!c.axis || !detail::number(f[2], c.a) || c.a == 0 || std::fabs(c.a) > (motor ? 10.0 : kServiceTurnMax)) return c;
    c.verb = motor ? BaseVerb::Motor : BaseVerb::Turn;
    return c;
  }
  if (is("wifi", 2)) {
    c.error = "wifi is on or off";
    if (std::strcmp(f[1], "on") == 0) c.verb = BaseVerb::WifiOn;
    if (std::strcmp(f[1], "off") == 0) c.verb = BaseVerb::WifiOff;
    return c;
  }
  return c;
}

}  // namespace hemy
