// HEMY v2.1: the Polar Base behind the mount. The computer sees two serial ports on its one USB cable: the mount,
// and the base. This plugin carries the bytes of the second port to the base and back.
// Switched on by HEMY_V21 in Config.h, which chooses it as PLUGIN8. On a Teensy it needs Tools > USB Type > Dual Serial.
//
// The web page of the mount drives the base too, by the commands of the mount:
//   :XBS#         state: age of the last line of the base in 0.1 s (-1 = never heard), 1 if the computer has the port open,
//                 length of the last line <BASE|...>, last short answer of the base. Example: 3,0,412,ok#
//                 While somebody asks for it and the computer does not use the base, the mount asks the base for its state
//   :XBR[n]#      part n (from 0) of the last line <BASE|...>, 60 letters at most, empty after the end
//   :XBP#         last line <Idle|MPos:...>, 60 letters at most
//   :XBT[text]#   sends one line to the base, for example :XBT$R=5.0,0#. Answer 1, or 0 if it was not sent:
//                 the computer uses the base, or the line before is still under way. The stop, :XBT!#, always goes
#pragma once

#include "../../Common.h"

#if HEMY_BASE_LINK == ON

#if HEMY_ERB == ON
  // header of the ERB, 3.3 V: UART1
  #define BASE_LINK_RX_PIN 5
  #define BASE_LINK_TX_PIN 4
#else
  // H1 pin 3, from the base, through the 5 V buffer of the link board and the divider of the main board
  #define BASE_LINK_RX_PIN 2
  // H1 pin 4, to the base
  #define BASE_LINK_TX_PIN 33
#endif
// the speed of the base. The one that the computer asks for on the second port does not matter
#define BASE_LINK_BAUD   115200

#define BASE_LINE_SIZE   600    // the line <BASE|...> has 560 letters at most
#define BASE_PART_SIZE   60
#define BASE_PAGE_TIME   5000   // ms: a page that has asked nothing for this long is closed

class BaseLink {
  public:
    void init();
    void poll();
    bool command(char *reply, char *command, char *parameter, bool *supressFrame, bool *numericReply, CommandError *commandError);

  private:
    void hear(uint8_t c);
    void lineDone();
    bool say(const char *text);

    bool dtr = false;         // the computer has the second port open
    bool listening = false;   // somebody is there to read the answers

    char line[BASE_LINE_SIZE] = "";    // the line that is arriving
    int  lineLength = 0;
    char state[BASE_LINE_SIZE] = "";   // the last <BASE|...>
    char place[BASE_PART_SIZE + 1] = ""; // the last <Idle|MPos:...>
    char answer[62] = "";              // the last short answer. With it, the answer of :XBS# has 72 letters, and 80 is the limit
    unsigned long heard = 0, asked = 0, pageSeen = 0, spoken = 0;
    bool everHeard = false, page = false, own = false, placeOk = false;
};

extern BaseLink baseLink;

#endif
