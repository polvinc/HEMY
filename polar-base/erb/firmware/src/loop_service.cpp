// From OAPA 1.3.7 by Michele Bergo (MIT, see LICENSE-OAPA), without its web page, its simulation and ASIAIR.
#include "loop_service.h"

#include <cmath>
#include <cstdio>
#include <cstring>

#include "events.h"
#include "hemy/base_axis.h"
#include "hemy/base_service.h"
#include "hemy/geometry.h"
#include "loop/alignment_loop.h"
#include "loop/calibration.h"
#include "loop/relative_move.h"
#include "nina_bridge.h"

namespace loopservice {
namespace {

constexpr uint32_t kNinaSourceTimeoutMs = 60000;
constexpr uint32_t kMoveGraceMs = 10000;  // HEMY: the way up at the end of a move takes up to 6 s

paloop::AlignmentLoop alignment;
paloop::Calibration calibration;
paloop::Observation latest;
bool hasLatest = false;
char command[48];
paloop::Outcome lastOutcome = paloop::Outcome::None;
int lastMoves = 0;
paloop::CalState lastCalState = paloop::CalState::Idle;
ninabridge::NinaSource nina;
int feeder = 0;                // the port that feeds it: its silence stops the motors
bool ninaStartPending = false;
bool ninaStartAfterCalibration = false;  // the axes have just moved: the next run's first reading is stale
bool ninaRun = false;  // the current (or last) run is fed by N.I.N.A.
double ninaToleranceArcmin = 0;  // 0 until the plugin pushes TPPA's tolerance
double ninaMoveCapArcmin = 0;    // 0 until the plugin pushes its move cap: the board's own applies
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

// HEMY: a run begins with a small probe, to learn which way each axis goes. An axis that stands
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

// The values that the page of the E4 board could change. Here they are fixed; N.I.N.A. sends its own tolerance and move cap.
constexpr double kToleranceArcmin = 1.0, kCalibrationThresholdArcmin = 2.0;
constexpr uint32_t kSettleMs = 2000;
constexpr int kFeed = 2000;               // units per second: 6.7 arcminutes per second

paloop::CalibrationSettings calibrationSettings() {
  paloop::CalibrationSettings s;
  s.thresholdArcmin = kCalibrationThresholdArcmin;
  s.settleMs = kSettleMs;
  s.feed = kFeed;
  s.moveGraceMs = kMoveGraceMs;
  s.sourceTimeoutMs = kNinaSourceTimeoutMs;
  s.readingsToSkipAfterMotion = 1;
  return s;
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
      events::add("move", "the play of the screws is taken up first");
      base::hostAskedMove(feeder, kPcSilenceMs);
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
    events::add("move", "%s AZ %.2f' ALT %.2f'", plan.isProbe ? "probe" : "correction", plan.x, plan.y);
  }
  if (alignment.outcome() != lastOutcome) {
    lastOutcome = alignment.outcome();
    if (lastOutcome != paloop::Outcome::None) {
      events::add("loop", "%s: %.56s", paloop::outcomeName(lastOutcome), alignment.reason().c_str());
    }
  }
  paloop::CalState state = calibration.state();
  if (state == lastCalState) return;
  lastCalState = state;
  if (state == paloop::CalState::Done) {
    events::add("calibration", "AZ (X) %.1f (%+d), ALT (Y) %.1f (%+d) steps per arcmin",
                calibration.result(paloop::AxisId::X).stepsPerArcmin, calibration.result(paloop::AxisId::X).sign,
                calibration.result(paloop::AxisId::Y).stepsPerArcmin, calibration.result(paloop::AxisId::Y).sign);
  } else if (state == paloop::CalState::Failed || state == paloop::CalState::Stopped) {
    events::add("calibration", "%s: %.60s", paloop::calStateName(state), calibration.reason().c_str());
  }
}

}  // namespace

void ninaReading(double azArcmin, double altArcmin, uint32_t nowMs) {
  if (!nina.onReading(azArcmin, altArcmin, nowMs, alignment.running() || calibration.running())) return;
  if (personStopped) events::add("loop", "readings not used: stopped by hand, connect again to start");
  else ninaStartPending = true;
}

void ninaFactors(double factorX, double factorY) {
  // HEMY: other factors belong to another base; ours stays.
  if (std::fabs(factorX - hemy::kUnitsPerArcmin) > 1 || std::fabs(factorY - hemy::kUnitsPerArcmin) > 1) {
    events::add("settings", "factors %.1f/%.1f of the PC not used, this base has 300/300", factorX, factorY);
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
  // HEMY: the scale of this base is known and always the same (src/hemy/geometry.h). It is reported like a
  // factor of the host, sign 0 (not measured), wherever the board has no result of its own.
  if (!calibration.running()) {
    if (!x.valid) {
      s.xValid = true;
      s.xFactor = hemy::kUnitsPerArcmin;
      s.xSign = 0;
    }
    if (!y.valid) {
      s.yValid = true;
      s.yFactor = hemy::kUnitsPerArcmin;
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

// HEMY: the base takes care of its dead zone itself (src/hemy/axis_path.h). Doing it twice would
// overshoot, so the values of the PC are not used.
void ninaBacklash() { newRunAllowed(); }  // TPPA sends this at each connection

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

void pcGone() {
  if (ninaFeeding() || ninaStartPending) nina = ninabridge::NinaSource();  // N.I.N.A. comes back by itself: its next reading starts again
  ninaStartPending = ninaStartAfterCalibration = ninaCalibrateRequested = false;
  relative.stopByUser("the PC is gone");
  if (ninaDriving()) alignment.stopBySource("the PC is gone");
  if (ninaCalibratingNow()) calibration.stopBySource("the PC is gone");
}

void fedBy(int port) { feeder = port; }
int feederPort() { return feeder; }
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
  events::add("loop", "the PC moved the axes: run stopped");
}

void motionRefused(const char *why) {
  if (alignment.running()) alignment.stopBySource(why);
  if (calibration.running()) calibration.stopBySource(why);
  relative.stopByUser(why);
}

const char *ninaRelativeMove(double azArcmin, double altArcmin, uint32_t nowMs) {
  if (calibration.running()) return "calibrating";
  if (relative.moving() || lastRunningX || lastRunningY) return "an axis is moving";
  // The board's own cap bounds a relative move; $M? reports it so the host sizes its moves to
  // it. A cap a host pushed with $M= is the correction cap of a run it feeds, not this bound.
  if (std::fabs(azArcmin) > kMoveCapArcmin || std::fabs(altArcmin) > kMoveCapArcmin) return "beyond the move cap";
  if (ninaFeeding()) {
    if (ninaDriving()) alignment.stopByUser();
    events::add("loop", "the PC asked for a move: run stopped");
  }
  paloop::RelativeSettings s;
  s.factorX = s.factorY = hemy::kUnitsPerArcmin;
  s.feed = kFeed;
  s.moveGraceMs = kMoveGraceMs;
  relative.start(s, azArcmin, altArcmin, nowMs, alignment.engagement(paloop::AxisId::X),
                 alignment.engagement(paloop::AxisId::Y));
  events::add("move", "relative %+.2f' / %+.2f' (PC)", azArcmin, altArcmin);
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
  s.source = ninaRun ? "nina" : "none";
  s.moves = alignment.movesCommanded();
  s.hasReading = hasLatest;
  s.azArcmin = latest.azArcmin;
  s.altArcmin = latest.altArcmin;
  s.planX = alignment.lastPlan().x;
  s.planY = alignment.lastPlan().y;
  s.reason = personStopped && !alignment.running() ? "stopped by hand: connect again to start" : alignment.reason().c_str();
  return ninabridge::formatStatus(s, out, len);
}

const char *tick(uint32_t nowMs, long stepsX, long stepsY, bool runningX, bool runningY) {
  // Whoever moved an axis (this loop or a jog), the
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

  if (!ninaFeeding()) hasLatest = false;  // a reading is good for the run that asked for it

  if (ninaStartPending && !alignment.running() && !calibration.running() && ninaCalibrateRequested) {
    ninaStartPending = false;
    const paloop::CalibrationSettings settings = calibrationSettings();
    if (calibration.start(settings, nowMs, false)) {
      ninaCalibrating = true;
      ninaCalibrationHandled = false;
      ninaRun = false;
      ninaReadingTaken = false;
      events::add("calibration", "started (PC), threshold %.1f'", settings.thresholdArcmin);
    }
  }
  if (ninaStartPending) {
    ninaStartPending = false;
    if (!alignment.running() && !calibration.running()) {
      paloop::LoopSettings settings = alignment.settings();
      settings.factorX = settings.factorY = hemy::kUnitsPerArcmin;
      settings.settleMs = kSettleMs;
      settings.feed = kFeed;
      settings.moveGraceMs = kMoveGraceMs;
      settings.sourceTimeoutMs = kNinaSourceTimeoutMs;
      settings.readingsToSkipAfterMotion = 1;
      settings.toleranceArcmin = ninaToleranceArcmin > 0 ? ninaToleranceArcmin : kToleranceArcmin;
      settings.userCapArcmin = ninaMoveCapArcmin > 0 ? ninaMoveCapArcmin : kMoveCapArcmin;
      alignment.configure(settings);
      bool afterCalibration = ninaStartAfterCalibration;
      ninaStartAfterCalibration = false;
      bool loose = base::playLoose();
      if (alignment.start(nowMs, false, afterCalibration || loose)) {
        play = loose ? Play::Wanted : Play::None;
        ninaRun = true;
        lastOutcome = paloop::Outcome::None;
        lastMoves = 0;
        ninaReadingTaken = false;
        events::add("loop", "run started (PC), factors %.2f / %.2f, tolerance %.2f', cap %.0f'", settings.factorX,
                    settings.factorY, settings.toleranceArcmin, settings.userCapArcmin);
      }
    }
  }
  if (ninaFeeding() && nina.hasReading() &&
      (!ninaReadingTaken || nina.latest().receivedMs != lastNinaReadingTakenMs)) {
    ninaReadingTaken = true;
    lastNinaReadingTakenMs = nina.latest().receivedMs;
    latest = nina.latest();
    hasLatest = true;
  }

  paloop::TickInput in;
  in.nowMs = nowMs;
  servicePlay(nowMs, runningX || runningY);
  in.observation = readingCounts() ? &latest : nullptr;
  in.axisIdle[0] = !runningX;
  in.axisIdle[1] = !runningY;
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
    events::add("move", "relative move not finished: %s", hemy::blocked() ? hemy::blocked() : relative.reason());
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
          events::add("calibration", "%s measures %.0f, not 300: is something slipping",
                      axis == paloop::AxisId::X ? "azimuth" : "altitude", f);
        }
      }
      ninaCalibrateRequested = false;
      // Align on the next pass - unless the readings were
      // the plugin's own field displacements, which no alignment can use.
      if (alignAfter) {
        ninaStartPending = true;
        ninaStartAfterCalibration = true;
      }
    }
  }
  logChanges();

  // Each leg the alignment's move is carried out in, backlash included: the
  // correction logged above is what the loop asked for, these are what the motor did.
  if (action.kind == paloop::ActionKind::Move && calibrationAction.kind == paloop::ActionKind::None) {
    events::add("leg", "%s %+.2f' (%+ld steps)", action.axis == paloop::AxisId::X ? "AZ (X)" : "ALT (Y)",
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

#if !defined(ARDUINO)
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
