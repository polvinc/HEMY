// HEMY: the brake of the RA axis, see Brake.h
#include "Brake.h"

#if HEMY_BRAKE_PIN != OFF

#include "../tasks/OnTask.h"

void brakeWrapper() { brake.poll(); }

void Brake::init() {
  digitalWrite(HEMY_BRAKE_PIN, LOW);
  pinMode(HEMY_BRAKE_PIN, OUTPUT);
  digitalWrite(HEMY_BRAKE_PIN, LOW);
}

void Brake::motor(bool on, int16_t pin, uint8_t onState) {
  if (enablePin == OFF) tasks.add(5, 0, true, 1, brakeWrapper, "Brake");
  enablePin = pin;
  enableOn = onState;

  if (on) {
    digitalWriteEx(enablePin, enableOn);
    if (state == CLOSED || state == CLOSING) { state = MOTOR_FIRST; since = millis(); }
  } else
  if (state == OPEN) close(); else
  if (state == MOTOR_FIRST && millis() - closedAt < HEMY_BRAKE_CLOSES) {
    // off, on, off in a hurry: the brake is still on its way
    state = CLOSING;
    since = closedAt;
  } else
  if (state != CLOSING) {
    // it has not opened yet
    digitalWriteEx(enablePin, !enableOn);
    state = CLOSED;
  }
}

void Brake::close() {
  if (state != OPEN && state != MOTOR_FIRST) return;
  digitalWrite(HEMY_BRAKE_PIN, LOW);
  if (state == OPEN) closedAt = millis();
  state = CLOSING;
  since = closedAt;
}

void Brake::poll() {
  unsigned long time = millis() - since;
  if (state == MOTOR_FIRST && time >= HEMY_BRAKE_MOTOR_FIRST) { digitalWrite(HEMY_BRAKE_PIN, HIGH); state = OPEN; since = millis(); } else
  if (state == CLOSING && time >= HEMY_BRAKE_CLOSES) { digitalWriteEx(enablePin, !enableOn); state = CLOSED; }
}

bool Brake::ready() { return state == OPEN && millis() - since >= HEMY_BRAKE_OPENS; }

Brake brake;

#endif
