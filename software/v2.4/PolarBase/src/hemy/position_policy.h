// Do we still know where the base is after a power-up? Pure, tested on the PC.
//
// The board only counts steps. It writes its count in memory each time the motors stop, and a
// "moving" mark before each start. The count is still good after a restart of the board alone
// (opening the USB port does that). It proves nothing after a power cut, because the wheels may
// have been turned by hand meanwhile.
//
// The answer to that question is written in memory too. The drivers report a power cut only once,
// so without it a second restart would take an unanswered question for a known position.
#pragma once
#include <cmath>
#include <cstdint>

#include "geometry.h"

namespace hemy {

enum class Place : uint8_t {
  Unknown = 0,    // only the owner can say it
  Known = 1,
  ToConfirm = 2,  // a power-up came after it, and the owner has not answered yet
};

struct RestRecord {  // saved in flash
  uint32_t magic = 0;
  int32_t rawAz = 0, rawAlt = 0;
  uint8_t atRest = 0;
  Place place = Place::Unknown;
  uint16_t marginAz = 0, marginAlt = 0;  // hundredths of a degree taken off the soft limits
  uint16_t unused = 0;
  uint32_t check = 0;
};
static_assert(sizeof(RestRecord) == 24, "the record is saved as it is in memory");
constexpr uint32_t kRecordMagic = 0x48454D33;

inline uint32_t recordCheck(const RestRecord &r) {
  uint32_t h = 2166136261u;
  auto add = [&h](uint32_t v) { for (int i = 0; i < 4; ++i) { h ^= (v >> (8 * i)) & 0xFF; h *= 16777619u; } };
  add(r.magic);
  add(static_cast<uint32_t>(r.rawAz));
  add(static_cast<uint32_t>(r.rawAlt));
  add(r.atRest | static_cast<uint32_t>(r.place) << 8);
  add(r.marginAz | static_cast<uint32_t>(r.marginAlt) << 16);
  return h;
}
inline uint16_t packMargin(double deg) {  // to the nearest: rounding up would add a little at each power-up
  double h = std::round(deg * 100);
  return h <= 0 ? 0 : h >= 65535 ? 65535 : static_cast<uint16_t>(h);
}
inline RestRecord makeRecord(long rawAz, long rawAlt, bool atRest, Place place, double marginAz = 0, double marginAlt = 0) {
  RestRecord r;
  r.magic = kRecordMagic;
  r.rawAz = static_cast<int32_t>(rawAz);
  r.rawAlt = static_cast<int32_t>(rawAlt);
  r.atRest = atRest;
  r.place = place;
  r.marginAz = packMargin(marginAz);
  r.marginAlt = packMargin(marginAlt);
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
  Place place = Place::Unknown;
  long rawAz = 0, rawAlt = 0;
  double marginAz = 0, marginAlt = 0;  // degrees taken off the soft limits
  const char *why = "";
};

constexpr double kMarksToleranceDeg = 2.0;  // last position further than this from the marks: ask
constexpr double kDoubtMaxDeg = 4.0;        // or when the doubts of several evenings add up to this
constexpr double kMarksLatitudeMin = 20.0, kMarksLatitudeMax = 65.0;

inline BootPosition decideBoot(const BootInputs &in) {
  BootPosition out;
  bool valid = recordValid(in.record);
  if (valid && !in.record.atRest) {
    out.why = "lost during a move: look where the base is";
    return out;
  }
  if (valid && in.record.place == Place::Unknown) {
    out.why = "not known since the last use: look where the base is";
    return out;
  }
  if (valid) {
    out.rawAz = in.record.rawAz;
    out.rawAlt = in.record.rawAlt;
    out.marginAz = in.record.marginAz / 100.0;
    out.marginAlt = in.record.marginAlt / 100.0;
  }
  if (in.driversAnswer && in.powerKept) {  // only the board has restarted: nothing new
    out.place = valid ? in.record.place : Place::Unknown;
    out.why = !valid ? "never told" : out.place == Place::Known ? "read back, the 12 V was never cut" : "to be confirmed after a power-up";
    return out;
  }
  if (in.startOnMarks && in.marksLatitude >= kMarksLatitudeMin && in.marksLatitude <= kMarksLatitudeMax) {
    if (valid) {
      // Two places are possible: on the marks, or where the last move ended if nobody touched it.
      // The next evening the same again, so the differences add up until the owner tells the marks.
      double az = std::fabs(azDegrees(out.rawAz)), alt = std::fabs(altDegrees(out.rawAlt) - in.marksLatitude);
      bool far = az > kMarksToleranceDeg || alt > kMarksToleranceDeg;
      if (far || az + out.marginAz > kDoubtMaxDeg || alt + out.marginAlt > kDoubtMaxDeg) {
        out.place = Place::ToConfirm;
        out.why = far ? "the last position is too far from the marks" : "several power-ups since the marks were told: tell them again";
        return out;
      }
      out.marginAz += az;
      out.marginAlt += alt;
    }
    out.place = Place::Known;
    out.rawAz = 0;
    out.rawAlt = std::lround(altRaw(in.marksLatitude));
    out.why = "taken as on its marks";
    return out;
  }
  if (valid) out.place = Place::ToConfirm;
  out.why = valid ? "to be confirmed after a power-up" : "never told";
  return out;
}

}  // namespace hemy
