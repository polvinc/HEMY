#include "base_service.h"

#include <Preferences.h>

#include "../device_state.h"
#include "../loop_service.h"
#include "../net.h"

#if defined(ESP32)
#include <driver/gpio.h>
#include <soc/gpio_struct.h>
#endif

namespace base {
namespace {

using hemy::AxisId;
using hemy::BaseVerb;
using hemy::DriverLink;

constexpr uint32_t kServiceForMs = 600000;   // the bench mode ends by itself after 10 minutes
constexpr uint32_t kAskEveryMs = 500;        // one question to the drivers, each in turn
constexpr uint32_t kAskSlowlyMs = 5000;      // when they have never answered
constexpr uint32_t kAnswerMs = 6;
constexpr uint32_t kCoolForMs = 30000;       // after a heat warning
constexpr int kLostAfter = 3;                // questions without an answer in a row
constexpr uint8_t kRegSlaveConf = 0x03;

const char *const kUnknown = hemy::kPositionUnknown.s;
const char *const kToConfirm = hemy::kPositionToConfirm.s;
const char *const kService = "service mode is on";
const char *const kHot = "a motor driver is too hot: wait";
const char *const kLost = "the motor drivers do not answer: is the 12 V on";

Hardware hw;
Preferences prefs;
struct Settings {
  double marksLatitude = 0;
  bool startMarks = false, heavy = false;
  int maX = 1000, maY = 1000;
  hemy::Tuning x{900, 190}, y{1400, 320};
  int rodMm = 0;  // light base: the threaded rod in use, 0 = never told
} set;

bool known = false, proposal = false;
long proposalAz = 0, proposalAlt = 0;  // raw steps
double marginAz = 0, marginAlt = 0;
const char *why = "";
bool service_ = false;
int serviceMa = hemy::kServiceMa;
uint32_t serviceSinceMs = 0;
hemy::LinkGuard guard;
uint32_t restartAtMs = 0;
bool restartPending = false;

// --- the two drivers -------------------------------------------------------------------------
struct Driver {
  uint8_t address = 0;
  bool answered = false;  // at least once since the start of the board
  int misses = 0;
};
Driver drivers[2];
DriverLink link_ = DriverLink::NotRead;
bool hot = false;
uint32_t hotSinceMs = 0;
bool blind = false;  // moves were counted while the drivers had never answered
enum class Ask : uint8_t { Rest, Sending, Listening } ask = Ask::Rest;
int askDriver = 0;
uint8_t askReg = hemy::kRegDrvStatus;
int askTurn = 0;
uint32_t askAtMs = 0, askAtUs = 0;

// On a V1.3 board one pin sends and receives: it must let go of the line for the answer.
void listen(bool on) {
#if defined(ESP32)
  if (hw.oneWirePin < 0) return;
  if (on) gpio_pullup_en(static_cast<gpio_num_t>(hw.oneWirePin));
  GPIO.pin[hw.oneWirePin].pad_driver = on ? 1 : 0;
#else
  (void)on;
#endif
}

void sendQuestion(int driver, uint8_t reg) {
  while (hw.driverSerial->available()) hw.driverSerial->read();
  uint8_t q[4];
  hemy::tmcReadRequest(drivers[driver].address, reg, q);
  hw.driverSerial->write(q, sizeof q);
}

bool readAnswer(uint8_t reg, uint32_t &value) {
  uint8_t in[24];
  size_t n = 0;
  while (hw.driverSerial->available() && n < sizeof in) in[n++] = static_cast<uint8_t>(hw.driverSerial->read());
  return hemy::tmcParseReply(in, n, reg, value);
}

// Waits for the answer: motors at rest only.
bool askNow(int driver, uint8_t reg, uint32_t &value) {
  ask = Ask::Rest;
  listen(false);
  for (int attempt = 0; attempt < 3; ++attempt) {
    sendQuestion(driver, reg);
    hw.driverSerial->flush();
    listen(true);
    delay(kAnswerMs);
    bool ok = readAnswer(reg, value);
    listen(false);
    if (ok) return true;
  }
  return false;
}

void writeDriver(int driver, uint8_t reg, uint32_t value) {
  uint8_t w[8];
  hemy::tmcWriteRequest(drivers[driver].address, reg, value, w);
  hw.driverSerial->write(w, sizeof w);
  hw.driverSerial->flush();
  delay(1);
}

void setUpDrivers() {
  ask = Ask::Rest;
  listen(false);
  hw.configureDrivers(service_ ? serviceMa : set.maX, service_ ? serviceMa : set.maY);
  // The answer comes 1 ms after the question, so that a one-wire pin has the time to let go.
  for (int i = 0; i < 2; ++i) writeDriver(i, kRegSlaveConf, 0x0F00);
}

// Both drivers answer; kept: neither has lost its 12 V since the last clearPowerFlags().
bool readDrivers(bool &kept) {
  kept = true;
  bool all = true;
  for (int i = 0; i < 2; ++i) {
    uint32_t ioin = 0, gstat = 0;
    if (!askNow(i, hemy::kRegIoin, ioin) || !hemy::isTmc2209(ioin) || !askNow(i, hemy::kRegGstat, gstat)) {
      all = false;
      continue;
    }
    drivers[i].answered = true;
    drivers[i].misses = 0;
    if (hemy::gstatHasReset(gstat)) kept = false;
  }
  return all;
}

// Only once the new state of the position is saved: the drivers report a power cut only once.
void clearPowerFlags() {
  for (int i = 0; i < 2; ++i) writeDriver(i, hemy::kRegGstat, 0x07);
}

void driversOk() {
  link_ = DriverLink::Ok;
  if (!prefs.getBool("readable", false)) prefs.putBool("readable", true);
}

bool moving() { return hw.x->isRunning() || hw.y->isRunning(); }

#if HEMY_BASE_LIGHT
bool rodMissing() { return hemy::rodOf(set.rodMm) == nullptr; }
const char *const kNoRod = hemy::kRodUnknown.s;
#else
bool rodMissing() { return false; }
const char *const kNoRod = nullptr;
#endif

void updateBlocked() {
  hemy::blocked() = link_ == DriverLink::Lost ? kLost : hot ? kHot : service_ ? kService : rodMissing() ? kNoRod
                    : known ? nullptr : proposal ? kToConfirm : kUnknown;
}

void saveRecord(bool atRest) {
  hemy::RestRecord r = proposal ? hemy::makeRecord(proposalAz, proposalAlt, atRest, hemy::Place::ToConfirm, marginAz, marginAlt)
                                : hemy::makeRecord(hw.x->rawPosition(), hw.y->rawPosition(), atRest, known ? hemy::Place::Known : hemy::Place::Unknown, marginAz, marginAlt);
  prefs.putBytes("rest", &r, sizeof r);
}

#if HEMY_BASE_LIGHT
// Below 40 degrees the azimuth motor is in the way of the mount: no motor there. Looked at whenever the altitude stands still.
bool azByHand() { return known && hw.y->currentPosition() < hemy::kAzMotorFromUnits; }
void followLatitude() { hw.x->forbid(azByHand() ? hemy::kAzByHand.s : nullptr); }
#endif

void applyLimits() {
  hw.x->setLimits(hemy::softLimits(AxisId::Az, marginAz));
  hw.y->setLimits(hemy::softLimits(AxisId::Alt, marginAlt, set.rodMm));
#if HEMY_BASE_LIGHT
  hw.y->forbid(hemy::altMotorAllowed(set.rodMm) ? nullptr : hemy::kRodByHand.s);
  followLatitude();
#endif
}

// After a start, or when the drivers have lost their 12 V while the board stayed on.
void locate(bool driversAnswer, bool powerKept) {
  hemy::BootInputs in;
  prefs.getBytes("rest", &in.record, sizeof in.record);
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
  hw.x->declare(p.rawAz);
  hw.y->declare(p.rawAlt);
  if (!known) {
    hw.x->forget();
    hw.y->forget();
  }
  applyLimits();
  if (known || proposal) saveRecord(true);
  if (driversAnswer) clearPowerFlags();
  updateBlocked();
  device::logEvent("position", "%s: %s", known ? "known" : "NOT known", why);
}

// The owner has said it, with the 12 V on: an earlier power cut does not count any more.
void declareAt(long rawAz, long rawAlt, double newMarginAz, double newMarginAlt, const char *reason) {
  known = true;
  proposal = false;
  marginAz = newMarginAz;
  marginAlt = newMarginAlt;
  why = reason;
  hw.x->declare(rawAz);
  hw.y->declare(rawAlt);
  applyLimits();
  saveRecord(true);
  bool kept = false;
  setUpDrivers();
  if (readDrivers(kept)) {
    clearPowerFlags();
    driversOk();
  }
  updateBlocked();
  device::logEvent("position", "azimuth %.2f, altitude %.2f: %s", hemy::azDegrees(rawAz), hemy::altDegrees(rawAlt), reason);
}

// Only the owner can say where the base is now: also after the next power-ups.
void losePosition(const char *reason) {
  known = proposal = false;
  marginAz = marginAlt = 0;
  why = reason;
  hw.x->forget();
  hw.y->forget();
  applyLimits();
  saveRecord(true);
  updateBlocked();
  device::logEvent("position", "NOT known: %s", reason);
}

// --- called by the motor bus -------------------------------------------------------------------
const char *lossPending = nullptr;  // forget the position as soon as the motors stand still

bool beforeMotion() {
  if (link_ == DriverLink::Lost) return false;  // also for the second axis of an order
  if (link_ == DriverLink::NotRead) blind = true;
  if (link_ == DriverLink::Ok) {
    bool kept = true;
    if (!readDrivers(kept)) {
      device::logEvent("drivers", "%s", kLost);
      link_ = DriverLink::Lost;
      updateBlocked();
      return false;
    }
    if (!kept) {
      // The 12 V was cut and came back since the last move: look at the position again, then let the PC ask again.
      setUpDrivers();
      locate(true, false);
      return false;
    }
  }
  setUpDrivers();
  saveRecord(false);
  return true;
}

// The watch needs some seconds to notice a cut. So the drivers are asked once more before the
// place is written down as good.
void afterMotion() {
  if (link_ == DriverLink::Ok && lossPending == nullptr) {
    bool kept = true;
    uint32_t status = 0;
    if (!readDrivers(kept)) lossPending = "the drivers stopped answering during a move";
    else if (!kept) lossPending = "the 12 V was cut during a move";
    for (int i = 0; i < 2 && lossPending == nullptr; ++i) {
      if (askNow(i, hemy::kRegDrvStatus, status) && hemy::decodeDrvStatus(status).offByItself) lossPending = "a driver switched its motor off during a move";
    }
  }
  if (lossPending == nullptr) saveRecord(true);
}

// --- watching the drivers ----------------------------------------------------------------------
void stopAll() {
  hw.x->stop();
  hw.y->stop();
}

void handleStatus(uint32_t value, uint32_t nowMs) {
  hemy::DriverStatus s = hemy::decodeDrvStatus(value);
  if (s.offByItself && lossPending == nullptr && moving()) {
    device::logEvent("drivers", "%s driver has switched its motor off", askDriver == 0 ? "azimuth" : "altitude");
    stopAll();
    lossPending = "a driver switched its motor off during a move";
  }
  if (s.hotWarning || s.offByItself) {
    if (!hot) {
      device::logEvent("drivers", "%s driver too hot: stopped", askDriver == 0 ? "azimuth" : "altitude");
      stopAll();
    }
    hot = true;
    hotSinceMs = nowMs;
    updateBlocked();
  } else if (hot && static_cast<uint32_t>(nowMs - hotSinceMs) >= kCoolForMs) {
    hot = false;
    updateBlocked();
    device::logEvent("drivers", "cool again");
  }
}

void missed() {
  Driver &d = drivers[askDriver];
  if (!d.answered || link_ != DriverLink::Ok) return;  // a board that cannot be read is not a fault
  if (++d.misses < kLostAfter) return;
  link_ = DriverLink::Lost;
  updateBlocked();
  device::logEvent("drivers", "%s", kLost);
  if (moving()) lossPending = "the drivers stopped answering during a move";
  stopAll();
}

void watchDrivers(uint32_t nowMs) {
  switch (ask) {
    case Ask::Rest:
      if (static_cast<uint32_t>(nowMs - askAtMs) < (link_ == DriverLink::NotRead ? kAskSlowlyMs : kAskEveryMs)) return;
      askAtMs = nowMs;
      askTurn = (askTurn + 1) % 2;
      askDriver = askTurn;
      askReg = hemy::kRegDrvStatus;
      sendQuestion(askDriver, askReg);
      askAtUs = micros();
      ask = Ask::Sending;
      return;
    case Ask::Sending:
      if (static_cast<uint32_t>(micros() - askAtUs) < 400) return;  // 4 bytes at 115200 baud: 350 us
      listen(true);
      ask = Ask::Listening;
      return;
    case Ask::Listening: {
      if (static_cast<uint32_t>(nowMs - askAtMs) < kAnswerMs) return;
      uint32_t value = 0;
      bool ok = readAnswer(askReg, value);
      listen(false);
      ask = Ask::Rest;
      if (!ok) { missed(); return; }
      drivers[askDriver].answered = true;
      drivers[askDriver].misses = 0;
      if (link_ != DriverLink::Ok && drivers[0].answered && drivers[1].answered && !moving() && !hemy::bus().inMotion()) {
        // They answer again, or for the first time: were they without 12 V?
        bool kept = true;
        if (!readDrivers(kept)) return;
        driversOk();
        device::logEvent("drivers", kept ? "both drivers answer" : "the 12 V is back");
        setUpDrivers();
        if (!kept && blind) {
          losePosition("moves were counted before the 12 V came on");
          clearPowerFlags();
        } else if (!kept) {
          locate(true, false);
        }
        blind = false;
        updateBlocked();
        return;
      }
      handleStatus(value, nowMs);
      return;
    }
  }
}

// --- settings ----------------------------------------------------------------------------------
void loadSettings() {
  set.marksLatitude = prefs.getDouble("lat", 0);
  set.startMarks = prefs.getBool("marks", false);
  set.heavy = !hemy::kLight && prefs.getBool("heavy", false);
  hemy::MotorSettings d = hemy::motorDefaults(set.heavy);
  set.maX = prefs.getInt("max", d.maX);
  set.maY = prefs.getInt("may", d.maY);
  set.x = {prefs.getInt("xa", d.az.approach), prefs.getInt("xr", d.az.relief)};
  set.y = {prefs.getInt("ya", d.alt.approach), prefs.getInt("yr", d.alt.relief)};
  if (set.maX < hemy::kMinRunMa || set.maX > hemy::kMaxAzMa) set.maX = d.maX;
  if (set.maY < hemy::kMinRunMa || set.maY > hemy::kMaxAltMa) set.maY = d.maY;
  if (!hemy::validTuning(set.x.approach, set.x.relief)) set.x = d.az;
  if (!hemy::validTuning(set.y.approach, set.y.relief)) set.y = d.alt;
  if (hemy::kLight) set.rodMm = prefs.getInt("rod", 0);
}

void saveMotorSettings() {
  if (!hemy::kLight) prefs.putBool("heavy", set.heavy);
  prefs.putInt("max", set.maX);
  prefs.putInt("may", set.maY);
  prefs.putInt("xa", static_cast<int>(set.x.approach));
  prefs.putInt("xr", static_cast<int>(set.x.relief));
  prefs.putInt("ya", static_cast<int>(set.y.approach));
  prefs.putInt("yr", static_cast<int>(set.y.relief));
  hw.x->setTuning(set.x);
  hw.y->setTuning(set.y);
}

String errorText(const char *text) { return String("error: ") + text; }

#if HEMY_BASE_LIGHT
// Between the metal stops of the rod in use? A place outside is a wrong rod or a wrong measure.
// The text is rounded inward.
bool possible(double value, hemy::Range stops, const char *what, const char *unit, String &reply) {
  if (rodMissing()) { reply = errorText(kNoRod); return false; }
  if (value >= stops.lo - 1e-6 && value <= stops.hi + 1e-6) return true;
  char text[80];
  std::snprintf(text, sizeof text, "with the rod of %d mm the %s is %.1f to %.1f %s", set.rodMm, what,
                std::ceil(stops.lo * 10 - 1e-3) / 10, std::floor(stops.hi * 10 + 1e-3) / 10, unit);
  reply = errorText(text);
  return false;
}

String tellRod(int mm) {
  if (mm == set.rodMm) return "ok";
  losePosition("the rod was changed");  // first of all: also if the power goes now
  set.startMarks = false;               // the marks were those of the other rod
  set.marksLatitude = 0;
  set.rodMm = mm;
  prefs.putBool("marks", false);
  prefs.putDouble("lat", 0);
  prefs.putInt("rod", mm);
  applyLimits();
  updateBlocked();
  device::logEvent("settings", hemy::altMotorAllowed(mm) ? "rod of %d mm" : "rod of %d mm: altitude by hand only", mm);
  return "ok";
}

// The gap, measured with a caliper, gives the altitude. The azimuth stays as it is known, or is in its middle.
String tellGap(double mm, bool middle) {
  String reply;
  if (!possible(mm, hemy::gapStops(set.rodMm), "gap", "mm", reply)) return reply;
  if (!known && !middle) return errorText("azimuth not known: put it in its middle, then send gap,MM,middle");
  double latitude = hemy::latitudeFromGap(mm);
  if (middle) {
    set.marksLatitude = latitude;
    prefs.putDouble("lat", latitude);
  }
  declareAt(middle ? 0 : hw.x->rawPosition(), std::lround(hemy::altRaw(latitude)), middle ? 0 : marginAz, 0, "altitude given by the gap");
  return "ok";
}
#endif

String execute(const hemy::BaseCommand &c) {
  if (c.verb == BaseVerb::Invalid) return errorText(c.error);
  if (moving() || hemy::bus().inMotion()) return errorText("wait until the motors stand still");
#if HEMY_BASE_LIGHT
  if (c.verb == BaseVerb::Set || c.verb == BaseVerb::Latitude || c.verb == BaseVerb::Middle) {
    String reply;
    double latitude = c.verb == BaseVerb::Set ? c.b : c.hasA ? c.a : set.marksLatitude;
    if (rodMissing()) return errorText(kNoRod);
    if (latitude != 0 && !possible(latitude, hemy::altStops(set.rodMm), "latitude", "degrees", reply)) return reply;
  }
  // Also on the bench. Without a rod told yet, the motors are on the table: they may be tried there.
  bool bench = c.verb == BaseVerb::Turn || c.verb == BaseVerb::Motor;
  if (bench && c.axis == 'Y' && !rodMissing() && !hemy::altMotorAllowed(set.rodMm)) return errorText(hemy::kRodByHand.s);
#endif
  switch (c.verb) {
    case BaseVerb::Middle: {
      double latitude = c.hasA ? c.a : set.marksLatitude;
      if (latitude < hemy::kMarksLatitudeMin) return errorText(hemy::kNoMarksMiddle.s);
      if (c.hasA && c.a != set.marksLatitude) {
        set.marksLatitude = c.a;
        prefs.putDouble("lat", c.a);
      }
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
      prefs.putBool("marks", c.on);
      return "ok";
    case BaseVerb::Latitude:
      set.marksLatitude = c.a;
      prefs.putDouble("lat", c.a);
      return "ok";
#if HEMY_BASE_LIGHT
    case BaseVerb::Rod: return tellRod(static_cast<int>(c.a));
    case BaseVerb::Gap: return tellGap(c.a, c.on);
#else
    case BaseVerb::Load: {
      hemy::LoadSetting d = hemy::loadSetting(c.on);
      set.heavy = c.on;
      set.maX = set.maY = d.runMa;
      set.x = d.az;
      set.y = d.alt;
      saveMotorSettings();
      device::logEvent("settings", "%s load, %d mA", c.on ? "heavy" : "light", d.runMa);
      return "ok";
    }
#endif
    case BaseVerb::Current:
      set.maX = static_cast<int>(std::lround(c.a));
      set.maY = static_cast<int>(std::lround(c.b));
      saveMotorSettings();
      return "ok";
    case BaseVerb::Tuning:
      (c.axis == 'X' ? set.x : set.y) = {std::lround(c.a), std::lround(c.b)};
      saveMotorSettings();
      return "ok";
    case BaseVerb::Invert:
      // The steps counted until now went the other way.
      if ((known || proposal) && c.on != device::motorInverted(c.axis)) losePosition("a motor was inverted");
      device::saveMotorInverted(c.axis, c.on);
      device::logEvent("direction", "%s motor %s", c.axis == 'X' ? "azimuth" : "altitude", c.on ? "inverted" : "normal");
      return "ok";
    case BaseVerb::Service:
      service_ = c.on;
      serviceMa = static_cast<int>(std::lround(c.a));
      serviceSinceMs = millis();
      updateBlocked();
      device::logEvent("service", c.on ? "bench mode on: no soft limits" : "bench mode off");
      return "ok";
    case BaseVerb::Turn:
    case BaseVerb::Motor: {
      if (!service_) return errorText("send service,on first");
      if (link_ == DriverLink::Lost) return errorText(kLost);
      if (hot) return errorText(kHot);
      serviceSinceMs = millis();
      proposal = false;  // a saved position is worth nothing after this
      AxisId id = c.axis == 'X' ? AxisId::Az : AxisId::Alt;
      double perTurn = c.verb == BaseVerb::Motor ? hemy::kRawPerMotorTurn : hemy::rawPerWheelTurn(id);
      (c.axis == 'X' ? hw.x : hw.y)->benchMove(std::lround(c.a * perTurn), hemy::kServiceRawSpeed);
      return "ok";
    }
    case BaseVerb::WifiOn:
    case BaseVerb::WifiOff:
      net::saveEnabled(c.verb == BaseVerb::WifiOn);
      restartPending = true;
      restartAtMs = millis();
      return "ok";
    case BaseVerb::WifiJoin:
      if (!net::saveCredentials(c.ssid, c.password)) return errorText(c.error);
      net::saveEnabled(true);
      restartPending = true;
      restartAtMs = millis();
      return "ok";
    default: return errorText("unknown command of the base");
  }
}

portMUX_TYPE mux = portMUX_INITIALIZER_UNLOCKED;
hemy::BaseSnapshot shared_;
uint32_t publishedMs = 0;

hemy::BaseSnapshot collect() {
  hemy::BaseSnapshot s;
  s.known = known;
  s.proposal = proposal;
  s.moving = moving();
  s.powered = hemy::bus().powered();
  s.heavy = set.heavy;
  s.startMarks = set.startMarks;
  s.service = service_;
  s.hot = hot;
  s.drivers = link_;
  if (known) {
    s.azDeg = hw.x->currentPosition() / hemy::kUnitsPerDegree;
    s.altDeg = hw.y->currentPosition() / hemy::kUnitsPerDegree;
  } else if (proposal) {
    s.azDeg = hemy::azDegrees(proposalAz);
    s.altDeg = hemy::altDegrees(proposalAlt);
  }
  s.marksLatitude = set.marksLatitude;
  s.azLo = -hemy::kAzLimitDeg + marginAz;
  s.azHi = hemy::kAzLimitDeg - marginAz;
  hemy::Range altitude = hemy::altRange(set.rodMm);
  s.altLo = altitude.lo + marginAlt;
  s.altHi = altitude.hi - marginAlt;
  s.rodMm = rodMissing() ? 0 : set.rodMm;
#if HEMY_BASE_LIGHT
  s.azByHand = azByHand();
#endif
  s.maX = set.maX;
  s.maY = set.maY;
  s.approachX = set.x.approach;
  s.reliefX = set.x.relief;
  s.approachY = set.y.approach;
  s.reliefY = set.y.relief;
  s.why = why;
  s.blocked = hemy::blocked();
  return s;
}

}  // namespace

void motorsOff(int enablePin) { hemy::bus().begin(enablePin, beforeMotion, afterMotion); }

void begin(const Hardware &hardware) {
  hw = hardware;
  drivers[0].address = hw.addressX;
  drivers[1].address = hw.addressY;
  prefs.begin(hemy::kSettingsName, false);
  loadSettings();
  hw.x->configure(AxisId::Az, set.x);
  hw.y->configure(AxisId::Alt, set.y);
  hw.x->setAcceleration(0);
  hw.y->setAcceleration(0);
  setUpDrivers();
  bool kept = false;
  bool answer = readDrivers(kept);
  // A board that could read its drivers once can always do it: no answer means no 12 V.
  link_ = answer ? DriverLink::Ok : prefs.getBool("readable", false) ? DriverLink::Lost : DriverLink::NotRead;
  if (answer) driversOk();
  if (answer) setUpDrivers();
  device::logEvent("drivers", answer ? "both drivers answer" : link_ == DriverLink::Lost ? kLost : "the drivers cannot be read: no heat warning");
  locate(answer, answer && kept);
}

void service(uint32_t nowMs) {
  hemy::bus().service(moving());
  if (guard.mustStop(nowMs, moving())) {
    device::logEvent("link", "the PC is silent: motors stopped");
    loopservice::pcGone();
    stopAll();
  }
  watchDrivers(nowMs);
#if HEMY_BASE_LIGHT
  if (!hw.y->isRunning()) followLatitude();
#endif
  if (!moving() && !hemy::bus().inMotion()) {
    if (lossPending != nullptr) {
      const char *reason = lossPending;
      lossPending = nullptr;
      hemy::bus().cut();
      losePosition(reason);
    }
    if (service_ && static_cast<uint32_t>(nowMs - serviceSinceMs) >= kServiceForMs) {
      service_ = false;
      updateBlocked();
      device::logEvent("service", "bench mode off after 10 minutes");
    }
    if (restartPending && static_cast<uint32_t>(nowMs - restartAtMs) >= 1000) ESP.restart();
  }
  if (static_cast<uint32_t>(nowMs - publishedMs) >= 100) {
    publishedMs = nowMs;
    hemy::BaseSnapshot s = collect();
    portENTER_CRITICAL(&mux);
    shared_ = s;
    portEXIT_CRITICAL(&mux);
  }
}

void beginCommand() {
  hemy::takeRefusal();
  hw.x->beginCommand();
  hw.y->beginCommand();
}

const char *endCommand() {
  const char *reason = hemy::takeRefusal();
  if (reason == nullptr) return nullptr;
  hw.x->rollback();
  hw.y->rollback();
  device::logEvent("refused", "%s", reason);
  return reason;
}

bool command(const char *line, bool usb, String &reply) {
  if (std::strncmp(line, "$BASE", 5) != 0) return false;
  if (std::strcmp(line, "$BASE?") == 0) {
    char text[hemy::kBaseLineSize];
    reply = hemy::formatBaseLine(collect(), text, sizeof text) > 0 ? String(text) : errorText("answer too long");
  } else if (std::strcmp(line, "$BASE?wifi") == 0) {
    reply = usb ? net::describe() : errorText("on the USB port only");
  } else if (line[5] == '=') {
    hemy::BaseCommand c = hemy::parseBaseCommand(line + 6);
    bool wifi = c.verb == BaseVerb::WifiOn || c.verb == BaseVerb::WifiOff || c.verb == BaseVerb::WifiJoin;
    reply = wifi && !usb ? errorText("on the USB port only") : execute(c);
  } else {
    reply = errorText("unknown command of the base");
  }
  return true;
}

bool playLoose() { return hemy::kLight && (hw.x->loose() || hw.y->loose()); }
bool takeUpPlay() {
  bool x = hw.x->takeUpPlay(), y = hw.y->takeUpPlay();
  return x || y;
}

void hostAskedMove(uint32_t silenceMs) { if (moving()) guard.moveAsked(silenceMs); }
void hostHeard(uint32_t nowMs) { guard.heard(nowMs); }
void hostClosed() {
  bool run = loopservice::pcGone();  // also between two moves of a run
  if (!guard.closed(moving()) && !run) return;
  device::logEvent("link", "the PC closed the link: motors stopped");
  stopAll();
}

#if !defined(ESP32)
void testReset() {
  set = Settings();
  known = proposal = service_ = hot = restartPending = blind = false;
  marginAz = marginAlt = 0;
  why = "";
  lossPending = nullptr;
  guard = hemy::LinkGuard();
  drivers[0] = drivers[1] = Driver();
  link_ = DriverLink::NotRead;
  ask = Ask::Rest;
}
#endif

hemy::BaseSnapshot snapshot() {
  portENTER_CRITICAL(&mux);
  hemy::BaseSnapshot copy = shared_;
  portEXIT_CRITICAL(&mux);
  return copy;
}

}  // namespace base
