// Chapter 6, second part: what the bending does to the polar axis, the stresses, the accident
import { C, K, BODY, explode, dirs, fr } from '../lib.js';
import { width } from '../ui.js';
import { Matrix3, Matrix4, Vector3 } from 'three';
import { POLE } from '../pole.js';
const clamp = x => x < 0 ? 0 : x > 1 ? 1 : x, NB = '\u00a0', CASES = ['alt48', 'side48', 'twist48', 'weight48'];
// ---- helpers
const when = (c, i, a, b) => c.ease(clamp((c.u(i) - a) / (b - a)));      // 0 to 1 between two moments of sentence i, given as parts of its length
const at = (tab, ra) => { const x = clamp((ra + 105) / 210) * (POLE.ra.length - 1), i = Math.min(POLE.ra.length - 2, Math.floor(x)); return K.lerp(tab[i], tab[i + 1], x - i); };   // row of a table of pole.js at any RA angle
const mixc = (a, b, k) => { const h = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)), q = Math.round(k * 24) / 24, x = h(a), y = h(b); return '#' + x.map((v, i) => Math.round(v + (y[i] - v) * q).toString(16).padStart(2, '0')).join(''); };
const RAMP = [[41, 69, 158], [41, 148, 199], [140, 199, 120], [247, 204, 71], [209, 48, 33]], ramp = t => { const x = clamp(t) * 4, i = Math.min(3, Math.floor(x)); return `rgb(${RAMP[i].map((v, j) => Math.round(v + (RAMP[i + 1][j] - v) * (x - i))).join()})`; };
function scale(ui, x, y, h, title, ticks, a) { for (let i = 0; i < 12; i++) ui.rect(x, y + h * (11 - i) / 12, 26, h / 12 + .6, { a, fill: ramp(i / 11), r: 0 }); ui.text(x + 26, y - 20, title, { a, size: 24, w: 'd', fill: C.soft, anchor: 'end' }); ticks.forEach((s, i) => ui.text(x - 12, y + h * (1 - i / (ticks.length - 1)) + 8, s, { a, size: 24, fill: C.soft, anchor: 'end' })); }
// horizontal bars with the elastic limit, MPa. rows: {n text, n2 more text, v value, v2 v3 more values, lo hi limit, o opacity, s text below}, a2 and as: opacity of n2 and s. top: value at the right end. Red: above the limit
function bars(ui, x, y, w, title, rows, top, a) {
  if (a <= .004) return y; const h = 72 + rows.reduce((p, q) => p + 120 * (q.o ?? 1), 0), X = v => x + 26 + v / top * (w - 52); ui.rect(x, y, w, h, { a, sh: 1 }); ui.text(x + 26, y + 46, title, { a, size: 28, w: 'b' });
  rows.forEach(({ n, n2 = '', a2 = 0, v, v2 = 0, v3 = 0, lo, hi, o = 1, s = '', as = 0 }, i) => { const q = a * clamp(2 * o - 1), t = y + 92 + i * 120, seg = (a0, a1, fill, e = 1) => { if (a1 > a0) ui.rect(X(a0), t + 16, X(a1) - X(a0), 26, { a: q * e, fill, r: 0 }); }; if (q <= .004) return;
    ui.text(x + 26, t, n, { a: q, size: 25 }); if (n2) ui.text(x + 26 + width(n, 25, 'd'), t, n2, { a: q * a2, size: 25 }); seg(0, top, '#e3e8ee'); seg(lo, hi, '#e6cf9d'); seg(v, Math.max(v, v2), C.green, .55); seg(v2, Math.max(v2, v3), C.green, .3); seg(0, Math.min(v, lo), C.green); seg(lo, v, C.red); ui.line(X(lo), t + 10, X(lo), t + 48, { a: q, w: 3.5 }); if (hi > lo) ui.line(X(hi), t + 10, X(hi), t + 48, { a: q, w: 3.5 });
    ui.text(X(hi) + 4, t + 72, hi > lo ? `limite${NB}: ${lo} à ${hi}` : `limite${NB}: ${lo}`, { a: q, size: 24, fill: C.soft, anchor: 'end' }); if (s) ui.text(x + 26, t + 72, s, { a: q * as, size: 24, fill: C.soft }); });
  return y + h;
}
// small rigid movement of the mount flange in a unit case: middle, translation, rotation vector. Least squares on the nodes of "post" near the tilt plate
const RIG = {}, FL = [0, 12.36, 70.6], RA = [0, Math.cos(48 * K.D), Math.sin(48 * K.D)]; function rigid(W, key) {
  if (RIG[key]) return RIG[key]; const { v, u } = W.FE[key].L.find(q => q.name === 'post'), V = (a, i) => new Vector3(a[3 * i], a[3 * i + 1], a[3 * i + 2]), L = [], c = new Vector3(), t = new Vector3(), A = new Matrix3().multiplyScalar(0), e = A.elements, b = new Vector3();
  for (let i = 0; i < v.length / 3; i++) if ((v[3 * i + 1] - FL[1]) * RA[1] + (v[3 * i + 2] - FL[2]) * RA[2] < 8) { L.push([V(v, i), V(u, i)]); c.add(L.at(-1)[0]); t.add(L.at(-1)[1]); }
  c.divideScalar(L.length); t.divideScalar(L.length);
  for (const [p, d] of L) { const r = p.clone().sub(c), a = r.toArray(), q = r.lengthSq(); for (let j = 0; j < 3; j++) for (let k = 0; k < 3; k++) e[3 * j + k] += (j === k ? q : 0) - a[j] * a[k]; b.add(r.clone().cross(d.clone().sub(t))); }
  return RIG[key] = { c, t, w: b.applyMatrix3(A.invert()) };
}
// the matrix that carries the mount with the bent base, movement times s
function carry(W, mix, s) { const t = new Vector3(), w = new Vector3(); let c; CASES.forEach((k, i) => { const r = rigid(W, k); c = r.c; t.addScaledVector(r.t, mix[i] * s); w.addScaledVector(r.w, mix[i] * s); }); const a = w.length() || 1e-9, T = v => new Matrix4().makeTranslation(v.x, v.y, v.z); return T(c.clone().add(t)).multiply(new Matrix4().makeRotationAxis(w.clone().normalize(), a)).multiply(T(c.clone().negate())); }

// number beside a point of the 3D picture
const mark = (ui, p, dx, dy, n, a, col = C.red) => { const q = ui.W.project(p); ui.line(q[0], q[1], q[0] + dx, q[1] + dy, { a, c: col, w: 2.6 }); ui.circle(q[0], q[1], 6, { a, c: '#fff', w: 2.5, fill: col }); ui.num(q[0] + dx, q[1] + dy, n, { a, c: col, r: 20 }); };
// draws with the mount and the telescope half transparent (o from 0 to 1), and gives the materials back as they were. The first drawing puts the true materials on them
function fade(W, o, f) { const L = new Set(); if (o < .995 && o > .01) W.draw({ base: false, floor: false, mount: true, ota: true }); if (o < .995 && o > .01) for (const b of ['mf', 'mr', 'md']) for (const m of W.bodies[b].children) for (const x of [m.material].flat()) L.add(x); for (const x of L) { x.transparent = true; x.opacity = o; x.needsUpdate = true; } f(o); for (const x of L) { x.transparent = false; x.opacity = 1; x.needsUpdate = true; } }

export default {
  // The telescope (ghost) goes from east to west. The base bends live (unit cases mixed) and the mount follows its flange.
  // Target: path of the polar axis, seen toward the pole, for two ways the flange can touch (b: round the screws, c: wider)
  pole(c, W, ui) {
    const X = 250, w3 = clamp((c.u(3) - .25) / .6), ra = c.t < c.at(1) ? 90 - 180 * c.ease(c.u(0)) : c.t < c.at(2) ? -90 + 180 * c.ease(clamp(c.u(1) * 1.3 - .08)) : 90 - 30 * c.p(2, .5, 5) - 30 * c.ease(w3), mix = at(POLE.mix, ra), k = c.p(1, -.2, 1.5);
    const A = carry(W, mix, X); let done = 0;
    W.draw({ ra, dec: 0, mount: true, ota: 'ghost', floor: false, show: () => { if (!done++) for (const b of ['mf', 'mr', 'md']) W.bodies[b].matrix.premultiply(A); return false; },
      fe: { mix: Object.fromEntries(CASES.map((q, i) => [q, mix[i]])), scale: X, max: .03, hide: n => n === 'post' }, cam: { at: [0, 40, 205], az: -10, el: 10, h: c.lerp(840, 960, k), lens: 14, shift: [c.lerp(-60, -530, k), c.lerp(50, 40, k)] } });
    const mv = p => new Vector3(...p).applyMatrix4(A).toArray(), far = l => FL.map((v, i) => v + l * RA[i]), h = ra * K.D, G = mv(FL.map((v, i) => v + 100.5 * RA[i] + 278.5 * (Math.cos(h) * [0, -RA[2], RA[1]][i] + Math.sin(h) * [1, 0, 0][i])));
    ui.line3(FL, far(490), { c: C.soft, w: 3.5, dash: '11 9', a: c.on(0) }); ui.arrow3(mv(FL), mv(far(490)), { c: C.violet, w: 6, a: c.on(0) });
    ui.arrow3(G, [G[0], G[1], G[2] - 120], { a: c.on(0), w: 7 }); ui.dot3(G, { a: c.on(0), c: C.red, r: 11 });
    // key of the 3D picture
    const kx = 1420, ky = 846, g0 = c.on(0); ui.rect(kx, ky, 440, 192, { a: g0, sh: 1 }); ui.text(kx + 26, ky + 40, `Mouvement grossi ${X} fois`, { a: g0, size: 26, w: 'b' });
    ui.line(kx + 26, ky + 74, kx + 74, ky + 74, { a: g0, c: C.soft, w: 3.5, dash: '11 9' }); ui.text(kx + 90, ky + 83, 'axe polaire sans charge', { a: g0, size: 24 }); ui.arrow(kx + 26, ky + 112, kx + 76, ky + 112, { a: g0, c: C.violet, w: 6 }); ui.text(kx + 90, ky + 121, 'axe polaire avec le poids', { a: g0, size: 24 }); ui.circle(kx + 51, ky + 151, 10, { a: g0, c: '#fff', w: 2.5, fill: C.red }); ui.text(kx + 90, ky + 159, `télescope${NB}: 10,7${NB}kg, à 48°`, { a: g0, size: 24 });
    // target: 1 arcmin = q pixels
    const ox = 1112, oy = 540, q = 118, R = 2.25 * q, g = c.on(1), P2 = p => [ox + p[0] * q, oy - p[1] * q], tr = (tab, a0, a1) => { const o = []; for (let r = a0; r <= a1 + .01; r += 1) o.push(P2(at(tab, r))); return o; }, TAB = [[POLE.b, C.orange], [POLE.c, C.blue]];
    if (g > 0) {
      ui.circle(ox, oy, R, { a: g, c: C.line, w: 2, fill: '#fff' }); for (const r of [.5, 1, 1.5, 2]) ui.circle(ox, oy, r * q, { a: g, c: r % 1 ? C.line : C.dim, w: r % 1 ? 1.4 : 2 });
      ui.line(ox - R, oy, ox + R, oy, { a: g, c: C.line, w: 1.6 }); ui.line(ox, oy - R, ox, oy + R, { a: g, c: C.line, w: 1.6 });
      for (const r of [1, 2]) ui.text(ox + 8, oy + r * q - 9, r + '′', { a: g, size: 24, w: 'd', fill: C.soft });
      ui.text(ox, oy - R - 58, 'Où pointe l’axe polaire', { a: g, size: 28, w: 'b', anchor: 'middle' }); ui.text(ox, oy - R - 20, `vu vers le pôle${NB}; centre${NB}: base sans charge`, { a: g, size: 24, fill: C.soft, anchor: 'middle' });
      ui.text(ox - R, oy + R + 14, 'ouest', { a: g, size: 24, fill: C.soft }); ui.text(ox + R, oy + R + 14, 'est', { a: g, size: 24, fill: C.soft, anchor: 'end' });
      for (const [tab, col] of TAB) ui.poly(tr(tab, -90, c.t < c.at(2) ? ra : 90), { a: g, c: col, w: 6 });
      const e = [c.on(1, 99, 1.2), c.ease((ra - 78) / 12) * (c.t < c.at(2) ? 1 : 0) + (c.t < c.at(2) ? 0 : 1)]; for (const [tab, col] of TAB) [-90, 90].forEach((s, i) => { const p = P2(at(tab, s)); ui.text(p[0], p[1] + 44, fr(Math.abs(at(tab, s)[0]), 1) + '′', { a: e[i] * g, size: 28, w: 'b', fill: col, anchor: 'middle', halo: 7 }); });
      // sentence 3: a setting made at 60 degrees, used from 90 to 30 degrees: 2 hours each way. Largest distance to the setting, for a setting on this side and on the other one
      const z = c.on(3), set = P2(at(POLE.b, 60)), far2 = s => { let m = 0; for (let r = 30; r <= 90; r += 5) m = Math.max(m, Math.hypot(...[0, 1].map(i => at(POLE.b, r)[i] - at(POLE.b, s)[i]))); return m; };
      ui.poly(tr(POLE.b, 30, 90), { a: z, c: C.green, w: 13 }); for (const [tab, col] of TAB) ui.circle(...P2(at(tab, ra)), 11, { a: g, c: '#fff', w: 3, fill: col }); ui.circle(...set, 17, { a: z, c: C.green, w: 5 }); ui.tag([set[0], set[1] - 17], 1240, 320, 'Réglage fait ici', { a: z, c: C.green });
      ui.card(837, 866, 550, `Travail 2${NB}h avant, 2${NB}h après le réglage`, [`Réglé de ce côté${NB}: **${fr(far2(60), 1)}′** d’écart au plus`, `Réglé de l’autre côté${NB}: jusqu’à **${fr(far2(-60), 1)}′**`], { a: z, c: C.green, ts: 25, size: 25, pad: 22, gap: 6 });
    }
    ui.card(1420, 176, 440, 'Appui de la bride', ['{orange:**Autour des vis seulement**}', '{blue:**Plus large, autour des vis**}', `L’étoile dérive de **0,6″** par minute au plus`], { a: g, al: [1, 1, when(c, 1, .66, .72)] });
    // base and reducer, arcsec for 1 N.m
    const b = when(c, 2, .16, .21), bx = 1420, by = 442, s = 388 / 21, row = (y, L, lo, hi, col, a, v) => { L.forEach((l, i) => ui.text(bx + 26, y + i * 34, l, { a: b * a, size: 25 })); y += L.length * 34 - 18; const bar = (n, fill) => ui.rect(bx + 26, y, Math.max(1, n * s), 30, { a: b * a, fill, r: 4 }); bar(21, '#e3e8ee'); bar(hi * v, mixc(col, '#ffffff', .55)); bar(Math.min(lo, hi * v), col); };
    ui.rect(bx, by, 440, 388, { a: b, sh: 1 }); ui.text(bx + 26, by + 46, `Rotation pour 1${NB}N·m`, { a: b, size: 28, w: 'b' });
    row(by + 94, [`Cette base${NB}: **5 à 6″**`], 5, 6, C.violet, when(c, 2, .23, .28), when(c, 2, .28, .42)); row(by + 196, [`Réducteur semblable${NB}: **13 à 21″**`], 13, 21, C.soft, when(c, 2, .52, .58), when(c, 2, .72, .95));
    ui.text(bx + 26, by + 278, 'd’après le catalogue\nd’une autre marque', { a: b * when(c, 2, .6, .66), size: 24, fill: C.soft }); ui.text(bx + 26, by + 356, 'Sans doute 2 à 4 fois plus', { a: b * when(c, 2, .92, .99), size: 24, w: 'd', fill: C.green });
  },
  // Stress colours on two calculations: the unit load of 70 N.m at 20 degrees, then the real telescope at 48 degrees. East cheek away, to see the hole of the pivot
  contraintes(c, W, ui) {
    const q = clamp((c.t - c.at(1) + .1) / 1.1), real = q >= .5, k = real ? c.p(1, .5, 3) : c.ease(c.u(0) * 4.2), peak = (real ? 58 : 143) * k, turn = c.ease(c.u(2)), a = c.on(0), g = when(c, 1, .41, .48);
    W.draw({ base: false, floor: false, fe: { key: real ? 'real90' : 'alt20', field: 's', max: 100, unit: k, hide: n => /post|foot|B03E|pinPE/.test(n) }, cam: { at: [0, -5, 64], az: 60 - 10 * turn, el: 14 + 4 * turn, h: 208, lens: 10, shift: [310, 30] } });
    const F = real ? FL : [0, 24.7, 74.8];
    if (real) { ui.arrow3([0, F[1], F[2] + 52], [0, F[1], F[2] + 3], { a: k, w: 8 }); ui.arc3(F, [1, 0, 0], [0, 0, 1], 44, 100, 172, { a: k }); ui.tag([0, F[1], F[2] + 46], 1640, 300, `Poids${NB}: 149${NB}N`, { a: c.on(1, 99, .8), c: C.red, sub: `et 30${NB}N·m sur le côté`, size: 30 }); }
    else { ui.arc3(F, [0, 1, 0], [0, 0, 1], 46, -20, 60, { a: a * k }); ui.tag([0, F[1] + 46, F[2]], 1735, 390, `${fr(70 * k)}${NB}N·m`, { a, c: C.red, size: 30 }); ui.tag([30, ...K.tilt(20, 66, -7)], 1600, 206, `Ailleurs${NB}: moins de 60`, { a: when(c, 0, .59, .63) * c.on(0, 0), c: C.az }); }
    ui.tag([35, 27, 48], 1712, 700, `${fr(peak)}${NB}MPa`, { a: c.on(0, 99, .5), c: C.orange, size: 32, w: 'b', sub: 'bord du trou\ndu pivot' });
    ui.rect(0, 0, 1920, 1080, { a: c.ease(1 - Math.abs(2 * q - 1)), fill: '#f4f6f8', r: 0 });
    scale(ui, 760, 240, 288, 'MPa', ['0', '25', '50', '75', '100 et +'], a);
    ui.chip(1850, 1030, 'Joue est retirée pour voir le trou', { a, c: C.soft, size: 24, anchor: 'end' }); ui.chip(1420, 1030, `Pointe simplifiée${NB}: un cylindre collé`, { a: when(c, 0, .42, .47), c: C.soft, size: 24, anchor: 'end' });
    ui.card(70, 176, 540, 'Couple de calcul', [`**70${NB}N·m** à la bride, à 20° de latitude`, 'Environ 2 fois le pire cas de service'], { a: c.on(0, 0), c: C.red }); ui.card(70, 176, 540, `Vrai télescope, 10,7${NB}kg`, ['Sur le côté, à 48° de latitude', 'Serrage des pointes non compté'], { a: c.on(1, 99, .4), c: C.red });
    const y = bars(ui, 70, 376, 540, 'Contrainte la plus haute, en MPa', [{ n: `Couple de calcul${NB}: **${fr(real ? 143 : peak)}**`, v: real ? 143 : peak, lo: 240, hi: 276 }, { n: `Vrai télescope${NB}: **${fr(real ? peak : 0)}**`, n2: ', **71** avec la rafale', a2: g, v: real ? peak : 0, v2: real ? peak + 13 * g : 0, lo: 240, hi: 276, o: c.on(1, 99, .5) }], 300, a);
    ui.card(70, y + 22, 540, 'Ce qui commande', [`Résistance${NB}: {green:**facteur 3 à 4** en réserve}`, `Raideur${NB}: {red:**20${NB}% sous l’objectif**}`], { a: when(c, 1, .62, .67), al: [1, c.on(2)] });
  },
  // Side view of the push, zoom on the rod in section, then the two places that yield, then the base in pieces with the parts to check
  accident(c, W, ui) {
    const z = c.p(1, .1, 1.9), v = c.p(2, -.2, 2), o = when(c, 3, .41, .63), e = .6 * o, GREY = '#c6ccd3', lat = 20, cx = c.lerp(c.lerp(60, 0, c.p(1, .5, 1.7)), 60, v), soft = c.p(1, .5, 1) * (1 - c.p(3, 0, 1.2)) * .85;
    const cam = (a, b, k) => Object.fromEntries(Object.keys(a).map(n => [n, c.lerp(a[n], b[n], k)])), S = { at: [0, 90, 185], az: 90, el: 4, h: 900, lens: 10, shift: [300, 40] }, N = { at: [0, -8, 64], az: 90, el: 0, h: 215, lens: 10, shift: [330, 60] }, Q = { ...N, az: 76, el: 36, h: 215, shift: [330, 30] }, E = { at: [0, -28, 100], az: 72, el: 24, h: 318, lens: 10, shift: [330, 30] };
    const grey = p => soft * (p.body === 'rod' ? v : /PL-B04|PL-B05/.test(p.name) ? 1 - v : 1), away = p => { const d = explode(p, e, lat); return /azimuth/i.test(p.name) && !/PL-B/.test(p.name) ? [d[0] + (p.name.startsWith('PL-H18') ? 34 : -20) * o, d[1], d[2]] : p.body === 'yoke' || p.body === 'wheel' || p.name.startsWith('PL-H16 Stop') ? [d[0], d[1] - 24 * o, d[2] + 62 * o].map((v, i) => p.name.startsWith('PL-H16 Stop') ? v - 16 * o * dirs(lat).w[i] : v) : d; };
    fade(W, 1 - c.p(1, -.35, .8), k => W.draw({ lat, mount: k > .01, ota: k > .01, floor: false, show: p => !p.kit, off: o > 0 ? away : null, cut: z > 0 && cx < 59.9 ? { n: [1, 0, 0], d: cx } : null,
      paint: p => ({ c: mixc(BODY(p), GREY, grey(p)), o: p.name === 'PL-B03 Cheek east' ? 1 - .84 * v * (1 - c.p(3, 0, 1.2)) : 1 }), cam: cam(cam(cam(S, N, z), Q, v), E, o) }));
    // sentence 0: the push. Its lever of 0.75 m is longer than the tube of the picture
    const a0 = c.on(0, 0); ui.arrow3(W.F(360, 345), W.F(244, 345), { a: a0, w: 11 }); ui.tag(W.F(330, 345), 1290, 230, `200${NB}N`, { a: a0, c: C.red, size: 32, w: 'b' }); ui.arc3([0, 27, 48], [0, 1, 0], [0, 0, 1], 200, 40, -28, { a: a0, w: 8 }); ui.tag([0, 27 + 200 * Math.cos(.1), 48 - 200 * Math.sin(.1)], 1620, 850, `150${NB}N·m`, { a: a0, c: C.red, size: 32, w: 'b' });
    ui.card(70, 190, 560, 'Quelqu’un s’appuie sur le tube', [`200${NB}N × 0,75${NB}m = **150${NB}N·m**`, `Hypothèse${NB}: tube plus long que celui-ci`, 'En plus du poids du télescope'], { a: a0, c: C.red });
    // sentence 1: the rod is pulled
    const a1 = c.on(1, 1, 1.7), L = K.strut(lat).L; ui.arrow3(W.S(0, L + 9), W.S(0, L + 36), { a: a1, w: 10 }); ui.arrow3(W.S(0, -21), W.S(0, -48), { a: a1, w: 10 }); ui.tag(W.S(0, L + 24), 1130, 240, `2${NB}600${NB}N au plus`, { a: a1, c: C.red, size: 30, w: 'b', sub: 'la tige est tirée' });
    ui.card(70, 190, 560, 'La tige, à 20° de latitude', ['Le bras de levier y est le plus court', `Choc nord-sud${NB}: elle est tirée ou poussée`, `Choc de côté${NB}: elle plie aussi`], { a: c.on(1, 1, .4), c: C.rod });
    // sentence 2: ring on the ceiling of the yoke round the hole of the rod, and on the pivot seat of the tilt plate
    const a2 = c.on(2, 2, 1.8), n1 = 129 * when(c, 1, .12, .28), n2 = 340 * when(c, 2, .3, .5), n3 = 354 * when(c, 2, .42, .6), ring = (f, r0, r1) => { const p = r => Array.from({ length: 41 }, (_, i) => W.project(f(r * Math.cos(i * Math.PI / 20), r * Math.sin(i * Math.PI / 20)))), d = L => 'M' + L.map(q => q[0].toFixed(1) + ' ' + q[1].toFixed(1)).join('L') + 'Z'; ui.path(d(p(r1)) + d(p(r0).reverse()), { a: a2, c: C.red, w: 2, fill: C.red, fo: .55 }); };
    ring((p, q) => W.S(p, 32.9, q), 3.5, 9); ring((p, q) => [35, 27 + p, 48 + q], 4, 7);
    ui.tag(W.S(-6, 32.9, -5), 900, 400, 'Étrier, au bord du trou', { a: a2, c: C.red, sub: 'si la tige est tirée', size: 30 }); ui.tag([35, 27 + 8, 48], 1690, 480, 'Siège du pivot', { a: a2, c: C.red, size: 30 });
    ui.card(70, 190, 560, 'Ce qui cède d’abord', ['L’aluminium, sur de petites zones', 'Les cônes des pointes sont marqués'], { a: c.on(2, 2, .4), c: C.red });
    // sentence 3: what to look at after a shock (page use.md, and the yoke)
    const s3 = 1 - when(c, 3, .4, .44); ui.card(70, 190, 560, 'Tout devrait rester en place', ['Retenu par les cônes et les joues', '{red:Aucun essai ne l’a encore montré}'], { a: Math.min(c.on(3, 99, .4), s3), c: C.az }); ui.tag([47.5, 0, 21], 1700, 900, 'Pied des joues', { a: Math.min(when(c, 3, .22, .26), s3), c: C.red, sub: 'peu de marge', size: 30 });
    const m = [1, 2, 3, 4, 5].map(i => when(c, 3, .45 + i * .045, .5 + i * .045)); ui.card(70, 176, 560, 'Après un choc, contrôler', ['**1** · la tige filetée', '**2** · la vis d’azimut', '**3** · les six sièges des pointes', '**4** · les vis au pied des joues', '**5** · l’étrier, autour du trou'], { a: when(c, 3, .44, .48), c: C.red, gap: 4, pad: 22, al: m });
    const f = when(c, 1, .36, .48); bars(ui, 70, 496, 560, 'Contrainte estimée, en MPa', [{ n: `Tige${NB}: **${fr(n1)}** tirée`, n2: ', **250 à 350** fléchie', a2: f, v: n1, v2: n1 + 121 * f, v3: n1 + 221 * f, lo: 640, hi: 640, s: `flambage${NB}: facteur 2`, as: when(c, 1, .76, .82) }, { n: `Plateau basculant${NB}: {red:**${fr(n2)}**}`, v: n2, lo: 240, hi: 276, o: c.p(2, 1, 1) }, { n: `Étrier${NB}: {red:**${fr(n3)}**}`, v: n3, lo: 240, hi: 276, o: c.p(2, 2, 1) }], 700, c.on(1, 99, .8));
    // numbers on the parts: middle of a part, or a point of it (as in the closed base) moved with the part
    const P3 = (id, p) => { const o = away(W.parts.find(q => q.name.startsWith(id))); return p.map((v, i) => v + o[i]); };
    if (m[0] > 0) { mark(ui, W.center('PL-H14 Threaded rod M6 x 122'), -60, -50, 1, m[0]); mark(ui, W.center('PL-H18').map((v, i) => v + (i ? 0 : 16)), -50, 70, 2, m[1]); mark(ui, P3('PL-B04', [35, 27, 48]), 70, 30, 3, m[2]); mark(ui, P3('PL-B05', W.S(0, 0, 34.7)), 40, 60, 3, m[2]); mark(ui, W.center('PL-H06 Foot screw E3'), 70, 40, 4, m[3]); mark(ui, P3('PL-B05', W.S(0, 32.9, 0)), 40, -70, 5, m[4]); }
    ui.chip(70, 1020, 'Cas estimé, non simulé', { a: when(c, 3, .71, .75), c: C.gold, size: 24 });
  },
};
