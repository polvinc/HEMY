#include "loop_service.h"

#include "loop/relative_move.h"

#include <cmath>
#include <cstdio>
#include <cstring>
#include <memory>

#include "asiair/pa_tracker.h"
#include "asiair_client.h"
#include "loop/alignment_loop.h"
#include "loop/calibration.h"
#include "loop/platform_sim.h"
#include "nina_bridge.h"
#include "device_config.h"
#include "device_state.h"
#include "shared_state.h"
#include "hemy/base_axis.h"
#include "hemy/base_service.h"
#include "hemy/geometry.h"

namespace loopservice {
namespace {

constexpr uint32_t kSimSourceTimeoutMs = 300000;
constexpr uint32_t kAsiairSourceTimeoutMs = 30000;
constexpr uint32_t kNinaSourceTimeoutMs = 60000;
constexpr uint32_t kMoveGraceMs = 10000;  // HEMY: the way up at the end of a move takes up to 6 s

paloop::AlignmentLoop alignment;
paloop::Calibration calibration;
asiair::PaTracker tracker;
std::unique_ptr<paloop::PlatformSim> sim;
paloop::Observation latest;
bool hasLatest = false;
uint32_t passMaxUs = 0;
char command[48];
devset::LoopConfig pendingConfig;
bool configPending = false;
paloop::Outcome lastOutcome = paloop::Outcome::None;
int lastMoves = 0;
int movesAtLastSample = 0;
bool trackerEndHandled = false;
bool trackerReadingTaken = false;
uint32_t lastTrackerReadingMs = 0;
bool calibrationStarted = false;
long calibrationStartX = 0;
long calibrationStartY = 0;
paloop::CalState lastCalState = paloop::CalState::Idle;
ninabridge::NinaSource nina;
bool ninaStartPending = false;
bool ninaStartAfterCalibration = false;  // the axes have just moved: the next run's first reading is stale
bool ninaRun = false;  // the current (or last) run is fed by N.I.N.A.
// HEMY: the scale of this base is known and always the same (src/hemy/geometry.h).
double ninaFactorX = hemy::kUnitsPerArcmin;
double ninaFactorY = hemy::kUnitsPerArcmin;
paloop::AxisBacklash ninaBacklashX;  // Off until the plugin pushes its values
paloop::AxisBacklash ninaBacklashY;
double ninaToleranceArcmin = 0;  // 0 until the plugin pushes TPPA's tolerance
double ninaMoveCapArcmin = 0;    // 0 until the plugin pushes its move cap: the board's own applies
bool ninaFactorsPushed = true;     // HEMY: no calibration needed before the first run
bool ninaCalibrateRequested = false;
bool ninaAlignAfterCalibration = true;  // false: $C=2, the readings are not a polar error
bool ninaCalibrating = false;      // the current (or last) calibration is fed by N.I.N.A.
bool ninaCalibrationHandled = true;
paloop::RelativeMove relative;  // the last $R= move
bool lastRunningX = false;
bool lastRunningY = false;
long lastStepsX = 0;
long lastStepsY = 0;
bool stepsSeen = false;
uint32_t lastNinaReadingTakenMs = 0;
bool ninaReadingTaken = false;

bool personStopped = false;  // HEMY: readings that go on must not start the motors again
// TPPA asks for news several times a second while the board corrects, but only once per image while it calibrates.
constexpr uint32_t kPcSilenceMs = 5000, kPcSilenceCalibrationMs = 20000;

void newRunAllowed() { personStopped = false; }

// HEMY, light base: a run begins with a small probe, to learn which way each axis goes. An axis that stands
// free in its play would answer the wrong way. So its play is taken up first, and only then the readings count.
enum class Play { None, Wanted, Running } play = Play::None;
bool readingsWait = false;     // for the first one that is newer than that move
uint32_t readingsFromMs = 0;

bool ninaDriving() { return ninaRun && alignment.running(); }

// The play the loop uses after a calibration: the mean of the two directions.
float meanPlay(const paloop::AxisCalibration &r) {
  return static_cast<float>((r.playEnteringPositive + r.playEnteringNegative) / 2.0);
}

motion::BacklashMode recommendedMode(const paloop::AxisCalibration &r) {
  return motion::BacklashPlanner::recommend(meanPlay(r), 0.0f);
}

char modeLetter(motion::BacklashMode mode) {
  switch (mode) {
    case motion::BacklashMode::Soft: return 'S';
    case motion::BacklashMode::Full: return 'F';
    case motion::BacklashMode::Unidirectional: return 'U';
    default: return 'O';
  }
}
bool ninaCalibratingNow() { return ninaCalibrating && calibration.running(); }
bool ninaFeeding() { return ninaDriving() || ninaCalibratingNow(); }

void applyConfig(paloop::LoopSettings &s, const devset::LoopConfig &c) {
  s.factorX = c.factorX;
  s.factorY = c.factorY;
  s.toleranceArcmin = c.toleranceArcmin;
  s.userCapArcmin = c.userCapArcmin;
  s.settleMs = c.settleMs;
  s.feed = c.feed;
  s.moveGraceMs = kMoveGraceMs;
}

void copyText(char *dst, size_t size, const char *src) {
  std::strncpy(dst, src, size - 1);
  dst[size - 1] = 0;
}

bool sourceReady() { return sim != nullptr || (tracker.adjusting() && tracker.hasReading()); }

void addSample() {
  device::addHistory(static_cast<float>(latest.azArcmin), static_cast<float>(latest.altArcmin),
                     alignment.movesCommanded() != movesAtLastSample);
  movesAtLastSample = alignment.movesCommanded();
}

void serviceAsiair(uint32_t nowMs) {
  asiair::AsiairEvent event;
  while (asiairclient::popEvent(event)) tracker.onEvent(event, nowMs);
  tracker.tick(nowMs);

  if (tracker.ended() && !trackerEndHandled) {
    trackerEndHandled = true;
    device::logEvent("asiair", "%s", tracker.endReason());
    if (!sim) {
      if (alignment.running() && !ninaDriving()) alignment.stopBySource(tracker.endReason());
      if (calibration.running() && !ninaCalibratingNow()) calibration.stopBySource(tracker.endReason());
    }
  }
  if (!tracker.ended()) trackerEndHandled = false;

  if (sim || ninaFeeding()) return;
  if (!tracker.hasReading()) {
    hasLatest = false;
    return;
  }
  const paloop::Observation &reading = tracker.reading();
  if (trackerReadingTaken && reading.receivedMs == lastTrackerReadingMs) return;
  trackerReadingTaken = true;
  lastTrackerReadingMs = reading.receivedMs;
  latest = reading;
  hasLatest = true;
  addSample();
}

void publish(uint32_t nowMs, long stepsX, long stepsY) {
  LoopStatusSnapshot s;
  copyText(s.phase, sizeof s.phase, paloop::phaseName(alignment.phase()));
  copyText(s.outcome, sizeof s.outcome, paloop::outcomeName(alignment.outcome()));
  copyText(s.reason, sizeof s.reason, alignment.reason().c_str());
  s.simulation = sim != nullptr;
  copyText(s.source, sizeof s.source, sim ? "sim" : ninaFeeding() ? "nina" : (tracker.adjusting() ? "asiair" : "none"));
  s.sourceReady = sourceReady();
  s.hasReading = hasLatest;
  if (hasLatest) {
    s.azArcmin = latest.azArcmin;
    s.altArcmin = latest.altArcmin;
    s.totalArcmin = std::hypot(latest.azArcmin, latest.altArcmin);
  }
  s.moves = alignment.movesCommanded();
  s.planX = alignment.lastPlan().x;
  s.planY = alignment.lastPlan().y;
  s.planProbe = alignment.lastPlan().isProbe;
  s.capArcmin = alignment.lastCapArcmin();
  s.passMaxUs = passMaxUs;
  shared::publishLoop(s);

  CalibrationSnapshot c;
  copyText(c.state, sizeof c.state, paloop::calStateName(calibration.state()));
  c.axis = calibration.axis() == paloop::AxisId::X ? 'X' : 'Y';
  c.probe = calibration.probe();
  c.steps = calibration.probeSteps();
  c.responseArcmin = calibration.responseArcmin();
  copyText(c.reason, sizeof c.reason, calibration.reason().c_str());
  const paloop::AxisCalibration &rx = calibration.result(paloop::AxisId::X);
  const paloop::AxisCalibration &ry = calibration.result(paloop::AxisId::Y);
  c.xValid = rx.valid;
  c.xFactor = rx.stepsPerArcmin;
  c.xSign = rx.sign;
  c.yValid = ry.valid;
  c.yFactor = ry.stepsPerArcmin;
  c.ySign = ry.sign;
  if (calibrationStarted) {
    c.offsetX = stepsX - calibrationStartX;
    c.offsetY = stepsY - calibrationStartY;
  }
  shared::publishCalibration(c);

  AsiairSnapshot a;
  copyText(a.phase, sizeof a.phase, tracker.phase());
  a.adjusting = tracker.adjusting();
  a.ended = tracker.ended();
  copyText(a.endReason, sizeof a.endReason, tracker.endReason());
  a.hasReading = tracker.hasReading();
  if (a.hasReading) {
    a.readingAgeMs = nowMs - tracker.readingArrivedMs();
    a.azArcmin = tracker.reading().azArcmin;
    a.altArcmin = tracker.reading().altArcmin;
  }
  a.rejected = tracker.rejected();
  shared::publishAsiair(a);
}

// After the start of a run: the motors take up the play, the loop sees no reading meanwhile.
void servicePlay(uint32_t nowMs, bool running) {
  if (play == Play::None) return;
  if (!alignment.running()) { play = Play::None; return; }
  if (running) return;
  if (play == Play::Wanted) {
    base::beginCommand();
    bool started = base::takeUpPlay();
    const char *refused = base::endCommand();
    if (refused != nullptr) alignment.stopBySource(refused);
    play = started && refused == nullptr ? Play::Running : Play::None;
    if (play == Play::Running) {
      device::logEvent("move", "the play of the screws is taken up first");
      if (ninaRun) base::hostAskedMove(kPcSilenceMs);
    }
    return;
  }
  play = Play::None;
  readingsWait = true;
  readingsFromMs = nowMs + alignment.settings().settleMs;
}

bool readingCounts() {
  if (!hasLatest || play != Play::None) return false;
  if (readingsWait && alignment.running() && static_cast<int32_t>(latest.receivedMs - readingsFromMs) < 0) return false;
  readingsWait = false;
  return true;
}

void logChanges() {
  if (alignment.movesCommanded() > lastMoves) {
    lastMoves = alignment.movesCommanded();
    const paloop::AdjustmentPlan &plan = alignment.lastPlan();
    device::logEvent("move", "%s AZ %.2f' ALT %.2f'", plan.isProbe ? "probe" : "correction", plan.x, plan.y);
  }
  if (alignment.outcome() != lastOutcome) {
    lastOutcome = alignment.outcome();
    if (lastOutcome != paloop::Outcome::None) {
      device::logEvent("loop", "%s: %.56s", paloop::outcomeName(lastOutcome), alignment.reason().c_str());
    }
  }
  paloop::CalState state = calibration.state();
  if (state == lastCalState) return;
  lastCalState = state;
  if (state == paloop::CalState::Done) {
    device::logEvent("calibration", "AZ (X) %.1f (%+d), ALT (Y) %.1f (%+d) steps per arcmin",
                     calibration.result(paloop::AxisId::X).stepsPerArcmin, calibration.result(paloop::AxisId::X).sign,
                     calibration.result(paloop::AxisId::Y).stepsPerArcmin, calibration.result(paloop::AxisId::Y).sign);
  } else if (state == paloop::CalState::Failed || state == paloop::CalState::Stopped) {
    device::logEvent("calibration", "%s: %.60s", paloop::calStateName(state), calibration.reason().c_str());
  }
}

}  // namespace

void ninaReading(double azArcmin, double altArcmin, uint32_t nowMs) {
  if (!nina.onReading(azArcmin, altArcmin, nowMs, alignment.running() || calibration.running())) return;
  if (personStopped) device::logEvent("loop", "readings not used: stopped by hand, connect again to start");
  else ninaStartPending = true;
}

void ninaFactors(double factorX, double factorY) {
  // HEMY: other factors belong to another base; ours stays.
  if (std::fabs(factorX - hemy::kUnitsPerArcmin) > 1 || std::fabs(factorY - hemy::kUnitsPerArcmin) > 1) {
    device::logEvent("settings", "factors %.1f/%.1f of the PC not used, this base has 300/300", factorX, factorY);
  }
}

void ninaCalibrateStart(uint32_t nowMs, bool alignAfter) {
  newRunAllowed();
  ninaCalibrateRequested = true;
  ninaAlignAfterCalibration = alignAfter;
  // Readings already coming and nothing running: calibrate now, then align.
  if (nina.streaming(nowMs) && !alignment.running() && !calibration.running()) ninaStartPending = true;
}

void ninaCalibrateStop() {
  ninaCalibrateRequested = false;
  if (ninaCalibratingNow()) calibration.stopByUser();
}

size_t ninaCalibrationStatus(char *out, size_t len) {
  ninabridge::CalibrationStatus s;
  s.state = paloop::calStateName(calibration.state());
  const paloop::AxisCalibration &x = calibration.result(paloop::AxisId::X);
  const paloop::AxisCalibration &y = calibration.result(paloop::AxisId::Y);
  s.xValid = x.valid;
  s.xFactor = x.stepsPerArcmin;
  s.xSign = x.sign;
  s.yValid = y.valid;
  s.yFactor = y.stepsPerArcmin;
  s.ySign = y.sign;
  // Factors the host pushed with $F= count as the board's factors (they drive $R= and the
  // loop): report them, sign 0 (not measured), wherever the board has no result of its own.
  if (ninaFactorsPushed && !calibration.running()) {
    if (!x.valid && ninaFactorX != 0) {
      s.xValid = true;
      s.xFactor = std::fabs(ninaFactorX);
      s.xSign = 0;
    }
    if (!y.valid && ninaFactorY != 0) {
      s.yValid = true;
      s.yFactor = std::fabs(ninaFactorY);
      s.ySign = 0;
    }
    if (calibration.state() == paloop::CalState::Idle) {
      s.state = "pushed";
      s.reason = "factors from the host";
    }
  }
  s.xPlayValid = x.backlashValid;
  s.xPlayPositive = x.playEnteringPositive;
  s.xPlayNegative = x.playEnteringNegative;
  s.yPlayValid = y.backlashValid;
  s.yPlayPositive = y.playEnteringPositive;
  s.yPlayNegative = y.playEnteringNegative;
  s.xMode = modeLetter(recommendedMode(x));
  s.yMode = modeLetter(recommendedMode(y));
  if (std::strcmp(s.state, "pushed") != 0) s.reason = calibration.reason().c_str();
  return ninabridge::formatCalibration(s, out, len);
}

void ninaBacklash(char axis, char mode, double plusArcmin, double minusArcmin) {
  paloop::AxisBacklash play;
  play.mode = mode == 'S' ? motion::BacklashMode::Soft
              : mode == 'F' ? motion::BacklashMode::Full
              : mode == 'U' ? motion::BacklashMode::Unidirectional
                            : motion::BacklashMode::Off;
  play.plusArcmin = static_cast<float>(plusArcmin);
  play.minusArcmin = static_cast<float>(minusArcmin);
  newRunAllowed();  // TPPA sends this at each connection
  // HEMY: the base takes care of its dead zone itself (src/hemy/axis_path.h). Doing it twice would
  // overshoot, so the values of the PC are read and not used.
  (void)axis;
  (void)play;
}

void ninaTolerance(double arcmin) { ninaToleranceArcmin = arcmin; }

void ninaMoveCap(double arcmin) {
  newRunAllowed();
  ninaMoveCapArcmin = arcmin;
}

void ninaStart() {
  newRunAllowed();
  ninaStartPending = true;
}

// Only when a run is there or about to start: a STOP of a hand move must not block the next alignment.
void stoppedByPerson() {
  if (ninaFeeding() || ninaStartPending || ninaCalibrateRequested) personStopped = true;
  ninaStartPending = ninaStartAfterCalibration = ninaCalibrateRequested = false;
}

bool pcGone() {
  bool something = relative.moving() || ninaFeeding() || ninaStartPending;
  if (ninaFeeding() || ninaStartPending) nina = ninabridge::NinaSource();  // N.I.N.A. comes back by itself: its next reading starts again
  ninaStartPending = ninaStartAfterCalibration = ninaCalibrateRequested = false;
  relative.stopByUser("the PC is gone");
  if (ninaDriving()) alignment.stopBySource("the PC is gone");
  if (ninaCalibratingNow()) calibration.stopBySource("the PC is gone");
  return something;
}

uint32_t pcSilenceMs() { return relative.moving() || ninaDriving() ? kPcSilenceMs : ninaCalibratingNow() ? kPcSilenceCalibrationMs : 0; }

void ninaStop() {
  newRunAllowed();  // "Controller aligns" switched off: when it comes back, it is meant
  ninaStartPending = false;
  ninaStartAfterCalibration = false;
  if (ninaDriving()) alignment.stopByUser();
  if (ninaCalibratingNow()) calibration.stopByUser();
}

void ninaUserMotion() {
  relative.stopByUser();  // a jog or a stop from the host ends the $R= move too
  if (!ninaFeeding()) return;
  if (ninaDriving()) alignment.stopByUser();
  if (ninaCalibratingNow()) calibration.stopByUser();
  device::logEvent("loop", "the PC moved the axes: run stopped");
}

void motionRefused(const char *why) {
  if (alignment.running()) alignment.stopBySource(why);
  if (calibration.running()) calibration.stopBySource(why);
  relative.stopByUser(why);
}

const char *ninaRelativeMove(double azArcmin, double altArcmin, uint32_t nowMs) {
  if (!ninaFactorsPushed || ninaFactorX == 0 || ninaFactorY == 0) return "not calibrated";
  if (calibration.running()) return "calibrating";
  if (relative.moving() || lastRunningX || lastRunningY) return "an axis is moving";
  // The board's own cap bounds a relative move; $M? reports it so the host sizes its moves to
  // it. A cap a host pushed with $M= is the correction cap of a run it feeds, not this bound.
  double cap = device::loopConfig().userCapArcmin;
  if (std::fabs(azArcmin) > cap || std::fabs(altArcmin) > cap) return "beyond the move cap";
  if (ninaFeeding()) {
    if (ninaDriving()) alignment.stopByUser();
    device::logEvent("loop", "the PC asked for a move: run stopped");
  }
  paloop::RelativeSettings s;
  s.factorX = std::fabs(ninaFactorX);
  s.factorY = std::fabs(ninaFactorY);
  s.feed = device::loopConfig().feed;
  s.moveGraceMs = kMoveGraceMs;
  s.backlashX = ninaBacklashX;
  s.backlashY = ninaBacklashY;
  relative.start(s, azArcmin, altArcmin, nowMs, alignment.engagement(paloop::AxisId::X),
                 alignment.engagement(paloop::AxisId::Y));
  device::logEvent("move", "relative %+.2f' / %+.2f' (PC)", azArcmin, altArcmin);
  return nullptr;
}

size_t ninaRelativeStatus(char *out, size_t len) {
  ninabridge::RelativeStatus s;
  s.state = paloop::relStateName(relative.state());
  s.azArcmin = relative.commandedAz();
  s.altArcmin = relative.commandedAlt();
  s.reason = relative.reason();
  return ninabridge::formatRelative(s, out, len);
}

size_t ninaStatus(char *out, size_t len) {
  ninabridge::Status s;
  if (ninaCalibratingNow()) {
    s.phase = "calibrating";
    s.source = "nina";
    s.moves = calibration.probe();
    s.hasReading = hasLatest;
    s.azArcmin = latest.azArcmin;
    s.altArcmin = latest.altArcmin;
    s.reason = calibration.reason().c_str();
    return ninabridge::formatStatus(s, out, len);
  }
  s.phase = paloop::phaseName(alignment.phase());
  s.outcome = paloop::outcomeName(alignment.outcome());
  s.source = sim ? "sim" : ninaDriving() || (ninaRun && !alignment.running()) ? "nina" : (tracker.adjusting() ? "asiair" : "none");
  s.moves = alignment.movesCommanded();
  s.hasReading = hasLatest;
  s.azArcmin = latest.azArcmin;
  s.altArcmin = latest.altArcmin;
  s.planX = alignment.lastPlan().x;
  s.planY = alignment.lastPlan().y;
  s.reason = personStopped && !alignment.running() ? "stopped by hand: connect again to start" : alignment.reason().c_str();
  return ninabridge::formatStatus(s, out, len);
}

void notePassMicros(uint32_t micros) {
  if (micros > passMaxUs) passMaxUs = micros;
}

const char *tick(uint32_t nowMs, bool ninaActive, long stepsX, long stepsY, bool runningX, bool runningY) {
  // Whoever moved an axis (this loop, a jog from N.I.N.A. or from the page), the
  // side of its play it now rests on is the direction it last travelled.
  if (stepsSeen) {
    long dx = stepsX - lastStepsX, dy = stepsY - lastStepsY;
    double fx = alignment.settings().factorX, fy = alignment.settings().factorY;
    if (dx != 0) alignment.setEngagement(paloop::AxisId::X, dx * fx > 0 ? motion::Direction::Positive : motion::Direction::Negative);
    if (dy != 0) alignment.setEngagement(paloop::AxisId::Y, dy * fy > 0 ? motion::Direction::Positive : motion::Direction::Negative);
  }
  lastStepsX = stepsX;
  lastStepsY = stepsY;
  stepsSeen = true;

  devset::LoopConfig changed;
  if (device::takeLoopConfigChange(changed)) {
    pendingConfig = changed;
    configPending = true;
  }
  if (configPending && !sim && !alignment.running()) {
    paloop::LoopSettings s = alignment.settings();
    applyConfig(s, pendingConfig);
    configPending = !alignment.configure(s);
  }

  SimRequest request;
  if (shared::takeSimRequest(request)) {
    alignment.stopByUser();  // reconfiguring the source ends any run and stops motion
    calibration.stopByUser();
    if (request.enable) {
      sim.reset(new paloop::PlatformSim(request.params));
      paloop::LoopSettings settings = alignment.settings();
      applyConfig(settings, device::loopConfig());
      settings.factorX = request.factorX;  // the simulator's factor overrides while it is enabled
      settings.factorY = request.factorY;
      alignment.configure(settings);
      device::logEvent("sim", "simulation enabled, factor %.1f", request.factorX);
    } else {
      sim.reset();
      pendingConfig = device::loopConfig();
      configPending = true;
      device::logEvent("sim", "simulation disabled");
    }
    hasLatest = false;
    trackerReadingTaken = false;
  }
  if (shared::takeLoopStopRequest()) {
    stoppedByPerson();
    alignment.stopByUser();
    calibration.stopByUser();
    relative.stopByUser();  // HEMY: without it, STOP let the second axis of a $R= move start
  }

  serviceAsiair(nowMs);

  if (shared::takeLoopStartRequest() && sourceReady() && !calibration.running()) {
    paloop::LoopSettings settings = alignment.settings();
    settings.sourceTimeoutMs = sim ? kSimSourceTimeoutMs : kAsiairSourceTimeoutMs;
    alignment.configure(settings);
    passMaxUs = 0;
    bool loose = !sim && base::playLoose();
    if (alignment.start(nowMs, ninaActive, loose)) {
      play = loose ? Play::Wanted : Play::None;
      ninaRun = false;
      lastOutcome = paloop::Outcome::None;
      lastMoves = 0;
      movesAtLastSample = 0;
      device::logEvent("loop", "run started (%s)", sim ? "simulation" : "ASIAIR");
    }
  }
  if (shared::takeCalibrationStartRequest() && sourceReady() && !alignment.running()) {
    devset::LoopConfig config = device::loopConfig();
    paloop::CalibrationSettings settings;
    settings.thresholdArcmin = config.calThresholdArcmin;
    settings.settleMs = config.settleMs;
    settings.feed = config.feed;
    settings.moveGraceMs = kMoveGraceMs;
    if (calibration.start(settings, nowMs, ninaActive)) {
      ninaCalibrating = false;
      calibrationStarted = true;
      calibrationStartX = stepsX;
      calibrationStartY = stepsY;
      device::logEvent("calibration", "started (%s), threshold %.1f'", sim ? "simulation" : "ASIAIR",
                       settings.thresholdArcmin);
    }
  }

  if (!sim && ninaStartPending && !alignment.running() && !calibration.running() &&
      (!ninaFactorsPushed || ninaCalibrateRequested)) {
    ninaStartPending = false;
    devset::LoopConfig config = device::loopConfig();
    paloop::CalibrationSettings settings;
    settings.thresholdArcmin = config.calThresholdArcmin;
    settings.settleMs = config.settleMs;
    settings.feed = config.feed;
    settings.moveGraceMs = kMoveGraceMs;
    settings.sourceTimeoutMs = kNinaSourceTimeoutMs;
    settings.readingsToSkipAfterMotion = 1;
    if (calibration.start(settings, nowMs, false)) {
      ninaCalibrating = true;
      ninaCalibrationHandled = false;
      ninaRun = false;
      calibrationStarted = true;
      calibrationStartX = stepsX;
      calibrationStartY = stepsY;
      ninaReadingTaken = false;
      device::logEvent("calibration", "started (PC), threshold %.1f'", settings.thresholdArcmin);
    }
  }
  if (!sim && ninaStartPending) {
    ninaStartPending = false;
    if (!alignment.running() && !calibration.running()) {
      paloop::LoopSettings settings = alignment.settings();
      applyConfig(settings, device::loopConfig());
      if (ninaFactorX != 0 && ninaFactorY != 0) {
        settings.factorX = ninaFactorX;
        settings.factorY = ninaFactorY;
      }
      settings.sourceTimeoutMs = kNinaSourceTimeoutMs;
      settings.readingsToSkipAfterMotion = 1;
      settings.backlashX = ninaBacklashX;
      settings.backlashY = ninaBacklashY;
      if (ninaToleranceArcmin > 0) settings.toleranceArcmin = ninaToleranceArcmin;
      if (ninaMoveCapArcmin > 0) settings.userCapArcmin = ninaMoveCapArcmin;
      alignment.configure(settings);
      passMaxUs = 0;
      bool afterCalibration = ninaStartAfterCalibration;
      ninaStartAfterCalibration = false;
      bool loose = base::playLoose();
      if (alignment.start(nowMs, false, afterCalibration || loose)) {
        play = loose ? Play::Wanted : Play::None;
        ninaRun = true;
        lastOutcome = paloop::Outcome::None;
        lastMoves = 0;
        movesAtLastSample = 0;
        ninaReadingTaken = false;
        device::logEvent("loop", "run started (PC), factors %.2f / %.2f, tolerance %.2f', cap %.0f'", settings.factorX,
                         settings.factorY, settings.toleranceArcmin, settings.userCapArcmin);
      }
    }
  }
  if (!sim && ninaFeeding() && nina.hasReading() &&
      (!ninaReadingTaken || nina.latest().receivedMs != lastNinaReadingTakenMs)) {
    ninaReadingTaken = true;
    lastNinaReadingTakenMs = nina.latest().receivedMs;
    latest = nina.latest();
    hasLatest = true;
    addSample();
  }

  if (sim) {
    sim->track(stepsX, stepsY);
    if (sim->due(nowMs)) {
      latest = sim->read(nowMs);
      hasLatest = true;
      addSample();
    }
  }

  paloop::TickInput in;
  in.nowMs = nowMs;
  servicePlay(nowMs, runningX || runningY);
  in.observation = readingCounts() ? &latest : nullptr;
  in.axisIdle[0] = !runningX;
  in.axisIdle[1] = !runningY;
  // N.I.N.A. is the source of a run it feeds, not a competitor for the motors.
  in.ninaActive = ninaFeeding() ? false : ninaActive;
  in.hasPosition = true;
  in.position[0] = stepsX;
  in.position[1] = stepsY;
  lastRunningX = runningX;
  lastRunningY = runningY;
  bool wasMoving = relative.moving();
  paloop::LoopAction calibrationAction = calibration.tick(in);
  paloop::LoopAction relativeAction = relative.tick(in);
  paloop::LoopAction action = alignment.tick(in);
  if (relativeAction.kind != paloop::ActionKind::None) action = relativeAction;
  if (wasMoving && relative.state() == paloop::RelState::Failed) {
    device::logEvent("move", "relative move not finished: %s", hemy::blocked() ? hemy::blocked() : relative.reason());
  }
  if (calibrationAction.kind != paloop::ActionKind::None) action = calibrationAction;
  if (ninaCalibrating && !ninaCalibrationHandled && !calibration.running()) {
    ninaCalibrationHandled = true;
    bool alignAfter = ninaAlignAfterCalibration;
    ninaAlignAfterCalibration = true;  // whatever the outcome, the next request says again
    if (calibration.state() == paloop::CalState::Done) {
      // HEMY: the measure is reported, and only checked: the scale comes from the geometry.
      for (paloop::AxisId axis : {paloop::AxisId::X, paloop::AxisId::Y}) {
        double f = calibration.result(axis).stepsPerArcmin;
        if (f < 0.8 * hemy::kUnitsPerArcmin || f > 1.25 * hemy::kUnitsPerArcmin) {
          device::logEvent("calibration", "%s measures %.0f, not 300: is something slipping",
                           axis == paloop::AxisId::X ? "azimuth" : "altitude", f);
        }
      }
      ninaCalibrateRequested = false;
      // The play goes to the loop as the mean of the two directions: a split the
      // mechanism does not have biases every reversal (valo_20260919: the split
      // pair planned a -0.29' request to arrive at +4.27'; the mean converged).
      for (paloop::AxisId axis : {paloop::AxisId::X, paloop::AxisId::Y}) {
        const paloop::AxisCalibration &r = calibration.result(axis);
        if (!r.backlashValid) continue;
        float mean = meanPlay(r);
        paloop::AxisBacklash play;
        play.mode = recommendedMode(r);
        play.plusArcmin = mean;
        play.minusArcmin = mean;
        (void)play;  // HEMY: not used, see ninaBacklash()
      }
      // Align with the factors just measured, on the next pass - unless the readings were
      // the plugin's own field displacements, which no alignment can use.
      if (alignAfter) {
        ninaStartPending = true;
        ninaStartAfterCalibration = true;
      }
    }
  }
  publish(nowMs, stepsX, stepsY);
  logChanges();

  // Each leg the alignment's move is carried out in, backlash included: the
  // correction logged above is what the loop asked for, these are what the motor did.
  if (action.kind == paloop::ActionKind::Move && calibrationAction.kind == paloop::ActionKind::None) {
    device::logEvent("leg", "%s %+.2f' (%+ld steps)", action.axis == paloop::AxisId::X ? "AZ (X)" : "ALT (Y)",
                     action.arcmin, action.steps);
  }
  if (action.kind == paloop::ActionKind::Move) {
    std::snprintf(command, sizeof command, "$J=G91G21%c%ldF%d", action.axis == paloop::AxisId::X ? 'X' : 'Y',
                  action.steps, action.feed);
    return command;
  }
  if (action.kind == paloop::ActionKind::Stop) return "!";
  return nullptr;
}

#if !defined(ESP32)
void testReset() {  // a start of the simulated board
  alignment = paloop::AlignmentLoop();
  calibration = paloop::Calibration();
  relative = paloop::RelativeMove();
  nina = ninabridge::NinaSource();
  hasLatest = stepsSeen = ninaRun = ninaCalibrating = false;
  ninaCalibrationHandled = ninaAlignAfterCalibration = true;
  ninaStartPending = ninaStartAfterCalibration = ninaCalibrateRequested = personStopped = ninaReadingTaken = false;
  ninaToleranceArcmin = ninaMoveCapArcmin = 0;
  play = Play::None;
  readingsWait = false;
}
#endif

}  // namespace loopservice
