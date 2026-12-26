// The drawings of the film, one function for each scene. Called for each frame: a scene has no memory
import { C, K, fr, BODY, REAL, CAM, CHAPTERS, explode } from '../lib.js';
const noKit = p => !p.kit, X = [1, 0, 0], Y = [0, 1, 0], Z = [0, 0, 1], NB = '\u00a0', HI = '#d8352c';
const mix = (a, b, k) => '#' + [1, 3, 5].map(i => Math.round(parseInt(a.slice(i, i + 2), 16) * (1 - k) + parseInt(b.slice(i, i + 2), 16) * k).toString(16).padStart(2, '0')).join('');
const say = (c, i, f, d = .7) => c.ease((c.t - c.at(i) - f * (c.end(i) - c.at(i))) / d);             // 0 to 1 when the fraction f of sentence i is reached
const has = (p, ...q) => q.some(z => p.name.startsWith(z));
const add = (a, b, k = 1) => a.map((v, i) => v + k * b[i]);
// horizontal bar with its name and value. mark: a red dashed line at this value, on the bar only, and the figure stands to the right of the longest bar
function bar(ui, x, y, w, name, v, max, txt, col, a, mark = 0, m = 0) { ui.text(x, y, name, { a, size: 25 }); ui.rect(x, y + 13, w * v / max * a, 28, { a, fill: col, r: 3 }); if (mark) ui.line(x + w * mark / max, y + 7, x + w * mark / max, y + 47, { a: a * m, c: C.red, w: 4 }); ui.text(x + (mark ? w : w * v / max * a) + 12, y + 36, txt, { a, size: 26, w: 'b', fill: col }); }

export default {
  objet(c, W, ui) {
    W.draw({ lat: 48, show: noKit, paint: REAL, cam: { at: [0, -8, 52], az: -72 + 100 * c.t / c.T, el: 22, h: 215, lens: 14, shift: [270, 10] } });
    ui.card(70, 190, 560, 'La base, réglée à la main', [`Masse : **1,15${NB}kg**`, 'Latitude : **20 à 65°**', 'Azimut : **± 6°**', `Du trépied à la bride : **72${NB}mm** à 48°`], { a: c.on(0, 99, .8), c: C.blue, size: 27 });
    const a = c.on(1); ui.rect(70, 480, 560, 446, { a, sh: 1 });
    CHAPTERS.forEach((q, i) => ui.group(a * c.p(1, .2 + i * .2, .5), () => { const y = 526 + i * 42; ui.circle(108, y - 9, 17, { c: '#fff', w: 0, fill: i ? '#dfe5ec' : C.blue }); ui.text(108, y - .5, q.n, { size: 24, w: 'b', anchor: 'middle', fill: i ? C.soft : '#fff' }); ui.text(142, y, q.t, { size: 26, w: i ? 'm' : 'b', fill: i ? C.ink : C.blue }); }));
    ui.chip(70, 1010, 'Calculé. Jamais construit, jamais mesuré', { a: c.on(2), c: C.red, size: 28 });
  },

  charges(c, W, ui) {
    const k1 = c.p(1, 0, 2.2), k2 = c.p(2, 0, 2), h = -90 * c.p(1, .5, 2.6), cs = Math.cos(h * K.D), sn = Math.sin(h * K.D), S = (r, u) => W.F(r * cs, u, r * sn), J = (a, b, d) => c.lerp(c.lerp(a, b, k1), d, k2);
    W.draw({ lat: 48, ra: h, dec: 0, mount: true, ota: true, tripod: true, floor: false, show: noKit, cam: { at: J([0, 20, 200], [-60, 40, 170], [-40, 40, 190]), az: J(90, 0, -28), el: J(3, 3, 16), h: J(760, 660, 740), lens: 8, shift: [330, 40] } });
    const G = S(278.5, 100.5), one = c.on(0, 1), two = say(c, 1, .55) * c.on(1, 1), px = p => W.project(p), g = px(G);
    ui.dot3(G, { a: one, c: C.red, r: 9 }); ui.tag(G, c.lerp(840, 1160, k1), c.lerp(330, 900, k1), 'Centre de gravité', { a: c.on(0, 0), c: C.red, sub: `à 20${NB}cm de la fixation` });
    ui.tag(W.F(0, 60, 0), 1690, 760, 'Monture', { a: c.on(0, 0), sub: `4,5${NB}kg` });
    ui.arrow(g[0], g[1] + 12, g[0], g[1] + 190, { a: two, w: 10 }); ui.text(g[0] - 22, g[1] + 150, `105${NB}N`, { a: two, size: 32, w: 'b', fill: C.red, anchor: 'end' });
    { const o = px([0, G[1], G[2]]), y = 215; for (const q of [g, o]) ui.line(q[0], q[1] - 14, q[0], y - 12, { a: two, c: C.red, w: 1.8, dash: '8 7' }); if (two > .01) { ui.arrow(g[0], y, o[0], y, { a: two, w: 3, s: 16, both: 1 }); ui.text((g[0] + o[0]) / 2, y - 14, `28${NB}cm`, { a: two, size: 28, w: 'b', fill: C.red, anchor: 'middle', halo: 8 }); } }
    const wind = say(c, 2, .05), push = say(c, 2, .5); [360, 460, 560].forEach((y, i) => ui.arrow(690, y, 850 + 14 * i, y + 4, { a: wind * (1 - push), c: C.blue, w: 7 })); ui.text(765, 625, 'Rafale', { a: wind * (1 - push), size: 27, w: 'd', fill: C.blue, anchor: 'middle' });
    ui.arrow3(W.F(210, 350, -172), W.F(78, 350, -172), { a: push, w: 12 }); { const q = px(W.F(215, 350, -172)); ui.text(q[0], q[1] - 22, `Appui de 200${NB}N`, { a: push, size: 30, w: 'b', fill: C.red, anchor: 'middle', halo: 9 }); }
    ui.card(70, 190, 500, 'Télescope complet, au plus', [`**10,7${NB}kg** à 48° et plus au nord`, `**9,8${NB}kg** à 43°`, `**7,5${NB}kg** à 20°`], { a: c.on(0, 99, .8), c: C.blue, size: 27 });
    ui.group(c.on(1, 99, 1), () => { ui.card(70, 460, 500, 'Moments sur la base', [], { h: 380, c: C.red }); bar(ui, 96, 560, 300, 'Télescope sur le côté', 30, 150, `30${NB}N·m`, C.ink, say(c, 1, .6)); bar(ui, 96, 655, 300, `Rafale, 55 à 65${NB}km/h`, 7, 150, `7${NB}N·m`, C.blue, wind); bar(ui, 96, 750, 300, 'Appui au bout du tube', 150, 150, `150${NB}N·m`, C.red, push); });
  },

  architecture(c, W, ui) {
    const L = [['fix', 'nut'], ['az', 'azs'], ['tilt'], ['yoke', 'wheel', 'rod']], T = [say(c, 0, .02), say(c, 0, .42), say(c, 1, .05), say(c, 1, .5)], all = c.p(2, 0, .8), N = i => T[i] * (1 - (T[i + 1] ?? 0)) , of = p => L.findIndex(q => q.includes(p.body));
    W.draw({ lat: 48, show: noKit, paint: p => { const i = of(p); return mix(BODY(p), '#e3e8ed', (1 - Math.max(T[i] * .999, 0)) * .92 * (1 - all)); }, cam: { ...CAM.hero, az: -38 + 5 * Math.sin(c.t / 4), h: 205, shift: [300, 30] } });
    const G = [['Plaque de trépied', 'Fixe. Trois vis M6, ou une vis 3/8"', C.fix], ['Plateau d’azimut et ses deux joues', 'Tournent autour de la verticale', C.az], ['Plateau basculant', 'Porte la monture, s’incline avec la latitude', C.tilt], ['Étrier, molette et tige filetée', 'Règlent l’inclinaison', C.yoke]];
    G.forEach((q, i) => ui.group(T[i], () => { const y = 200 + i * 118; ui.rect(70, y, 600, 100, { sh: 1 }); ui.rect(70, y, 12, 100, { fill: q[2], r: 4 }); ui.text(104, y + 42, q[0], { size: 29, w: 'b', fill: N(i) > .5 ? q[2] : C.ink }); ui.text(104, y + 78, q[1], { size: 24, fill: C.soft }); }));
    ui.card(70, 700, 600, 'Comment le jeu est repris', ['**Cônes :** pivot, étrier et barre', '**Ressorts :** pivot, filet, plateau d’azimut', '**Serrage :** écrou rond de l’azimut', '**Colle :** roulement et bagues'], { a: c.on(2, 99, .8), c: C.blue, size: 26, al: [.3, .45, .6, .75].map(f => say(c, 2, f)) });
  },

  pivot(c, W, ui) {
    const l = 48 * K.D, u = [0, Math.cos(l), Math.sin(l)], n = [0, -Math.sin(l), Math.cos(l)], P = [0, 27, 47], at = (x, q) => add([x, P[1], P[2]], n, q), solo = c.p(3, 0, .8), press = say(c, 1, .45), loop = say(c, 2, .02), serv = say(c, 2, .5);
    const shaft = p => has(p, 'PL-H34'), cone = p => has(p, 'PL-H32');
    W.draw({ lat: 48, floor: false, show: p => has(p, 'PL-B03', 'PL-B04', 'PL-H32', 'PL-H33', 'PL-H34', 'PL-H11 Washer M6 pivot', 'PL-H12 Disc springs pivot', 'PL-H16 Lock nut M6 pivot'), paint: p => shaft(p) ? mix('#5f7fae', HI, .85 * Math.max(loop * (1 - solo) * .6, solo)) : cone(p) ? mix('#c9a227', '#e3e8ed', .8 * solo) : BODY(p), cut: { n: u, d: P[1] * u[1] + P[2] * u[2] }, cam: { at: at(-3, 14), az: 180, el: 48, h: 122, lens: 5, shift: [300, 30] } });
    const s0 = c.on(0, 1), tag = (id, x, y, s, o) => ui.tag(W.center(id), x, y, s, o);
    ui.tag(at(9, 54), 1000, 200, 'Plateau basculant', { a: c.on(0), c: C.tilt }); ui.tag(at(41, -14), 760, 960, 'Joue', { a: s0, c: C.az }); ui.tag(at(38, 4.4), 800, 480, 'Vis M12 percée', { a: c.on(0, 2, 1.4) }); ui.tag(at(-38, 4.4), 1730, 480, 'Vis M12 percée', { a: c.on(0, 2, 1.4) });
    ui.tag(at(4, 0), 1260, 930, 'Axe : vis M6 en acier', { a: say(c, 1, .05), c: solo > .5 ? C.red : C.ink }); tag('PL-H12 Disc springs pivot', 800, 850, 'Six rondelles ressorts', { a: say(c, 1, .22) * c.on(1, 2), c: C.orange });
    for (const s of [-1, 1]) ui.arrow3(at(s * 54, 12.5), at(s * 37, 12.5), { a: press * c.on(1, 2), w: 11 });
    for (const s of [-1, 1]) ui.arrow3(at(s * 30, 0), at(s * 10, 0), { a: loop * c.on(2, 2), w: 8, c: '#ffffff' });
    ui.card(70, 190, 500, 'Effort sur un cône', [], { a: c.on(1, 99, 1), c: C.blue, h: 370 }); bar(ui, 96, 290, 280, 'Poussé par les ressorts', 2175, 2175, `2${NB}175${NB}N`, C.orange, press); bar(ui, 96, 385, 280, 'Reçu en service, au plus', 714, 2175, `714${NB}N`, C.ink, serv); bar(ui, 96, 480, 280, 'Appui sur tout le tour jusqu’à', 1088, 2175, `1${NB}088${NB}N`, C.green, say(c, 2, .75));
    ui.card(70, 600, 500, 'Sécurité', ['L’axe traverse tout : le plateau ne peut pas tomber si un cône se desserre'], { a: c.on(3), c: C.red, size: 27 });
  },

  altitude(c, W, ui) {
    const s = K.stops(104), lo = s[0], hi = s[1], a1 = c.u(1), e = c.ease, k3 = c.u(3); let lat = 43; if (c.t >= c.at(1) && c.t < c.at(2)) lat = 43 + 5 * Math.sin(2 * Math.PI * a1) * e(a1 * 6) * e((1 - a1) * 6); if (c.t >= c.at(3)) lat = k3 < .45 ? c.lerp(43, lo, e(k3 / .4)) : c.lerp(lo, hi, e((k3 - .5) / .42));
    const z = c.p(2, 0, 1.4) * (1 - c.p(3, 0, 1.2)), base = { at: [0, -14, 56], az: 90, el: 0, h: 172, lens: 5, shift: [330, 24] };
    W.pose({ lat }); const F = W.S(0, 16);
    W.draw({ lat, rod: 104, floor: false, show: noKit, cut: { n: X, d: 0, on: p => !has(p, 'PL-H14') }, cam: { ...base, at: c.lerp(base.at, F, z), h: c.lerp(172, 62, z) } });
    const t0 = c.on(0, 0), t1 = c.on(1, 1), t2 = c.on(2, 2), t3 = c.on(3);
    ui.tag(W.S(-15, 12), 800, 520, 'Molette', { a: t0, c: C.wheel ?? C.blue, sub: 'poulie de 60 dents' }); ui.tag(W.S(-3.8, 9), 830, 720, 'Écrou collé', { a: say(c, 0, .25) * t0 }); ui.tag(W.S(7, 4), 1480, 930, 'Butée à aiguilles', { a: say(c, 0, .75) * t0 }); ui.tag(W.S(7, 26), 1560, 380, 'Butée à aiguilles', { a: say(c, 0, .75) * t0 });
    ui.tag(W.S(0, 58), 800, 330, 'Tige filetée M6', { a: t1, c: C.gold, sub: 'elle ne tourne pas' }); ui.tag(W.T(45, 0), 1640, 330, 'Plateau basculant', { a: t1, c: C.tilt });
    { const p = W.S(-13, 44), q = W.S(-13, 70); ui.arrow3(p, q, { a: t1, c: C.gold, w: 8, both: 1 }); }
    ui.tag(W.S(-4, 19.8), 790, 430, 'Second écrou', { a: t2, sub: 'tourne avec la molette' }); ui.tag(W.S(5, 22.7), 1620, 420, 'Rondelles ressorts', { a: say(c, 2, .22) * t2, c: C.orange }); ui.tag(W.S(4, 11), 1650, 690, 'Premier écrou', { a: t2 }); ui.arrow3(W.S(-6.5, 24.5), W.S(-6.5, 18.6), { a: say(c, 2, .3) * t2, w: 11 }); ui.arrow3(W.S(11, 12), W.S(11, 6), { a: say(c, 2, .45) * t2, w: 11 });
    const low = t3 * (k3 > .4 && k3 < .5 ? 1 : 0), high = t3 * (k3 > .92 ? 1 : 0); for (const [a, w, y, l] of [[low, -9, 960, `Butée basse : ${fr(lo, 1)}°`], [high, 34, 330, `Butée haute : ${fr(hi, 1)}°`]]) { const q = W.project(W.S(0, w)); ui.circle(q[0], q[1], 46, { a, c: C.red, w: 6 }); ui.tag(null, 800, y, l, { a, c: C.red, size: 29 }); }
    ui.card(70, 190, 490, 'Altitude', [`Latitude : **${fr(lat, 1)}°**`, `Un tour de molette : **${fr(K.perTurn(lat), 0)}′**`, 'Tige de 104 mm : 36 à 50,9°', 'Trois tiges, de 20 à 65°'], { a: c.on(0, 99, .8), c: C.blue, size: 27 });
    ui.card(70, 480, 490, 'Ressorts', [], { a: c.on(2, 99, 1), c: C.orange, h: 290 }); bar(ui, 96, 580, 270, 'Ils tiennent', 503, 503, `503${NB}N`, C.orange, say(c, 2, .7)); bar(ui, 96, 675, 270, 'Traction au plus, avec rafale', 329, 503, `329${NB}N`, C.ink, say(c, 2, .8));
  },

  azimut(c, W, ui) {
    const u = c.u(1), az = c.t > c.at(1) && c.t < c.at(2) ? 5.5 * Math.sin(2 * Math.PI * u) * c.ease(u * 6) * c.ease((1 - u) * 6) : 0, z = c.p(1, .2, 1.6), v = 1 - c.p(1, 0, .8), a0 = c.on(0, 0), a1 = c.on(1, 1);
    W.draw({ lat: 48, az, floor: false, show: p => noKit(p) && ['fix', 'az', 'azs', 'nut'].includes(p.body) && !/pivot|M12|yoke/i.test(p.name), paint: p => has(p, 'PL-B02') && v > .02 ? { c: BODY(p), o: 1 - .62 * v * say(c, 0, .3) } : BODY(p), cut: { n: Z, d: 20.3 }, cam: { at: c.lerp([0, -5, 20], [-6, -24, 20], z), az: 0, el: 89.9, h: c.lerp(128, 104, z), lens: 5, shift: [310, 30] } });
    ui.tag([0, 16, 17], 1560, 215, 'Roulement à billes', { a: say(c, 0, .12) * a0 }); ui.tag([40, 30, 10], 1740, 420, 'Bande de PTFE', { a: say(c, 0, .5) * a0, c: '#8a6d45', sub: 'quatre, sous le plateau' }); ui.tag([-26, -3, 21], 800, 560, 'Vis à ressorts', { a: say(c, 0, .75) * a0, c: C.orange, sub: `trois, 801${NB}N chacune` });
    ui.tag(W.center('PL-H41'), 730, 470, 'Molette', { a: a1, c: C.blue, sub: 'poulie de 48 dents' }); ui.tag(W.bodyPoint('azs', [-14, 0, 0]), 900, 960, 'Vis M8', { a: a1, c: C.blue }); ui.tag([0, -43.5, 20], 1520, 960, 'Écrou rond', { a: say(c, 1, .3) * a1, c: C.nut ?? C.red, sub: 'il pivote dans la plaque de trépied' });
    if (a1 > .01) { const p = W.bodyPoint('azs', [-72, 0, 0]), q = W.bodyPoint('azs', [40, 0, 0]); ui.line3(p, q, { a: a1 * say(c, 1, .6), c: C.red, w: 3, dash: '22 7 4 7' }); }
    ui.card(70, 190, 520, 'Azimut', [`Position : **${az < -.05 ? '−' : az > .05 ? '+' : ''}${fr(Math.abs(az), 1)}°**`, 'Butées à ± 6,5°', 'Un tour de molette : **99′**', 'Une dent : environ **2′**'], { a: c.on(0, 99, .8), c: C.blue, size: 27 });
    // what is lost at a change of direction
    ui.group(c.on(2), () => { const x = 110, y = 875; ui.card(70, 465, 520, 'Au changement de sens', [], { c: C.red, h: 555 }); ui.arrow(x, y, x + 440, y, { c: C.soft, w: 3, s: 14 }); ui.arrow(x, y, x, y - 300, { c: C.soft, w: 3, s: 14 }); ui.text(x + 440, y + 34, 'molette', { size: 24, fill: C.soft, anchor: 'end' }); ui.text(x + 14, y - 282, 'visée', { size: 24, fill: C.soft });
      const f = say(c, 2, .02, 1.6), g = say(c, 2, .25, 1.4), h = say(c, 2, .5, 1.4), A = [x + 30, y - 20], B = [A[0] + 330 * f, A[1] - 220 * f], D = [B[0] - 95 * g, B[1]], E = [D[0] - 200 * h, D[1] + 133 * h]; ui.poly([A, B], { c: C.blue, w: 6 }); if (g > .01) ui.poly([B, D], { c: C.red, w: 8 }); if (h > .01) ui.poly([D, E], { c: C.blue, w: 6 }); ui.text(A[0] + 282, A[1] - 236, '7′ perdues', { a: g, size: 28, w: 'b', fill: C.red, anchor: 'middle' });
      ui.text(96, 955, '7′ typiques, 13′ au pire : 3 à 6 dents', { a: g, size: 25, w: 'd' }); ui.text(96, 992, 'Finir toujours dans le même sens', { a: say(c, 2, .6), size: 25, w: 'd', fill: C.green }); });
  },

  marges(c, W, ui) {
    const R = [['', 'Calculé', 'Limite', 'Marge'], ['Aluminium, base sous 70 N·m', `170${NB}MPa`, `240${NB}MPa`, '{green:1,4}'], ['Tige M6, avec la flexion (estimation)', `150${NB}MPa`, `640${NB}MPa`, '{green:4}'], ['Ressorts d’altitude, contre la traction', `329${NB}N`, `503${NB}N`, '{green:1,5}'], ['Cône du pivot, appui sur tout le tour', `714${NB}N`, `1${NB}088${NB}N`, '{green:1,5}'], ['Vis d’azimut, rafale sans aucun frottement', `161${NB}N`, `667${NB}N`, '{green:4}'],
      ['Un point de la plaque de trépied', `263${NB}MPa`, `240 à 276${NB}MPa`, '{red:À vérifier}'], ['Cône du pivot, dans l’accident', `2${NB}712${NB}N`, `2${NB}175${NB}N`, '{red:Dépassé}']], T = [say(c, 0, 0), say(c, 0, .2), say(c, 1, .05), say(c, 1, .6), say(c, 1, .72), say(c, 1, .84), say(c, 2, .25), say(c, 3, .1)];
    ui.table(120, 200, [720, 300, 330, 330], R, { size: 32, rh: 88, al: i => T[i] });
    ui.text(120, 990, 'Limite de l’aluminium : 240 MPa pour la qualité la plus basse, 276 pour le 6061-T6 courant', { a: T[1], size: 25, fill: C.soft }); ui.text(120, 1030, 'Accident : le cône décolle, le bord du siège cède un peu, puis l’axe porte le plateau', { a: T[7], size: 27, w: 'd', fill: C.red });
  },

  raideur(c, W, ui) {
    const i = c.t < c.at(1) - .2 ? 0 : c.t < c.at(2) - .2 ? 1 : 2, key = ['alt48', 'side48', 'rim48'][i], t = c.t - c.at(i), load = .5 - .5 * Math.cos(Math.max(0, t) * 1.5), cam = [{ at: [0, 8, 88], az: 78, el: 8 }, { at: [0, -8, 88], az: -22, el: 12 }, { at: [0, -8, 88], az: -22, el: 12 }][i];
    W.draw({ base: false, floor: false, fe: { key, scale: 200, unit: load, max: .2, hide: n => n === 'foot' }, cam: { ...cam, h: 235, lens: 8, shift: [330, 10] } });
    ui.chip(1210, 1030, ['En altitude', 'Sur le côté', 'Sur le côté, bride du kit Power'][i] + ` : 70${NB}N·m, mouvements × 200`, { c: C.blue, size: 25, anchor: 'middle' });
    ui.card(70, 190, 540, 'Ce que montre l’image', ['La base et un poteau à la place de la monture', 'Bleu : ne bouge pas. Rouge : bouge le plus'], { a: c.on(0, 0, .8), c: C.blue, size: 26 });
    ui.group(c.on(1), () => { ui.card(70, 190, 540, 'Raideur à 48°, en N·m par radian', [], { c: C.blue, h: 560, ts: 27 }); const w = 330, m = 79000, L = [['Bride v2.0, en altitude', 45000, C.orange, say(c, 1, .25)], ['Bride v2.0, sur le côté', 39000, C.orange, say(c, 1, .6)], ['Bride du kit Power, en altitude', 47000, C.orange, say(c, 2, .55)], ['Bride du kit Power, sur le côté', 79000, C.green, say(c, 2, .75)]];
      L.forEach((q, j) => bar(ui, 96, 290 + j * 100, w, q[0], q[1], m, `${fr(q[1])}`, q[2], q[3], 50000, say(c, 1, .8))); ui.text(96, 715, `Trait rouge : objectif de 50${NB}000`, { a: say(c, 1, .8), size: 25, w: 'b', fill: C.red }); });
  },

  moteurs(c, W, ui) {
    const lat = 46.5 + 2.2 * Math.sin(c.t * .5), az = 3 * Math.sin(c.t * .42);
    W.draw({ lat, az, kit: true, paint: REAL, cam: { at: [-18, -18, 40], az: -36, el: 24, h: 225, lens: 14, shift: [330, 10] } });
    ui.tag(W.center('PL-K01 Altitude'), 1720, 930, 'Moteur d’altitude', { a: c.on(0, 1) }); ui.tag(W.center('PL-K01 Azimuth'), 800, 330, 'Moteur d’azimut', { a: c.on(0, 1) });
    ui.group(c.on(0, 99, 1), () => { ui.card(70, 190, 520, 'Couple du moteur / couple demandé', [], { c: C.blue, h: 480, ts: 27 }); const w = 300, L = [['Altitude, à 48°', 1.5, C.green, say(c, 0, .55)], ['Azimut, frottement 0,06', 1.9, C.green, say(c, 1, .05)], ['Azimut, frottement 0,12', 1.2, C.orange, say(c, 1, .2)], ['Le même, plaque déformée', .96, C.red, say(c, 1, .3)]]; L.forEach((q, i) => bar(ui, 96, 285 + 90 * i, w, q[0], q[1], 1.9, fr(q[1], q[1] < 1 ? 2 : 1), q[2], q[3], 1, 1)); ui.text(96, 645, 'Trait rouge : sous 1, le moteur cale', { a: say(c, 0, .55), size: 24, w: 'b', fill: C.red }); });
    ui.group(c.on(2), () => { ui.card(70, 700, 520, 'Latitude, avec les moteurs', [], { c: C.blue, h: 290, ts: 27 }); const X0 = l => 240 + (l - 20) * 7.2; [['Altitude', 36.1, 50.9, C.blue], ['Azimut', 40, 65, C.blue], ['Les deux', 40, 50.9, C.green]].forEach((q, i) => { const y = 800 + 50 * i; ui.text(96, y, q[0], { size: 25, w: i === 2 ? 'b' : 'm' }); ui.rect(X0(20), y - 21, 45 * 7.2, 26, { fill: '#e6ebf0', r: 3 }); ui.rect(X0(q[1]), y - 21, (q[2] - q[1]) * 7.2, 26, { fill: q[3], r: 3 }); }); [20, 40, 50.9, 65].forEach(l => ui.text(X0(l), 952, fr(l, l % 1 ? 1 : 0) + '°', { size: 23, anchor: 'middle', fill: C.soft })); });
  },

  fabrication(c, W, ui) {
    const k = c.p(0, .3, 2.6), s1 = c.p(1, 0, .8), a = 1 - s1;
    W.draw({ lat: 48, floor: false, show: p => /^PL-B/.test(p.name), paint: () => '#c9ced5', off: p => explode(p, k), cam: { at: [0, -10, 62], az: -38 + 10 * c.t / c.T, el: 24, h: 300, lens: 14, shift: [300, 10] } });
    [['PL-B01 ', 'Plaque de trépied', 1330, 1010], ['PL-B02 ', 'Plateau d’azimut', 840, 900], ['PL-B03 Cheek east', 'Joue, deux fois la même', 1700, 620], ['PL-B04 ', 'Plateau basculant', 860, 330], ['PL-B05 ', 'Étrier', 1720, 860], ['PL-B06 ', 'Barre d’altitude', 1650, 230]].forEach(q => ui.tag(W.center(q[0].trim()), q[2], q[3], q[1], { a: k * a, size: 24 }));
    ui.card(70, 190, 520, 'Prix d’une base, à la main', ['Usinage, devis réel : **149 €**', 'Port, TVA et droits : environ 91 €', 'Pièces du commerce : environ 225 €', 'Total : **environ 465 €**', 'Moteurs, en plus : environ 150 €'], { a: c.on(0, 99, .8), c: C.blue, size: 27, al: [say(c, 0, .35), say(c, 0, .5), say(c, 0, .7), say(c, 0, .82), say(c, 0, .9)] });
    // the cone screw M12 x 25, drilled, in section. 1 mm = 26 pixels
    ui.group(s1, () => { ui.rect(640, 150, 1280, 900, { fill: '#f1f4f7', r: 0 }); const S = 26, x = 860, y = 600, up = [], n = 11, tip = 20.5, H = 3.25, body = s => { const q = [[x, y + s * H * S], [x, y + s * 6 * S]]; for (let i = 0; i < n; i++) q.push([x + (i + .5) * 1.75 * S, y + s * 4.93 * S], [x + (i + 1) * 1.75 * S, y + s * 6 * S]); q.push([x + tip * S, y + s * 5.1 * S], [x + (tip + 1.85) * S, y + s * H * S]); return q; };
      ui.raw(`<defs><pattern id='h' width='14' height='14' patternUnits='userSpaceOnUse' patternTransform='rotate(45)'><rect width='14' height='14' fill='#d9c07a'/><line x1='0' y1='0' x2='0' y2='14' stroke='#7a6420' stroke-width='2.4'/></pattern></defs>`); for (const s of [-1, 1]) ui.poly(body(s), { fill: 'url(#h)', w: 3, close: 1 });
      ui.line(x - 50, y, x + 26 * S, y, { c: C.soft, w: 2.4, dash: '26 8 3 8' }); ui.arrow(x + 5 * S, y - H * S, x + 5 * S, y + H * S, { c: C.ink, w: 4, s: 18, both: 1 }); ui.text(x + 5 * S + 18, y - 18, `Ø 6,5${NB}mm`, { size: 34, w: 'b', halo: 9 });
      const xw = x + 9.625 * S, a = say(c, 1, .45); ui.line(xw, y - 4.93 * S, xw, y - 9 * S, { a, c: C.red, w: 2 }); ui.line(xw - 60, y - H * S, xw + 60, y - H * S, { a, c: C.red, w: 5 }); ui.line(xw - 60, y - 4.93 * S, xw + 60, y - 4.93 * S, { a, c: C.red, w: 5 }); ui.text(xw, y - 9.6 * S, `paroi au fond du filet : 1,7${NB}mm`, { a, size: 34, w: 'b', fill: C.red, anchor: 'middle' }); ui.text(x + 12 * S, y + 9 * S, 'Vis M12 × 25 à pointe conique, inox, percée de part en part', { size: 28, w: 'd', anchor: 'middle' }); });
    ui.card(70, 560, 520, 'À essayer avant de commander', ['Percer une vis M12 à 6,5 mm', 'Si le trou dévie : une autre vis', 'Tout le pivot en dépend'], { a: say(c, 1, .55), c: C.red, size: 27 });
  },

  faiblesses(c, W, ui) {
    const A = [c.on(0, 0), c.on(1, 1), say(c, 2, .02) * (1 - say(c, 2, .5)), say(c, 2, .5)], on = p => has(p, 'PL-H14') ? A[0] : has(p, 'PL-H38') || has(p, 'PL-H39 Set screw M4 x 10 altitude') ? A[1] : has(p, 'PL-B04') || has(p, 'PL-H32') ? A[2] : has(p, 'PL-H13 PTFE tape') ? A[3] : 0, L = [[0, -30, 62], [0, -48, 52], [0, 22, 50], [0, 0, 25]], H = [195, 160, 170, 180], q = c.t < c.at(1) - .3 ? 0 : 1, k1 = c.p(1, -.3, 1.4), k2 = c.p(2, -.3, 1.4), k3 = say(c, 2, .48, 1.4), J = (a, i) => c.lerp(c.lerp(c.lerp(a[0], a[1], k1), a[2], k2), a[3], k3);
    W.draw({ lat: 48, show: noKit, paint: p => { const k = on(p); return k > .02 ? { c: mix('#c4cbd3', HI, k), o: Math.max(.2, k) } : { c: '#aeb8c3', o: .2 }; }, lines: .8, floor: false, cam: { at: J(L), az: -40, el: 20, h: J(H), lens: 12, shift: [370, 10] } });
    const T = [['Une seule tige M6 porte tout', 'Seul le câble de sécurité la double', say(c, 0, .35)], ['Écrou de la molette : colle et deux vis', 'S’il glisse, le télescope reste tenu', say(c, 1, .05)], [`Métal mince près des cônes : 1,5${NB}mm`, 'Suffisant en service, il cède dans l’accident', say(c, 2, .02)], ['Frottement du PTFE supposé : 0,06 à 0,12', 'Il décide de l’effort en azimut', say(c, 2, .5)]];
    T.forEach((q, i) => ui.group(q[2], () => { const y = 200 + 150 * i; ui.rect(70, y, 650, 128, { sh: 1 }); ui.num(116, y + 64, i + 1, { c: A[i] > .5 ? C.red : C.dim, r: 24 }); ui.text(162, y + 56, q[0], { size: 25.5, w: 'b' }); ui.text(162, y + 94, q[1], { size: 24, fill: C.soft }); }));
    ui.text(70, 850, 'À savoir aussi : pour changer de tige, il faut\nenlever le télescope et la monture', { a: say(c, 2, .7), size: 25, fill: C.soft });
  },

  essais(c, W, ui) {
    const b = c.p(1, 0, 1.6), wob = say(c, 1, .7, 1);
    W.draw({ lat: 48, show: noKit, paint: BODY, floor: 0, cam: { at: c.lerp([0, -10, 55], [160, 0, 60], b), az: c.lerp(-38, 0, b), el: c.lerp(22, 9, b), h: c.lerp(215, 880, b), lens: 9, shift: [330, 30] } });
    const p = (x, dz = 0) => { const q = W.F(0, 14); return [x, q[1], q[2] + dz]; }, a = b * c.on(1, 2); ui.line3(p(-320, 6 * wob), p(600, -11 * wob), { a, c: '#5b6672', w: 13 });
    { const w = W.project(p(600, -11 * wob)), g = W.project(p(-300, 6 * wob)); ui.line(w[0], w[1], w[0], w[1] + 60, { a, c: C.ink, w: 4 }); ui.rect(w[0] - 45, w[1] + 60, 90, 90, { a, fill: C.red, r: 8 }); ui.text(w[0], w[1] + 185, `7,6${NB}kg`, { a, size: 30, w: 'b', fill: C.red, anchor: 'middle' }); ui.circle(g[0], g[1] - 62, 36, { a, fill: '#fff', w: 5 }); ui.line(g[0], g[1] - 62, g[0] + 24 * Math.sin(1.4 * wob), g[1] - 62 - 24 * Math.cos(1.4 * wob), { a, c: C.red, w: 5 }); ui.line(g[0], g[1] - 26, g[0], g[1] - 6, { a, w: 5 }); ui.text(g[0] - 36, g[1] - 118, `0,3 à 0,5${NB}mm`, { a: a * wob, size: 30, w: 'b' }); ui.text(g[0] + 60, g[1] - 54, 'comparateur à 30 cm', { a, size: 24, fill: C.soft }); ui.text(1290, 800, 'Mouvement très grossi', { a: a * wob, size: 24, fill: C.soft, anchor: 'middle' }); const o = W.project(p(0)), y = w[1] - 60; ui.arrow(w[0], y, o[0], y, { a, c: C.ink, w: 3, s: 15, both: 1 }); ui.text((w[0] + o[0]) / 2, y - 14, `60${NB}cm`, { a, size: 28, w: 'b', anchor: 'middle' }); }
    const T = [['Écrou collé de la molette', `2,5${NB}N·m, il ne doit pas glisser`, say(c, 0, .35)], ['Effort sur les deux molettes', `altitude 0,4 à 0,8${NB}N·m, azimut 0,3 à 0,6`, say(c, 0, .75)], ['Charge sur un banc', `7,6${NB}kg à 60${NB}cm, au comparateur`, say(c, 1, .02)], ['Basculement du trépied', 'câble de sécurité en place', say(c, 2, .02)]];
    T.forEach((q, i) => ui.group(q[2], () => { const y = 200 + 145 * i; ui.rect(70, y, 560, 122, { sh: 1 }); ui.num(116, y + 61, i + 1, { c: C.green, r: 24 }); ui.text(162, y + 53, q[0], { size: 28, w: 'b' }); ui.text(162, y + 90, q[1], { size: 23, fill: C.soft }); }));
    ui.text(70, 830, 'S’arrêter au premier essai raté', { a: say(c, 2, .5), size: 28, w: 'b', fill: C.red });
  },

  decision(c, W, ui) {
    W.draw({ lat: 48, show: noKit, paint: REAL, cam: { ...CAM.hero, az: -38 + c.t * 1.5, h: 240, shift: [-540, 30] } });
    [['Accepté, pour un seul exemplaire', 'Essais dans l’ordre, puis nouvelle relecture avec les mesures', C.green], ['Accepté avec réserves', 'Lesquelles : pièce, chiffre, essai de plus', C.orange], ['Refusé', 'Quelle pièce ou quel chiffre vous arrête', C.red]].forEach((q, i) => ui.group(say(c, 0, .2 + .22 * i), () => { const y = 230 + i * 150; ui.rect(880, y, 970, 124, { sh: 1 }); ui.rect(908, y + 38, 48, 48, { fill: '#fff', stroke: q[2], sw: 5, r: 8 }); ui.text(990, y + 54, q[0], { size: 33, w: 'b', fill: q[2] }); ui.text(990, y + 94, q[1], { size: 26, fill: C.soft }); }));
    ui.card(880, 720, 970, 'Avant de fabriquer', ['Une personne qualifiée vérifie les plans', 'Les pièces du commerce sont mesurées', 'Une vis M12 est percée, pour essai'], { a: c.on(1), c: C.blue, size: 29 });
  },

  fin(c, W, ui) {
    ui.text(960, 360, 'Polar Base Light', { size: 72, w: 'b', anchor: 'middle' }); ui.text(960, 425, 'Relecture de conception, 26 décembre 2026', { size: 32, anchor: 'middle', fill: C.soft });
    ui.rect(560, 485, 800, 74, { fill: '#fff', stroke: C.red, sw: 3 }); ui.text(960, 533, 'Calculé, jamais construit ni essayé', { size: 33, w: 'b', fill: C.red, anchor: 'middle' });
    ['Images : modèle 3D de la base, déformées par éléments finis', 'Voix de synthèse : Kyutai TTS 1.6B, voix 5790 du corpus CML-TTS (CC-BY 4.0)', 'Pages, plans et calculs : upgrades/polar-base-light, dans le dépôt HEMY'].forEach((l, i) => ui.text(960, 650 + i * 56, l, { size: 29, anchor: 'middle', fill: C.soft }));
  },
};
