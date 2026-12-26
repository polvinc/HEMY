// HEMY Polar Base Light: how far each motor turns for a given angle. Pure maths, tested on the PC.
//
// Two scales are used everywhere:
//  - RAW steps: what the motor makes. 3200 per motor turn (16 microsteps), 9600 per turn of the
//    azimuth wheel, 12000 per turn of the altitude wheel.
//    Azimuth 0 = middle of the travel, altitude 0 = the base at 48 degrees.
//  - UNITS: what the PC sees as "steps" (MPos, $J=). 300 units are 1 arcminute, on both axes, at
//    every latitude. So the calibration to type in KStars or N.I.N.A. is always 300, and the
//    altitude position is the latitude itself: 48 degrees = 48 x 60 x 300 = 864000 units.
//
// The screws push on arms, so the ratio changes with the angle: the exact formulas and the numbers are in geometry_light.h.
#pragma once
#include <cmath>
#include <cstdint>

namespace hemy {

enum class AxisId { Az, Alt };

constexpr double kUnitsPerArcmin = 300.0;
constexpr double kUnitsPerDegree = kUnitsPerArcmin * 60.0;
constexpr double kRawPerMotorTurn = 3200.0;
namespace geo { constexpr double kRad = 0.017453292519943295; }

}  // namespace hemy

#include "geometry_light.h"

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
// rodMm: the name of the threaded rod in use.
inline Limits softLimits(AxisId axis, double marginDeg, int rodMm = 0) {
  Range r = axis == AxisId::Az ? Range{-kAzLimitDeg, kAzLimitDeg} : altRange(rodMm);
  if (r.lo >= r.hi) return {0, 0};
  return {static_cast<long>(std::ceil(rawFromDegrees(axis, r.lo + marginDeg))),
          static_cast<long>(std::floor(rawFromDegrees(axis, r.hi - marginDeg)))};
}

}  // namespace hemy
