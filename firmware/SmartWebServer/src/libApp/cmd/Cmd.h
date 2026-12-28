// -----------------------------------------------------------------------------------
// The serial port of OnStep, and commands in the plain LX200 way
#pragma once

#include "../../Common.h"

class OnStepCmd {
  public:
    // HEMY: opens the port
    void init();

    // HEMY: one user of the port at a time. processCommand() does it by itself
    void lock();
    void unlock();

    void setBaud(long baud);

    // returns OnStep command to set a given baud rate
    const char* highSpeedCommsStr(long baud);

    // flushes the receive buffer
    char serialRecvFlush();

    // low level smart LX200 aware command and response (up to 80 chars) over serial (includes any '#' frame char)
    // the response must have room for 80 characters
    bool processCommand(const char* cmd, char* response, long timeOutMs);
};

extern int cmdTimeout;
extern OnStepCmd onStep;
