// -----------------------------------------------------------------------------------
// HEMY: the Wi-Fi module itself: network settings, restart, update of its program
#pragma once

#include "../Common.h"

#define DEVICE_JSON_SIZE 700

class Device {
  public:
    // before the Wi-Fi starts: remembers the settings as they are stored
    void init();

    // from loop(): stores new settings, restarts, tells the page the strength of the Wi-Fi
    void poll();

    // the password that protects the settings of the module. Refuses for one second after a wrong one
    bool allowed(const char *password);

    // the settings as JSON, without the passwords
    void describe(char *json, size_t size);

    // changes one setting, returns nullptr or what is wrong. Nothing is stored before save()
    const char *change(const char *name, const char *value);
    void save();
    void restart();

    // is this address one of ours? Protects against a page of another web site that would use the browser to reach the mount
    bool isOwnAddress(const char *host);

    // update of the program: begin, write as many times as needed, end. They return nullptr or what is wrong
    const char *updateBegin(size_t size);
    const char *updateWrite(const uint8_t *data, size_t length);
    const char *updateEnd(bool complete);

  private:
    volatile bool saveWanted = false;
    volatile unsigned long restartAt = 0;
    unsigned long facts = 0, wrongAt = 0;
    bool confirmed = false;
};

extern Device device;
