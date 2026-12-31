// One axis of the HEMY base, and the current that both share.
//
// Every way to move a motor (KStars, N.I.N.A., the page of the mount, the automatic alignment) comes through
// moveTo() below, and there is no way around the soft limits, the unknown position, or the "one motor at a time" rule.
// The steps themselves are made elsewhere, by a timer: see ../steps.h. Here loop() only gives the next leg.
//
// Positions seen from outside are UNITS (300 per arcminute). The motor counts RAW steps.
#pragma once
#include <Arduino.h>
#include <hardware/gpio.h>

#include "../steps.h"
#include "axis_path.h"
#include "base_rules.h"
#include "erb_board.h"

namespace hemy {

// One motor at a time (the fuse of the base is 3 A), and no current in the motors at rest.
class MotorBus {
 public:
  static constexpr uint32_t kWakeMs = 200, kReleaseAfterMs = 5000, kSettleMs = 500;

  // beforeMotion: motors still off, called once before the first step. false = do not move.
  // afterMotion: called once, when both axes have stopped and settled.
  void begin(bool (*beforeMotion)(), void (*afterMotion)()) {
    before_ = beforeMotion;
    after_ = afterMotion;
    for (const board::AxisPins &p : board::kPins) {
      gpio_init(p.enable);
      gpio_put(p.enable, true);  // high = no current. Before the pin becomes an output, so that the motors never get any here
      gpio_set_dir(p.enable, GPIO_OUT);
    }
    on_[0] = on_[1] = false;
    inMotion_ = false;
    owner_ = -1;
  }

  enum class Grant { Wait, Go, Refused };
  Grant acquire(int axis) {
    if (owner_ >= 0 && owner_ != axis) return Grant::Wait;
    if (owner_ < 0) {
      if (!inMotion_) {
        if (before_ != nullptr && !before_()) return Grant::Refused;
        inMotion_ = true;
      }
      owner_ = axis;
      if (!on_[axis]) {
        cut();  // the screws hold by themselves: only the motor that turns gets current
        on_[axis] = true;
        gpio_put(board::kPins[axis].enable, false);
        onSinceMs_ = millis();
      }
    }
    return static_cast<uint32_t>(millis() - onSinceMs_) >= kWakeMs ? Grant::Go : Grant::Wait;
  }
  void release(int axis) {
    if (owner_ == axis) owner_ = -1;
    lastStepMs_ = millis();
  }
  // Called at each loop. anyRunning: an axis moves, waits or settles.
  void service(bool anyRunning) {
    if (inMotion_ && owner_ < 0 && !anyRunning) {
      inMotion_ = false;
      if (after_ != nullptr) after_();
    }
    if (powered() && !inMotion_ && static_cast<uint32_t>(millis() - lastStepMs_) >= kReleaseAfterMs) cut();
  }
  void cut() {
    for (const board::AxisPins &p : board::kPins) gpio_put(p.enable, true);
    on_[0] = on_[1] = false;
  }
  bool powered() const { return on_[0] || on_[1]; }
  bool inMotion() const { return inMotion_; }

 private:
  bool on_[2] = {}, inMotion_ = false;
  bool (*before_)() = nullptr;
  void (*after_)() = nullptr;
  int owner_ = -1;  // 0 azimuth, 1 altitude, -1 nobody
  uint32_t onSinceMs_ = 0, lastStepMs_ = 0;
};
inline MotorBus &bus() { static MotorBus b; return b; }

// Why the last command was refused; nullptr when it was not.
inline const char *&refusal() { static const char *r = nullptr; return r; }
inline const char *takeRefusal() { const char *r = refusal(); refusal() = nullptr; return r; }

// Set by base_service: a reason that forbids every normal move, or nullptr.
inline const char *&blocked() { static const char *r = kPositionUnknown.s; return r; }

class BaseAxis {
 public:
  static constexpr float kMinRawSpeed = 1000, kMaxRawSpeed = 3000;
  static constexpr double kSmallestMove = 15;               // units: 3 arcseconds, about half a full step of the motor

  explicit BaseAxis(AxisId id) : id_(id), axis_(id == AxisId::Az ? 0 : 1) {}
  void beginPins() {
    for (uint8_t pin : {board::kPins[axis_].dir, board::kPins[axis_].step}) {
      gpio_init(pin);
      gpio_set_dir(pin, GPIO_OUT);
    }
  }

  // --- set by base_service -------------------------------------------------------------------
  void setTuning(const Tuning &t) { tuning_ = t; }
  const Tuning &tuning() const { return tuning_; }
  void setLimits(const Limits &l) { limits_ = l; }
  const Limits &limits() const { return limits_; }
  // false: "+" is DIR high. Only at rest.
  void setReversed(bool reversed) { reversed_ = reversed; }
  long rawPosition() const { return raw_ + (stepping_ ? dir_ * steps::done() : 0); }
  // The base stands here. Only at rest.
  void declare(long raw) {
    raw_ = raw;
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
  // Before the board aligns by itself. Turned by hand or stopped on its way, the screw stands
  // anywhere in its play, and the next move is wrong by up to the whole dead zone: 7 to 15 arcminutes
  // in azimuth. So it goes round the dead zone once and comes back to the same place, on the usual side.
  bool loose() const { return known_ && !flankUp_; }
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

  // --- what the orders of the PC call ---------------------------------------------------------
  void setMaxSpeed(float unitsPerSecond) { feed_ = unitsPerSecond; }
  bool isRunning() const { return state_ != Rest; }
  long targetPosition() const { return hasNext_ ? next_ : target_; }
  long currentPosition() const {
    if (state_ == Rest || state_ == Settling || state_ == Waiting) return shown_;
    return shownUnits(from_, target_, done_ + std::labs(rawPosition() - legStart_), path_.length);
  }
  void move(long units) {
    if (units > kFar || units < -kFar) { refuseLimit(); return; }
    moveTo((isRunning() ? targetPosition() : shown_) + units);
  }
  void moveTo(long units) {
    if (blocked() != nullptr) { refusal() = blocked(); return; }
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
    if (state_ == Waiting) { state_ = Rest; target_ = shown_; bus().release(axis_); return; }
    if (state_ == Moving) {
      steps::slowDown();
      state_ = Stopping;
    }
  }

  // Called at each pass of loop().
  bool run() {
    switch (state_) {
      case Rest: return false;
      case Waiting:
        switch (bus().acquire(axis_)) {
          case MotorBus::Grant::Wait: return true;
          case MotorBus::Grant::Refused: hasNext_ = false; state_ = Rest; target_ = shown_; return false;
          case MotorBus::Grant::Go: break;
        }
        leg_ = 0;
        done_ = 0;
        state_ = Moving;
        startLeg();
        return true;
      case Moving:
        if (steps::running()) return true;
        if (!endLeg()) { landed(); settle(); return true; }  // stopped by the timer itself: see steps::hung()
        if (++leg_ < path_.legs) { startLeg(); return true; }
        if (bench_) landed(); else { shown_ = target_; flankUp_ = true; }
        settle();
        return true;
      case Stopping:
        if (steps::running()) return true;
        endLeg();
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
    // the limits in force: they depend on the rod and on the doubts. Rounded inward
    double lo = std::ceil(degreesFromRaw(id_, limits_.lo) * 10 - 1e-3) / 10;
    double hi = std::floor(degreesFromRaw(id_, limits_.hi) * 10 + 1e-3) / 10;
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
    legStart_ = raw_;
    const long way = path_.leg[leg_] - legStart_;
    dir_ = way >= 0 ? 1 : -1;
    gpio_put(board::kPins[axis_].dir, (dir_ > 0) != reversed_);
    stepping_ = true;
    steps::start(board::kPins[axis_].step, std::labs(way), rawSpeed_);
  }
  // The timer has finished: true when the whole leg was made.
  bool endLeg() {
    raw_ = rawPosition();
    stepping_ = false;
    done_ += std::labs(raw_ - legStart_);
    return raw_ == path_.leg[leg_];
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
    bus().release(axis_);
  }

  const AxisId id_;
  const int axis_;
  Tuning tuning_{900, 190};
  Limits limits_{0, 0};
  State state_ = Rest;
  Path path_;
  int leg_ = 0, dir_ = 1;
  long raw_ = 0;           // where the motor stands, without the leg that runs
  bool stepping_ = false, reversed_ = false;
  long legStart_ = 0, done_ = 0;
  long shown_ = 0, from_ = 0, target_ = 0, next_ = 0, before_ = 0, oldNext_ = 0;
  bool known_ = false, hasNext_ = false, hadNext_ = false, flankUp_ = false, bench_ = false, fresh_ = false;
  float feed_ = 1000, nextFeed_ = 1000, oldFeed_ = 1000, rawSpeed_ = 1000;
  uint32_t settleMs_ = 0;
  char limitText_[80] = "";
};

}  // namespace hemy
