// The HEMY part of the firmware that talks to the board: saved settings, position, motor drivers,
// lost link, and the $BASE commands. Everything here runs in loop() on core 1, except the reads
// marked "any core".
#pragma once
#include <Arduino.h>

#include "base_axis.h"
#include "base_rules.h"
#include "base_status.h"
#include "tmc_link.h"

namespace base {

struct Hardware {
  hemy::BaseAxis *x, *y;                          // azimuth, altitude
  void (*configureDrivers)(int maX, int maY);     // writes all the settings of both drivers, motors at rest
  HardwareSerial *driverSerial;
  uint8_t addressX, addressY;                     // of the drivers on that line
  int oneWirePin;                                 // pin that sends and receives, -1 when there are two pins
};

void motorsOff(int enablePin);                    // the very first thing of setup()
void begin(const Hardware &hardware);             // after device::begin()
void service(uint32_t nowMs);                     // each pass of loop()

// Around each line of the PC or of the page.
void beginCommand();
// The reason when a move was refused, else nullptr. Takes back the part of the line already accepted.
const char *endCommand();

// True when the line is a $BASE command; reply gets its one-line answer. usb: some answers hold the
// password of the Wi-Fi network, and are given on the USB port only.
bool command(const char *line, bool usb, String &reply);

// Light base: an axis stands free in its play, and the move that ends this. False when nothing has started;
// the reason, if there is one, comes from endCommand(). See BaseAxis::takeUpPlay().
bool playLoose();
bool takeUpPlay();

void hostAskedMove(uint32_t silenceMs = hemy::LinkGuard::kSilenceMs);
void hostHeard(uint32_t nowMs);
void hostClosed();

hemy::BaseSnapshot snapshot();                    // any core

#if !defined(ESP32)
void testReset();                                 // tests on the PC: the memory of a board that restarts
#endif

}  // namespace base
