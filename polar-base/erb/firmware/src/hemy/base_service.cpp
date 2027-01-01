#include "base_service.h"

#include <Arduino.h>

#include "../events.h"
#include "../loop_service.h"
#include "../steps.h"
#include "../store.h"
#include "../wire.h"

namespace base {

using hemy::AxisId;
using hemy::BaseVerb;
using hemy::DriverLink;

hemy::BaseAxis azimuth{AxisId::Az}, altitude{AxisId::Alt};

namespace {

constexpr uint32_t kServiceForMs = 600000;   // the bench mode ends by itself after 10 minutes
constexpr uint32_t kAskEveryMs = 500;        // one question to the drivers, each in turn
constexpr uint32_t kCoolForMs = 30000;       // after a heat warning
constexpr int kLostAfter = 3;                // questions without an answer in a row

constexpr char kLost[] = "the motor drivers do not answer: is the 12 V on", kHot[] = "a motor driver is too hot: wait",
               kMemory[] = "the memory of the board cannot be written";
const char *const kNoRod = hemy::kRodUnknown.s;
constexpr hemy::Block kBlockLost{kLost, "drivers"}, kBlockMemory{kMemory, "memory"}, kBlockHot{kHot, "hot"}, kBlockService{"service mode is on", "service"},
    kBlockRod{hemy::kRodUnknown.s, "rod"}, kBlockConfirm{hemy::kPositionToConfirm.s, "confirm"}, kBlockUnknown{hemy::kPositionUnknown.s, "unknown"},
    kBlockMount{"the mount is moving", "mount"}, kFree{nullptr, nullptr};

store::Settings set;
bool known = false, proposal = false;
long proposalAz = 0, proposalAlt = 0;  // raw steps
double marginAz = 0, marginAlt = 0;
const char *why = "";
hemy::Block block = kBlockUnknown;
bool service_ = false;
int serviceMa = hemy::kServiceMa;
uint32_t serviceSinceMs = 0;
hemy::LinkGuard guard;
hemy::MountWatch mount;

// --- the two drivers -------------------------------------------------------------------------
DriverLink link_ = DriverLink::Lost;
bool hot = false, memoryBad = false;
uint32_t hotSinceMs = 0, askAtMs = 0;
int misses[2] = {}, askDriver = 0;

bool rodMissing() { return hemy::rodOf(set.rodMm) == nullptr; }

void updateBlocked() {
  block = link_ == DriverLink::Lost ? kBlockLost : memoryBad ? kBlockMemory : hot ? kBlockHot : service_ ? kBlockService : rodMissing() ? kBlockRod
          : known ? (mount.moves() ? kBlockMount : kFree) : proposal ? kBlockConfirm : kBlockUnknown;
  hemy::blocked() = block.text;
}

bool setUpDrivers() {
  const bool x = wire::configure(0, service_ ? serviceMa : set.maX), y = wire::configure(1, service_ ? serviceMa : set.maY);
  return x && y;
}

// Both drivers answer; kept: neither has lost its 12 V since the last clearPowerFlags().
bool readDrivers(bool &kept) {
  kept = true;
  bool all = true;
  for (int i = 0; i < 2; ++i) {
    uint32_t ioin = 0, gstat = 0;
    if (!wire::read(i, hemy::kRegIoin, ioin) || !hemy::isTmc2209(ioin) || !wire::read(i, hemy::kRegGstat, gstat)) { all = false; continue; }
    misses[i] = 0;
    if (hemy::gstatHasReset(gstat)) kept = false;
  }
  return all;
}

// Only once the new state of the position is saved: the drivers report a power cut only once.
void clearPowerFlags() {
  for (int i = 0; i < 2; ++i) wire::write(i, hemy::kRegGstat, 0x07);
}

bool saveRecord(bool atRest) {
  const hemy::RestRecord r = proposal ? hemy::makeRecord(proposalAz, proposalAlt, atRest, hemy::Place::ToConfirm, marginAz, marginAlt)
      : hemy::makeRecord(azimuth.rawPosition(), altitude.rawPosition(), atRest, known ? hemy::Place::Known : hemy::Place::Unknown, marginAz, marginAlt);
  const bool saved = store::savePlace(r);
  if (saved == memoryBad) {
    memoryBad = !saved;
    events::add("memory", "%s", saved ? "written again" : kMemory);
    updateBlocked();
  }
  return saved;
}

void saveSettings() {
  if (store::saveSettings(set)) return;
  memoryBad = true;
  updateBlocked();
  events::add("memory", "the settings are not saved");
}

void applyLimits() {
  azimuth.setLimits(hemy::softLimits(AxisId::Az, marginAz));
  altitude.setLimits(hemy::softLimits(AxisId::Alt, marginAlt, set.rodMm));
}

// After a start, or when the drivers have lost their 12 V while the board stayed on.
void locate(bool driversAnswer, bool powerKept) {
  hemy::BootInputs in;
  store::readPlace(in.record);
  in.driversAnswer = driversAnswer;
  in.powerKept = powerKept;
  in.startOnMarks = set.startMarks;
  in.marksLatitude = set.marksLatitude;
  hemy::BootPosition p = hemy::decideBoot(in);
  if (rodMissing()) {  // the limits depend on the rod: no rod, no position
    p = hemy::BootPosition();
    p.why = "the rod was never told";
  }
  known = p.place == hemy::Place::Known;
  proposal = p.place == hemy::Place::ToConfirm;
  marginAz = p.marginAz;
  marginAlt = p.marginAlt;
  why = p.why;
  proposalAz = p.rawAz;
  proposalAlt = p.rawAlt;
  azimuth.declare(p.rawAz);
  altitude.declare(p.rawAlt);
  if (!known) {
    azimuth.forget();
    altitude.forget();
  }
  applyLimits();
  if (known || proposal) saveRecord(true);
  if (driversAnswer) clearPowerFlags();
  updateBlocked();
  events::add("position", "%s: %s", known ? "known" : "NOT known", why);
}

// The owner has said it, with the 12 V on: an earlier power cut does not count any more.
void declareAt(long rawAz, long rawAlt, double newMarginAz, double newMarginAlt, const char *reason) {
  known = true;
  proposal = false;
  marginAz = newMarginAz;
  marginAlt = newMarginAlt;
  why = reason;
  azimuth.declare(rawAz);
  altitude.declare(rawAlt);
  applyLimits();
  saveRecord(true);
  bool kept = false;
  if (setUpDrivers() && readDrivers(kept)) {
    clearPowerFlags();
    link_ = DriverLink::Ok;
  }
  updateBlocked();
  events::add("position", "azimuth %.2f, altitude %.2f: %s", hemy::azDegrees(rawAz), hemy::altDegrees(rawAlt), reason);
}

// Only the owner can say where the base is now: also after the next power-ups.
void losePosition(const char *reason) {
  known = proposal = false;
  marginAz = marginAlt = 0;
  why = reason;
  azimuth.forget();
  altitude.forget();
  applyLimits();
  saveRecord(true);
  updateBlocked();
  events::add("position", "NOT known: %s", reason);
}

// --- called by the motor bus -------------------------------------------------------------------
const char *lossPending = nullptr;  // forget the position as soon as the motors stand still

void lostDrivers() {
  link_ = DriverLink::Lost;
  updateBlocked();
  events::add("drivers", "%s", kLost);
}

bool beforeMotion() {
  if (link_ == DriverLink::Lost) return false;  // also for the second axis of an order
  bool kept = true;
  if (!readDrivers(kept)) { lostDrivers(); return false; }
  if (!kept) {
    // The 12 V was cut and came back since the last move: look at the position again, then let the PC ask again.
    setUpDrivers();
    locate(true, false);
    return false;
  }
  // A driver that does not take its settings could have any current: nothing turns.
  if (!setUpDrivers()) { lostDrivers(); return false; }
  return saveRecord(false);  // "on its way": written before the motors have current, never while they turn
}

// The watch needs some seconds to notice a cut. So the drivers are asked once more before the
// place is written down as good.
void afterMotion() {
  if (lossPending == nullptr) {
    bool kept = true;
    if (!readDrivers(kept)) lossPending = "the drivers stopped answering during a move";
    else if (!kept) lossPending = "the 12 V was cut during a move";
    for (int i = 0; i < 2 && lossPending == nullptr; ++i) {
      uint32_t status = 0, flags = 0;
      const bool off = (wire::read(i, hemy::kRegDrvStatus, status) && hemy::decodeDrvStatus(status).offByItself) ||
                       (wire::read(i, hemy::kRegGstat, flags) && (flags & 6) != 0);  // a fault since the last move, or not enough volts
      if (off) lossPending = "a driver switched its motor off during a move";
    }
  }
  if (lossPending == nullptr) saveRecord(true);
}

// --- watching the drivers ----------------------------------------------------------------------
void handleStatus(uint32_t value, uint32_t nowMs) {
  const hemy::DriverStatus s = hemy::decodeDrvStatus(value);
  const char *name = askDriver == 0 ? "azimuth" : "altitude";
  if (s.offByItself && lossPending == nullptr && moving()) {
    events::add("drivers", "%s driver has switched its motor off", name);
    stopAll();
    lossPending = "a driver switched its motor off during a move";
  }
  if (s.hotWarning || s.offByItself) {
    if (!hot) {
      events::add("drivers", "%s driver too hot: stopped", name);
      stopAll();
    }
    hot = true;
    hotSinceMs = nowMs;
    updateBlocked();
  } else if (hot && static_cast<uint32_t>(nowMs - hotSinceMs) >= kCoolForMs) {
    hot = false;
    updateBlocked();
    events::add("drivers", "cool again");
  }
}

void missed() {
  if (link_ == DriverLink::Lost || ++misses[askDriver] < kLostAfter) return;
  lostDrivers();
  if (moving()) lossPending = "the drivers stopped answering during a move";
  stopAll();
}

void watchDrivers(uint32_t nowMs) {
  if (static_cast<uint32_t>(nowMs - askAtMs) < kAskEveryMs) return;
  askAtMs = nowMs;
  askDriver = 1 - askDriver;
  uint32_t value = 0;
  if (!wire::read(askDriver, hemy::kRegDrvStatus, value)) { missed(); return; }
  misses[askDriver] = 0;
  if (link_ == DriverLink::Lost && !moving() && !hemy::bus().inMotion()) {
    // They answer again, or for the first time: were they without 12 V?
    bool kept = true;
    if (!readDrivers(kept) || !setUpDrivers()) return;
    link_ = DriverLink::Ok;
    events::add("drivers", kept ? "both drivers answer" : "the 12 V is back");
    if (!kept) locate(true, false);
    updateBlocked();
    return;
  }
  handleStatus(value, nowMs);
}

// --- settings ----------------------------------------------------------------------------------
void loadSettings() {
  set = store::Settings();
  const hemy::MotorSettings d = hemy::motorDefaults();
  set.maX = d.maX;
  set.maY = d.maY;
  set.approachX = d.az.approach;
  set.reliefX = d.az.relief;
  set.approachY = d.alt.approach;
  set.reliefY = d.alt.relief;
  store::readSettings(set);
  if (set.maX < hemy::kMinRunMa || set.maX > hemy::kMaxAzMa) set.maX = d.maX;
  if (set.maY < hemy::kMinRunMa || set.maY > hemy::kMaxAltMa) set.maY = d.maY;
  if (!hemy::validTuning(set.approachX, set.reliefX)) { set.approachX = d.az.approach; set.reliefX = d.az.relief; }
  if (!hemy::validTuning(set.approachY, set.reliefY)) { set.approachY = d.alt.approach; set.reliefY = d.alt.relief; }
}

void applySettings() {
  azimuth.setTuning({set.approachX, set.reliefX});
  altitude.setTuning({set.approachY, set.reliefY});
  azimuth.setReversed((set.invertX != 0) != hemy::kReversedX);
  altitude.setReversed((set.invertY != 0) != hemy::kReversedY);
}

std::string errorText(const char *text) { return std::string("error: ") + text; }

// Between the metal stops of the rod in use? A place outside is a wrong rod or a wrong measure.
// The text is rounded inward.
bool possible(double value, hemy::Range stops, const char *what, const char *unit, std::string &reply) {
  if (rodMissing()) { reply = errorText(kNoRod); return false; }
  if (value >= stops.lo - 1e-6 && value <= stops.hi + 1e-6) return true;
  char text[80];
  std::snprintf(text, sizeof text, "with the rod of %d mm the %s is %.1f to %.1f %s", static_cast<int>(set.rodMm), what,
                std::ceil(stops.lo * 10 - 1e-3) / 10, std::floor(stops.hi * 10 + 1e-3) / 10, unit);
  reply = errorText(text);
  return false;
}

std::string tellRod(int mm) {
  if (mm == set.rodMm) return "ok";
  losePosition("the rod was changed");  // first of all: also if the power goes now
  set.startMarks = 0;                   // the marks were those of the other rod
  set.marksLatitude = 0;
  set.rodMm = mm;
  saveSettings();
  applyLimits();
  updateBlocked();
  events::add("settings", "rod of %d mm", mm);
  return "ok";
}

void storeMarks(double latitude) {
  if (latitude == set.marksLatitude) return;
  set.marksLatitude = latitude;
  saveSettings();
}

// The gap, measured with a caliper, gives the altitude. The azimuth stays as it is known, or is in its middle.
std::string tellGap(double mm, bool middle) {
  std::string reply;
  if (!possible(mm, hemy::gapStops(set.rodMm), "gap", "mm", reply)) return reply;
  if (!known && !middle) return errorText("azimuth not known: put it in its middle, then send gap,MM,middle");
  const double latitude = hemy::latitudeFromGap(mm);
  if (middle) storeMarks(latitude);
  declareAt(middle ? 0 : azimuth.rawPosition(), std::lround(hemy::altRaw(latitude)), middle ? 0 : marginAz, 0, "altitude given by the gap");
  return "ok";
}

std::string execute(const hemy::BaseCommand &c) {
  if (c.verb == BaseVerb::Invalid) return errorText(c.error);
  if (moving() || hemy::bus().inMotion()) return errorText("wait until the motors stand still");
  if (c.verb == BaseVerb::Set || c.verb == BaseVerb::Latitude || c.verb == BaseVerb::Middle) {
    std::string reply;
    const double latitude = c.verb == BaseVerb::Set ? c.b : c.hasA ? c.a : set.marksLatitude;
    if (rodMissing()) return errorText(kNoRod);
    if (latitude != 0 && !possible(latitude, hemy::altStops(set.rodMm), "latitude", "degrees", reply)) return reply;
  }
  switch (c.verb) {
    case BaseVerb::Middle: {
      const double latitude = c.hasA ? c.a : set.marksLatitude;
      if (latitude < hemy::kMarksLatitudeMin) return errorText(hemy::kNoMarksMiddle.s);
      storeMarks(latitude);
      declareAt(0, std::lround(hemy::altRaw(latitude)), 0, 0, "on its marks");
      return "ok";
    }
    case BaseVerb::Set: declareAt(std::lround(hemy::azRaw(c.a)), std::lround(hemy::altRaw(c.b)), 0, 0, "given by the owner"); return "ok";
    case BaseVerb::Confirm:
      if (known) return "ok";
      if (!proposal) return errorText("there is no saved position to confirm");
      declareAt(proposalAz, proposalAlt, marginAz, marginAlt, "saved position confirmed");
      return "ok";
    case BaseVerb::Forget: losePosition("asked by the owner"); return "ok";
    case BaseVerb::Start:
      if (c.on && set.marksLatitude < hemy::kMarksLatitudeMin) return errorText(hemy::kNoMarksStart.s);
      set.startMarks = c.on;
      saveSettings();
      return "ok";
    case BaseVerb::Latitude: storeMarks(c.a); return "ok";
    case BaseVerb::Rod: return tellRod(static_cast<int>(c.a));
    case BaseVerb::Gap: return tellGap(c.a, c.on);
    case BaseVerb::Current:
      set.maX = static_cast<int32_t>(std::lround(c.a));
      set.maY = static_cast<int32_t>(std::lround(c.b));
      saveSettings();
      return "ok";
    case BaseVerb::Tuning:
      (c.axis == 'X' ? set.approachX : set.approachY) = static_cast<int32_t>(std::lround(c.a));
      (c.axis == 'X' ? set.reliefX : set.reliefY) = static_cast<int32_t>(std::lround(c.b));
      saveSettings();
      applySettings();
      return "ok";
    case BaseVerb::Invert: {
      uint8_t &inverted = c.axis == 'X' ? set.invertX : set.invertY;
      // The steps counted until now went the other way.
      if ((known || proposal) && c.on != (inverted != 0)) losePosition("a motor was inverted");
      inverted = c.on;
      saveSettings();
      applySettings();
      events::add("direction", "%s motor %s", c.axis == 'X' ? "azimuth" : "altitude", c.on ? "inverted" : "normal");
      return "ok";
    }
    case BaseVerb::Service:
      service_ = c.on;
      serviceMa = static_cast<int>(std::lround(c.a));
      serviceSinceMs = millis();
      updateBlocked();
      events::add("service", "%s", c.on ? "bench mode on: no soft limits" : "bench mode off");
      return "ok";
    case BaseVerb::Turn:
    case BaseVerb::Motor: {
      if (!service_) return errorText("send service,on first");
      if (link_ == DriverLink::Lost) return errorText(kLost);
      if (memoryBad) return errorText(kMemory);
      if (hot) return errorText(kHot);
      if (mount.moves()) return errorText(kBlockMount.text);
      serviceSinceMs = millis();
      proposal = false;  // a saved position is worth nothing after this
      const AxisId id = c.axis == 'X' ? AxisId::Az : AxisId::Alt;
      const double perTurn = c.verb == BaseVerb::Motor ? hemy::kRawPerMotorTurn : hemy::rawPerWheelTurn(id);
      (c.axis == 'X' ? azimuth : altitude).benchMove(std::lround(c.a * perTurn), hemy::kServiceRawSpeed);
      return "ok";
    }
    default: return errorText("unknown command of the base");
  }
}

hemy::BaseSnapshot collect() {
  hemy::BaseSnapshot s;
  s.known = known;
  s.proposal = proposal;
  s.moving = moving();
  s.powered = hemy::bus().powered();
  s.startMarks = set.startMarks;
  s.service = service_;
  s.hot = hot;
  s.drivers = link_;
  if (known) {
    s.azDeg = azimuth.currentPosition() / hemy::kUnitsPerDegree;
    s.altDeg = altitude.currentPosition() / hemy::kUnitsPerDegree;
  } else if (proposal) {
    s.azDeg = hemy::azDegrees(proposalAz);
    s.altDeg = hemy::altDegrees(proposalAlt);
  }
  s.marksLatitude = set.marksLatitude;
  s.azLo = -hemy::kAzLimitDeg + marginAz;
  s.azHi = hemy::kAzLimitDeg - marginAz;
  const hemy::Range range = hemy::altRange(set.rodMm);
  s.altLo = range.lo + marginAlt;
  s.altHi = range.hi - marginAlt;
  s.rodMm = rodMissing() ? 0 : set.rodMm;
  s.maX = set.maX;
  s.maY = set.maY;
  s.approachX = set.approachX;
  s.reliefX = set.reliefX;
  s.approachY = set.approachY;
  s.reliefY = set.reliefY;
  s.why = why;
  s.blocked = block;
  return s;
}

}  // namespace

bool moving() { return azimuth.isRunning() || altitude.isRunning(); }
bool motorsPowered() { return hemy::bus().powered(); }

void stopAll() {
  azimuth.stop();
  altitude.stop();
}

void motorsOff() { hemy::bus().begin(beforeMotion, afterMotion); }

void begin() {
  azimuth.beginPins();
  altitude.beginPins();
  wire::begin();
  store::begin();
  loadSettings();
  applySettings();
  delay(50);  // the 12 V and the drivers settle
  bool kept = false;
  // the settings first: they tell the driver how long to wait before it answers
  const bool taken = setUpDrivers(), answer = readDrivers(kept) && taken;
  link_ = answer ? DriverLink::Ok : DriverLink::Lost;
  events::add("drivers", "%s", answer ? "both drivers answer" : kLost);
  locate(answer, answer && kept);
}

void service(uint32_t nowMs) {
  azimuth.run();
  altitude.run();
  hemy::bus().service(moving());
  if (steps::hung()) events::add("motors", "the program was too slow: motors stopped");
  if (guard.mustStop(nowMs, moving())) {
    events::add("link", "the PC is silent: motors stopped");
    loopservice::pcGone();
    stopAll();
  }
  watchDrivers(nowMs);
  if (moving() || hemy::bus().inMotion()) return;
  if (lossPending != nullptr) {
    const char *reason = lossPending;
    lossPending = nullptr;
    hemy::bus().cut();
    losePosition(reason);
  }
  if (service_ && static_cast<uint32_t>(nowMs - serviceSinceMs) >= kServiceForMs) {
    service_ = false;
    updateBlocked();
    events::add("service", "bench mode off after 10 minutes");
  }
}

void beginCommand() {
  hemy::takeRefusal();
  azimuth.beginCommand();
  altitude.beginCommand();
}

const char *endCommand() {
  const char *reason = hemy::takeRefusal();
  if (reason == nullptr) return nullptr;
  azimuth.rollback();
  altitude.rollback();
  events::add("refused", "%s", reason);
  return reason;
}

bool command(const char *line, std::string &reply) {
  if (std::strncmp(line, "$BASE", 5) != 0) return false;
  char text[hemy::kBaseLineSize];
  if (std::strcmp(line, "$BASE?") == 0) {
    reply = hemy::formatBaseLine(collect(), text, sizeof text) > 0 ? std::string(text) : errorText("answer too long");
  } else if (std::strcmp(line, "$BASE?short") == 0) {
    reply = hemy::formatShortLine(collect(), text, hemy::kShortLineSize) > 0 ? std::string(text) : errorText("answer too long");
  } else if (std::strcmp(line, "$BASE?wifi") == 0) {
    reply = errorText(hemy::kNoWifi);
  } else if (line[5] == '=') {
    reply = execute(hemy::parseBaseCommand(line + 6));
    if (memoryBad && reply == "ok") reply = errorText(kMemory);
  } else {
    reply = errorText("unknown command of the base");
  }
  return true;
}

bool playLoose() { return azimuth.loose() || altitude.loose(); }
bool takeUpPlay() {
  const bool x = azimuth.takeUpPlay(), y = altitude.takeUpPlay();
  return x || y;
}

void hostAskedMove(int port, uint32_t silenceMs) { if (moving()) guard.moveAsked(port, silenceMs); }
void hostHeard(int port, uint32_t nowMs) { guard.heard(port, nowMs); }

void mountSign(bool moves, uint32_t nowMs) {
  const bool before = mount.moves();
  mount.sign(moves, nowMs);
  if (moves == before) return;
  updateBlocked();
  if (!moves || !moving()) return;
  events::add("link", "the mount moves: motors stopped");
  loopservice::pcGone("the mount moves");
  stopAll();
}

void watchMount(uint32_t nowMs) {
  if (!mount.gone(nowMs)) return;
  updateBlocked();
  if (!moving() || !guard.askedBy(hemy::kMountPort)) return;  // a PC on the USB port of the base goes on
  events::add("link", "the mount is silent: motors stopped");
  loopservice::pcGone("the mount is silent");
  stopAll();
}

#if !defined(ARDUINO)
void testReset() {
  known = proposal = service_ = hot = memoryBad = false;
  marginAz = marginAlt = 0;
  why = "";
  lossPending = nullptr;
  guard = hemy::LinkGuard();
  mount = hemy::MountWatch();
  misses[0] = misses[1] = 0;
  link_ = DriverLink::Lost;
  block = kBlockUnknown;
}
#endif

}  // namespace base
