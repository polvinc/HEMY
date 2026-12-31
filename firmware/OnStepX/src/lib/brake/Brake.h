// HEMY: the brake of the RA axis on a pin of its own (FYSETC ERB V2.0). It is closed by its spring, and open with 24 V.
// On the main board of v2.0 the brake follows the enable wire of the RA driver, without the program.
//
// The motor must hold before the brake opens, and the brake must hold before the motor lets go. Nothing here waits: a program
// such as KStars takes a mount that answers later than 0.1 s for a mount that has refused. The axis itself stays still until
// the brake is open (Axis::poll).
#pragma once

#include "../../Common.h"

#ifndef HEMY_BRAKE_PIN
  #define HEMY_BRAKE_PIN OFF
#endif

#if HEMY_BRAKE_PIN != OFF

#define HEMY_BRAKE_MOTOR_FIRST 50     // ms, the motor holds before the brake opens
#define HEMY_BRAKE_OPENS       100    // ms, the brake is open before the axis may turn
#define HEMY_BRAKE_CLOSES      150    // ms, the brake holds before the motor lets go

class Brake {
  public:
    // closed. Called as early as possible
    void init();

    // switches the RA motor on or off, with the brake, in the right order
    void motor(bool on, int16_t pin, uint8_t onState);

    // the driver has cut its motor by itself: close at once, without waiting for the mount to stop
    void close();

    // the axis may turn
    bool ready();

    // called every 5 ms
    void poll();

  private:
    enum State : uint8_t { CLOSED, MOTOR_FIRST, OPEN, CLOSING };
    State state = CLOSED;
    unsigned long since = 0;
    unsigned long closedAt = 0;       // when the spring was last let go. It needs HEMY_BRAKE_CLOSES to hold
    int16_t enablePin = OFF;
    uint8_t enableOn = LOW;
};

extern Brake brake;

#endif
