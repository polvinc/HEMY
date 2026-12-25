// What the page and the $BASE? command show. Pure, tested on the PC.
#pragma once
#include <cstdio>

namespace hemy {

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
};

inline const char *positionWord(const BaseSnapshot &s) { return s.known ? "known" : s.proposal ? "to-confirm" : "unknown"; }
inline const char *driversWord(const BaseSnapshot &s) {
  return s.drivers == DriverLink::Lost ? "lost" : s.drivers == DriverLink::NotRead ? "not-read" : s.hot ? "hot" : "ok";
}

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

}  // namespace hemy
