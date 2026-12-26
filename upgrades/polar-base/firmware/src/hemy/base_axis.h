// One axis of the HEMY base, and the 12 V that both share.
//
// The OAPA protocol code (oapa_protocol.inc) is kept as its author wrote it. It calls an object
// named AccelStepper: main.cpp gives it this class instead. So every way to move a motor (KStars,
// N.I.N.A., the page, the automatic alignment) comes through moveTo() below, and there is no way
// around the soft limits, the unknown position, or the "one motor at a time" rule.
//
// Positions seen from outside are UNITS (300 per arcminute). The motor counts RAW steps.
#pragma once
#include <AccelStepper.h>
#include <Arduino.h>

#include "axis_path.h"
#include "base_rules.h"

namespace hemy {

// One motor at a time (the fuse of the base is 3 A), and no current in the motors at rest.
class MotorBus {
 public:
  static constexpr uint32_t kWakeMs = 200, kReleaseAfterMs = 5000, kSettleMs = 500;

  // beforeMotion: motors still off, called once before the first step. false = do not move.
  // afterMotion: called once, when both axes have stopped and settled.
  void begin(int enablePin, bool (*beforeMotion)(), void (*afterMotion)()) {
    pin_ = enablePin;
    before_ = beforeMotion;
    after_ = afterMotion;
    digitalWrite(pin_, HIGH);  // HIGH = motors off. Before pinMode, so that they never get current here
    pinMode(pin_, OUTPUT);
    digitalWrite(pin_, HIGH);
    on_ = inMotion_ = false;
    owner_ = nullptr;
  }

  enum class Grant { Wait, Go, Refused };
  Grant acquire(const void *who) {
    if (owner_ != nullptr && owner_ != who) return Grant::Wait;
    if (owner_ == nullptr) {
      if (!inMotion_) {
        if (before_ != nullptr && !before_()) return Grant::Refused;
        inMotion_ = true;
      }
      owner_ = who;
      if (!on_) {
        on_ = true;
        digitalWrite(pin_, LOW);
        onSinceMs_ = millis();
      }
    }
    return static_cast<uint32_t>(millis() - onSinceMs_) >= kWakeMs ? Grant::Go : Grant::Wait;
  }
  void release(const void *who) {
    if (owner_ == who) owner_ = nullptr;
    lastStepMs_ = millis();
  }
  // Called at each loop. anyRunning: an axis moves, waits or settles.
  void service(bool anyRunning) {
    if (inMotion_ && owner_ == nullptr && !anyRunning) {
      inMotion_ = false;
      if (after_ != nullptr) after_();
    }
    if (on_ && !inMotion_ && static_cast<uint32_t>(millis() - lastStepMs_) >= kReleaseAfterMs) cut();
  }
  void cut() {
    digitalWrite(pin_, HIGH);
    on_ = false;
  }
  bool powered() const { return on_; }
  bool inMotion() const { return inMotion_; }

 private:
  int pin_ = -1;
  bool on_ = false, inMotion_ = false;
  bool (*before_)() = nullptr;
  void (*after_)() = nullptr;
  const void *owner_ = nullptr;
  uint32_t onSinceMs_ = 0, lastStepMs_ = 0;
};
inline MotorBus &bus() { static MotorBus b; return b; }

// Why the last command was refused; nullptr when it was not.
inline const char *&refusal() { static const char *r = nullptr; return r; }
inline const char *takeRefusal() { const char *r = refusal(); refusal() = nullptr; return r; }

// Set by base_service: a reason that forbids every normal move, or nullptr.
inline const char *&blocked() { static const char *r = kPositionUnknown.s; return r; }

class BaseAxis : protected AccelStepper {
 public:
  using AccelStepper::DRIVER;
  using AccelStepper::runSpeed;          // named by the homing code of OAPA, never used here
  using AccelStepper::setPinsInverted;
  using AccelStepper::setSpeed;
  using AccelStepper::speed;

  static constexpr float kAcceleration = 4000;              // raw steps/s2: a stop from full speed takes 1125 raw steps
  static constexpr float kMinRawSpeed = 1000, kMaxRawSpeed = 3000;
  static constexpr double kSmallestMove = 15;               // units: 3 arcseconds, about half a full step of the motor

  BaseAxis(uint8_t type, uint8_t stepPin, uint8_t dirPin) : AccelStepper(type, stepPin, dirPin) {}

  // --- set by base_service -------------------------------------------------------------------
  void configure(AxisId id, const Tuning &t) { id_ = id; tuning_ = t; }
  void setTuning(const Tuning &t) { tuning_ = t; }
  const Tuning &tuning() const { return tuning_; }
  void setLimits(const Limits &l) { limits_ = l; }
  // A reason that forbids every normal move of this axis alone, or nullptr.
  void forbid(const char *reason) { forbidden_ = reason; }
  const Limits &limits() const { return limits_; }
  long rawPosition() { return AccelStepper::currentPosition(); }
  // The base stands here. Only at rest.
  void declare(long raw) {
    AccelStepper::setCurrentPosition(raw);
    shown_ = target_ = unitsFromRaw(id_, raw);
    known_ = true;
    flankUp_ = false;
    state_ = Rest;
    hasNext_ = false;
  }
  // The place is not known any more: the PC sees 0. Only at rest.
  void forget() {
    known_ = false;
    shown_ = target_ = 0;
    flankUp_ = false;
    state_ = Rest;
    hasNext_ = false;
  }
  // Bench move for the checks of the owner: raw steps, slow, without soft limits. Only at rest.
  void benchMove(long rawSteps, float rawSpeed) {
    path_ = Path();
    path_.start = rawPosition();
    path_.leg[0] = path_.start + rawSteps;
    path_.legs = 1;
    path_.length = std::labs(rawSteps);
    bench_ = true;
    rawSpeed_ = rawSpeed;
    from_ = shown_;
    target_ = known_ ? unitsFromRaw(id_, path_.leg[0]) : 0;
    state_ = Waiting;
  }
  // Light base, before the board aligns by itself. Turned by hand or stopped on its way, the screw stands
  // anywhere in its play, and the next move is wrong by up to the whole dead zone: 20 arcminutes in
  // azimuth. So it goes round the dead zone once and comes back to the same place, on the usual side.
  bool loose() const { return known_ && !flankUp_ && forbidden_ == nullptr; }
  bool takeUpPlay() {
    if (!loose() || state_ != Rest) return false;
    if (blocked() != nullptr) { refusal() = blocked(); return false; }
    Path p = planPath(rawPosition(), rawPosition(), false, tuning_);
    if (p.lowest < limits_.lo || p.highest > limits_.hi) { refuseLimit(); return false; }
    start(p, shown_, feed_);
    return true;
  }
  // Two axes can be asked in one line. When one is refused, the other must not start either.
  void beginCommand() { fresh_ = false; }
  void rollback() {
    if (!fresh_) return;
    fresh_ = false;
    if (hasNext_) { hasNext_ = hadNext_; next_ = oldNext_; nextFeed_ = oldFeed_; }
    else if (state_ == Waiting) { state_ = Rest; target_ = shown_; }
    else if (state_ == Rest) target_ = shown_ = before_;
  }

  // --- what the OAPA code calls --------------------------------------------------------------
  void setAcceleration(float) { AccelStepper::setAcceleration(kAcceleration); }
  void setMaxSpeed(float unitsPerSecond) { feed_ = unitsPerSecond; }
  bool isRunning() { return state_ != Rest; }
  long distanceToGo() { return (hasNext_ ? next_ : target_) - currentPosition(); }
  long targetPosition() { return hasNext_ ? next_ : target_; }
  long currentPosition() {
    if (state_ == Rest || state_ == Settling || state_ == Waiting) return shown_;
    return shownUnits(from_, target_, done_ + std::labs(rawPosition() - legStart_), path_.length);
  }
  void move(long units) {
    if (units > kFar || units < -kFar) { refuseLimit(); return; }
    moveTo((isRunning() ? targetPosition() : shown_) + units);
  }
  void moveTo(long units) {
    if (blocked() != nullptr) { refusal() = blocked(); return; }
    if (forbidden_ != nullptr) {
      if (units != targetPosition()) refusal() = forbidden_;
      return;
    }
    // Otherwise a small move asked just after STOP would add up to the move that was stopped.
    if (state_ == Stopping) { refusal() = "the motor is still slowing down: ask again"; return; }
    if (units > kFar || units < -kFar) { refuseLimit(); return; }
    bool busy = isRunning();
    bool stands = state_ == Settling && !hasNext_;  // the way starts where the axis really is, for example after a STOP
    long now = busy && !stands ? rawFromUnits(id_, targetPosition()) : rawPosition();
    long goal = rawFromUnits(id_, units);
    if (std::labs(goal - now) < kSmallestMove * rawPerUnit(id_, units)) {
      // Less than the motor can place: only the wish is noted, the next move will include it.
      if (goal < limits_.lo || goal > limits_.hi) { refuseLimit(); return; }
      if (!busy) { fresh_ = true; before_ = shown_; shown_ = target_ = units; }
      else queue(units);
      return;
    }
    Path p = planPath(now, goal, busy && !stands ? true : flankUp_, tuning_);
    if (p.lowest < limits_.lo || p.highest > limits_.hi) { refuseLimit(); return; }
    if (busy) queue(units); else start(p, units, feed_);
  }
  void stop() {
    hasNext_ = false;
    fresh_ = false;
    if (state_ == Waiting) { state_ = Rest; target_ = shown_; bus().release(this); return; }
    if (state_ == Moving) {
      AccelStepper::stop();
      if (AccelStepper::speed() == 0) AccelStepper::moveTo(rawPosition());  // between two legs: there is nothing to slow down
      state_ = Stopping;
    }
  }
  // "$H" of OAPA sets the position to zero where it stands. Never here: see $BASE=middle.
  void setCurrentPosition(long) { refusal() = "use $BASE=middle"; }

  // Called at each pass of loop(). One step at most.
  bool run() {
    switch (state_) {
      case Rest: return false;
      case Waiting:
        switch (bus().acquire(this)) {
          case MotorBus::Grant::Wait: return true;
          case MotorBus::Grant::Refused: hasNext_ = false; state_ = Rest; target_ = shown_; return false;
          case MotorBus::Grant::Go: break;
        }
        AccelStepper::setMaxSpeed(rawSpeed_);
        AccelStepper::setAcceleration(kAcceleration);
        leg_ = 0;
        done_ = 0;
        state_ = Moving;
        startLeg();
        return true;
      case Moving:
        AccelStepper::run();
        if (AccelStepper::isRunning()) return true;
        done_ += std::labs(path_.leg[leg_] - legStart_);
        if (++leg_ < path_.legs) { startLeg(); return true; }
        if (bench_) landed(); else { shown_ = target_; flankUp_ = true; }
        settle();
        return true;
      case Stopping:
        AccelStepper::run();
        if (AccelStepper::isRunning()) return true;
        landed();
        settle();
        return true;
      case Settling:
        if (hasNext_) {
          Path p = planPath(rawPosition(), rawFromUnits(id_, next_), flankUp_, tuning_);
          hasNext_ = false;
          // Looked at again, in case the axis is not where it was expected when this was asked.
          if (p.lowest < limits_.lo || p.highest > limits_.hi) { target_ = shown_; return true; }
          if (std::labs(rawFromUnits(id_, next_) - rawPosition()) < kSmallestMove * rawPerUnit(id_, next_)) { shown_ = target_ = next_; return true; }
          start(p, next_, nextFeed_);
          return true;
        }
        if (static_cast<uint32_t>(millis() - settleMs_) < MotorBus::kSettleMs) return true;
        state_ = Rest;
        return false;
    }
    return false;
  }

 private:
  enum State { Rest, Waiting, Moving, Stopping, Settling };

  static constexpr long kFar = 100 * 18000L;  // units: 100 degrees, more than any place of this base

  // One request can wait behind the move that runs; a newer one replaces it.
  void queue(long units) {
    hadNext_ = hasNext_;
    oldNext_ = next_;
    oldFeed_ = nextFeed_;
    hasNext_ = fresh_ = true;
    next_ = units;
    nextFeed_ = feed_;
  }
  void refuseLimit() {
    if (refusal() != nullptr) return;
    double lo = id_ == AxisId::Az ? -kAzLimitDeg : altRange(0).lo, hi = id_ == AxisId::Az ? kAzLimitDeg : altRange(0).hi;
    if (kLight) {  // the limits in force: they depend on the rod and on the doubts. Rounded inward
      lo = std::ceil(degreesFromRaw(id_, limits_.lo) * 10 - 1e-3) / 10;
      hi = std::floor(degreesFromRaw(id_, limits_.hi) * 10 + 1e-3) / 10;
    }
    std::snprintf(limitText_, sizeof limitText_, "%s: beyond the soft limits (%g to %g degrees)", id_ == AxisId::Az ? "azimuth" : "altitude", lo, hi);
    refusal() = limitText_;
  }
  void start(const Path &p, long units, float feed) {
    fresh_ = true;
    before_ = shown_;
    path_ = p;
    bench_ = false;
    from_ = shown_;
    target_ = units;
    double raw = feed * rawPerUnit(id_, units);
    if (raw < kMinRawSpeed) raw = kMinRawSpeed;
    if (raw > kMaxRawSpeed) raw = kMaxRawSpeed;
    // The speed of the PC is for the way it asked for. The hidden part goes at full speed: KStars
    // does not know of it and allows 10 seconds for it, both axes together.
    double seen = std::labs(p.legs > 0 ? p.leg[p.legs - 1] - p.start : 0), hidden = p.length - seen;
    rawSpeed_ = p.length > 0 ? static_cast<float>(p.length / (seen / raw + hidden / kMaxRawSpeed)) : static_cast<float>(raw);
    state_ = Waiting;
  }
  void startLeg() {
    legStart_ = rawPosition();
    dir_ = path_.leg[leg_] >= legStart_ ? 1 : -1;
    AccelStepper::moveTo(path_.leg[leg_]);
  }
  // Stopped on the way: say where the telescope is, as well as we know it. The screw is still wound
  // up in the direction it came from.
  void landed() {
    shown_ = target_ = known_ ? unitsFromRaw(id_, rawPosition() - (bench_ ? 0 : dir_ * tuning_.relief)) : 0;
    flankUp_ = false;
  }
  void settle() {
    state_ = Settling;
    settleMs_ = millis();
    bus().release(this);
  }

  AxisId id_ = AxisId::Az;
  Tuning tuning_{900, 190};
  Limits limits_{0, 0};
  State state_ = Rest;
  Path path_;
  int leg_ = 0, dir_ = 1;
  long legStart_ = 0, done_ = 0;
  long shown_ = 0, from_ = 0, target_ = 0, next_ = 0, before_ = 0, oldNext_ = 0;
  bool known_ = false, hasNext_ = false, hadNext_ = false, flankUp_ = false, bench_ = false, fresh_ = false;
  float feed_ = 1000, nextFeed_ = 1000, oldFeed_ = 1000, rawSpeed_ = 1000;
  uint32_t settleMs_ = 0;
  const char *forbidden_ = nullptr;
  char limitText_[80] = "";
};

}  // namespace hemy
