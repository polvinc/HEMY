// Tests of ../src/bench.h on a PC: ./run_tests.sh
#include <cstdio>
#include <cstdlib>
#include <vector>

#include "../src/bench.h"

using namespace bench;
static int bad = 0, count = 0;
#define CHECK(x) do { ++count; if (!(x)) { ++bad; std::printf("FAIL line %d: %s\n", __LINE__, #x); } } while (0)

// What the wire does while we wait. High: held up. Low: the 20 k wins. Late: low, then the driver switches on before it answers.
enum class Wire { High, Low, Late };

static std::vector<uint8_t> record(Wire w, uint8_t reg, uint32_t value, double bitUs, double delayBits, double phase) {
  uint8_t f[8];
  hemy::tmcWriteRequest(0, reg, value, f);
  f[1] = 0xFF; f[2] = reg; f[7] = hemy::tmcCrc(f, 7);
  std::vector<uint8_t> bits;
  for (uint8_t b : f) { bits.push_back(0); for (int i = 0; i < 8; ++i) bits.push_back(b >> i & 1); bits.push_back(1); }
  const double t0 = delayBits * bitUs + phase, on = t0 - 2 * bitUs;
  std::vector<uint8_t> s(kSamples);
  for (size_t i = 0; i < kSamples; ++i) {
    const double b = (i - t0) / bitUs;
    if (i < t0) s[i] = w == Wire::High ? 1 : i < 2 ? 1 : w == Wire::Late && i >= on ? 1 : 0;
    else if (b < bits.size()) s[i] = bits[static_cast<size_t>(b)];
    else if (b < bits.size() + 4) s[i] = 1;
    else s[i] = w == Wire::High;
  }
  return s;
}

int main() {
  // the answer is found in all three cases, for a driver 3 % too slow or too fast, short and long delay
  int tried = 0, found = 0;
  for (Wire w : {Wire::High, Wire::Low, Wire::Late})
    for (double skew : {0.97, 0.985, 1.0, 1.015, 1.03})
      for (double wait : {8.0, 24.0})
        for (double phase = 0; phase < 1; phase += 0.25)
          for (uint32_t v : {0u, 0xFFFFFFFFu, 0x21000040u, 0x55555555u, 0xAAAAAAAAu, 0x000001FEu, 0x80000001u})
            for (uint8_t reg : {uint8_t(0x06), uint8_t(0x41), uint8_t(0x6F), uint8_t(0x01)}) {
              const auto s = record(w, reg, v, kBitUs * skew, wait, phase);
              const Answer a = findAnswer(s.data(), s.size(), reg);
              ++tried;
              found += a.found && a.value == v;
              if (a.found && w == Wire::High) CHECK(a.idleHigh == 100);
              if (a.found && w == Wire::Low) CHECK(a.idleHigh < 10);
            }
  CHECK(found == tried);
  std::printf("answers found: %d of %d\n", found, tried);

  // nothing there, another register, one wrong bit: never an answer
  std::vector<uint8_t> flat(kSamples, 0);
  CHECK(!findAnswer(flat.data(), flat.size(), 6).found);
  flat.assign(kSamples, 1);
  CHECK(!findAnswer(flat.data(), flat.size(), 6).found);
  auto other = record(Wire::Low, 0x06, 0x21000040, kBitUs, 24, 0);
  CHECK(!findAnswer(other.data(), other.size(), 0x41).found);
  int accepted = 0;
  for (size_t bit = 0; bit < 80; ++bit) {
    auto s = record(Wire::High, 0x06, 0x21000040, kBitUs, 24, 0);
    for (size_t i = 0; i < kBitUs; ++i) s[(24 + bit) * kBitUs + i] ^= 1;
    accepted += findAnswer(s.data(), s.size(), 6).found;
  }
  CHECK(accepted == 0);
  std::srand(1);
  accepted = 0;
  for (int k = 0; k < 2000; ++k) {
    for (auto &q : flat) q = std::rand() >> 8 & 1;
    accepted += findAnswer(flat.data(), flat.size(), 6).found;
  }
  CHECK(accepted == 0);

  // current: never more than asked, and less than 6 % below
  for (int mA = 300; mA <= 1350; mA += 10) {
    CHECK(milliamps(currentScale(mA)) <= mA + 1);
    CHECK(milliamps(currentScale(mA)) >= mA - 60);
  }
  CHECK(currentScale(5000) == 31 && currentScale(0) == 0);
  CHECK(tstep(3000) == 250 && tstep(2000) == 375);
  CHECK(signalVolts(1300) < 0.05f && signalVolts(1330) > 0.05f);

  // ramp: every step is made, never too fast, never a jump, and it ends slowly
  for (long steps : {1L, 2L, 500L, 3000L, 20000L})
    for (float v : {300.f, 2000.f, 6000.f}) {
      Ramp r;
      r.begin(steps, v, 4000);
      long n = 0;
      float last = Ramp::kStart, top = 0, w;
      bool jump = false;
      while ((w = r.next()) > 0) {
        const float s = 1e6f / w;
        jump |= std::fabs(s * s - last * last) > 2 * 4000 * 1.05f + 1;
        last = s; ++n;
        if (s > top) top = s;
      }
      CHECK(n == steps && r.done() == steps && !jump && top <= v * 1.001f && last < 320);
    }
  Ramp r;
  r.begin(100000, 3000, 4000);
  for (int i = 0; i < 5000; ++i) r.next();
  CHECK(r.atTop());
  r.slowDown();
  long n = 0;
  while (r.next() > 0) ++n;
  CHECK(n > 1000 && n < 1200);

  std::printf("%d checks, %d failed\n", count, bad);
  return bad != 0;
}
