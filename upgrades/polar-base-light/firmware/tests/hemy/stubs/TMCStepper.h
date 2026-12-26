// The two motor drivers seen through their library: what was asked of them.
#pragma once
#include <cstdint>
class Stream;
struct DriverSettings { int ma = 0, micro = 0; float hold = -1; bool vref = true; };
inline DriverSettings g_driver[4];  // by address: 1 azimuth, 3 altitude
class TMC2209Stepper {
 public:
  TMC2209Stepper(Stream *, float, uint8_t address) : a_(address) {}
  void begin() {}
  void I_scale_analog(bool on) { g_driver[a_].vref = on; }
  void toff(uint8_t) {}
  void pwm_autoscale(bool) {}
  void rms_current(uint16_t mA, float hold) { g_driver[a_].ma = mA; g_driver[a_].hold = hold; }
  void microsteps(uint16_t m) { g_driver[a_].micro = m; }
 private:
  uint8_t a_;
};
