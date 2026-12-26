// Chapter 5: forces
import { C, K, fr, BODY } from '../lib.js';
import { width } from '../ui.js';
// force in the rod, N, + = pushed: weight of telescope and mount about the altitude pivot, as calc.py. ra: degrees from the home position
const M = { b: 4.49, ub: 80, db: 17.6 }, GUST = 7;
export function load(lat, ra, m = 10.7, cm = .2) { const a = lat * K.D, h = ra * K.D, ax = [0, Math.cos(a), Math.sin(a)], up = [0, -Math.sin(a), Math.cos(a)], r = [Math.sin(h), up[1] * Math.cos(h), up[2] * Math.cos(h)], f = K.tilt(lat, 26, 7), T = m + M.b, g = [0, 1, 2].map(i => (i ? f[i - 1] : 0) + (m * (100.5 * ax[i] + (78.5 + 1000 * cm) * r[i]) + M.b * (M.ub * ax[i] + M.db * r[i])) / T); return { g, W: T * 9.81, F: -T * 9.81 * (g[1] - 27) / K.strut(lat).arm }; }
// ---- helpers of this chapter
const lerp = K.lerp, NB = '\u00a0', add = (p, d, k = 1) => p.map((v, i) => v + k * d[i]);
const camOf = (a, b, k) => Object.fromEntries(Object.keys(b).map(q => [q, lerp(a[q] ?? b[q], b[q], k)]));          // from one camera to another
const dirPx = (W, p, d) => { const a = W.project(p), b = W.project(add(p, d, 10)), l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [(b[0] - a[0]) / l, (b[1] - a[1]) / l]; };   // a direction of the 3D picture, in pixels
// force in pixels: at (x, y), along d, length l. to: the head touches the point; else the tail does
function force(ui, x, y, d, l, { to = 0, a = 1, c = C.red, w = 9 } = {}) { const [x0, y0, x1, y1] = to ? [x - l * d[0], y - l * d[1], x, y] : [x, y, x + l * d[0], y + l * d[1]]; if (l < 6) return; const s = Math.min(10 + w * 2.2, l * .8), o = 6; ui.arrow(x0, y0, x1 + o * d[0] * 1.3, y1 + o * d[1] * 1.3, { a, c: '#fff', w: w + o, s: s + o * 2.6 }); ui.arrow(x0, y0, x1, y1, { a, c, w, s }); }
// dimension between two points in pixels, text in the middle
function dim(ui, x0, y0, x1, y1, s, { a = 1, c = C.ink, dy = -14, dx = 0, size = 27, anchor = 'middle' } = {}) { ui.arrow(x0, y0, x1, y1, { a, c, w: 3, s: 15, both: 1 }); ui.text((x0 + x1) / 2 + dx, (y0 + y1) / 2 + dy, s, { a, size, w: 'b', fill: c, anchor, halo: 8 }); }
// mount and telescope as ghosts, with an opacity k: the material of the engine is changed for one picture, then set back
let GHOST; function ghosts(W, k, s) { if (k < .01) return W.draw({ ...s, mount: false, ota: false }); const q = { ...s, mount: 'ghost', ota: 'ghost' }; if (!GHOST) { W.draw(q); GHOST = W.bodies.mf.children[0].material; } const { opacity: o, depthWrite: d } = GHOST; GHOST.opacity = k; GHOST.depthWrite = true; W.draw(q); GHOST.opacity = o; GHOST.depthWrite = d; }
// a sheet of paper over the 3D picture, under the texts: to go softly from one view to another
const veil = (ui, a) => { if (a > .004) ui.raw(`<rect width='1920' height='1080' fill='#f5f7f9' opacity='${a.toFixed(3)}'/>`); };
export default {
  equilibre(c, W, ui) {
    // seen from the east. The telescope is on top of the mount, looks west, then turns to the east side and looks south. All the forces are computed for each picture.
    // Sentence 3: section of the base alone, while the force changes its direction
    const cut = c.t > c.at(3) + .4, k3 = c.ease((c.t - c.at(3) - .7) / Math.max(1, c.end(3) - c.at(3) - .9)), turn = c.p(2, .3, 3.8), ra = cut ? 90 - 90 * k3 : 90 * turn, L = load(48, ra), st = K.strut(48), a = 48 * K.D, b = st.lean * K.D, w = [0, Math.sin(b), Math.cos(b)], P = [0, 27, 48], B = [0, -55, 38], A = [0, ...st.A], up = L.F > 0;
    W.draw({ lat: 48, ra, dec: -70 - 20 * turn - 28 * Math.sin(Math.PI * turn), mount: !cut, ota: !cut, floor: false, show: p => !p.kit, cut: cut ? { n: [1, 0, 0], d: 0, on: p => !/^PL-H(02|03|05|06|07|09|14|17|18|19)|^PL-P15/.test(p.name) } : null, cam: { az: 90, el: 0, lens: 5, ...(cut ? { at: [0, -8, 62], h: 178, shift: [350, 40] } : { at: [0, 0, 185], h: 570, shift: [330, 0] }) } });
    const v = 1 - Math.min(1, Math.abs(c.t - c.at(3) - .4) / .4); veil(ui, K.ease(v)); const s = K.ease(1 - v), on = c.on(1, 2) * s, said = (i, v) => K.ease((c.t - lerp(c.at(i), c.end(i), v)) / .5), a1 = c.on(1) * said(1, .68) * s, S = cut ? .8 : .7;
    const px = p => W.project(p), g = px(L.g), p = px(P), f = [0, ...K.tilt(48, 26, 7)], u = [0, Math.cos(a), Math.sin(a)], gm = add(add(f, u, M.ub), [0, -Math.sin(a), Math.cos(a)], M.db);
    const d = dirPx(W, A, w), q = px(A), l = Math.abs(L.F) * S, e = cut ? 30 : 14, val = `Tige ${up ? 'poussée' : 'tirée'} : ${fr(Math.abs(L.F))}${NB}N`;
    if (!cut) {
      const m0 = c.on(0, 0), in0 = v => m0 * K.ease((c.t - lerp(c.at(0), c.end(0), v)) / .5), q0 = px(f), q1 = px(add(f, u, 215)); ui.line(q0[0], q0[1], q1[0], q1[1], { a: m0, c: C.blue, w: 3, dash: '14 7 3 7' }); ui.line(q0[0], q0[1], q0[0] + 400, q0[1], { a: m0, c: C.blue, w: 3, dash: '10 8' }); ui.arc3(f, [0, 1, 0], [0, 0, 1], 172, 0, 48, { a: m0, col: C.blue, w: 5 }); ui.text(q0[0] + 345, q0[1] - 130, 'Latitude : 48°', { a: m0, size: 28, w: 'b', fill: C.blue, halo: 8 });
      ui.tag([1010, 560], 800, 600, 'Télescope : 10,7' + NB + 'kg', { a: in0(.3), c: C.soft }); ui.tag(gm, 800, 740, 'Monture : 4,5' + NB + 'kg', { a: in0(.55), c: C.soft });
      // verticals, lever arms
      const yd = px([0, 0, -34])[1]; ui.line(p[0], p[1], p[0], yd + 14, { a: on, c: C.tilt, w: 3, dash: '10 8' }); ui.line(g[0], g[1], g[0], yd + 14, { a: on, c: C.red, w: 3, dash: '10 8' });
      const y2 = yd, right = g[0] > p[0]; ui.arrow(p[0], y2, g[0], y2, { a: on, c: C.ink, w: 3, s: 15, both: 1 }); ui.text(right ? Math.max(p[0], g[0]) + 18 : Math.min(p[0], g[0]) - 18, y2 + 9, `${fr(Math.abs(L.g[1] - 27), 1)}${NB}mm`, { a: on, size: 28, w: 'b', anchor: right ? 'start' : 'end', halo: 8 });
      const k = (P[1] - B[1]) * w[1] + (P[2] - B[2]) * w[2], H = px(add(B, w, k)); ui.line3(add(B, w, -26), add(A, w, 12), { a: on, c: C.rod, w: 2.6, dash: '10 8' }); ui.arrow(p[0], p[1], H[0], H[1], { a: on, c: C.wheel, w: 4, s: 16, both: 1 }); ui.tag([(p[0] + H[0]) / 2, (p[1] + H[1]) / 2], 960, 860, '73,9' + NB + 'mm', { a: on, c: C.wheel, size: 27 });
      ui.dot3(P, { a: c.on(1) * s, c: C.tilt, r: 9 }); ui.tag(P, 1640, 800, 'Pivot', { a: c.on(1, 1), c: C.tilt });
      const a0 = K.ease((c.t - lerp(c.at(0), c.end(0), .75)) / .5) * s; force(ui, g[0], g[1], [0, 1], 149 * S, { a: a0 }); ui.circle(g[0], g[1], 12, { a: a0, c: '#fff', w: 3, fill: C.red }); ui.text(g[0] + 22, g[1] + 76, '149' + NB + 'N', { a: a0, size: 32, w: 'b', fill: C.red, halo: 8 });
    } else { ui.tag(W.S(0, 25), 790, 505, 'Rondelles Belleville : 386' + NB + 'N', { a: s, c: C.orange, size: 27 }); }
    force(ui, q[0] + e * d[0], q[1] + e * d[1], up ? [-d[0], -d[1]] : d, l, { a: a1, to: up, w: cut ? 13 : 9 });
    ui.tag([q[0] + d[0] * (e + l * .55), q[1] + d[1] * (e + l * .55)], cut ? 860 : 790, cut ? 320 : 722, val, { a: a1, c: C.red, size: 28 });
    ui.card(70, 180, 500, 'Cas étudié', ['Centre du télescope : à 20 cm de la selle, plus loin que sur le dessin', 'Total : **15,2 kg**, soit **149 N**'], { a: c.on(0), c: C.ink, al: [1, said(0, .58)] });
    ui.card(70, 416, 500, 'Télescope en haut', ['149 N × 101,1 mm = **15,1 N·m**', '15,1 N·m ÷ 73,9 mm = **204 N**'], { a: c.on(1), c: C.rod, al: [1, said(1, .74)] });
    ui.card(70, 609, 500, 'Télescope sur le côté', ['149 N × 48,6 mm = **7,24 N·m**', '7,24 N·m ÷ 73,9 mm = **98 N**'], { a: c.on(2), c: C.wheel, al: [1, said(2, .74)] });
    // sentence 3: the same force on a scale
    const g3 = c.on(3); ui.card(70, 802, 500, 'Force dans la tige', [], { a: g3, c: C.red, h: 235 }); const X = n => 120 + (n + 150) / 400 * 400, y = 942;
    ui.rect(X(-150), y - 9, X(0) - X(-150), 18, { a: g3, fill: '#cfdaf0', r: 4 }); ui.rect(X(0), y - 9, X(250) - X(0), 18, { a: g3, fill: '#f0dfb8', r: 4 }); for (const n of [-98, 0, 204]) { ui.line(X(n), y - 15, X(n), y + 15, { a: g3, c: C.ink, w: 3 }); ui.text(X(n), y + 48, fr(n), { a: g3, size: 24, w: 'd', anchor: 'middle' }); } ui.text(X(-150), y + 82, 'tirée', { a: g3, size: 24, fill: C.wheel, w: 'd' }); ui.text(X(250), y + 82, 'poussée', { a: g3, size: 24, fill: C.rod, w: 'd', anchor: 'end' }); ui.head(X(L.F), y - 12, Math.PI / 2, C.red, 30, g3);
  },
  courbe(c, W, ui) {
    // the mount turns from 105 east to 105 west while the curve is drawn. It stays there while the voice compares the pull in the gust with the springs, then comes back
    const k = c.u(0, 0), ra = c.t < c.at(1) ? -105 + 210 * c.ease(k) : 105 - 105 * c.ease(c.u(2, 3)), F = load(48, ra).F, d = 1000 * GUST / K.strut(48).arm;
    W.draw({ lat: 48, ra, dec: 0, mount: true, ota: true, tripod: false, floor: false, show: p => !p.kit, cam: { at: [0, 50, 175], az: -35, el: 14, h: 900, lens: 14, shift: [-500, 10] } });
    const x = 930, y = 250, w = 880, h = 620, ax = ui.axes(x, y, w, h, { X: [-105, 105], Y: [-450, 350], xt: [-90, -45, 0, 45, 90], yt: [-400, -300, -200, -100, 0, 100, 200, 300], xl: 'Axe de la monture, depuis la position de repos (degrés)', yl: 'Force dans la tige (N)', a: c.on(0), xf: v => fr(v), yf: v => fr(v) });
    const pt = []; for (let q = -105; q <= (c.t < c.at(1) ? ra : 105); q += 1.5) pt.push([ax.px(q), ax.py(load(48, q).F)]);
    const g = c.on(1), up = [], lo = []; for (let q = -105; q <= 105; q += 3) { up.push([ax.px(q), ax.py(load(48, q).F + d)]); lo.unshift([ax.px(q), ax.py(load(48, q).F - d)]); }
    ui.poly([...up, ...lo], { a: g * .28, fill: C.orange, c: 'none', w: 0, close: 1 }); if (pt.length > 1) ui.poly(pt, { c: C.rod, w: 6 });
    // sentence 1: the largest pull, the springs, the margin, each when the voice says it
    const said = v => c.ease((c.t - lerp(c.at(1), c.end(1), v)) / .5), g1 = said(.2), g2 = said(.33), g3 = said(.53), g4 = said(.62), g5 = said(.79), pull = load(48, 105).F - d, xr = ax.px(105);
    ui.line(ax.px(-105), ax.py(-386), xr, ax.py(-386), { a: g2, c: C.wheel, w: 4, dash: '14 9' }); ui.text(ax.px(104), ax.py(-386) + 34, 'Ressorts : 386 N', { a: g2, size: 25, w: 'd', fill: C.wheel, anchor: 'end' });
    ui.circle(xr, ax.py(pull), 10, { a: g1, c: '#fff', w: 3, fill: C.orange }); ui.text(xr - 18, ax.py(pull) + 32, `Avec la rafale : **${fr(pull)} N**`, { a: g1, size: 27, w: 'd', fill: C.orange, anchor: 'end', halo: 7 });
    ui.arrow(xr, ax.py(pull) + 12, xr, ax.py(-386) - 3, { a: g3, c: C.ink, w: 3, s: 14, both: 1 }); ui.text(xr - 18, ax.py(-386) - 14, 'Marge : 386 ÷ 271 = **1,4**', { a: g3, size: 25, w: 'd', anchor: 'end', halo: 7 });
    // the two ends of the curve, when the moving point is not there
    ui.text(ax.px(-105) + 24, ax.py(-176) + 22, '−176 N', { a: c.on(0) * c.ease((ra + 80) / 25), size: 27, w: 'b', fill: C.rod, halo: 7 }); ui.text(ax.px(0), ax.py(204) - 26, '204 N', { a: c.on(0) * c.ease((ra - 30) / 20), size: 27, w: 'b', fill: C.rod, anchor: 'middle', halo: 7 });
    ui.text(ax.px(-104), ax.py(330), 'Tige poussée', { a: c.on(0), size: 24, fill: C.soft }); ui.text(ax.px(-104), ax.py(-332), 'Tige tirée', { a: c.on(0), size: 24, fill: C.soft }); ui.text(ax.px(104), ax.py(255), 'Rafale : ± 95 N', { a: g, size: 24, w: 'd', fill: C.orange, anchor: 'end' });
    ui.circle(ax.px(ra), ax.py(F), 11, { c: '#fff', w: 3, fill: C.red }); ui.text(ax.px(Math.max(-72, Math.min(72, ra))) + 44 * c.ease(ra / 25) * c.ease((95 - ra) / 30), ax.py(F) - 26, `${fr(F)} N`, { size: 30, w: 'b', fill: C.red, anchor: 'middle', halo: 7 });
    ui.chip(930, 984, 'Plus au sud, à 43° : marge de 1,3', { a: g4, c: C.gold, size: 25 }); ui.chip(1860, 984, 'Un pan oublié : plus aucune marge', { a: g5, c: C.gold, size: 25, anchor: 'end' });
    ui.chip(930, 1034, 'Ressorts dépassés : 0,7 mm au plus, puis la molette revient', { a: c.on(2, 2), c: C.wheel, size: 25 }); ui.chip(930, 1034, 'Tige : ≈ 150 MPa, flexion comprise (estimée). Limite : 640 MPa', { a: c.on(3, 99, 2.5), c: C.green, size: 25 });
  },
  pointes(c, W, ui) {
    // seen from the south, telescope to the east (right). The section opens as far as the pivot axis. The arrows are the push of the tilt plate on the points
    const z = c.ease((c.t - lerp(c.at(0), c.end(0), .45)) / 3), g = c.ease((c.t - lerp(c.at(1), c.end(1), .63)) / 1.6), z2 = c.p(2, 0, 2.4), ra = 90 + 15 * g, L = load(48, 90), b = K.strut(48).lean * K.D, V = L.W - L.F * Math.cos(b), side = L.W * L.g[0] / 70, big = lerp(side + V / 2, 718, g), small = side - V / 2;
    const said = (i, v) => K.ease((c.t - lerp(c.at(i), c.end(i), v)) / .5);
    const cam = camOf(camOf({ at: [60, 27, 128], h: 470, az: 0, el: 0, shift: [330, 0] }, { at: [0, 27, 40], h: 142, az: 0, el: 0, shift: [330, 0] }, z), { at: [37, 27, 48], h: 66, az: 24, el: 8, shift: [240, -20] }, z2);
    ghosts(W, .34 * (1 - K.ease(z / .3)), { lat: 48, ra, dec: -115, floor: false, show: p => !p.kit, paint: p => ({ c: BODY(p), o: /PL-H05.*[13456]$/.test(p.name) ? 1 - z : 1 }), cut: z > 0 ? { n: [0, -1, 0], d: 75 - 102 * z, on: p => !/PL-H0[78].*pivot|PL-H06.*3/.test(p.name) } : null, cam: { lens: 5, ...cam } });
    const px = p => W.project(p).slice(0, 2), q = px(L.g), m = px([0, 27, 48]), w0 = c.on(0) * (1 - K.ease(z / .25)), yd = px([0, 27, -28])[1];
    // the overhang
    ui.line(m[0], m[1] - 40, m[0], yd + 14, { a: w0, c: C.tilt, w: 3, dash: '10 8' }); ui.line(q[0], q[1], q[0], yd + 14, { a: w0, c: C.red, w: 3, dash: '10 8' }); dim(ui, m[0], yd, q[0], yd, '201' + NB + 'mm', { a: w0 }); force(ui, q[0], q[1], [0, 1], 110, { a: w0 }); ui.circle(q[0], q[1], 12, { a: w0, c: '#fff', w: 3, fill: C.red }); ui.text(q[0] + 24, q[1] + 78, '149' + NB + 'N', { a: w0, size: 32, w: 'b', fill: C.red, halo: 8 });
    ui.arc3([0, 27, 48], [1, 0, 0], [0, 0, 1], 100, 150, 100, { a: w0, w: 9 }); ui.tag(null, 850, 520, '30' + NB + 'N·m', { a: w0 * said(0, .16), c: C.red, size: 30 });
    // forces on the two points
    const e = px([33.8, 27, 49.4]), o = px([-33.8, 27, 46.6]), a1 = c.on(1), s1 = a1 * said(1, .36) * (1 - g), y70 = px([0, 27, -7])[1], xa = px([-35, 27, 0])[0], xb = px([35, 27, 0])[0], w1 = K.ease((z - .7) / .3) * (1 - z2);
    ui.line(xa, y70 - 60, xa, y70 + 12, { a: w1, c: C.ink, w: 2, dash: '8 7' }); ui.line(xb, y70 - 60, xb, y70 + 12, { a: w1, c: C.ink, w: 2, dash: '8 7' }); dim(ui, xa, y70, xb, y70, '70' + NB + 'mm', { a: w1, dy: 38 }); ui.text((xa + xb) / 2, y70 + 96, 'Flèches : effort du plateau sur chaque pointe', { a: a1 * (1 - z2), size: 25, fill: C.soft, anchor: 'middle' });
    force(ui, e[0], e[1], [0, 1], big * .34, { a: a1, to: 1, w: 12 }); ui.text(e[0] + 26, e[1] - big * .34 + 30, `${fr(big)}${NB}N`, { a: a1 * said(1, .2), size: 40, w: 'b', fill: C.red, halo: 9 });
    force(ui, o[0], o[1], [0, -1], small * .34, { a: s1, to: 1, w: 12 }); ui.text(o[0] + 26, o[1] + small * .34 + 26, `${fr(small)}${NB}N`, { a: s1, size: 40, w: 'b', fill: C.red, halo: 9 });
    ui.card(70, 180, 520, 'Porte-à-faux', ['149 N × 201 mm = **30 N·m**'], { a: c.on(0, 1), c: C.ink, al: [said(0, .16)] });
    ui.card(70, 340, 520, 'Deux pointes, à 70 mm', ['30 N·m ÷ 70 mm = **429 N**, vers le bas d’un côté, vers le haut de l’autre', 'Poids et tige : **≈ 120 N** vers le bas, sur chaque pointe'], { a: c.on(1, 1), c: C.tilt });
    ui.card(70, 650, 520, 'Avec la rafale', ['7 N·m de plus sur chaque axe', 'Au pire angle de la monture : 105°'], { a: Math.min(g, c.on(1, 1)), c: C.orange });
    // sentence 2: load against clamping. The left of the picture fades, for the card
    const a2 = c.on(2), n = 1000 * .34; if (a2 > .004) ui.raw(`<defs><linearGradient id='left5'><stop offset='.33' stop-color='#f8f9fb'/><stop offset='.5' stop-color='#f8f9fb' stop-opacity='0'/></linearGradient></defs><rect width='1920' height='1080' fill='url(#left5)' opacity='${z2.toFixed(3)}'/>`);
    const at = q => c.ease((c.t - lerp(c.at(2), c.end(2), q)) / .5), d = dirPx(W, [54, 27, 48], [-1, 0, 0]), h = px([53.5, 27, 48]), b0 = px([36.5, 27, 48]), a3 = at(.12) * a2, a4 = at(.32) * a2, a5 = at(.62) * a2, a6 = at(.86) * a2;
    force(ui, b0[0], b0[1], [-d[0], -d[1]], 718 * .34, { a: a3, w: 9 }); ui.tag([b0[0] - d[0] * 120, b0[1] - d[1] * 120], 1650, 860, 'Le cône repousse la vis', { a: a3, c: C.red, size: 30, sub: '718 N au plus, sans frottement' });
    force(ui, h[0], h[1], d, n, { a: a4, to: 1, c: C.wheel, w: 12 }); ui.text(1800, h[1] + 78, 'Serrage : ≈ 1' + NB + '000' + NB + 'N', { a: a4, size: 32, w: 'b', fill: C.wheel, anchor: 'end', halo: 9 });
    ui.arc3([57, 27, 48], [0, 1, 0], [0, 0, 1], 10.5, 200, -20, { a: a5, col: C.wheel, w: 8 }); ui.tag(null, 1640, 280, '1,5' + NB + 'N·m, à l’outil dynamométrique', { a: a5, c: C.wheel }); ui.tag([b0[0] - 54, b0[1] + 6], 930, 760, 'Pointe graissée', { a: a6, c: C.gold });
    ui.card(70, 180, 560, 'Une pointe : charge et serrage', [], { a: a2, c: C.wheel, h: 500 }); const X = v => 98 + v * .39, bar = (y, t, v0, v1, col, a) => { ui.text(98, y, t, { a, size: 26 }); ui.rect(X(v0), y + 16, X(v1) - X(v0), 26, { a, fill: col, r: 5 }); if (v1 > 718) for (const [k, w] of [['#fff', 9], [C.red, 4]]) ui.line(X(718), y + 12, X(718), y + 46, { a, c: k, w }); };
    bar(290, 'Charge, dans le pire cas : **718 N**', 0, 718, C.red, a2); bar(390, 'Serrage visé : **1' + NB + '000 N**', 0, 1000, C.wheel, a4); bar(490, 'Selon le frottement : **800 à 1' + NB + '250 N**', 800, 1250, '#9db8e6', a5);
    ui.text(98, 590, 'Marge : **1,1 à 1,7**', { a: a5, size: 28 }); ui.chip(98, 642, 'Hypothèse : frottement de 0,12 à 0,20', { a: a5, c: C.gold, size: 24 });
  },
  vent(c, W, ui) {
    // seen from above, north at the top. First the wind on the telescope, then the azimuth plate alone: gust against friction. Sentence 2: the test, without the mount, before the rod end is fixed
    const z = c.ease((c.t - lerp(c.at(0), c.end(0), .42)) / 3), z2 = c.p(2, 0, 2.4), hid = p => /tilt|yoke|rod$|wheel/.test(p.body) || /PL-H0[78].*(pivot|yoke)/.test(p.name), end = c.end(2) - c.at(2), F = 18 * c.ease((c.t - c.at(2) - 2.2) / (end * .38)), px = p => W.project(p).slice(0, 2);
    ghosts(W, .34 * (1 - K.ease(z / .35)), { lat: 48, ra: 90, dec: 0, floor: false, show: p => !p.kit, paint: p => ({ c: BODY(p), o: hid(p) ? 1 - z : /PL-H02|on the rod end/.test(p.name) ? 1 - z2 : p.id === 'PL-B02' ? 1 - .6 * z : 1 }), cam: { az: 0, el: 89.9, lens: 6, ...camOf(camOf({ at: [110, 60, 60], h: 800, shift: [330, -35] }, { at: [0, 0, 20], h: 190, shift: [340, 30] }, z), { at: [0, 0, 20], h: 568, shift: [-150, -90] }, z2) } });
    // the gust: wind from the south on the tube, to the east of the axis
    const w0 = c.on(0) * (1 - K.ease(z / .25)), said0 = K.ease((c.t - lerp(c.at(0), c.end(0), .2)) / .5), O = px([0, 0, 20]); for (const x of [130, 170, 210]) { const q = px([x, -195, 100]); ui.arrow(q[0], q[1] + 130, q[0], q[1], { a: w0, c: C.orange, w: 8 }); } ui.text(px([230, 0, 100])[0], 960, 'Vent', { a: w0, size: 32, w: 'b', fill: C.orange }); ui.circle(O[0], O[1], 9, { a: w0, c: '#fff', w: 3, fill: C.red });
    ui.arc3([0, 0, 60], [1, 0, 0], [0, 1, 0], 135, 100, 175, { a: w0, w: 9 }); ui.text(px([-135, 95, 60])[0], px([0, 118, 60])[1], '7' + NB + 'N·m', { a: w0 * said0, size: 38, w: 'b', fill: C.red, anchor: 'end', halo: 8 });
    // the plate: gust in one direction, friction in the other
    const w1 = K.ease((z - .75) / .25) * (1 - K.ease(z2 / .3)), tag = (p, x, y, t, a, col) => ui.tag(p, x, y, t, { a, c: col });
    ui.arc3([0, 0, 20], [1, 0, 0], [0, 1, 0], 61, 38, 142, { a: w1, w: 12 }); ui.text(1590, 268, 'Rafale : 7' + NB + 'N·m', { a: w1, size: 32, w: 'b', fill: C.red, halo: 8 }); ui.arc3([0, 0, 20], [1, 0, 0], [0, 1, 0], 61, -58, -122, { a: w1, col: C.green, w: 12 }); ui.text(1300, 985, 'Frottement', { a: w1, size: 32, w: 'b', fill: C.green, halo: 8, anchor: 'middle' });
    tag([-14, 20, 18], 745, 430, 'Toile sous le plateau', w1, C.gold); tag([-26, -3, 26], 745, 580, 'Toile sous\nles 3 rondelles', w1, C.gold); tag([-20.5, -40, 18], 745, 900, 'Vis : environ 16′ de jeu', w1, C.wheel);
    // the figures
    ui.card(70, 180, 500, 'Rafale de calcul', ['**7 N·m**, supposée'], { a: c.on(0), c: C.red, al: [said0] });
    const a1 = c.on(1), X = v => 100 + v * 21.5, y = 640; ui.card(70, 330, 500, 'Frottement, calculé', ['Sous le plateau : 5 à 10 N·m', 'Sous les 3 rondelles : 4 à 8 N·m', 'Ensemble : **9 à 18 N·m**'], { a: a1, c: C.green, h: 440 });
    ui.rect(X(0), y - 9, X(20) - X(0), 18, { a: a1, fill: '#e3e8ee', r: 4 }); ui.rect(X(9), y - 16, (X(18) - X(9)) * c.p(1, .4, 1.4), 32, { a: a1, fill: C.green, r: 5 }); ui.line(X(7), y - 26, X(7), y + 26, { a: a1, c: C.red, w: 6 }); ui.text(X(7), y - 36, 'Rafale', { a: a1, size: 24, w: 'd', fill: C.red, anchor: 'middle' }); for (const v of [0, 7, 9, 18]) ui.text(X(v), y + 54, v, { a: a1, size: 24, w: 'd', fill: v === 7 ? C.red : C.ink, anchor: 'middle' }); ui.text(X(20) + 4, y + 54, 'N·m', { a: a1, size: 24, fill: C.soft, anchor: 'middle' });
    ui.chip(96, 744, 'Coefficient 0,06 à 0,12 : jamais mesuré', { a: c.on(1, 99, 3), c: C.gold, size: 24 });
    // the test with a luggage scale
    const a2 = K.ease((z2 - .7) / .3), o = px([0, 0, 56]), e = px([500, 0, 56]), l = px([-60, 0, 56]), th = 28; if (a2 > 0) {
      ui.rect(l[0], o[1] - th, e[0] + 26 - l[0], 2 * th, { a: a2, fill: '#c9b48a', stroke: C.ink, sw: 2, r: 4 }); for (const x of [-41.5, 41.5]) { const q = px([x, 0, 56]); ui.rect(q[0] - 15, q[1] - 40, 30, 80, { a: a2, fill: '#59636e', stroke: C.ink, sw: 2, r: 5 }); }
      dim(ui, o[0], o[1] - 150, e[0], o[1] - 150, '0,5' + NB + 'm', { a: a2, size: 32 }); ui.line(o[0], o[1] - 165, o[0], o[1], { a: a2, c: C.ink, w: 2, dash: '8 7' }); ui.line(e[0], o[1] - 165, e[0], o[1] - th, { a: a2, c: C.ink, w: 2, dash: '8 7' }); ui.circle(o[0], o[1], 7, { a: a2, c: '#fff', w: 2.5, fill: C.ink });
      ui.tag([11.2, -40, 16], 790, 660, 'Rotule pas encore fixée', { a: a2, c: '#a8404a' }); ui.line(e[0], o[1], e[0], o[1] + 110, { a: a2, c: C.ink, w: 4 }); ui.circle(e[0], o[1], 8, { a: a2, c: C.ink, w: 3, fill: '#fff' }); ui.rect(e[0] - 62, o[1] + 108, 124, 190, { a: a2, fill: '#3a4048', stroke: C.ink, sw: 2, r: 18 }); ui.rect(e[0] - 50, o[1] + 134, 100, 62, { a: a2, fill: '#dfeadf', r: 8 }); ui.text(e[0], o[1] + 176, fr(F) + NB + 'N', { a: a2, size: 34, w: 'b', anchor: 'middle' }); ui.text(e[0], o[1] + 250, 'Peson', { a: a2, size: 25, w: 'd', fill: '#fff', anchor: 'middle' });
      force(ui, e[0], o[1] + 306, [0, 1], 40 + F * 4, { a: a2, w: 11 }); ui.text(o[0] + 190, o[1] + 130, `${fr(F)}${NB}N × 0,5${NB}m = **${fr(Math.round(F) / 2, 1)}${NB}N·m**`, { a: a2, size: 34 });
      const at = q => K.ease((c.t - lerp(c.at(2), c.end(2), q)) / .5), g1 = at(.5), g2 = at(.72), Y = 960, Z = v => 760 + v * 21; ui.rect(Z(0), Y - 9, Z(40) - Z(0), 18, { a: g1, fill: '#d5dce4', r: 4 }); ui.rect(Z(18), Y - 16, Z(37) - Z(18), 32, { a: g1, fill: C.green, r: 5 }); ui.text((Z(18) + Z(37)) / 2, Y - 34, 'Attendu', { a: g1, size: 27, w: 'b', fill: C.green, anchor: 'middle' }); for (const [v, a] of [[0, g1], [14, g2], [18, g1], [37, g1]]) ui.text(Z(v), Y + 56, fr(v), { a, size: 25, w: 'd', fill: v === 14 ? C.red : C.ink, anchor: 'middle' }); ui.text(Z(40) + 6, Y + 56, 'N', { a: g1, size: 25, fill: C.soft });
      ui.line(Z(14), Y - 26, Z(14), Y + 26, { a: g2, c: C.red, w: 6 }); ui.text(Z(14) - 14, Y - 34, 'Aucune marge', { a: g2, size: 27, w: 'b', fill: C.red, anchor: 'end' });
    }
  },
  moteurs(c, W, ui) {
    // the kit comes in, then both axes move at the real speed: never more than 9 arcmin per second in altitude, 27 in azimuth
    const k = c.ease((c.now - .3) / 3), t0 = 3.6, m = c.ease((c.now - t0) / (c.len - t0 + 1)), n = c.len - t0 + 1, dl = Math.min(2, 5.5 * n / 60), dz = Math.min(9, 17 * n / 60), q = p => /PL-P07|PL-K06/.test(p.name) || p.body === 'yoke';
    W.draw({ lat: 48.5 - dl * m, az: -dz / 2 + dz * m, kit: true, off: p => p.kit ? (q(p) ? [0, -70 * (1 - k), -6 * (1 - k)] : [-100 * (1 - k), 0, 0]) : null, cam: { at: [-14, -30, 40], az: -34, el: 26, h: 236, lens: 14, shift: [300, 10] } });
    const a = K.ease((c.t - 3.2) / .5); ui.tag(W.center('PL-P07'), 1640, 330, 'Altitude', { a, c: C.ink, size: 30, sub: 'pignon de 10 dents,\nmolette de 46' }); ui.tag(W.bodyPoint('az', [-57, -55.5, 12]), 960, 950, 'Azimut', { a, c: C.ink, size: 30, sub: 'courroie, 16 et 48 dents' });
    const at = v => K.ease((c.t - lerp(c.at(0), c.end(0), v)) / .5);
    ui.card(70, 180, 500, 'Kit moteur, en option', ['2 moteurs, 7 pièces imprimées', 'Pièces usinées : **inchangées**'], { a: c.on(0), c: C.wheel });
    const g = at(.2), X = v => 116 + (v - 20) * 9, y = 500; ui.card(70, 385, 500, 'Latitude', [], { a: g, c: C.ink, h: 200 }); ui.rect(X(20), y - 14, X(50) - X(20) - 2, 30, { a: g, fill: C.wheel, r: 5 }); ui.rect(X(50) + 2, y - 14, X(65) - X(50), 30, { a: g, fill: '#c5ced8', r: 5 }); ui.text((X(20) + X(50)) / 2, y + 9, 'par moteur', { a: g, size: 24, w: 'd', fill: '#fff', anchor: 'middle' }); ui.text((X(50) + X(65)) / 2, y + 9, 'à la main', { a: g, size: 24, w: 'd', anchor: 'middle' }); for (const v of [20, 50, 65]) ui.text(X(v), y + 52, v + '°', { a: g, size: 24, w: 'd', anchor: 'middle' });
    const s = at(.55); ui.card(70, 610, 500, 'Pas de fin de course', ['À monter après les essais à la main'], { a: s, c: C.red });
    // torque in hand
    const b = c.on(1), Z = v => 98 + v * 165, y2 = 850; ui.card(70, 760, 500, 'Couple : disponible ÷ nécessaire', [], { a: b, c: C.green, h: 285 }); ui.line(Z(1), y2 - 24, Z(1), y2 + 122, { a: b, c: C.red, w: 3, dash: '8 7' }); ui.text(Z(1), y2 + 152, '1', { a: b, size: 24, w: 'd', fill: C.red, anchor: 'middle' }); ui.text(Z(1) + 34, y2 + 152, 'Frottements supposés', { a: b, size: 24, fill: C.soft });
    // both motors at the worst, 1.1; then what each has with a normal friction, when the voice says it
    for (const [y, n, top, x, f, d] of [[y2 - 4, 'altitude', 1.45, Z(1.45) + 12, .2, 1.1], [y2 + 66, 'azimut', 2.5, Z(1.1) + 10, .66, .9]]) { const v = b * c.ease((c.t - lerp(c.at(1), c.end(1), f)) / d), t = `${n} **1,1**`; ui.rect(Z(0), y, (Z(1.1) - Z(0)) * c.p(1, 0, .7), 30, { a: b, fill: C.wheel, r: 5 }); if (v > .004) ui.rect(Z(1.1), y, (Z(top) - Z(1.1)) * v, 30, { a: b, fill: '#9db8e6', r: 5 }); ui.text(x, y + 24, t, { a: b, size: 24 }); ui.text(x + width(t, 24) + 5, y + 24, `${NB}à **${fr(top, top === 2.5 ? 1 : 2)}**`, { a: v, size: 24 }); }
    ui.text(1420, 1030, 'Mouvement à la vitesse réelle', { a: a, size: 25, fill: C.soft, anchor: 'middle' });
  },
};
