// HEMY Polar Base: how far each motor turns for a given angle. Pure maths, tested on the PC.
//
// Two scales are used everywhere:
//  - RAW steps: what the motor makes. 3200 per motor turn (16 microsteps), 7680 per turn of the
//    azimuth wheel, 14400 per turn of the altitude wheel. One wheel turn moves its M6 screw by 1 mm.
//    Azimuth 0 = middle of the travel, altitude 0 = the base at 48 degrees.
//  - UNITS: what the PC sees as "steps" (MPos, $J=). 300 units are 1 arcminute, on both axes, at
//    every latitude. So the calibration to type in KStars or N.I.N.A. is always 300, and the
//    altitude position is the latitude itself: 48 degrees = 48 x 60 x 300 = 864000 units.
//
// The screws push on arms, so the ratio changes with the angle: the exact formulas are below.
// The numbers come from upgrades/polar-base/cad/params.py; tests/check_geometry.py compares both.
//
// With HEMY_BASE_LIGHT=1 the numbers of the Polar Base Light take the place of these: geometry_light.h.
#pragma once
#include <cmath>
#include <cstdint>

#ifndef HEMY_BASE_LIGHT
#define HEMY_BASE_LIGHT 0
#endif

namespace hemy {

enum class AxisId { Az, Alt };

constexpr double kUnitsPerArcmin = 300.0;
constexpr double kUnitsPerDegree = kUnitsPerArcmin * 60.0;
constexpr double kRawPerMotorTurn = 3200.0;
namespace geo { constexpr double kRad = 0.017453292519943295; }

}  // namespace hemy

#if HEMY_BASE_LIGHT
#include "geometry_light.h"
#else
namespace hemy {

constexpr bool kLight = false;
constexpr double kAzRawPerTurn = 7680.0;    // 3200 x 48 / 20 teeth
constexpr double kAltRawPerTurn = 14400.0;  // 3200 x 90 / 20 teeth
constexpr bool kReversedX = false, kReversedY = false;

constexpr char kSettingsName[] = "hemybase";  // of the memory of the board
constexpr char kInvertKeyX[] = "invx", kInvertKeyY[] = "invy";
constexpr uint32_t kRecordMagic = 0x48454D33;

namespace geo {
// Altitude: length of the screw between its two pivots, L^2 = K0 - K1 sin(latitude + offset), in mm.
constexpr double kK0 = 17658.58, kK1 = 17654.090637, kOffsetDeg = 0.062897, kAltZeroDeg = 48.0;
// Azimuth: the nut is 87.5 mm south of the pivot and 2 mm to the side.
constexpr double kArmMm = 87.5, kSideMm = 2.0;

inline double screwLength(double latitudeDeg) { return std::sqrt(kK0 - kK1 * std::sin((latitudeDeg + kOffsetDeg) * kRad)); }
}  // namespace geo

// + raises the pole.
inline double altRaw(double latitudeDeg) {
  return kAltRawPerTurn * (geo::screwLength(geo::kAltZeroDeg) - geo::screwLength(latitudeDeg));
}
inline double altDegrees(double raw) {
  double length = geo::screwLength(geo::kAltZeroDeg) - raw / kAltRawPerTurn;
  double s = (geo::kK0 - length * length) / geo::kK1;
  if (s > 1.0) s = 1.0;  // far outside the travel: stay finite
  if (s < -1.0) s = -1.0;
  return std::asin(s) / geo::kRad - geo::kOffsetDeg;
}

// + turns the base clockwise, seen from above.
inline double azRaw(double degrees) {
  double a = degrees * geo::kRad;
  return kAzRawPerTurn * (geo::kSideMm * (1.0 / std::cos(a) - 1.0) + geo::kArmMm * std::tan(a));
}
inline double azDegrees(double raw) {
  double s = raw / kAzRawPerTurn + geo::kSideMm;
  return (std::atan2(s, geo::kArmMm) - std::asin(geo::kSideMm / std::hypot(geo::kArmMm, s))) / geo::kRad;
}

// Soft limits, in degrees. The end switches open at about -7.6 / +7.8 and 20.4 / 64.7,
// the metal stops are at 8.29 and at 19.7 / 65.3 (calculated on the 3D model).
constexpr double kAzLimitDeg = 7.0, kAltLowDeg = 21.0, kAltHighDeg = 64.0;
constexpr double kAzTellMaxDeg = 8.0;         // the largest azimuth that the owner can give
constexpr double kMarksLatitudeMin = 20.0, kMarksLatitudeMax = 65.0;  // and the latitudes

struct Range { double lo, hi; };
inline Range altRange(int) { return {kAltLowDeg, kAltHighDeg}; }

}  // namespace hemy
#endif

namespace hemy {

inline double rawFromDegrees(AxisId axis, double degrees) { return axis == AxisId::Az ? azRaw(degrees) : altRaw(degrees); }
inline double degreesFromRaw(AxisId axis, double raw) { return axis == AxisId::Az ? azDegrees(raw) : altDegrees(raw); }

inline long rawFromUnits(AxisId axis, long units) { return std::lround(rawFromDegrees(axis, units / kUnitsPerDegree)); }
inline long unitsFromRaw(AxisId axis, double raw) { return std::lround(degreesFromRaw(axis, raw) * kUnitsPerDegree); }

// Raw steps for one unit, near this place.
inline double rawPerUnit(AxisId axis, long units) {
  double d = units / kUnitsPerDegree, h = 0.05;
  return (rawFromDegrees(axis, d + h) - rawFromDegrees(axis, d - h)) / (2 * h * kUnitsPerDegree);
}

inline double rawPerWheelTurn(AxisId axis) { return axis == AxisId::Az ? kAzRawPerTurn : kAltRawPerTurn; }

struct Limits { long lo, hi; };  // raw steps

// Soft limits. margin: how far the real position may be from the one we believe, in degrees.
// rodMm: the threaded rod of the light base; the large base has only one screw.
inline Limits softLimits(AxisId axis, double marginDeg, int rodMm = 0) {
  Range r = axis == AxisId::Az ? Range{-kAzLimitDeg, kAzLimitDeg} : altRange(rodMm);
  if (r.lo >= r.hi) return {0, 0};
  return {static_cast<long>(std::ceil(rawFromDegrees(axis, r.lo + marginDeg))),
          static_cast<long>(std::floor(rawFromDegrees(axis, r.hi - marginDeg)))};
}

}  // namespace hemy
