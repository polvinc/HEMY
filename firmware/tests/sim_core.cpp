// Host simulator core for the HEMY OnStepX firmware: virtual clock, timers, pins, serial ports over TCP or pty, FRAM, GPS, axes.
// One thread. Interrupts (step timers, sidereal clock, PPS) run, in order and at their exact virtual time, whenever the
// firmware reads the clock with interrupts enabled. So there are no data races and the step counts are exact.
#include <Arduino.h>
#include <Wire.h>
#include <SPI.h>
#include <TMCStepper.h>
#include <FlexSerial.h>
#include <arpa/inet.h>
#include <errno.h>
#include <fcntl.h>
#include <netinet/tcp.h>
#include <signal.h>
#include <sys/socket.h>
#include <termios.h>
#include <unistd.h>
#include <deque>

typedef unsigned long long u64;
static const u64 TPS = 24000000ULL;            // ticks per virtual second (Teensy 4 PIT clock)

// ---- options ------------------------------------------------------------------------------------------------------------
static struct {
  #ifdef SIM_ERB
    int tcp[10] = {9999, 9998, 0, 0, 0, 0, 0, 0, 0, 0};   // the Wi-Fi module is on Serial1, there is no remote
  #else
    int tcp[10] = {9999, 0, 0, 0, 9998, 0, 0, 0, 0, 0};
  #endif
  // index = Serial number: 0 USB, 1 remote, 2 GPS, 4 Wi-Fi module, 7 Polar Base, 9 second USB port
  const char *pty[10] = {};
  int ctl = 9990; double speed = 1; bool realBoot = false, baud = false, homeSensors = false, gps = false, i2cTime = true;
  double lat = 0, lon = 0, elev = 0; bool gpsFix = true; int gpsBuffer = 0; int faultFrom = -1, faultTo = -1, faultCount = 0; const char *nv = nullptr, *log = nullptr; double utc = 0;
} opt;
static char **g_argv;
static FILE *logf_ = nullptr;

// ---- virtual clock ------------------------------------------------------------------------------------------------------
static u64 simNow = 0, baseSim = 0, baseHost = 0; static double speedNow = 1; static bool irqOn = true, inIsr = false;
static unsigned slips = 0; static double slipSec = 0;
static u64 hostNs() { return clock_gettime_nsec_np(CLOCK_UPTIME_RAW); }
static u64 clockTarget() { if (!baseHost) baseHost = hostNs(); return baseSim + (u64)((double)(hostNs() - baseHost)*speedNow*0.024); }
static void setSpeed(double s) { baseSim = simNow; baseHost = hostNs(); speedNow = s; }

struct Timer { bool on = false; u64 next = 0; uint32_t ldval = 0; void (*fn)() = nullptr; };
static Timer timers[4];
static u64 ppsNext = 0; static void (*pinIsr[64])(); static int pinIsrMode[64];

static uint8_t pinVal[64], pinDir[64]; static int pinForce[64];
static bool sensorsSwapped = false;   // control command sensors: the plugs of the two home sensors are exchanged
struct Axis { int step, dir, en, cs; double fullTurnSteps; double pos = 0; long long steps = 0; long long lost = 0; };
// pins of Config.h: step, direction, enable (LOW = on), SPI chip select. pos is in tracking microsteps (1/64 step), + = DIR low
#ifdef SIM_ERB
static Axis ax[2] = {{10, 9, 8, 100, 0}, {16, 15, 14, 101, 0}};   // board FYSETC ERB V2.0: src/HemyErb.h
static const int WIFI = 1, LINK_RX = 5, LINK_TX = 4, HOME_RA = 24, HOME_DEC = 25, HOME_RA_LINK = 24, HOME_DEC_LINK = 25;
#define FRAM_BUS Wire       // the simulator keeps the processor file of the Teensy, with its bus. On the board it is Wire1: seen in erb_board
#else
static Axis ax[2] = {{22, 25, 24, 10, 0}, {40, 41, 42, 43, 0}};
static const int WIFI = 4, LINK_RX = 2, LINK_TX = 33, HOME_RA = 2, HOME_DEC = 33, HOME_RA_LINK = 30, HOME_DEC_LINK = 31;
#define FRAM_BUS Wire
#endif
#ifndef SIM_STEPS_PER_DEGREE
#define SIM_STEPS_PER_DEGREE 24888.889
#endif
#ifndef SIM_TRACK_MICROSTEPS
#define SIM_TRACK_MICROSTEPS 64
#endif
static double axDeg(int i) { return ax[i].pos/SIM_STEPS_PER_DEGREE; }

static void runIsr(void (*fn)()) { if (!fn) return; inIsr = true; fn(); inIsr = false; }
static bool sleeping = false; static unsigned long loops = 0;
static void service() {
  if (!irqOn || inIsr) return;
  u64 target = clockTarget();
  // Fast mode: one look at the clock advances it by 5 us at most. When the Mac is busy, the virtual time slows down with the firmware
  // instead of running away from it: the main loop is never later than on a real Teensy, and the tests do not depend on the load
  if (speedNow > 4 && !sleeping && target > simNow + 120) { baseSim = target = simNow + 120; baseHost = hostNs(); }
  if (target > simNow && target - simNow > (u64)(0.5*TPS*(speedNow > 1 ? speedNow : 1))) {   // the Mac was too slow or asleep: do not replay a long gap
    slips++; slipSec += (double)(target - simNow)/TPS; setSpeed(speedNow); return;
  }
  for (;;) {
    int best = -1; u64 t = target;
    for (int i = 0; i < 4; i++) if (timers[i].on && timers[i].next <= t) { t = timers[i].next; best = i; }
    if (opt.gps && ppsNext <= t) {                        // the module gives its pulse per second only with a fix
      if (ppsNext > simNow) simNow = ppsNext;
      ppsNext += TPS; if (opt.gpsFix) runIsr(pinIsr[5]); continue;
    }
    if (best < 0) break;
    if (t > simNow) simNow = t;
    timers[best].next = t + timers[best].ldval + 1;       // the counter reloads first, then the interrupt runs
    runIsr(timers[best].fn);
  }
  if (target > simNow) simNow = target;
}
static u64 now() { if (inIsr) return simNow; if (irqOn) { service(); return simNow; } u64 t = clockTarget(); return t > simNow ? t : simNow; }
uint32_t millis() { return (uint32_t)(now()/24000ULL); }
uint32_t micros() { return (uint32_t)(now()/24ULL); }
static void pollIo();
static void waitTicks(u64 n) { u64 end = now() + n; sleeping = true; while (now() < end) { u64 left = end - simNow; double us = left/24.0/speedNow; if (us > 100) { pollIo(); usleep(us > 1000 ? 1000 : (useconds_t)us); } } sleeping = false; }
void delay(uint32_t ms) { waitTicks((u64)ms*24000ULL); }
void delayMicroseconds(uint32_t us) { if (inIsr) return; waitTicks((u64)us*24ULL); }
void yield() {}
void sim_irq(bool on) { if (inIsr) return; irqOn = on; if (on) service(); }
bool IntervalTimer::beginCycles(callback_t f, uint32_t c) {
  if (c < 17) return false;
  if (ch < 0) for (int i = 0; i < 4; i++) if (!timers[i].on) { ch = i; break; }
  if (ch < 0) return false;
  timers[ch].fn = f; timers[ch].ldval = c; timers[ch].next = now() + c + 1; timers[ch].on = true; return true;
}
void IntervalTimer::updateCycles(uint32_t c) { if (ch >= 0) timers[ch].ldval = c; }
void IntervalTimer::end() { if (ch >= 0) timers[ch].on = false; ch = -1; }

// ---- pins and axes ------------------------------------------------------------------------------------------------------
static SimTmc tmc[2];
#ifdef SIM_ERB
#include "sim_tmc2209.h"
#endif
SimTmc *simTmc(int cs) { int i = cs == ax[1].cs; tmc[i].cs = cs; return &tmc[i]; }
void pinMode(uint8_t p, uint8_t m) { if (p < 64) { pinDir[p] = m; if (m == INPUT_PULLUP) pinVal[p] = 1; else if (m == INPUT_PULLDOWN) pinVal[p] = 0; } }
void digitalWrite(uint8_t p, uint8_t v) {
  if (p >= 64) return;
  v = v != 0;
  #ifdef SIM_ERB
    brakeWatch(p, v); if (v && !pinVal[p]) for (int i = 0; i < 2; i++) if (p == ax[i].step) { drvStep(i); if (i == 0 && !pinVal[BRAKE_PIN]) dragged++; }
  #endif
  if (v && !pinVal[p]) for (int i = 0; i < 2; i++) if (p == ax[i].step) {   // the TMC5160 steps on the rising edge
    if (pinVal[ax[i].en]) ax[i].lost++;
    else { ax[i].pos += (pinVal[ax[i].dir] ? -1.0 : 1.0)*SIM_TRACK_MICROSTEPS/tmc[i].microsteps; ax[i].steps++; }
  }
  pinVal[p] = v;
}
int digitalRead(uint8_t p) {
  if (p >= 64) return 0;
  if (pinForce[p]) return pinForce[p] - 1;
  const bool link = opt.tcp[7];    // the link of the Polar Base takes the pins 2 and 33: the sensors are then on 30 and 31
  if (opt.homeSensors) { const bool ra = axDeg(0) >= 0, dec = axDeg(1) < 0; if (p == (link ? HOME_RA_LINK : HOME_RA)) return sensorsSwapped ? dec : ra; if (p == (link ? HOME_DEC_LINK : HOME_DEC)) return sensorsSwapped ? ra : dec; }   // Homing kit: the polarity that Config.h expects, not a proof of the wiring
  #ifdef SIM_ERB
    for (int i = 0; i < 2; i++) if (p == DIAG_PIN[i]) return drv[i].error;
  #endif
  return pinVal[p];
}
int analogRead(uint8_t) { return 512; }
void analogWrite(uint8_t p, int v) { if (p < 64) pinVal[p] = v > 127; }
void analogReadResolution(unsigned int) {} void analogWriteResolution(unsigned int) {} void analogWriteFrequency(uint8_t, float) {}
void tone(uint8_t, unsigned int, uint32_t) {} void noTone(uint8_t) {}
float tempmonGetTemp() { return 45.0f; }
void randomSeed(uint32_t s) { srandom(s); }
int32_t random(int32_t m) { return m > 0 ? (int32_t)(::random() % m) : 0; }
int32_t random(int32_t a, int32_t b) { return a + random(b - a); }
void attachInterrupt(uint8_t p, void (*f)(), int m) { if (p < 64) { pinIsr[p] = f; pinIsrMode[p] = m; } }
void detachInterrupt(uint8_t p) { if (p < 64) pinIsr[p] = nullptr; }
char *dtostrf(float v, int w, unsigned int prec, char *b) { char f[20]; snprintf(f, sizeof f, "%%%d.%uf", w, prec); ::sprintf(b, f, v); return b; }
int sim_sprintf(char *out, const char *fmt, ...) {
  std::string f; for (const char *p = fmt; *p; p++) { f += *p; if (*p == '%') { p++; while (*p && strchr("0123456789.+-# *", *p)) f += *p++; if (*p == 'l' && p[1] != 'l' && strchr("dioxXu", p[1])) p++; if (!*p) break; f += *p; } }
  va_list a; va_start(a, fmt); int n = vsprintf(out, f.c_str(), a); va_end(a); return n;
}

// ---- FRAM ---------------------------------------------------------------------------------------------------------------
static bool i2cHung = false;                                                                 // control command i2c: each transfer fails after 17 ms, as on a Teensy when the bus is stuck
static double downFrom = -1, downTo = -1, downCost = 200; static long corrupt = 0;             // --i2c-down, --corrupt
static bool i2cDown() { double t = (double)simNow/24000.0; return downFrom >= 0 && t >= downFrom && t < downTo; }
static uint8_t fram[8192]; static bool framDirty = false; static long framWrites = 0;
TwoWire Wire, Wire1, Wire2; SPIClass SPI, SPI1;
static void i2cBusy(int bytes) { if (opt.i2cTime) delayMicroseconds(bytes*90); }          // 100 kHz bus
uint8_t TwoWire::endTransmission(bool) {
  if (i2cHung || i2cDown()) { delayMicroseconds(i2cHung ? 17000 : (uint32_t)downCost); n = 0; return 4; }
  i2cBusy(n + 1); if (this != &FRAM_BUS || addr != 0x50) return 2;
  if (n >= 2) { ptr = (tx[0] << 8 | tx[1]) & 8191; for (size_t i = 2; i < n; i++) { fram[ptr] = tx[i]; ptr = (ptr + 1) & 8191; framDirty = true; framWrites++; } }
  n = 0; return 0;
}
uint8_t TwoWire::requestFrom(uint8_t a, uint8_t c, bool) {
  ri = rn = 0; if (i2cHung || i2cDown()) { delayMicroseconds(i2cHung ? 17000 : (uint32_t)downCost); return 0; }
  i2cBusy(c + 1); if (this != &FRAM_BUS || a != 0x50) return 0;
  if (opt.faultCount && ptr >= opt.faultFrom && ptr <= opt.faultTo) { if (opt.faultCount > 0) opt.faultCount--; return 0; }   // --nv-fault: a glitch on the bus
  while (rn < c) { rx[rn++] = fram[ptr]; ptr = (ptr + 1) & 8191; } if (corrupt && rn) { corrupt--; rx[0] ^= 0x10; } return c;
}

// ---- serial ports -------------------------------------------------------------------------------------------------------
struct Byte { uint8_t c; u64 t; };
struct Port { size_t cap = 0; long lost = 0; std::deque<uint8_t> fifo; int lfd = -1, fd = -1; bool pty = false; std::deque<Byte> rx, tx; u64 rxT = 0, txT = 0; uint32_t baud = 9600; bool open = false; std::string li, lo; };
static Port ports[10];
SimSerial Serial(0), Serial1(1), Serial2(2), Serial3(3), Serial4(4), Serial5(5), Serial6(6), Serial7(7), Serial8(8), SerialUSB1(9);
static double vsec() { return (double)simNow/TPS; }
static void logLine(int id, char d, std::string &s) { if (logf_ && !s.empty()) { fprintf(logf_, "%10.4f S%d%c %s\n", vsec(), id, d, s.c_str()); fflush(logf_); } s.clear(); }
static bool paced(int id) { return opt.baud && id != 0; }                                  // USB has no baud rate
// The link of the Polar Base (HEMY_BASE_LINK). Its wires end on H1: pin 2 receives, pin 33 sends, always at the true speed.
static int linkRx = -1, linkTx = -1; static long linkWaits = 0;
// The second USB port, as in usb_serial2.c: what nobody reads fills four transfers, and comes out when a program opens the port later.
// A write waits 0.12 s when all four are full
static std::deque<std::string> held; static u64 heldAt = 0; static int usb2Dtr = -1; static bool usb2Stop = false;
static bool usb2Reads() { return ports[9].fd >= 0 && !usb2Stop; }
void SimSerial::setRX(uint8_t pin) { if (id == 7) linkRx = pin; }
bool SimSerial::dtr() { return id != 9 ? true : usb2Dtr >= 0 ? usb2Dtr : ports[9].fd >= 0; }
int SimSerial::availableForWrite() { return id != 9 ? 0 : usb2Reads() ? 6144 : held.size() > 3 ? 0 : 2048*(3 - (int)held.size()); }
void FlexSerial::begin(uint32_t b, uint16_t) { ports[7].baud = b; linkTx = txPin; }
int FlexSerial::availableForWrite() { u64 t = now(); int n = 63; for (auto &b : ports[7].tx) if (b.t > t) n--; return n < 0 ? 0 : n; }
size_t FlexSerial::write(uint8_t c) {
  Port &p = ports[7]; while (availableForWrite() == 0) { linkWaits++; delayMicroseconds(100); }
  u64 t = now(); if (p.txT < t) p.txT = t; p.txT += TPS*10/p.baud; if (linkTx == LINK_TX) p.tx.push_back({c, p.txT}); return 1;
}
void SimSerial::begin(uint32_t b, int, int, int) { ports[id].baud = b; ports[id].open = true; }
void SimSerial::end() { ports[id].open = false; }
// The GPS port has the receive buffer of the Teensy core: 64 bytes, more with addMemoryForRead(). What arrives when it is full is lost.
void SimSerial::addMemoryForRead(void *, size_t bytes) { ports[id].cap = 64 + bytes; }
static bool buffered(int id) { return id == 2 || id == 7; }
static void gpsArrive(Port &p) { u64 t = now(); size_t cap = &p == &ports[2] && opt.gpsBuffer ? opt.gpsBuffer : p.cap ? p.cap : 64; while (!p.rx.empty() && p.rx.front().t <= t) { if (p.fifo.size() < cap) p.fifo.push_back(p.rx.front().c); else p.lost++; p.rx.pop_front(); } }
int SimSerial::available() { Port &p = ports[id]; if (!p.open && id != 9) return 0; if (buffered(id)) { gpsArrive(p); return (int)p.fifo.size(); } if (!paced(id)) return (int)p.rx.size(); u64 t = now(); int n = 0; for (auto &b : p.rx) { if (b.t > t) break; n++; } return n; }
int SimSerial::read() { if (!available()) return -1; if (buffered(id)) { uint8_t c = ports[id].fifo.front(); ports[id].fifo.pop_front(); return c; } uint8_t c = ports[id].rx.front().c; ports[id].rx.pop_front(); return c; }
int SimSerial::peek() { return !available() ? -1 : buffered(id) ? ports[id].fifo.front() : ports[id].rx.front().c; }
size_t SimSerial::write(uint8_t c) {
  Port &p = ports[id]; u64 t = now();
  if (id == 9 && !usb2Reads()) {
    if (held.empty() || t > heldAt + 1800) { if (held.size() > 3) { linkWaits++; delay(120); return 0; } held.push_back(""); }   // 75 us without a write: the transfer leaves
    held.back() += (char)c; heldAt = t; return 1;
  }
  if (p.txT < t) p.txT = t; p.txT += TPS*10/p.baud; p.tx.push_back({c, paced(id) ? p.txT : 0}); return 1;
}
static void feed(int id, const uint8_t *b, size_t n) {
  Port &p = ports[id]; u64 t = simNow; if (p.rxT < t) p.rxT = t;
  if (id == 7 && (linkRx != LINK_RX || !p.open)) return;                // the wire ends on a pin that nobody reads
  for (size_t i = 0; i < n; i++) { p.rxT += TPS*10/p.baud; p.rx.push_back({b[i], p.rxT}); if (id == 2) continue; if (b[i] < 32) { char h[8]; snprintf(h, 8, "<%02X>", b[i]); p.li += h; } else p.li += (char)b[i]; if (b[i] == '#') { logLine(id, '<', p.lo); logLine(id, '>', p.li); } }
}
static int listenOn(int port) {
  int s = socket(AF_INET, SOCK_STREAM, 0), one = 1; setsockopt(s, SOL_SOCKET, SO_REUSEADDR, &one, sizeof one);
  sockaddr_in a{}; a.sin_family = AF_INET; a.sin_port = htons(port > 0 ? port : 0); a.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
  if (bind(s, (sockaddr *)&a, sizeof a) || listen(s, 4)) { fprintf(stderr, "sim: port %d: %s\n", port, strerror(errno)); exit(1); }
  fcntl(s, F_SETFL, O_NONBLOCK); fcntl(s, F_SETFD, FD_CLOEXEC); return s;
}
static int portOf(int s) { sockaddr_in a{}; socklen_t n = sizeof a; getsockname(s, (sockaddr *)&a, &n); return ntohs(a.sin_port); }
static int acceptOn(int l) { int c = accept(l, nullptr, nullptr); if (c >= 0) { int one = 1; fcntl(c, F_SETFL, O_NONBLOCK); fcntl(c, F_SETFD, FD_CLOEXEC); setsockopt(c, IPPROTO_TCP, TCP_NODELAY, &one, sizeof one); setsockopt(c, SOL_SOCKET, SO_NOSIGPIPE, &one, sizeof one); } return c; }

// ---- GPS ----------------------------------------------------------------------------------------------------------------
static u64 gpsNext = 0; static double bootUtc = 0;
static void nmea(const char *body) { uint8_t x = 0; for (const char *p = body; *p; p++) x ^= *p; char s[128]; int n = snprintf(s, sizeof s, "$%s*%02X\r\n", body, x); feed(2, (uint8_t *)s, n); }
static void gpsPoll() {
  if (!opt.gps || simNow < gpsNext) return;
  time_t t = (time_t)floor(bootUtc + (double)(gpsNext - TPS/10)/TPS + 0.5); gpsNext += TPS; struct tm g; gmtime_r(&t, &g);
  double la = fabs(opt.lat), lo = fabs(opt.lon); char s[120], p[64];
  snprintf(p, sizeof p, "%02d%07.4f,%c,%03d%07.4f,%c", (int)la, (la - (int)la)*60, opt.lat < 0 ? 'S' : 'N', (int)lo, (lo - (int)lo)*60, opt.lon < 0 ? 'W' : 'E');
  if (!opt.gpsFix) { nmea("GPGGA,,,,,,0,00,99.99,,,,,,"); nmea("GPRMC,,V,,,,,,,,,,N"); return; }
  // the usual sentences of a module, once a second: about 500 bytes in one go
  snprintf(s, sizeof s, "GPGGA,%02d%02d%02d.00,%s,1,10,0.9,%.1f,M,0.0,M,,", g.tm_hour, g.tm_min, g.tm_sec, p, opt.elev); nmea(s);
  snprintf(s, sizeof s, "GPGLL,%s,%02d%02d%02d.00,A,A", p, g.tm_hour, g.tm_min, g.tm_sec); nmea(s);
  nmea("GPGSA,A,3,02,05,07,08,13,15,20,21,28,30,,,1.6,0.9,1.3");
  nmea("GPGSV,3,1,10,02,45,120,41,05,30,280,38,07,62,210,44,08,15,060,33"); nmea("GPGSV,3,2,10,13,71,310,45,15,22,170,36,20,38,095,40,21,11,330,30"); nmea("GPGSV,3,3,10,28,27,240,37,30,50,040,42");
  snprintf(s, sizeof s, "GPRMC,%02d%02d%02d.00,A,%s,0.0,0.0,%02d%02d%02d,,,A", g.tm_hour, g.tm_min, g.tm_sec, p, g.tm_mday, g.tm_mon + 1, g.tm_year % 100); nmea(s);
  nmea("GPVTG,0.0,T,,M,0.0,N,0.0,K,A");
}

// ---- control port -------------------------------------------------------------------------------------------------------
static int ctlL = -1, ctlFd = -1; static std::string ctlIn, later; static u64 laterAt = 0;
void sim_reset();
static std::string control(const std::string &l) {
  char c[32] = "", w[32] = ""; double a = 0, b = 0, d = 0; sscanf(l.c_str(), "%31s", c); char r[1100];
  if (!strcmp(c, "pos")) {
    int n = snprintf(r, sizeof r, "{\"t\":%.6f,\"utc\":%.3f,\"speed\":%g,\"slips\":%u,\"slip_s\":%.3f", vsec(), bootUtc + vsec(), speedNow, slips, slipSec);
    for (int i = 0; i < 2; i++) n += snprintf(r + n, sizeof r - n, ",\"axis%d\":{\"deg\":%.7f,\"steps\":%lld,\"microsteps\":%d,\"enabled\":%s,\"lost\":%lld,\"run_mA\":%g,\"stealth\":%s}", i + 1, axDeg(i), ax[i].steps, tmc[i].microsteps, pinVal[ax[i].en] ? "false" : "true", ax[i].lost, tmc[i].runMa, tmc[i].stealth ? "true" : "false");
    #ifdef SIM_ERB
      n += snprintf(r + n, sizeof r - n, ",\"brake_open\":%s,\"brake_ms\":%.2f,\"motor_ms\":%.2f,\"falls\":%ld,\"dragged\":%ld,\"bad\":%ld", pinVal[BRAKE_PIN] ? "true" : "false", brakeAt, motorAt, falls, dragged, drv[0].bad + drv[1].bad);
    #endif
    snprintf(r + n, sizeof r - n, ",\"nv_writes\":%ld,\"gps_lost\":%ld,\"link_lost\":%ld,\"link_waits\":%ld,\"loops\":%lu}", framWrites, ports[2].lost, ports[7].lost, linkWaits, loops); return r;
  }
  if (!strcmp(c, "speed") && sscanf(l.c_str(), "%*s %lf", &a) == 1 && a > 0) { service(); setSpeed(a); return "ok"; }
  if (!strcmp(c, "mech") && sscanf(l.c_str(), "%*s %lf %lf", &a, &b) == 2) { ax[0].pos = a*SIM_STEPS_PER_DEGREE; ax[1].pos = b*SIM_STEPS_PER_DEGREE; return "ok"; }
  if (!strcmp(c, "pin") && sscanf(l.c_str(), "%*s %lf %31s", &a, w) == 2 && a >= 0 && a < 64) { pinForce[(int)a] = !strcmp(w, "auto") ? 0 : 1 + (atoi(w) != 0); return "ok"; }
  if (!strcmp(c, "nvget") && sscanf(l.c_str(), "%*s %lf", &a) == 1 && a >= 0 && a < 8192) return std::to_string(fram[(int)a]);
  if (!strcmp(c, "getpin") && sscanf(l.c_str(), "%*s %lf", &a) == 1 && a >= 0 && a < 64) return digitalRead((uint8_t)a) ? "1" : "0";
  #ifdef SIM_ERB
    if (!strcmp(c, "tmc") && sscanf(l.c_str(), "%*s %lf %31s %lf", &a, w, &b) >= 2 && a >= 1 && a <= 2) {      // DRV_STATUS of a TMC2209
      if (!strcmp(w, "ot")) tmc[(int)a - 1].drvStatus = 2; else if (!strcmp(w, "otpw")) tmc[(int)a - 1].drvStatus = 1; else if (!strcmp(w, "s2ga")) tmc[(int)a - 1].drvStatus = 4; else if (!drvControl((int)a - 1, w, b)) return "?"; else if (!strcmp(w, "clear")) tmc[(int)a - 1].drvStatus = 0;
      return "ok";
    }
  #endif
  if (!strcmp(c, "tmc") && sscanf(l.c_str(), "%*s %lf %31s", &a, w) == 2 && a >= 1 && a <= 2) { uint32_t s = !strcmp(w, "otpw") ? 1u << 26 : !strcmp(w, "ot") ? 1u << 25 : !strcmp(w, "s2ga") ? 1u << 27 : !strcmp(w, "ola") ? 1u << 29 : 0; tmc[(int)a - 1].drvStatus = s; return "ok"; }
  if (!strcmp(c, "pinthen") && sscanf(l.c_str(), "%*s %lf %lf %lf %31s", &a, &b, &d, w) == 4 && a >= 0 && a < 64) { pinForce[(int)a] = 1 + (b != 0); later = w; laterAt = simNow + (u64)(d*24000); return "ok"; }
  if (!strcmp(c, "sensors") && sscanf(l.c_str(), "%*s %31s", w) == 1) { sensorsSwapped = !strcmp(w, "swapped"); return "ok"; }
  if (!strcmp(c, "gpsfix") && sscanf(l.c_str(), "%*s %lf", &a) == 1) { opt.gpsFix = a != 0; return "ok"; }
  if (!strcmp(c, "usb2") && sscanf(l.c_str(), "%*s %31s", w) == 1) { if (!strcmp(w, "stop")) usb2Stop = true; else if (!strcmp(w, "go")) usb2Stop = false; else usb2Dtr = !strcmp(w, "nodtr") ? 0 : -1; return "ok"; }
  if (!strcmp(c, "i2c") && sscanf(l.c_str(), "%*s %lf", &a) == 1) { i2cHung = a == 0; return "ok"; }
  if (!strcmp(c, "reset")) sim_reset();
  return "commands: pos | speed N | mech DEG1 DEG2 | pin N 0/1/auto | pinthen N 0/1 MS COMMAND (the pin, then MS later this command on the USB port) | getpin N | nvget ADDRESS | tmc AXIS otpw/ot/s2ga/ola/clear | sensors swapped/right (the plugs of the home sensors) | gpsfix 0/1 | i2c 0/1 (0: the bus is stuck) | usb2 stop/go/nodtr/dtr (second USB port: the program does not read, it opens the port without DTR) | reset";
}

static void saveNv() {
  if (!opt.nv) return;
  FILE *f = fopen(opt.nv, "wb"); if (f) { fwrite(fram, 1, sizeof fram, f); fclose(f); }
  f = fopen((std::string(opt.nv) + ".mech").c_str(), "w"); if (f) { fprintf(f, "%.6f %.6f\n", ax[0].pos, ax[1].pos); fclose(f); }
  framDirty = false;
}
static void pollIo() {
  static u64 last = 0; u64 h = hostNs(); if (h - last < 100000) return; last = h;
  while (usb2Reads() && !held.empty()) { for (char c : held.front()) ports[9].tx.push_back({(uint8_t)c, 0}); held.pop_front(); }
  for (int i = 0; i < 10; i++) {
    Port &p = ports[i];
    if (p.lfd >= 0) { int c = acceptOn(p.lfd); if (c >= 0) { if (p.fd >= 0) close(p.fd); p.fd = c; p.rx.clear(); p.tx.clear(); if (logf_) fprintf(logf_, "%10.4f S%d  -- client connected\n", vsec(), i); } }
    if (p.fd >= 0) {
      uint8_t b[512]; ssize_t n = ::read(p.fd, b, sizeof b);
      if (n > 0) feed(i, b, n);
      else if (n == 0 && !p.pty) { close(p.fd); p.fd = -1; if (logf_) fprintf(logf_, "%10.4f S%d  -- client gone\n", vsec(), i); continue; }
      std::string out; while (!p.tx.empty() && p.tx.front().t <= simNow) { out += (char)p.tx.front().c; p.tx.pop_front(); }
      if (!out.empty()) { ssize_t w = ::write(p.fd, out.data(), out.size()); (void)w; p.lo += out; if (out.back() == '#') logLine(i, '<', p.lo); }
    } else p.tx.clear();
  }
  if (ctlL >= 0) {
    int c = acceptOn(ctlL); if (c >= 0) { if (ctlFd >= 0) close(ctlFd); ctlFd = c; ctlIn.clear(); }
    if (ctlFd >= 0) {
      char b[256]; ssize_t n = ::read(ctlFd, b, sizeof b);
      if (n > 0) { ctlIn.append(b, n); size_t e; while ((e = ctlIn.find('\n')) != std::string::npos) { std::string r = control(ctlIn.substr(0, e)) + "\n"; ctlIn.erase(0, e + 1); ::write(ctlFd, r.data(), r.size()); } }
      else if (n == 0) { close(ctlFd); ctlFd = -1; }
    }
  }
  if (!later.empty() && simNow >= laterAt) { feed(0, (const uint8_t *)later.data(), later.size()); later.clear(); }
  gpsPoll();
  static u64 lastNv = 0; if (opt.nv && h - lastNv > 500000000ULL) { lastNv = h; saveNv(); }
}
void sim_reset() {      // :ERESET# : the process restarts itself, the FRAM and the axes keep their state
  fprintf(stderr, "sim: MCU reset\n"); pollIo();
  if (!opt.nv) { std::string h; char x[3]; for (uint8_t b : fram) { snprintf(x, 3, "%02x", b); h += x; } setenv("SIM_FRAM", h.c_str(), 1); char m[64]; snprintf(m, 64, "%.6f %.6f", ax[0].pos, ax[1].pos); setenv("SIM_MECH", m, 1); }
  else saveNv();
  execv(g_argv[0], g_argv); perror("execv"); exit(1);
}
static void onSignal(int) { saveNv(); _exit(0); }

int main(int argc, char **argv) {
  g_argv = argv; signal(SIGPIPE, SIG_IGN); signal(SIGINT, onSignal); signal(SIGTERM, onSignal); setvbuf(stdout, nullptr, _IOLBF, 0);
  double m1 = 0, m2 = 0; bool mech = false;
  for (int i = 1; i < argc; i++) {
    std::string a = argv[i]; auto val = [&]() -> const char * { if (i + 1 >= argc) { fprintf(stderr, "sim: %s needs a value\n", a.c_str()); exit(2); } return argv[++i]; };
    if (a == "--usb") opt.tcp[0] = atoi(val()); else if (a == "--wifi") opt.tcp[WIFI] = atoi(val()); else if (a == "--remote") opt.tcp[1] = atoi(val());
    else if (a == "--usb2") opt.tcp[9] = atoi(val()); else if (a == "--usb2-pty") opt.pty[9] = val(); else if (a == "--base") opt.tcp[7] = atoi(val());
    else if (a == "--usb-pty") opt.pty[0] = val(); else if (a == "--ctl") opt.ctl = atoi(val());
    else if (a == "--nv") opt.nv = val(); else if (a == "--log") opt.log = val(); else if (a == "--speed") opt.speed = atof(val());
    else if (a == "--real-boot") opt.realBoot = true; else if (a == "--baud") opt.baud = true; else if (a == "--no-i2c-time") opt.i2cTime = false;
    else if (a == "--home-sensors") opt.homeSensors = true; else if (a == "--mech") { mech = sscanf(val(), "%lf,%lf", &m1, &m2) == 2; }
    else if (a == "--gps-nofix") opt.gpsFix = false; else if (a == "--gps-buffer") opt.gpsBuffer = atoi(val()); else if (a == "--nv-fault") sscanf(val(), "%d,%d,%d", &opt.faultFrom, &opt.faultTo, &opt.faultCount);
    else if (a == "--i2c-down") sscanf(val(), "%lf,%lf,%lf", &downFrom, &downTo, &downCost); else if (a == "--corrupt") corrupt = atol(val());
    else if (a == "--utc") opt.utc = atof(val());
    else if (a == "--gps") { opt.gps = true; sscanf(val(), "%lf,%lf,%lf", &opt.lat, &opt.lon, &opt.elev); }
    else { fprintf(stderr, "options: --usb PORT(9999) --usb-pty LINK --wifi PORT(9998) --remote PORT --ctl PORT(9990) --nv FILE --log FILE|- --speed N --gps LAT,LON[,ELEV] --utc UNIXTIME\n"
                           "         --usb2 PORT, --usb2-pty LINK, --base PORT (HEMY_BASE_LINK: second USB port, wire to the Polar Base. The home sensors are then on pins 30 and 31)\n"
                           "         --baud (UART speed on --wifi/--remote) --real-boot --home-sensors --mech DEG1,DEG2 --no-i2c-time --gps-nofix --gps-buffer BYTES\n"
                           "         --nv-fault FROM,TO,COUNT (the next COUNT reads of these FRAM bytes fail, -1 = all)\n"
                           "         --i2c-down FROM,TO,US (ms after the start; each transfer fails after US microseconds) --corrupt N (one wrong bit in each of the next N good reads)      port 0 = off, -1 = any free port\n"); return 2; }
  }
  if (opt.log) { logf_ = !strcmp(opt.log, "-") ? stdout : fopen(opt.log, "a"); if (logf_) setvbuf(logf_, nullptr, _IOLBF, 0); }
  if (opt.nv) { FILE *f = fopen(opt.nv, "rb"); if (f) { if (fread(fram, 1, sizeof fram, f)) {} fclose(f); } f = fopen((std::string(opt.nv) + ".mech").c_str(), "r"); if (f) { if (fscanf(f, "%lf %lf", &ax[0].pos, &ax[1].pos)) {} fclose(f); } }
  else if (const char *h = getenv("SIM_FRAM")) { for (int i = 0; i < 8192; i++) { unsigned v; sscanf(h + 2*i, "%2x", &v); fram[i] = v; } if (const char *m = getenv("SIM_MECH")) sscanf(m, "%lf %lf", &ax[0].pos, &ax[1].pos); unsetenv("SIM_FRAM"); unsetenv("SIM_MECH"); mech = false; }
  if (mech) { ax[0].pos = m1*SIM_STEPS_PER_DEGREE; ax[1].pos = m2*SIM_STEPS_PER_DEGREE; }
  for (int i = 0; i < 10; i++) {
    if (opt.pty[i]) { int m = posix_openpt(O_RDWR | O_NOCTTY); grantpt(m); unlockpt(m); const char *s = ptsname(m); int k = open(s, O_RDWR | O_NOCTTY); termios t; tcgetattr(k, &t); cfmakeraw(&t); tcsetattr(k, TCSANOW, &t); fcntl(m, F_SETFL, O_NONBLOCK); fcntl(m, F_SETFD, FD_CLOEXEC); fcntl(k, F_SETFD, FD_CLOEXEC); ports[i].fd = m; ports[i].pty = true; unlink(opt.pty[i]); if (symlink(s, opt.pty[i])) perror("symlink"); printf("sim: Serial%d on %s -> %s\n", i, opt.pty[i], s); }
    else if (opt.tcp[i]) { ports[i].lfd = listenOn(opt.tcp[i]); printf("sim: Serial%d on tcp 127.0.0.1:%d\n", i, portOf(ports[i].lfd)); }
  }
  if (opt.ctl) { ctlL = listenOn(opt.ctl); printf("sim: control on tcp 127.0.0.1:%d\n", portOf(ctlL)); }
  bootUtc = opt.utc ? opt.utc : (double)time(nullptr); ppsNext = TPS; gpsNext = TPS + TPS/10;
  setSpeed(opt.realBoot ? opt.speed : 100); u64 h0 = hostNs();
  setup();
  service(); printf("sim: firmware ready, boot took %.2f s of firmware time, %.2f s real\n", vsec(), (hostNs() - h0)/1e9);
  setSpeed(opt.speed);
  if (!opt.utc) bootUtc = (double)time(nullptr) - vsec();
  for (;;) { loops++; loop(); service(); pollIo(); if (speedNow <= 4) usleep(50); }
}
