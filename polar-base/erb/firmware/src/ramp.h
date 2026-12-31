// Steps with a ramp, the same as in the bench test of the board. Pure, tested on the PC.
#pragma once
#include <cmath>

namespace steps {

class Ramp {
 public:
  static constexpr float kStart = 300;  // steps/s: the first and the last step
  void begin(long steps, float speed, float accel) {
    left_ = steps; top2_ = speed < kStart ? kStart * kStart : speed * speed; a2_ = 2 * accel; v2_ = kStart * kStart; speed_ = 0;
  }
  // Microseconds until the next step. 0 = the move is over.
  float next() {
    if (left_ <= 0) { speed_ = 0; return 0; }
    const float down2 = kStart * kStart + a2_ * static_cast<float>(left_ - 1);
    v2_ += a2_;
    if (v2_ > top2_) v2_ = top2_;
    if (v2_ > down2) v2_ = down2;
    --left_;
    speed_ = std::sqrt(v2_);
    return 1e6f / speed_;
  }
  void slowDown() {  // stop with the ramp
    const long need = static_cast<long>((v2_ - kStart * kStart) / a2_) + 1;
    if (need < left_) left_ = need;
  }
  float speed() const { return speed_; }

 private:
  long left_ = 0;
  float top2_ = kStart * kStart, a2_ = 1, v2_ = 0, speed_ = 0;
};

}  // namespace steps
