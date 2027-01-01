// -----------------------------------------------------------------------------------
// axis step/dir motor driver TMC2209, one wire for each driver. HEMY, see TmcWire.h

#include "TmcWire.h"

#if defined(HEMY_TMC_WIRE) && defined(STEP_DIR_TMC_UART_PRESENT)

#include "TmcFrame.h"
#include "../../../../brake/Brake.h"

// registers
#define R_GCONF       0x00
#define R_GSTAT       0x01
#define R_IFCNT       0x02
#define R_NODECONF    0x03
#define R_IHOLD_IRUN  0x10
#define R_TSTEP       0x12
#define R_TPOWERDOWN  0x11
#define R_TPWMTHRS    0x13
#define R_TCOOLTHRS   0x14
#define R_SGTHRS      0x40
#define R_SG_RESULT   0x41
#define R_COOLCONF    0x42
#define R_CHOPCONF    0x6C
#define R_DRV_STATUS  0x6F
#define R_PWMCONF     0x70

#define TMC_WIRE_MISSES 3        // questions in a row without an answer, one each 0.4 s, before the mount stops
#define TMC_WIRE_LOST   3000     // ms, a fault lasts this long after the motors are off: programs look at it once a second

#if HEMY_STALL_GUARD > 0
  // 1 degree per second, as the driver counts it: 12 MHz between two steps of 1/256
  #define STALL_TSTEP ((uint32_t)(12000000.0/(AXIS1_STEPS_PER_DEGREE*256.0/AXIS1_DRIVER_MICROSTEPS)))
  StallState stallState[2];
  // the driver says it with a short pulse on DIAG
  static volatile bool stallPulse[2];
  static void stallPulse1() { stallPulse[0] = true; }
  static void stallPulse2() { stallPulse[1] = true; }
#endif

StepDirTmcUART::StepDirTmcUART(uint8_t axisNumber, const StepDirDriverPins *Pins, const StepDirDriverSettings *Settings) {
  this->axisNumber = axisNumber;
  this->Pins = Pins;
  settings = *Settings;
}

void StepDirTmcUART::write(uint8_t reg, uint32_t value) {
  uint8_t frame[8];
  uint32_t words[3];
  int count = tmc::toBits(frame, tmc::order(reg, value, frame), words);
  tmcWireTransfer(axisNumber, words, count, NULL);
  // The driver counts its orders, from 0 after a power cut. Never stay at 0 ourselves: both would agree, and nobody would see the cut
  if (++orders == 0) { tmcWireTransfer(axisNumber, words, count, NULL); orders++; }
}

// An order that must not get lost: with other microsteps than ours, the axis would turn 16 times too far or too little
void StepDirTmcUART::writeSure(uint8_t reg, uint32_t value) {
  write(reg, value);
  for (int i = 0; i < 3 && !lost; i++) {
    uint32_t count;
    if (!read(R_IFCNT, count)) continue;                       // a disturbed answer: ask again
    if ((uint8_t)count == orders) return;
    if ((uint8_t)(count + 1) != orders || count == 0) break;   // more than this order is missing
    orders = count;
    write(reg, value);
  }
  if (!lost) { lost = true; lostTime = millis(); }
}

bool StepDirTmcUART::read(uint8_t reg, uint32_t &value) {
  uint8_t frame[8];
  uint32_t words[3], samples[TMC_WIRE_SAMPLES/32];
  int count = tmc::toBits(frame, tmc::question(reg, frame), words);
  if (!tmcWireTransfer(axisNumber, words, count, samples)) return false;
  return tmc::findAnswer(samples, reg, value);
}

// set up driver and parameters: microsteps, microsteps goto, hold current, run current, goto current, unused
void StepDirTmcUART::init(float param1, float param2, float param3, float param4, float param5, float param6) {
  StepDirDriver::init(param1, param2, param3, param4, param5, param6);

  if (settings.currentRun == OFF) settings.currentRun = 300;
  if (settings.currentGoto == OFF) settings.currentGoto = settings.currentRun;
  if (settings.currentHold == OFF) settings.currentHold = lround(settings.currentRun/2.0F);

  VF("MSG: StepDirDriver"); V(axisNumber); VF(", TMC2209 on one wire, pin "); V(Pins->m2); VF(", ");
  VF("Ihold="); V(settings.currentHold); VF("mA, ");
  VF("Irun="); V(settings.currentRun); VF("mA, ");
  VF("Igoto="); V(settings.currentGoto); VL("mA");

  rSense = TMC2209_RSENSE;
  int highest = max(settings.currentRun, settings.currentGoto);
  fine = tmc::currentScale(highest*0.7071F, rSense, true) < 31;
  if (fine) chopper |= 1UL << 17; else chopper &= ~(1UL << 17);
  if (settings.intpol) chopper |= 1UL << 28; else chopper &= ~(1UL << 28);

  // two motors one after the other: the wire must have been high for some time before the first order
  if (!begun) { begun = tmcWireBegin(axisNumber, Pins->m2); delay(2); }

  setMicrosteps(settings.microsteps);
  setMode(settings.decay, settings.currentRun, settings.currentHold);
  lost = !configure();
  if (lost) { lostTime = millis() - TMC_WIRE_LOST; DF("ERR: StepDirDriver"); D(axisNumber); DLF(", the TMC2209 does not answer (12V missing?)"); }

  status.active = settings.status != OFF;
  if (settings.status != OFF && Pins->fault != OFF) pinModeEx(Pins->fault, INPUT_PULLDOWN);
  #if HEMY_STALL_GUARD > 1
    attachInterrupt(digitalPinToInterrupt(Pins->fault), axisNumber == 1 ? stallPulse1 : stallPulse2, RISING);
  #endif

  modeSwitchAllowed = microstepRatio != 1;
  modeSwitchFastAllowed = false;
}

bool StepDirTmcUART::configure() {
  uint32_t count = 0;
  for (int i = 0; i < 2; i++) {
    write(R_NODECONF, 4UL << 8);             // the driver waits for 40 bits before it answers
    write(R_GCONF, general);
    write(R_CHOPCONF, chopper);
    write(R_IHOLD_IRUN, current);
    write(R_TPOWERDOWN, 20);
    write(R_TPWMTHRS, 0);                    // no change of mode by the driver itself
    write(R_TCOOLTHRS, 0);                   // DIAG shows only the errors of the driver, not a stall
    write(R_SGTHRS, HEMY_STALL_GUARD);
    write(R_COOLCONF, 0);
    write(R_PWMCONF, 0xC10D0024);            // StealthChop finds its settings by itself
    if (!read(R_IFCNT, count)) continue;
    orders = count;
    write(R_GSTAT, 7);                       // forget the past. One more order: the counter must follow
    if (read(R_IFCNT, count) && (uint8_t)count == orders) return true;
  }
  return false;
}

// validate driver parameters
bool StepDirTmcUART::validateParameters(float param1, float param2, float param3, float param4, float param5, float param6) {
  if (!StepDirDriver::validateParameters(param1, param2, param3, param4, param5, param6)) return false;

  // peak values. The driver takes 2.8 A, the heat sink of the board and our motors do not: 1.35 A effective value
  long maxCurrent = 1900;
  long currents[3] = {lround(param3), lround(param4), lround(param5)};
  for (int i = 0; i < 3; i++) {
    if (currents[i] != OFF && (currents[i] < 0 || currents[i] > maxCurrent)) {
      DF("ERR: StepDirDriver::validateParameters(), Axis"); D(axisNumber); DF(" bad current="); DL(currents[i]);
      return false;
    }
  }
  return true;
}

void StepDirTmcUART::setMicrosteps(int microsteps) {
  uint32_t mres = 8;
  while (microsteps > 1 && mres > 0) { microsteps >>= 1; mres--; }
  chopper = (chopper & ~(15UL << 24)) | mres << 24;
}

void StepDirTmcUART::modeMicrostepTracking() {
  setMicrosteps(settings.microsteps);
  writeSure(R_CHOPCONF, chopper);
}

int StepDirTmcUART::modeMicrostepSlewing() {
  if (microstepRatio > 1) {
    setMicrosteps(settings.microstepsSlewing);
    writeSure(R_CHOPCONF, chopper);
  }
  return microstepRatio;
}

// STEALTHCHOP or SPREADCYCLE, with the currents in mA (peak values, as everywhere in OnStepX)
void StepDirTmcUART::setMode(int decayMode, float currentRun, float currentHold) {
  if (decayMode == SPREADCYCLE) general |= 1UL << 2; else general &= ~(1UL << 2);
  uint32_t run = tmc::currentScale(currentRun*0.7071F, rSense, fine);
  uint32_t hold = tmc::currentScale(currentHold*0.7071F, rSense, fine);
  current = 5UL << 16 | run << 8 | hold;
}

void StepDirTmcUART::modeDecayTracking() {
  setMode(settings.decay, settings.currentRun, settings.currentHold);
  write(R_GCONF, general);
  write(R_IHOLD_IRUN, current);
  #if HEMY_STALL_GUARD > 0
    if (fast) { write(R_TCOOLTHRS, 0); fast = false; }
  #endif
}

void StepDirTmcUART::modeDecaySlewing() {
  setMode(settings.decaySlewing, settings.currentGoto, settings.currentGoto);
  write(R_GCONF, general);
  write(R_IHOLD_IRUN, current);
  #if HEMY_STALL_GUARD > 0
    stallPulse[axisNumber - 1] = false;
    #if HEMY_STALL_GUARD > 1
      write(R_TCOOLTHRS, STALL_TSTEP);         // 1 only measures: the driver gives its load value without this, and DIAG stays quiet
    #endif
    fast = true;
  #endif
}

#if HEMY_STALL_GUARD > 0
void StepDirTmcUART::stallPoll(bool diag) {
  int axis = axisNumber - 1;
  if (stallPulse[axis]) {
    stallPulse[axis] = false;
    // a motor that stalls no longer holds the telescope: do not wait for the end of the braking
    if (fast && axisNumber == 1) brake.close();
    // then the same way out as a driver that has lost its settings: stop, motors off, brake closed, error for 3 s at least
    if (fast && !lost) { lost = true; lostTime = millis(); stallState[axis].stopped = true; VF("WRN: StepDirDriver"); V(axisNumber); VLF(", motor stalled"); }
  }
  if (fast && !lost && !diag && (long)(millis() - stallTime) > 100) {
    stallTime = millis();
    uint32_t speed, load;
    if (read(R_TSTEP, speed) && speed <= STALL_TSTEP && read(R_SG_RESULT, load) && (stallState[axis].lowest < 0 || (int)load < stallState[axis].lowest)) stallState[axis].lowest = load;
  }
}
#endif

// Every 0.2 s, one question to the driver: in turn "do you still have all your settings?" and "are you too hot?".
// DIAG is a wire of its own: it says at once that the driver has cut its motor
void StepDirTmcUART::updateStatus() {
  if (settings.status == OFF) return;

  bool diag = Pins->fault != OFF && digitalReadEx(Pins->fault) == HIGH;
  bool cut = false;                          // no current in the motor

  #if HEMY_STALL_GUARD > 0
    stallPoll(diag);
  #endif

  if ((long)(millis() - timeLastStatusUpdate) > 200) {
    timeLastStatusUpdate = millis();
    uint32_t value = 0;
    if (lost) {
      // The fault stays until the mount has switched its motors off: after a long braking it must not start to track again, from a
      // wrong position. And the motor may only start again with all its settings
      if (motorOn) lostTime = millis(); else
      if (millis() - lostTime > TMC_WIRE_LOST) {
        if (configure()) { lost = false; misses = 0; hemyStepsHeld = false; } else lostTime = millis() - (TMC_WIRE_LOST - 1000);
      }
    } else
    if (readStatus) {
      if (read(R_DRV_STATUS, value)) {
        status.overTemperatureWarning = value & 1;
        status.overTemperature        = value >> 1 & 1;
        status.outputA.shortToGround  = (value >> 2 & 1) | (value >> 4 & 1);
        status.outputB.shortToGround  = (value >> 3 & 1) | (value >> 5 & 1);
        status.outputA.openLoad       = value >> 6 & 1;
        status.outputB.openLoad       = value >> 7 & 1;
        status.standstill             = value >> 31;
        if (status.overTemperature || status.outputA.shortToGround || status.outputB.shortToGround) { lost = true; lostTime = millis(); cut = true; }
      }
      readStatus = false;
    } else {
      readStatus = true;
      if (!read(R_IFCNT, value)) {
        // one question without an answer may be a disturbed wire, and is not worth a lost night: ask again next time
        if (++misses >= TMC_WIRE_MISSES) lost = true;
      } else {
        misses = 0;
        if ((uint8_t)value != orders) {
          // the driver has lost its 12 V, and the axis its position: stop. If only an order was lost, send all of them again
          if (!read(R_GSTAT, value) || value & 1 || !configure()) lost = true;
        }
      }
      if (lost) { lostTime = millis(); readStatus = false; }
    }
  }

  // the driver has cut its motor, perhaps for a moment only: the position is wrong
  if (diag) { cut = true; if (!lost) { lost = true; lostTime = millis(); } }
  if (cut && axisNumber == 1) brake.close();

  // the program did not run for a while in a fast move, see HemyErb.cpp: the steps are held, stop for good
  if (hemyStepsHeld && !lost) { lost = true; lostTime = millis(); }

  // above about 120 C the driver still works: this is only a warning
  status.fault = lost;

  StepDirDriver::updateStatus();
}

// StealthChop measures the motor at rest, with the full current, for one second
void StepDirTmcUART::calibrateDriver() {
  if (settings.decay == STEALTHCHOP || settings.decaySlewing == STEALTHCHOP) {
    VF("MSG: StepDirDriver Axis"); V(axisNumber); VL(", TMC standstill automatic current calibration");
    setMode(STEALTHCHOP, settings.currentRun, settings.currentRun);
    write(R_GCONF, general);
    write(R_IHOLD_IRUN, current);
    delay(1000);
    modeDecayTracking();
  }
}

#endif
