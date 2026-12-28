// HEMY - bench test of the FYSETC ERB V2.0 board: is it good for the Polar Base Light?
//
// NEVER RUN ON A REAL BOARD YET. Motors on the table, not on the base: this program knows no limits of travel.
// It answers four questions: can both drivers be read, does the board start on a low battery, does StallGuard4 see a brake
// on the shaft, and how warm do the drivers get. The console is on the USB port and on GPIO 4 and 5: the second one is
// the link of HEMY v2.1, which reaches the board through the saddle.
//
// Pins read in the maker's schematic ERB V2.0. X = azimuth = GEAR MOTOR, Y = altitude = SELECTOR MOTOR.
#include <Arduino.h>
#include <hardware/gpio.h>
#include <hardware/structs/timer.h>
#include <initializer_list>

#include "bench.h"

using namespace bench;

struct Axis {
  char name;
  const char *socket;
  uint8_t enable, dir, step, wire, diag;
  int mA;
  bool answers;
  int hold;  // bits during which we keep the wire high after a question
};
Axis axes[2] = {{'x', "GEAR MOTOR, azimuth", 8, 9, 10, 11, 13, 1000, false, 16},
                {'y', "SELECTOR MOTOR, altitude", 14, 15, 16, 17, 19, 1200, false, 16}};
constexpr uint8_t kLed = 20, kLinkTx = 4, kLinkRx = 5;  // the LED lights when its pin is low
constexpr int kMaxmA = 1350;                            // the most that the firmware of the base accepts
constexpr float kAccel = 4000, kMaxSpeed = 6000;
constexpr uint32_t kChopper = 0x14008053;  // 16 microsteps, interpolation to 256, blank time 24 clocks, TOFF 3
constexpr uint32_t kGeneral = 0x1C0;       // quiet mode (StallGuard4 needs it), set by this wire, current not from the VREF pin

Stream *out = &Serial;  // where the last order came from

// ---- second core: the steps, and nothing else ------------------------------------------------
bool core1_separate_stack = true;
struct Job {
  volatile bool run = false, slow = false, stalled = false, steady = false;
  volatile long steps = 0;
  volatile float speed = 0;
  volatile int stepPin = 0, diagPin = -1;  // diagPin -1: do not look at DIAG
  volatile long done = 0;
} job;

void setup1() {}
void __not_in_flash_func(loop1)() {
  if (!job.run) return;
  Ramp ramp;
  ramp.begin(job.steps, job.speed, kAccel);
  float due = timer_hw->timerawl & 0xFFFFF;  // a small number keeps the fractions of a microsecond
  uint32_t zero = timer_hw->timerawl - static_cast<uint32_t>(due), steadySince = 0;
  const uint32_t bit = 1u << job.stepPin;
  bool slowing = false, wasTop = false;
  for (float wait; (wait = ramp.next()) > 0;) {
    due += wait;
    if (due > 1e6f) { due -= 1e6f; zero += 1000000; }
    const uint32_t when = zero + static_cast<uint32_t>(due);
    while (static_cast<int32_t>(timer_hw->timerawl - when) < 0) {}
    gpio_set_mask(bit);
    busy_wait_us_32(2);
    gpio_clr_mask(bit);
    job.done = ramp.done();
    if (ramp.atTop() && !wasTop) { wasTop = true; steadySince = when; }
    // the first values after the ramp are not good: 0.15 s later
    job.steady = wasTop && ramp.atTop() && when - steadySince > 150000;
    if (job.diagPin >= 0 && job.steady && gpio_get(job.diagPin)) { job.stalled = true; break; }  // at once, without a ramp
    if (job.slow && !slowing) { slowing = true; ramp.slowDown(); }
  }
  job.steady = false;
  job.run = false;
}

// ---- wire to the drivers ---------------------------------------------------------------------
uint8_t picture[kSamples];

void __not_in_flash_func(sendBytes)(uint8_t pin, const uint8_t *data, size_t n) {
  uint32_t t = timer_hw->timerawl + 2;
  auto put = [&](bool level) {
    while (static_cast<int32_t>(timer_hw->timerawl - t) < 0) {}
    gpio_put(pin, level);
    t += kBitUs;
  };
  for (size_t i = 0; i < n; ++i) {
    put(false);
    for (int b = 0; b < 8; ++b) put(data[i] >> b & 1);
    put(true);
  }
  while (static_cast<int32_t>(timer_hw->timerawl - t) < 0) {}
}

void __not_in_flash_func(exchange)(uint8_t pin, const uint8_t *question, uint32_t hold) {
  noInterrupts();  // 1.5 ms, on this core only: the steps go on
  sendBytes(pin, question, 4);
  busy_wait_us_32(hold * kBitUs);
  gpio_set_dir(pin, GPIO_IN);
  uint32_t t = timer_hw->timerawl + 1;
  for (size_t i = 0; i < kSamples; ++i, ++t) {
    while (static_cast<int32_t>(timer_hw->timerawl - t) < 0) {}
    picture[i] = gpio_get(pin);
  }
  gpio_put(pin, true);
  gpio_set_dir(pin, GPIO_OUT);
  interrupts();
}

void writeReg(const Axis &a, uint8_t reg, uint32_t value) {
  uint8_t frame[8];
  hemy::tmcWriteRequest(0, reg, value, frame);
  noInterrupts();
  sendBytes(a.wire, frame, 8);
  interrupts();
  delayMicroseconds(100);
}

Answer readReg(const Axis &a, uint8_t reg) {
  uint8_t question[4];
  hemy::tmcReadRequest(0, reg, question);
  exchange(a.wire, question, a.hold);
  delayMicroseconds(100);
  return findAnswer(picture, kSamples, reg);
}

void configure(Axis &a) {
  const int cs = currentScale(a.mA);
  writeReg(a, 0x03, 2 << 8);        // NODECONF: 24 bits before an answer
  writeReg(a, 0x00, kGeneral);
  writeReg(a, 0x10, 5u << 16 | static_cast<uint32_t>(cs) << 8 | static_cast<uint32_t>(cs / 2));
  writeReg(a, 0x11, 20);
  writeReg(a, 0x13, 0);             // quiet mode at every speed
  writeReg(a, 0x14, 0);             // StallGuard output off: only for the test "stall"
  writeReg(a, 0x40, 0);
  writeReg(a, 0x42, 0);             // no CoolStep
  writeReg(a, 0x6C, kChopper);
}

// ---- helpers -----------------------------------------------------------------------------------
void enable(const Axis &a, bool on) { digitalWrite(a.enable, on ? LOW : HIGH); }
void motorsOff() { for (Axis &a : axes) enable(a, false); }
bool keyPressed() { return Serial.available() > 0 || Serial2.available() > 0; }

// Starts a move of the motor alone. The other one is always off: the fuse is 3 A.
void start(Axis &a, float speed, float seconds, bool forward, int diagPin = -1) {
  motorsOff();
  configure(a);
  digitalWrite(a.dir, forward);
  enable(a, true);
  delay(200);                       // the driver measures the motor at rest
  for (Stream *s : {static_cast<Stream *>(&Serial), static_cast<Stream *>(&Serial2)})
    while (s->peek() == '\n' || s->peek() == '\r') s->read();  // the end of the order itself is not a key
  job.steps = static_cast<long>(speed * seconds);
  job.speed = speed;
  job.stepPin = a.step;
  job.diagPin = diagPin;
  job.slow = false;
  job.stalled = false;
  job.done = 0;
  __dmb();
  job.run = true;
}
// false: somebody sent something, and the motor stops. While it turns, the watchdog is fed here.
bool turning() {
  rp2040.wdt_reset();
  if (keyPressed()) job.slow = true;
  return job.run;
}
void finish(Axis &a) {
  while (turning()) delay(1);
  enable(a, false);
  if (job.slow) while (Serial.read() >= 0 || Serial2.read() >= 0) {}  // the key that stopped it is no order
}

void printFlags(const Axis &a) {
  const Answer s = readReg(a, hemy::kRegDrvStatus), g = readReg(a, hemy::kRegGstat);
  if (!s.found || !g.found) { out->print("no answer"); return; }
  const uint32_t v = s.value;
  out->printf("%s, current step %lu of 31", v & 1u << 11 ? "ABOVE 157 C" : v & 1u << 10 ? "above 150 C" : v & 1u << 9 ? "above 143 C"
              : v & 1u << 8 ? "above 120 C" : "below 120 C", static_cast<unsigned long>(v >> 16 & 31));
  if (v & 0x3E) out->print(", DRIVER HAS SWITCHED OFF (heat or short circuit)");
  if (v & 0xC0 && !(v & 1u << 31)) out->print(", a coil may be open");
  if (g.value & 1) out->print(", has lost its 12 V since the last start");
  if (g.value & 4) out->print(", 12 V TOO LOW");
}

// ---- the tests ---------------------------------------------------------------------------------
// The 20 k resistor pulls the wire down while we wait. So both ways are tried: let it go at once, or keep it high for 16 of
// the 24 bits that the driver waits. The program then uses the way that works.
void testRead(Axis &a, int times) {
  a.answers = false;
  for (int hold : {0, 16}) {
    a.hold = hold;
    int good = 0, version = 0, high = 0, waits = 0;
    Stats start;
    const Answer before = readReg(a, 0x02);
    for (int i = 0; i < times; ++i) {
      rp2040.wdt_reset();
      const Answer r = readReg(a, hemy::kRegIoin);
      if (r.found) { ++good; version = r.value >> 24; start.add(r.start); }
      if (r.idleHigh >= 0) { high += r.idleHigh; ++waits; }
    }
    writeReg(a, 0x11, 20);
    const Answer after = readReg(a, 0x02);
    const bool written = before.found && after.found && static_cast<uint8_t>(after.value - before.value) == 1;
    const bool pass = good == times && version == 0x21 && written;
    a.answers = a.answers || pass;
    out->printf("%c  %-24s wire kept high %2d bits: %d of %d answers, chip 0x%02X, order counted: %s, wire high %d %% of the wait, "
                "answer after %d us  -> %s\n", a.name, a.socket, hold, good, times, version, written ? "yes" : "NO",
                waits ? high / waits : -1, start.mean(), pass ? "GOOD" : "BAD");
    if (!pass && hold == 16 && a.answers) a.hold = 0;
  }
}

void status() {
  out->printf("HEMY bench test of the ERB V2.0, compiled " __DATE__ ". Running for %lu s, chip %.0f C\n", static_cast<unsigned long>(millis() / 1000), analogReadTemp());
  for (Axis &a : axes) {
    out->printf("%c  %s, %d mA: ", a.name, a.socket, milliamps(currentScale(a.mA)));
    printFlags(a);
    out->println();
  }
}

bool measure(Axis &a, Stats &s, uint32_t ms) {  // false: the motor has stopped
  for (uint32_t t0 = millis(); millis() - t0 < ms;) {
    if (!turning()) return false;
    if (!job.steady) { t0 = millis(); continue; }
    const Answer r = readReg(a, 0x41);
    if (r.found) s.add(r.value & 0x3FF);
    delay(8);
  }
  return true;
}

void sweep(Axis &a) {
  out->println("steps/s   rpm  signal V  SG lowest  mean  highest     (signal: calculated, should be above 0.05)");
  for (float v : {1000.f, 1320.f, 2000.f, 3000.f, 4500.f, 6000.f}) {
    Stats s;
    start(a, v, 60, true);
    const bool done = measure(a, s, 1000);
    job.slow = true;
    finish(a);
    if (s.count) out->printf("%7.0f %5.0f %9.3f %10d %5d %8d\n", v, v * 60 / kStepsPerTurn, signalVolts(v), s.low, s.mean(), s.high);
    else out->printf("%7.0f   no value\n", v);
    if (!done) { out->println("stopped"); return; }
  }
}

void stream(Axis &a, float speed, int seconds) {
  out->println("Let it turn free for some seconds, then brake the pulley with a folded cloth, more and more. Any key stops.");
  start(a, speed, seconds, true);
  int free = -1;
  for (Stats s; measure(a, s, 250); s = Stats()) {
    if (free < 0) free = s.mean();
    out->printf("SG %3d  (%3d to %3d)  %3d %% of free  ", s.mean(), s.low, s.high, free > 0 ? 100 * s.mean() / free : 0);
    for (int i = 0; i < s.mean() / 10; ++i) out->print('#');
    out->println();
  }
  finish(a);
  out->println("Threshold to try with \"stall\": half of the lowest mean before the motor slipped.");
}

void stall(Axis &a, float speed, int threshold) {
  start(a, speed, 60, true, a.diag);
  writeReg(a, 0x40, threshold);
  writeReg(a, 0x14, tstep(speed * 0.8f));  // the output works from 80 % of the speed on
  out->println("Turning. Brake it: it must stop by itself. Any key stops.");
  finish(a);
  const Answer g = readReg(a, hemy::kRegGstat);
  if (!job.stalled) out->println("Not seen: end of the time, or a key.");
  else if (g.found && g.value & 2) out->println("Stopped by a FAULT of the driver, not by the brake: see status.");
  else out->printf("SEEN after %.2f turns of the motor.\n", static_cast<float>(job.done) / kStepsPerTurn);
}

void heat(Axis &a, int minutes) {
  out->println("The motor turns without a pause: harder than on the base. Any key stops.");
  start(a, 2000, minutes * 60, true);
  uint32_t t0 = millis(), last = t0 - 10000;
  while (turning()) {
    if (millis() - last < 10000) { delay(5); continue; }
    last = millis();
    out->printf("%4lu s  processor %.0f C  driver ", static_cast<unsigned long>((last - t0) / 1000), analogReadTemp());
    printFlags(a);
    out->println();
    const Answer r = readReg(a, hemy::kRegDrvStatus);
    if (r.found && r.value & 0x3F) { out->println("TOO WARM: stopped."); job.slow = true; }
  }
  finish(a);
}

void help() {
  out->print("read                 both drivers, 200 questions each\n"
             "status               heat, faults, 12 V\n"
             "current x 1000       effective mA, 1350 at most\n"
             "turn x 2000 3        steps per second, seconds (- turns back)\n"
             "sweep x              StallGuard value at six speeds, motor free\n"
             "sg x 3000 30         StallGuard value while you brake\n"
             "stall x 3000 50      stops when the value falls below 2 x 50\n"
             "heat x 10            minutes\n"
             "x = GEAR MOTOR (azimuth), y = SELECTOR MOTOR (altitude). Any key stops a motor.\n");
}

void command(const char *line) {
  char word[12] = "", who = 0;
  char first[12] = "", second[12] = "";
  const int n = sscanf(line, "%11s %c %11s %11s", word, &who, first, second);
  if (n < 1) return;
  const float p = strtof(first, nullptr), q = strtof(second, nullptr);
  const String w(word);
  if (w == "help") return help();
  if (w == "read") { for (Axis &a : axes) { configure(a); testRead(a, 200); } return; }
  if (w == "status") return status();
  Axis *a = who == 'x' ? &axes[0] : who == 'y' ? &axes[1] : nullptr;
  if (a == nullptr) { out->println("? Type help"); return; }
  if (w == "current" && n == 3 && p >= 200 && p <= kMaxmA) {
    a->mA = static_cast<int>(p);
    out->printf("%c: %d mA\n", a->name, milliamps(currentScale(a->mA)));
    return;
  }
  // without answers the current of the driver is not known: nothing turns
  if (!a->answers) { out->printf("Refused: %c has not passed \"read\". Is the 12 V on?\n", a->name); return; }
  const bool speed = fabsf(p) >= Ramp::kStart && fabsf(p) <= kMaxSpeed;
  if (w == "turn" && n == 4 && speed && q > 0 && q <= 60) { start(*a, fabsf(p), q, p > 0); finish(*a); out->println("done"); }
  else if (w == "sweep" && n == 2) sweep(*a);
  else if (w == "sg" && n == 4 && p > 0 && speed && q > 0 && q <= 120) stream(*a, p, static_cast<int>(q));
  else if (w == "stall" && n == 4 && p > 0 && speed && q >= 1 && q <= 255) stall(*a, p, static_cast<int>(q));
  else if (w == "heat" && n == 3 && p >= 1 && p <= 30) heat(*a, static_cast<int>(p));
  else out->println("? Type help");
}

// One buffer for each port, so that two consoles never mix
struct Port { Stream *s; char line[64]; size_t n; } ports[2] = {{&Serial, "", 0}, {&Serial2, "", 0}};

void setup() {
  for (Axis &a : axes) {            // first of all: no current in the motors
    gpio_init(a.enable); gpio_put(a.enable, true); gpio_set_dir(a.enable, GPIO_OUT);
  }
  for (Axis &a : axes) {
    pinMode(a.step, OUTPUT); pinMode(a.dir, OUTPUT);
    pinMode(a.diag, INPUT_PULLDOWN);
    gpio_init(a.wire); gpio_disable_pulls(a.wire); gpio_put(a.wire, true); gpio_set_dir(a.wire, GPIO_OUT);
  }
  pinMode(kLed, OUTPUT);
  Serial.begin(115200);
  Serial2.setTX(kLinkTx);
  Serial2.setRX(kLinkRx);
  Serial2.begin(115200);
  gpio_pull_up(kLinkRx);            // nothing plugged in there: a quiet line
  delay(50);
  for (Axis &a : axes) { configure(a); writeReg(a, hemy::kRegGstat, 7); }  // forget the faults of the start
  rp2040.wdt_begin(4000);           // if this program hangs, the board restarts with the motors off
  Serial2.println("HEMY bench test of the ERB V2.0. Type help");
}

void loop() {
  rp2040.wdt_reset();
  digitalWrite(kLed, millis() / 500 & 1);
  for (Port &p : ports) {
    while (p.s->available()) {
      const char c = p.s->read();
      if (c != '\n' && c != '\r') { if (c >= ' ' && p.n < sizeof p.line - 1) p.line[p.n++] = c; continue; }
      p.line[p.n] = 0;
      p.n = 0;
      out = p.s;
      command(p.line);
    }
  }
}
