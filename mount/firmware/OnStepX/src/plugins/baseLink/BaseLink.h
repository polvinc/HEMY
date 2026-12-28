// HEMY v2.1: the Polar Base Light behind the mount. The computer sees two serial ports on its one USB cable: the mount,
// and the base. This plugin carries the bytes of the second port to the base and back. It understands none of them.
// Switched on by HEMY_BASE_LINK in Config.h, which chooses it as PLUGIN8. It needs Tools > USB Type > Dual Serial.
#pragma once

#include "../../Common.h"

#if HEMY_BASE_LINK == ON

// H1 pin 3, from the base, through the 5 V buffer of the link board and the divider of the main board
#define BASE_LINK_RX_PIN 2
// H1 pin 4, to the base
#define BASE_LINK_TX_PIN 33
// the speed of the base. The one that the computer asks for on the second port does not matter
#define BASE_LINK_BAUD   115200

class BaseLink {
  public:
    void init();
    void poll();

  private:
    bool dtr = false;         // the computer has the second port open
    bool listening = false;   // somebody is there to read the answers
};

extern BaseLink baseLink;

#endif
