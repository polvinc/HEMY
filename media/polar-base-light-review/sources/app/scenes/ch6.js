// Chapter 6, first part: the finite element model, how the base bends, which part is the softest
import * as T from 'three';
import { C, COL, BODY, fr } from '../lib.js';
const GAIN = 250, AS = 206265, NM = '\u00a0N·m', NR = '\u00a0N·m/rad';          // exaggeration of the shapes; arcsec in one radian; units
const add = (a, b, k = 1) => a.map((v, i) => v + k * b[i]), cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const L48 = 48 * Math.PI / 180, X = [1, 0, 0], N = [0, -Math.sin(L48), Math.cos(L48)], U = [0, Math.cos(L48), Math.sin(L48)];
const at = (n, u, x = 0) => [x, 27 + n * N[1] + u * U[1], 48 + n * N[2] + u * U[2]], FL = at(26, 7);                 // point of the tilt plate at 48 degrees; middle of the flange
const PADS = [[0, 20], [0, -20], [6.75, 11.69], [-6.75, 11.69], [6.75, -11.69], [-6.75, -11.69]];                   // the six screws of the flange: x, n from the RA axis
// 0 to 1, smoothly, when the fraction f of sentence i is reached
const when = (c, i, f, d = .8) => c.ease((c.t - c.at(i) - f * (c.end(i) - c.at(i))) / d);
const cam = (c, L) => L.reduce((a, [k, b]) => a ? Object.fromEntries(Object.keys(a).map(q => [q, c.lerp(a[q], b[q] ?? a[q], k)])) : b, null);
// body colours for the names of the finite element parts
const PIN = COL.steel, PART = { foot: '#6b7580', B01: COL.fix, B02: COL.az, B03W: COL.az, B03E: COL.az, B04: COL.tilt, B05: COL.yoke, B06: COL.rod, screw: COL.rod, stack: COL.wheel, post: '#c4cad1', pinPW: PIN, pinPE: PIN, pinBW: PIN, pinBE: PIN, pinAW: PIN, pinAE: PIN };
const mix = (a, b, k) => '#' + [1, 3, 5].map(i => Math.round(parseInt(a.slice(i, i + 2), 16) * (1 - k) + parseInt(b.slice(i, i + 2), 16) * k).toString(16).padStart(2, '0')).join('');

// ---- finite element picture with my own colours and opacities: the engine paints movement and stress only.
// look(name): {c: colour, none = colours of the movement; o: opacity; mesh: opacity of the mesh}. load: 0 to 1. rest: opacity of the outline at rest, of the parts rests(name)
let look = null; const mats = {}, own = (m0, c, o) => mats[c + o.toFixed(2)] ||= (() => { const m = new T.MeshStandardMaterial({ color: c || '#ffffff', roughness: .55, metalness: .08, transparent: o < .995, opacity: o, depthWrite: o > .5, polygonOffset: true, polygonOffsetFactor: 3, polygonOffsetUnits: 3 }); if (!c) { m.onBeforeCompile = m0.onBeforeCompile; m.side = T.DoubleSide; } return m; })();
function hook(W, key) {
  const f = W.FE[key]; if (f.hooked) return f; f.hooked = true;
  for (const a of f.L) {
    let m0 = a.m.material; Object.defineProperty(a.m, 'material', { configurable: true, enumerable: true, get: () => { const q = look && look(a.name); return q && (q.c || (q.o ?? 1) < .995) ? own(m0, q.c || '', q.o ?? 1) : m0; }, set: v => { m0 = v; } });
    a.wire = new T.Mesh(a.g, new T.MeshBasicMaterial({ color: '#1b2530', wireframe: true, transparent: true })); a.wire.visible = a.wire.frustumCulled = false; a.m.add(a.wire);
    const g = new a.lg.constructor(), m = a.ln.material.clone(); g.setPositions(a.eb); m.color.set('#5a6775'); m.depthTest = false; m.linewidth = 2.2; m.resolution.copy(a.ln.material.resolution); a.rest = new a.ln.constructor(g, m); a.rest.visible = a.rest.frustumCulled = false; a.rest.renderOrder = 500; f.gr.add(a.rest);
  }
  return f;
}
function feDraw(W, { key = 'alt48', load = 0, max = .07, look: lk = () => ({}), rest = 0, rests = n => n === 'post', lines = 1, ...o }) {
  const f = hook(W, key), lm = f.L[0].ln.material, lo = lm.opacity, sig = [rest, lines]; look = lk; lm.opacity = lo * lines;
  for (const a of f.L) { const q = lk(a.name); a.wire.visible = (q.mesh || 0) > .02; a.wire.material.opacity = q.mesh || 0; a.rest.visible = rest > .02 && rests(a.name); a.rest.material.opacity = rest; a.m.castShadow = (q.o ?? 1) > .6; sig.push(q.c, q.o, q.mesh); }
  W.draw({ base: false, floor: false, fe: { key, scale: GAIN, unit: load, max, hide: n => (lk(n).o ?? 1) < .02, sig }, ...o });
  look = null; lm.opacity = lo; for (const a of f.L) { a.wire.visible = a.rest.visible = false; a.m.castShadow = true; }
}
// movement of the mount flange as a rigid disc for the full load, least squares on its nodes: t (mm), w (rad)
const fits = {}; function flange(W, key) {
  if (fits[key]) return fits[key]; const a = W.FE[key].L.find(q => q.name === 'post'), P = [], D = []; for (let i = 0; i < a.v.length; i += 3) { const q = add([a.v[i], a.v[i + 1], a.v[i + 2]], FL, -1), h = q[1] * U[1] + q[2] * U[2]; if (h > 1 && h < 19.01) { P.push(q); D.push([a.u[i], a.u[i + 1], a.u[i + 2]]); } }
  const mean = L => L.reduce((s, p) => add(s, p, 1 / L.length), [0, 0, 0]), pm = mean(P), dm = mean(D), I = new Array(9).fill(0); let b = [0, 0, 0];
  P.forEach((p, i) => { const q = add(p, pm, -1), r = q[0] ** 2 + q[1] ** 2 + q[2] ** 2; b = add(b, cross(q, D[i])); for (let j = 0; j < 3; j++) for (let k = 0; k < 3; k++) I[3 * j + k] += (j === k ? r : 0) - q[j] * q[k]; });
  const w = new T.Vector3(...b).applyMatrix3(new T.Matrix3().set(...I).invert()).toArray(); return fits[key] = { w, t: add(dm, cross(w, pm), -1) };
}
const moved = (W, key, p, k) => { const f = flange(W, key); return add(p, add(f.t, cross(f.w, add(p, FL, -1))), GAIN * k); };        // point of the flange body, in the exaggerated picture
function bent(W, key, name, p, k) { const a = W.FE[key].L.find(q => q.name === name); let b = 1e9, j = 0; for (let i = 0; i < a.v.length; i += 3) { const d = (a.v[i] - p[0]) ** 2 + (a.v[i + 1] - p[1]) ** 2 + (a.v[i + 2] - p[2]) ** 2; if (d < b) { b = d; j = i; } } return add(p, [a.u[j], a.u[j + 1], a.u[j + 2]], GAIN * k); }
// axis of the flange at rest (dashed) and bent, and the way between them
function axes(W, ui, key, k, a, len = 122) { const q = add(FL, U, len), m = moved(W, key, q, k); ui.line3(add(FL, U, 12), q, { a, c: C.soft, w: 3, dash: '10 9' }); ui.line3(moved(W, key, add(FL, U, 12), k), m, { a, c: C.ink, w: 4 }); const A = W.project(q), B = W.project(m); if (Math.hypot(A[0] - B[0], A[1] - B[1]) > 26) ui.arrow(...A.slice(0, 2), ...B.slice(0, 2), { a, c: C.ink, w: 4 }); return [A, B]; }
// scale of the colours of the movement: the same 12 bands as the engine
const RAMP = [[.16, .27, .62], [.16, .58, .78], [.55, .78, .47], [.97, .80, .28], [.82, .19, .13]], ramp = t => { const i = Math.min(3, Math.floor(t * 4)), k = t * 4 - i; return `rgb(${RAMP[i].map((v, j) => Math.round(255 * (v + (RAMP[i + 1][j] - v) * k))).join(',')})`; };
function scale(ui, x, y, h, max, a) { ui.text(x - 2, y - 54, 'Déplacement', { a, size: 24, w: 'd', fill: C.soft }); ui.text(x - 2, y - 24, 'calculé, en mm', { a, size: 24, fill: C.soft }); for (let i = 0; i < 12; i++) ui.rect(x, y + h - (i + 1) * h / 12, 30, h / 12 + .6, { a, fill: ramp(i / 11), r: 0 }); [0, .5, 1].forEach(k => ui.text(x + 42, y + h - k * h + 9, fr(k * max, k ? (k === .5 ? 3 : 2) : 0), { a, size: 24, fill: C.soft })); }
// contact of the flange, to scale: round the six screws, or everywhere. s: pixels for 1 mm
function contact(ui, x, y, s, full, a) { ui.circle(x, y, 32 * s, { a, c: C.soft, w: 2.5, fill: full ? C.blue : '#e9edf1' }); for (const [u, n] of PADS) { if (!full) ui.circle(x + u * s, y - n * s, 5.5 * s, { a, c: 'none', w: 0, fill: C.blue }); ui.circle(x + u * s, y - n * s, 2.5 * s, { a, c: '#fff', w: 1.6, fill: C.soft }); } }
const tick = (ui, x, y, w, h, title, c, a) => { ui.rect(x, y, w, h, { a, sh: 1 }); ui.rect(x, y + 14, 6, h - 28, { a, fill: c, r: 3 }); ui.text(x + 26, y + 46, title, { a, size: 27, w: 'b', fill: c }); };        // empty card with a title
// card that grows when a line comes in. L: [text, opacity, number of printed lines]
function grow(ui, x, y, w, title, L, c, a) { const h = 72 + L.reduce((s, [, q, n = 1]) => s + q * (n * 34 + 9), 0) + 10; tick(ui, x, y, w, h, title, c, a); let ty = y + 92; for (const [t, q, n = 1] of L) { ui.text(x + 26, ty, t, { a: a * Math.max(0, 3 * q - 2), size: 26, max: w - 48, lh: 1.3 }); ty += q * (n * 34 + 9); } return y + h; }
// the couple on the flange: red arc that follows the picture. to: direction in which the pole side of the axis goes; lab: place of the figure from the head, pixels
function couple(W, ui, key, k, to, M, a, lab, r = 47) { const m = p => moved(W, key, p, k), o = add(FL, U, 64), c = m(o), d = v => add(m(add(o, v)), c, -1); ui.arc3(c, d(U), d(to), r, -58, 58, { a, w: 8 }); const q = W.project(add(add(c, d(U), r * .53), d(to), r * .85)); ui.text(q[0] + lab[0], q[1] + lab[1], fr(M) + NM, { a, size: 32, w: 'b', fill: C.red, anchor: lab[0] < 0 ? 'end' : 'middle', halo: 8 }); }
const EAST = n => /^B03E|^pin[PB]E/.test(n);                                                                         // the east cheek and its two cone screws
const TURN = { alt48: 4.53, side48: 5.08 };                                                                           // arcsec for 1 N.m, flange on its six screws (dossier)
// figures that follow the load, and the big result
function result(ui, c, key, k, title, extra, i, f) { const a = c.on(0), z = when(c, i, f), M = 70 * k, y = grow(ui, 70, 190, 560, title, [['Couple sur la bride : **' + fr(M) + NM + '**', 1], ['Rotation calculée : **' + fr(M * TURN[key] / 60, 1) + '′** (minutes d’arc)', 1], ...extra], C.red, a); const b = Math.min(1, 3 * z); ui.rect(70, y + 18, 560, 116, { a: b, fill: C.ink, sh: 1 }); ui.text(98, y + 96, fr(TURN[key], 1) + '″', { a: b, size: 66, w: 'b', fill: '#fff' }); ui.text(250, y + 68, 'par N·m', { a: b, size: 30, w: 'd', fill: '#fff' }); ui.text(250, y + 104, '″ : seconde d’arc', { a: b, size: 24, fill: '#c9d3de' }); return y + 134 * z; }
// what the exaggerated picture says: scale of the shape, axis at rest, true angle. lab: place of the angle from the middle of the arrow, pixels
function legend(ui, key, k, cx, cy, [A, B], side, lab) { ui.chip(cx, cy, 'Mouvement grossi 250 fois', { c: C.orange, size: 25 }); ui.text(A[0] + side * 14, A[1] + 8, 'Au repos', { size: 24, fill: C.soft, anchor: side < 0 ? 'end' : 'start', halo: 6 }); ui.text((A[0] + B[0]) / 2 + lab[0], (A[1] + B[1]) / 2 + lab[1], 'Calcul : ' + fr(70 * k * TURN[key] / 60, 1) + '′', { a: Math.min(1, k * 3), size: 30, w: 'b', anchor: lab[0] ? 'start' : 'middle', halo: 8 }); }
const bar = (ui, x, y, w, c, a, h = 28) => ui.rect(x, y, Math.max(0, w), h, { a, fill: c, r: 5 });
// shares of the movement of the flange, %, at 48 degrees: name, parts, colour of the bar, in altitude, to the side (0: less than 1)
const SHARE = [['Plateau basculant', /^B04/, C.tilt, 43, 63], ['Deux joues', /^B03/, C.az, 14, 12], ['Étrier', /^B05/, C.yoke, 11, 0], ['Tige filetée', /^screw/, C.rod, 9, 2], ['Deux plaques', /^B0[12]/, C.fix, 8, 2], ['Appui de la bride', /^post/, '#1d8a93', 6, 18], ['Barre', /^B06/, '#c99a2e', 4, 0], ['Vis pointeau', /^pin/, '#5b6570', 4, 3], ['Écrou et butée', /^stack/, C.wheel, 1, 0]];

export default {
  // the real base becomes its finite element model; then what is held, glued and touched; then the couple on the flange
  modele(c, W, ui) {
    const go = when(c, 0, .18, 2.2), pads = when(c, 1, .56, 1.8), k2 = c.p(2, 0, 2.2), seen = pads * (1 - k2);
    feDraw(W, { base: go < .99, show: p => !p.kit, paint: p => ({ c: BODY(p), o: 1 - go }), lines: go, look: n => ({ c: PART[n], o: go < .01 ? 0 : n === 'post' ? go * (1 - .78 * seen) : 1, mesh: .3 * go * (n === 'post' ? 1 - seen : 1) }),
      cam: cam(c, [[1, { at: [0, 15, 84], az: 42, el: 16, h: 250, lens: 9, shift: [330, 56] }], [c.ease(c.u(0)), { az: 54, el: 13 }], [c.p(1, 0, 1.8), { az: 62, el: 6 }], [pads, { az: 138, el: 27, shift: [300, 56] }], [k2, { az: 80, el: 6, shift: [330, 56] }]]) });
    ui.tag(at(26, 85, -20), 1010, 290, 'Monture : un simple bloc', { a: when(c, 0, .3) * c.on(0, 0), c: C.soft }); ui.tag([47.5, 27, 48], 1700, 880, 'Pointes', { a: when(c, 0, .72) * c.on(0, 0), c: C.soft }); ui.tag(W.S(0, 42, 2), 880, 560, 'Tige', { a: when(c, 0, .85) * c.on(0, 0), c: C.rod });
    // held by the tripod
    const g = c.on(1) * (1 - seen), l = W.project([0, 0, -2]), px = Math.abs(W.project([0, 37, -2])[0] - l[0]), gy = Math.max(...[-37, 37].map(x => W.project([x, 0, -2])[1])) + 3; ui.ground(l[0] - px - 14, gy, 2 * px + 28, { a: g, c: C.ink }); ui.text(l[0] + px + 34, gy + 12, 'Trépied : fixe', { a: g, size: 26, w: 'd' });
    // glued contacts, on the east side
    const q = when(c, 1, .24) * Math.max(0, 1 - 2 * pads); for (const p of [[47.5, -12, 18], [47.5, 30, 18], [47.5, -55, 38], [48.5, 8, 8], [26, -32, 101.5]]) ui.dot3(p, { a: q, c: C.ink, r: 10 }); ui.tag([47.5, 27, 48], 1680, 760, 'Contacts soudés', { a: q });
    for (const [x, n] of PADS) ui.poly(Array.from({ length: 28 }, (_, i) => W.project(at(26 + n + 5.5 * Math.sin(i * Math.PI / 14), 7.1, x + 5.5 * Math.cos(i * Math.PI / 14)))), { a: seen, fill: C.blue, fo: .85, c: '#fff', w: 2, close: 1 }); ui.tag(at(6, 7.1, -3), 1668, 800, 'Appui : 6 pastilles de 11\u00a0mm', { a: Math.max(0, 2 * seen - 1), c: C.blue });
    couple(W, ui, 'alt48', 0, N, 70, k2, [-18, -4]);
    let y = grow(ui, 70, 190, 590, 'Le modèle, à 48°', [['Maillage : **90\u202f648** nœuds', when(c, 0, .22)], ['Aluminium : module de **69\u202f000\u00a0MPa**', when(c, 0, .5)], ['Acier (pointes, tige) : **206\u202f000\u00a0MPa**', when(c, 0, .72)]], C.blue, c.on(0));
    y = grow(ui, 70, y + 22, 590, 'Hypothèses', [['Trépied **rigide** : favorable', 1], ['Contacts **soudés** : favorable', when(c, 1, .24)], ['Monture : appui autour de ses **6 vis** seulement : {red:défavorable}', when(c, 1, .56), 2]], C.orange, c.on(1));
    const a = c.on(2), y0 = y + 22, s = 5.2, z = c.p(2, .3, 1.4), r = when(c, 2, .42); tick(ui, 70, y0, 590, 158 + 84 * r, 'Couple sur la bride', C.red, a); ui.text(96, y0 + 92, 'Calcul', { a, size: 25 }); bar(ui, 96, y0 + 104, 70 * s * z, C.red, a); ui.text(96 + 70 * s * z + 14, y0 + 128, fr(70 * z) + NM, { a, size: 28, w: 'b' });
    ui.text(96, y0 + 172, 'Service, au pire : poids 30 + rafale 7', { a: r, size: 25 }); bar(ui, 96, y0 + 184, 30 * s * r, C.soft, r); bar(ui, 96 + 30 * s * r + 2, y0 + 184, 7 * s * r, C.orange, r); ui.text(96 + 37 * s * r + 16, y0 + 208, '37' + NM, { a: r, size: 28, w: 'b' });
  },
  // the couple in altitude goes up and down three times, then the model stays bent: what the model forgets, and the goal
  defalt(c, W, ui) {
    const k = .5 - .5 * Math.cos(c.u(0) * Math.PI * 3), m = c.p(1, 0, 2.4), K1 = 'alt48';
    feDraw(W, { load: k, cam: cam(c, [[1, { at: [0, 15, 88], az: 90, el: 0, h: 262, lens: 5, shift: [215, 86] }], [m, { az: 48, el: 15, shift: [255, 84] }]]), look: n => n === 'post' ? { c: PART.post } : { o: EAST(n) ? c.lerp(.35, 1, m) : 1 }, rest: .4 });
    couple(W, ui, K1, k, N, 70 * k, (1 - m) * Math.min(1, 8 * k), [-18, -4]); legend(ui, K1, k, 1400, 1016, axes(W, ui, K1, k, 1), 1, [22, -14]); scale(ui, 1690, 420, 420, .07, 1); result(ui, c, K1, k, 'Cas 1 : moment en altitude', [], 0, .7);
    // not in the model
    const f = [.02, .1, .2].map(q => when(c, 1, q)); ui.tag(bent(W, K1, 'stack', W.S(-4, 13, 3), k), 745, 640, 'Filet', { a: f[0], c: C.rod }); ui.tag(bent(W, K1, 'stack', W.S(-8, 6.5, 4), k), 745, 740, 'Aiguilles', { a: f[1], c: C.wheel }); ui.tag(bent(W, K1, 'pinPE', [47.5, 27, 48], k), 1610, 900, 'Cônes', { a: f[2] });
    const y = 520, a = c.on(1), s = 74, x = 96 + AS / 50000 * s, r = when(c, 1, .3, 1.2), n = when(c, 1, .56), g = when(c, 1, .74), t3 = q => Math.max(0, 3 * q - 2); tick(ui, 70, y, 560, 162 + 112 * r + 48 * n + 152 * g, 'Rotation pour 1 N·m', C.orange, a);
    ui.text(96, y + 98, 'Modèle', { a, size: 25 }); bar(ui, 96, y + 110, 4.53 * s, C.blue, a); ui.text(96 + 4.53 * s + 14, y + 134, '4,5″', { a, size: 28, w: 'b' });
    ui.text(96, y + 184, 'Avec filet, aiguilles et cônes', { a: t3(r), size: 25 }); bar(ui, 96, y + 196, 4.53 * s, C.blue, t3(r)); bar(ui, 96 + 4.53 * s + 2, y + 196, .55 * s, C.orange, t3(r)); ui.text(96 + 5.1 * s + 14, y + 220, '≈ 5″', { a: t3(r), size: 28, w: 'b' }); ui.text(96, y + 254, '{orange:En orange : estimé à la main}', { a: t3(r), size: 24 });
    ui.text(96, y + 304, 'Raideur : ≈ **40\u202f000' + NR + '**', { a: t3(n), size: 28 });
    ui.text(96, y + 360, 'Objectif : 50\u202f000' + NR, { a: t3(g), size: 25 }); bar(ui, 96, y + 372, AS / 50000 * s, C.green, t3(g)); ui.text(x + 14, y + 396, '4,1″', { a: t3(g), size: 28, w: 'b' }); for (const q of [104, 190, 366]) for (const [col, w] of [['#fff', 9], [C.green, 5]]) ui.line(x, y + q, x, y + q + 40, { a: t3(g), c: col, w }); ui.text(96, y + 446, '{red:**Objectif non tenu**}', { a: when(c, 1, .9), size: 28 });
  },
  // the couple to the side, as a telescope that hangs out; the two points carry it; then the contact of the flange
  deflat(c, W, ui) {
    const k = .5 - .5 * Math.cos((c.u(0) + 2 * c.u(1)) * Math.PI), K2 = 'side48', p2 = c.on(1, 1) * Math.min(1, 8 * k);
    feDraw(W, { key: K2, load: k, cam: { at: [0, 15, 88], az: 8, el: 40, h: 290, lens: 5, shift: [215, 62] }, look: n => n === 'post' ? { c: PART.post } : {}, rest: .4 });
    couple(W, ui, K2, k, X, 70 * k, Math.min(1, 8 * k), [0, 56]); legend(ui, K2, k, 1500, 1016, axes(W, ui, K2, k, 1), -1, [0, -36]); scale(ui, 1690, 420, 420, .07, 1);
    const y = result(ui, c, K2, k, 'Cas 2 : moment sur le côté', [['Écart des deux pointes : **70\u00a0mm**', when(c, 1, .08)], ['Raideur : **40\u202f700' + NR + '**, sans la souplesse des cônes', when(c, 1, .6), 2], ['Objectif de 50\u202f000 : {red:**non tenu**}', when(c, 1, .84)]], 1, .3) + 20;
    // the two points: the plate pushes one down, and pulls the other up
    for (const [x, u, n] of [[41, 1, 'Pointe est'], [-41, -1, 'Pointe ouest']]) { const o = bent(W, K2, x > 0 ? 'pinPE' : 'pinPW', [x, 27, 48], k), e = add(o, U, 34), f = add(o, U, 4), q = W.project(e); ui.arrow3(...(u > 0 ? [e, f] : [f, e]), { a: p2, w: 9 }); ui.dot3(o, { a: p2, r: 9 }); ui.text(q[0] + u * 16, q[1] + 14, n, { a: p2, size: 25, w: 'd', anchor: u > 0 ? 'start' : 'end', halo: 6 }); }
    // why: the weight hangs out to the side
    const a = c.on(0, 1); tick(ui, 70, y, 560, 360, 'Télescope sur le côté, vu du sud', C.soft, a);
    ui.group(a, () => { ui.rect(178, y + 306, 130, 30, { fill: COL.az, r: 5 }); ui.rect(218, y + 190, 50, 116, { fill: PART.post, r: 6 }); ui.rect(243, y + 179, 200, 22, { fill: C.dim, r: 5 }); ui.circle(243, y + 190, 30, { fill: PART.post, w: 3 }); ui.circle(443, y + 190, 42, { fill: '#fff', w: 3 }); ui.arrow(443, y + 190, 443, y + 304, { w: 9 }); ui.text(462, y + 292, 'Poids', { size: 26, w: 'd', fill: C.red }); ui.text(343, y + 108, 'Porte-à-faux', { size: 24, w: 'd', anchor: 'middle' }); ui.arrow(243, y + 128, 443, y + 128, { c: C.ink, w: 3, both: 1 }); ui.line(243, y + 122, 243, y + 154, { c: C.dim, w: 2 }); ui.line(443, y + 122, 443, y + 142, { c: C.dim, w: 2 }); });
    // contact of the flange: round the screws, or everywhere
    const q2 = c.lerp(1, 40.7 / 110, when(c, 2, .36, 1.6)), b = c.on(2), g = when(c, 2, .36), h = when(c, 2, .66); tick(ui, 70, y, 560, 360, 'Appui de la bride, à l’échelle', C.blue, b); contact(ui, 190, y + 128, 1.9, false, b); contact(ui, 470, y + 128, 1.9, true, b); ui.arrow(272, y + 128, 388, y + 128, { a: g, c: C.green, w: 5 }); ui.text(328, y + 112, '× 2,7', { a: g, size: 32, w: 'b', fill: C.green, anchor: 'middle' });
    ui.text(190, y + 222, 'Autour des vis', { a: b, size: 24, anchor: 'middle' }); ui.text(470, y + 222, 'Toute la face', { a: b, size: 24, anchor: 'middle' }); ui.text(190, y + 256, '40\u202f700', { a: b, size: 30, w: 'b', anchor: 'middle' }); ui.text(470, y + 256, '110\u202f000' + NR, { a: g, size: 30, w: 'b', anchor: 'middle' });
    ui.text(96, y + 304, 'Dresser la face du plateau,\ncontrôler celle de la monture', { a: h, size: 26, w: 'd', fill: C.green, lh: 1.25 }); ui.tag(moved(W, K2, at(26, 7, -32), k), 800, 560, 'Face à dresser', { a: h, c: C.green });
    const l = q => moved(W, K2, add(FL, U, q), q2); ui.line3(l(12), l(117), { a: g, c: C.green, w: 5 }); ui.tag(l(88), 890, 330, 'Toute la face : ' + fr(70 * q2 * TURN[K2] / 60, 1) + '′', { a: g, c: C.green });
  },
  // share of each part, for the two cases; the part that the voice names lights up
  repartition(c, W, ui) {
    const tm = (i, f) => c.at(i) + f * (c.end(i) - c.at(i)), S = [[tm(0, .17), 0], [tm(0, .475), 3], [tm(0, .6), 0], [tm(0, .87), 5], [tm(1, 0), 3], [tm(1, .27), 5], [tm(1, .48), 0], [1e9]], e = t => c.ease((c.t - t) / .6), all = 1 - e(S[0][0]);
    const lit = i => Math.round(12 * Math.min(1, all + S.slice(0, -1).reduce((q, [t, j], n) => q + (i === j ? e(t) * (1 - e(S[n + 1][0])) : 0), 0))) / 12, L = SHARE.map((_, i) => lit(i)), of = n => L[SHARE.findIndex(q => q[1].test(n))] ?? all;
    feDraw(W, { cam: { at: [0, 15, 85], az: 112 - 6 * c.u(0, 1), el: 13, h: 280, lens: 9, shift: [510, 10] }, look: n => ({ c: mix('#dde2e7', PART[n], of(n)), o: n === 'post' ? .28 : 1 }) });
    for (const [x, n] of PADS) ui.poly(Array.from({ length: 28 }, (_, i) => W.project(at(26 + n + 5.5 * Math.sin(i * Math.PI / 14), 7.1, x + 5.5 * Math.cos(i * Math.PI / 14)))), { a: L[5], fill: SHARE[5][2], fo: .9, c: '#fff', w: 1.6, close: 1 });
    // the bars
    const xa = 370, xb = 700, s = 4.2, Y = 296, d = 57; tick(ui, 70, 176, 1010, 650, 'D’où vient la rotation de la bride, à 48°', C.blue, 1); const ga = c.on(0), gb = when(c, 0, .57); ui.text(xa, 264, 'En altitude', { a: ga, size: 25, w: 'd', fill: C.soft }); ui.text(xb, 264, 'Sur le côté', { a: gb, size: 25, w: 'd', fill: C.soft });
    SHARE.forEach(([name, , col, pa, pb], i) => { const y = Y + i * d, a = .45 + .55 * L[i], hi = L[i] * (1 - all); ui.rect(84, y - 2, 984, d - 4, { a: hi, fill: '#fdf0d8', r: 8 }); ui.text(104, y + 34, name, { a, size: 26, w: 'd' });
      [[xa, pa, ga, c.p(0, .1 + .06 * i, 1.1)], [xb, pb, gb, c.ease((c.t - tm(0, .57) - .06 * i) / 1.1)]].forEach(([x, v, g, k]) => { const b = g * a * Math.min(1, 5 * k); bar(ui, x, y + 10, Math.max(3, v * s) * k, col, b, 30); ui.text(x + Math.max(3, v * s) * k + 12, y + 35, v ? fr(v * k) + '\u00a0%' : '< 1\u00a0%', { a: b, size: 26, w: 'b' }); }); });
    // what would help
    [[0, 'Tige plus grosse', 'Au mieux, **9\u00a0%** de\nrotation en moins,\nen altitude', C.rod], [.27, 'Bride mieux appuyée', 'Sur le côté : jusqu’à\n**2,7 fois** plus raide', SHARE[5][2]], [.48, 'Plateau plus épais', '**14\u00a0mm** : maximum de\nl’offre d’usinage pour\nune pièce filetée', C.tilt]].forEach(([f, t, l, col], i) => { const a = when(c, 1, f), x = 70 + i * 342; tick(ui, x, 846, 326, 178, t, col, a); ui.text(x + 26, 938, l, { a, size: 25 }); });
    const m = when(c, 1, .58), D = [-7, 7].map(u => at(95, u, 26)); ui.arrow3(...D, { a: m, c: C.ink, w: 4, both: 1, s: 15 }); for (const u of [-7, 7]) ui.line3(at(89, u, 26), at(98, u, 26), { a: m, w: 2 }); const q = W.project(D[0]); ui.text(q[0] - 14, q[1] - 24, '14\u00a0mm', { a: m, size: 28, w: 'b', anchor: 'end' });
  },
};
