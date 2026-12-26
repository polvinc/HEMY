// Chapter 0: what the review is about, and what the base is for
import { C, K, fr, CHAPTERS, BODY } from '../lib.js';
const noKit = p => !p.kit, S48 = Math.sin(48 * K.D), C48 = Math.cos(48 * K.D), GREY = '#cfd5dc';
const POLE = [0, C48, S48], EAST = [1, 0, 0], UP = [0, -S48, C48];                 // direction of the pole at 48 degrees, and the two directions across it
const go = (o, d, l) => o.map((v, i) => v + d[i] * l), sub = (a, b) => a.map((v, i) => v - b[i]), dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0);
// colour a -> b in 16 steps, so that few materials are made
const mix = (a, b, k) => { k = Math.round(Math.max(0, Math.min(1, k)) * 16) / 16; const h = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)), x = h(a), y = h(b); return '#' + x.map((v, i) => Math.round(v + (y[i] - v) * k).toString(16).padStart(2, '0')).join(''); };
// value between key frames [[t, v], ...]: smooth, at rest on each of them
const keys = (t, L) => { if (t <= L[0][0]) return L[0][1]; for (let i = 1; i < L.length; i++) if (t < L[i][0]) return K.lerp(L[i - 1][1], L[i][1], K.ease((t - L[i - 1][0]) / (L[i][0] - L[i - 1][0]))); return L.at(-1)[1]; };

// one stage in the life of the base. ok, no: 0 to 1, the green tick or the red cross comes in, sub2 takes the place of sub
function stage(ui, x, y, w, t, s, { ok = 0, no = 0, now = 0, s2 = s } = {}) {
  const k = Math.max(ok, no), c = now ? C.blue : mix(C.dim, no ? C.red : C.green, k), X = x + w - 6, Y = y + 4, m = x + w / 2, o = { size: 24, anchor: 'middle' };
  ui.rect(x, y, w, 104, { fill: now ? c : '#fff', stroke: c, sw: 3, r: 12 }); ui.text(m, y + 45, t, { size: 28, w: 'b', anchor: 'middle', fill: now ? '#fff' : C.ink });
  if (s2 === s) ui.text(m, y + 82, s, { ...o, fill: now ? '#fff' : C.soft }); else { ui.text(m, y + 82, s, { ...o, fill: C.soft, a: Math.max(0, 1 - 2 * k) }); ui.text(m, y + 82, s2, { ...o, w: 'd', fill: c, a: Math.max(0, 2 * k - 1) }); }
  ui.group(k, () => { ui.circle(X, Y, 19, { c: '#fff', w: 3, fill: c }); const l = { c: '#fff', w: 4.5 }; if (ok) ui.poly([[X - 9, Y], [X - 2, Y + 8], [X + 10, Y - 8]], l); else { ui.line(X - 7, Y - 7, X + 7, Y + 7, l); ui.line(X + 7, Y - 7, X - 7, Y + 7, l); } });
}

// mount and telescope with an opacity (0 to 1 each). The engine has only "there" or "not there": the materials are replaced for one picture, then put back
let MESH = null;
function drawFaded(W, s, mount, ota) {
  const on = k => k > .02, a = q => ({ k: +q.toFixed(3) });                          // an object is "true" for the engine, and it goes into the signature of the picture
  if (!MESH) { W.draw({ ...s, mount: true, ota: false }); const L = ['mf', 'mr', 'md'].flatMap(b => W.bodies[b].children), see = L.map(m => m.visible); W.draw({ ...s, mount: true, ota: true }); MESH = L.map((m, i) => ({ ms: m.material, own: [...m.material], soft: m.material.map(x => { const y = x.clone(); y.transparent = true; return y; }), ota: !see[i] })); }
  for (const q of MESH) { const k = q.ota ? ota : mount; if (k < .98) q.soft.forEach((x, i) => { x.opacity = k; q.ms[i] = x; }); }
  W.draw({ ...s, mount: on(mount) && a(mount), ota: on(ota) && a(ota) }); for (const q of MESH) q.own.forEach((x, i) => { q.ms[i] = x; });
}

// Earth, a place at 48 degrees north and its horizon, seen from the west as the 3D picture: the pole is on the left
function earth(ui, x, y, a) {
  if (a <= .004) return; const X = x + 262, Y = y + 376, R = 118, d = [-C48, -S48], P = (o, l) => [o[0] + d[0] * l, o[1] + d[1] * l], O = [X, Y], S = [X, Y - R], ax = { c: C.red, w: 4, dash: '26 9 5 9' };
  ui.group(a, () => {
    ui.card(x, y, 520, 'Deux axes parallèles', [], { c: C.blue, h: 610 });
    ui.circle(X, Y, R, { c: C.blue, w: 3, fill: '#dbe6f6' }); ui.line(X - R * S48, Y + R * C48, X + R * S48, Y - R * C48, { c: C.blue, w: 2, dash: '3 8' });
    ui.line(X - 200, S[1], X + 222, S[1], { c: C.soft, w: 3 }); ui.line(...P(O, -172), ...P(O, 146), ax); ui.line(...S, ...P(S, 180), ax); ui.circle(...S, 9, { c: '#fff', w: 3, fill: C.ink });
    const r = 78, e = P(S, r); ui.path(`M${S[0] - r} ${S[1]}A${r} ${r} 0 0 1 ${e[0]} ${e[1]}`, { c: C.ink, w: 3 }); ui.text(S[0] - 116, S[1] - 26, '48°', { size: 28, w: 'b', anchor: 'middle' });
    ui.text(P(S, 180)[0] + 26, P(S, 180)[1] + 12, 'Axe de la monture', { size: 25, w: 'd', fill: C.red }); ui.text(P(O, -172)[0] + 60, Y + R + 40, 'Axe de la Terre', { size: 25, w: 'd', fill: C.red, anchor: 'end' });
    ui.text(X + 222, S[1] - 14, 'Horizon', { size: 25, fill: C.soft, anchor: 'end' }); ui.text(x + 26, y + 582, 'L’angle avec l’horizon est la latitude.', { size: 25 });
  });
}
// where the mount axis points, looking toward the pole: east on the right
const aim = (lat, az) => [Math.cos(lat * K.D) * Math.sin(az * K.D), Math.cos(lat * K.D) * Math.cos(az * K.D), Math.sin(lat * K.D)];
const sky = d => [Math.asin(dot(d, EAST)) / K.D, Math.asin(dot(d, UP)) / K.D];
function target(ui, x, y, a, lat, az, path) {
  if (a <= .004) return; const X = x + 260, Y = y + 238, g = 22.5, [u, v] = sky(aim(lat, az)), off = Math.acos(Math.min(1, dot(aim(lat, az), POLE))) / K.D;
  ui.group(a, () => {
    ui.card(x, y, 520, 'Où pointe l’axe', [], { c: C.red, h: 540 }); ui.chip(x + 496, y + 48, 'Exemple', { c: C.soft, size: 24, anchor: 'end' });
    for (const r of [2, 4, 6]) ui.circle(X, Y, r * g, { c: C.line, w: 2 }); ui.line(X - 150, Y, X + 150, Y, { c: C.line, w: 2 }); ui.line(X, Y - 150, X, Y + 150, { c: C.line, w: 2 });
    ui.text(X + 4.4 * g + 6, Y + 4.4 * g + 18, '6°', { size: 24, fill: C.soft }); ui.text(X - 164, Y + 9, 'Ouest', { size: 24, fill: C.soft, anchor: 'end' }); ui.text(X + 164, Y + 9, 'Est', { size: 24, fill: C.soft });
    ui.line(X - 22, Y, X + 22, Y, { c: C.ink, w: 4 }); ui.line(X, Y - 22, X, Y + 22, { c: C.ink, w: 4 }); ui.rect(X + 10, Y - 42, 58, 30, { r: 4 }); ui.text(X + 14, Y - 20, 'Pôle', { size: 24, w: 'd' });
    ui.poly(path.map(q => { const s = sky(aim(...q)); return [X + s[0] * g, Y - s[1] * g]; }), { c: C.red, w: 3, dash: '3 8' }); ui.circle(X + u * g, Y - v * g, 11, { c: '#fff', w: 3, fill: C.red });
    ui.text(x + 26, y + 424, `Altitude : **${fr(lat, 1)}°**`, { size: 26 }); ui.text(x + 26, y + 466, `Azimut : **${fr(Math.abs(az), 1)}°**${az < -.05 ? ' vers l’ouest' : ''}`, { size: 26 }); ui.text(x + 26, y + 508, `Écart avec le pôle : {${off < .05 ? 'green' : 'red'}:**${fr(off, 1)}°**}`, { size: 26 });
  });
}
// hours of tracking: k from 0 to 1 is 4 hours
function night(ui, x, y, a, k) {
  if (a <= .004) return; const m = Math.round(k * 240), X = x + 104, w = 372, Y = y + 158;
  ui.group(a, () => {
    ui.card(x, y, 520, 'Pendant la nuit', [], { c: C.blue, h: 262 }); ui.chip(x + 496, y + 48, 'Accéléré', { c: C.soft, size: 24, anchor: 'end' });
    ui.text(x + 26, y + 98, `Suivi : **${Math.floor(m / 60)} h ${String(m % 60).padStart(2, '0')}**, la monture tourne de **${fr(k * RUN)}°**`, { size: 25 });
    ui.rect(x + 26, Y - 28, 66, 28, { fill: C.gold, r: 5 }); ui.rect(X, Y - 28, w, 28, { fill: '#e3e8ee', r: 5 }); if (k > .01) ui.rect(X, Y - 28, w * k, 28, { fill: C.blue, r: 5 });
    for (let i = 1; i < 5; i++) { ui.line(X + w * i / 4, Y + 3, X + w * i / 4, Y + 11, { c: C.dim, w: 2 }); ui.text(X + w * i / 4, Y + 36, i + ' h', { size: 24, fill: C.soft, anchor: 'middle' }); }
    ui.text(x + 26, y + 236, '{gold:**Réglage**}, puis {blue:**suivi des étoiles**}', { size: 25 });
  });
}
const RUN = 4 * 15.041;                                                             // degrees in 4 hours, at the speed of the stars
const ramp = (k, r = .12) => { k = Math.max(0, Math.min(1, k)); const v = 1 / (1 - r); return k < r ? v * k * k / 2 / r : k > 1 - r ? 1 - v * (1 - k) ** 2 / 2 / r : v * (k - r / 2); };   // even speed, soft start and end

export default {
  // the base alone turns slowly. Sentence 1: chapters, and the stages of the base. Sentence 2: it becomes a drawing, since nobody has built it
  objet(c, W, ui) {
    const d = c.end(2) - c.at(2), k = c.p(2, .3 * d, 2), m = c.p(1, 0, 1.6);
    W.draw({ lat: 48, show: noKit, paint: p => mix(BODY(p), '#fbfcfd', k), cam: { at: [0, -8, 50], az: -78 + 128 * c.t / c.T, el: 24, h: c.lerp(205, 232, m), lens: 14, shift: c.lerp([230, 40], [290, -40], m) } });
    ui.card(70, 190, 520, 'La base, sans les moteurs', ['Masse : **1,05 kg**', 'Latitude : **20 à 65°**', 'Azimut : **± 6°**'], { a: c.on(0), c: C.blue }); ui.chip(566, 238, 'Calculé', { a: c.on(2, 99, .62 * d), c: C.red, size: 24, anchor: 'end' });
    const a = c.on(1); ui.rect(70, 432, 520, 428, { a, sh: 1 });
    CHAPTERS.forEach((q, i) => ui.group(a * c.p(1, .25 + i * .22, .5), () => { const now = !i, Y = 475 + i * 40; ui.circle(106, Y - 9, 17, { c: '#fff', w: 0, fill: now ? C.blue : '#dfe5ec' }); ui.text(106, Y - .5, q.n, { size: 24, w: 'b', anchor: 'middle', fill: now ? '#fff' : C.soft }); ui.text(138, Y, q.t, { size: 26, w: now || i === 9 ? 'b' : 'm', fill: now ? C.blue : C.ink }); }));
    const ok = c.on(2, 99, .14 * d), no = c.on(2, 99, .43 * d), w = 324, X = i => 70 + 363 * i;
    ui.group(c.on(1, 99, 1), () => {
      for (let i = 0; i < 4; i++) ui.arrow(X(i) + w + 6, 960, X(i + 1) - 6, 960, { c: C.dim, w: 3, s: 13 });
      stage(ui, X(0), 908, w, 'Dessinée', 'plans et modèle 3D', { ok }); stage(ui, X(1), 908, w, 'Calculée', 'efforts, déformations', { ok }); stage(ui, X(2), 908, w, 'Vérifiée', 'par vous, maintenant', { now: 1 });
      stage(ui, X(3), 908, w, 'Construite', 'un exemplaire ?', { no, s2: 'jamais' }); stage(ui, X(4), 908, w, 'Mesurée', 'par des essais', { no, s2: 'jamais' });
    });
  },

  // 0: the mount follows the stars round its axis, which misses the pole. 1: the base brings it on the pole, altitude then azimuth.
  // 2: the base stays still, the mount turns 60 degrees = 4 hours. 3: the base alone, fine adjustment against stiff support
  fonction(c, W, ui) {
    const t = c.t, [a1, a2, a3] = [1, 2, 3].map(c.at), e1 = c.end(1), d1 = e1 - a1, d2 = c.end(2) - a2, d3 = c.end(3) - a3, H = [a1 + .37 * d1, a1 + .64 * d1, a1 + .7 * d1, a2 + .55 * d2];
    const lat = keys(t, [[H[0], 43], [H[1], 48]]), az = keys(t, [[H[2], -5], [a1 + .97 * d1, 0]]), slew = keys(t, [[a2 + .3, 0], [H[3], 1]]), k0 = ramp(t / (a1 - .1)), k2 = ramp((t - H[3]) / (c.end(2) + .2 - H[3]));
    // the star passes over the meridian, then goes down in the west: telescope on the east side, away from the camera
    const ra = t < a1 ? 85 - RUN * k0 : t < a2 ? keys(t, [[a1, 85 - RUN], [a1 + 1.6, 0]]) : 85 * slew - RUN * k2, dec = t < a2 ? keys(t, [[a1, -45], [a1 + 1.6, 0]]) : -45 * slew;
    // camera: at y z, side, height, picture height, length of the axis, shift
    const wide = [40, 150, -55, 12, 1060, 420, 300, 100], near = [20, 105, -55, 12, 460, 230, 260, 80], q = keys(t, [[a1 - .2, wide], [a1 + 2.4, near], [a2 - .1, near], [a2 + 2.4, wide], [a3 - .25, wide], [a3 + 1.6, [-8, 50, -40, 22, 215, 420, 310, 10]]]);
    const mount = 1 - c.p(3, -.1, .9), ota = Math.min(mount, Math.max(1 - c.p(1, 0, 1.1), c.p(2, 1.5, 1.1))), f = c.on(3, 99, .4), r = c.on(3, 99, .3 * d3), both = c.on(3, 99, .56 * d3), wheel = p => p.body === 'wheel' || p.body === 'azs';
    drawFaded(W, { lat, az, ra, dec, tripod: { R: 430, H: 700 }, show: noKit, paint: p => mix(BODY(p), GREY, (wheel(p) ? r : f * (1 - r)) * (1 - both)), cam: { at: [0, q[0], q[1]], az: q[2], el: q[3], h: q[4], lens: 14, shift: [q[6], q[7]] } }, mount, ota);
    // axis, pole and stars. The stars turn by the same angle as the mount: from the east, over the pole, to the west
    const O = [0, 27 + 7 * C48 - 26 * S48, 48 + 7 * S48 + 26 * C48], L = q[5], N = go(O, POLE, L), s3 = 1 - c.p(3, -.2, .5), tip = W.F(0, L), n = W.project(N);
    ui.group(s3, () => {
      for (const [k, m] of [[.13, 3], [.24, 4]]) { ui.arc3(N, EAST, UP, k * L, 0, 360, { col: '#c3ccd6', w: 2, head: 0 }); for (let i = 0; i < m; i++) { const b = 360 / m * i + 100 * k + RUN * (k0 + k2); ui.arc3(N, EAST, UP, k * L, b - 32, b, { col: '#8496ab', w: 4, head: 0 }); ui.dot3(go(go(N, EAST, k * L * Math.cos(b * K.D)), UP, k * L * Math.sin(b * K.D)), { c: '#5d7188', r: 7 }); } }
      ui.tag(N, n[0] - 235, n[1] - 60, 'Pôle céleste');
      ui.line3(W.F(0, -30), tip, { c: C.red, w: 4.5, dash: '26 9 5 9' }); ui.line(n[0] - 18, n[1], n[0] + 18, n[1], { w: 4 }); ui.line(n[0], n[1] - 18, n[0], n[1] + 18, { w: 4 }); ui.dot3(tip, { c: C.red, r: 8 });
    });
    ui.tag(W.F(0, L * .55), 820, 590, 'Axe de la monture', { a: c.on(0, 0), c: C.red }); ui.tag(W.F(-24, 78, -24), 900, 800, 'Monture', { a: c.on(0, 0) });
    ui.tag(W.bodyPoint('md', [-190, 0, -60]), 1720, 400, 'Télescope', { a: c.on(0, 0) });
    earth(ui, 70, 190, c.on(0, 0));
    // sentence 1: what moves
    const near1 = [47.5, -60, 34]; ui.tag(W.F(40, 40, 62), 1720, 420, 'Monture', { a: c.on(1, 1, 1.2) }); ui.tag(near1, 1720, 690, 'Base', { a: c.on(1, 1, 1.5) }); ui.tag([0, -66, -68], 1720, 940, 'Trépied', { a: c.on(1, 1, 1.8) });
    const m1 = c.on(1, 1, .35 * d1), m2 = c.on(1, 1, .68 * d1);
    ui.arc3([0, 27, 48], [0, 1, 0], [0, 0, 1], 215, 18, 40, { a: m1, col: C.tilt, w: 8 }); ui.arc3([0, 0, -13], EAST, [0, 1, 0], 88, -95, -195, { a: m2, col: C.az, w: 8 });
    ui.tag(null, 730, 470, 'Altitude', { a: m1, c: C.tilt }); ui.tag(null, 960, 990, 'Azimut', { a: m2, c: C.az });
    const path = []; for (let i = 0; i <= 20; i++) { const x = 43 + 5 * i / 20; if (x <= lat) path.push([x, -5]); } for (let i = 0; i <= 20; i++) { const x = -5 + 5 * i / 20; if (lat >= 48 && x <= az) path.push([48, x]); } path.push([lat, az]);
    target(ui, 70, 190, c.on(1, 2), lat, az, path); night(ui, 70, 760, c.on(2, 2), k2);
    ui.tag([-47.5, 22, 24], 950, 900, 'Base immobile', { a: c.on(2, 2, .61 * d2), c: C.az });
    // sentence 3: two demands
    const g = c.on(3, 99, .56 * d3), arcs = c.on(3, 99, 1.1) * (1 - r);
    ui.card(70, 200, 640, 'Un réglage fin', ['Une dent de molette : environ **1′** (1/60°)', 'Il faut des vis et des articulations'], { a: f, c: C.wheel }); ui.card(70, 640, 640, 'Un support rigide', ['1 N·m sur le télescope : environ **5″** (1/720°)', 'Il ne faut ni jeu, ni souplesse'], { a: r, c: C.az });
    ui.arrow(140, 394, 140, 620, { a: g, c: C.ink, w: 7, both: 1 }); ui.text(184, 500, 'Chaque articulation peut ajouter', { a: g, size: 28, w: 'd' }); ui.text(184, 538, 'du jeu et de la souplesse', { a: g, size: 28, w: 'd' });
    ui.text(96, 862, 'À 48° de latitude. Calculé, non mesuré.', { a: r, size: 24, fill: C.soft });
    const d = (a, b) => sub(W.S(...a), W.S(...b)), z0 = W.S(0, 2, 0); ui.arc3(z0, EAST, d([1, 0, 0], [0, 0, 0]), 31, -150, -30, { a: arcs, col: C.wheel, w: 7, both: 1 }); ui.arc3([-66, -40, 15.7], [0, 1, 0], [0, 0, 1], 22, 110, 250, { a: arcs, col: C.wheel, w: 7, both: 1 });
    const F0 = W.F(0, 0); ui.arrow3(go(F0, [0, 0, 1], 50), go(F0, [0, 0, 1], 13), { a: r, w: 10 }); ui.tag(null, 1010, 240, 'Monture et télescope', { a: r, c: C.red, sub: '15,2 kg, soit 149 N' });
  },
};
