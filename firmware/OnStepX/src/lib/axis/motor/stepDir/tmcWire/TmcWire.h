// -----------------------------------------------------------------------------------
// axis step/dir motor driver TMC2209, one wire for each driver (FYSETC ERB V2.0). HEMY.
// No library: this file knows at any time whether the driver has all its settings. Every order that a TMC2209 accepts adds
// one to its counter IFCNT, and a loss of the 12 V sets the counter back to zero. A driver without its settings would make
// steps eight times too large, so the mount must stop.
#pragma once

#include <Arduino.h>
#include "../../../../../Common.h"

#if defined(HEMY_TMC_WIRE) && defined(STEP_DIR_TMC_UART_PRESENT)

#include "../../Drivers.h"
#include "../StepDirDriver.h"

#ifndef TMC2209_RSENSE
  #define TMC2209_RSENSE 0.11F
#endif

// the hardware behind: TmcWirePio.cpp on the board, sim_tmc2209.cpp in the simulator
bool tmcWireBegin(uint8_t axisNumber, int16_t pin);
// sends 2 or 3 words. samples != NULL: records the wire afterwards. Returns when all is over, after 1.5 ms at most
bool tmcWireTransfer(uint8_t axisNumber, const uint32_t *words, int count, uint32_t *samples);

#if HEMY_STALL_GUARD > 0
  // StallGuard, a help for fast moves only. It feels nothing below 1 degree per second: not in tracking, not at the start of a
  // move. Behind a reducer of 350:1 the axis still pushes hard before the motor stalls: it saves the position, not a finger.
  // HEMY_STALL_GUARD 1 only measures, as the board is delivered. From 2 it stops the move, at a load value of twice this number.
  // :GXU[n]S# shows the lowest load value of the fast moves since the last question (-1: none), then 1 if one was stopped
  struct StallState { int lowest = -1; bool stopped = false; };
  extern StallState stallState[2];
#endif

class StepDirTmcUART : public StepDirDriver {
  public:
    // constructor
    StepDirTmcUART(uint8_t axisNumber, const StepDirDriverPins *Pins, const StepDirDriverSettings *Settings);

    // get driver type code
    inline char getParameterTypeCode() { return 'T'; }

    // set up driver and parameters: microsteps, microsteps goto, hold current, run current, goto current, unused
    void init(float param1, float param2, float param3, float param4, float param5, float param6);

    // validate driver parameters
    bool validateParameters(float param1, float param2, float param3, float param4, float param5, float param6);

    // set microstep mode for tracking
    void modeMicrostepTracking();

    // set microstep mode for slewing
    int modeMicrostepSlewing();

    // set decay mode for tracking
    void modeDecayTracking();

    // set decay mode for slewing
    void modeDecaySlewing();

    // update status info. for driver
    void updateStatus();

    // calibrate the motor driver if required
    void calibrateDriver();

  private:
    void write(uint8_t reg, uint32_t value);
    void writeSure(uint8_t reg, uint32_t value);     // and look that it has arrived
    bool read(uint8_t reg, uint32_t &value);

    // sends all the settings again, and checks that they arrived
    bool configure();
    void setMicrosteps(int microsteps);
    void setMode(int decayMode, float currentRun, float currentHold);

    bool begun = false;
    bool fine = false;                    // low current range, for a better microstep
    uint32_t general = 0x1C0;             // GCONF: settings by this wire, microsteps by this wire, filter on STEP
    uint32_t chopper = 0x10008053;        // CHOPCONF: 256 microsteps by interpolation, blank time 24 clocks, TOFF 3
    uint32_t current = 0;                 // IHOLD_IRUN
    uint8_t  orders = 0;                  // what IFCNT must be
    uint8_t  misses = 0;                  // questions in a row without an answer
    bool     lost = false;                // fault: the driver has lost its settings, or cut its motor
    unsigned long lostTime = 0;
    bool     readStatus = false;
    #if HEMY_STALL_GUARD > 0
      void stallPoll(bool diag);
      bool fast = false;                  // between modeDecaySlewing() and modeDecayTracking()
      unsigned long stallTime = 0;
    #endif
};

#endif
