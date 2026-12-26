// HEMY Polar Base Light: everything that this small base changes in the firmware. Used in place of
// the numbers of the large base when HEMY_BASE_LIGHT is 1 (platformio.ini: hemy_light_e4_...).
// Pure maths, tested on the PC. Calculated, never tried on a base.
//
// The numbers come from upgrades/polar-base-light/cad/params.py and model.py; tests/check_geometry.py
// compares them. One turn of the altitude wheel or of the azimuth knob is 1 mm of its M6 screw.
//
// WHICH WAY THE MOTORS TURN. Both screws have an ordinary right-hand thread.
//   Altitude +, the pole goes up: the threaded rod must come down, so the wheel turns ANTICLOCKWISE seen
//   from above (clockwise lowers the pole end: use.md). The motor drives the wheel by a pair of gears, so
//   it turns the other way: CLOCKWISE seen from above. Its shaft points up: clockwise on its shaft end.
//   Azimuth +, the base goes clockwise seen from above: the west cheek must move away from the rod end, so
//   the knob turns ANTICLOCKWISE seen from the knob, from the west. The belt keeps the direction. The shaft
//   points east, toward the cheek: seen on its shaft end this is again CLOCKWISE.
// So for "+" both motors turn clockwise, seen on the end of their shafts. They are the same motor with the
// same lead, so both need the same setting, and both start as "normal". Which way a motor really turns with
// it depends on the order of its coils: nobody has read or tried it. If the bench test ("motor x 1") shows
// the wrong way, the order "invert" corrects it, and the other motor needs it too.
#pragma once
#include <cmath>

namespace hemy {

constexpr bool kLight = true;
constexpr double kAzRawPerTurn = 9600.0;    // 3200 x 48 / 16 teeth, belt
constexpr double kAltRawPerTurn = 14720.0;  // 3200 x 46 / 10 teeth, gears

constexpr char kSettingsName[] = "hemylight";      // of the memory of the board: never the one of the large base
constexpr char kInvertKeyX[] = "linvx", kInvertKeyY[] = "linvy";
constexpr uint32_t kRecordMagic = 0x484C5431;      // a position saved by the large base is not valid here

namespace geo {
// Both axes: length of the screw between its two pivots, L^2 = K0 - K1 sin(angle + offset), in mm.
constexpr double kAltK0 = 13224.0, kAltK1 = 13217.200914, kAltOffsetDeg = -6.952957, kAltZeroDeg = 48.0;
constexpr double kAzK0 = 5047.69, kAzK1 = -4788.462400, kAzOffsetDeg = -28.303349;

inline double length(double k0, double k1, double offsetDeg, double deg) { return std::sqrt(k0 - k1 * std::sin((deg + offsetDeg) * kRad)); }
inline double angle(double k0, double k1, double offsetDeg, double mm) {
  double s = (k0 - mm * mm) / k1;
  if (s > 1.0) s = 1.0;  // far outside the travel: stay finite
  if (s < -1.0) s = -1.0;
  return std::asin(s) / kRad - offsetDeg;
}
inline double altLength(double latitudeDeg) { return length(kAltK0, kAltK1, kAltOffsetDeg, latitudeDeg); }
inline double altAngle(double mm) { return angle(kAltK0, kAltK1, kAltOffsetDeg, mm); }
inline double azLength(double degrees) { return length(kAzK0, kAzK1, kAzOffsetDeg, degrees); }
inline double azAngle(double mm) { return angle(kAzK0, kAzK1, kAzOffsetDeg, mm); }
}  // namespace geo

// + raises the pole: the screw gets shorter.
inline double altRaw(double latitudeDeg) { return kAltRawPerTurn * (geo::altLength(geo::kAltZeroDeg) - geo::altLength(latitudeDeg)); }
inline double altDegrees(double raw) { return geo::altAngle(geo::altLength(geo::kAltZeroDeg) - raw / kAltRawPerTurn); }
// + turns the base clockwise, seen from above: the screw gets longer.
inline double azRaw(double degrees) { return kAzRawPerTurn * (geo::azLength(degrees) - geo::azLength(0)); }
inline double azDegrees(double raw) { return geo::azAngle(geo::azLength(0) + raw / kAzRawPerTurn); }

// --- the threaded rods ----------------------------------------------------------------------------
// One rod covers about 15 degrees, between two metal stops: the nut on its tip against the yoke (low),
// the sleeve against the yoke (high). There are no end switches: only the limits below stop the motor.
// mm is the name of the rod: its length below the top face of the bar. It is sawn kRodTopMm longer, for the nut on top of the bar.
struct Rod { int mm; double sleeveMm; bool motor; };
constexpr Rod kRods[] = {{86, 0.0, false}, {104, 19.5, true}, {122, 35.0, true}};
constexpr double kRodTopMm = 9.0;
constexpr double kLowStopMm = 19.5;    // length of the screw at the low stop = rod less this
constexpr double kGapZeroMm = 43.4;    // gap under the bar = length less this. At the high stop the gap is the sleeve
constexpr double kStopTurns = 1.5;     // turns of the wheel (mm) kept between a metal stop and the soft limit
constexpr double kAltTopDeg = 50.4;    // never higher with the altitude motor: above, it comes near the telescope
constexpr double kAzStopDeg = 6.5;     // metal stop of the azimuth: 6.56 calculated, about 0.4 more or less when built
constexpr double kAzLimitDeg = 5.5, kAzTellMaxDeg = kAzStopDeg;
// Latitudes that the owner can give: every place between the metal stops of the three rods, so that each
// gap that is accepted is also good as the place at power-up. The rod in use narrows it: base_service.
constexpr double kMarksLatitudeMin = 18.8, kMarksLatitudeMax = 66.1;

inline const Rod *rodOf(int mm) {
  for (const Rod &r : kRods) if (r.mm == mm) return &r;
  return nullptr;
}
inline bool altMotorAllowed(int rodMm) { const Rod *r = rodOf(rodMm); return r != nullptr && r->motor; }

struct Range { double lo, hi; };
// Metal stops of a rod, in degrees of latitude, and as the gap measured with a ruler (lo = high latitude).
inline Range altStops(int rodMm) {
  const Rod *r = rodOf(rodMm);
  return r == nullptr ? Range{0, 0} : Range{geo::altAngle(r->mm - kLowStopMm), geo::altAngle(r->sleeveMm + kGapZeroMm)};
}
inline Range gapStops(int rodMm) {
  const Rod *r = rodOf(rodMm);
  return r == nullptr ? Range{0, 0} : Range{r->sleeveMm, r->mm - kLowStopMm - kGapZeroMm};
}
inline double gapFromLatitude(double latitudeDeg) { return geo::altLength(latitudeDeg) - kGapZeroMm; }
inline double latitudeFromGap(double gapMm) { return geo::altAngle(gapMm + kGapZeroMm); }

// Soft limits of the altitude. No rod told, or a rod without a motor: nothing is allowed.
inline Range altRange(int rodMm) {
  if (!altMotorAllowed(rodMm)) return {0, 0};
  const Rod *r = rodOf(rodMm);
  double hi = geo::altAngle(r->sleeveMm + kGapZeroMm + kStopTurns);
  return {geo::altAngle(r->mm - kLowStopMm - kStopTurns), hi < kAltTopDeg ? hi : kAltTopDeg};
}

}  // namespace hemy
