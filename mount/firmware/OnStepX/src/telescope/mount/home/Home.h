//--------------------------------------------------------------------------------------------------
// telescope mount home control
#pragma once

#include "../../../Common.h"

#ifdef MOUNT_PRESENT

#include "../../../libApp/commands/ProcessCmds.h"
#include "../coordinates/Transform.h"

enum HomeState: uint8_t {HS_NONE, HS_HOMING};

#pragma pack(1)
#define SettingsSize 11
typedef struct HomeSense {
  long senseOffset;
  bool senseReverse;
} HomeSense;
typedef struct Settings {
  bool automaticAtBoot;
  HomeSense axis1;
  HomeSense axis2;
} Settings;
#pragma pack()

class Home {
  public:
    // init the home position (according to settings and mount type)
    void init();

    bool command(char *reply, char *command, char *parameter, bool *supressFrame, bool *numericReply, CommandError *commandError);

    // move mount to the home position
    CommandError request();

    // reset mount, moves to the home position first if home switches are present
    CommandError requestWithReset();

    // clear home state on abort
    void requestAborted();

    // after finding home switches displace the mount axes as specified
    void guideDone(bool success);

    // once homed mark as done
    void requestDone();

    // reset mount at home
    CommandError reset(bool fullReset = true);

    // get the home position (Mount coordinate system)
    Coordinate getPosition(CoordReturn coordReturn = CR_MOUNT_EQU);

    // home sensing
    bool useOffset();

    // allow axis1 by latitude reversal and home switch reversal
    void setReversal();

    bool hasSense = (((AXIS1_SENSE_HOME) != OFF) && ((AXIS2_SENSE_HOME) != OFF)) || \
                    (((AXIS1_SECTOR_GEAR) == ON) && ((AXIS1_SENSE_HOME) != OFF)) || \
                    (((AXIS2_TANGENT_ARM) == ON) && ((AXIS2_SENSE_HOME) != OFF));

    Settings settings = {MOUNT_AUTO_HOME_DEFAULT == ON, {AXIS1_SENSE_HOME_OFFSET, false}, {AXIS2_SENSE_HOME_OFFSET, false}};

    bool isRequestWithReset = false;

    HomeState state;

    bool failed = false;                   // HEMY: a sensor was not found, or disagrees with the memory: homing, goto and park are refused until Home (Reset)
    bool searchAll = false;                // HEMY: set by Home (Reset): the next homing trusts the sensors only, over HEMY_HOME_SEARCH_LIMIT
    unsigned long timeoutAxis1 = 0;        // HEMY: longest search of each axis in ms, 0 = whole travel
    unsigned long timeoutAxis2 = 0;
    double startA1 = 0.0, startA2 = 0.0;   // HEMY: distance from home believed before the homing
    #if HEMY_KIT_HOMING == ON
      bool oneByOne = false;               // HEMY: this homing turns RA first, then DEC: a sensor only counts if its own axis, alone, makes it change
      bool sensorsProven = false;          // HEMY: a homing has ended well since the power-up or Home (Reset): the sensors are neither swapped nor dead
    #endif

  private:
    // HEMY: stop tracking and power the motors before a move to home
    void getReady();

    bool wasTracking = false;
    bool wasFirstGoto = false;             // HEMY
    Coordinate position;

};

extern Home home;

#endif
