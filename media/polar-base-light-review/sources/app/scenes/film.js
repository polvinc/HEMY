// The drawings of the film, one function for each scene. Called for each frame: a scene has no memory
import { C, K, fr, BODY, REAL, CAM, CHAPTERS, explode } from '../lib.js';
const noKit = p => !p.kit, X = [1, 0, 0], Z = [0, 0, 1], NB = '\u00a0', HI = '#d8352c', D = K.D;
const mix = (a, b, k) => '#' + [1, 3, 5].map(i => Math.round(parseInt(a.slice(i, i + 2), 16) * (1 - k) + parseInt(b.slice(i, i + 2), 16) * k).toString(16).padStart(2, '0')).join('');
const say = (c, i, f, d = .7) => c.ease((c.t - c.at(i) - f * (c.end(i) - c.at(i))) / d);             // 0 to 1 when the fraction f of sentence i is reached
const has = (p, ...q) => q.some(z => p.name.startsWith(z));
const add = (a, b, k = 1) => a.map((v, i) => v + k * b[i]), sub = (a, b) => a.map((v, i) => v - b[i]);
const MPa = v => `${fr(v)}${NB}MPa`, N = v => `${fr(v)}${NB}N`;
// horizontal bar with its name and value. mark: a red line at this value, on the bar only, and the figure stands to the right of the longest bar
function bar(ui, x, y, w, name, v, max, txt, col, a, mark = 0, m = 0) { ui.text(x, y, name, { a, size: 25 }); ui.rect(x, y + 13, w * v / max * a, 28, { a, fill: col, r: 3 }); if (mark) ui.line(x + w * mark / max, y + 7, x + w * mark / max, y + 47, { a: a * m, c: C.red, w: 4 }); ui.text(x + (mark ? w : w * v / max * a) + 12, y + 36, txt, { a, size: 26, w: 'b', fill: col }); }
// value in a bar as long as its limit
function limit(ui, x, y, w, name, v, max, unit, a) { ui.text(x, y, name, { a, size: 25 }); ui.rect(x, y + 13, w, 28, { a, fill: '#e3e8ee', r: 3 }); ui.rect(x, y + 13, w * v / max * a, 28, { a, fill: C.blue, r: 3 }); ui.text(x, y + 72, `**${fr(v)}** pour une limite de ${fr(max)}${NB}${unit}`, { a, size: 24, fill: C.soft }); }
const HAND = p => noKit(p);
const swing = (u, n = 1) => Math.sin(2 * Math.PI * n * u) * K.ease(u * 6) * K.ease((1 - u) * 6);

export default {
  objet(c, W, ui) {
    W.draw({ lat: 48, show: noKit, paint: REAL, cam: { at: [0, -8, 52], az: -72 + 100 * c.t / c.T, el: 22, h: 215, lens: 14, shift: [270, 10] } });
    ui.card(70, 190, 560, 'La base, réglée à la main', [`Masse : **1,08${NB}kg**`, 'Latitude : **30 à 60°**', 'Azimut : **± 6°**', `Du trépied à la bride : **72${NB}mm** à 48°`], { a: c.on(0, 99, .8), c: C.blue, size: 27 });
    const a = c.on(1); ui.rect(70, 480, 560, 446, { a, sh: 1 });
    CHAPTERS.forEach((q, i) => ui.group(a * c.p(1, .2 + i * .2, .5), () => { const y = 526 + i * 42; ui.circle(108, y - 9, 17, { c: '#fff', w: 0, fill: i ? '#dfe5ec' : C.blue }); ui.text(108, y - .5, q.n, { size: 24, w: 'b', anchor: 'middle', fill: i ? C.soft : '#fff' }); ui.text(142, y, q.t, { size: 26, w: i ? 'm' : 'b', fill: i ? C.ink : C.blue }); }));
    ui.chip(70, 1010, 'Calculé. Jamais construit, jamais mesuré', { a: c.on(2), c: C.red, size: 28 });
  },

  charges(c, W, ui) {
    const k1 = c.p(1, 0, 2.2), k2 = c.p(2, 0, 2), h = -90 * c.p(1, .5, 2.6), cs = Math.cos(h * D), sn = Math.sin(h * D), S = (r, u) => W.F(r * cs, u, r * sn), J = (a, b, d) => c.lerp(c.lerp(a, b, k1), d, k2);
    W.draw({ lat: 48, ra: h, dec: 0, mount: true, ota: true, tripod: true, floor: false, show: noKit, cam: { at: J([0, 20, 200], [-60, 40, 170], [-40, 40, 190]), az: J(90, 0, -28), el: J(3, 3, 16), h: J(760, 660, 740), lens: 8, shift: [330, 40] } });
    const G = S(278.5, 100.5), one = c.on(0, 1), two = say(c, 1, .55) * c.on(1, 1), px = p => W.project(p), g = px(G);
    ui.dot3(G, { a: one, c: C.red, r: 9 }); ui.tag(G, c.lerp(840, 1160, k1), c.lerp(330, 900, k1), 'Centre de gravité', { a: c.on(0, 0), c: C.red, sub: `au pire : à 20${NB}cm de la fixation` });
    ui.tag(W.F(0, 60, 0), 1690, 760, 'Monture', { a: c.on(0, 0), sub: `4,5${NB}kg` });
    ui.arrow(g[0], g[1] + 12, g[0], g[1] + 190, { a: two, w: 10 }); ui.text(g[0] - 22, g[1] + 150, N(105), { a: two, size: 32, w: 'b', fill: C.red, anchor: 'end' });
    { const o = px([0, G[1], G[2]]), y = 215; for (const q of [g, o]) ui.line(q[0], q[1] - 14, q[0], y - 12, { a: two, c: C.red, w: 1.8, dash: '8 7' }); if (two > .01) { ui.arrow(g[0], y, o[0], y, { a: two, w: 3, s: 16, both: 1 }); ui.text((g[0] + o[0]) / 2, y - 14, `28${NB}cm`, { a: two, size: 28, w: 'b', fill: C.red, anchor: 'middle', halo: 8 }); } }
    const wind = say(c, 2, .05), push = say(c, 2, .5); [360, 460, 560].forEach((y, i) => ui.arrow(690, y, 850 + 14 * i, y + 4, { a: wind * (1 - push), c: C.blue, w: 7 })); ui.text(765, 625, 'Rafale', { a: wind * (1 - push), size: 27, w: 'd', fill: C.blue, anchor: 'middle' });
    ui.arrow3(W.F(210, 350, -172), W.F(78, 350, -172), { a: push, w: 12 }); { const q = px(W.F(215, 350, -172)); ui.text(q[0], q[1] - 22, `Appui de 200${NB}N`, { a: push, size: 30, w: 'b', fill: C.red, anchor: 'middle', halo: 9 }); }
    ui.card(70, 190, 500, 'Télescope complet, au plus', [`**10,7${NB}kg** à 48° et plus au nord`, `**9,8${NB}kg** à 43°`, `**8,7${NB}kg** à 35°`, `**8,2${NB}kg** à 30°`], { a: c.on(0, 99, .8), c: C.blue, size: 27 });
    ui.group(c.on(1, 99, 1), () => { ui.card(70, 500, 500, 'Moments sur la base', [], { h: 380, c: C.red }); bar(ui, 96, 600, 300, 'Télescope sur le côté', 30, 150, `30${NB}N·m`, C.ink, say(c, 1, .6)); bar(ui, 96, 695, 300, `Rafale, 55 à 65${NB}km/h`, 7, 150, `7${NB}N·m`, C.blue, wind); bar(ui, 96, 790, 300, 'Appui au bout du tube', 150, 150, `150${NB}N·m`, C.red, push); });
  },

  architecture(c, W, ui) {
    const L = [['fix', 'nut'], ['az', 'azs'], ['tilt'], ['yoke', 'wheel', 'rod']], T = [say(c, 0, .02), say(c, 0, .42), say(c, 1, .05), say(c, 1, .5)], all = c.p(2, 0, .8), now = i => T[i] * (1 - (T[i + 1] ?? 0)), of = p => L.findIndex(q => q.includes(p.body));
    W.draw({ lat: 48, show: noKit, paint: p => { const i = of(p); return mix(BODY(p), '#e3e8ed', (1 - Math.max(T[i] * .999, 0)) * .92 * (1 - all)); }, cam: { ...CAM.hero, az: -38 + 5 * Math.sin(c.t / 4), h: 205, shift: [300, 30] } });
    const G = [['Plaque de trépied', 'Fixe. Trois vis M6, ou une vis 3/8"', C.fix], ['Plateau d’azimut et ses deux joues', 'Tournent autour de la verticale', C.az], ['Plateau basculant', 'Porte la monture, s’incline avec la latitude', C.tilt], ['Étrier, molette et tige filetée', 'Règlent l’inclinaison', C.yoke]];
    G.forEach((q, i) => ui.group(T[i], () => { const y = 200 + i * 118; ui.rect(70, y, 600, 100, { sh: 1 }); ui.rect(70, y, 12, 100, { fill: q[2], r: 4 }); ui.text(104, y + 42, q[0], { size: 29, w: 'b', fill: now(i) > .5 ? q[2] : C.ink }); ui.text(104, y + 78, q[1], { size: 24, fill: C.soft }); }));
    ui.card(70, 700, 600, 'Comment le jeu est repris', ['**Serrage :** pivot d’altitude, écrou rond', '**Cônes :** étrier et barre d’altitude', '**Ressorts :** filet d’altitude, plateau d’azimut', 'Aucune colle, aucun ajustement serré'], { a: c.on(2, 99, .8), c: C.blue, size: 26, al: [say(c, 2, .42), say(c, 2, .5), say(c, 2, .58), say(c, 2, .1)] });
  },

  triangle(c, W, ui) {
    const u = c.u(1), lat = 39.5 + 7.5 * swing(u), P = K.P, base = { at: [0, -14, 64], az: 90, el: 0, h: 205, lens: 5, shift: [330, 24] }, dim = c.p(0, .8, 1), k2 = c.on(2);
    W.draw({ lat, rod: 111, floor: false, show: noKit, lines: .7, paint: p => ({ c: mix(BODY(p), '#dde3e9', .55 * dim), o: 1 - .6 * dim }), cam: base });
    const A3 = [0, ...K.strut(lat).A], P3 = [0, P.Y_P, P.Z_P], B3 = [0, P.Y_B, P.Z_B], a = c.on(0), pa = say(c, 0, .22), pb = say(c, 0, .5);
    ui.line3(P3, A3, { a: a * pb, c: C.tilt, w: 9 }); ui.line3(P3, B3, { a: a * pb, c: C.az, w: 9 }); ui.line3(B3, A3, { a: a * pb, c: C.rod, w: 11 });
    ui.dot3(P3, { a: pa, c: C.ink, r: 13 }); ui.dot3(A3, { a: pb, c: C.ink, r: 13 }); ui.dot3(B3, { a: pb, c: C.ink, r: 13 });
    ui.tag(P3, 1690, 690, 'Pivot du plateau basculant', { a: pa * c.on(0, 1) }); ui.tag(A3, 1000, 250, 'Articulation de la barre', { a: say(c, 0, .78) * c.on(0, 1) }); ui.tag(B3, 860, 850, 'Articulation de l’étrier', { a: say(c, 0, .9) * c.on(0, 1) });
    { const q = W.project(add(B3, sub(A3, B3), .5)); ui.text(q[0] - 30, q[1], 'longueur réglable', { a: say(c, 1, .05) * c.on(1, 1), size: 29, w: 'b', fill: C.gold, anchor: 'end', halo: 9 }); }
    // lever arm: the foot of the perpendicular from the pivot to the rod
    { const d = sub(A3, B3), l = Math.hypot(...d), e = d.map(v => v / l), w = sub(P3, B3), t = w[1] * e[1] + w[2] * e[2], F = add(B3, e, t), s = say(c, 2, .75) * k2, m = W.project(add(F, sub(P3, F), .5)); ui.line3(P3, F, { a: s, c: C.red, w: 5, dash: '14 10' }); ui.text(m[0] - 10, m[1] + 62, `bras de levier : 75${NB}mm`, { a: s, size: 30, w: 'b', fill: C.red, anchor: 'middle', halo: 10 });
      const f = say(c, 2, .3) * k2; ui.arrow3(add(A3, e, 12), add(A3, e, 38), { a: f, w: 11, both: 1 }); const q = W.project(add(A3, e, 30)); ui.text(q[0] + 34, q[1] + 6, `370${NB}N au plus`, { a: f, size: 32, w: 'b', fill: C.red, halo: 10 }); }
    ui.card(70, 190, 490, 'Le triangle', [`Latitude : **${fr(lat, 1)}°**`, `Longueur de la tige : **${fr(K.strut(lat).L, 1)}${NB}mm**`, 'Les deux autres côtés sont fixes'], { a: c.on(0, 99, .8), c: C.blue, size: 27 });
    ui.card(70, 470, 490, 'Ce que cela apporte', ['Un seul réglage : la longueur', 'Pas de frein à serrer', 'La visée ne bouge pas au serrage'], { a: c.on(1), c: C.green, size: 27, al: [say(c, 1, .05), say(c, 1, .5), say(c, 1, .75)] });
  },

  pivot(c, W, ui) {
    const l = 48 * D, u = [0, Math.cos(l), Math.sin(l)], n = [0, -Math.sin(l), Math.cos(l)], P = [0, K.P.Y_P, K.P.Z_P], at = (x, q) => add([x, P[1], P[2]], n, q), side = c.t > c.at(1) - .2 && c.t < c.at(2) - .2, screw = p => has(p, 'PL-H44'), bush = p => has(p, 'PL-H46');
    if (side) {                                                                                       // the east cheek, seen from outside: hole, bush, slit and clamp screw
      W.draw({ lat: 48, floor: false, show: p => has(p, 'PL-B03 Cheek east', 'PL-H46 Bush SF-1 10 x 12 x 10 pivot E', 'PL-H28 Clamp screw M4 x 16 pivot E', 'PL-H44 Shoulder screw 10 x 12, M8 E'), paint: p => bush(p) ? '#e0b23c' : screw(p) ? { c: '#8f98a2', o: .55 } : has(p, 'PL-H28') ? C.blue : '#c9d6cd', cam: { at: [40, 22, 44], az: 90, el: 0, h: 66, lens: 4, shift: [330, 20] } });
      const a = c.on(1, 1), sq = say(c, 1, .12) * a, y = K.P.Y_P; ui.tag([46, y - 5.6, 49], 830, 300, 'Bague lisse', { a, c: C.gold }); ui.tag([46, y, 35.6 + 4.6], 1690, 800, 'Fente', { a: sq, sub: `3${NB}mm` });
      for (const s of [-1, 1]) ui.arrow3([46, y + s * 13, 37.9], [46, y + s * 4, 37.9], { a: say(c, 1, .2) * a, w: 11 }); ui.tag([46, y + 10.5, 37.9], 1700, 560, 'Vis M4', { a: say(c, 1, .1) * a, c: C.blue, sub: 'elle referme la joue' });
    } else {
      const s2 = c.on(2, 2), s3 = c.on(3);
      W.draw({ lat: 48, floor: false, show: p => has(p, 'PL-B03', 'PL-B04', 'PL-H44', 'PL-H45', 'PL-H46'), paint: p => screw(p) ? mix('#8f98a2', HI, .75 * s3) : bush(p) ? mix('#e0b23c', HI, .6 * s2) : BODY(p), cut: { n: u, d: P[1] * u[1] + P[2] * u[2] }, cam: { at: at(-3, 24), az: 180, el: 48, h: c.lerp(134, 74, s3), lens: 5, shift: [300, 30], ...(s3 > .01 ? { at: at(c.lerp(-3, 30, s3), c.lerp(24, 4, s3)) } : {}) } });
      const a0 = c.on(0, 0), z = 1 - s3;
      ui.tag(at(24, 48), 900, 270, 'Plateau basculant', { a: a0, c: C.tilt }); ui.tag(at(41, -11), 760, 930, 'Joue', { a: a0, c: C.az }); ui.tag(at(27, 0), 1230, 1000, 'Vis épaulée', { a: say(c, 0, .25) * a0, sub: `filet M8, épaulement 10${NB}mm` }); ui.tag(at(-41, 5.5), 1690, 330, 'Bague lisse', { a: say(c, 0, .75) * a0, c: C.gold, sub: `10 × 12 × 10${NB}mm` });
      for (const s of [-1, 1]) ui.arrow3(at(s * 40.5, 26), at(s * 40.5, 8), { a: say(c, 2, .3) * s2, w: 11 });
      { const q = at(34.5, 0), p = W.project(q); ui.circle(p[0], p[1], 62, { a: say(c, 3, .2) * s3, c: C.red, w: 6 }); ui.tag(at(34.5, 5), 1500, 250, 'Base de l’épaulement', { a: say(c, 3, .2) * s3, c: C.red, sub: 'la vis y travaille en flexion' }); }
    }
    ui.card(70, 190, 500, 'Pivot d’altitude', [], { a: c.on(2, 99, 1), c: C.blue, h: 330 }); limit(ui, 96, 290, 420, 'Pression sur la bague', 6.4, 100, 'MPa', say(c, 2, .55)); limit(ui, 96, 410, 420, 'Vis épaulée, classe 12.9', 145, 1080, 'MPa', say(c, 3, .4));
    ui.card(70, 560, 500, 'Bague ou roulement ?', ['Rotation de quelques degrés, très lente', 'Forte charge', 'Jeu : repris par la vis M4', 'Aucun graissage'], { a: c.on(2), c: C.gold, size: 26, al: [.15, .25, .4, .5].map(f => say(c, 2, f)) });
  },

  altitude(c, W, ui) {
    const s = K.stops(111), lo = s[0], hi = s[1], a1 = c.u(1), e = c.ease, k3 = c.u(2); let lat = 40; if (c.t >= c.at(1) && c.t < c.at(2)) lat = 40 + 5 * swing(a1); if (c.t >= c.at(2)) lat = k3 < .4 ? c.lerp(40, lo, e(k3 / .32)) : c.lerp(lo, hi, e((k3 - .42) / .25));
    W.draw({ lat, rod: 111, floor: false, show: noKit, cut: { n: X, d: 0, on: p => !has(p, 'PL-H14', 'PL-H07', 'PL-H28') }, cam: { at: [0, -14, 56], az: 90, el: 0, h: 172, lens: 5, shift: [330, 24] } });
    const t0 = c.on(0, 0), t1 = c.on(1, 1), t2 = c.on(2);
    ui.tag(W.S(-15, 11), 800, 520, 'Molette', { a: say(c, 0, .2) * t0, c: C.blue, sub: 'poulie de 60 dents, taraudée M6' }); ui.tag(W.S(-8, 4), 830, 800, 'Butée à aiguilles', { a: say(c, 0, .8) * t0 }); ui.tag(W.S(-7, 32), 800, 330, 'Butée à aiguilles', { a: say(c, 0, .8) * t0 }); ui.tag(W.S(0, 62), 1500, 210, 'Tige filetée M6', { a: t0, c: C.gold, sub: 'elle ne tourne pas' }); ui.tag(W.S(8.6, -3), 1400, 960, 'Étrier', { a: say(c, 0, .7) * t0, c: C.yoke });
    { const p = W.S(-13, 44), q = W.S(-13, 70); ui.arrow3(p, q, { a: t1, c: C.gold, w: 8, both: 1 }); ui.tag(W.S(-15, 11), 800, 560, '1 tour', { a: t1, c: C.blue }); ui.text(W.project(p)[0] - 30, W.project(p)[1] - 60, `1${NB}mm`, { a: t1, size: 32, w: 'b', fill: C.gold, anchor: 'end', halo: 9 }); }
    const low = t2 * (k3 > .3 && k3 < .42 ? 1 : 0), high = t2 * (k3 > .67 ? 1 : 0); for (const [a, w, y, l, q0] of [[low, -11, 960, `Butée basse : ${fr(lo, 1)}°`, 'l’écrou du bout de tige'], [high, 43, 330, `Butée haute : ${fr(hi, 1)}°`, 'la douille']]) { const q = W.project(W.S(0, w)); ui.circle(q[0], q[1], 50, { a, c: C.red, w: 6 }); ui.tag(null, 800, y, l, { a, c: C.red, size: 29, sub: q0 }); }
    ui.card(70, 190, 490, 'Altitude', [`Latitude : **${fr(lat, 1)}°**`, `Un tour de molette : **${fr(K.perTurn(lat), 0)}′**`, 'Une dent : **moins de 1′**'], { a: c.on(0, 99, .8), c: C.blue, size: 27, al: [1, say(c, 1, .3), say(c, 1, .65)] });
    ui.group(say(c, 2, .72) * t2, () => { ui.card(70, 460, 490, 'Deux tiges', [], { c: C.gold, h: 250 }); const X0 = l => 96 + (l - 28) * 12.6; [['111 mm', 30.5, 47.8], ['91 mm', 46.4, 60.5]].forEach((q, i) => { const y = 575 + i * 50; ui.rect(X0(28), y - 24, 34 * 12.6, 30, { fill: '#e6ebf0', r: 3 }); ui.rect(X0(q[1]), y - 24, (q[2] - q[1]) * 12.6, 30, { fill: C.gold, r: 3 }); ui.text((X0(q[1]) + X0(q[2])) / 2, y, q[0], { size: 24, w: 'b', fill: '#fff', anchor: 'middle' }); }); [30.5, 47, 60.5].forEach(l => ui.text(X0(l), 672, fr(l, l % 1 ? 1 : 0) + '°', { size: 24, anchor: 'middle', fill: C.soft })); });
  },

  ressorts(c, W, ui) {
    const k = c.p(2, 0, .8), P = 1 - k; W.pose({ lat: 43 }); const F = W.S(0, 19), t = c.on(0, 1);
    if (P > .02) {
      W.draw({ lat: 43, rod: 111, floor: false, show: noKit, cut: { n: X, d: 0, on: p => !has(p, 'PL-H14', 'PL-H07', 'PL-H28', 'PL-H48') }, paint: p => has(p, 'PL-P04') ? '#8fc1e8' : has(p, 'PL-H21') ? '#4fb39a' : BODY(p), cam: { at: F, az: 90, el: 0, h: 62, lens: 5, shift: [330, 40] } });
      ui.tag(W.S(-9, 9), 800, 850, 'Molette, taraudée M6', { a: t * P, c: C.blue }); ui.tag(W.S(-4.4, 25.9), 800, 400, 'Second écrou', { a: say(c, 0, .2) * t * P, sub: 'il tourne avec la molette' }); ui.tag(W.S(10.5, 21), 1740, 560, 'Clip imprimé', { a: say(c, 0, .4) * t * P }); ui.tag(W.S(5, 28.8), 1700, 330, 'Trois rondelles ressorts', { a: say(c, 0, .55) * t * P, c: C.orange });
      for (const v of [-7.2, 7.2]) ui.arrow3(W.S(v, 34), W.S(v, 25), { a: say(c, 0, .65) * t * P, w: 11 });
    } else W.blank();
    ui.card(70, 190, 490, 'Ressorts d’altitude', [], { a: c.on(1, 1, 1) * P, c: C.orange, h: 290 }); bar(ui, 96, 290, 270, 'Ils poussent avec', 503, 503, N(503), C.orange, say(c, 1, .05) * P * c.on(1, 1)); bar(ui, 96, 385, 270, 'Traction au plus, avec rafale', 311, 503, N(311), C.ink, say(c, 1, .4) * P * c.on(1, 1));
    // the thread M6 unrolled, at its true angles
    ui.group(k, () => { const x = 240, y = 830, L = 1120, T = d => Math.tan(d * D) * L, a1 = say(c, 2, .3), a2 = say(c, 2, .55); ui.text(960, 250, 'Le filet M6, déroulé à plat', { size: 34, w: 'b', anchor: 'middle' }); ui.text(960, 296, 'Angles réels', { size: 26, fill: C.soft, anchor: 'middle' });
      ui.poly([[x, y], [x + L, y], [x + L, y - T(3.4)]], { fill: '#d9a52f', c: C.gold, w: 3, close: 1, a: a1 }); ui.text(x + L + 24, y - 14, 'hélice : 3,4°', { a: a1, size: 32, w: 'b', fill: C.gold });
      ui.line(x, y, x + L, y - T(7.2), { a: a2, c: C.green, w: 6, dash: '20 12' }); ui.text(x + L + 24, y - T(7.2) + 6, 'frottement : 7° ou plus', { a: a2, size: 32, w: 'b', fill: C.green, anchor: 'start' }); ui.text(x + L + 24, y - T(7.2) + 42, '(supposé)', { a: a2, size: 25, fill: C.soft });
      { const m = x + 640, g = y - Math.tan(3.4 * D) * 640; ui.group(a1, () => { ui.rect(-95, -120, 190, 120, { fill: '#8f98a2', stroke: C.ink, sw: 3, r: 5 }); ui.text(0, -50, 'écrou', { size: 30, w: 'b', fill: '#fff', anchor: 'middle' }); }, `translate(${m} ${g}) rotate(-3.4)`); ui.arrow(m, g - 300, m, g - 132, { a: a1, w: 12 }); ui.text(m + 28, g - 230, 'charge', { a: a1, size: 32, w: 'b', fill: C.red }); }
      ui.card(480, 900, 960, '', ['Frottement plus grand que la pente : **l’écrou ne glisse pas tout seul**'], { a: say(c, 2, .8), c: C.green, size: 29 }); });
  },

  tige(c, W, ui) {
    const k = c.t > c.at(1) - .2 && c.t < c.at(2) - .2, L = K.strut(48).L; W.pose({ lat: 48 }); const at = (v, w, x = 0) => W.S(v, w, x), O = W.S(0, 0), V = sub(W.S(1, 0), O);
    if (!k) {
      const z = c.p(2, 0, .1);
      W.draw({ lat: 48, floor: false, show: noKit, cut: { n: X, d: 0, on: p => !has(p, 'PL-H14', 'PL-H07', 'PL-H28') }, paint: p => has(p, 'PL-H14') && z > .5 ? HI : BODY(p), cam: z > .5 ? { at: [0, -14, 56], az: 90, el: 0, h: 172, lens: 5, shift: [330, 24] } : { at: at(0, L - 2), az: 90, el: 0, h: 52, lens: 5, shift: [330, 24] } });
      const a = c.on(0, 0); ui.tag(at(-4.5, L), 820, 560, 'Barre d’altitude', { a, c: C.rod, sub: 'la tige y est vissée' }); ui.tag(at(-4, L - 9), 820, 860, 'Écrou du dessous', { a: say(c, 0, .3) * a, sub: 'il empêche la tige de tourner' }); ui.tag(at(-4, L + 10.5), 830, 300, 'Écrou-frein du dessus', { a: say(c, 0, .6) * a, sub: 'il l’empêche de sortir' });
      const b = c.on(2); ui.tag(at(0, 60), 1000, 300, 'Une seule tige M6', { a: b, c: C.red }); ui.card(70, 190, 490, 'Tige filetée M6, classe 4.8', [], { a: say(c, 2, .3) * b, c: C.red, h: 330 }); limit(ui, 96, 290, 420, 'Traction seule', 18, 340, 'MPa', say(c, 2, .3) * b); limit(ui, 96, 410, 420, 'Avec la flexion, estimation', 150, 340, 'MPa', say(c, 2, .45) * b);
    } else {
      const n = V.map(v => -v), A = at(0, L), a = c.on(1, 1);
      W.draw({ lat: 48, floor: false, show: p => noKit(p) && has(p, 'PL-B04', 'PL-B06', 'PL-H07', 'PL-H08', 'PL-H14', 'PL-H16', 'PL-H10', 'PL-H11'), cut: { n, d: n[1] * A[1] + n[2] * A[2], on: p => has(p, 'PL-B') }, cam: { at: add(A, V, 0), az: 0, el: K.strut(48).lean * -1, h: 77, lens: 5, shift: [270, 24] } });
      ui.tag(at(0, L + 3, -19), 800, 380, 'Vis à pointe conique', { a, sub: 'M8' }); ui.tag(at(0, L - 2, -29), 800, 780, 'Contre-écrou', { a: say(c, 1, .8) * a }); ui.tag(at(0, L - 4, 8), 1500, 880, 'Barre', { a, c: C.rod }); ui.tag(at(0, L + 6, 22), 1650, 260, 'Plateau basculant', { a, c: C.tilt });
      for (const s of [-1, 1]) ui.arrow3(at(0, L, s * 46), at(0, L, s * 35), { a: say(c, 1, .3) * a, w: 12 });
      ui.card(70, 190, 420, 'Couple des cônes', [`Étrier : **1${NB}N·m**`, `Barre : **1,5${NB}N·m**`], { a: say(c, 1, .65) * a, c: C.blue, size: 27 });
    }
  },

  patins(c, W, ui) {
    const g = say(c, 0, .02), v = say(c, 0, .1, 1.2), a0 = c.on(0, 0), a1 = c.on(1, 1), a2 = c.on(2), px = p => W.project(p);
    W.draw({ lat: 48, floor: false, show: p => noKit(p) && ['fix', 'az'].includes(p.body) && !/pivot|yoke|Cheek|Foot screw|M8|AXK|F8-16|wheel|azimuth|cheek|shim/i.test(p.name.replace('Azimuth plate', 'Plate')), paint: p => has(p, 'PL-B02') ? { c: BODY(p), o: 1 - .72 * v } : has(p, 'PL-H13 PTFE sheet') ? '#d8b98a' : has(p, 'PL-H23') ? '#d9a52f' : BODY(p), cam: { at: [0, 4, 20], az: -28 + 6 * Math.sin(c.t / 5), el: 40, h: 138, lens: 10, shift: [310, 40] } });
    ui.tag([-9.5, -12.6, 17], 800, 760, 'Roulement à billes', { a: say(c, 0, .15) * a0, c: C.gold, sub: 'il centre' }); ui.tag([36, 28, 10.2], 1700, 300, 'Feuille de PTFE', { a: say(c, 0, .75) * a0, c: '#8a6d45', sub: `0,13${NB}mm` }); ui.tag([-38, 26, 10.2], 860, 330, 'Quatre patins', { a: say(c, 0, .45) * a0, sub: 'ils portent' });
    for (const [x, y] of [[0, 31], [-26, -3], [26, -3]]) ui.arrow3([x, y, 58], [x, y, 35], { a: say(c, 1, .1) * a1, w: 13 }); { const q = px([26, -3, 58]); ui.text(q[0] + 22, q[1] + 10, `650${NB}N chacune`, { a: say(c, 1, .2) * a1, size: 32, w: 'b', fill: C.red, halo: 10 }); }
    ui.arc3([0, 0, 24], X, [0, 1, 0], 46, 20, 160, { a: a2, col: C.blue, w: 8 }); 
    ui.card(70, 190, 500, 'Chacun son rôle', ['**Roulement :** centrer', '**Patins et PTFE :** porter et glisser', '**Vis à ressorts :** presser'], { a: c.on(0, 1, .8), c: C.blue, size: 27, al: [say(c, 0, .15), say(c, 0, .45), say(c, 1, .02)] });
    ui.group(a2, () => { ui.card(70, 190, 500, 'Moment autour de la verticale', [], { c: C.blue, h: 420, ts: 27 }); bar(ui, 96, 290, 300, 'Rafale', 7, 22, `7${NB}N·m`, C.red, say(c, 2, .55)); bar(ui, 96, 385, 300, 'Retenu, PTFE très glissant', 10, 22, `10${NB}N·m`, C.green, say(c, 2, .75)); bar(ui, 96, 480, 300, 'Retenu, cas moyen', 16, 22, `16${NB}N·m`, C.green, say(c, 2, .85)); ui.text(96, 575, 'Frottement supposé : 0,05 à 0,13', { size: 24, fill: C.soft }); });
  },

  serrage(c, W, ui) {
    W.draw({ lat: 48, floor: false, show: p => noKit(p) && (has(p, 'PL-B01', 'PL-B02', 'PL-H13 PTFE sheet') || / no 1\w?$/.test(p.name) && p.body === 'fix'), cut: { n: X, d: 0, on: p => !has(p, 'PL-H19') }, cam: { at: [0, 29, 18], az: 90, el: 0, h: 46, lens: 4, shift: [-430, 30] } });
    const a = c.on(0, 0); ui.tag([0, 27, 20.5], 830, 440, 'Trois ressorts', { a: say(c, 0, .5) * a, c: C.orange }); ui.tag([0, 34, 14], 830, 780, 'Plateau d’azimut', { a, c: C.az }); ui.tag([0, 36, 6], 830, 930, 'Plaque de trépied', { a, c: C.fix });
    ui.group(c.on(0, 99, .6), () => { ui.rect(1010, 190, 840, 690, { sh: 1 }); const G = ui.axes(1130, 290, 660, 440, { X: [0, 6], Y: [0, 900], xt: [0, 1, 2, 3, 4, 5, 6], yt: [0, 300, 600, 900], xl: 'pans de la tête de vis, après le contact', yl: 'Effort de la vis, en N', size: 24 }), F = [0, 92, 180, 265, 346, 426, 503, 578, 652, 725, 797], n = say(c, 0, .5, 2.2);
      ui.rect(G.px(3.5), G.py(900), G.px(4.5) - G.px(3.5), G.py(0) - G.py(900), { a: say(c, 1, .55) * .7, fill: '#f6dfb4', r: 0 }); const free = say(c, 0, .08, 1); ui.line(G.px(0), G.py(0), G.px(.08), G.py(900 * free), { a: free, c: C.red, w: 6 }); ui.text(G.px(.2), G.py(840), 'sans ressort (allure)', { a: free, size: 26, w: 'b', fill: C.red });
      const pt = F.map((f, i) => [G.px(i / 2), G.py(f)]).filter((_, i) => i <= 10 * n); if (pt.length > 1) ui.poly(pt, { c: C.orange, w: 7 }); ui.text(G.px(2.1), G.py(190), 'trois ressorts', { a: n, size: 28, w: 'b', fill: C.orange, halo: 8 });
      const q = say(c, 1, .05); ui.line(G.px(4), G.py(0), G.px(4), G.py(652), { a: q, c: C.blue, w: 4, dash: '12 8' }); ui.line(G.px(0), G.py(652), G.px(4), G.py(652), { a: q, c: C.blue, w: 4, dash: '12 8' }); ui.circle(G.px(4), G.py(652), 11, { a: q, c: '#fff', w: 3, fill: C.blue }); ui.text(G.px(1.1), G.py(652) - 16, N(652), { a: q, size: 30, w: 'b', fill: C.blue, halo: 8 }) });
    ui.card(1010, 905, 840, '', ['Réglage : **4 pans**, 2/3 de tour. Erreur d’un demi-pan : **± 11 %**'], { a: say(c, 1, .05), c: C.blue, size: 27 });
  },

  azimut(c, W, ui) {
    const u = c.u(1), az = c.t > c.at(1) && c.t < c.at(2) ? 5.5 * swing(u) : 0, z2 = c.p(2, .1, 1.4), a0 = c.on(0, 0), a1 = c.on(1, 1), a2 = c.on(2);
    W.draw({ lat: 48, az, floor: false, show: p => noKit(p) && ['fix', 'az', 'azs', 'nut'].includes(p.body) && !/pivot|M12|yoke/i.test(p.name), cut: { n: Z, d: 20.3 }, cam: { at: c.lerp([-6, -11, 20], [-46, -42, 20], z2), az: 0, el: 89.9, h: c.lerp(128, 58, z2), lens: 5, shift: [330, 40] } });
    ui.tag(W.bodyPoint('azs', [-64, 14, 0]), 800, 600, 'Molette', { a: a0, c: C.blue, sub: 'poulie de 48 dents' }); ui.tag(W.bodyPoint('azs', [20, 0, 0]), 1250, 960, 'Vis M8', { a: say(c, 0, .15) * a0, c: C.blue }); { const s = say(c, 0, .3) * a0, p = [0, 0, 20], q = [0, -43.4, 20]; ui.dot3(p, { a: s, c: C.red, r: 9 }); ui.arrow3(p, q, { a: s, w: 4, both: 1 }); const m = W.project([0, -22, 20]); ui.text(m[0] + 20, m[1], `43${NB}mm`, { a: s, size: 32, w: 'b', fill: C.red, halo: 10 }); }
    ui.tag([0, -48.6, 20], 1500, 985, 'Écrou rond', { a: say(c, 1, .35) * a1, c: C.red, sub: 'il pivote dans la plaque de trépied' });
    if (a1 > .01) { const p = W.bodyPoint('azs', [-72, 0, 0]), q = W.bodyPoint('azs', [95, 0, 0]); ui.line3(p, q, { a: a1 * say(c, 1, .3), c: C.red, w: 3, dash: '22 7 4 7' }); }
    { const h = K.azScrew(0).hx, p = (dx, dy) => [h + dx, -43.35 + dy, 20]; ui.tag(add(W.center('PL-H36'), [0, 9, 0]), 1020, 300, 'Butée à aiguilles', { a: say(c, 2, .1) * a2 }); ui.tag(add(W.center('PL-H30'), [0, 7, 0]), 1660, 330, 'Butée à billes', { a: say(c, 2, .1) * a2 }); ui.tag(add(W.center('PL-H25'), [0, -7, 0]), 1660, 900, 'Deux rondelles ressorts', { a: say(c, 2, .2) * a2, c: C.orange }); ui.tag(p(0, -10), 1330, 985, 'Joue', { a: a2, c: C.az }); }
    ui.card(70, 190, 500, 'Azimut', [`Position : **${az < -.05 ? '−' : az > .05 ? '+' : ''}${fr(Math.abs(az), 1)}°**`, 'Un tour de molette : **99′**', 'Une dent : environ **2′**', 'Butées à ± 6,5°'], { a: c.on(0, 99, .8), c: C.blue, size: 27, al: [1, say(c, 0, .5), say(c, 0, .8), 1] });
    ui.card(70, 640, 500, 'Force dans la vis', [], { a: say(c, 2, .3) * a2, c: C.orange, h: 290 }); bar(ui, 96, 740, 280, 'Rafale, sans aucun frottement', 161, 667, N(161), C.ink, say(c, 2, .55) * a2); bar(ui, 96, 835, 280, 'Les ressorts tiennent', 667, 667, N(667), C.orange, say(c, 2, .85) * a2);
  },

  jeu(c, W, ui) {
    W.blank(); const x = 130, y = 850, w = 800, h = 560; ui.rect(70, 190, 960, 780, { a: c.on(0, 99, .2), sh: 1 });
    ui.group(c.on(0, 99, .2), () => { ui.arrow(x, y, x + w + 40, y, { c: C.soft, w: 4, s: 18 }); ui.arrow(x, y, x, y - h - 40, { c: C.soft, w: 4, s: 18 }); ui.text(x + w + 40, y + 42, 'tours de molette', { size: 27, fill: C.soft, anchor: 'end' }); ui.text(x + 22, y - h - 20, 'visée', { size: 27, fill: C.soft }); });
    const f = say(c, 0, 0, 1.4), g = say(c, 0, .25, 1.2), b = say(c, 0, .55, 1.6), r = say(c, 1, .6, 1.2), up = say(c, 1, .72, 1.6), A = [x + 60, y - 40], B = [A[0] + 620, A[1] - 460], M = [B[0] - 170, B[1]], E = [M[0] - 260, M[1] + 193], R = [E[0] + 170, E[1]], T = [R[0] + 190, R[1] - 141], L = (p, q, k) => [p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k];
    ui.poly([A, L(A, B, f)], { c: C.blue, w: 8 }); if (g > .01) ui.poly([B, L(B, M, g)], { c: C.red, w: 10 }); if (b > .01) ui.poly([M, L(M, E, b)], { c: C.blue, w: 8 }); if (r > .01) ui.poly([E, L(E, R, r)], { c: C.red, w: 10, a: .55 }); if (up > .01) { const q = L(R, T, up); ui.poly([R, q], { c: C.green, w: 10 }); ui.head(q[0], q[1], Math.atan2(T[1] - R[1], T[0] - R[0]), C.green, 34, up); }
    ui.text((B[0] + M[0]) / 2, B[1] - 26, `15′ perdues`, { a: g, size: 34, w: 'b', fill: C.red, anchor: 'middle' }); ui.text(T[0] + 24, T[1] + 70, 'on finit ici', { a: up, size: 32, w: 'b', fill: C.green }); ui.text(E[0] - 50, E[1] - 90, 'retour', { a: b, size: 28, fill: C.blue, w: 'b', anchor: 'end' }); ui.text(A[0] + 330, A[1] - 130, 'aller', { a: f, size: 28, fill: C.blue, w: 'b' });
    ui.group(c.on(0, 99, .8), () => { ui.card(1090, 190, 760, 'Perdu au changement de sens, en minutes d’arc', [], { c: C.red, h: 430, ts: 28 }); bar(ui, 1120, 300, 480, 'Jeu du filet', 7, 15, '7′  (4 à 11)', C.orange, say(c, 0, .4)); bar(ui, 1120, 395, 480, 'Flexion de la vis, de la joue et des plaques', 7, 15, '7′  (4 à 10)', C.gold, say(c, 0, .65)); bar(ui, 1120, 490, 480, 'Total, avec les arrondis', 15, 15, '15′  (11 à 20)', C.red, say(c, 0, .85)); });
    ui.card(1090, 660, 760, 'La règle', ['Toujours finir dans le **même sens**', 'Si on dépasse : revenir en arrière de plus d’un quart de tour, puis finir', 'Ensuite, le frottement tient la position'], { a: c.on(1), c: C.green, size: 28, al: [say(c, 1, .55), say(c, 1, .75), c.p(2, 0, .8)] });
  },

  resistance(c, W, ui) {
    const i = c.t < c.at(1) - .3 ? 0 : c.t < c.at(2) - .3 ? 1 : 2, t = c.t, S = [{ key: 'alt48', cam: { at: [0, 0, 58], az: -40 + 14 * c.u(0), el: 20, h: 190 } }, { key: 'alt48', cam: { at: [4, -4, 26], az: 38, el: -26, h: 160 } }, { key: 'side48', cam: { at: [0, 0, 62], az: -32, el: 16, h: 205 } }][i];
    W.draw({ base: false, floor: false, fe: { key: S.key, field: 's', scale: i === 2 ? 60 : 30, max: 50, unit: 1, hide: n => n === 'foot' || n === 'post' }, cam: { ...S.cam, lens: 8, shift: [330, 10] } });
    ui.group(1, () => { const x = 1130, y = 1000, w = 420; ui.raw(`<defs><linearGradient id='st'>${['#2f62bd', '#38a3a5', '#7fc97f', '#f2d043', '#d8352c'].map((q, j) => `<stop offset='${j * 25}%' stop-color='${q}'/>`).join('')}</linearGradient></defs><rect x='${x}' y='${y}' width='${w}' height='22' rx='4' fill='url(#st)'/>`); ui.text(x - 14, y + 20, '0', { size: 25, anchor: 'end' }); ui.text(x + w + 14, y + 20, `50${NB}MPa et plus`, { size: 25 }); ui.text(x + w / 2, y - 14, `Calcul sous 70${NB}N·m`, { size: 24, fill: C.soft, anchor: 'middle' }); });
    if (i === 1) { ui.tag([31, -20.2, 0], 900, 860, MPa(228), { a: c.on(1, 1), c: C.red, size: 32, sub: 'un point, au ras de l’appui' }); }
    if (i === 2) ui.arrow3([-20, -10, 128], [-62, -10, 128], { a: c.on(2), w: 13 });
    ui.group(c.on(0, 1, .6), () => { ui.card(70, 190, 520, `Aluminium, sous 70${NB}N·m`, [], { c: C.blue, h: 610, ts: 28 }); const L = [['Plaque de trépied, un point', 228], ['Plateau d’azimut', 129], ['Joues', 111], ['Plateau basculant', 98], ['Étrier et barre', 46]]; L.forEach((q, j) => { const a = j ? say(c, 0, .5 + .08 * j) : say(c, 1, .05); bar(ui, 96, 290 + j * 92, 310, q[0], q[1], 240, MPa(q[1]), j ? C.blue : C.red, a, 240, 1); }); ui.text(96, 775, `Trait rouge : limite de 240${NB}MPa`, { size: 24, w: 'b', fill: C.red }); });
    ui.group(c.on(2), () => { ui.card(70, 190, 520, `Accident : 150${NB}N·m`, [], { c: C.red, h: 330 }); limit(ui, 96, 290, 440, 'Tige M6', 118, 340, 'MPa', say(c, 2, .05)); limit(ui, 96, 410, 440, 'Vis du pivot', 534, 1080, 'MPa', say(c, 2, .2)); ui.card(70, 550, 520, 'Ensuite', ['Les pièces peuvent rester pliées', 'Tout démonter, tout contrôler'], { a: say(c, 2, .75), c: C.red, size: 27 }); });
  },

  raideur(c, W, ui) {
    const s = say(c, 0, .42, .01) > .5 && c.t < c.at(1) - .2 || c.t >= c.at(2) - .2, i = c.t >= c.at(3) - .2 ? 2 : s ? 1 : 0, key = ['alt48', 'side48', 'rim48'][i], load = .5 - .5 * Math.cos(c.t * 1.5), cam = [{ at: [0, 8, 88], az: 78, el: 8 }, { at: [0, -8, 88], az: -22, el: 12 }, { at: [0, -8, 88], az: -22, el: 12 }][i];
    W.draw({ base: false, floor: false, fe: { key, scale: 200, unit: load, max: .2, hide: n => n === 'foot' }, cam: { ...cam, h: 235, lens: 8, shift: [330, 10] } });
    ui.chip(1290, 1030, ['En altitude', 'Sur le côté', 'Sur le côté, bride du kit Power'][i] + ` : 70${NB}N·m, mouvements × 200`, { c: C.blue, size: 25, anchor: 'middle' });
    ui.group(c.on(0, 99, .4), () => { ui.card(70, 190, 560, 'Raideur à 48°, en N·m par radian', [], { c: C.blue, h: 640, ts: 27 }); const w = 370, m = 52000, L = [['Altitude, pièces soudées', 45000, '#9fb4d6', say(c, 0, .12)], ['Altitude, avec les jonctions', 35000, C.blue, say(c, 1, .7)], ['Côté, pièces soudées', 41000, '#9fb4d6', say(c, 0, .5)], ['Côté, avec les jonctions', 31000, C.blue, say(c, 1, .85)], ['Côté, bride du kit Power', 51000, C.green, say(c, 3, .6)]];
      L.forEach((q, j) => bar(ui, 96, 290 + j * 100, w, q[0], q[1], m, fr(q[1]), q[2], q[3])); ui.text(96, 800, 'Notre objectif : 50 000. Il n’est pas atteint partout', { a: say(c, 3, .7), size: 23, fill: C.soft }); });
    ui.group(c.on(2), () => { ui.card(70, 855, 560, `Mouvement pour 1${NB}N·m`, [`La base : **6 à 7″**. Un réducteur : **13 à 21″**`], { c: C.orange, size: 25, ts: 27 }); });
  },

  precision(c, W, ui) {
    const u = c.u(1), go = c.t < c.at(1) ? 0 : c.t < c.at(2) ? Math.sin(2 * Math.PI * u) : -c.p(2, 0, 2), ra = 90 * go, s = c.on(1), a = c.on(0, 0);
    W.draw({ lat: 48, ra, dec: 0, mount: true, ota: true, tripod: true, floor: false, show: noKit, cam: { at: [0, 40, 190], az: -8, el: 8, h: 820, lens: 8, shift: [470, 60] } });
    ui.table(70, 200, [430, 210, 210], [['Jeu en altitude', 'Bien réglé', 'Oublié'], ['Cônes à leur couple', '0', '0,3 à 2,9′'], ['Pivot serré sur ses bagues', '0', '0,8 à 3,9′']], { a, size: 27, rh: 66, al: j => say(c, 0, [0, .1, .5][j]) });
    ui.card(70, 440, 850, 'À régler une fois, au montage', [`Vis à pointe conique : **1${NB}N·m** sur l’étrier, **1,5${NB}N·m** sur la barre`, `Vis M4 des joues : **0,8${NB}N·m** au plus`, 'Contre-écrous bloqués, puis chercher un jeu à la main'], { a: say(c, 0, .3) * a, c: C.blue, size: 27 }); ui.card(70, 700, 850, '', ['Bien réglé : **0 à 0,5′** en tout'], { a: say(c, 0, .1) * a, c: C.green, size: 30 });
    ui.group(s, () => { const x = 470, y = 560, R = 330, k = 44; ui.circle(x, y, R, { c: C.ink, w: 8, fill: '#1c2733' }); for (let q = -6; q <= 6; q++) ui.line(x + q * k, y - (q % 5 ? 10 : 20), x + q * k, y + (q % 5 ? 10 : 20), { c: '#7f90a3', w: 2.4 }); ui.line(x - R + 14, y, x + R - 14, y, { c: '#7f90a3', w: 2.4 }); ui.line(x, y - R + 14, x, y + R - 14, { c: '#7f90a3', w: 2.4 });
      ui.circle(x + 2.5 * k * go, y, 13, { c: '#fff', w: 3, fill: C.red }); ui.text(x + 2.5 * k, y - 44, '2,5′', { a: say(c, 1, .35), size: 32, w: 'b', fill: '#ffd9a0', anchor: 'middle' }); ui.text(x - 2.5 * k, y - 44, '2,5′', { a: say(c, 1, .35), size: 32, w: 'b', fill: '#ffd9a0', anchor: 'middle' }); ui.text(x, y + R + 46, 'Où pointe l’axe de la monture, une graduation par minute d’arc', { size: 25, fill: C.soft, anchor: 'middle' }); });
    ui.card(70, 975, 800, '', ['Mise en station : télescope **du côté des photos**'], { a: c.on(2), c: C.green, size: 28 });
  },

  moteurs(c, W, ui) {
    const lat = 46.5 + 2.2 * Math.sin(c.t * .5), az = 3 * Math.sin(c.t * .42);
    W.draw({ lat, rod: 104, az, kit: true, paint: REAL, cam: { at: [-18, -18, 40], az: -36, el: 24, h: 225, lens: 14, shift: [330, 10] } });
    ui.tag(W.center('PL-K01 Altitude'), 1720, 930, 'Moteur d’altitude', { a: c.on(0, 1) }); ui.tag(W.center('PL-K01 Azimuth'), 800, 330, 'Moteur d’azimut', { a: c.on(0, 1) });
    ui.group(c.on(0, 99, 1), () => { ui.card(70, 190, 520, 'Couple du moteur / couple demandé', [], { c: C.blue, h: 480, ts: 25 }); const w = 300, L = [['Altitude, à 48°', 1.5, C.green, say(c, 0, .4)], ['Azimut, le plateau glisse bien', 2.2, C.green, say(c, 0, .72)], ['Azimut, cas moyen', 1.9, C.green, say(c, 0, .76)], ['Azimut, pire cas', 1.1, C.orange, say(c, 0, .85)]]; L.forEach((q, i) => bar(ui, 96, 285 + 90 * i, w, q[0], q[1], 2.2, fr(q[1], 1), q[2], q[3], 1, 1)); ui.text(96, 645, 'Trait rouge : sous 1, le moteur cale', { a: say(c, 0, .5), size: 24, w: 'b', fill: C.red }); });
    ui.group(c.on(1, 1), () => { ui.card(70, 700, 520, 'Moteur calé en butée', [], { c: C.red, h: 210, ts: 27 }); limit(ui, 96, 800, 440, 'Tige M6', 148, 340, 'MPa', say(c, 1, .3)); });
    ui.group(c.on(2), () => { ui.card(70, 700, 520, 'Latitude, avec les moteurs', [], { c: C.blue, h: 290, ts: 27 }); const X0 = l => 240 + (l - 30) * 10; [['Altitude', 36.1, 50.9, C.blue], ['Azimut', 40, 60.5, C.blue], ['Les deux', 40, 50.9, C.green]].forEach((q, i) => { const y = 800 + 50 * i; ui.text(96, y, q[0], { size: 25, w: i === 2 ? 'b' : 'm' }); ui.rect(X0(30), y - 21, 31 * 10, 26, { fill: '#e6ebf0', r: 3 }); ui.rect(X0(q[1]), y - 21, (q[2] - q[1]) * 10, 26, { fill: q[3], r: 3 }); }); [30, 40, 51, 60].forEach(l => ui.text(X0(l), 952, l + '°', { size: 23, anchor: 'middle', fill: C.soft })); });
  },

  fabrication(c, W, ui) {
    const k = c.p(0, .3, 2.6), b = c.p(1, 0, 1), a = 1 - b, buy = p => /^PL-H/.test(p.name);
    W.draw({ lat: 48, floor: false, show: p => /^PL-B/.test(p.name) || (b > .02 && noKit(p) && buy(p)), paint: p => /^PL-B/.test(p.name) ? { c: '#c9ced5', o: 1 - .75 * b } : { c: mix(REAL(p), has(p, 'PL-H37', 'PL-H26', 'PL-H14', 'PL-H13 PTFE sheet') ? '#1f9a55' : '#d3d9df', .85 * c.p(2)), o: b }, off: p => /^PL-B/.test(p.name) || b < .02 ? explode(p, k * (1 - b)) : null, cam: { at: c.lerp([0, -10, 62], [0, -10, 52], b), az: -38 + 14 * c.t / c.T, el: 24, h: c.lerp(300, 215, b), lens: 14, shift: [300, 10] } });
    [['PL-B01 ', 'Plaque de trépied', 1330, 1010], ['PL-B02 ', 'Plateau d’azimut', 840, 900], ['PL-B03 Cheek east', 'Joue, deux fois la même', 1700, 620], ['PL-B04 ', 'Plateau basculant', 860, 330], ['PL-B05 ', 'Étrier', 1720, 860], ['PL-B06 ', 'Barre d’altitude', 1650, 230]].forEach(q => ui.tag(add(W.center(q[0].trim()), [0, 0, q[1] === 'Étrier' ? -20 : 0]), q[2], q[3], q[1], { a: k * a, size: 24 }));
    ui.card(70, 190, 520, 'Usinage', ['Aluminium **6061-T6**', 'Tolérances courantes, **ISO 2768-m**', `Logements : **0,1${NB}mm** plus larges`, 'Aucun ajustement serré'], { a: c.on(0, 99, .8), c: C.blue, size: 27, al: [say(c, 0, .15), say(c, 0, .3), say(c, 0, .5), say(c, 0, .75)] });
    ui.card(70, 480, 520, 'Acheté, car précis', ['Roulements et bagues', 'Vis épaulées', 'Poulies crantées'], { a: c.on(1), c: C.gold, size: 27 });
    ui.card(70, 720, 520, 'À la maison', ['Tarauder une poulie en M6', 'Scier l’écrou rond et la tige', 'Frotter deux faces sur un abrasif', 'Découper la feuille de PTFE'], { a: c.on(2), c: C.green, size: 27, al: [.25, .42, .6, .85].map(f => say(c, 2, f)) });
  },

  achats(c, W, ui) {
    const SHOP = [[p => has(p, 'PL-H37', 'PL-H41', 'PL-H26', 'PL-H44'), '#e07b28'], [p => has(p, 'PL-H15', 'PL-H23', 'PL-H24', 'PL-H30', 'PL-H36', 'PL-H43', 'PL-H46'), '#d9a52f'], [p => /^PL-H/.test(p.name) && !has(p, 'PL-H13', 'PL-H42'), '#2f62bd']], on = [say(c, 0, .72), say(c, 0, .42), say(c, 0, .02)], m = c.p(1, 0, .8);
    W.draw({ lat: 48, floor: false, show: noKit, paint: p => { const i = SHOP.findIndex(q => q[0](p)); if (/^PL-B/.test(p.name)) return { c: '#c9ced5', o: .22 + .78 * m }; return i < 0 ? { c: '#c9ced5', o: .4 } : { c: mix('#c9ced5', SHOP[i][1], on[i]), o: Math.max(.3, on[i]) }; }, lines: .8, cam: { at: [0, -10, 52], az: -60 + 60 * c.t / c.T, el: 22, h: 210, lens: 14, shift: [340, 10] } });
    ui.group(c.on(0, 99, .2), () => { ui.card(70, 190, 660, 'Prix d’une base, réglée à la main', [], { c: C.blue, h: 640 }); const w = 420, L = [['Vis et ressorts, magasin français', 75, C.blue, on[2]], ['Roulements et bagues, magasin français', 48, C.gold, on[1]], ['Quatre articles d’AliExpress, douane comprise', 37, C.orange, on[0]], ['Feuille, frein-filet, câble', 25, C.dim, say(c, 0, .93)], ['Usinage de sept pièces (à confirmer)', 240, C.ink, say(c, 1, .05)]]; L.forEach((q, i) => bar(ui, 96, 290 + i * 92, w, q[0], q[1], 240, `${q[1]}${NB}€`, q[2], q[3])); ui.text(96, 785, `Total : environ **425${NB}€**`, { a: say(c, 1, .35), size: 34 }); });
    ui.card(70, 860, 660, '', ['Usinage estimé d’après le devis d’une forme proche'], { a: say(c, 1, .6), c: C.red, size: 25 });
  },

  montage(c, W, ui) {
    const e = c.ease, q = [0, 1, 2, 3].map(i => c.p(i, .3, 1.8)), s1 = c.p(1, 0, .8), s2 = c.p(2, 0, .8), k3 = say(c, 3, .02, 2.2), hold = p => /hold-down/i.test(p.name) || / no [123]\w?$/.test(p.name) && p.body === 'fix', cheek = p => has(p, 'PL-B03', 'PL-H06', 'PL-H46', 'PL-H28 Clamp screw M4 x 16 pivot', 'PL-H24');
    const jig = say(c, 0, .35, 1.2) * (1 - c.p(1, -.2, .8)), G = p => p.kit ? null : hold(p) ? 'hold' : p.body === 'fix' || p.body === 'nut' ? 'low' : p.name.startsWith('PL-B02') ? 'plate' : cheek(p) ? 'cheek' : p.body === 'azs' || has(p, 'PL-H36', 'PL-H30', 'PL-H25', 'PL-H23', 'PL-H42', 'PL-H47') ? 'azs' : p.body === 'az' ? 'last' : p.body === 'tilt' ? 'tilt' : 'alt';
    const seen = p => { const g = G(p); return !g ? 0 : g === 'plate' || g === 'cheek' ? 1 : g === 'azs' || g === 'low' ? s1 : g === 'hold' ? say(c, 1, .72, .5) : g === 'alt' ? Math.max(s2, k3) : g === 'last' ? k3 : Math.max(k3, jig); };
    const off = p => { const g = G(p), x = p.name.includes(' east') || / E\d?$/.test(p.name) ? 1 : -1; if (g === 'cheek' && c.t < c.at(1)) return [0, 0, 46 * (1 - q[0])]; if (g === 'low') return [0, 0, -44 * (1 - say(c, 1, .4, 1.4))]; if (g === 'azs') return p.body === 'azs' || has(p, 'PL-H36', 'PL-H30', 'PL-H25') ? [-60 * (1 - q[1]), 0, 0] : [0, 0, -20 * (1 - q[1])]; if (g === 'hold') return [0, 0, 40 * (1 - say(c, 1, .75, 1.2))]; if (g === 'alt') return [0, -70 * (1 - k3), 26 * (1 - k3)]; if (g === 'tilt') return [0, 0, 62 * (1 - Math.max(jig * (c.t < c.at(1) + .7 ? 1 : 0), say(c, 3, .22, 1.8)))]; return null; };
    W.draw({ lat: 48, floor: false, show: p => seen(p) > .02, paint: p => { const s = seen(p), g = G(p); return { c: BODY(p), o: g === 'tilt' && c.t < c.at(1) + .7 ? .35 * s : s }; }, off, cam: { at: [0, c.lerp(-8, -22, s2), c.lerp(44, 58, s2)], az: -40, el: 22, h: c.lerp(200, 245, s2), lens: 13, shift: [330, 10] } });
    [['Joues sur le plateau d’azimut', 'le plateau basculant sert de gabarit'], ['Roulement, vis, plaque de trépied', 'puis les trois vis à ressorts'], ['Altitude, sur l’établi', 'barre, tige, molette, étrier'], ['Tout assembler', 'étrier, plateau basculant, barre dans sa fourche']].forEach((r, i) => ui.group(c.p(i, 0, .7), () => { const y = 200 + 140 * i, now = i === 3 ? 1 : 1 - c.p(i + 1, 0, .5); ui.rect(70, y, 660, 118, { sh: 1 }); ui.num(116, y + 59, i + 1, { c: now > .5 ? C.blue : C.dim, r: 24 }); ui.text(162, y + 52, r[0], { size: 28, w: 'b' }); ui.text(162, y + 90, r[1], { size: 25, fill: C.soft }); }));
    ui.card(70, 790, 660, '', ['Ni presse, ni colle', `Frein-filet : **24${NB}h** avant le premier essai`], { a: say(c, 3, .6), c: C.green, size: 28 });
  },

  faiblesses(c, W, ui) {
    const A = [c.on(0, 0), c.on(1, 1), c.on(2, 2), c.on(3)], on = p => has(p, 'PL-H14') ? A[0] : has(p, 'PL-H37') ? A[1] : has(p, 'PL-H13') ? A[2] : 0, tri = c.t > c.at(3) - .2;
    if (!tri) { const L = [[0, -30, 62], [0, -48, 52], [0, 0, 25]], H = [200, 190, 190], k1 = c.p(1, -.3, 1.4), k2 = c.p(2, -.3, 1.4), J = a => c.lerp(c.lerp(a[0], a[1], k1), a[2], k2); W.draw({ lat: 48, show: noKit, paint: p => { const k = on(p); return k > .02 ? { c: mix('#c4cbd3', HI, k), o: Math.max(.2, k) } : { c: '#aeb8c3', o: .2 }; }, lines: .8, floor: false, cam: { at: J(L), az: -40, el: J([20, 20, 32]), h: J(H), lens: 12, shift: [370, 10] } }); }
    else { W.draw({ lat: 48, ra: -90, dec: 0, mount: true, ota: true, tripod: true, floor: false, show: noKit, cam: { at: [-60, 30, -170], az: 0, el: 4, h: 1500, lens: 8, shift: [360, 30] } }); const g = W.project(W.F(0, 100.5, -278.5)); ui.dot3(W.F(0, 100.5, -278.5), { a: A[3], c: C.red, r: 10 }); ui.arrow(g[0], g[1] + 14, g[0], g[1] + 170, { a: A[3], w: 10 }); }
    const T = [['Une seule tige M6 porte tout', 'Seul le câble de sécurité la double'], ['Filet M6 taillé dans la poulie', `17${NB}mm de long, en aluminium, à garder gras`], ['Frottement du PTFE supposé', '0,05 à 0,13 : il décide de l’effort en azimut'], ['Le trépied', 'il peut basculer avant que la base ne souffre']];
    T.forEach((q, i) => ui.group(c.p(i, 0, .7), () => { const y = 200 + 150 * i; ui.rect(70, y, 650, 128, { sh: 1 }); ui.num(116, y + 64, i + 1, { c: A[i] > .5 ? C.red : C.dim, r: 24 }); ui.text(162, y + 56, q[0], { size: 27, w: 'b' }); ui.text(162, y + 94, q[1], { size: 24, fill: C.soft }); }));
  },

  essais(c, W, ui) {
    const b = c.p(1, 0, 1.6), wob = say(c, 1, .6, 1);
    W.draw({ lat: 48, show: noKit, paint: BODY, floor: 0, cam: { at: c.lerp([0, -10, 55], [160, 0, 60], b), az: c.lerp(-38, 0, b), el: c.lerp(22, 9, b), h: c.lerp(215, 880, b), lens: 9, shift: [330, 30] } });
    const p = (x, dz = 0) => { const q = W.F(0, 14); return [x, q[1], q[2] + dz]; }, a = b * c.on(1, 2); ui.line3(p(-320, 6 * wob), p(600, -11 * wob), { a, c: '#5b6672', w: 13 });
    { const w = W.project(p(600, -11 * wob)), g = W.project(p(-300, 6 * wob)); ui.line(w[0], w[1], w[0], w[1] + 60, { a, c: C.ink, w: 4 }); ui.rect(w[0] - 45, w[1] + 60, 90, 90, { a, fill: C.red, r: 8 }); ui.text(w[0], w[1] + 185, `7,6${NB}kg`, { a, size: 30, w: 'b', fill: C.red, anchor: 'middle' }); ui.circle(g[0], g[1] - 62, 36, { a, fill: '#fff', w: 5 }); ui.line(g[0], g[1] - 62, g[0] + 24 * Math.sin(1.4 * wob), g[1] - 62 - 24 * Math.cos(1.4 * wob), { a, c: C.red, w: 5 }); ui.line(g[0], g[1] - 26, g[0], g[1] - 6, { a, w: 5 }); ui.text(g[0] - 36, g[1] - 118, `0,4 à 0,5${NB}mm`, { a: a * wob, size: 30, w: 'b' }); ui.text(g[0] + 60, g[1] - 54, 'comparateur à 30 cm', { a, size: 24, fill: C.soft }); ui.text(1290, 800, 'Mouvement très grossi', { a: a * wob, size: 24, fill: C.soft, anchor: 'middle' }); const o = W.project(p(0)), y = w[1] - 60; ui.arrow(w[0], y, o[0], y, { a, c: C.ink, w: 3, s: 15, both: 1 }); ui.text((w[0] + o[0]) / 2, y - 14, `60${NB}cm`, { a, size: 28, w: 'b', anchor: 'middle' }); }
    { const s = c.on(0, 0), q = W.center('PL-H37'), r = W.center('PL-H41'); ui.arrow3(add(q, [-8, -22, 0]), add(q, [-46, -30, -4]), { a: say(c, 0, .5) * s, w: 9 }); ui.arrow3(add(r, [0, -15, 0]), add(r, [0, -40, -20]), { a: say(c, 0, .75) * s, w: 9 }); }
    const T = [['Effort en altitude', `21 à 26${NB}N au bord de la molette`, say(c, 0, .45)], ['Effort en azimut', `17 à 35${NB}N au bord de la molette`, say(c, 0, .75)], ['Charge sur un établi', `arrêter au-dessus de 0,55${NB}mm`, say(c, 1, .02)], ['Basculement du trépied', 'câble de sécurité en place', say(c, 2, .02)]];
    T.forEach((q, i) => ui.group(q[2], () => { const y = 200 + 145 * i; ui.rect(70, y, 560, 122, { sh: 1 }); ui.num(116, y + 61, i + 1, { c: C.green, r: 24 }); ui.text(162, y + 53, q[0], { size: 28, w: 'b' }); ui.text(162, y + 90, q[1], { size: 24, fill: C.soft }); }));
    ui.text(70, 830, 'S’arrêter au premier essai raté', { a: say(c, 2, .5), size: 28, w: 'b', fill: C.red });
  },

  resume(c, W, ui) {
    W.draw({ lat: 48, show: noKit, paint: REAL, cam: { ...CAM.hero, az: -38 + c.t * 1.5, h: 240, shift: [-540, 30] } });
    [['Un triangle qui ne se dérègle pas', 'un seul côté change de longueur, aucun frein', C.blue], ['Un jeu repris partout où il gêne', 'serrage, cônes et ressorts ; en azimut, on finit dans le même sens', C.orange], ['Des pièces du commerce aux endroits précis', 'roulements, bagues, vis épaulées, poulies', C.gold]].forEach((q, i) => ui.group(say(c, 0, [.05, .4, .7][i]), () => { const y = 230 + i * 150; ui.rect(880, y, 970, 124, { sh: 1 }); ui.rect(880, y, 12, 124, { fill: q[2], r: 4 }); ui.text(922, y + 54, q[0], { size: 33, w: 'b', fill: q[2] }); ui.text(922, y + 94, q[1], { size: 26, fill: C.soft }); }));
    ui.card(880, 720, 970, 'Ce qu’il reste à faire', ['Un devis d’usinage pour cette forme', 'Mesurer les pièces du commerce avant de commander', 'Construire un premier exemplaire, et le mesurer'], { a: c.on(1), c: C.red, size: 29 });
  },

  fin(c, W, ui) {
    ui.text(960, 360, 'Polar Base Light', { size: 72, w: 'b', anchor: 'middle' }); ui.text(960, 425, 'Explication et justification mécanique, 27 décembre 2026', { size: 32, anchor: 'middle', fill: C.soft });
    ui.rect(560, 485, 800, 74, { fill: '#fff', stroke: C.red, sw: 3 }); ui.text(960, 533, 'Calculé, jamais construit ni essayé', { size: 33, w: 'b', fill: C.red, anchor: 'middle' });
    ['Images : modèle 3D de la base, déformées par éléments finis', 'Voix de synthèse : Kyutai TTS 1.6B, voix 5790 du corpus CML-TTS (CC-BY 4.0)', 'Pages, plans et calculs : upgrades/polar-base-light, dans le dépôt HEMY'].forEach((l, i) => ui.text(960, 650 + i * 56, l, { size: 29, anchor: 'middle', fill: C.soft }));
  },
};
