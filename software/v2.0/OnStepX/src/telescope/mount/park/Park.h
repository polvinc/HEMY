//--------------------------------------------------------------------------------------------------
// telescope mount control
#pragma once

#include "../../../Common.h"

#if defined(MOUNT_PRESENT)

#include "../../Telescope.h"
#include "../coordinates/Transform.h"

#pragma pack(1)
typedef struct ParkPosition {
  float h;
  float d;
  PierSide pierSide;
} ParkPosition;

#define ParkSettingsSize 15
typedef struct ParkSettings {
  ParkPosition position;
  bool         saved;
  ParkState    state;
  long         wormSensePositionSteps;
} ParkSettings;
#pragma pack()

class Park {
  public:
    void init();

    bool command(char *reply, char *command, char *parameter, bool *supressFrame, bool *numericReply, CommandError *commandError);

    // sets a park position
    CommandError set();

    // move the mount to the park position
    CommandError request();

    // HEMY: start a park that was asked for during a goto or a move, now that the axes have stopped
    void startPending();

    // clear park state on abort
    void requestAborted();

    // once parked save the park state
    void requestDone();

    // returns a parked telescope to operation
    CommandError restore(bool withTrackingOn);

    // resets park state, clears any errors but does not erase the park position
    // HEMY: the state is saved too, else a park, a Home (Reset) and a power cut bring back the old park position
    inline void reset() { requestPending = false; state = PS_UNPARKED; settings.state = state; nv.updateBytes(NV_MOUNT_PARK_BASE, &settings, sizeof(ParkSettings)); }

    // check input pin to initiate park operation
    void signal();

    ParkState state;

    bool requestPending = false;           // HEMY: a park waits for the axes to stop

    ParkSettings settings = {{0, 0, PIER_SIDE_NONE}, false, PS_UNPARKED, 0};

  private:
    uint8_t parkSenseHandle = 0;
    uint8_t parkSignalHandle = 0;
    bool wasTracking = false;
};

extern Park park;

#endif
