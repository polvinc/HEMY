// Two TMC2209 on one wire each, as on the board FYSETC ERB V2.0. Included by sim_core.cpp when the ERB is simulated.
// It replaces TmcWirePio.cpp of the firmware: it gets the bits of a message, and gives back what the wire did, one sample each
// microsecond. Written from the data sheet of the TMC2209, without the code of the firmware, so that an error there shows.
#pragma once

static const int DIAG_PIN[2] = {13, 19};
struct Tmc2209 {
  uint32_t reg[128]; uint8_t ifcnt; bool mute = false, high = false, error = false; int load = 300; u64 lastStep = 0; uint32_t tstep = 0xFFFFF; long bad = 0, stalls = 0; int dropChop = 0;
  Tmc2209() { dip(); }
  void dip() { memset(reg, 0, sizeof reg); reg[0x00] = 0x101; reg[0x01] = 1; reg[0x6C] = 0x10000053; reg[0x10] = 0x1F10; ifcnt = 0; }   // the 12 V was gone for a moment
};
static Tmc2209 drv[2];

static uint8_t crcOf(const uint8_t *b, int n) { uint8_t c = 0; for (int i = 0; i < n; i++) for (int k = 0; k < 8; k++) { bool x = (c >> 7) ^ (b[i] >> k & 1); c <<= 1; if (x) c ^= 7; } return c; }
static void drvApply(int i) {     // what the motor does with these registers
  Tmc2209 &d = drv[i]; bool byWire = d.reg[0] & 0x80; int mres = d.reg[0x6C] >> 24 & 15; double fs = d.reg[0x6C] & 1 << 17 ? 0.18 : 0.325;
  tmc[i].microsteps = byWire ? 256 >> (mres > 8 ? 8 : mres) : 8;                         // MS1 and MS2 are at ground on the ERB: 8 microsteps
  tmc[i].stealth = !(d.reg[0] & 4); tmc[i].runMa = ((d.reg[0x10] >> 8 & 31) + 1)/32.0*fs/0.13/sqrt(2.0)*1000;
}
static void drvStep(int i) {      // a step: the driver measures its speed, and compares the load
  Tmc2209 &d = drv[i]; u64 dt = simNow - d.lastStep; d.lastStep = simNow; double t = dt/2.0/(256/tmc[i].microsteps); d.tstep = t > 0xFFFFF ? 0xFFFFF : (uint32_t)t;
  if (tmc[i].stealth && d.tstep <= d.reg[0x14] && d.load <= 2*(int)(d.reg[0x40] & 255)) { d.stalls++; if (pinIsr[DIAG_PIN[i]]) pinIsr[DIAG_PIN[i]](); }
}
bool tmcWireBegin(uint8_t axis, int16_t pin) { drvApply(0); drvApply(1); return pin == (axis == 1 ? 11 : 17); }
bool tmcWireTransfer(uint8_t axis, const uint32_t *w, int count, uint32_t *samples) {
  int i = axis - 1; Tmc2209 &d = drv[i]; uint8_t b[9]; int n = 0;
  for (int at = 0; at + 10 <= count*32;) { if (w[at >> 5] >> (at & 31) & 1) { at++; continue; } int v = 0; for (int k = 0; k < 10; k++) v |= (w[(at + k) >> 5] >> ((at + k) & 31) & 1) << k; if (!(v >> 9) || n > 8) { d.bad++; break; } b[n++] = v >> 1; at += 10; }
  bool order = n == 8 && b[2] & 0x80; bool ok = (order || n == 4) && b[0] == 5 && b[1] == 0 && crcOf(b, n - 1) == b[n - 1];
  if (!ok) d.bad++;
  if (ok && !d.mute && order) { uint32_t v = b[3] << 24 | b[4] << 16 | b[5] << 8 | b[6]; int r = b[2] & 127; if (r == 0x6C && d.dropChop && !--d.dropChop) {} else { if (r == 1) d.reg[1] &= ~v; else d.reg[r] = v; d.ifcnt++; drvApply(i); } }
  if (samples) {
    for (int k = 0; k < 32; k++) samples[k] = d.high ? 0xFFFFFFFF : 0;                    // between two messages the wire may be high or low
    if (ok && !d.mute && !order) {
      int r = b[2]; uint32_t v = r == 2 ? d.ifcnt : r == 0x12 ? d.tstep : r == 0x41 ? d.load : r == 0x6F ? tmc[i].drvStatus : d.reg[r];
      uint8_t a[8] = {5, 0xFF, (uint8_t)r, (uint8_t)(v >> 24), (uint8_t)(v >> 16), (uint8_t)(v >> 8), (uint8_t)v, 0}; a[7] = crcOf(a, 7);
      double t = 180; for (int k = 0; k < 8; k++) { int ten = a[k] << 1 | 512; for (int m = 0; m < 10; m++, t += 8.2) for (int s = (int)t; s < (int)(t + 8.2) && s < 1024; s++) { if (ten >> m & 1) samples[s >> 5] |= 1u << (s & 31); else samples[s >> 5] &= ~(1u << (s & 31)); } }
    }
  }
  if (opt.i2cTime) delayMicroseconds(samples ? 1400 : 760); return true;
}
static bool drvControl(int i, const char *w, double v) {
  Tmc2209 &d = drv[i]; if (!strcmp(w, "dip")) { d.dip(); drvApply(i); } else if (!strcmp(w, "mute")) d.mute = true; else if (!strcmp(w, "talk")) d.mute = false;
  else if (!strcmp(w, "error")) d.error = true; else if (!strcmp(w, "clear")) d.error = false; else if (!strcmp(w, "high")) d.high = true; else if (!strcmp(w, "load")) d.load = (int)v;
  else if (!strcmp(w, "dropchop")) d.dropChop = (int)v;                                  // the order number v that changes the microsteps gets lost
  else if (!strcmp(w, "dipzero")) { if (d.ifcnt) return false; d.dip(); drvApply(i); }  // a dip while the counter of the driver is at 0
  else return false;
  return true;
}

// The brake: it holds when its pin is low. A moment with the motor off and the brake open lets the telescope fall
static const int BRAKE_PIN = 23; static double brakeAt = 0, motorAt = 0; static long falls = 0, dragged = 0;
static void brakeWatch(uint8_t p, uint8_t v) {
  if (v == pinVal[p]) return; double t = (double)simNow/TPS*1000;
  if (p == BRAKE_PIN) { brakeAt = t; if (v && pinVal[ax[0].en]) falls++; } else if (p == ax[0].en) { motorAt = t; if (v && pinVal[BRAKE_PIN]) falls++; }
}
