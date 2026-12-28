// What the tests expect of the base. Written by hand here, not taken from the firmware, except for
// the places that follow from the formulas. Steps are raw motor steps, angles are degrees.
#pragma once
#include <string>
#include <vector>

#include "../../src/hemy/geometry.h"

constexpr int kRodInUse = 104;                      // the simulated base stands on this rod, unless a test says other
constexpr double kLat = 43;                         // where most tests start
constexpr double kAzEnd = 6.0, kAltEnd = 50.9;      // soft limits
constexpr int kMaAz = 1000, kMaAlt = 1200;          // currents of a new board
constexpr int kMaAzOther = 1050, kMaAltOther = 1300;
constexpr long kApproachAz = 2915, kReliefAz = 78, kApproachAlt = 422, kReliefAlt = 0;
constexpr double kDeadAz = 389, kDeadAlt = 105;     // play and wind-up, typical: 4' ; 0.4'
constexpr double kDeadAzWorst = 2721;               // everything that was calculated, together: 28'
constexpr double kTurnAlt = 12000;
constexpr double kStopDoubt = 0.04;                 // degrees after a STOP: half of the dead zone of the azimuth
constexpr double kStopError = 5;                    // arcminutes, first move after a STOP: the whole dead zone, 4'
constexpr long kFar = 90000;                        // units: a long way in azimuth from the middle
const std::vector<double> kDeadsAz = {97, 777, 2721}, kDeadsAlt = {30, 105, 200};
#if HEMY_LINK
const std::string kFlash = "hemylight", kName = "hemy_light_e4_v13_link";
#else
const std::string kFlash = "hemylight", kName = "hemy_light_e4_v13";
#endif
constexpr const char *kAzLimitsText = "limits:-6.00,6.00", *kAzLimitsAfterOneDegree = "limits:-4.98,4.98";
constexpr long kLatUnits = static_cast<long>(kLat * 18000);
