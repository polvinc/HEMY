// Runs the file of the Polar Base on the emulated board, with its two cores and its flash memory.
//   node test_base.js FILE.uf2 [TEST]
const path = require('path'); const { Board } = require('./board.js');
const uf2 = process.argv[2] || path.join(__dirname, '../../ready/HEMY-Polar-Base.uf2'), only = process.argv[3];
let failed = 0; const check = (ok, text) => { console.log(ok ? 'pass ' : 'FAIL ', text); if (!ok) failed++; };

class Base extends Board {
  constructor(opts = {}) { super(uf2, { twoCores: true, ...opts }); this.line = ''; this.onBase = () => {}; }
  start() { this.run(3000, () => this.pc.state === 'ready' && this.pc.ports.length); this.port = this.pc.ports[0]; this.run(300); this.pc.dtr(this.port, true); this.run(20); }
  usb(c, ms = 600) { const p = this.port, from = p.text.length; this.pc.write(p, c + '\n'); this.run(ms, () => p.text.length > from && p.text.endsWith('\n')); this.run(3); return p.text.slice(from).trim(); }
  wire(c, ms = 600) { const from = this.base.length; this.uart(1, c + '\n'); this.run(ms, () => this.base.length > from && this.base.endsWith('\n')); return this.base.slice(from).trim(); }
  again() { return new Base({ flash: this.rp.flash.slice() }); }     // 12 V off, then on
  place() { for (const c of ['$BASE=rod,104', '$BASE=gap,17.7,middle']) { const a = this.usb(c, 1500); if (a !== 'ok') console.log('      ', c, a); } }
}
const field = (s, k) => (s.match(new RegExp(`\\|${k}:([^|]*)`)) || [])[1];
const tests = {
  start() {
    const b = new Base(); b.start();
    check(b.two.starts === 1, 'the second core runs');
    check(b.two.erased > 0 && !b.two.clash, `the first start makes the memory: ${b.two.erased} blocks erased, ${b.two.clash || 'the other core waits meanwhile'}`);
    const s = b.usb('$BASE?'); check(/^<.*>$/.test(s.split('\r\n')[0]), 'answer on the USB: ' + s.slice(0, 90) + '...');
    check(field(s, 'drivers') === 'ok' && b.ra.bad + b.dec.bad === 0, `drivers: ${field(s, 'drivers')}, ${b.ra.ifcnt} and ${b.dec.ifcnt} orders, none wrong`);
    const w = b.wire('$BASE?'); check(w.length === s.length && b.baud[1] > 114000 && b.baud[1] < 116500, `the same answer on the line of the mount, ${w.length} letters at ${b.baud[1]} baud`);
    check(!b.axis1.enabled && !b.axis2.enabled && b.axis1.whileOff + b.axis2.whileOff + b.axis1.steps + b.axis2.steps === 0, 'motors off, no step');
    check(/error/.test(b.usb('$J=G91G21X300F2000')), 'a base that does not know its place refuses to move');
  },
  move() {
    const b = new Base(); b.start(); b.place(); b.run(100); check(field(b.usb('$BASE?'), 'pos') === 'known', 'its place is known: az ' + field(b.usb('$BASE?'), 'az') + ', alt ' + field(b.usb('$BASE?'), 'alt'));
    const alt = +field(b.usb('$BASE?'), 'alt'), n = b.axis2.steps; b.axis2.minGap = 1e18;
    check(b.usb('$J=G91G21Y9000F2000') === 'ok', 'altitude, 30 arcmin'); const t = b.ms; let m = b.ms;
    while (b.ms - t < 20000) { b.run(1000); b.pc.write(b.port, '?\n'); if (b.port.text.slice(-60).includes('Idle') && b.ms - t > 2000) break; }
    const now = +field(b.usb('$BASE?'), 'alt');
    check(Math.abs(now - alt - 0.5) < 0.01, `it says ${alt} then ${now} degrees, after ${((b.ms - t) / 1000).toFixed(1)} s`);
    const steps = b.axis2.steps - n; check(steps > 7000 && b.axis1.steps === 0, `${steps} steps on the altitude motor, none on the other`);
    check(b.axis2.minGap / 1000 > 300, `never two steps closer than ${(b.axis2.minGap / 1000).toFixed(0)} us`);
    b.run(6500); check(!b.axis2.enabled, 'five seconds later the motor is off'); check(!b.two.clash, b.two.clash || 'the memory was never written while the other core read it');
    const c = b.again(); c.start(); const s = c.usb('$BASE?'); check(Math.abs(+field(s, 'alt') - now) < 0.001 && field(s, 'pos') === 'to-confirm', `after a power cut: ${field(s, 'alt')} degrees, ${field(s, 'pos')}`);
  },
  stop() {                                            // STOP from the mount during a move asked by the computer, then a computer that goes silent
    const b = new Base(); b.start(); b.place(); b.usb('$J=G91G21Y-9000F3000'); b.run(1500); const v = b.axis2.steps, t = b.ms;
    check(v > 1000, `it moves: ${v} steps`); b.uart(1, '!\n'); let last = v, at = t; b.run(1500, () => { if (b.axis2.steps !== last) { last = b.axis2.steps; at = b.ms; } return false; });
    check(at - t < 900, `STOP from the mount: the motor stands still after ${(at - t).toFixed(0)} ms`);
    const n = b.axis2.steps; b.run(1000); check(b.axis2.steps === n, 'and stays there');
    b.usb('$J=G91G21Y9000F800'); const t2 = b.ms, m = b.axis2.steps; b.run(9000); const end = b.axis2.steps; b.run(1000);
    check(end - m > 1000 && b.axis2.steps === end, `the computer says nothing more: it stops by itself, ${end - m} steps`);
  },
  mount() {                                           // the signs of life of a HEMY v2.1 on its line, every 20 ms. Then it is switched off, or it moves
    const b = new Base(); let sign = 1; b.start();
    const al = b.sim.clock.createAlarm(() => { if (sign) b.uart(1, String.fromCharCode(sign)); al.schedule(20e6); }); al.schedule(1000);
    b.place(); let last = 0, at = 0;
    const still = (ms) => { const t = b.ms; last = b.axis2.steps; at = t; b.run(ms, () => { if (b.axis2.steps !== last) { last = b.axis2.steps; at = b.ms; } return false; }); return at - t; };
    check(b.wire('$J=G91G21Y-9000F3000') === 'ok', 'a move asked by the mount'); b.run(2500); let n = b.axis2.steps; check(n > 2000, `it moves, and its own writing to the memory was no silence: ${n} steps`);
    sign = 0; let t = still(1500); check(t > 100 && t < 900, `the mount is switched off: the motor stands still after ${t.toFixed(0)} ms`);
    sign = 1; b.run(200); check(b.wire('$J=G91G21Y3000F3000') === 'ok', 'the mount is back: the base obeys'); b.run(1500); check(b.axis2.steps - last > 500, 'and moves');
    sign = 2; t = still(1500); check(t < 850, `the mount moves: the motor stands still after ${t.toFixed(0)} ms`);
    check(/error: the mount is moving/.test(b.wire('$J=G91G21Y3000F3000')) && /error: the mount is moving/.test(b.usb('$J=G91G21Y3000F3000')), 'no move on either port meanwhile');
    sign = 1; b.run(100); check(b.usb('$J=G91G21Y3000F3000') === 'ok', 'the mount stands still again: the base moves');
  },
  silent() {                                          // no 12 V on the drivers
    const b = new Base(); b.ra.mute = b.dec.mute = true; b.start(); const s = b.usb('$BASE?', 1500);
    check(field(s, 'drivers') === 'lost', 'drivers: ' + field(s, 'drivers')); b.place(); check(/error/.test(b.usb('$J=G91G21Y300F2000', 1500)), 'no move'); check(b.axis2.steps + b.axis2.whileOff === 0, 'no step');
  },
};
if (!tests[only]) { console.log('one of: ' + Object.keys(tests).join(' ')); process.exit(2); }
tests[only](); process.exit(failed ? 1 : 0);
