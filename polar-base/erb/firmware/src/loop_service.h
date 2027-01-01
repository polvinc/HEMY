// The alignment that the board runs by itself, with the errors that N.I.N.A. sends ("Controller aligns").
// main.cpp ticks it with the state of the axes and carries out the command that it returns, on the same path as a
// jog of a PC. From OAPA 1.3.7 by Michele Bergo (MIT, see LICENSE-OAPA).
#pragma once
#include <cstddef>
#include <cstdint>

namespace loopservice {

constexpr double kMoveCapArcmin = 30;  // largest correction, and largest $R= move, when the PC gives none

const char *tick(uint32_t nowMs, long stepsX, long stepsY, bool runningX, bool runningY);

// N.I.N.A. bridge (see nina_bridge.h).
void fedBy(int port);  // the port that has sent the last of these orders: its silence stops the motors
int feederPort();
void ninaReading(double azArcmin, double altArcmin, uint32_t nowMs);
void ninaFactors(double factorX, double factorY);
void ninaBacklash();
void ninaTolerance(double arcmin);
void ninaMoveCap(double arcmin);
// Calibrate before the next alignment N.I.N.A. feeds (or now, if its readings are already coming).
void ninaCalibrateStart(uint32_t nowMs, bool alignAfter = true);
void ninaCalibrateStop();
size_t ninaCalibrationStatus(char *out, size_t len);
void ninaStart();
void ninaStop();
void motionRefused(const char *why);  // HEMY: a leg was refused (soft limit, unknown position): the run ends
void pcGone(const char *why = "the PC is gone");  // HEMY: the PC is silent, or the mount moves: nothing it feeds may go on
uint32_t pcSilenceMs();               // HEMY: silence allowed to the PC during the move just started, 0 = not its move
void stoppedByPerson();               // HEMY: "!" or STOP: no new run until the PC asks for one again
void ninaUserMotion();                // a jog or STOP ends a run that N.I.N.A. is feeding
size_t ninaStatus(char *out, size_t len);
// $R=: a relative move in arcminutes on both axes. Returns nullptr when the move starts, else why it was refused (the
// reply is "error"; the reason goes to the event log). Ends a run N.I.N.A. is feeding, like a jog.
const char *ninaRelativeMove(double azArcmin, double altArcmin, uint32_t nowMs);
size_t ninaRelativeStatus(char *out, size_t len);

#if !defined(ARDUINO)
void testReset();
#endif

}  // namespace loopservice
