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

// A text put together by the compiler, so that the numbers in it are always those of the rules.
struct Text {
  char s[112] = {};
  int n = 0;
  constexpr void add(const char *t) { while (*t != 0) s[n++] = *t++; }
  constexpr void add(double v) {  // one decimal at most
    if (v < 0) { s[n++] = '-'; v = -v; }
    long tenths = static_cast<long>(v * 10 + 0.5), whole = tenths / 10, scale = 1;
    while (whole / scale >= 10) scale *= 10;
    for (; scale > 0; scale /= 10) s[n++] = static_cast<char>('0' + whole / scale % 10);
    if (tenths % 10 != 0) { s[n++] = '.'; s[n++] = static_cast<char>('0' + tenths % 10); }
  }
};
template <class... Parts> constexpr Text text(Parts... parts) { Text t; (t.add(parts), ...); return t; }

constexpr int kMinRunMa = 400, kHoldPercent = 10, kMicrosteps = 16;
#if HEMY_BASE_LIGHT
// Fixed maximum of each motor: chosen from the force when it runs into a metal stop, not from its label. Calculated for
// motors of 0.42 to 0.45 N.m at 1.5 A: with another torque per ampere, calculate it again.
constexpr int kMaxAzMa = 1100, kMaxAltMa = 1350;
#else
constexpr int kMaxRunMa = 1500, kMaxAzMa = kMaxRunMa, kMaxAltMa = kMaxRunMa;
#endif
constexpr int kMaxServiceMa = kMaxAzMa < kMaxAltMa ? kMaxAzMa : kMaxAltMa;  // one value for both motors
constexpr int maxRunMa(AxisId axis) { return axis == AxisId::Az ? kMaxAzMa : kMaxAltMa; }
constexpr int kServiceMa = 600;
// Raw steps. With more, a correction of both axes takes longer than KStars allows.
#if HEMY_BASE_LIGHT
constexpr long kMaxApproach = 4000;            // its azimuth screw can have more play: 28 arcmin are 2720 steps
#else
constexpr long kMaxApproach = 3000;
#endif
constexpr double kServiceTurnMax = 3.0;       // turns of the wheel in one command
constexpr float kServiceRawSpeed = 500;       // raw steps per second

struct MotorSettings { int maX, maY; Tuning az, alt; };
#if HEMY_BASE_LIGHT
// One setting for every telescope. ASSUMED: the dead zone, in arcminutes, is calculated and was never measured.
// azimuth: 7 typical and 13 at worst with the second nut set, 10 of it wind-up. 26 when this nut has come loose: the approach is
// longer. Only a loose nut and springs of the cheek that open at the same time (6 more) can pass it: both are faults of the base.
// The move back lets out the wind-up only: more, and a screw with play would stand free inside it.
// altitude: springs take out the play, about 0.3 is left. Nothing is wound up, so no move back.
constexpr double kAzApproachArcmin = 30.0, kAzReliefArcmin = 0.8, kAltApproachArcmin = 1.6, kAltReliefArcmin = 0.0;
inline MotorSettings motorDefaults(bool = false) {
  double az = rawPerUnit(AxisId::Az, 0) * kUnitsPerArcmin;
  double alt = rawPerUnit(AxisId::Alt, std::lround(geo::kAltZeroDeg * kUnitsPerDegree)) * kUnitsPerArcmin;
  return {1000, 1200, {std::lround(kAzApproachArcmin * az), std::lround(kAzReliefArcmin * az)},
          {std::lround(kAltApproachArcmin * alt), std::lround(kAltReliefArcmin * alt)}};
}
#else
// The load decides the current and the friction of the arc brake.
struct LoadSetting { int runMa; Tuning az, alt; };
inline LoadSetting loadSetting(bool heavy) {
  return heavy ? LoadSetting{1400, {900, 190}, {2000, 430}} : LoadSetting{1000, {900, 190}, {1400, 320}};
}
inline MotorSettings motorDefaults(bool heavy) {
  LoadSetting l = loadSetting(heavy);
  return {l.runMa, l.runMa, l.az, l.alt};
}
#endif
constexpr long kMinApproach = 200, kMaxRelief = 1000, kMinWayBack = 100;
inline bool validTuning(long approach, long relief) {
  return relief >= 0 && relief <= kMaxRelief && approach >= kMinApproach && approach <= kMaxApproach && approach >= relief + kMinWayBack;
}

// Why an order or a move is refused.
inline constexpr Text kTooMuchAz = text("error: more than ", kMaxAzMa, " mA is refused"), kTooMuchAlt = text("error: more than ", kMaxAltMa, " mA is refused");
inline constexpr Text kLatitudeError = text("latitude from ", kMarksLatitudeMin, " to ", kMarksLatitudeMax, " degrees, without sign");
inline constexpr Text kSetError = text("azimuth ", -kAzTellMaxDeg, " to ", kAzTellMaxDeg, " and altitude ", kMarksLatitudeMin, " to ", kMarksLatitudeMax, " degrees");
inline constexpr Text kCurrentError = kMaxAzMa == kMaxAltMa ? text("current from ", kMinRunMa, " to ", kMaxAzMa, " mA")
                                                           : text("current: azimuth ", kMinRunMa, " to ", kMaxAzMa, " mA, altitude ", kMinRunMa, " to ", kMaxAltMa, " mA");
inline constexpr Text kServiceError = text("current from ", kMinRunMa, " to ", kMaxServiceMa, " mA");
inline constexpr Text kDeadzoneError = text("deadzone,<axis>,<approach ", kMinApproach, " to ", kMaxApproach, ">,<relief 0 to ", kMaxRelief, ">, approach at least ", kMinWayBack, " above relief");
inline constexpr Text kTurnError = text("turn,<axis>,<turns of the wheel>, ", kServiceTurnMax, " at most");
#if HEMY_BASE_LIGHT
inline constexpr Text kRodError = text("rod is ", kRods[0].mm, ", ", kRods[1].mm, " or ", kRods[2].mm, " (the rod is ", kRodTopMm, " mm longer)");
inline constexpr Text kRodUnknown = text("rod not known: send rod,", kRods[0].mm, " or rod,", kRods[1].mm, " or rod,", kRods[2].mm);
inline constexpr Text kRodByHand = text("altitude: by hand only with this rod, take its motor off");
inline constexpr Text kAzByHand = text("azimuth: by hand only below ", kAzMotorFromDeg, " degrees, take its motor off");
inline constexpr Text kPositionUnknown = text("position unknown: azimuth to its middle, then send gap,MM,middle");
// No latitude as an example: it may be impossible with the rod in use.
inline constexpr Text kNoMarksMiddle = text("no place was told for this rod: send gap,MM,middle first"), kNoMarksStart = kNoMarksMiddle;
inline constexpr Text kPositionToConfirm = text("position to confirm after a power-up: send GAP or CONFIRM");
#else
inline constexpr Text kPositionUnknown = text("position unknown: put the base on its marks, then send MIDDLE");
inline constexpr Text kNoMarksMiddle = text("say the latitude once: middle,48.5"), kNoMarksStart = text("say the latitude first: latitude,48.5");
inline constexpr Text kPositionToConfirm = text("position to confirm after a power-up: send MIDDLE or CONFIRM");
#endif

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
  if (type == 'C' && value > maxRunMa(axis == 'X' ? AxisId::Az : AxisId::Alt)) return axis == 'X' ? kTooMuchAz.s : kTooMuchAlt.s;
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
  Invalid, Middle, Set, Confirm, Forget, Start, Latitude, Load, Current, Tuning, Invert, Service, Turn, Motor, WifiOn, WifiOff, WifiJoin,
  Rod, Gap  // light base only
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
    c.error = kLatitudeError.s;
    if (!detail::number(f[1], c.a) || c.a < kMarksLatitudeMin || c.a > kMarksLatitudeMax) return c;
    c.hasA = true;
    c.verb = f[0][0] == 'm' ? BaseVerb::Middle : BaseVerb::Latitude;
    return c;
  }
  if (is("set", 3)) {
    c.error = kSetError.s;
    if (!detail::number(f[1], c.a) || !detail::number(f[2], c.b) || std::fabs(c.a) > kAzTellMaxDeg || c.b < kMarksLatitudeMin || c.b > kMarksLatitudeMax) return c;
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
#if HEMY_BASE_LIGHT
  if (is("rod", 2)) {
    c.error = kRodError.s;
    if (!detail::number(f[1], c.a) || c.a != std::floor(c.a) || c.a < 0 || c.a > 1000 || rodOf(static_cast<int>(c.a)) == nullptr) return c;
    c.verb = BaseVerb::Rod;
    return c;
  }
  if (is("gap", 2) || is("gap", 3)) {  // which gaps are possible depends on the rod: see base_service
    c.error = "gap,MM or gap,MM,middle: MM is the distance from the nut under the bar to the yoke, in mm";
    c.on = n == 3;
    if (!detail::number(f[1], c.a) || c.a < 0 || c.a > 100 || (c.on && std::strcmp(f[2], "middle") != 0)) return c;
    c.verb = BaseVerb::Gap;
    return c;
  }
  if (is("load", 2)) { c.error = "this base has no load setting"; return c; }
#else
  if (is("load", 2)) {
    c.error = "load is light or heavy";
    c.on = std::strcmp(f[1], "heavy") == 0;
    if (c.on || std::strcmp(f[1], "light") == 0) c.verb = BaseVerb::Load;
    return c;
  }
#endif
  if (is("current", 3)) {
    c.error = kCurrentError.s;
    if (!detail::number(f[1], c.a) || !detail::number(f[2], c.b)) return c;
    if (c.a < kMinRunMa || c.a > kMaxAzMa || c.b < kMinRunMa || c.b > kMaxAltMa) return c;
    c.verb = BaseVerb::Current;
    return c;
  }
  if (is("deadzone", 4)) {
    c.error = kDeadzoneError.s;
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
    if (n == 3 && (!detail::number(f[2], c.a) || c.a < kMinRunMa || c.a > kMaxServiceMa)) { c.error = kServiceError.s; return c; }
    c.verb = BaseVerb::Service;
    return c;
  }
  if (is("turn", 3) || is("motor", 3)) {
    bool motor = f[0][0] == 'm';
    c.error = motor ? "motor,<axis>,<turns>, 10 turns at most" : kTurnError.s;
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
