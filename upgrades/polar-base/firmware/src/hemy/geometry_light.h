// HEMY Polar Base Light: everything that this small base changes in the firmware. Used in place of
// the numbers of the large base when HEMY_BASE_LIGHT is 1 (platformio.ini: hemy_light_e4_...).
// Pure maths, tested on the PC. Calculated, never tried on a base.
//
// The numbers come from upgrades/polar-base-light/cad/params.py; tests/check_geometry.py compares them.
// Altitude: a rod M6 x 1 stands still, a nut turns on it with the wheel of 60 teeth. Azimuth: a screw M8 x 1.25
// turns with the wheel of 48 teeth, its nut swivels on the tripod plate. Each motor has a pulley of 16 teeth and a closed GT2 belt.
//
// WHICH WAY THE MOTORS TURN. Both threads are ordinary right-hand threads, and a belt keeps the direction.
//   Altitude +, the pole goes up: the rod must come down through its nut, so the nut and its wheel turn ANTICLOCKWISE
//   seen from above (clockwise lowers the pole end). The motor shaft points up: anticlockwise on its shaft end, too.
//   Azimuth +, the base goes clockwise seen from above: the west cheek must move away from the nut, so the screw
//   comes out of the nut and its wheel turns ANTICLOCKWISE seen from the wheel, from the west. The motor shaft
//   points east, toward the cheek: seen on its shaft end this is CLOCKWISE.
// So for "+" the azimuth motor turns clockwise and the altitude motor anticlockwise, each seen on its shaft end.
// kReversedY takes this into account: with two equal motors and equal leads, both settings of the owner start as "normal",
// and both are right or both are wrong. Which way a motor really turns depends on the order of its coils: nobody has
// read or tried it. The bench test ("motor x 1", "motor y 1") shows it, and the order "invert" corrects it.
#pragma once
#include <cmath>

namespace hemy {

constexpr bool kLight = true;
constexpr double kAzRawPerTurn = 9600.0;    // 3200 x 48 / 16 teeth, belt 188
constexpr double kAltRawPerTurn = 12000.0;  // 3200 x 60 / 16 teeth, belt 144
constexpr double kAzPitchMm = 1.25, kAltPitchMm = 1.0;  // one turn of the wheel moves the thread by this
constexpr bool kReversedX = false, kReversedY = true;   // see above

constexpr char kSettingsName[] = "hemylight";      // of the memory of the board: never the one of the large base
constexpr char kInvertKeyX[] = "linvx", kInvertKeyY[] = "linvy";
constexpr uint32_t kRecordMagic = 0x484C5433;      // a position saved by the large base is not valid here, nor one of an earlier shape of this base (...5431, ...5432)

namespace geo {
// Both axes: length of the thread between its two pivots, L^2 = K0 - K1 sin(angle + offset), in mm.
// Azimuth: from the middle of the hole in the west cheek to the axis of the nut. The screw leans in the cheek by 0.2 degrees at most: left out.
constexpr double kAltK0 = 13694.0, kAltK1 = 13693.742366, kAltOffsetDeg = -6.263491, kAltZeroDeg = 48.0;
constexpr double kAzK0 = 5411.7225, kAzK1 = -5161.287374, kAzOffsetDeg = -46.946692;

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

constexpr double kAltRawPerMm = kAltRawPerTurn / kAltPitchMm, kAzRawPerMm = kAzRawPerTurn / kAzPitchMm;
// + raises the pole: the length gets shorter.
inline double altRaw(double latitudeDeg) { return kAltRawPerMm * (geo::altLength(geo::kAltZeroDeg) - geo::altLength(latitudeDeg)); }
inline double altDegrees(double raw) { return geo::altAngle(geo::altLength(geo::kAltZeroDeg) - raw / kAltRawPerMm); }
// + turns the base clockwise, seen from above: the length gets longer.
inline double azRaw(double degrees) { return kAzRawPerMm * (geo::azLength(degrees) - geo::azLength(0)); }
inline double azDegrees(double raw) { return geo::azAngle(geo::azLength(0) + raw / kAzRawPerMm); }

// --- the threaded rods ----------------------------------------------------------------------------
// One rod covers 14 to 17 degrees, between two metal stops: the nut on its tip against the yoke (low),
// the sleeve against the yoke (high). There are no end switches: only the limits below stop the motor.
// mm is the name of the rod: its length below the top face of the bar. The rod is kRodTopMm longer, for the nut on top of the bar.
// from, to: the latitudes of the rod. They are also the soft limits of the altitude motor. Not with the rod of 91 mm: nothing would stop the plate
// before this motor comes near the telescope, at 51.3 degrees.
struct Rod { int mm; double sleeveMm, from, to; bool motor; };
constexpr Rod kRods[] = {{91, 0.0, 46.4, 60.5, false}, {104, 13.4, 36.1, 50.9, true}, {111, 17.5, 30.5, 47.8, true}};
constexpr double kRodTopMm = 9.0;
constexpr double kLowStopMm = 20.0;    // length at the low stop = rod less this
constexpr double kGapZeroMm = 50.0;    // gap under the bar = length less this. At the high stop the gap is the sleeve
// What the soft limits leave before the metal, in mm of the rod = turns of the wheel: 1.0 or more low and 0.4 high. So a gap
// measured wrong by more than 0.4 mm lets the motor run into the high stop. Calculated.
constexpr double kStopRoomMm = 0.4;
constexpr double kAzStopDeg = 6.5;     // metal stop of the azimuth: 6.56 calculated, about 0.4 more or less when built
constexpr double kAzLimitDeg = 6.0, kAzTellMaxDeg = kAzStopDeg;
constexpr double kAzMotorFromDeg = 40.0;  // below this latitude the azimuth motor is in the way of the saddle knobs: it must be off the base
constexpr long kAzMotorFromUnits = static_cast<long>(kAzMotorFromDeg * kUnitsPerDegree) - 18;  // 0.001 degree for the rounding
// Latitudes that the owner can give: every place between the metal stops of the three rods, so that each
// gap that is accepted is also good as the place at power-up. The rod in use narrows it: base_service.
constexpr double kMarksLatitudeMin = 29.5, kMarksLatitudeMax = 61.2;

inline const Rod *rodOf(int mm) {
  for (const Rod &r : kRods) if (r.mm == mm) return &r;
  return nullptr;
}
inline bool altMotorAllowed(int rodMm) { const Rod *r = rodOf(rodMm); return r != nullptr && r->motor; }

struct Range { double lo, hi; };
// Metal stops of a rod, in degrees of latitude, and as the gap measured by the owner (lo = high latitude).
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
  return {r->from, r->to};
}

}  // namespace hemy
