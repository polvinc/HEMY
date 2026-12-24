// Do we still know where the base is after a power-up? Pure, tested on the PC.
//
// The board only counts steps. It writes its count in memory each time the motors stop, and a
// "moving" mark before each start. The count is still good after a restart of the board alone
// (opening the USB port does that). It proves nothing after a power cut, because the wheels may
// have been turned by hand meanwhile.
#pragma once
#include <cmath>
#include <cstdint>

#include "geometry.h"

namespace hemy {

struct RestRecord {  // saved in flash
  uint32_t magic = 0;
  int32_t rawAz = 0, rawAlt = 0;
  uint8_t atRest = 0, known = 0;
  uint8_t lost = 0;    // lost during a move: the marks setting is not enough, the owner must look
  uint8_t unused = 0;
  uint32_t check = 0;
};
constexpr uint32_t kRecordMagic = 0x48454D32;

inline uint32_t recordCheck(const RestRecord &r) {
  uint32_t h = 2166136261u;
  auto add = [&h](uint32_t v) { for (int i = 0; i < 4; ++i) { h ^= (v >> (8 * i)) & 0xFF; h *= 16777619u; } };
  add(r.magic);
  add(static_cast<uint32_t>(r.rawAz));
  add(static_cast<uint32_t>(r.rawAlt));
  add(static_cast<uint32_t>(r.atRest | r.known << 8 | r.lost << 16));
  return h;
}
inline RestRecord makeRecord(long rawAz, long rawAlt, bool atRest, bool known, bool lost = false) {
  RestRecord r;
  r.magic = kRecordMagic;
  r.rawAz = static_cast<int32_t>(rawAz);
  r.rawAlt = static_cast<int32_t>(rawAlt);
  r.atRest = atRest;
  r.known = known;
  r.lost = lost;
  r.check = recordCheck(r);
  return r;
}
inline bool recordValid(const RestRecord &r) { return r.magic == kRecordMagic && r.check == recordCheck(r); }

struct BootInputs {
  RestRecord record;
  bool driversAnswer = false;    // both drivers can be read
  bool powerKept = false;        // and both say that they never lost their 12 V since the last start
  bool startOnMarks = false;     // the owner's setting: "I put the base on its marks before I switch on"
  double marksLatitude = 0;      // 0 = never told
};

struct BootPosition {
  bool known = false;
  bool proposal = false;         // not known, but the saved position may be confirmed
  long rawAz = 0, rawAlt = 0;
  double marginAz = 0, marginAlt = 0;  // degrees taken off the soft limits
  const char *why = "";
};

constexpr double kMarksToleranceDeg = 2.0;
constexpr double kMarksLatitudeMin = 20.0, kMarksLatitudeMax = 65.0;

inline BootPosition decideBoot(const BootInputs &in) {
  BootPosition out;
  bool valid = recordValid(in.record);
  bool usable = valid && in.record.known && in.record.atRest;
  if (usable) {
    out.rawAz = in.record.rawAz;
    out.rawAlt = in.record.rawAlt;
  }
  if (usable && in.driversAnswer && in.powerKept) {
    out.known = true;
    out.why = "read back, the 12 V was never cut";
    return out;
  }
  if (valid && (!in.record.atRest || in.record.lost)) {
    out.why = "lost during a move: look where the base is";
    return out;
  }
  if (in.startOnMarks && in.marksLatitude >= kMarksLatitudeMin && in.marksLatitude <= kMarksLatitudeMax) {
    if (usable) {
      // Two places are possible: on the marks, or where the last move ended if nobody touched it.
      double az = std::fabs(azDegrees(out.rawAz)), alt = std::fabs(altDegrees(out.rawAlt) - in.marksLatitude);
      if (az > kMarksToleranceDeg || alt > kMarksToleranceDeg) {
        out.proposal = true;
        out.why = "the last position is too far from the marks";
        return out;
      }
      out.marginAz = az;
      out.marginAlt = alt;
    }
    out.known = true;
    out.rawAz = 0;
    out.rawAlt = std::lround(altRaw(in.marksLatitude));
    out.why = "taken as on its marks";
    return out;
  }
  out.proposal = usable;
  out.why = usable ? "to be confirmed after a power-up" : "never told";
  return out;
}

}  // namespace hemy
