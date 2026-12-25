// Stub of the TMCStepper library: keeps the microstep mode, currents and an injectable status word per chip-select pin.
#pragma once
#include <Arduino.h>
struct SimTmc { int cs = -1; int microsteps = 256; float runMa = 0, holdMult = 0; bool stealth = false; uint32_t drvStatus = 0; };
SimTmc *simTmc(int cs);
namespace TMC2130_n { struct DRV_STATUS_t { union { uint32_t sr; struct { uint32_t sg_result : 10; uint8_t : 5; bool fsactive : 1; uint8_t cs_actual : 5, : 3; bool stallGuard : 1, ot : 1, otpw : 1, s2ga : 1, s2gb : 1, ola : 1, olb : 1, stst : 1; }; }; }; }
class SimTmcStepper {
  public:
    SimTmcStepper(uint16_t cs, float = 0, int8_t = -1) { t = simTmc(cs); }
    SimTmcStepper(uint16_t cs, float, uint16_t, uint16_t, uint16_t, int8_t = -1) { t = simTmc(cs); }
    void begin() {} void intpol(bool) {} void microsteps(uint16_t ms) { t->microsteps = ms ? ms : 1; } uint16_t microsteps() { return t->microsteps; }
    void rms_current(uint16_t ma, float hold = 0.5f) { t->runMa = ma; t->holdMult = hold; }
    void en_pwm_mode(bool v) { t->stealth = v; } void pwm_autoscale(bool) {} void pwm_autograd(bool) {} void ihold(uint8_t) {} void irun(uint8_t) {}
    void tbl(uint8_t) {} void chm(bool) {} void hend(uint8_t) {} void hstrt(uint8_t) {} void toff(uint8_t) {} void rndtf(bool) {} void vsense(bool) {} void dedge(bool) {}
    uint32_t DRV_STATUS() { return t->drvStatus; }
  private: SimTmc *t;
};
typedef SimTmcStepper TMC2130Stepper, TMC2660Stepper, TMC5160Stepper, TMC5161Stepper, TMC2209Stepper;
