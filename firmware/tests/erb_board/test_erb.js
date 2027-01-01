// Runs the file for the board, firmware.uf2, on an emulated RP2040 with what is around it on the ERB.
//   node test_erb.js FILE.uf2 [TEST]      without a file: the last build of platformio-erb.ini
const fs = require('fs'), path = require('path');
const { Board } = require('./board.js');
const uf2 = process.argv[2] || path.join(__dirname, '../../.pio/build/erb/firmware.uf2'), only = process.argv[3];
// The very first start writes the whole memory and takes 40 s of the board: the test "start" does it, and keeps the memory for the others
const memory = path.join(__dirname, 'build', 'fram.bin'), full = () => ({ fram: new Uint8Array(fs.readFileSync(memory)) });
let failed = 0; const t0 = Date.now();
const check = (ok, text) => { console.log(ok ? 'pass ' : 'FAIL ', text); if (!ok) failed++; };

class Mount extends Board {
  start() {
    this.run(400, () => this.pc.state === 'ready' && this.pc.ports.length === 2 && this.pc.enumerations >= 1);
    this.mount = this.pc.ports[0]; this.polar = this.pc.ports[1];
    this.run(60000, () => this.baud[1]);          // the plugin of the base starts last
    this.run(100);
    this.pc.dtr(this.mount, true); this.run(20);
    // the base answers as the real one
    this.line = ''; this.heard = [];
    this.onBase = (b) => { const c = String.fromCharCode(b); if (c !== '\n') { this.line += c; return; }
      const l = this.line; this.line = ''; if (!l) return; this.heard.push(l);
      const a = l === '?' ? '<Idle|MPos:123.00,-45.00,0.00|V:3.0.0|>\r\nok\r\n' : l === '$BASE?' ? this.state + '\r\n' : 'ok\r\n';
      this.say = (this.say || '') + a; if (!this.saying) { this.saying = true; const go = () => { const c = this.say[0]; if (!c) { this.saying = false; return; } this.say = this.say.slice(1); this.rp.uart[1].feedByte(c.charCodeAt(0)); al.schedule(86800); }; const al = this.sim.clock.createAlarm(go); al.schedule(2e6); } };
    this.state = '<BASE|base:light|pos:known|az:1.2500|alt:45.1250|' + 'x'.repeat(470) + '|end|>';
  }
  ask(c, ms = 400) { const p = this.mount, from = p.text.length; this.pc.write(p, c); this.run(ms, () => p.text.length > from && p.text.endsWith('#')); return p.text.slice(from); }
  num(c, ms = 400) { const p = this.mount, from = p.text.length; this.pc.write(p, c); this.run(ms, () => p.text.length > from); return p.text.slice(from); }
  client() { for (const c of [':Sg-002*20:00#', ':St+48*50:00#', ':SG+00:00#', ':SC12/24/26#', ':SL21:00:00#']) this.num(c); }
}
const tests = {
  start() {
    const b = new Mount(uf2); b.start();
    check(b.pc.ports.length === 2, `the computer sees two serial ports, after ${b.pc.enumerations} connection(s)`);
    b.pc.askString(2); b.run(20, () => b.pc.state === 'ready'); check(b.pc.strings[2] === 'HEMY v2.1', 'its name: ' + b.pc.strings[2]);
    check(b.ask(':GVP#') === 'On-Step#', 'the mount answers on the first port: ' + b.ask(':GVP#') + ' ' + b.ask(':GVN#'));
    check(b.ra.bad + b.dec.bad === 0 && b.ra.ifcnt > 9 && b.dec.ifcnt > 9, `both drivers have their settings: ${b.ra.ifcnt} and ${b.dec.ifcnt} orders, none wrong`);
    check(b.ra.microsteps === 64 && (b.ra.regs[0] & 0x1C4) === 0x1C0, `64 microsteps, quiet mode, current ${b.ra.regs[0x10].toString(16)}, chopper ${b.ra.regs[0x6C].toString(16)}`);
    check(b.axis1.steps + b.axis2.steps + b.axis1.whileOff + b.axis2.whileOff === 0, 'no step at the start');
    check(!b.brake.some((x) => x[1] === 1), 'the brake stays closed at the start');
    check(b.ask(':GXU1#').indexOf('GF') < 0, 'no fault of the RA driver: "' + b.ask(':GXU1#') + '"');
    fs.mkdirSync(path.dirname(memory), { recursive: true }); fs.writeFileSync(memory, b.fram.data);
  },
  memory() {
    const b = new Mount(uf2, full()); b.start(); b.client(); check(b.num(':SMHEMY home#') === '1', 'a name for the place'); b.run(14000);
    check(b.fram.writes > 100, `the memory is written: ${b.fram.writes} bytes`);
    const c = new Mount(uf2, { fram: b.fram.data }); c.start(); console.log('ready after', Math.round(b.ms), Math.round(c.ms), 'ms');
    check(c.ask(':GM#') === 'HEMYhome#' && c.ask(':Gt#').startsWith('+48*50'), `after a power cut: ${c.ask(':GM#')} ${c.ask(':Gt#')}`);
    const d = new Mount(uf2, full()); d.fram.dead = true; d.start();
    check(d.ask(':GVP#', 1500) === 'On-Step#', `without the memory module the mount still answers, ready after ${Math.round(d.ms)} ms`);
  },
  tracking() {
    const b = new Mount(uf2, full()); b.start(); b.client();
    const t0 = b.ms; check(b.num(':Te#') === '1' && b.ms - t0 < 30, `tracking starts, the answer comes after ${(b.ms - t0).toFixed(1)} ms`); b.run(300);
    const on = b.axis1.changes.filter((x) => x[1]).pop(), open = b.brake.filter((x) => x[1] === 1).pop();
    check(on && open && open[0] - on[0] >= 45, `motor on at ${on && on[0]} ms, brake open at ${open && open[0]} ms`);
    b.run(1500); const p = b.axis1.position, t = b.ms; b.run(3000);
    const rate = Math.abs(b.axis1.position - p) / ((b.ms - t) / 1000) / 24888.889 * 3600;
    check(Math.abs(rate - 15.041) < 0.15, `RA turns at ${rate.toFixed(3)} arcsec/s`);
    check(b.axis2.steps === 0, 'DEC stands still');
    check(b.num(':Td#') === '1', 'tracking stops');
    b.pc.write(b.mount, ':hF#'); b.run(1200);
    const off = b.axis1.changes.filter((x) => !x[1]).pop(), shut = b.brake.filter((x) => x[1] === 0).pop();
    check(off && shut && off[0] - shut[0] >= 145 && off[0] - shut[0] < 260, `brake closed at ${shut && shut[0]} ms, motor off at ${off && off[0]} ms`);
    check(b.axis1.whileOff === 0, 'no step without the motor');
  },
  slew() {
    const b = new Mount(uf2, full()); b.start(); b.client(); b.num(':Te#'); b.run(300);
    b.pc.write(b.mount, ':R9#:Mn#:Mw#'); b.run(3500);
    const p1 = b.axis1.position, p2 = b.axis2.position, t = b.ms; b.axis1.minGap = b.axis2.minGap = 1e18; b.run(1500);
    const s = (b.ms - t) / 1000, v1 = Math.abs(b.axis1.position - p1) / s / 24888.889, v2 = Math.abs(b.axis2.position - p2) / s / 24888.889;
    check(Math.abs(v1 - 1.25) < 0.03 && Math.abs(v2 - 1.25) < 0.03, `both axes together: ${v1.toFixed(3)} and ${v2.toFixed(3)} deg/s, with ${b.ra.microsteps} microsteps`);
    check(b.axis1.minGap > 0.8 * 1e9 / (v1 * 24888.889 / 64 * b.ra.microsteps), `shortest time between two steps ${(b.axis1.minGap / 1000).toFixed(1)} us, mean ${(1e6 / (v1 * 24888.889 / 64 * b.ra.microsteps)).toFixed(1)} us`);
    const from = b.mount.text.length; b.pc.write(b.mount, ':GR#'); const u = b.ms; b.run(300, () => b.mount.text.length > from + 5);
    check(b.mount.text.length > from + 5, `it answers during the move, after ${(b.ms - u).toFixed(1)} ms`);
    b.pc.write(b.mount, ':Q#'); b.run(3000);
    check(b.ra.microsteps === 64 && b.dec.microsteps === 64, 'back to 64 microsteps after the stop');
    const q = b.axis2.position; b.run(500); check(b.axis2.position === q, 'DEC stands still after the stop');
    check(b.ra.bad + b.dec.bad === 0, 'no wrong message to the drivers');
  },
  lost12V() {
    const b = new Mount(uf2, full()); b.start(); b.client(); b.num(':Te#'); b.run(1000);
    b.ra.reset(); const t = b.ms;                      // a dip of the 12 V: the RA driver forgets its settings
    b.run(4000, () => !b.axis1.enabled);
    check(!b.axis1.enabled && b.ms - t < 2500, `RA driver without its settings: motors off after ${Math.round(b.ms - t)} ms`);
    check(b.brake[b.brake.length - 1][1] === 0, 'and the brake is closed');
    b.run(5000); check(b.ra.microsteps === 64, 'the driver has its settings again');
    check(b.num(':Te#') === '1', 'tracking can start again'); b.run(1500); check(b.axis1.enabled, 'and it goes on');
  },
  silent() {
    const b = new Mount(uf2, full()); b.ra.mute = true; b.dec.mute = true; b.start(); b.client();
    b.pc.write(b.mount, ':Te#'); b.run(3000);
    check(b.ask(':GXU1#').indexOf('GF') >= 0, 'drivers that do not answer: fault shown: "' + b.ask(':GXU1#') + '"');
    check(!b.axis1.enabled || b.axis1.steps < 400, `the motors do not run: ${b.axis1.steps} steps, enabled ${b.axis1.enabled}`);
  },
  high() {                                            // the wire is high before the answer, not low, and the clock of the driver is off by 4 %
    const b = new Mount(uf2, full()); for (const d of [b.ra, b.dec]) { d.low = false; d.drift = 1.04; } b.start(); b.run(1500);
    check(b.ask(':GXU1#').indexOf('GF') < 0 && b.ask(':GXU2#').indexOf('GF') < 0, 'the answers are read with a slow clock too');
  },
  base() {
    const b = new Mount(uf2, full()); b.start(); b.heard.length = 0;
    b.pc.dtr(b.polar, true); b.run(30); const from = b.polar.text.length;
    b.pc.write(b.polar, '$BASE?\n'); b.run(200, () => b.polar.text.includes('|end|>'));
    check(b.polar.text.slice(from) === b.state + '\r\n', `the base answers on the second port, ${b.state.length} letters, whole`);
    const s = b.ask(':XBS#'); check(/^\d+,1,\d+,/.test(s), 'the page sees that the computer has the base: ' + s);
    check(b.num(':XBT$R=5.0,0#') === '0', 'an order of the page is refused meanwhile');
    check(b.num(':XBT!#') === '1', 'but its STOP goes'); b.run(30); check(b.heard.includes('!'), 'and arrives');
    b.pc.dtr(b.polar, false); b.run(30); b.heard.length = 0; const n = b.polar.text.length;
    check(b.num(':XBT$R=5.0,0#') === '1', 'port closed: the order of the page goes'); b.run(1500, () => false);
    check(b.heard[0] === '$R=5.0,0', 'and arrives: ' + b.heard.slice(0, 3).join(' '));
    b.ask(':XBS#'); b.run(1300); b.ask(':XBS#'); let t = ''; for (let i = 0; i < 12; i++) { const r = b.ask(`:XBR${i}#`); t += r.slice(0, -1); if (r === '#' || r === '') break; }
    check(t === b.state, `the page reads the whole state of the base, ${t.length} letters`);
    check(b.ask(':XBP#').startsWith('<Idle|MPos:123.00,-45.00'), 'and its position');
    check(b.polar.text.length === n, 'nothing of it comes out of the closed port');
  },
  wifi() {
    const b = new Mount(uf2, full()); b.start(); b.wifi = '';
    check(b.baud[0] === 9600 || Math.abs(b.baud[0] - 9600) < 30, `Wi-Fi module at ${b.baud[0]} baud`);
    b.uart(0, ':GVP#'); b.run(300, () => b.wifi.endsWith('#')); check(b.wifi === 'On-Step#', 'the mount answers to the Wi-Fi module: ' + b.wifi);
    b.wifi = ''; b.uart(0, ':SB0#'); b.run(600, () => b.baud[0] > 100000); b.run(50); check(b.wifi.startsWith('1') && b.baud[0] > 114000, `the module changes the speed: ${b.baud[0]} baud`);
    b.wifi = ''; b.uart(0, ':GVN#'); b.run(300, () => b.wifi.endsWith('#')); check(b.wifi === '10.25i#', 'and it still answers: ' + b.wifi);
  },
  hang() {                                            // the program hangs in a slew: no more steps, brake closed, then the chip restarts
    for (const inside of [false, true]) {             // in the program itself, then inside of an interrupt: nothing runs any more
      const b = new Mount(uf2, full()); let at = 0; const w = b.rp.peripherals[0x40058]; w.onWatchdogTrigger = () => { if (!at) at = b.ms; w.alarm.enable = false; w.timer.enable = false; };
      b.start(); b.client(); b.num(':Te#'); b.run(9500); check(!at, 'the watchdog is quiet in normal use');
      b.pc.write(b.mount, ':RS#:Mn#'); b.run(1500); b.run(50, () => (b.rp.core.IPSR !== 0) === inside); check((b.rp.core.IPSR !== 0) === inside, inside ? 'the program hangs inside of an interrupt' : 'the program hangs in a slew');
      b.rp.writeUint16(0x20041f00, 0xe7fe); b.rp.core.PC = 0x20041f00; const t = b.ms, n = b.brake.length;
      b.run(9000, () => at); const last = b.axis2.last / 1e6 - t, shut = b.brake.slice(n).filter((x) => x[1] === 0)[0];
      check(last < 600 && (inside || last > 300), `the last step after ${Math.max(0, last / 1000).toFixed(2)} s, the motors still hold`);
      if (!inside) check(shut && shut[0] - t > 6500 && b.axis1.enabled && at - shut[0] > 500, `the brake closes after ${shut && ((shut[0] - t) / 1000).toFixed(1)} s, with the motor still on`);
      check(at && at - t > 7000 && at - t < 8600, `restart after ${((at - t) / 1000).toFixed(1)} s`);
    }
  },
  deaf() {                                            // the computer takes no answer any more, but goes on asking: the mount still obeys, and STOP too
    const b = new Mount(uf2, full()), w = b.rp.peripherals[0x40058]; let at = 0; w.onWatchdogTrigger = () => { at = at || b.ms; w.alarm.enable = false; w.timer.enable = false; };
    b.start(); b.client(); b.num(':Te#'); b.run(1500); b.pc.deaf = b.mount; b.pc.write(b.mount, ':R9#:Mn#:Mw#'); b.run(2500);
    for (let i = 0; i < 60; i++) { b.pc.write(b.mount, ':GVP#'); b.run(20); }
    b.pc.write(b.mount, ':Q#'); b.run(3000); const s = b.axis2.steps; b.run(500); check(b.axis2.steps === s && b.axis1.enabled, `60 answers that nobody reads, then STOP: DEC stands still, ${b.axis2.steps - s} steps`);
    b.run(6000); check(!at, 'no restart'); b.pc.deaf = null; b.pc.hearAgain(); b.run(50); b.mount.text = ''; b.num(':GVP#'); b.run(20); check(b.mount.text.endsWith('On-Step#'), 'it answers again when the computer reads again');
  },
  no_dtr() {                                          // a program that opens a port without the signal DTR
    const b = new Mount(uf2, full()); b.start(); b.pc.dtr(b.mount, false); b.run(20); check(b.ask(':GVP#') === 'On-Step#', 'the mount answers without DTR');
    b.pc.write(b.polar, '?\n'); b.run(100); check(b.polar.text.includes('MPos:123'), 'the base answers without DTR'); check(b.num(':XBT$R=5.0,0#') === '0', 'the computer has the base');
    b.run(11000); b.ask(':XBS#'); check(b.num(':XBT$R=5.0,0#') === '1', 'the page has it back 10 s after the last word of the computer');
  },
  touch() {                                           // a program opens the port at 1200 baud and closes it: other boards restart then. Not this one, with its motors on
    const b = new Mount(uf2, full()), w = b.rp.peripherals[0x40058]; let at = 0; w.onWatchdogTrigger = () => { at = at || b.ms; w.alarm.enable = false; w.timer.enable = false; };
    b.start(); b.client(); b.num(':Te#'); b.run(1500); b.pc.baud(b.mount, 1200); b.run(20); b.pc.dtr(b.mount, false); b.run(500); check(!at && b.axis1.enabled, 'the port closed at 1200 baud: the mount goes on');
    b.pc.dtr(b.mount, true); b.run(20); check(b.ask(':GVP#') === 'On-Step#', 'and answers');
  },
  reset() {                                           // restart asked in the middle of a slew: first a normal stop. One last microstep may come while the brake closes
    const b = new Mount(uf2, full()), w = b.rp.peripherals[0x40058]; let at = 0; w.onWatchdogTrigger = () => { at = at || b.ms; w.alarm.enable = false; w.timer.enable = false; };
    b.start(); b.client(); b.num(':Te#'); b.run(1500); b.pc.write(b.mount, ':R9#:Mn#:Mw#'); b.run(3000); const n = b.brake.length; b.pc.write(b.mount, ':ERESET#'); b.run(9000, () => at);
    const shut = b.brake.slice(n).filter((x) => x[1] === 0)[0], last = Math.max(b.axis1.last, b.axis2.last) / 1e6, off = b.axis1.changes.filter((x) => !x[1]).pop();
    check(shut && at && last < shut[0] + 10 && off[0] - shut[0] > 145 && at > off[0], `last step ${last.toFixed(0)} ms, brake closed ${shut && shut[0]} ms, motor off ${off && off[0]} ms, restart ${at.toFixed(0)} ms`);
  },
  align() {                                           // the longest calculation of the program, a model of the sky on six stars
    const b = new Mount(uf2, full()), w = b.rp.peripherals[0x40058]; let at = 0, fed = 0, gap = 0; w.onWatchdogTrigger = () => { at = at || b.ms; w.alarm.enable = false; w.timer.enable = false; };
    b.start(); b.client(); b.num(':Te#'); b.run(1500); const o = w.writeUint32.bind(w); w.writeUint32 = (a, v) => { if (a === 4) { if (fed) gap = Math.max(gap, b.ms - fed); fed = b.ms; } o(a, v); };
    const two = (t) => [t / 3600 | 0, (t / 60 | 0) % 60, t % 60].map((x) => String(x).padStart(2, '0')), hms = (h) => two(Math.round(h * 3600)).join(':'), dms = (d) => { const [x, y, z] = two(Math.round(d * 3600)); return `+${x}*${y}:${z}`; };
    let r = b.num(':SX09,0#'); for (const [h, d, s] of [[20, 10, 1], [21, 45, 1], [23, 60, 1], [1, 20, -1], [2.5, 50, -1], [4, 35, -1]]) for (const c of [`A,${hms(h)}`, `B,${dms(d)}`, `C,${hms(h + 0.02)}`, `D,${dms(d - 0.15)}`, `E,${s}`]) r += b.num(`:SX0${c}#`);
    r += b.num(':SX09,1#'); check(/^1+$/.test(r), 'six stars: ' + r); b.run(9000, () => at); check(!at && gap < 1500, `the program is never silent for more than ${(gap / 1000).toFixed(2)} s`);
  },
  signs() {                                           // the base stops when the mount says nothing for 100 ms: what is the longest silence of a mount that works?
    const b = new Mount(uf2, full()); b.start(); b.client(); b.num(':Te#'); let first = 0;
    const longest = (what, wanted) => {
      let gap = 0, at = 0; for (let i = first + 1; i < b.signs.length; i++) { const g = b.signs[i][0] - b.signs[i - 1][0]; if (g > gap) { gap = g; at = b.signs[i][0]; } }
      const n = b.signs.length - first, kinds = [...new Set(b.signs.slice(first + 1).map((x) => x[1]))].join(' '); first = b.signs.length - 1;
      check(gap < 50 && n > 20 && kinds === wanted, `${what}: ${n} signs (${kinds}), never more than ${gap.toFixed(1)} ms between two`);
    };
    b.run(200); first = b.signs.length - 1; b.run(1500); longest('tracking', '1');
    for (const c of [':GR#', ':GD#', ':GU#', ':GVP#', ':GXE0#', ':Gm#', ':SX93,3#', ':SG+00:00#', ':Sg-002*20:00#', ':St+48*50:00#']) b.ask(c, 60); b.run(1500); longest('questions, and settings written to the memory', '1');
    b.pc.write(b.mount, ':R9#:Mn#:Mw#'); b.run(40); first = b.signs.length - 1; b.run(2500); longest('both axes at full speed', '2');
    b.pc.write(b.mount, ':Q#'); b.run(2500); first = b.signs.length - 1; b.run(600); longest('after the stop', '1');
  },
  flood() {                                           // the base talks without a pause during a goto by hand: no byte lost, no step late
    const b = new Mount(uf2, full()); b.start(); b.client(); b.num(':Te#'); b.pc.dtr(b.polar, true); b.run(300);
    const text = Array.from({ length: 23000 }, (_, i) => 33 + i % 90), from = b.polar.text.length; let i = 0;
    const al = b.sim.clock.createAlarm(() => { if (i < text.length) { b.rp.uart[1].feedByte(text[i++]); al.schedule(86806); } }); al.schedule(1000);
    b.pc.write(b.mount, ':R9#:Mn#:Mw#'); b.run(1400); b.axis1.minGap = 1e18; b.run(700); const v = b.axis1.minGap / 1000;
    check(b.ask(':GVP#') === 'On-Step#', 'the mount answers meanwhile'); b.pc.write(b.mount, ':Q#');
    const got = b.polar.text.slice(from); let ok = got.length > 20000; for (let k = 0; k < got.length && ok; k++) ok = got.charCodeAt(k) === text[k];
    check(ok, `${got.length} letters of the base in a row, all right`); check(v > 110, `steps of RA never closer than ${v.toFixed(1)} us, for 128.6 at 1.25 deg/s`);
  },
  answers() {                                         // every question of KStars and of the web page: the same shape of answer as the simulated mount
    const b = new Mount(uf2, full()); b.start(); b.client(); b.num(':Te#'); b.run(1400);
    // not compared: "e" = the place comes from the memory, "ST" = the driver of the test always says that it stands still
    const shape = (s) => s.replace(/^(N[a-z]*)e/, '$1').replace(/^ST,/, ',').replace(/^[A-Z][a-z]{2} +[0-9]+ [0-9]{4}#$/, 'date#').replace(/[+-]/g, '+').replace(/[0-9]+/g, '0'); let n = 0; const bad = [];
    for (const l of fs.readFileSync(path.join(__dirname, 'answers.txt'), 'latin1').split('\n')) {
      if (!l) continue; const [q, want] = l.split('\t'), got = b.ask(q, 60); n++;
      if (shape(got) !== shape(want)) bad.push(`${q} ${got || 'nothing'} instead of ${want || 'nothing'}`);
    }
    check(!bad.length, `${n} questions, ${bad.length} answers of another shape${bad.map((x) => '\n        ' + x).join('')}`);
  },
  update() {                                          // the board becomes a USB drive: before that, brake closed and motors off
    const b = new Mount(uf2, full()), w = b.rp.peripherals[0x40058]; let at = 0, magic = 0;
    w.onWatchdogTrigger = () => { if (!at) { at = b.ms; magic = w.scratchData[4] >>> 0; } w.alarm.enable = false; w.timer.enable = false; };
    b.start(); b.client(); b.num(':Te#'); b.run(400); check(b.axis1.enabled, 'the mount tracks'); b.pc.write(b.mount, ':EUPDATE#'); b.run(5000, () => at);
    const off = b.axis1.changes.filter((x) => !x[1]).pop(), shut = b.brake.filter((x) => x[1] === 0).pop();
    check(off && shut && off[0] - shut[0] > 145 && off[0] - shut[0] < 170 && at > off[0], `brake closed at ${shut && shut[0]} ms, motor off at ${off && off[0]} ms, restart at ${at.toFixed(0)} ms`);
    check(magic === 0xb007c0d3, 'the start program of the chip has the order to become a USB drive');
  },
  reads_nothing() {                                   // a program that opens the port and never reads must not stop the mount
    const b = new Mount(uf2, full()); b.start(); b.client(); b.num(':Te#'); b.run(1500);         // tracking starts within one second
    b.pc.usb.onEndpointWrite = () => {};
    const s = b.axis1.steps; b.run(3000); check(b.axis1.steps - s > 280, `tracking goes on: ${b.axis1.steps - s} steps in 3 s`);
  },
};
if (only) tests[only](); else {
  // one process for each, six at the same time
  const { spawn } = require('child_process'); const names = Object.keys(tests); let left = names.length;
  const next = () => { const n = names.shift(); if (!n) return; let out = ''; const p = spawn(process.execPath, [__filename, uf2, n]); p.stdout.on('data', (d) => out += d); p.stderr.on('data', (d) => out += d);
    p.on('close', (code) => { console.log(`--- ${n}`); console.log(out.trim()); if (code) failed++; if (!--left) { console.log(failed ? `${failed} test(s) FAILED` : 'all passed', Math.round((Date.now() - t0) / 1000) + ' s'); process.exit(failed ? 1 : 0); } if (n === 'start') for (let i = 0; i < 6; i++) next(); else next(); }); };
  names.splice(names.indexOf('start'), 1); names.unshift('start'); next();
}
if (only) process.exit(failed ? 1 : 0);
