// The FYSETC ERB V2.0 around an emulated RP2040: two TMC2209 on one wire each, a FRAM, the two UARTs, a computer with two USB ports.
const fs = require('fs'), path = require('path');
const { Simulator } = require('rp2040js');
const { bootromB1 } = require('./bootrom.js');

function loadUF2(file, rp) {
  const d = fs.readFileSync(file); let n = 0;
  for (let i = 0; i + 512 <= d.length; i += 512) {
    if (d.readUInt32LE(i) !== 0x0A324655) continue;
    const addr = d.readUInt32LE(i + 12), size = d.readUInt32LE(i + 16);
    rp.flash.set(d.subarray(i + 32, i + 32 + size), addr - 0x10000000); n++;
  }
  return n;
}
function crc(b) { let c = 0; for (let x of b) for (let i = 0; i < 8; i++) { c = ((c >> 7) ^ (x & 1)) ? ((c << 1) ^ 7) & 255 : (c << 1) & 255; x >>= 1; } return c; }

// A TMC2209: reads the wire bit by bit from the times of its edges, like the chip. pull = level of the wire when nobody drives it
class Tmc {
  constructor(sim, pin, name) {
    Object.assign(this, { sim, pin, name, regs: {}, ifcnt: 0, power: true, mute: false, orders: 0, bad: 0, bytes: [], level: 0, last: 0, drift: 1.0, low: true });
    this.gpio = sim.rp2040.gpio[pin];
    this.reset();
    this.gpio.setInputValue(false);
    this.gpio.addListener((v) => this.edge(v));
    this.alarm = sim.clock.createAlarm(() => this.sample());
    this.out = [];
    this.outAlarm = sim.clock.createAlarm(() => this.drive());
    this.answer = sim.clock.createAlarm(() => this.reply());
  }
  reset() { this.asked = false; this.regs = { 0: 0x41, 1: 1, 6: 0x21000040, 0x6C: 0x10000053, 0x6F: 0x80000000, 3: 0, 0x10: 0 }; this.ifcnt = 0; this.bytes = []; }
  get wire() { const v = this.gpio.value; return v === 1 ? 1 : v === 0 ? 0 : 0; }   // released: 20 kOhm to ground
  edge() {
    const w = this.wire;
    if (this.asked) { this.level = 1; return; }          // it has a question to answer: it does not listen
    if (!this.busy && w === 0 && this.level === 1) { this.busy = true; this.n = 0; this.byte = 0; this.alarm.schedule(12000); }  // start bit: middle of bit 0
    this.level = w;
  }
  sample() {
    const w = this.wire;
    if (this.n < 8) { this.byte |= w << this.n; this.n++; this.alarm.schedule(8000); return; }
    this.busy = false;
    if (w !== 1) { this.bad++; this.bytes = []; return; }
    const t = this.sim.clock.nanos;
    if (t - this.lastByte > 200000) this.bytes = [];
    this.lastByte = t;
    this.bytes.push(this.byte);
    if (this.bytes[0] !== 5) { this.bytes = []; this.bad++; return; }
    if (this.bytes.length === 4 && !(this.bytes[2] & 0x80)) {
      const [a, b, r, c] = this.bytes; this.bytes = [];
      if (crc([a, b, r]) !== c) { this.bad++; return; }
      if (!this.power || this.mute) return;
      this.asked = true; this.reg = r; this.answer.schedule((2 * ((this.regs[3] >> 8 & 15) >> 1) + 1) * 8 * 8000);
    } else if (this.bytes.length === 8) {
      const f = this.bytes; this.bytes = [];
      if (crc(f.slice(0, 7)) !== f[7]) { this.bad++; return; }
      if (!this.power) return;
      const r = f[2] & 0x7F, v = ((f[3] << 24) | (f[4] << 16) | (f[5] << 8) | f[6]) >>> 0;
      if (r === 1) this.regs[1] &= ~v; else this.regs[r] = v;
      this.ifcnt = (this.ifcnt + 1) & 255; this.orders++;
    }
  }
  reply() {
    const v = this.reg === 2 ? this.ifcnt : (this.regs[this.reg] || 0);
    const f = [5, 255, this.reg, v >>> 24, v >>> 16 & 255, v >>> 8 & 255, v & 255]; f.push(crc(f));
    this.out = [];
    if (!this.low) this.out.push(1, 1);
    for (const b of f) { this.out.push(0); for (let i = 0; i < 8; i++) this.out.push(b >> i & 1); this.out.push(1); }
    this.out.push(1, 1, 0);
    this.drive();
  }
  drive() { if (!this.out.length) return; const b = this.out.shift(); if (typeof this.gpio.value === 'number' && this.gpio.value < 2) this.clash = true; this.gpio.setInputValue(!!b); if (this.out.length) this.outAlarm.schedule(8000 * this.drift); else this.asked = false; }
  get microsteps() { return 256 >> (this.regs[0x6C] >>> 24 & 15); }
}

class Fram {
  // the library of the board looks for a device by moving the two pins itself: answer there too
  probe(rp, sda, scl) {
    let n = 0, a = 0, last = 1; const pin = (g) => g.value === 0 ? 0 : 1, d = rp.gpio[sda], c = rp.gpio[scl];
    c.addListener(() => { const v = pin(c); if (v === last || c.functionSelect !== 5) return; last = v;
      if (v) { if (n < 8) { a = a << 1 | pin(d); n++; } else if (n === 8) n++; }
      else if (n === 8) { if (a >> 1 === this.address && !this.dead) d.setInputValue(false); } else if (n === 9) { d.setInputValue(true); n = 10; } });
    d.addListener(() => { if (d.functionSelect === 5 && pin(d) === 0 && pin(c) === 1) { n = 0; a = 0; last = 1; } });
  }
  constructor(i2c, address, data) {
    this.data = data || new Uint8Array(32768).fill(0xFF); this.writes = 0; this.address = address; this.dead = false;
    let at = 0, n = 0;
    i2c.onStart = () => i2c.completeStart();
    i2c.onConnect = (a, mode) => { n = 0; this.mode = mode; i2c.completeConnect(a === address && !this.dead); };
    i2c.onWriteByte = (v) => { if (n === 0) at = v << 8; else if (n === 1) at |= v; else { this.data[at & 32767] = v; at++; this.writes++; } n++; i2c.completeWrite(true); };
    i2c.onReadByte = () => { i2c.completeRead(this.data[at & 32767]); at++; };
    i2c.onStop = () => i2c.completeStop();
  }
}

// The computer: reads all descriptors, then opens each serial port it finds
class Computer {
  constructor(usb) {
    this.usb = usb; this.desc = []; this.size = 0; this.ports = []; this.state = 'off'; this.enumerations = 0; this.queue = []; this.strings = {};
    // plugged in = the board pulls D+ up
    const h = usb.handleSieCtrlWrite.bind(usb); let up = false;
    usb.handleSieCtrlWrite = (v) => { h(v); const now = !!(v & 1 << 16); if (now && !up) usb.resetDevice(); if (!now && up) { usb.resetAlarm.cancel(); this.state = 'off'; this.ports = []; } up = now; };
    usb.onResetReceived = () => { this.enumerations++; this.desc = []; this.size = 0; this.ports = []; this.state = 'address'; this.setup([0, 5, 1, 0, 0, 0, 0, 0]); };
    usb.onEndpointWrite = (ep, b) => this.fromDevice(ep, b);
    // a port that nobody reads any more: the computer refuses each packet, and the board keeps it
    const upd = usb.DPRAMUpdated.bind(usb); this.deaf = null; this.kept = null;
    usb.DPRAMUpdated = (o, v) => { if (this.deaf && !(o & 4) && (o - 0x80) >> 3 === this.deaf.in && v & 1 << 10) this.kept = [o, v]; else upd(o, v); };
    this.hearAgain = () => { const k = this.kept; this.kept = null; if (k) upd(...k); };
    usb.onEndpointRead = (ep, n) => { if (ep === 0) { if (this.coding) { const c = this.coding; this.coding = null; usb.endpointReadDone(0, c); } return; } const p = this.ports.find((p) => p.out === ep); if (p) { p.room = n; this.flush(p); } };
  }
  // a computer waits after a reset, and between two questions
  setup(b) { const a = this.usb.rp2040.clock.createAlarm(() => this.usb.sendSetupPacket(new Uint8Array(b))); a.schedule(this.state === 'address' ? 12e6 : 200e3); }
  fromDevice(ep, b) {
    if (ep === 0) {
      if (this.state === 'address' && b.length === 0) { this.state = 'size'; this.setup([0x80, 6, 0, 2, 0, 0, 9, 0]); }
      else if (this.state === 'size' && b.length === 9) { this.size = b[2] | b[3] << 8; this.state = 'all'; this.setup([0x80, 6, 0, 2, 0, 0, this.size & 255, this.size >> 8]); }
      else if (this.state === 'all' && b.length) { this.desc.push(...b); if (this.desc.length >= this.size) { this.parse(); this.state = 'config'; this.setup([0, 9, 1, 0, 0, 0, 0, 0]); } }
      else if (this.state === 'config' && b.length === 0) { this.state = 'ready'; if (this.onReady) this.onReady(); }
      else if (this.state === 'string' && b.length) { this.strings[this.asked] = String.fromCharCode(...[...b].slice(2).filter((_, i) => i % 2 === 0)); this.state = 'ready'; if (this.onString) this.onString(); }
      else if (this.state === 'line' && b.length === 0) this.state = 'ready';
      return;
    }
    const p = this.ports.find((p) => p.in === ep);
    if (p && b.length) { p.text += Buffer.from(b).toString('latin1'); }
  }
  parse() {
    let i = 0, itf = -1, port = null;
    while (i < this.desc.length) {
      const d = this.desc.slice(i, i + this.desc[i]);
      if (d[1] === 4 && d[5] === 2) { itf = d[2]; port = { itf, name: d[8], text: '', send: [], room: 0 }; this.ports.push(port); }
      if (d[1] === 5 && (d[3] & 3) === 2 && port) { if (d[2] & 128) port.in = d[2] & 15; else port.out = d[2]; }
      i += d[0] || 999;
    }
  }
  askString(n) { this.asked = n; this.state = 'string'; this.setup([0x80, 6, n, 3, 9, 4, 255, 0]); }
  dtr(p, on) { p.open = on; this.state = 'line'; this.setup([0x21, 0x22, on ? 3 : 0, 0, p.itf, 0, 0, 0]); }
  baud(p, speed) { this.coding = new Uint8Array([speed & 255, speed >> 8 & 255, speed >> 16, 0, 0, 0, 8]); this.state = 'line'; this.setup([0x21, 0x20, 0, 0, p.itf, 0, 7, 0]); }
  write(p, text) { for (const c of Buffer.from(text, 'latin1')) p.send.push(c); this.flush(p); }
  flush(p) { if (p.room && p.send.length) { const n = Math.min(p.room, p.send.length); p.room = 0; this.usb.endpointReadDone(p.out, new Uint8Array(p.send.splice(0, n))); } }
}

class Axis {
  constructor(sim, stepPin, dirPin, enPin, tmc) {
    Object.assign(this, { sim, tmc, steps: 0, position: 0, enabledAt: null, enabled: false, times: [], maxRate: 0, last: 0, whileOff: 0, minGap: 1e18 });
    const g = sim.rp2040.gpio;
    g[stepPin].addListener((v) => { if (v !== 1) return;
      const t = sim.clock.nanos; if (!this.enabled) { this.whileOff++; return; }
      this.steps++; this.position += (g[dirPin].value === 1 ? -1 : 1) * 64 / tmc.microsteps;
      if (this.last) this.minGap = Math.min(this.minGap, t - this.last);
      this.last = t; });
    g[enPin].addListener((v) => { this.enabled = v === 0; this.changes = this.changes || []; this.changes.push([Math.round(sim.clock.nanos / 1e6), this.enabled]); });
  }
}

class Board {
  constructor(uf2, opts = {}) {
    const sim = this.sim = new Simulator(); const rp = this.rp = sim.rp2040;
    rp.loadBootrom(bootromB1);
    rp.logger = { error() {}, warn() {}, info() {}, debug() {} };
    if (!loadUF2(uf2, rp)) throw new Error('no UF2');
    this.pios();
    this.ra = new Tmc(sim, 11, 'RA'); this.dec = new Tmc(sim, 17, 'DEC');
    this.axis1 = new Axis(sim, 10, 9, 8, this.ra); this.axis2 = new Axis(sim, 16, 15, 14, this.dec);
    this.fram = new Fram(rp.i2c[1], 0x50, opts.fram); rp.gpio[2].setInputValue(true); rp.gpio[3].setInputValue(true); this.fram.probe(rp, 2, 3);
    // the real bus throws away what waits when nobody answers
    const i2c = rp.i2c[1], ab = i2c.abort.bind(i2c); i2c.abort = (r) => { ab(r); i2c.setInterrupts(0x10); };
    for (const p of [13, 19]) rp.gpio[p].setInputValue(false);
    for (const p of [24, 25, 29, 5]) rp.gpio[p].setInputValue(true);
    this.brake = []; rp.gpio[23].addListener((v) => this.brake.push([Math.round(sim.clock.nanos / 1e6), v]));
    this.led = 0; rp.gpio[20].addListener(() => this.led++);
    this.wifi = ''; rp.uart[0].onByte = (b) => { this.wifi += String.fromCharCode(b); };
    this.signs = [];                       // 1 and 2: what the mount says of itself to the base, every 20 ms
    this.base = ''; rp.uart[1].onByte = (b) => { if (b === 1 || b === 2) { this.signs.push([this.ms, b]); return; } this.base += String.fromCharCode(b); if (this.onBase) this.onBase(b); };
    this.baud = {}; for (const i of [0, 1]) rp.uart[i].onBaudRateChange = (b) => { this.baud[i] = Math.round(b); };
    this.pc = new Computer(rp.usbCtrl);
    rp.core.PC = 0x10000000;
    this.feed = [[], []];
    if (opts.flash) rp.flash.set(opts.flash);           // the flash memory of a former start: program, settings, place
    if (opts.twoCores) { const { SecondCore } = require('./second_core.js'); this.two = new SecondCore(this); }
  }
  // The emulator runs the PIO outside of its own clock. Here each state machine runs at its real speed, with its delays
  pios() {
    const { rp, sim } = this;
    for (const pio of rp.pio) {
      pio.run = () => {};
      pio.machines.forEach((m, k) => {
        const alarm = sim.clock.createAlarm(() => go());
        let asleep = true;
        const go = () => {
          if (!m.enabled) { asleep = true; return; }
          const before = m.cycles; m.step(); pio.checkChangedPins();
          if (m.waiting) { asleep = true; return; }
          asleep = false;
          alarm.schedule(Math.max(1, m.cycles - before) * cycle());
        };
        // A word that arrives late ends the wait of the PIO at once. The pause of the instruction that waited comes after it, as in the chip:
        // without this, the first bit of a message lasts 0.5 us in place of 8 when the processor waits 2 us for its flash memory between two words
        const cycle = () => (m.clockDivInt + m.clockDivFrac / 256) * 1e9 / rp.clkSys;
        const w = m.writeFIFO.bind(m); m.writeFIFO = (v) => {
          const waited = m.waiting, before = m.cycles; w(v);
          if (!asleep || !m.enabled) return;
          asleep = false; const free = waited && !m.waiting; if (free) pio.checkChangedPins();
          alarm.schedule(free ? (1 + m.cycles - before) * cycle() : 100);
        };
      });
      const wr = pio.writeUint32.bind(pio); pio.writeUint32 = (o, v) => { wr(o, v); if (o === 0) for (const m of pio.machines) if (m.enabled && !m.started) { m.started = true; const f = m.writeFIFO; } };
    }
  }
  get ms() { return this.sim.clock.nanos / 1e6; }
  // runs for so many ms of the board's time, or until the test is true
  run(ms, until) {
    const { rp, sim } = this, end = sim.clock.nanos + ms * 1e6; let n = 0;
    while (sim.clock.nanos < end) {
      if (this.two) {
        if (this.two.stall) { const t = this.two.stall; this.two.stall = 0; sim.clock.tick(t); }
        else if (this.two.idle) { const t = sim.clock.nanosToNextAlarm; sim.clock.tick(t > 0 ? Math.min(t, end - sim.clock.nanos + 1) : 8); }
        else sim.clock.tick(this.two.step() * 1e9 / rp.clkSys);
      } else if (rp.core.waiting) { const t = sim.clock.nanosToNextAlarm; sim.clock.tick(t > 0 ? Math.min(t, end - sim.clock.nanos + 1) : 8); }
      else sim.clock.tick(rp.core.executeInstruction() * 1e9 / rp.clkSys);
      if (until && (++n & 1023) === 0 && until()) return true;
    }
    return until ? until() : true;
  }
  // text into a UART, at its speed
  uart(i, text) { const us = 10e6 / (this.baud[i] || 9600), q = [...Buffer.from(text, 'latin1')]; const a = this.sim.clock.createAlarm(() => { this.rp.uart[i].feedByte(q.shift()); if (q.length) a.schedule(us * 1000); }); a.schedule(us * 1000); }
}
module.exports = { Board, Tmc };
