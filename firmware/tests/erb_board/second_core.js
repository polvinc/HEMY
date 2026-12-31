// rp2040js has one processor core and a flash memory that only reads. The Polar Base needs the second core (setup1, loop1) and
// writes its flash memory. This adds both.
const path = require('path');
const { CortexM0Core } = require(path.join(path.dirname(require.resolve('rp2040js')), 'cortex-m0-core.js'));
const { RPPPB } = require(path.join(path.dirname(require.resolve('rp2040js')), 'peripherals/ppb.js'));

class SecondCore {
  constructor(board) {
    const { rp } = board, c0 = rp.core, c1 = new CortexM0Core(rp), ppb = [rp.ppb, new RPPPB(rp, 'PPB1')], sio = rp.sio;
    ppb[1].systickTimer.frequency = rp.clkSys;
    Object.assign(this, { rp, c0, c1, ppb, on: false, starts: 0, now: 0, debt: 0, stall: 0, erased: 0, programmed: 0 });
    const inbox = [[0], []], div = ['divDividend', 'divDivisor', 'divQuotient', 'divRemainder', 'divCSR'], kept = [null, [0, 1, 0, 0, 0]];
    this.use = (n) => {                               // each core has its own divider, interrupt controller and system timer
      kept[this.now] = div.map((k) => sio[k]); div.forEach((k, i) => sio[k] = kept[n][i]);
      this.now = n; rp.core = n ? c1 : c0; rp.ppb = ppb[n];
    };
    rp.setInterrupt = (irq, v) => { c0.setInterrupt(irq, v); if (this.on) c1.setInterrupt(irq, v); };
    const post = () => { c0.setInterrupt(15, inbox[0].length > 0); if (this.on) c1.setInterrupt(16, inbox[1].length > 0); };
    const wake = (c) => { if (c.waiting) c.waiting = false; else c.eventRegistered = true; };
    rp.logger.info = (_, m) => { if (m === 'SEV') wake(this.now ? c0 : c1); };
    let order = [];
    const call = (v) => {                             // the start program of the second core: it repeats six words, then jumps
      const want = [0, 0, 1][order.length]; if (want !== undefined && v !== want) order = v === 0 ? [0] : []; else order.push(v);
      inbox[0].push(v);
      if (order.length < 6) return;
      Object.assign(c1, { VTOR: order[3], waiting: false, PM: false, enabledInterrupts: 0, pendingInterrupts: c0.pendingInterrupts & ~(3 << 15) }); c1.SP = order[4]; c1.PC = order[5] & ~1; c1.LR = 0xffffffff;
      this.on = true; this.starts++; order = [];
    };
    const read = sio.readUint32.bind(sio), write = sio.writeUint32.bind(sio);
    sio.readUint32 = (o) => {
      if (o === 0) return this.now;
      if (o === 0x50) return (inbox[this.now].length ? 1 : 0) | (inbox[1 - this.now].length < 8 ? 2 : 0);
      if (o === 0x58) { const v = inbox[this.now].shift() || 0; post(); return v; }
      return read(o);
    };
    sio.writeUint32 = (o, v) => {
      if (o === 0x54) { if (!this.now && !this.on) call(v >>> 0); else inbox[1 - this.now].push(v >>> 0); post(); } else if (o !== 0x50) write(o, v);
    };
    this.flash();
  }
  // the flash functions of the start program: they stop here, do the work on the picture of the flash, and take the time of a real one
  flash() {
    const { rp } = this, b = new DataView(rp.bootrom.buffer), code = (s) => s.charCodeAt(0) | s.charCodeAt(1) << 8; let n = 0;
    const work = {
      RE: (r) => { const a = r[0], c = r[1]; if ((a | c) & 4095) throw new Error('erase: not a whole block'); this.alone(); rp.flash.fill(255, a, a + c); this.erased += c / 4096; this.stall += c / 4096 * 45e6; },
      RP: (r) => { const a = r[0], c = r[2]; if ((a | c) & 255) throw new Error('program: not a whole page'); this.alone(); for (let i = 0; i < c; i++) rp.flash[a + i] &= rp.readUint8(r[1] + i); this.programmed += c; this.stall += c / 256 * 0.4e6; },
    }, names = Object.keys(work);
    for (let t = b.getUint16(0x14, true); b.getUint16(t, true); t += 4) {
      const i = names.findIndex((k) => code(k) === b.getUint16(t, true)); if (i < 0) continue;
      const at = b.getUint16(t + 2, true) & ~1; b.setUint16(at, 0xbe50 + i, true); b.setUint16(at + 2, 0x4770, true); n++;
    }
    if (n !== 2) throw new Error('flash functions not found');
    rp.onBreak = (k) => { const w = work[names[k - 0x50]]; if (!w) throw new Error('break ' + k); w(rp.core.registers); };
  }
  // while the flash is written, nobody can read a program from it: the other core must stand in the RAM, deaf to the interrupts
  alone() { const o = this.now ? this.c0 : this.c1; if ((this.now || this.on) && !(o.PM && (o.PC >>> 0) >= 0x20000000)) this.clash = `the other core was at 0x${(o.PC >>> 0).toString(16)}`; }
  get idle() { return this.c0.waiting && (!this.on || this.c1.waiting); }
  // one instruction, and what the other core does meanwhile. In cycles
  step() {
    let n = this.c0.waiting ? 0 : this.c0.executeInstruction();
    if (this.on && !this.c1.waiting) {
      this.use(1);
      if (!n) n = this.c1.executeInstruction(); else { this.debt += n; while (this.debt > 0 && !this.c1.waiting) this.debt -= this.c1.executeInstruction(); }
      this.use(0);
    } else this.debt = 0;
    return n;
  }
}
module.exports = { SecondCore };
