// The HEMY part of the firmware that talks to the board: saved settings, position, motor drivers,
// lost link, and the $BASE commands. Everything here runs in loop(), on the first core.
#pragma once
#include <string>

#include "base_axis.h"
#include "base_rules.h"
#include "base_status.h"
#include "tmc_link.h"

namespace base {

extern hemy::BaseAxis azimuth, altitude;

void motorsOff();                                 // the very first thing of setup()
void begin();
void service(uint32_t nowMs);                     // each pass of loop()

// Around each line of a PC that may move something.
void beginCommand();
// The reason when a move was refused, else nullptr. Takes back the part of the line already accepted.
const char *endCommand();

// True when the line is a $BASE command; reply gets its one-line answer.
bool command(const char *line, std::string &reply);

// An axis stands free in its play, and the move that ends this. False when nothing has started;
// the reason, if there is one, comes from endCommand(). See BaseAxis::takeUpPlay().
bool playLoose();
bool takeUpPlay();

bool moving();
void stopAll();
bool motorsPowered();

// port: 0 = USB, 1 = the line of the mount. A move stops when the port that asked for it is silent.
void hostAskedMove(int port, uint32_t silenceMs = hemy::LinkGuard::kSilenceMs);
void hostHeard(int port, uint32_t nowMs);
// The signs of life of the mount, and their absence. To call after all that has come from the mount was read.
void mountSign(bool moves, uint32_t nowMs);
void watchMount(uint32_t nowMs);

#if !defined(ARDUINO)
void testReset();                                 // tests on the PC: the memory of a board that restarts
#endif

}  // namespace base
