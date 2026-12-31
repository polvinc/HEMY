// The steps of the motors. A hardware timer makes them, in an interrupt of the second core: nothing that loop() does on the
// first core can make a step late, not even the 1.5 ms without interrupts of a question to a driver.
// One motor at a time. The direction pin is set before start().
#pragma once
#include <cstdint>

namespace steps {

constexpr float kAcceleration = 4000;    // steps/s2: a stop from 3000 steps/s takes 0.7 s and 1114 steps
constexpr uint32_t kHangUs = 250000;     // loop() is silent for longer: the motor stops by itself, with its ramp

void beginTimer();                       // called by setup1(), on the second core: its interrupts are the ones that count
void start(uint8_t stepPin, long count, float speed);
void slowDown();                         // stop with the ramp
bool running();
long done();                             // steps made since start()
float speed();                           // steps/s now
void alive();                            // called at each pass of loop()
bool hung();                             // true once after a stop because loop() was silent
bool stuck();                            // the timer has stopped in the middle of a move: the watchdog must not be fed any more

#if !defined(ARDUINO)
void testReset();                        // tests on the PC: the memory of a board that restarts
#endif

}  // namespace steps
