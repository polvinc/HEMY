// HEMY Polar Base, firmware for the board FYSETC ERB V2.0 (RP2040, two TMC2209).
//
// NEVER RUN ON A REAL BOARD YET: compiled and simulated only.
// It speaks the OAPA protocol, so that KStars (driver OAPA of INDI) and N.I.N.A. (Three Point Polar Alignment) can drive the
// base, and adds the orders $BASE... of this base. Parts of it come from the OAPA firmware 1.3.7 by Michele Bergo:
// https://github.com/michelebergo/oapa-firmware (MIT, see LICENSE-OAPA).
//
// Two ports with the same orders and the same rights: USB, and the line of the mount on GPIO 4 and 5. The base never speaks
// without a question, and answers on the port that has asked.
// First core: loop(), everything but the steps. Second core: the steps, in an interrupt of a timer.
#include <Arduino.h>
#include <hardware/gpio.h>

#include <string>

#include "events.h"
#include "hemy/base_service.h"
#include "hemy/erb_board.h"
#include "loop_service.h"
#include "protocol.h"
#include "steps.h"

bool core1_separate_stack = true;

constexpr size_t kLineMax = 160;      // noise on the line must not fill the memory
constexpr size_t kOutMax = 4096;      // more than this waits to be sent: nobody reads
constexpr uint32_t kTickMs = 50, kWatchdogMs = 4000;

struct Port {
  Stream &io;
  bool wire;                          // the line of the mount: noise is possible there
  uint32_t pauseMs;                   // half a line that is older than this is forgotten
  std::string in, out;
  size_t sent = 0;
  uint32_t lastMs = 0;
};
Port ports[hemy::kPorts] = {{Serial, false, 60000, "", ""}, {Serial2, true, 1000, "", ""}};  // USB: a person types slowly

// Never waits: a program that does not read, or a slow line, must not hold up the rest.
void send(Port &p) {
  while (p.sent < p.out.size()) {
    const int room = p.io.availableForWrite();
    if (room <= 0) break;
    const size_t n = std::min(static_cast<size_t>(room), p.out.size() - p.sent);
    p.io.write(reinterpret_cast<const uint8_t *>(p.out.data()) + p.sent, n);
    p.sent += n;
  }
  if (p.sent == p.out.size() || p.out.size() > kOutMax) { p.out.clear(); p.sent = 0; }
}

void receive(int number) {
  Port &p = ports[number];
  const uint32_t now = millis();
  if (!p.in.empty() && now - p.lastMs > p.pauseMs) p.in.clear();
  for (int budget = 256; budget > 0 && p.io.available() > 0; --budget) {
    const char c = static_cast<char>(p.io.read());
    if (p.wire && (c == hemy::kMountStands || c == hemy::kMountMoves)) { base::mountSign(c == hemy::kMountMoves, now); continue; }
    const bool end = c == '\n' || c == '\r';
    // A mount that starts or is switched off pulls the line down: this reads as zeros, or as nonsense. It is no computer.
    if (p.wire && (end ? p.in.empty() : (c < ' ' || c > '~'))) continue;
    p.lastMs = now;
    base::hostHeard(number, now);
    if (!end) {
      if (p.in.size() < kLineMax) p.in += c;
      continue;
    }
    if (p.in.empty()) continue;
    const std::string line = p.in;
    p.in.clear();
    p.out += protocol::answer(line, number) + "\r\n";
  }
}

void align(uint32_t now) {
  static uint32_t lastMs = 0;
  if (now - lastMs < kTickMs) return;
  lastMs = now;
  const char *order = loopservice::tick(now, base::azimuth.currentPosition(), base::altitude.currentPosition(), base::azimuth.isRunning(), base::altitude.isRunning());
  if (order == nullptr) return;
  if (const char *why = protocol::carryOut(order)) loopservice::motionRefused(why);  // soft limit or unknown position
  else if (const uint32_t silence = loopservice::pcSilenceMs()) base::hostAskedMove(loopservice::feederPort(), silence);
}

void setup() {
  base::motorsOff();                  // first of all: no current in the motors
  gpio_init(board::kLed);
  gpio_set_dir(board::kLed, GPIO_OUT);
  Serial.ignoreFlowControl(true);     // some programs open the port without the signal DTR: they get their answers, too
  Serial.begin(115200);
  Serial2.setTX(board::kLinkTx);
  Serial2.setRX(board::kLinkRx);
  Serial2.setFIFOSize(256);
  Serial2.begin(115200);
  gpio_pull_up(board::kLinkRx);       // nothing plugged in there: a quiet line
  events::add("boot", "firmware " FW_VERSION);
  base::begin();
  rp2040.wdt_begin(kWatchdogMs);      // loop() hangs: the board restarts with the motors off. The steps have stopped long before, see steps.h
}

void loop() {
  steps::alive();
  if (!steps::stuck()) rp2040.wdt_reset();
  const uint32_t now = millis();
  base::service(now);
  align(now);
  for (int i = 0; i < hemy::kPorts; ++i) {
    receive(i);
    send(ports[i]);
  }
  base::watchMount(millis());         // after the reading: a slow pass of this loop is no silence
  gpio_put(board::kLed, !base::motorsPowered() && (now / 1000 & 1));  // the light blinks slowly, and stays on while a motor has current
}

void setup1() { steps::beginTimer(); }
void loop1() { __wfi(); }             // this core only makes the steps
