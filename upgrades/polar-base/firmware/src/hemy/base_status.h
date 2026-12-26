// What the page and the $BASE? command show. Pure, tested on the PC.
#pragma once
#include <cstdio>

#include "base_rules.h"

namespace hemy {

// Room for the two answers below.
constexpr unsigned kBaseLineSize = kLight ? 560 : 480, kBaseJsonSize = kLight ? 720 : 640;

enum class DriverLink : unsigned char { NotRead, Ok, Lost };

struct BaseSnapshot {
  bool known = false, proposal = false, moving = false, powered = false, heavy = false, startMarks = false, service = false;
  bool hot = false;
  DriverLink drivers = DriverLink::NotRead;
  double azDeg = 0, altDeg = 0;          // the position, or the proposal when it is not known
  double marksLatitude = 0;
  double azLo = 0, azHi = 0, altLo = 0, altHi = 0;  // soft limits in force
  int maX = 0, maY = 0;
  long approachX = 0, reliefX = 0, approachY = 0, reliefY = 0;
  const char *why = "";                  // texts of the program only: no quotes, no '|'
  const char *blocked = nullptr;
  int rodMm = 0;                         // light base only: 0 = never told
  bool azByHand = false;                 // light base only: too low for the azimuth motor
};

inline const char *positionWord(const BaseSnapshot &s) { return s.known ? "known" : s.proposal ? "to-confirm" : "unknown"; }
inline const char *driversWord(const BaseSnapshot &s) {
  return s.drivers == DriverLink::Lost ? "lost" : s.drivers == DriverLink::NotRead ? "not-read" : s.hot ? "hot" : "ok";
}

#if HEMY_BASE_LIGHT
// The light base has no load setting. It adds the rod, the gap that goes with the altitude, and the
// maximum of the currents. An axis without limits is an axis that its motor must not turn.
inline int formatBaseLine(const BaseSnapshot &s, char *out, size_t len) {
  char rod[8] = "unknown", gap[12] = "-", az[24] = "none,none", alt[24] = "none,none";
  if (s.rodMm != 0) std::snprintf(rod, sizeof rod, "%d", s.rodMm);
  if (s.known || s.proposal) std::snprintf(gap, sizeof gap, "%.1f", gapFromLatitude(s.altDeg));
  if (!s.azByHand) std::snprintf(az, sizeof az, "%.2f,%.2f", s.azLo, s.azHi);
  if (altMotorAllowed(s.rodMm)) std::snprintf(alt, sizeof alt, "%.2f,%.2f", s.altLo, s.altHi);
  int n = std::snprintf(out, len,
                        "<BASE|base:light|pos:%s|az:%.4f|alt:%.4f|rod:%s|gap:%s|limits:%s,%s|marks:%.3f|start:%s|ma:%d,%d|max:%d,%d|"
                        "dead:%ld,%ld,%ld,%ld|motors:%s|drivers:%s|service:%d|why:%s|blocked:%s|>",
                        positionWord(s), s.azDeg, s.altDeg, rod, gap, az, alt, s.marksLatitude, s.startMarks ? "marks" : "ask",
                        s.maX, s.maY, kMaxAzMa, kMaxAltMa, s.approachX, s.reliefX, s.approachY, s.reliefY,
                        s.moving ? "moving" : s.powered ? "on" : "off", driversWord(s), s.service ? 1 : 0, s.why, s.blocked ? s.blocked : "no");
  return (n < 0 || static_cast<size_t>(n) >= len) ? -1 : n;
}

inline int formatBaseJson(const BaseSnapshot &s, char *out, size_t len) {
  char gap[12] = "null", azLo[12] = "null", azHi[12] = "null", altLo[12] = "null", altHi[12] = "null";
  if (s.known || s.proposal) std::snprintf(gap, sizeof gap, "%.1f", gapFromLatitude(s.altDeg));
  if (!s.azByHand) { std::snprintf(azLo, sizeof azLo, "%.2f", s.azLo); std::snprintf(azHi, sizeof azHi, "%.2f", s.azHi); }
  if (altMotorAllowed(s.rodMm)) { std::snprintf(altLo, sizeof altLo, "%.2f", s.altLo); std::snprintf(altHi, sizeof altHi, "%.2f", s.altHi); }
  int n = std::snprintf(out, len,
                        "{\"base\":\"light\",\"pos\":\"%s\",\"az\":%.4f,\"alt\":%.4f,\"rod\":%d,\"gap\":%s,\"azLo\":%s,\"azHi\":%s,\"altLo\":%s,\"altHi\":%s,"
                        "\"marks\":%.3f,\"start\":\"%s\",\"maX\":%d,\"maY\":%d,\"maxX\":%d,\"maxY\":%d,\"motors\":\"%s\",\"drivers\":\"%s\",\"service\":%s,"
                        "\"why\":\"%s\",\"blocked\":\"%s\"}",
                        positionWord(s), s.azDeg, s.altDeg, s.rodMm, gap, azLo, azHi, altLo, altHi, s.marksLatitude, s.startMarks ? "marks" : "ask",
                        s.maX, s.maY, kMaxAzMa, kMaxAltMa, s.moving ? "moving" : s.powered ? "on" : "off", driversWord(s),
                        s.service ? "true" : "false", s.why, s.blocked ? s.blocked : "");
  return (n < 0 || static_cast<size_t>(n) >= len) ? -1 : n;
}
#else
inline int formatBaseLine(const BaseSnapshot &s, char *out, size_t len) {
  int n = std::snprintf(out, len,
                        "<BASE|pos:%s|az:%.4f|alt:%.4f|limits:%.2f,%.2f,%.2f,%.2f|marks:%.3f|start:%s|load:%s|ma:%d,%d|dead:%ld,%ld,%ld,%ld|"
                        "motors:%s|drivers:%s|service:%d|why:%s|blocked:%s|>",
                        positionWord(s), s.azDeg, s.altDeg, s.azLo, s.azHi, s.altLo, s.altHi, s.marksLatitude, s.startMarks ? "marks" : "ask",
                        s.heavy ? "heavy" : "light", s.maX, s.maY, s.approachX, s.reliefX, s.approachY, s.reliefY,
                        s.moving ? "moving" : s.powered ? "on" : "off", driversWord(s), s.service ? 1 : 0, s.why, s.blocked ? s.blocked : "no");
  return (n < 0 || static_cast<size_t>(n) >= len) ? -1 : n;
}

inline int formatBaseJson(const BaseSnapshot &s, char *out, size_t len) {
  int n = std::snprintf(out, len,
                        "{\"pos\":\"%s\",\"az\":%.4f,\"alt\":%.4f,\"azLo\":%.2f,\"azHi\":%.2f,\"altLo\":%.2f,\"altHi\":%.2f,\"marks\":%.3f,"
                        "\"start\":\"%s\",\"load\":\"%s\",\"maX\":%d,\"maY\":%d,\"motors\":\"%s\",\"drivers\":\"%s\",\"service\":%s,\"why\":\"%s\",\"blocked\":\"%s\"}",
                        positionWord(s), s.azDeg, s.altDeg, s.azLo, s.azHi, s.altLo, s.altHi, s.marksLatitude, s.startMarks ? "marks" : "ask",
                        s.heavy ? "heavy" : "light", s.maX, s.maY, s.moving ? "moving" : s.powered ? "on" : "off", driversWord(s),
                        s.service ? "true" : "false", s.why, s.blocked ? s.blocked : "");
  return (n < 0 || static_cast<size_t>(n) >= len) ? -1 : n;
}
#endif

}  // namespace hemy
