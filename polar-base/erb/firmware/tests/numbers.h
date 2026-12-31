// What the tests expect of the base. Written by hand here, not taken from the firmware, except for the places that follow
// from the formulas. Steps are raw motor steps, angles are degrees.
#pragma once
#include <string>
#include <vector>

constexpr int kRodInUse = 104;                      // the simulated base stands on this rod, unless a test says other
constexpr double kLat = 43;                         // where most tests start
constexpr double kAzEnd = 6.0, kAltEnd = 52.6;      // soft limits
constexpr int kMaAz = 1000, kMaAlt = 1200;          // currents of a new board
constexpr long kApproachAz = 3037, kReliefAz = 97, kApproachAlt = 422, kReliefAlt = 0;
constexpr double kDeadAz = 1336, kDeadAlt = 105;    // play and wind-up, typical: 11' ; 0.4'
constexpr double kDeadAzWorst = 2430;               // the counter nut has come loose, everything together: 20'
constexpr double kTurn = 12000;
constexpr double kStopDoubt = 0.10;                 // degrees after a STOP: half of the dead zone of the azimuth
constexpr double kStopError = 12;                   // arcminutes, first move after a STOP: the whole dead zone
constexpr long kFar = 90000;                        // units: a long way in azimuth from the middle
constexpr long kLatUnits = static_cast<long>(kLat * 18000);
const std::vector<double> kDeadsAz = {100, 850, 1822, 2430}, kDeadsAlt = {30, 105, 200};
constexpr const char *kAzLimitsText = "limits:-6.00,6.00", *kAzLimitsAfterOneDegree = "limits:-4.98,4.98";
