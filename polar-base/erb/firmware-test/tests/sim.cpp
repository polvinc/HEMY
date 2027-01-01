// The whole program on a simulated board: ./run_tests.sh
// Two cores with a clock of their own, two TMC2209 on their wire, two motors that somebody brakes.
#include <condition_variable>
#include <map>
#include <mutex>
#include <thread>
#include <vector>

#include "../src/main.cpp"

static int bad = 0, count = 0;
#define CHECK(x) do { ++count; if (!(x)) { ++bad; std::printf("FAIL line %d: %s\n", __LINE__, #x); } } while (0)

// ---- two cores, one at a time: the one that is behind runs ------------------------------------
static std::mutex m;
static std::condition_variable cv;
static double clockUs[2] = {0, 0};
static int turn = 0;
static bool over = false;
static thread_local int core = 0;
static void pass(double us) {
  clockUs[core] += us;
  if (clockUs[core] < clockUs[1 - core] + 30) return;
  std::unique_lock<std::mutex> l(m);
  turn = 1 - core;
  cv.notify_all();
  cv.wait(l, [] { return turn == core || over; });
  if (over && core == 1) throw 0;
}
static double now() { return clockUs[core]; }
static SimTimer timerThing;
SimTimer *timer_hw = &timerThing;
uint32_t simMicros() { pass(0.2); return static_cast<uint32_t>(static_cast<uint64_t>(now())); }
void delayMicroseconds(uint32_t us) { pass(us); }
void delay(uint32_t ms) { for (uint32_t i = 0; i < ms; ++i) pass(1000); }
uint32_t millis() { pass(0.2); return static_cast<uint32_t>(now() / 1000); }

static double lastFed = 0, longest = 0;
Rp rp2040;
void Rp::wdt_reset() { if (now() - lastFed > longest) longest = now() - lastFed; lastFed = now(); }

// ---- the drivers and the motors ---------------------------------------------------------------
enum class Wire { High, Low, Late, OnlyIfHeld, Dead };  // OnlyIfHeld: the driver forgets the question if the wire falls
static Wire wire = Wire::Low;
struct Chip {
  int en = 0, dir = 0, step = 0, pin = 0, diag = 0;
  Chip(int e, int d, int s, int p, int g) : en(e), dir(d), step(s), pin(p), diag(g) {}
  std::map<int, uint32_t> reg;
  std::vector<std::pair<double, bool>> edges;
  std::vector<bool> answer;
  double answerAt = 0, released = 0, lastStep = 0, speed = 0, onSince = 0;
  long steps = 0;
  bool on = false, forward = false, out = true;
  double load = 0.1;
  uint32_t flags = 0;
};
static Chip chips[2] = {Chip(8, 9, 10, 11, 13), Chip(14, 15, 16, 17, 19)};
static bool bothOn = false, badFrame = false;

static int guard(const Chip &c) {
  if (c.speed < 100 || now() - c.lastStep > 20000) return 0;
  double sg = 450 * std::min(1.0, c.speed / 3000) * (1 - c.load);
  return sg < 0 ? 0 : static_cast<int>(sg);
}
static void listen(Chip &c);
static bool diag(Chip &c) {
  if (!c.edges.empty() && now() - c.edges.back().first > 11 * kBitUs) listen(c);
  return c.on && c.speed > 100 && c.reg[0x14] >= tstep(static_cast<float>(c.speed)) && guard(c) <= 2 * static_cast<int>(c.reg[0x40]);
}
static void listen(Chip &c) {  // what the driver has heard since last time
  if (c.edges.empty()) return;
  auto level = [&](double t) { bool v = true; for (auto &e : c.edges) { if (e.first > t) break; v = e.second; } return v; };
  std::vector<uint8_t> b;
  double t = 0;
  for (auto &e : c.edges) if (!e.second) { t = e.first; break; }
  const double end = c.edges.back().first + kBitUs;
  while (t > 0 && t < end) {
    uint8_t v = 0;
    if (level(t + kBitUs / 2.0)) break;
    for (int i = 0; i < 8; ++i) v |= level(t + kBitUs * (i + 1.5)) << i;
    if (!level(t + kBitUs * 9.5)) { badFrame = true; break; }
    b.push_back(v);
    t += 10 * kBitUs;
  }
  c.edges.clear();
  if (b.empty()) return;
  if ((b.size() != 4 && b.size() != 8) || hemy::tmcCrc(b.data(), b.size() - 1) != b.back()) { badFrame = true; return; }
  if (b.size() == 8) {
    const int r = b[2] & 0x7F;
    const uint32_t v = static_cast<uint32_t>(b[3]) << 24 | b[4] << 16 | b[5] << 8 | b[6];
    if (r == 0x01) c.reg[r] &= ~v; else c.reg[r] = v;
    c.reg[0x02] = (c.reg[0x02] + 1) & 0xFF;
    return;
  }
  uint32_t v = c.reg[b[2]];
  if (b[2] == 0x06) v = 0x21000040;
  if (b[2] == 0x41) v = guard(c);
  if (b[2] == 0x6F) v = c.flags | (c.reg[0x10] >> 8 & 31) << 16;
  uint8_t f[8];
  hemy::tmcWriteRequest(0, b[2], v, f);
  f[1] = 0xFF; f[2] = b[2]; f[7] = hemy::tmcCrc(f, 7);
  c.answer.clear();
  for (uint8_t q : f) { c.answer.push_back(false); for (int i = 0; i < 8; ++i) c.answer.push_back(q >> i & 1); c.answer.push_back(true); }
  const int code = c.reg[0x03] >> 8 & 15;
  c.answerAt = t + (code < 2 ? 8 : (code | 1) * 8) * kBitUs * 1.02;
}
static Chip *byPin(int pin) { for (Chip &c : chips) if (pin == c.pin) return &c; return nullptr; }

void gpio_init(int) {}
void gpio_put(int pin, bool level) {
  if (Chip *c = byPin(pin)) {
    if (c->edges.size() > 90) listen(*c);
    if (!c->edges.empty() && !level && now() - c->edges.back().first > 11 * kBitUs) listen(*c);
    c->edges.push_back({now(), level});
    return;
  }
  for (Chip &c : chips) {
    if (pin == c.en) { if (!level && !c.on) c.onSince = now(); c.on = !level; if (level) c.speed = 0; }
    if (pin == c.dir) c.forward = level;
  }
  if (chips[0].on && chips[1].on) bothOn = true;
}
void gpio_set_dir(int pin, bool out) {
  Chip *c = byPin(pin);
  if (!c) return;
  c->out = out;
  if (!out) { listen(*c); c->released = now(); if (wire == Wire::Dead || (wire == Wire::OnlyIfHeld && c->answerAt - now() > 12 * kBitUs)) c->answer.clear(); }
  else c->answer.clear();
}
bool gpio_get(int pin) {
  for (Chip &c : chips) if (pin == c.diag) return diag(c);
  Chip &c = *byPin(pin);
  const double bit = kBitUs * 1.02, t = now() - c.answerAt;
  if (c.answer.empty() || t < 0) {
    if (wire == Wire::High) return true;
    return now() - c.released < 1 || (wire == Wire::Late && !c.answer.empty() && t > -3 * bit);
  }
  const size_t i = static_cast<size_t>(t / bit);
  return i < c.answer.size() ? c.answer[i] : i < c.answer.size() + 4 || wire == Wire::High;
}
void gpio_set_mask(uint32_t mask) {
  for (Chip &c : chips) if (mask == 1u << c.step && c.on) {
    ++c.steps;
    c.speed = 1e6 / (now() - c.lastStep);
    c.lastStep = now();
  }
}
void gpio_clr_mask(uint32_t) {}

// ---- the person at the keyboard ----------------------------------------------------------------
Stream Serial, Serial2;
struct Event { double at; std::string keys; int chip; double load; uint32_t flags; };
static std::vector<Event> events;
static void happen() {
  for (Event &e : events) if (e.at > 0 && now() >= e.at) {
    e.at = 0;
    for (char c : e.keys) Serial.in.push_back(c);
    if (e.chip >= 0) { chips[e.chip].load = e.load; chips[e.chip].flags = e.flags; }
  }
}
int Stream::available() { pass(0.2); happen(); return static_cast<int>(in.size()); }
int Stream::peek() { return in.empty() ? -1 : in.front(); }
int Stream::read() { if (in.empty()) return -1; const char c = in.front(); in.pop_front(); return c; }

static std::string say(const std::string &line, std::vector<Event> later = {}, Stream &port = Serial) {
  for (Chip &c : chips) { c.steps = 0; c.load = 0.1; c.flags = 0; }
  events = later;
  for (Event &e : events) e.at += now();
  port.text.clear();
  for (char c : line) port.in.push_back(c);
  for (int i = 0; i < 3; ++i) loop();
  return port.text;
}
static bool has(const std::string &s, const char *w) { return s.find(w) != std::string::npos; }
static int times(const std::string &s, const std::string &w) { int n = 0; for (size_t i = 0; (i = s.find(w, i)) != std::string::npos; ++i) ++n; return n; }

int main() {
  std::thread second([] {
    core = 1;
    try {
      { std::unique_lock<std::mutex> l(m); cv.wait(l, [] { return turn == 1 || over; }); }
      for (;;) { loop1(); pass(5); }
    } catch (int) {}
  });
  setup();
  CHECK(!chips[0].on && !chips[1].on);
  CHECK(has(say("turn x 2000 1\n"), "Refused") && chips[0].steps == 0);

  wire = Wire::Dead;
  CHECK(times(say("read\n"), "BAD") == 4 && has(say("heat y 1\n"), "Refused"));
  wire = Wire::OnlyIfHeld;
  { const std::string s = say("read\n"); CHECK(times(s, "GOOD") == 2 && times(s, "BAD") == 2 && axes[0].hold == 16 && axes[1].answers); }
  for (Wire w : {Wire::High, Wire::Late, Wire::Low}) {
    wire = w;
    const std::string s = say("read\n");
    CHECK(times(s, "GOOD") == 4 && times(s, "200 of 200") == 4);
    if (w == Wire::Low) std::printf("%s", s.c_str());
  }
  say("status\n");
  for (Chip &c : chips) { CHECK(c.reg[0x00] == kGeneral && c.reg[0x6C] == kChopper); }
  CHECK((chips[0].reg[0x10] >> 8 & 31) == 17 && (chips[1].reg[0x10] >> 8 & 31) == 23);  // 1.00 and 1.33 A

  // moves: all steps, one motor, the right way, off afterwards. Also with the line end of Windows, and from the other port
  say("turn x 2000 1\n");
  CHECK(chips[0].steps == 2000 && chips[1].steps == 0 && chips[0].forward && !chips[0].on);
  say("turn y -2000 1\r\n");
  CHECK(chips[1].steps == 2000 && chips[0].steps == 0 && !chips[1].forward && !chips[1].on);
  CHECK(has(say("turn x 6000 2\n", {}, Serial2), "done") && chips[0].steps == 12000);
  for (const char *no : {"turn x 7000 1\n", "turn x 100 1\n", "turn x 2000 100\n", "turn x\n", "turn z 2000 1\n", "heat x 99\n", "stall x 3000 0\n", "current x 2000\n", "hello\n"})
    CHECK(has(say(no), "?") && chips[0].steps + chips[1].steps == 0 && !chips[0].on);
  CHECK(has(say("current y 800\n"), "y: 7") && has(say("current y 1200\n"), "y: 1"));

  // a key stops with the ramp, and is not taken for an order
  { const std::string s = say("turn x 3000 20\n", {{2e6, "stop\n", -1, 0, 0}}); CHECK(chips[0].steps > 3000 && chips[0].steps < 8000 && !chips[0].on && !has(s, "?")); }

  { const std::string s = say("sweep x\n"); std::printf("%s", s.c_str()); CHECK(times(s, "\n") == 7 && !has(s, "no value") && !has(s, "stopped")); }
  { const std::string s = say("sg y 3000 4\n", {{2e6, "", 1, 0.6, 0}}); CHECK(times(s, "% of free") > 8 && has(s, "100 % of free") && has(s, " 44 % of free")); }

  // the brake: seen at once, and never seen without a brake
  { const std::string s = say("stall x 3000 60\n", {{4e6, "", 0, 0.95, 0}}); std::printf("%s", s.c_str()); CHECK(has(s, "SEEN after") && chips[0].steps > 9000 && chips[0].steps < 11500 && !chips[0].on); }
  CHECK(has(say("stall x 3000 60\n", {{4e6, "s", -1, 0, 0}}), "Not seen"));
  CHECK(chips[0].reg[0x40] == 60);
  say("turn x 3000 2\n", {{1e6, "", 0, 0.99, 0}});  // an ordinary move does not look at it
  CHECK(chips[0].steps == 6000 && chips[0].reg[0x14] == 0);

  { const std::string s = say("heat y 2\n"); CHECK(times(s, "below 120 C") >= 12 && !has(s, "WARM")); }
  { const std::string s = say("heat y 2\n", {{25e6, "", 1, 0.1, 0x101}}); CHECK(has(s, "TOO WARM") && !chips[1].on && chips[1].steps < 80000); }

  CHECK(!bothOn);
  CHECK(!badFrame);
  CHECK(longest < 2e6);  // the watchdog waits 4 s
  std::printf("%d checks on the simulated board, %d failed. Longest time without the watchdog: %.2f s\n", count, bad, longest / 1e6);
  { std::lock_guard<std::mutex> l(m); over = true; }
  cv.notify_all();
  second.join();
  return bad != 0;
}
