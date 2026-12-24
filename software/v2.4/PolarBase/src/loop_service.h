// The alignment loop on core 1. main.cpp ticks it from serviceWebSide() with
// the steppers' state and executes the returned command through
// runWebCommand(), the same path as a web jog. Simulation mode is off at boot.
#pragma once
#include <cstddef>
#include <cstdint>

namespace loopservice {

const char *tick(uint32_t nowMs, bool ninaActive, long stepsX, long stepsY, bool runningX, bool runningY);
void notePassMicros(uint32_t micros);

// N.I.N.A. bridge (see nina_bridge.h). Called from the serial handler, which
// runs on the same loop() pass as tick(), so no locking is needed.
void ninaReading(double azArcmin, double altArcmin, uint32_t nowMs);
void ninaFactors(double factorX, double factorY);
void ninaBacklash(char axis, char mode, double plusArcmin, double minusArcmin);
void ninaTolerance(double arcmin);
void ninaMoveCap(double arcmin);
// Calibrate before the next alignment N.I.N.A. feeds (or now, if its readings are
// already coming). Without factors from the plugin the board calibrates anyway.
void ninaCalibrateStart(uint32_t nowMs, bool alignAfter = true);
void ninaCalibrateStop();
size_t ninaCalibrationStatus(char *out, size_t len);
void ninaStart();
void ninaStop();
void motionRefused(const char *why);  // HEMY: a leg was refused (soft limit, unknown position): the run ends
bool pcGone();                         // HEMY: the PC is silent or has left: nothing it feeds may go on. true = something was
uint32_t pcSilenceMs();               // HEMY: silence allowed to the PC during the move just started, 0 = not its move
void stoppedByPerson(uint32_t nowMs); // HEMY: "!" or STOP: no new run until the PC asks for one again
void ninaUserMotion();  // a jog or STOP from N.I.N.A. ends a run N.I.N.A. is feeding
size_t ninaStatus(char *out, size_t len);
// $R=: a relative move in arcminutes on both axes with the board's factors and backlash
// legs. Returns nullptr when the move starts, else why it was refused (the reply is
// "error"; the reason goes to the event log). Ends a run N.I.N.A. is feeding, like a jog.
const char *ninaRelativeMove(double azArcmin, double altArcmin, uint32_t nowMs);
size_t ninaRelativeStatus(char *out, size_t len);

#if !defined(ESP32)
void testReset();
#endif

}  // namespace loopservice
