// What the tests expect of each base. Written by hand here, not taken from the firmware, except for
// the places that follow from the formulas. Steps are raw motor steps, angles are degrees.
#pragma once
#include <string>
#include <vector>

#include "../../src/hemy/geometry.h"

#if HEMY_BASE_LIGHT
constexpr int kRodInUse = 104;                      // the simulated base stands on this rod, unless a test says other
constexpr double kLat = 43;                         // where most tests start
constexpr double kAzEnd = 5.5, kAltEnd = 50.3;      // soft limits
constexpr int kMaAz = 700, kMaAlt = 1200;           // currents of a new board
constexpr int kMaAzOther = 750, kMaAltOther = 1300;
constexpr long kApproachAz = 3798, kReliefAz = 89, kApproachAlt = 507, kReliefAlt = 0;
constexpr double kDeadAz = 1787, kDeadAlt = 130;    // play and wind-up, typical: 16' ; 0.4'
constexpr double kDeadAzWorst = 3463;               // the largest that was calculated: 31'
constexpr double kTurnAlt = 14720;
constexpr double kStopDoubt = 0.14;                 // degrees after a STOP: half of the dead zone of the azimuth
constexpr double kStopError = 17;                   // arcminutes, first move after a STOP: the whole dead zone, 16'
constexpr long kFar = 90000;                        // units: a long way in azimuth from the middle
const std::vector<double> kDeadsAz = {112, 1787, 3463}, kDeadsAlt = {30, 130, 200};
const std::string kFlash = "hemylight", kName = "hemy_light_e4_v13";
constexpr const char *kAzLimitsText = "limits:-5.50,5.50", *kAzLimitsAfterOneDegree = "limits:-4.48,4.48";
#else
constexpr int kRodInUse = 0;
constexpr double kLat = 48;
constexpr double kAzEnd = 7, kAltEnd = 64;
constexpr int kMaAz = 1000, kMaAlt = 1000;
constexpr int kMaAzOther = 1100, kMaAltOther = 1450;
constexpr long kApproachAz = 900, kReliefAz = 190, kApproachAlt = 1400, kReliefAlt = 320;
constexpr double kDeadAz = 410, kDeadAlt = 740;
constexpr double kDeadAzWorst = 750;
constexpr double kTurnAlt = 14400;
constexpr double kStopDoubt = 0.012;
constexpr double kStopError = 1.2;
constexpr long kFar = 100000;
const std::vector<double> kDeadsAz = {240, 410, 750}, kDeadsAlt = {450, 740, 1210};
const std::string kFlash = "hemybase", kName = "hemy_base_e4_v13";
constexpr const char *kAzLimitsText = "limits:-7.00,7.00", *kAzLimitsAfterOneDegree = "limits:-5.98,5.98";
#endif
constexpr long kLatUnits = static_cast<long>(kLat * 18000);
