// The way one axis goes from here to there. Pure, tested on the PC.
//
// The brakes hold the telescope by friction. When a screw changes direction it first winds up
// the metal the other way, and the telescope stays still: the dead zone, 2 to 3 arcminutes, not
// known exactly. So every move ends the same way: coming UP (altitude) or CLOCKWISE (azimuth),
// over more than the dead zone. The error is then the same each time and it cancels out: a small
// correction is a small correction, in both directions, whatever the real dead zone is.
// At the very end the screw turns back a little, to let out the force wound up in it.
//
//   up:    now -> target + relief -> target
//   down:  now -> target + relief - approach -> target + relief -> target
#pragma once
#include <cstdint>
#include <cstdlib>

#include "geometry.h"

namespace hemy {

struct Tuning {
  long approach;  // raw steps of the last way up: more than the largest dead zone
  long relief;    // raw steps turned back at the end: about half of the dead zone
};

struct Path {
  long start = 0;
  long leg[3] = {0, 0, 0};
  int legs = 0;
  long length = 0;   // raw steps the motor makes in all
  long lowest = 0;   // extremes reached by the legs, start not counted
  long highest = 0;
};

// flankUp: the last move ended by coming up, so the screw already leans on that side.
inline Path planPath(long now, long target, bool flankUp, const Tuning &t) {
  Path p;
  p.start = now;
  long loaded = target + t.relief;
  bool direct = (flankUp && target >= now) || loaded - now >= t.approach;
  if (!direct) p.leg[p.legs++] = loaded - t.approach;
  p.leg[p.legs++] = loaded;
  if (t.relief > 0) p.leg[p.legs++] = target;
  long at = now;
  p.lowest = p.highest = p.leg[0];
  for (int i = 0; i < p.legs; ++i) {
    p.length += std::labs(p.leg[i] - at);
    at = p.leg[i];
    if (at < p.lowest) p.lowest = at;
    if (at > p.highest) p.highest = at;
  }
  return p;
}

// What the PC is told while the motor is on its way: from `from` toward `to`, always forward, and
// never quite there before the last leg has ended. The hidden legs move it too, because KStars
// gives up when the position stands still for 3 seconds, and N.I.N.A. after 2.
inline long shownUnits(long from, long to, long done, long length) {
  long span = std::labs(to - from);
  long keep = span / 10;
  if (keep < 4) keep = 4;
  if (keep > 60) keep = 60;
  if (span <= keep || length <= 0) return from;
  if (done < 0) done = 0;
  if (done > length) done = length;
  long shown = static_cast<long>(static_cast<int64_t>(span - keep) * done / length);
  return to >= from ? from + shown : from - shown;
}

}  // namespace hemy
