//--------------------------------------------------------------------------------------------------
// telescope mount control, homing

#include "Home.h"

#ifdef MOUNT_PRESENT

#include "../Mount.h"
#include "../goto/Goto.h"
#include "../guide/Guide.h"
#include "../park/Park.h"
#include "../../../lib/tasks/OnTask.h"

// init the home position (according to settings and mount type)
void Home::init() {
  // confirm the data structure size
  if (SettingsSize < sizeof(Settings)) { nv.initError = true; DL("ERR: Home::init(), SettingsSize error"); }

  // write the default settings to NV
  if (!nv.hasValidKey()) {
    VLF("MSG: Mount, home writing defaults to NV");
    nv.writeBytes(NV_MOUNT_HOME_BASE, &settings, sizeof(Settings));
  }

  // get settings from NV
  nv.readBytes(NV_MOUNT_HOME_BASE, &settings, sizeof(Settings));

  #ifndef AXIS1_HOME_DEFAULT
    if (transform.mountType == GEM) position.h = Deg90; else { position.h = 0.0L; position.z = 0.0L; position.aa1 = 0.0L; }
  #else
    if (transform.mountType == ALTAZM) position.z = degToRad(AXIS1_HOME_DEFAULT); else
    if (transform.mountType == ALTALT) position.aa1 = degToRad(AXIS1_HOME_DEFAULT); else position.h = degToRad(AXIS1_HOME_DEFAULT);
  #endif
  #ifndef AXIS2_HOME_DEFAULT
    if (transform.mountType == ALTAZM) position.a = 0.0; else
    if (transform.mountType == ALTALT) position.aa2 = 0.0; else position.d = site.locationEx.latitude.sign*Deg90;
  #else
    if (transform.mountType == ALTAZM) position.a = degToRad(AXIS2_HOME_DEFAULT);
    if (transform.mountType == ALTALT) position.aa2 = degToRad(AXIS2_HOME_DEFAULT); else position.d = degToRad(AXIS2_HOME_DEFAULT);
  #endif

  setReversal();

  position.pierSide = PIER_SIDE_NONE;
}

// HEMY: stop tracking and power the motors, called when nothing refuses the move to home any more
void Home::getReady() {
  wasTracking = mount.isTracking();
  #if AXIS1_SECTOR_GEAR == ON || AXIS2_TANGENT_ARM == OFF
    mount.tracking(false);
  #endif

  // make sure the motors are powered on
  mount.enable(true);
  wasFirstGoto = goTo.firstGoto;
  goTo.firstGoto = false;
}

// move mount to the home position
CommandError Home::request() {
    if (!site.dateIsReady || !site.timeIsReady) return CE_SLEW_ERR_IN_STANDBY;
    if (park.state == PS_PARKED) return CE_SLEW_ERR_IN_PARK;   // HEMY
    if (failed) return CE_SLEW_ERR_HARDWARE_FAULT;             // HEMY: do not turn the same way again
    if (goTo.state != GS_NONE) return CE_SLEW_IN_MOTION;
    guide.stopPulseGuides();                                   // HEMY
    if (guide.state != GU_NONE) {
      if (guide.state == GU_HOME_GUIDE) guide.stop();
      return CE_SLEW_IN_MOTION;
    }

    Coordinate homePosition = getPosition(CR_MOUNT_EQU);

    if (hasSense) {
      #if AXIS1_SECTOR_GEAR == OFF && AXIS2_TANGENT_ARM == OFF
        double a1 = axis1.getInstrumentCoordinate() - homePosition.a1;
        double a2 = axis2.getInstrumentCoordinate() - homePosition.a2;

        // both -180 to 180
        VF("MSG: Mount, homing from a1="); V(radToDeg(a1)); VF(" degrees a2="); V(radToDeg(a2)); VLF(" degrees");
        if (abs(a1) > degToRad(AXIS1_SENSE_HOME_DIST_LIMIT) - abs(arcsecToRad(settings.axis1.senseOffset))) return CE_SLEW_ERR_OUTSIDE_LIMITS;
        if (abs(a2) > degToRad(AXIS2_SENSE_HOME_DIST_LIMIT) - abs(arcsecToRad(settings.axis2.senseOffset))) return CE_SLEW_ERR_OUTSIDE_LIMITS;

        // HEMY: the sensors must agree with the position in memory, and the search stops 20 degrees after the place where home
        // should be. Otherwise a broken sensor would turn an axis by 160 degrees. Near home, or after Home (Reset), there is nothing to compare.
        double margin1 = degToRad(10.0) + abs(arcsecToRad(settings.axis1.senseOffset));
        double margin2 = degToRad(10.0) + abs(arcsecToRad(settings.axis2.senseOffset));
        if (abs(a1) > margin1 || abs(a2) > margin2) searchAll = false;
        if (abs(a1) > margin1 && axis1.homeIsForward() != (a1 < 0.0)) failed = true;
        if (abs(a2) > margin2 && axis2.homeIsForward() != (a2 < 0.0)) failed = true;
        if (failed) return CE_SLEW_ERR_HARDWARE_FAULT;         // the position in memory is not sure either: no goto and no park
      #endif
      getReady();
      #if AXIS1_SECTOR_GEAR == OFF && AXIS2_TANGENT_ARM == OFF
        timeoutAxis1 = searchAll ? 0 : (abs(a1) + margin1 + degToRad(10.0 + SLEW_ACCELERATION_DIST))/goTo.rate*1000.0;
        timeoutAxis2 = searchAll ? 0 : (abs(a2) + margin2 + degToRad(10.0 + SLEW_ACCELERATION_DIST))/(goTo.rate*((AXIS2_SLEW_RATE_PERCENT)/100.0))*1000.0;
        #if HEMY_KIT_HOMING == ON
          // HEMY: swapped or dead sensors must show before a long move. Two different levels that both agree with the memory cannot come
          // from swapped sensors: both axes start together. The same if a homing has already ended well. Otherwise one axis after the other
          bool notSwapped = abs(a1) > margin1 && abs(a2) > margin2 && digitalReadEx(AXIS1_SENSE_HOME_PIN) != digitalReadEx(AXIS2_SENSE_HOME_PIN);
          oneByOne = searchAll || !(sensorsProven || notSwapped);
          if (searchAll) {
            timeoutAxis1 = degToRad(HEMY_HOME_SEARCH_LIMIT)/goTo.rate*1000.0;
            timeoutAxis2 = degToRad(HEMY_HOME_SEARCH_LIMIT)/(goTo.rate*((AXIS2_SLEW_RATE_PERCENT)/100.0))*1000.0;
          }
        #endif
        searchAll = false;

        CommandError e = reset(false);
        if (e != CE_NONE) return e;
        startA1 = a1;
        startA2 = a2;
      #endif

      VLF("MSG: Mount, guiding to home");
      state = HS_HOMING;
      isRequestWithReset = false;
      e = guide.startHome();
      if (e != CE_NONE) { guideDone(false); return e; }
    } else {
      getReady();
      #if AXIS1_SECTOR_GEAR == OFF && AXIS2_TANGENT_ARM == OFF
        VLF("MSG: Mount, moving to home");
        state = HS_HOMING;

        CommandError result = goTo.request(homePosition, PSS_EAST_ONLY, false);
        if (result != CE_NONE) {
          VF("WRN: Mount, moving to home goto failed (code "); V(result); VLF(")");
          state = HS_NONE;
          mount.tracking(wasTracking);                         // HEMY
          goTo.firstGoto = wasFirstGoto;
        }
        return result;
      #else
        #if AXIS1_SECTOR_GEAR == ON
          VLF("MSG: Mount, moving SG to home");
          axis1.setFrequencySlew(goTo.rate);
          axis1.setTargetCoordinate(axis1.getIndexPosition());
          VLF("Mount, axis1 home target coordinates set");
          axis1.autoGoto(degToRadF((float)(SLEW_ACCELERATION_DIST)));
        #endif
        #if AXIS2_TANGENT_ARM == ON
          VLF("MSG: Mount, moving TA to home");
          axis2.setFrequencySlew(goTo.rate*((float)(AXIS2_SLEW_RATE_PERCENT)/100.0F));
          axis2.setTargetCoordinate(axis2.getIndexPosition());
          VLF("Mount, axis2 home target coordinates set");
          axis2.autoGoto(degToRadF((float)(SLEW_ACCELERATION_DIST)));
        #endif
      #endif
    }
  return CE_NONE;
}

// reset mount, moves to the home position first if home switches are present
CommandError Home::requestWithReset() {
  if (hasSense) {
    CommandError result = request();
    isRequestWithReset = true;
    return result;
  } else return reset();
}

// clear home state on abort
void Home::requestAborted() {
  state = HS_NONE;

  // HEMY: stop means stop: tracking does not start again by itself, only with the next goto
  goTo.firstGoto = true;
}

// after finding home switches displace the mount axes as specified
void Home::guideDone(bool success) {
  #if HEMY_KIT_HOMING == ON
    sensorsProven = success;                                   // HEMY
  #endif
  if (!success) {
    // HEMY: home was not found. Go back to the position believed before, and do not claim to be at home
    state = HS_NONE;
    axis1.setInstrumentCoordinate(axis1.getInstrumentCoordinate() + startA1);
    axis2.setInstrumentCoordinate(axis2.getInstrumentCoordinate() + startA2);
    return;
  }

  #if AXIS1_SECTOR_GEAR == OFF && AXIS2_TANGENT_ARM == OFF
    if (useOffset()) {
      reset(isRequestWithReset);

      #if MOUNT_HOME_AT_OFFSETS == OFF
        VF("MSG: Mount, finishing move to home with goto to (");
        double a1 = axis1.getInstrumentCoordinate() - arcsecToRad(site.locationEx.latitude.sign*settings.axis1.senseOffset);
        double a2 = axis2.getInstrumentCoordinate() - arcsecToRad(settings.axis2.senseOffset);
        V(radToDeg(a1)); VF(","); V(radToDeg(a2)); VLF(")");
        axis1.setTargetCoordinate(a1);
        axis1.autoGoto(goTo.getRadsPerSecond());
        axis2.setTargetCoordinate(a2);
        axis2.autoGoto(goTo.getRadsPerSecond());
      #endif
      mount.syncFromOnStepToEncoders = true;

      state = HS_NONE;
    } else {
      state = HS_NONE;
      reset(isRequestWithReset);
    }
  #else
    state = HS_NONE;

    #if AXIS1_SECTOR_GEAR == ON 
      VLF("MSG: Mount, sector gear set origin");
      double h = axis1.getInstrumentCoordinate();
      if (axis1.resetPosition(0.0L) != 0) { DL("WRN: Home::guideDone(), failed to resetPosition Axis1"); exit; }
      axis1.setInstrumentCoordinate(h);
      mount.tracking(wasTracking);
    #endif

    #if AXIS2_TANGENT_ARM == ON 
      VLF("MSG: Mount, tangent arm set origin");
      double d = axis2.getInstrumentCoordinate();
      if (axis2.resetPosition(0.0L) != 0) { DL("WRN: Home::guideDone(), failed to resetPosition Axis2"); exit; }
      axis2.setInstrumentCoordinate(d);
    #endif
  #endif
}

// once homed mark as done
void Home::requestDone() {
  state = HS_NONE;
  reset(false);
}

// reset mount at home
CommandError Home::reset(bool fullReset) {
  #if GOTO_FEATURE == ON
    park.requestPending = false;                               // HEMY
    if (goTo.state != GS_NONE) {
      axis1.autoSlewAbort();
      axis2.autoSlewAbort();
      return CE_SLEW_IN_MOTION;
    }
  #endif
  guide.stopPulseGuides();                                     // HEMY
  if (guide.state != GU_NONE) {
    if (guide.state == GU_HOME_GUIDE) guide.stop();
    return CE_SLEW_IN_MOTION;
  }

  // refresh the home position
  init();

  // stop tracking and set default rate
  mount.tracking(false);
  mount.trackingRate = hzToSidereal(TRACKING_RATE_DEFAULT_HZ);
  mount.trackingRateOffsetRA = 0.0F;
  mount.trackingRateOffsetDec = 0.0F;
  goTo.firstGoto = true;

  tasks.yieldMicros(10000);

  Coordinate homePosition = getPosition(CR_MOUNT);

  if (!goTo.absoluteEncodersPresent) {
    if (axis1.resetPosition(0.0L) != 0) { DL("WRN: Home::reset(), failed to resetPosition Axis1"); }
    if (axis2.resetPosition(0.0L) != 0) { DL("WRN: Home::reset(), failed to resetPosition Axis2"); }

    #if MOUNT_HOME_AT_OFFSETS == OFF
      if (useOffset() && state == HS_HOMING && !fullReset) {
        homePosition.a1 += arcsecToRad(site.locationEx.latitude.sign*settings.axis1.senseOffset);
        homePosition.a2 += arcsecToRad(settings.axis2.senseOffset);
      }
    #endif

    axis1.setInstrumentCoordinate(homePosition.a1);
    axis2.setInstrumentCoordinate(homePosition.a2);
  }

  axis1.setBacklash(mount.settings.backlash.axis1);
  axis2.setBacklash(mount.settings.backlash.axis2);

  axis1.setFrequencySlew(degToRadF(0.1F));
  axis2.setFrequencySlew(degToRadF(0.1F));

  // make sure the motors are powered off
  if (fullReset) {
    failed = false;                                            // HEMY
    #if HEMY_KIT_HOMING == ON
      sensorsProven = false;                                   // HEMY
    #endif
    mount.enable(MOUNT_ENABLE_IN_STANDBY == ON);

    #if GOTO_FEATURE == ON
      goTo.alignReset();
    #endif

    VF("MSG: Mount, reset at home (");
    V(radToDeg(homePosition.a1)); VF(","); V(radToDeg(homePosition.a2));
    VLF(") and in standby");
  } else {
    VF("MSG: Mount, reset at home (");
    V(radToDeg(homePosition.a1)); VF(","); V(radToDeg(homePosition.a2));
    VLF(")");
  }

  return CE_NONE;
}

// get the home position (Mount coordinate system)
Coordinate Home::getPosition(CoordReturn coordReturn) {
  Coordinate homePosition = position;

  homePosition.pierSide = PIER_SIDE_EAST;

  #if MOUNT_HOME_AT_OFFSETS == ON
    if (useOffset()) {
      if (transform.mountType == ALTAZM) {
          homePosition.z += arcsecToRad(settings.axis1.senseOffset);
          homePosition.a += arcsecToRad(settings.axis2.senseOffset);
      } else
      if (transform.mountType == ALTALT) {
          homePosition.aa1 += arcsecToRad(settings.axis1.senseOffset);
          homePosition.aa2 += arcsecToRad(settings.axis2.senseOffset);
      } else {
        homePosition.h += arcsecToRad(site.locationEx.latitude.sign*settings.axis1.senseOffset);
        homePosition.d += arcsecToRad(settings.axis2.senseOffset);
      }
    }
  #endif

  if (transform.mountType == ALTAZM) {
    homePosition.a1 = homePosition.z;
    homePosition.a2 = homePosition.a;
  } else
  if (transform.mountType == ALTALT) {
    homePosition.a1 = homePosition.aa1;
    homePosition.a2 = homePosition.aa2;
  } else {
    homePosition.a1 = homePosition.h;
    homePosition.a2 = homePosition.d;

    if (site.location.latitude >= 0.0) {
      if (homePosition.d > Deg90) {
        homePosition.pierSide = PIER_SIDE_WEST;
        homePosition.h -= Deg180;
        homePosition.d  = Deg180 - homePosition.d;
      }
    } else {
      if (homePosition.d < -Deg90) {
        homePosition.pierSide = PIER_SIDE_WEST;
        homePosition.h -= Deg180;
        homePosition.d  = (-Deg180) - homePosition.d;
      }
    }
  }

  switch (coordReturn) {
    case CR_MOUNT:
    break;
    case CR_MOUNT_EQU:
      if (transform.mountType == ALTAZM) transform.horToEqu(&homePosition);
      if (transform.mountType == ALTALT) transform.aaToEqu(&homePosition);
      transform.hourAngleToRightAscension(&homePosition, true);
    break;
    case CR_MOUNT_ALT:
    case CR_MOUNT_HOR:
      if (transform.isEquatorial()) transform.equToHor(&homePosition);
      else if (transform.mountType == ALTALT) transform.aaToHor(&homePosition);
    break;
    case CR_MOUNT_ALL:
      if (transform.mountType == ALTAZM) transform.horToEqu(&homePosition); else
      if (transform.mountType == ALTALT) transform.aaToEqu(&homePosition); else transform.equToHor(&homePosition);
      transform.hourAngleToRightAscension(&homePosition, true);
    break;
  }

  return homePosition;
}

bool Home::useOffset() {
  if (hasSense && (settings.axis1.senseOffset != 0 || settings.axis2.senseOffset != 0)) return true; else return false;
}

void Home::setReversal() {
  bool latitudeReversal = transform.isEquatorial() && site.locationEx.latitude.sign < 0.0;
  axis1.setReverse(latitudeReversal);
  if (!settings.axis1.senseReverse) axis1.setHomeReverse(latitudeReversal); else axis1.setHomeReverse(!latitudeReversal);
  axis2.setHomeReverse(settings.axis2.senseReverse);
}

Home home;

#endif
