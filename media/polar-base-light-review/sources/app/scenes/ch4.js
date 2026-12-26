// Chapter 4: play and joints
import { C, K, fr, BODY, COL } from '../lib.js';
const L = K.lerp, seg = (u, a, b) => K.ease((u - a) / (b - a)), DARK = '#39424d', NB = '\u00a0';
const mix = (a, b, k) => k <= 0 ? a : k >= 1 ? b : '#' + [1, 3, 5].map(i => Math.round(L(parseInt(a.slice(i, i + 2), 16), parseInt(b.slice(i, i + 2), 16), Math.round(k * 25) / 25)).toString(16).padStart(2, '0')).join('');
const camera = (a, b, k) => Object.fromEntries(Object.keys(a).map(q => [q, L(a[q], b[q], k)]));
// the background of the page again: to hide the 3D picture, or its part under the title
const veil = (ui, a, x = 0, y = 0, w = 1920, h = 1080) => { if (a > .004) ui.raw(`<defs><radialGradient id='bgm' gradientUnits='userSpaceOnUse' cx='0' cy='0' r='1' gradientTransform='translate(729.6 432) scale(2304 972)'><stop offset='0' stop-color='#fff'/><stop offset='.45' stop-color='#f3f5f7'/><stop offset='1' stop-color='#dfe5eb'/></radialGradient></defs><rect x='${x}' y='${y}' width='${w}' height='${h}' fill='url(#bgm)' opacity='${a}'/>`); };
// hatching for the sections drawn here. Use fill = hat(ui, colour)
const hat = (ui, c, r = 45) => { const id = 'h' + c.slice(1) + r; ui.raw(`<defs><pattern id='${id}' patternUnits='userSpaceOnUse' width='11' height='11' patternTransform='rotate(${r})'><rect width='11' height='11' fill='${mix(c, '#ffffff', .4)}'/><line x1='0' y1='0' x2='0' y2='11' stroke='${mix(c, '#16202b', .4)}' stroke-width='1.6'/></pattern></defs>`); return `url(#${id})`; };
const note = (ui, x, y, s, a, o = {}) => ui.text(x, y, s, { a, size: 24, w: 'd', halo: 7, anchor: 'middle', ...o });

// arrow of a force with a white edge, between two pixels, to be seen on hatching
const force = (ui, x0, y0, x1, y1, { a = 1, w = 9, c = C.red } = {}) => { const l = Math.hypot(x1 - x0, y1 - y0); if (a <= .004 || l < 6) return; const u = [(x1 - x0) / l, (y1 - y0) / l], h = Math.min(w * 2.4, l * .6), q = (t, s) => [x0 + u[0] * t - u[1] * s, y0 + u[1] * t + u[0] * s]; ui.poly([q(0, -w / 2), q(l - h, -w / 2), q(l - h, -w * 1.35), q(l, 0), q(l - h, w * 1.35), q(l - h, w / 2), q(0, w / 2)], { a, fill: c, c: '#fff', w: 2.5, close: 1 }); };
// a label for two points
const tag2 = (ui, W, p, q, x, y, s, o) => { const b = W.project(q); ui.line(x, y, b[0], b[1], { a: o.a, c: o.c, w: 2.4 }); ui.circle(b[0], b[1], 6, { a: o.a, c: '#fff', w: 2.5, fill: o.c }); ui.tag(p, x, y, s, o); };
// a pin in a hole and a point in a cone (true shape, 6.75 pixels for 1 mm). m: movement of the pin (-1 to 1), e: axis moved (0 to 1)
function pinOrPoint(ui, a, m, e) {
  if (a <= .004) return; ui.card(70, 190, 490, 'Pourquoi des pointes', [], { a, h: 430, c: C.tilt });
  ui.group(a, () => {
    const o = hat(ui, COL.tilt), s = '#b9c0c8', y = 350, py = y + 8 * m, q = y + 14 * e, R = (x, v) => [x, q + v], mir = L => [...L.map(p => R(p[0], -p[1])), ...L.toReversed().map(p => R(p[0], p[1]))];
    ui.poly([[96, 280], [186, 280], [186, 321], [118, 321], [118, 379], [186, 379], [186, 420], [96, 420]], { fill: o, w: 2.5, close: 1 }); ui.rect(130, py - 21, 156, 42, { fill: s, stroke: C.ink, sw: 2.5, r: 2 }); ui.arrow(236, 288, 236, py - 24, { c: C.red, w: 4, s: 14 }); ui.text(250, 306, 'jeu', { size: 24, w: 'd', fill: C.red });
    ui.poly(mir([[330, 0], [330, 70], [420, 70], [420, 24.3], [411, 15.2], [386, 15.2], [386, 0]]), { fill: o, w: 2.5 }); ui.poly(mir([[402.5, 0], [402.5, 6.75], [420, 24.3], [423, 27], [530, 27], [530, 0]]), { fill: s, w: 2.5 });
    ui.line(318, y, 544, y, { c: C.ink, w: 2, dash: '14 5 3 5' }); ui.line(318, q, 544, q, { a: e, c: C.blue, w: 2.5, dash: '14 5 3 5' });
    ui.text(190, 466, 'Axe dans un trou', { size: 24, w: 'd', anchor: 'middle' }); ui.text(190, 500, 'il bouge', { size: 24, fill: C.red, w: 'd', anchor: 'middle' }); ui.text(424, 466, 'Pointe dans un cône', { size: 24, w: 'd', anchor: 'middle' }); ui.text(424, 500, 'aucun jeu', { size: 24, fill: C.green, w: 'd', anchor: 'middle' });
  });
  ui.text(424, 556, `Axe faux de 0,2${NB}mm${NB}:\ntoujours aucun jeu`, { a: a * e, size: 24, w: 'd', fill: C.blue, anchor: 'middle' });
}

// section of the rod in its two nuts, w = height along the rod in mm as in the model. s: pixels for 1 mm, j: play of the thread (in pitches, larger than real)
// dr, d2: movement of the rod and of the upper nut. k2, k1: contact shown between rod and upper nut, rod and lower nut
const N1 = [10.1, 15.1], N2 = [17.68, 22.68];
function nuts(ui, cx, cy, s, { j = .2, dr = 0, d2 = 0, k2 = 0, k1 = 0, a = 1 }) {
  if (a <= .004) return; const Y = w => cy - (w - 16.4) * s, prof = (w, sh) => { const d = Math.abs(((w - sh) % 1 + 1) % 1 - .5); return Math.max(2.39, Math.min(3, 3 - (d - .0625) * 1.732)); }, st = .03125, W0 = 8.9, W1 = 24.2;
  const edge = (w0, w1, sg, f) => { const o = []; for (let w = w0; w <= w1 + 1e-6; w += st) o.push([cx + sg * f(w + (sg < 0 ? .5 : 0)) * s, w]); return o; };
  ui.group(a, () => {
    const rodL = edge(W0, W1, -1, w => prof(w, 0)), rodR = edge(W0, W1, 1, w => prof(w, 0)); ui.poly([...rodL, ...rodR.toReversed()].map(p => [p[0], Y(p[1] + dr)]), { fill: hat(ui, COL.rod, -45), w: 2.4, close: 1 });
    for (const [[a0, a1], d] of [[N1, 0], [N2, d2]]) for (const g of [-1, 1]) { const wide = w => Math.max(2.46, prof(w + j / 2, 0), prof(w - j / 2, 0)) + .02, e = edge(a0, a1, g, wide); ui.poly([...e, [cx + g * 5 * s, a1], [cx + g * 5 * s, a0]].map(p => [p[0], Y(p[1] + d)]), { fill: hat(ui, COL.wheel), w: 2.4, close: 1 }); }
    for (const [[a0, a1], k, up] of [[N2, k2, 1], [N1, k1, -1]]) if (k > .01) for (const g of [-1, 1]) for (let m = Math.ceil(a0 - .5 + (g < 0 ? .5 : 0)); m < a1; m++) { const w = m + .5 - (g < 0 ? .5 : 0); if (w < a0 + .45 || w > a1 - .45) continue; ui.line(cx + g * 2.97 * s, Y(w + up * .08 + dr), cx + g * 2.5 * s, Y(w + up * .35 + dr), { a: k, c: C.red, w: 6 }); }
  });
  return Y;
}

export default {
  // ---------------------------------------------------------------- cone points: six joints, section through the pivot, cheeks that spread (30 times), foot screws
  cones(c, W, ui) {
    const u0 = c.u(0), u2 = c.u(2), u3 = c.u(3), open = seg(u0, .34, .6), back = seg(u3, .42, .64), q = open * (1 - back), g = Math.max(1 - seg(u0, .26, .34), seg(u3, .64, .72)), feet = u3 > .3;
    const X = 30, zf = 18.12, sp = .1 * X * c.p(2, .2, 1.8) * (1 - seg(u3, .3, .42)), k = sp / (48 - zf);       // movement of a cheek at the height of the pivot, as drawn, mm
    const spread = p => { const s = p.box[0][0] < 0 ? -1 : 1; if (p.name.startsWith('PL-B03')) p.grp.matrix.set(1, 0, s * k, -s * k * zf, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1); else if (/PL-H08 .*(pivot|yoke)/.test(p.name)) p.grp.matrix.setPosition(s * k * ((/pivot/.test(p.name) ? 48 : 38) - zf), 0, 0); };
    W.draw({ lat: 48, floor: false, show: p => !p.kit && p.id !== 'PL-H05', cut: { n: [0, -1, 0], d: L(75, -27, q), on: p => !/^PL-H(07 .*pivot|06 .*3$|19)/.test(p.name) },
      paint: p => { spread(p); const f = p.id === (feet ? 'PL-H06' : 'PL-H07'); return f ? { c: mix(COL.steel, DARK, g), o: 1 } : { c: BODY(p), o: L(1, .15, g) }; },
      cam: camera({ at: [0, -12, 42], az: -38, el: 24, h: 200, lens: 14, shift: [300, 10] }, { at: [0, 27, 33], az: 0, el: 0, h: 98, lens: 6, shift: [295, 10] }, q) });
    // the six points
    const s0 = c.on(0) * (1 - seg(u0, .25, .3)), T = (n, x) => W.T(n, 0, x);
    tag2(ui, W, T(80, -21), T(80, 21), 1330, 185, `Barre${NB}: 2 pointes`, { a: s0, c: C.rod }); tag2(ui, W, [-42, 27, 48], [42, 27, 48], 800, 360, `Pivot${NB}: 2 pointes`, { a: s0, c: C.tilt }); tag2(ui, W, [-42, -55, 38], [42, -55, 38], 1560, 880, `Étrier${NB}: 2 pointes`, { a: s0, c: C.yoke });
    pinOrPoint(ui, seg(u0, .3, .36) * c.on(0, 1), Math.sin((c.t - c.at(0)) * 2.2), seg(u0, .72, .84));
    // section
    const s = seg(u0, .6, .66) * (1 - seg(u3, .4, .45)), a1 = c.on(1, 2) * s;
    ui.tag([-42, 27, 33], 640, 640, 'Joue', { a: s * c.on(0, 2), c: C.az }); note(ui, 1255, 460, 'Plateau basculant', s, { halo: 0 });
    for (const x of [-1, 1]) { ui.arrow3([x * 31, 27, 48], [x * 15, 27, 48], { a: a1, w: 9 }); const m = W.project([x * 23, 27, 48]); ui.text(m[0], m[1] - 26, `1${'\u202f'}000${NB}N`, { a: a1, size: 32, w: 'b', fill: C.red, anchor: 'middle' }); }
    ui.tag([42, 27, 50], 1690, 215, `Vis pointeau${NB}: 1,5${NB}N·m`, { a: c.on(1, 1, .3), c: C.soft }); ui.tag([-49.5, 27, 53.5], 810, 215, `Contre-écrou mince${NB}: 6${NB}N·m`, { a: c.on(1, 1) * seg(c.u(1), .68, .76), c: C.soft });
    ui.card(70, 645, 490, 'Force sur une pointe', [`Environ **1${'\u202f'}000${NB}N**`, `Calcul${NB}: de 800 à 1${'\u202f'}250${NB}N`], { a: c.on(1, 1, .5), c: C.red, h: 225 }); ui.chip(96, 838, `Hypothèse${NB}: frottement 0,12 à 0,20`, { a: c.on(1, 1, .5), c: C.orange, size: 24 });
    // the cheek is a spring: 52 to 185 micrometres for 1 000 N (finite elements of the check, two limits)
    const a2 = c.on(2, 2), m2 = c.on(2) * (1 - seg(u3, .3, .4)), dr = seg(u2, .08, .4), se = seg(u2, .55, .75); for (const x of [-1, 1]) { for (const z of [[zf, 40], [56, 62]]) ui.line3([x * 47.5, 27, z[0]], [x * 47.5, 27, z[1]], { a: m2 * s, c: C.ink, w: 2, dash: '8 7' }); ui.arrow3([x * 47.5, 27, 60], [x * (47.6 + 1.27 * sp), 27, 60], { a: m2 * s * Math.min(1, sp), c: C.az, w: 7, s: 18 }); const t = W.project([x * 44, 27, 60]); ui.text(t[0], t[1] + 8, `≈${NB}0,1${NB}mm`, { a: m2 * s, size: 28, w: 'b', fill: '#2f6e3f', anchor: x > 0 ? 'end' : 'start' }); }
    ui.chip(1255, 1000, 'Écartement des joues montré 30 fois plus grand', { a: m2 * s, c: C.soft, size: 24, anchor: 'middle' });
    ui.card(70, 190, 490, 'La joue sert de ressort', [], { a: a2, c: C.az, h: 700 }); ui.group(a2, () => {
      const A = ui.axes(156, 300, 360, 340, { X: [0, .2], Y: [0, 1100], xt: [0, .1, .2], yt: [0, 500, 1000], xl: 'Écartement (mm)', yl: 'Force sur la pointe (N)', size: 24, xf: v => fr(v, v ? 1 : 0), yf: v => fr(v) }), P = (x, f) => [A.px(x), A.py(f)];
      ui.poly([P(0, 0), P(.052 * dr, 1000 * dr), P(.185 * dr, 1000 * dr)], { fill: C.az, c: 'none', w: 0, a: .22, close: 1 }); for (const x of [.052, .185]) { ui.line(...P(0, 0), ...P(x * dr, 1000 * dr), { c: C.az, w: 5 }); const y = 1000 * (1 - .01 * se / x), p = P(x - .01 * se, y); ui.line(p[0], p[1], p[0], A.py(1000), { a: se, c: C.red, w: 5 }); ui.circle(p[0], p[1], 8, { a: dr, c: '#fff', w: 2.5, fill: se > .01 ? C.red : C.az }); ui.text(Math.min(p[0] + 14, 466), A.py(1000) + (x < .1 ? 42 : 78), `−${fr(1 / x)}${NB}%`, { a: se, size: 26, w: 'b', fill: C.red }); }
      ui.text(96, 794, `Calcul${NB}: 0,05 à 0,19${NB}mm par joue`, { size: 25 }); ui.text(96, 836, `Tassement de 0,01${NB}mm${NB}:`, { a: se, size: 25 }); ui.text(96, 868, `**5 à 20${NB}%** du serrage en moins`, { a: se, size: 25, fill: C.red });
    });
    // the feet: what the points ask all the time, and what the foot can take
    const a3 = s * c.on(3), m = Math.sin(Math.min(1, u3 * 4) * Math.PI / 2); for (const x of [-1, 1]) { ui.arrow3([x * 37, 27, 48], [x * (37 + 13 * m), 27, 48], { a: a3, w: 9 }); ui.arc3([x * 41.5, 27, zf], [0, 0, 1], [x, 0, 0], 17, -38, 38, { a: a3, w: 7 }); }
    ui.card(70, 190, 490, 'Au pied de chaque joue', [], { a: c.on(3), h: 600, c: C.red }); [[39, `Les pointes l’écartent${NB}: 39${NB}N·m`, C.red, .04], [47, `Le pied s’ouvre${NB}: 40 à 47${NB}N·m`, C.orange, .26], [120, `La joue bascule${NB}: 120${NB}N·m`, C.green, .42]].forEach(([v, t, col, d], i) => { const y = 292 + i * 112, r = seg(u3, d, d + .1), z = 3.55; ui.text(96, y, t, { a: r, size: 26, w: 'd' }); ui.rect(96, y + 18, v * z * r, 34, { a: r, fill: col, r: 5 }); if (i === 1) ui.rect(96 + 40 * z * r, y + 18, 7 * z * r, 34, { a: r, fill: '#f0c9a8', r: 5 }); });
    for (const y of [418, 530]) ui.line(96 + 39 * 3.55, y, 96 + 39 * 3.55, y + 42, { a: seg(u3, y < 500 ? .3 : .46, y < 500 ? .36 : .52), c: C.red, w: 3, dash: '7 7' }); note(ui, 1255, 560, `Les pointes repoussent les joues${NB}: 1${'\u202f'}000${NB}N`, a3, { size: 26, fill: C.red }); const a4 = seg(u3, .72, .8); ui.text(96, 660, `Six vis M6, à **8${NB}N·m**, avec frein-filet`, { a: a4, size: 26 }); ui.chip(96, 750, `Hypothèse${NB}: serrage, coefficient 0,2`, { a: c.on(3), c: C.orange, size: 24 });
    const F = [-41.5, 41.5].map(x => [x, 3, 10]); tag2(ui, W, F[0], F[1], 1240, 1000, 'Six vis au pied des joues', { a: a4, c: DARK });
  },
  // ---------------------------------------------------------------- altitude wheel: section through the window of the yoke, seen from the south, square to the rod. Force chain, then the setting of the springs
  molette(c, W, ui) {
    const u0 = c.u(0), u1 = c.u(1), u2 = c.u(2), u3 = c.u(3), z = seg(u0, .62, .95), b = K.strut(48).lean, B = b * K.D, n = [0, -Math.cos(B), Math.sin(B)], P = (w, x = 0) => [x, -55 + w * Math.sin(B), 38 + w * Math.cos(B)], o = 1 - z;
    const drive = p => ['rod', 'wheel'].includes(p.body) || (p.body === 'yoke' && !/^PL-H07/.test(p.name)) || p.id === 'PL-B05';
    W.draw({ lat: 48, floor: false, show: p => !p.kit && (drive(p) || o > .02), cut: { n, d: n[1] * -55 + n[2] * 38, on: drive }, paint: p => drive(p) ? BODY(p) : { c: BODY(p), o: .13 * o },
      cam: camera({ at: P(40), az: 0, el: b, h: 156, lens: 6, shift: [330, 2] }, { at: P(13.2), az: 0, el: b, h: 74, lens: 6, shift: [330, 10] }, z) });
    // the rod crosses the title and the line of time: hide it there
    veil(ui, 1, 0, 0, 1920, 156); veil(ui, 1, 0, 1052, 1920, 28);
    // pulled or pushed: 48 degrees, no wind
    const a0 = c.on(0) * (1 - seg(u0, .6, .68)), t2 = seg(u0, .3, .38), f = L(1, -1, t2), top = W.project(P(73.5)); if (Math.abs(f) > .05) ui.arrow(top[0], f > 0 ? top[1] - 14 - 100 * f : top[1] - 14, top[0], f > 0 ? top[1] - 14 : top[1] - 14 + 100 * f, { a: a0, w: 14 });
    ui.card(70, 190, 520, 'La tige, à 48° et sans vent', [], { a: a0, h: 390, c: C.rod }); [['Télescope en haut', `tige poussée, **204${NB}N**`, 0], ['Télescope sur le côté', `tige tirée, **98${NB}N**`, 1]].forEach(([p, q, k], i) => { const y = 336 + i * 140, a = a0 * (i ? t2 : 1); ui.group(a, () => { ui.rect(96, y - 14, 62, 62, { fill: '#cdd4dc', stroke: C.soft, sw: 2.5, r: 6 }); for (const q of [23, 14]) ui.circle(k ? 182 : 127, k ? y + 17 : y - 38, q, { c: C.soft, w: 2.5, fill: '#fff' }); ui.text(226, y + 4, p, { size: 26 }); ui.text(226, y + 42, q, { size: 28, fill: C.red }); }); });
    // the two nuts, enlarged
    const j = .28, al = seg(u0, .7, .78) * c.on(0, 2), sp = c.p(1) ? seg(u1, .34, .42) : 0, go = seg(u1, .45, .58), fo = seg(u1, .66, .82), osc = Math.sin((c.t - c.at(0)) * 2.4) * (1 - seg(u1, .02, .2)), k2 = seg(u1, .56, .64), k1 = seg(u2, .06, .16), cx = 320, cy = 584, S = 46, d2 = -j / 2 * go - j / 2 * fo;
    nuts(ui, cx, cy, S, { j, dr: j / 2 * osc - j / 2 * fo, d2, k2, k1, a: al }); const Y = w => cy - (w - 16.4) * S;
    ui.group(al, () => { for (const g of [-1, 1]) { ui.rect(g > 0 ? cx + 3.3 * S : cx - 5.6 * S, Y(10.1), 2.3 * S, 46, { fill: hat(ui, '#d9b45c', -45), stroke: C.ink, sw: 2.4, r: 2 }); ui.group(sp, () => { for (const h of [0, 1]) ui.poly([[cx + g * 3.3 * S, Y(22.75 + d2 + h * .72)], [cx + g * 5.5 * S, Y(22.75 + d2 + .36 + h * .72)], [cx + g * 3.3 * S, Y(22.75 + d2 + .72 + h * .72)]], { c: COL.spring, w: 7 }); }); } });
    ui.chip(cx, 1000, 'Jeu du filet agrandi', { a: al, c: C.soft, size: 24, anchor: 'middle' }); note(ui, cx, 190, 'Sans ressort, la tige bouge', al * (1 - seg(u1, .28, .34)), { fill: C.red, size: 26 }); note(ui, cx, 190, 'Avec les ressorts, aucun jeu', al * seg(u1, .82, .9), { fill: C.green, size: 26 }); 
    // force chain on the section
    const F = (p, q, a) => { const v = W.project(P(p[1], p[0])), t = W.project(P(q[1], q[0])); force(ui, v[0], v[1], t[0], t[1], { a, w: 11 }); }, num = (x, w, n, a) => { const q = W.project(P(w, x)); ui.num(q[0], q[1], n, { a, c: C.red, r: 19 }); }, h = [seg(u1, .4, .47), seg(u1, .64, .71), seg(u2, .06, .13), seg(u2, .26, .33)];
    for (const g of [-1, 1]) { F([g * 4.7, 26.4], [g * 4.7, 22.6], h[0]); F([g * 4.4, 21.2], [g * 1.3, 18.9], h[1]); F([g * 1.3, 14.4], [g * 4.4, 12.1], h[2]); F([g * 4.4, 10.9], [g * 4.4, 7], h[3]); } F([0, 18.6], [0, 14.6], seg(u1, .74, .81)); num(8.6, 24.6, 1, h[0]); num(8.6, 20, 2, h[1]); num(8.6, 13.2, 3, h[2]); num(12, 6.6, 4, h[3]);
    ui.tag(P(20.6, -4.6), 890, 205, 'Écrou supérieur', { a: seg(u1, .06, .12), c: C.wheel }); ui.tag(P(12.4, -4.6), 890, 940, 'Écrou inférieur', { a: seg(u1, .12, .18), c: C.wheel }); ui.tag(P(24.4, 5.4), 1640, 205, 'Quatre rondelles Belleville', { a: seg(u1, .3, .38), c: COL.spring }); ui.tag(P(6.6, 8.6), 1560, 940, 'Butée à aiguilles', { a: seg(u2, .26, .33), c: C.gold });
    const lo = seg(u2, .55, .65) * c.on(2, 2), lp = [[5.2, 28.6], [5.2, 30.4], [30, 30.4], [30, 2.6], [7, 2.6], [7, 4.4]].map(q => W.project(P(q[1], q[0]))); ui.poly(lp, { a: lo, c: '#fff', w: 9 }); ui.poly(lp, { a: lo, c: C.red, w: 5, dash: '16 11' }); ui.tag(P(10, 30), 1660, 1015, 'L’étrier referme la boucle', { a: lo, c: C.yoke });
    // setting of the springs: DIN 2092, one spring 12.5 x 6.2 x 0.7, four in series
    const a3 = c.on(3), fl = 3 * seg(u3, .3, .6) + seg(u3, .8, .92), fs = v => { const x = v / 24 / .7, d = 12.5 / 6.2, k = 1 / Math.PI * ((d - 1) / d) ** 2 / ((d + 1) / (d - 1) - 2 / Math.log(d)), q = .3 / .7; return 4 * 206000 / .91 * .7 ** 4 / (k * 156.25) * x * ((q - x) * (q - x / 2) + 1); };
    ui.card(70, 190, 520, 'Régler les ressorts', [], { a: a3, h: 800, c: COL.spring }); ui.group(a3, () => {
      const hx = 205, hy = 375, R = 84, tn = -fl * Math.PI / 3; ui.circle(hx, hy, 112, { c: C.line, w: 2 }); for (let i = 0; i < 6; i++) { const q = -Math.PI / 2 - i * Math.PI / 3; ui.line(hx + 104 * Math.cos(q), hy + 104 * Math.sin(q), hx + 120 * Math.cos(q), hy + 120 * Math.sin(q), { c: C.dim, w: 3 }); }
      ui.poly([0, 1, 2, 3, 4, 5].map(i => [hx + R * Math.cos(tn + i * Math.PI / 3), hy + R * Math.sin(tn + i * Math.PI / 3)]), { fill: COL.wheel, w: 2.5, close: 1 }); ui.circle(hx, hy, 42, { fill: COL.rod, w: 2.5 }); ui.line(hx + 50 * Math.cos(tn - Math.PI / 2), hy + 50 * Math.sin(tn - Math.PI / 2), hx + 72 * Math.cos(tn - Math.PI / 2), hy + 72 * Math.sin(tn - Math.PI / 2), { c: '#fff', w: 7 });
      if (fl > .05) { const pt = []; for (let i = 0; i <= 40; i++) { const q = -Math.PI / 2 + tn * i / 40; pt.push([hx + 96 * Math.cos(q), hy + 96 * Math.sin(q)]); } const a = Math.min(1, fl * 2.5); ui.poly(pt, { a, c: C.red, w: 6 }); ui.head(hx + 96 * Math.cos(-Math.PI / 2 + tn - .12), hy + 96 * Math.sin(-Math.PI / 2 + tn - .12), -Math.PI + tn, C.red, 22, a); }
      ui.text(350, 330, 'Vu de dessus', { size: 24, fill: C.soft }); ui.text(350, 384, `${fr(fl, fl % 1 > .03 && fl % 1 < .97 ? 1 : 0)}${NB}pan${fl >= 1.95 ? 's' : ''}`, { size: 40, w: 'b' }); ui.text(350, 436, `${fr(fs(fl))}${NB}N`, { size: 40, w: 'b', fill: C.red });
      const A = ui.axes(170, 580, 380, 220, { X: [0, 5], Y: [0, 600], xt: [0, 1, 2, 3, 4, 5], yt: [0, 200, 400, 600], xl: 'Pans après le contact', yl: 'Force (N), calcul DIN 2092', size: 24 }), pt = []; for (let v = 0; v <= 5; v += .1) pt.push([A.px(v), A.py(fs(v))]); ui.poly(pt.filter(p => p[1] >= 580), { c: COL.spring, w: 5 }); ui.line(A.px(fl), A.py(0), A.px(fl), A.py(fs(fl)), { c: C.red, w: 2.5, dash: '7 7' }); ui.circle(A.px(fl), A.py(fs(fl)), 10, { c: '#fff', w: 3, fill: C.red });
      ui.text(96, 930, `**3 pans**${NB}: de 43 à 65° de latitude`, { a: seg(u3, .56, .64), size: 25 }); ui.text(96, 966, `**4 pans**${NB}: de 20 à 43°`, { a: seg(u3, .84, .92), size: 25 });
    });
  },
  // ---------------------------------------------------------------- no clamp: the thread holds. One turn of thread unrolled, angles at their true size
  frein(c, W, ui) {
    const u0 = c.u(0), u1 = c.u(1), u2 = c.u(2), a0 = c.on(0, 0), k = seg(u0, .5, .8);
    if (c.t < c.at(1) + .5) { W.draw({ lat: 48, floor: false, show: p => !p.kit, paint: p => ({ c: BODY(p), o: p.body === 'wheel' ? 1 : .985 }), cam: { at: [0, -14, 46], az: -30, el: 20, h: 312, lens: 14, shift: [450, -92] } }); veil(ui, 1 - a0); }
    // two ways to stop: a clamp (principle) and this base
    ui.group(a0, () => {
      ui.card(70, 190, 850, 'Avec une vis de blocage', [], { h: 830, c: C.red }); ui.chip(640, 236, 'Principe, exagéré', { c: C.soft, size: 24 });
      const e = 446 - 40 * k, x = 380 - Math.max(0, 418 - e), v = hat(ui, COL.yoke), g = hat(ui, COL.rod, -45); ui.rect(250, 330, 96, 190, { fill: v, stroke: C.ink, sw: 2.5, r: 3 }); ui.rect(434, 330, 150, 190, { fill: v, stroke: C.ink, sw: 2.5, r: 3 }); ui.rect(434, 402, 150, 46, { fill: '#fff', stroke: C.ink, sw: 2.5, r: 0 }); ui.rect(x - 22, 280, 60, 290, { fill: g, stroke: C.ink, sw: 2.5, r: 2 });
      ui.rect(e, 404, 210, 42, { fill: '#b9c0c8', stroke: C.ink, sw: 2.5, r: 3 }); ui.rect(e + 210, 385, 40, 80, { fill: '#b9c0c8', stroke: C.ink, sw: 2.5, r: 5 }); force(ui, e + 380, 425, e + 262, 425, { w: 13 }); ui.text(714, 372, 'On serre', { size: 26, w: 'd' }); ui.text(96, 420, 'La tige\nse décale', { a: k, size: 26, w: 'd', fill: C.red });
      ui.rect(985, 190, 875, 830, { fill: 'none', stroke: C.green, sw: 3, r: 12 }); ui.text(1011, 232, 'Ici, rien à bloquer', { size: 28, w: 'b', fill: C.green });
      for (const [cx, m, t, q] of [[495, k, 'la visée bouge', C.red], [1422, 0, 'la visée reste', C.green]]) { const cy = 806; ui.circle(cx, cy, 128, { c: C.ink, w: 3, fill: '#1d2935' }); ui.line(cx - 127, cy, cx + 127, cy, { c: '#93a4b6', w: 2 }); ui.line(cx, cy - 128, cx, cy + 128, { c: '#93a4b6', w: 2 }); ui.circle(cx, cy, 26, { c: '#93a4b6', w: 2 }); ui.circle(cx + 62 * m, cy - 40 * m, 10, { c: '#fff', w: 2, fill: '#ffe9a8' }); ui.text(cx, 982, t, { a: m || q === C.green ? (m ? m : 1) : 0, size: 28, w: 'b', fill: q, anchor: 'middle' }); }
    });
    ui.tag(W.S(-20, 11, -8), 1740, 560, 'Molette', { a: a0, c: C.wheel });
    // one turn of the thread M6: 1 mm up for 16.8 mm round (pitch diameter 5.35 mm)
    const a1 = c.on(1), D2 = Math.PI * 5.35, un = seg(u1, .06, .26), X0 = 660, Y0 = 760, LL = 930, tan = q => Math.tan(q * K.D), th = Math.atan(1 / D2) / K.D, rho = m => Math.atan(m / Math.cos(30 * K.D)) / K.D, r8 = rho(.08), at = (q, l) => [X0 + l * Math.cos(q * K.D), Y0 - l * Math.sin(q * K.D)];
    const al = c.on(1, 1), cx = 300, S = 38, y0 = 700, pr = w => { const d = Math.abs(((w % 1) + 1) % 1 - .5); return Math.max(2.39, Math.min(3, 3 - (d - .0625) * 1.732)); }, e = g => { const o = []; for (let w = 0; w <= 11; w += .03125) o.push([cx + g * pr(w + (g < 0 ? .5 : 0)) * S, y0 - w * S]); return o; };
    ui.group(al, () => {
      ui.poly([...e(-1), ...e(1).toReversed()], { fill: '#ecc676', w: 2.5, close: 1 }); for (let w = 0; w < 10.4; w += .5) { const r = w % 1 ? 2.39 : 3; ui.line(cx - r * S, y0 - w * S, cx + r * S, y0 - (w + .5) * S, { c: '#7d6226', w: w % 1 ? 1.4 : 2.2 }); }
      const f = Math.min(1, un * 2), b = Math.max(0, un * 2 - 1); ui.line(cx - 3 * S, y0 - 5 * S, cx - 3 * S + 6 * S * f, y0 - (5 + .5 * f) * S, { a: Math.min(1, un * 20), c: C.red, w: 7 }); if (b > .01) ui.line(cx + 3 * S, y0 - 5.5 * S, cx + 3 * S - 6 * S * b, y0 - (5.5 + .5 * b) * S, { c: C.red, w: 4, dash: '9 10' });
      ui.text(cx, 760, 'Tige M6, un tour de filet', { size: 26, w: 'd', anchor: 'middle' }); ui.text(cx, 798, `1${NB}mm de montée`, { size: 26, anchor: 'middle' });
    });
    ui.group(a1, () => {
      const E = LL * un, P = at(th, E); if (un > .01) ui.poly([[X0, Y0], [P[0], Y0], P], { fill: hat(ui, COL.rod), w: 2.5, close: 1 });
      const q = seg(u1, .22, .3); ui.arrow(X0, Y0 + 40, X0 + LL, Y0 + 40, { a: q, both: 1, c: C.soft, w: 3, s: 16 }); ui.text(X0 + LL / 2, Y0 + 78, `Un tour déroulé${NB}: ${fr(D2, 1)}${NB}mm`, { a: q, size: 26, w: 'd', fill: C.soft, anchor: 'middle' }); ui.text(X0 + LL + 26, Y0 - LL * tan(th) / 2 + 8, `1${NB}mm`, { a: q, size: 26, w: 'd', fill: C.soft });
      ui.text(X0 + LL + 26, Y0 - LL * tan(th) - 2, `**3,4°**${NB}: le filet`, { a: q, size: 26, fill: C.gold });
      // part of the nut on the slope, with its load
      const b = seg(u1, .32, .4), go = seg(u1, .46, .58), g = L(th, r8, go), sl = 260 * seg(u1, .7, .84), box = (ang, l, o) => { const p = at(ang, l); ui.group(o.a, () => { ui.rect(-85, -92, 170, 92, { fill: o.f, stroke: o.c, sw: 2.5, r: 4 }); }, `translate(${p[0].toFixed(1)} ${p[1].toFixed(1)}) rotate(${(-ang).toFixed(3)})`); return p; };
      const ed = at(g, LL); ui.poly([[X0, Y0], at(th, LL), ed], { a: go, fill: C.red, fo: .13, c: 'none', w: 0, close: 1 }); ui.line(X0, Y0, ed[0], ed[1], { a: go, c: C.red, w: 3.5, dash: '14 9' }); ui.text(X0 + LL + 26, Y0 - LL * tan(r8) - 14, `**5,3°**${NB}: ça glisserait`, { a: seg(u1, .53, .59), size: 26, fill: C.red });
      const p = box(th, 520, { a: b, f: hat(ui, COL.wheel), c: C.ink }); force(ui, p[0] - 6, p[1] - 250, p[0] - 6, p[1] - 104, { a: b, w: 14 }); ui.text(p[0] + 22, p[1] - 190, 'Charge', { a: b, size: 28, w: 'b', fill: C.red }); ui.text(p[0] - 5, p[1] - 38, 'Écrou', { a: b, size: 28, w: 'b', anchor: 'middle' });
      const dem = seg(u1, .58, .66) * (1 - seg(u1, .82, .88)); if (dem > .01) { box(g, 830 - sl * .55, { a: dem * .55, f: '#fff', c: C.red }); }
      ui.text(X0, 250, 'La même pente, mise à plat', { a: q, size: 32, w: 'b' }); ui.text(X0, 296, 'Angles dessinés à leur vraie valeur', { a: q, size: 26, fill: C.soft }); ui.chip(X0, 350, `Hypothèse${NB}: frottement d’au moins 0,08`, { a: seg(u1, .48, .56), c: C.orange, size: 24 });
      ui.text(X0 + LL + 200, 250, `3,4° < 5,3°`, { a: seg(u1, .84, .92), size: 44, w: 'b', fill: C.green, anchor: 'end' }); ui.text(X0 + LL + 200, 296, 'la molette ne tourne pas', { a: seg(u1, .84, .92), size: 26, w: 'd', fill: C.green, anchor: 'end' });
    });
    // with the springs: thread pressed on both flanks. Load of 298 N (48 degrees, gust) against the friction of the two nuts, friction 0.08
    const a2 = c.on(2), cy = 520, r2 = 2.675, Q = 386, F = 298, drive = F / (2 * Math.PI) / 1000, hold = ((Q + F) * r2 * tan(r8 - th) + Q * r2 * tan(r8 + th)) / 1000 + drive;
    nuts(ui, cx, cy, 40, { j: .28, dr: -.14, d2: -.28, k2: a2, k1: a2, a: a2 }); ui.group(a2, () => { for (const g of [-1, 1]) for (const h of [0, 1]) ui.poly([[3.3, 22.47], [5.4, 22.83], [3.3, 23.19]].map(([x, w]) => [cx + g * x * 40, cy - (w + h * .72 - 16.4) * 40]), { c: COL.spring, w: 6 }); }); ui.text(cx, 870, 'Filet plaqué, sans jeu', { a: a2, size: 26, w: 'd', anchor: 'middle' }); ui.text(cx, 904, 'jeu dessiné agrandi', { a: a2, size: 24, fill: C.soft, anchor: 'middle' });
    [[`La charge (298${NB}N) pousse à dévisser${NB}: ${fr(drive, 2)}${NB}N·m`, drive, C.red], [`Le frottement des écrous retient${NB}: ${fr(hold, 2)}${NB}N·m`, hold, C.green]].forEach(([t, v, col], i) => { const y = 868 + i * 58, g = seg(u2, .12 + .2 * i, .3 + .2 * i); ui.rect(X0, y, v * 1500 * g, 40, { a: g, fill: col, r: 5 }); ui.text(X0 + Math.max(v * 1500 * g, 0) + 18, y + 29, t, { a: g, size: 25, w: 'd' }); }); ui.chip(1850, 1030, 'À vérifier : essai de vibration', { a: seg(u2, .66, .74), c: C.orange, size: 26, anchor: 'end' });
  },
  // ---------------------------------------------------------------- the azimuth plate slides on cloth: exploded, then section through two hold-down screws, then what the friction holds
  glissement(c, W, ui) {
    const u0 = c.u(0), u1 = c.u(1), u2 = c.u(2), ex = 1 - seg(u0, .54, .7), q = seg(u1, .06, .3) * (1 - seg(u2, .02, .18)), g = Math.max(1 - seg(u1, 0, .06), seg(u2, .18, .22)), bow = seg(u2, .42, .5), H = K.P.HOLD, HC = '#e39a12';
    const up = p => { const n = p.name; return /hold-down|PL-H04 Washer 18 x|PL-H11 Washer M6 no/i.test(n) ? { 'PL-H13': 38, 'PL-H04': 42, 'PL-H12': 47, 'PL-H11': 52, 'PL-H03': 57, 'PL-H19': 57 }[p.id] : p.id === 'PL-H13' ? 14 : p.body === 'az' ? 29 : p.id === 'PL-P03' ? 8 : 0; };
    W.draw({ lat: 48, floor: false, show: p => !p.kit && ((p.body === 'fix' && !/PL-H02|PL-P15|rod end/.test(p.name)) || (p.body === 'az' && !/azimuth|PL-H0[78]/.test(p.name))), off: p => ex > .001 ? [0, 0, up(p) * ex] : null,
      paint: p => p.name.startsWith('PL-B03') ? { c: BODY(p), o: L(1, .2, g) } : BODY(p), cut: { n: [0, -1, 0], d: L(75, 3, q), on: p => !/^PL-H(03 .*[23]$|19|06)/.test(p.name) },
      cam: camera({ at: [0, 0, L(34, 45, ex)], az: -32, el: 27, h: L(158, 172, ex), lens: 14, shift: [310, 30] }, { at: [0, -3, 27], az: 0, el: 0, h: 92, lens: 6, shift: [310, 20] }, q) });
    // exploded: the three layers
    const a0 = c.on(0, 0) * (1 - seg(u0, .52, .57)); ui.tag([-48.5, 8, 13 + 29], 740, 520, 'Plateau d’azimut', { a: a0, c: C.az }); ui.tag([-45.5, 13, 8 + 14], 740, 650, `Toile${NB}: 0,12${NB}mm`, { a: a0, c: COL.cloth }); ui.tag([-47.5, 4, 4], 740, 780, 'Plaque de trépied', { a: a0, c: C.fix });
    // 800 N on each screw
    const sq = 1 - seg(u1, 0, .06), a1 = seg(u0, .74, .82) * sq; for (const [x, y] of H) ui.arrow3([x, y, 64], [x, y, 35], { a: a1, w: 11 }); H.forEach(([x, y], i) => { const m = W.project([x, y, 64]); ui.text(m[0] + [0, -18, 18][i], m[1] + (i ? 24 : -14), `800${NB}N`, { a: a1, size: 30, w: 'b', fill: C.red, anchor: ['middle', 'end', 'start'][i] }); });
    ui.card(70, 190, 520, 'Ce qui presse le plateau', ['Trois vis, chacune avec trois paires de rondelles Belleville', `3 × 800${NB}N = **2${'\u202f'}400${NB}N**`, `Réglage${NB}: 0,4 tour après le contact`], { a: seg(u0, .7, .78) * c.on(0, 0), c: COL.spring });
    // section: the cloth is drawn thicker
    const s = seg(u1, .3, .36) * (1 - seg(u2, 0, .05)), z1 = 8.06, z2 = 18.18, f1 = seg(u1, .36, .44) * s, f2 = seg(u1, .54, .62) * s, cl = (x0, x1, z, a) => { ui.line3([x0, -3, z], [x1, -3, z], { a, c: '#fff', w: 11 }); ui.line3([x0, -3, z], [x1, -3, z], { a, c: HC, w: 7 }); };
    for (const [x0, x1] of [[-47.5, -29.8], [-22.2, -17], [17, 22.2], [29.8, 47.5]]) cl(x0, x1, z1, f1); for (const x of [-26, 26]) for (const d of [-1, 1]) cl(x + d * 3.8, x + d * 9, z2, f2);
    for (const x of [-26, 26]) { const p = W.project([x, -3, 43]), t = W.project([x, -3, 33]); force(ui, p[0], p[1], t[0], t[1], { a: s, w: 13 }); ui.text(p[0], p[1] - 14, `800${NB}N`, { a: s, size: 30, w: 'b', fill: C.red, anchor: 'middle' }); }
    tag2(ui, W, [-34, -3, z1], [34, -3, z1], 1270, 965, 'Toile 1, sous le plateau', { a: f1, c: HC }); tag2(ui, W, [-26 + 8, -3, z2], [26 - 8, -3, z2], 1270, 330, 'Toile 2, sous la grande rondelle', { a: f2, c: HC }); ui.chip(1850, 1036, 'Toile dessinée plus épaisse', { a: f1, c: C.soft, size: 24, anchor: 'end' });
    // the two faces, enlarged (60 pixels for 1 mm, plates cut short): the plate moves, washer and tripod plate stay
    const a3 = c.on(1, 1) * seg(u1, .1, .2), mv = 34 * Math.sin((c.t - c.at(1)) * 1.1); ui.card(70, 190, 520, 'Deux faces qui frottent', [], { a: a3, h: 640, c: HC }); ui.group(a3, () => {
      const x0 = 100, w = 460, lay = (y, h, col, t, m, r) => { ui.raw(`<g clip-path='url(#lay)'>`); ui.group(1, () => ui.rect(x0 - 60, y, w + 120, h, { fill: hat(ui, col, r), stroke: C.ink, sw: 2.5, r: 0 }), `translate(${m.toFixed(1)} 0)`); ui.raw('</g>'); ui.text(x0 + w / 2, y + h / 2 + 9, t, { size: 26, w: 'b', anchor: 'middle', halo: 6 }); }; ui.raw(`<defs><clipPath id='lay'><rect x='${x0}' y='250' width='${w}' height='620'/></clipPath></defs>`);
      lay(330, 96, COL.steel, 'Grande rondelle, fixe', 0, 45); lay(433, 150, COL.az, 'Plateau, il tourne', mv, -45); lay(590, 110, COL.fix, 'Plaque de trépied, fixe', 0, 45); for (const [y, k] of [[426, f2], [583, f1]]) { ui.rect(x0, y, w, 7, { fill: COL.cloth, r: 0 }); ui.rect(x0, y - 1, w, 9, { a: k, fill: HC, r: 0 }); }
      force(ui, x0 + w / 2, 262, x0 + w / 2, 326, { w: 14 }); ui.text(x0 + w / 2 + 26, 300, `800${NB}N`, { size: 28, w: 'b', fill: C.red }); ui.arrow(x0 + w / 2 - 70, 554, x0 + w / 2 + 70, 554, { both: 1, c: '#2f6e3f', w: 6, s: 20 });
      ui.text(96, 760, `Toile (0,12${NB}mm) et rondelle (1,6${NB}mm)`, { size: 25 }); ui.text(96, 794, 'à la même échelle', { size: 25 });
    });
    // against the gust
    const a5 = seg(u2, .18, .24), a6 = seg(u2, .26, .32); ui.arc3([0, 0, 19], [1, 0, 0], [0, 1, 0], 66, -150, -95, { a: a5, w: 9 }); ui.arc3([0, 0, 19], [1, 0, 0], [0, 1, 0], 66, -30, -85, { a: a6, col: C.green, w: 12 }); const p1 = W.project([-40, -58, 19]), p2 = W.project([50, -48, 19]); ui.text(p1[0] - 60, p1[1] + 60, 'Rafale', { a: a5, size: 28, w: 'b', fill: C.red, anchor: 'middle' }); ui.text(p2[0] + 40, p2[1] + 118, 'Frottement', { a: a6, size: 28, w: 'b', fill: C.green, anchor: 'middle' });
    // the cone points bend the plate: beam model of the review, 0.07 mm in the middle (0.03 to 0.13). Drawn 40 times larger
    if (bow > .004) { veil(ui, bow, 600, 150, 1320, 902); ui.group(bow, () => {
      const S = 11.2, X = 1265, Z = 850, h = .07 * 40 * seg(u2, .52, .72), zb = x => h * Math.max(0, 1 - (x / 46) ** 2), px = (x, z) => [X + x * S, Z - z * S], n = 40, xs = Array.from({ length: n + 1 }, (_, i) => -48.5 + 97 * i / n), lean = 2 * h * 41.5 / 46 ** 2, gr = hat(ui, COL.az, -45), re = seg(u2, .74, .82);
      ui.rect(...px(-47.5, 0), 95 * S, 8 * S, { fill: hat(ui, COL.fix), stroke: C.ink, sw: 2.5, r: 0 }); ui.poly([...xs.map(x => px(x, .12 + zb(x))), ...xs.toReversed().map(x => px(x, 10.12 + zb(x)))], { fill: gr, w: 2.5, close: 1 });
      for (const g of [-1, 1]) { const b = zb(41.5) + 10.12, P = (x, z) => px(g * (41.5 + x * Math.cos(lean) + z * Math.sin(lean)), b + z * Math.cos(lean) - x * Math.sin(lean)); ui.poly([P(-6, 0), P(6, 0), P(6, 38), P(-6, 38)], { fill: hat(ui, COL.az), w: 2.5, close: 1 }); const u = P(-6, 30), v = P(5, 30); force(ui, u[0] - g * 70, u[1], v[0], u[1], { w: 14 }); const c0 = px(g * 45, -7.4), c1 = px(g * 45, -.1); force(ui, c0[0], c0[1], c1[0], c1[1], { a: re, w: 16 }); }
      ui.text(X, Z - 30 * S - 150, 'Les pointes écartent les joues', { size: 28, w: 'b', fill: C.red, anchor: 'middle' }); ui.text(X, Z - 5 * S + 9 - h * S, 'Plateau d’azimut', { size: 26, w: 'b', anchor: 'middle', halo: 6 }); ui.text(X, Z + 4.4 * S + 9, 'Plaque de trépied', { size: 26, w: 'b', anchor: 'middle', halo: 6 });
      ui.text(X, Z - 10.12 * S - h * S - 26, `Le milieu monte d’environ 0,07${NB}mm`, { a: re, size: 26, w: 'd', fill: '#2f6e3f', anchor: 'middle' }); ui.text(X, Z + 8 * S + 52, 'Il appuie surtout sous les joues', { a: re, size: 28, w: 'b', fill: C.red, anchor: 'middle' }); ui.chip(X, Z + 8 * S + 98, 'Modèle de poutre, flèche montrée 40 fois plus grande', { c: C.soft, size: 24, anchor: 'middle' });
    }); }
    // what the friction holds (calc.py, friction 0.06 to 0.12), against the gust of the design
    const a4 = c.on(2); ui.card(70, 190, 520, 'Couple autour de la verticale', [], { a: a4, h: 660, c: C.az }); ui.group(a4, () => {
      const z = 20, b1 = seg(u2, .06, .16), b2 = seg(u2, .2, .34), b3 = seg(u2, .84, .92), bar = (y, v, col, a) => ui.rect(96, y, v * z, 40, { a, fill: col, r: 5 }), t = 25; ui.text(96, 296, `Rafale de calcul${NB}: **7${NB}N·m**`, { a: b1, size: t }); bar(312, 7 * b1, C.red, b1); ui.text(96, 410, `Frottement${NB}: **9 à 18${NB}N·m**`, { a: b2, size: t }); bar(426, 23 * b3, '#d7e8db', b3); bar(426, 18 * b2, '#a9cfb3', b2); bar(426, 9 * b2, C.az, b2); ui.line(96 + 7 * z, 418, 96 + 7 * z, 474, { a: b2, c: C.red, w: 3, dash: '7 7' });
      ui.text(96, 510, `Plateau bombé${NB}: jusqu’à **23${NB}N·m**`, { a: b3, size: t }); ui.chip(96, 580, `Hypothèse${NB}: frottement 0,06 à 0,12`, { a: b2, c: C.orange, size: 24 }); ui.text(96, 666, `**À mesurer avant l’emploi**${NB}:`, { a: b2, size: t }); ui.text(96, 704, `au moins 14${NB}N avant qu’il tourne,`, { a: b2, size: t }); ui.text(96, 740, `tiré à 0,5${NB}m du centre`, { a: b2, size: t });
    });
  },
  // ---------------------------------------------------------------- azimuth screw: horizontal section, seen from above, north at the top. Bearings, play of the thread, one direction to finish
  visazimut(c, W, ui) {
    const u0 = c.u(0), u1 = c.u(1), u2 = c.u(3), ur = c.u(2), J = 14, way = [[0, 0], [36, 36], [22, 36], [10, 24], [24, 24], [30, 30]], step = [.36, .44, .5, .56, .62, .69]; let kx = 0, ky = 0; for (let i = 0; i < 5; i++) { const k = seg(u2, step[i], step[i + 1]); if (k > 0) { kx = L(way[i][0], way[i + 1][0], k); ky = L(way[i][1], way[i + 1][1], k); } }
    const on = p => /PL-(H09|H02|P02|P15|B01|H18)|azimuth( (in|out)side)?$|rod end$|Cheek west/.test(p.name), S = 14.6;
    W.draw({ lat: 48, az: -ky / 60, knob: -kx / 86, floor: false, show: p => !p.kit && on(p), paint: p => p.id === 'PL-B01' ? { c: BODY(p), o: .35 } : BODY(p), cut: { n: [0, 0, 1], d: 15.7, on: p => p.id !== 'PL-H18' }, cam: { at: [-23.5, -40, 15.7], az: 0, el: 89.9, h: 1080 / S, lens: 5, shift: [0, -112] } });
    ui.raw(`<defs><linearGradient id='fd' x1='0' y1='0' x2='0' y2='1'><stop offset='.65' stop-color='#fff'/><stop offset='.86' stop-color='#000'/></linearGradient><mask id='fdm' maskUnits='userSpaceOnUse' x='0' y='0' width='1920' height='240'><rect width='1920' height='240' fill='url(#fd)'/></mask></defs><g mask='url(#fdm)'>`); veil(ui, 1, 0, 0, 1920, 240); ui.raw('</g>');
    const pt = (x, y) => [x, y, 15.7], A = ky / 60 * K.D, pa = (x, y) => pt(x * Math.cos(A) - y * Math.sin(A), x * Math.sin(A) + y * Math.cos(A)), T0 = 705, bx = (x, w, t, col, a) => ui.card(x, 762, w, t, [], { a, h: 288, c: col });
    ui.tag(pa(-62, -51), 330, T0, 'Bouton', { a: c.on(0), c: C.wheel }); ui.tag(pa(-41.5, -46), 697, T0, 'Joue', { a: c.on(0), c: C.az }); ui.tag(pt(8, -47), 1480, T0, 'Rotule, fixée à la plaque de trépied', { a: c.on(0), c: C.red }); tag2(ui, W, pa(-49.5, -33), pa(-33.5, -33), 780, 212, 'Deux butées à aiguilles', { a: seg(u0, .12, .2), c: C.gold });
    // bearings against plain washers: calc.py knob_torque, friction 0.08
    const a0 = c.on(0, 0); bx(70, 1780, 'Couple au bouton', C.wheel, a0); [[.20, `Butées à aiguilles${NB}: environ 0,20${NB}N·m`, C.wheel, .3], [.89, `Rondelles simples en acier${NB}: environ 0,89${NB}N·m`, C.orange, .55]].forEach(([v, t, col, d], i) => { const g = seg(u0, d, d + .2), y = 836 + i * 66; ui.rect(96, y, v * 1050 * g, 44, { a: a0 * g, fill: col, r: 5 }); ui.text(96 + v * 1050 * g + 20, y + 32, t, { a: a0 * g, size: 28, w: 'd' }); }); ui.chip(96, 1020, `Hypothèse${NB}: frottement de la toile 0,08, des filets et des rondelles 0,12`, { a: a0 * seg(u0, .6, .7), c: C.orange, size: 24 });
    // the thread in the rod end: play of 0.166 mm, the largest for M6 6H/6g, at the scale of the drawing (62 pixels for 1 mm)
    const a1 = c.on(1, 1), D = 62, j = .166, mv = Math.max(-1, Math.min(1, 1.6 * Math.sin((c.t - c.at(1)) * 1.3))) * j / 2, pf = w => { const d = Math.abs(((w % 1) + 1) % 1 - .5); return Math.max(2.39, Math.min(3, 3 - (d - .0625) * 1.732)); };
    const q0 = W.project(pt(-19, -36.6)), q1 = W.project(pt(-11.2, -43.4)); ui.rect(q0[0], q0[1], q1[0] - q0[0], q1[1] - q0[1], { a: a1, fill: 'none', stroke: C.red, sw: 4, r: 8 }); bx(70, 900, 'Le jeu du filet, agrandi', C.red, a1); ui.group(a1, () => {
      const X = 96, Y = 1106, w1 = 8, up = [], lo = []; ui.raw(`<defs><clipPath id='thr'><rect x='${X}' y='830' width='${w1 * D}' height='204'/></clipPath></defs><g clip-path='url(#thr)'>`); for (let w = -1; w <= w1 + 1; w += 1 / 32) { up.push([X + w * D, Y - Math.max(2.46, pf(w + j / 2), pf(w - j / 2)) * D]); lo.push([X + (w + mv) * D, Y - pf(w) * D]); }
      ui.poly([...up, [X + 9 * D, 820], [X - D, 820]], { fill: hat(ui, COL.rodend, -45), w: 2.5, close: 1 }); ui.poly([...lo, [X + 10 * D, 1070], [X - 2 * D, 1070]], { fill: mix(COL.wheel, '#ffffff', .25), w: 2.5, close: 1 }); ui.raw('</g>');
      ui.text(X + w1 * D / 2, 884, 'Rotule', { size: 26, w: 'b', anchor: 'middle', halo: 6 }); ui.text(X + w1 * D / 2, 1016, 'Vis', { size: 26, w: 'b', fill: '#fff', anchor: 'middle' });
      ui.text(620, 866, `Jeu${NB}: 0,02 à 0,17${NB}mm`, { size: 28, w: 'd' }); ui.text(620, 912, `soit **1 à 14′** en azimut`, { a: seg(u1, .4, .46), size: 28, fill: C.red }); ui.text(620, 966, 'Dessiné à l’échelle,', { size: 24, fill: C.soft }); ui.text(620, 998, 'avec le jeu le plus grand', { size: 24, fill: C.soft });
    });
    ui.tag(pt(-21.8, -42.4), 985, 640, 'La vis fléchit : 3 à 8′', { a: c.on(1, 2) * seg(u1, .82, .88), c: C.wheel });
    // the ball in its housing: radial play 0 to 0.035 mm by the makers, drawn 25 times larger
    const a5 = a1 * seg(u1, .6, .68); bx(1000, 850, 'Le jeu de la bille, agrandi', C.red, a5); ui.group(a5, () => {
      const X = 1160, Z = 940, Q = 7.6, dx = 4.5 * Math.max(-1, Math.min(1, 1.6 * Math.sin((c.t - c.at(1)) * 1.3))); ui.circle(X + dx, Z, 10 * Q, { c: C.ink, w: 2.5, fill: COL.rodend }); ui.circle(X + dx, Z, 6.35 * Q + 5, { c: C.ink, w: 2.5, fill: '#fff' }); ui.circle(X, Z, 6.35 * Q, { c: C.ink, w: 2.5, fill: '#d5dae0' }); ui.circle(X, Z, 3 * Q, { c: C.ink, w: 2.5, fill: '#7f8892' });
      ui.text(1290, 866, `Jeu${NB}: 0 à 0,035${NB}mm, selon la marque`, { size: 28, w: 'd' }); ui.text(1290, 912, `soit **0 à 3′** en azimut`, { size: 28, fill: C.red }); ui.text(1290, 966, 'À la réception, on tire et on pousse', { size: 24, fill: C.soft }); ui.text(1290, 998, `dans l’axe de l’embout${NB}: aucun clic`, { size: 24, fill: C.soft });
    });
    // the rod end rolls about the axis of the screw until it touches its washers: 10 degrees to each side, 5 arcmin in all. The printed ring PL-P15 stops it
    const a2 = c.on(2, 2), rg = seg(ur, .56, .66), ro = L(10, .9, seg(ur, .42, .54)) * Math.sin((c.t - c.at(2)) * 1.5); bx(1000, 850, 'L’embout roule autour de la vis', C.orange, a2); ui.group(a2, () => {
      const X = 1200, Z = 950, Q = 10.5, st = '#b9c0c8', o = { stroke: C.ink, sw: 2.5, r: 2 }; ui.rect(X - 6 * Q, Z - 6.1 * Q, 12 * Q, 1.6 * Q, { fill: st, ...o }); ui.rect(X - 5 * Q, Z - 12.1 * Q, 10 * Q, 6 * Q, { fill: st, ...o }); ui.rect(X - 6 * Q, Z + 4.5 * Q, 12 * Q, 3.2 * Q, { fill: st, ...o }); ui.line(X - 160, Z + 7.8 * Q, X + 160, Z + 7.8 * Q, { c: C.fix, w: 6 }); ui.rect(X - 4.6 * Q, Z - 4.5 * Q, 9.2 * Q, 9 * Q, { fill: '#e8d3d4', ...o });
      ui.group(1, () => { ui.rect(-10 * Q, -3.375 * Q, 20 * Q, 6.75 * Q, { fill: COL.rodend, ...o, r: 4 }); ui.line(-10 * Q, 0, 10 * Q, 0, { c: '#fff', w: 2, dash: '12 5 3 5' }); }, `translate(${X} ${Z}) rotate(${ro.toFixed(3)})`);
      ui.group(rg, () => { for (const x of [-8, 6.35]) ui.rect(X + x * Q, Z + 3.5 * Q, 1.65 * Q, 4.2 * Q, { fill: COL.wheel, ...o }); });
      const q = 1 - seg(ur, .46, .54); ui.text(1390, 866, 'Vue dans l’axe de la vis', { size: 24, fill: C.soft }); ui.group(q, () => { ui.text(1390, 916, `10° de chaque côté`, { size: 28, w: 'd' }); ui.text(1390, 962, `soit **5′** perdues en azimut`, { size: 28, fill: C.orange }); });
      ui.group(rg, () => { ui.text(1390, 916, 'Bague imprimée sous l’embout', { size: 28, w: 'd', fill: C.wheel }); ui.text(1390, 962, `Il reste **1′ au plus**`, { size: 28, fill: C.green }); ui.text(1390, 1008, `Espace${NB}: 0,05 à 0,2${NB}mm`, { size: 24, fill: C.soft }); });
    });
    // what is lost when the knob changes direction
    const a6 = c.on(2, 3) * (1 - seg(u2, .27, .32)); bx(70, 900, 'Perdu quand le bouton change de sens', C.red, a6); ui.group(a6, () => { const k = L(5, 1, seg(ur, .56, .7)); [['Filet M6', 1, 14, C.wheel, '1 à 14′'], ['Bille', 0, 3, C.red, '0 à 3′'], ['Vis qui fléchit', 3, 8, C.soft, '3 à 8′'], ['Bague du centre', 0, 4, C.az, '0 à 4′'], ['Embout qui roule', 0, k, C.orange, ur > .63 ? '1′ au plus, avec la bague' : '5′']].forEach(([n, lo, hi, col, v], i) => { const y = 826 + i * 42; ui.text(96, y + 27, n, { size: 26, w: 'd' }); ui.rect(350, y, hi * 28, 34, { fill: mix(col, '#ffffff', .45), r: 4 }); if (lo) ui.rect(350, y, lo * 28, 34, { fill: col, r: 4 }); ui.text(350 + hi * 28 + 16, y + 27, v, { size: 26, w: 'd' }); }); });
    const a7 = c.on(3) * (1 - seg(u2, .27, .32)); bx(1000, 850, 'Au total, au changement de sens', C.red, a7); ui.group(a7, () => { ui.text(1026, 894, 'environ **16′**', { size: 44 }); ui.text(1400, 894, '**31′** au pire', { a: seg(u2, .14, .2), size: 44, fill: C.red }); ui.text(1026, 966, `31′ = ${fr(31 / 86, 2)} tour de bouton`, { a: seg(u2, .14, .2), size: 28, w: 'd' }); ui.text(1026, 1010, 'Un demi-tour de retour suffit donc', { a: seg(u2, .18, .24), size: 28, w: 'd', fill: C.wheel }); });
    // knob and base: the play makes a loop. Come back beyond the play, then finish in the same direction
    const a3 = c.on(3) * seg(u2, .32, .37); bx(70, 1010, 'Finir dans le même sens', C.wheel, a3); ui.group(a3, () => {
      const X = 150, Y = 1022, px = v => X + v * 12.5, py = v => Y - v * 4.6, P = v => [px(v[0]), py(v[1])]; ui.line(X, Y, px(42), Y, { c: C.dim, w: 2.4 }); ui.line(X, Y, X, py(41), { c: C.dim, w: 2.4 }); ui.text(px(42) + 8, Y + 8, 'bouton', { size: 24, fill: C.soft }); ui.text(X - 12, py(20), 'base', { size: 24, fill: C.soft, anchor: 'end' });
      ui.line(X, py(30), px(42), py(30), { c: C.green, w: 3, dash: '10 8' }); ui.text(px(42) + 8, py(30) + 8, 'visée voulue', { size: 24, w: 'd', fill: C.green }); let d = [P(way[0])]; for (let i = 0; i < 5; i++) if (u2 > step[i]) d.push(u2 > step[i + 1] ? P(way[i + 1]) : [px(kx), py(ky)]); ui.poly(d, { c: C.wheel, w: 5 }); ui.circle(px(kx), py(ky), 10, { c: '#fff', w: 3, fill: C.red });
      [['1', px(12) + 6, py(12) + 28, 0], ['2', px(16) - 44, py(30) - 26, 2], ['3', px(27) + 14, py(27) + 26, 3]].forEach(([n, x, y, i]) => ui.num(x, y, n, { a: seg(u2, step[i], step[i] + .06), c: C.wheel, r: 15 })); ['on dépasse', 'demi-tour', 'on finit'].forEach((t, i) => ui.text(860, 846 + i * 44, `**${i + 1}**  ${t}`, { a: seg(u2, step[[0, 1, 3][i]], step[[0, 1, 3][i]] + .06), size: 26 }));
    });
    const a4 = seg(u2, .7, .77); bx(1100, 750, 'Le compromis', C.orange, a4); ui.group(a4, () => { ui.text(1126, 872, `{green:**Gagné**}${NB}: deux pièces de moins à usiner`, { size: 27 }); ui.text(1126, 930, `{red:**Perdu**}${NB}: environ 16′ au changement de sens, 31′ au pire`, { size: 27 }); ui.text(1126, 984, 'Réglage fini : c’est le frottement qui tient.', { size: 26, fill: C.soft }); });
    // the same direction on the knob
    const kn = W.project(pt(-60, -40)), sg = a => { const o = []; for (let i = 0; i <= 30; i++) { const t = (62 - 124 * i / 30) * K.D; o.push([kn[0] - 118 - 34 * Math.cos(t), kn[1] - 170 * Math.sin(t)]); } ui.poly(o, { a, c: C.wheel, w: 9 }); ui.head(o[30][0] + 4, o[30][1] + 8, Math.atan2(o[30][1] - o[27][1], o[30][0] - o[27][0]), C.wheel, 32, a); }; sg(a3); note(ui, 128, 420, 'toujours\nle même\nsens', a3, { fill: C.wheel, size: 26 });
  },
};
