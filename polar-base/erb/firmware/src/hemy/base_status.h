// The answers to $BASE? and $BASE?short. Pure, tested on the PC.
#pragma once
#include <cstdio>
#include <initializer_list>

#include "base_rules.h"

namespace hemy {

constexpr unsigned kBaseLineSize = 560;
constexpr unsigned kShortLineSize = 80;  // with the zero at its end: a relay with a small buffer can carry it

enum class DriverLink : unsigned char { Ok, Lost };

// Why no normal move is possible: in full for a person, in one word for a program.
struct Block { const char *text, *word; };

struct BaseSnapshot {
  bool known = false, proposal = false, moving = false, powered = false, startMarks = false, service = false;
  bool hot = false;
  DriverLink drivers = DriverLink::Lost;
  double azDeg = 0, altDeg = 0;          // the position, or the proposal when it is not known
  double marksLatitude = 0;
  double azLo = 0, azHi = 0, altLo = 0, altHi = 0;  // soft limits in force
  int maX = 0, maY = 0;
  long approachX = 0, reliefX = 0, approachY = 0, reliefY = 0;
  const char *why = "";                  // texts of the program only: no quotes, no '|', no '#'
  Block blocked{nullptr, nullptr};
  int rodMm = 0;                         // 0 = never told
};

inline const char *positionWord(const BaseSnapshot &s) { return s.known ? "known" : s.proposal ? "to-confirm" : "unknown"; }
inline const char *driversWord(const BaseSnapshot &s) {
  return s.drivers == DriverLink::Lost ? "lost" : s.hot ? "hot" : "ok";
}

inline const char *motorsWord(const BaseSnapshot &s) { return s.moving ? "moving" : s.powered ? "on" : "off"; }

// The same line as with the E4 board. The gap goes with the altitude. No limits: no rod was told.
inline int formatBaseLine(const BaseSnapshot &s, char *out, size_t len) {
  char rod[8] = "unknown", gap[12] = "-", alt[24] = "none,none";
  if (s.rodMm != 0) std::snprintf(rod, sizeof rod, "%d", s.rodMm);
  if (s.known || s.proposal) std::snprintf(gap, sizeof gap, "%.1f", gapFromLatitude(s.altDeg));
  if (s.rodMm != 0) std::snprintf(alt, sizeof alt, "%.2f,%.2f", s.altLo, s.altHi);
  int n = std::snprintf(out, len,
                        "<BASE|base:light|pos:%s|az:%.4f|alt:%.4f|rod:%s|gap:%s|limits:%.2f,%.2f,%s|marks:%.3f|start:%s|ma:%d,%d|max:%d,%d|"
                        "dead:%ld,%ld,%ld,%ld|motors:%s|drivers:%s|service:%d|why:%s|blocked:%s|>",
                        positionWord(s), s.azDeg, s.altDeg, rod, gap, s.azLo, s.azHi, alt, s.marksLatitude, s.startMarks ? "marks" : "ask",
                        s.maX, s.maY, kMaxAzMa, kMaxAltMa, s.approachX, s.reliefX, s.approachY, s.reliefY,
                        motorsWord(s), driversWord(s), s.service ? 1 : 0, s.why, s.blocked.text ? s.blocked.text : "no");
  return (n < 0 || static_cast<size_t>(n) >= len) ? -1 : n;
}

// For a program that asks every second through the mount: at most 79 characters. rod:0 = never told. Angles with 3 decimals,
// or 2 when a base in a strange place would make the line too long.
inline int formatShortLine(const BaseSnapshot &s, char *out, size_t len) {
  char gap[12] = "-";
  if (s.known || s.proposal) std::snprintf(gap, sizeof gap, "%.1f", gapFromLatitude(s.altDeg));
  for (int decimals : {3, 2}) {
    const int n = std::snprintf(out, len, "<B|pos:%s|az:%.*f|alt:%.*f|rod:%d|gap:%s|run:%s|block:%s|>", positionWord(s), decimals, s.azDeg, decimals, s.altDeg,
                                s.rodMm, gap, motorsWord(s), s.blocked.word ? s.blocked.word : "-");
    if (n > 0 && static_cast<size_t>(n) < len) return n;
  }
  return -1;
}

}  // namespace hemy
