// Chapter 2: architecture
import { C, K, fr, explode, BODY } from '../lib.js';
import { width } from '../ui.js';
const is = (p, ...L) => L.some(z => p.name.startsWith(z)), clamp = x => x < 0 ? 0 : x > 1 ? 1 : x, S_ = (a, b, k) => a + (b - a) * k;
// 0 -> 1, smooth, d seconds long, from the fraction q of sentence i: for a word in the middle of a sentence
const word = (c, i, q, d = .7) => c.ease((c.t - c.at(i) - q * (c.end(i) - c.at(i))) / d);
// colour between grey and the usual colour of the body, in 12 steps
const GREY = '#d6dbe1', hex = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16));
const mix = (a, b, k) => { k = Math.round(clamp(k) * 12) / 12; const A = hex(a), B = hex(b); return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * k).toString(16).padStart(2, '0')).join(''); };

// ---- ensemble: in which rigid body a part comes in. 0 tripod plate, 1 azimuth, 2 tilt plate, 3 yoke, 4 rod, 5 wheel
const west = p => / W\b|-1$/.test(p.name) ? -1 : 1, cone = p => is(p, 'PL-H07', 'PL-H08');
const group = p => is(p, 'PL-B01', 'PL-H01') ? 0 : cone(p) && /pivot/.test(p.name) ? 2 : cone(p) && /yoke/.test(p.name) ? 3 : cone(p) || p.body === 'rod' ? 4 : p.body === 'tilt' ? 2 : p.body === 'wheel' ? 5 : p.body === 'yoke' ? 3 : 1;
// ---- eclate: the offsets of the pages, with a little more room, and the stop nut lower. Screw H02 a little lower too: clear of the rod in the picture. Azimuth screw, cheek hole and rod end stay on one axis
function open(p, k) { const o = explode(p, 1), low = is(p, 'PL-B01', 'PL-H01', 'PL-P15'); if (is(p, 'PL-P03')) o[2] += 14; else if (is(p, 'PL-H02')) o[2] += 13; else if (is(p, 'PL-H11 Washer M6 on')) o[2] += 19; else if (!low) o[2] += is(p, 'PL-H16 Stop') ? 10 : 26; return o.map(v => v * k); }
// ---- chemin: weight of telescope and mount on rod and pivot, N, downward, as calc.py. ra: telescope turned from the top, degrees
function share(ra, lat = 48, m = 10.7, cm = 200, b = 4.49) { const a = lat * K.D, h = ra * K.D, f = K.tilt(lat, 26, 7), T = m + b, gy = f[0] + (m * (100.5 * Math.cos(a) - (78.5 + cm) * Math.sin(a) * Math.cos(h)) + b * (80 * Math.cos(a) - 17.6 * Math.sin(a) * Math.cos(h))) / T, s = K.strut(lat), W = T * 9.81, rod = -W * (gy - 27) / s.arm * Math.cos(s.lean * K.D); return { W, rod, pivot: W - rod }; }
// which parts the force crosses, and in which order: 1 flange screws, 2 tilt plate, 3 pivot, 4 bar, 5 rod, 6 yoke, 7 cheeks, 8 azimuth plate, 9 tripod plate. 0: not on the path
const stage = p => is(p, 'PL-H05') ? 1 : is(p, 'PL-B04') ? 2 : cone(p) ? (/pivot/.test(p.name) ? 3 : /yoke/.test(p.name) ? 6 : 4) : is(p, 'PL-B06', 'PL-H10 Nut M6 under') ? 4 : is(p, 'PL-H14') ? 5 : is(p, 'PL-B05', 'PL-H15 Needle bearing AXK', 'PL-H11 Washer M6 altitude', 'PL-H10 Nut M6 altitude 1') ? 6 : is(p, 'PL-B03', 'PL-H06') ? 7 : is(p, 'PL-B02', 'PL-H13 PTFE cloth') ? 8 : is(p, 'PL-B01') ? 9 : 0;

export default {
  // the five bodies come in one after the other, each with its movement
  ensemble(c, W, ui) {
    const w = (q, d) => word(c, 3, q, d), k = [c.p(0, -.4, .8), c.p(1, 0, 1.3), c.p(2, 0, 1.3), w(0, 1.3), w(.3, 1.3), w(.72, .6)], t3 = c.at(3) + .73 * (c.end(3) - c.at(3));
    const turn = (i, t0, t1) => c.ease((c.t - t0) / (t1 - t0)), az = 6 * Math.sin(2 * Math.PI * turn(1, c.at(1) + 1.5, c.end(1))), lat = 48 + 14 * Math.sin(2 * Math.PI * turn(2, c.at(2) + 1.5, c.end(2))) - 4 * turn(3, t3, c.T - .4);
    const kin = p => k[group(p) === 5 ? 3 : group(p)], from = p => { const q = 1 - kin(p); return !q ? null : cone(p) ? [west(p) * 45 * q, 0, 0] : [[0, 0, 0], [0, 0, 60 * q], [0, 0, 60 * q], [0, -70 * q, 0], [0, 16 * q, 45 * q], [0, -70 * q, 0]][group(p)]; };
    W.draw({ lat, az, rod: 104, floor: 0, show: p => !p.kit && kin(p) > .02, off: from, paint: p => ({ c: group(p) === 5 ? mix(GREY, BODY(p), k[5]) : BODY(p), o: clamp(kin(p) * 2.2) }), cam: { at: [0, -8, 52], az: 38, el: 22, h: 205, lens: 12, shift: [60, 50] } });
    const A = K.strut(lat).A, tag = (n, p, x, y, s, sub, col, a) => { a = clamp(a * 2.5 - 1.5); ui.tag(p, x, y, s, { a, c: col, sub, size: 30 }); if (n) ui.num(x - Math.max(width(s, 30, 'd'), width(sub, 24)) / 2 - 26, y - 42, n, { a, c: col, r: 21 }); };
    const arc = (o, u, v, r, a0, a1, q) => { ui.arc3(o, u, v, r, a0, a1, { ...q, col: '#fff', w: 13 }); ui.arc3(o, u, v, r, a0, a1, { ...q, w: 7 }); };
    // azimuth: vertical axis and arrow. Altitude: arrow over the range, round the pivot
    const a1 = c.on(1, 1, 1.2), a2 = c.on(2, 2, 1.2); ui.line3([0, 0, 18], [0, 0, 128], { a: a1, c: C.az, w: 4, dash: '16 8 3 8' }); arc([0, 0, 112], [1, 0, 0], [0, 1, 0], 34, -150, -30, { a: a1, col: C.az, both: 1 });
    arc([40, 27, 48], [0, -1, 0], [0, 0, 1], 97, 25, 70, { a: a2, col: C.tilt, both: 1 });
    tag(1, [44, 24, 4], 1600, 960, 'Plaque de trépied', 'ne bouge pas', C.fix, k[0]);
    tag(2, W.bodyPoint('az', [47.5, 5, 40]), 1610, 700, 'Plateau d’azimut et joues', 'tournent de 6° de chaque côté', C.az, k[1]);
    tag(3, W.T(48, 7, 20), 1500, 300, 'Plateau basculant', `s’incline de 20 à 65° (ici ${fr(lat)}°)`, C.tilt, k[2]);
    tag(0, W.bodyPoint('az', [-62, -51, 20]), 290, 940, 'Vis d’azimut', 'voir chapitre 3', C.dim, k[1]);
    tag(4, W.S(0, 30, -30), 290, 470, 'Étrier', 'pivote entre les joues', C.yoke, k[3]);
    tag(0, [4, A[0], A[1] + 5], 900, 204, 'Barre', 'tient la tige', C.rod, w(.52, .5)); tag(5, W.S(0, 35), 420, 290, 'Tige filetée M6', 'monte ou descend', C.rod, k[4]);
    tag(0, W.S(-22, 11, -8), 290, 640, 'Molette', 'commande la tige', C.wheel, k[5]);
    const m = k[5] * clamp((c.T - .4 - c.t) / .5 + 1); arc(W.S(0, 11, 0), [1, 0, 0], [0, 1, 0], 36, -55, -125, { a: m, col: C.wheel }); ui.arrow3([24, A[0], A[1] + 6], [24, A[0] + 6, A[1] + 26], { a: m, c: C.rod, w: 8 });
  },
  // exploded view that opens, then the base closes again as a ghost: only the six printed parts stay lit, at their place
  eclate(c, W, ui) {
    const g = c.p(1, 0, 1), z = c.p(0, 0, 2.2), q = c.p(1, .2, 2.4), k = z * (1 - q);
    W.draw({ lat: 48, floor: false, show: p => !p.kit, off: p => open(p, k), paint: p => is(p, 'PL-P') ? (is(p, 'PL-P03') ? mix(BODY(p), '#4d5b6b', g) : BODY(p)) : { c: BODY(p), o: S_(1, .13, g) }, cam: { at: [0, -5, S_(S_(50, 118, z), 50, q)], az: S_(-56, -42, q), el: S_(20, 26, q), h: S_(S_(220, 365, z), 200, q), lens: 10, shift: [S_(0, 160, q), S_(70, 20, q)] } });
    const at = (id, L) => { const e = W.parts.find(p => p.name.startsWith(id)).grp.matrixWorld.elements; return [0, 1, 2].map(i => e[i] * L[0] + e[4 + i] * L[1] + e[8 + i] * L[2] + e[12 + i]); }, tag = (p, x, y, s, col, a, sub) => ui.tag(p, x, y, s, { a, c: col, sub, size: sub ? 30 : 25 });
    // the two axes of the azimuth drive: screw, cheek hole and rod end on one line; screw H02, ball and tapped hole on the other
    const e = W.center('PL-H09'), kn = W.center('PL-P02'), top = W.center('PL-H02'), ball = [11.2, e[1], e[2]], ax = c.p(0, 1.6, .6) * (1 - c.p(1, -.2, .4)); ui.line3([kn[0] - 16, kn[1], kn[2]], [ball[0] + 16, ball[1], ball[2]], { a: ax, c: C.red, w: 2.5, dash: '16 6 3 6' }); ui.line3([ball[0], ball[1], top[2] + 16], [ball[0], ball[1], 4], { a: ax, c: C.red, w: 2.5, dash: '16 6 3 6' });
    const o = 1 - c.p(1, -.2, .5), n = (i, x) => word(c, 0, x + .015 * i, .5) * o, m = i => c.p(0, 1.9 + .12 * i, .5) * o, M = C.ink, I = C.blue, G = C.gold;
    if (o > 0) {
      ui.card(70, 190, 420, '7 pièces usinées', ['Aluminium 6061'], { a: word(c, 0, .02) * o }); ui.card(70, 340, 420, '6 pièces imprimées', ['PETG ou ASA'], { a: word(c, 0, .22) * o, c: I });
      ui.card(70, 490, 420, 'Dans le commerce', ['Visserie', 'Rondelles Belleville : 24', 'Butées à aiguilles : 3', 'Embout à rotule : 1'], { a: word(c, 0, .4) * o, c: G, al: [.55, .63, .74, .87].map(x => word(c, 0, x)) });
      tag(at('PL-B01', [2, -36, 4]), 900, 1040, 'Plaque de trépied', M, m(0)); tag(at('PL-B02', [2, -26, 12]), 1310, 900, 'Plateau d’azimut', M, m(1)); tag(W.center('PL-B03 Cheek west'), 600, 556, 'Joue (2 fois)', M, m(2)); tag(W.center('PL-B04'), 675, 262, 'Plateau basculant', M, m(3)); tag(at('PL-B05', [25, -10, -2]), 1560, 850, 'Étrier', M, m(4)); tag(W.center('PL-B06'), 1250, 215, 'Barre', M, m(5));
      tag(at('PL-P01', [0, -20, 14]), 1740, 560, 'Molette', I, n(0, .22)); tag(at('PL-P02', [-67, 0, 9]), 545, 860, 'Bouton', I, n(1, .22)); tag(at('PL-P03', [-14, -9.5, 11.5]), 640, 1000, 'Bague de centrage', I, n(2, .22)); tag(W.center('PL-P15'), 1330, 1005, 'Bague de rotule', I, n(5, .22)); tag(W.center('PL-P04'), 1740, 455, 'Clip', I, n(3, .22)); tag(W.center('PL-P05'), 1300, 335, 'Entretoise', I, n(4, .22));
      tag(W.center('PL-H05 Flange screw M5 x 16 no 6'), 640, 480, 'Visserie', G, n(0, .55)); tag(W.center('PL-H12 Disc springs 12.5 altitude'), 1640, 345, 'Rondelles Belleville', G, n(0, .63)); tag(W.center('PL-H15 Needle bearing AXK0619'), 1720, 700, 'Butée à aiguilles', G, n(0, .74)); tag(W.center('PL-H09'), 1320, 775, 'Embout à rotule', G, n(0, .87));
    }
    const u = x => word(c, 1, x, .5); ui.card(70, 190, 470, 'Aucune ne porte le télescope', ['Si l’une casse, on perd un réglage ou une butée. La monture reste portée.'], { a: word(c, 1, .1), c: C.green });
    tag(at('PL-P01', [0, -23, 9]), 1690, 730, 'Molette', I, u(.29), 'tourne les deux écrous M6'); tag(at('PL-P02', [-67, 0, 9]), 700, 1000, 'Bouton', I, u(.35), 'tourne la vis d’azimut'); tag(at('PL-P03', [-16, -4, 16]), 606, 640, 'Bague de centrage', I, u(.67), 'centre le plateau, reçoit\nla poussée de la vis d’azimut'); tag(W.center('PL-P15'), 1330, 960, 'Bague de rotule', I, u(.5), 'empêche l’embout de rouler'); tag(at('PL-P04', [16, 0, 19]), 1690, 530, 'Clip', I, u(.4), 'bloque l’écrou du haut'); tag(W.center('PL-P05'), 1660, 330, 'Entretoise', I, u(.44), 'butée en haut de la plage');
  },
  // the weight goes down through the base: section through the rod, then through the east cheek, then the two places to remember
  chemin(c, W, ui) {
    const F = share(55), t = (i, q, d) => word(c, i, q, d), L = [0, t(0, .4), t(0, .66), t(1, .45), t(1, .66), t(1, .76), t(1, .86), t(2, .2), t(2, .5), t(2, .72)], sl = c.p(2, 0, 1.6), e = c.p(3, .3, 2.2), out = c.p(3, 0, .9), gh = c.p(3, .7, 1.1), d = sl * 41.5 + out * 14, keep = p => is(p, 'PL-H14', 'PL-H06');
    W.draw({ lat: 48, floor: false, show: p => !p.kit, cut: { n: [1, 0, 0], d }, paint: p => ({ c: mix(GREY, BODY(p), L[stage(p)] || 0), o: keep(p) ? 1 : S_(1, .14, gh) }), cam: { at: [0, -10, S_(45, 48, e)], az: S_(90, 68, e), el: S_(0, 17, e), h: S_(168, 172, e), lens: S_(2, 8, e), shift: [290, S_(45, 60, e)] } });
    const P = [0, 27, 48], B = W.S(0, 0), A = W.T(80, 0), px = p => W.project(p), old = 1 - out;
    // flange of the mount, cut off by a break line
    const f = [[-31, 0], [31, 0], [31, 21], [16, 25], [0, 21], [-16, 17], [-31, 21]].map(q => px(W.F(q[0], q[1]))), af = c.on(0) * old; ui.poly(f, { a: af, c: C.soft, w: 2.5, fill: '#c3cad2', close: 1 });
    // path of the force: a red line that grows. k: how much of it
    const flow = (pts, k, a = 1) => { if (k <= .01 || a <= .01) return; const Q = pts.map(px), l = Q.slice(1).map((q, i) => Math.hypot(q[0] - Q[i][0], q[1] - Q[i][1])), R = [Q[0]]; let s = k * l.reduce((x, y) => x + y, 0); for (let i = 0; i < l.length && s > 0; i++) { const m = Math.min(1, s / l[i]); R.push([0, 1].map(j => S_(Q[i][j], Q[i + 1][j], m))); s -= l[i]; } const [x, y] = R.at(-2), [u, v] = R.at(-1), an = Math.atan2(v - y, u - x); ui.poly(R, { a, c: '#fff', w: 14 }); ui.head(u + 8 * Math.cos(an), v + 8 * Math.sin(an), an, '#fff', 38, a); R[R.length - 1] = [u - 10 * Math.cos(an), v - 10 * Math.sin(an)]; ui.poly(R, { a, c: C.red, w: 8 }); ui.head(u, v, an, C.red, 28, a); };
    const S0 = W.T(26, 0), ax = old * S_(1, .35, sl);
    flow([[0, S0[1], 106], S0], t(0, .15, 1.6), old); flow([S0, W.T(3, 0)], t(1, .37, 1), ax); flow([S0, W.T(77, 0)], t(1, .59, .8), ax); flow([A, W.S(0, 2)], t(1, .72, 1.4), ax);
    const x = 41.5; flow([[x, 27, 48], [x, 29, 32], [x, 29, 19]], t(2, .22, .9), old); flow([[x, -55, 38], [x, -22, 24], [x, -22, 19]], t(2, .22, .9), old); for (const y of [29, -22]) flow([[x, y, 19], [x, y, -12]], t(2, .52, 1.8), old);
    // force that goes out to the two cheeks
    const po = (p, a) => { const q = px(p); ui.circle(q[0], q[1], 17, { a, c: C.red, w: 5, fill: '#fff' }); ui.circle(q[0], q[1], 5, { a, c: C.red, w: 2, fill: C.red }); }; po(P, t(1, .47, .5) * old); po(B, t(1, .92, .5) * old);
    const [g0, g1] = [px([0, -62, 0]), px([0, 62, 0])]; ui.ground(g0[0], g0[1] + 2, g1[0] - g0[0], { a: t(2, .85) * old });
    // the same path as a list of boxes
    const dim = S_(1, .3, e), box = (x, y, w, s, col, a, hot = 0) => { a *= hot ? 1 : dim; ui.rect(x, y, w, 58, { a, fill: '#fff', stroke: hot ? mix(col, C.red, e) : col, sw: hot ? S_(3, 6, e) : 3, r: 10 }); ui.rect(x, y, 12, 58, { a, fill: col, r: 5 }); ui.text(x + w / 2 + 6, y + 38, s, { a, size: 26, w: 'd', anchor: 'middle' }); }, ar = (x, y0, y1, a, s, dx = 14, x1 = x) => { a *= dim; ui.arrow(x, y0, x1, y1, { a, c: C.red, w: 5 }); if (s) ui.text((x + x1) / 2 + dx, (y0 + y1) / 2 + 9, s, { a, size: 26, w: 'b', fill: C.red, anchor: dx < 0 ? 'end' : 'start' }); };
    const X = 70, w = 540, h = 250, m = X + w / 2, l = X + h / 2, r = X + w - h / 2, no = v => `${fr(v)} N`;
    box(X, 170, w, 'Monture et télescope', C.soft, c.on(0)); ar(m, 230, 270, t(0, .4), no(F.W)); box(X, 272, w, 'Six vis M5, plateau basculant', C.tilt, t(0, .45));
    ar(m - 60, 332, 392, t(1, .6), no(F.rod), -34, l + 40); ar(m + 60, 332, 392, t(1, .38), no(F.pivot), 30, r - 40); box(X + w - h, 394, h, 'Pointes du pivot', C.tilt, L[3]); box(X, 394, h, 'Barre', C.rod, L[4]); ar(l, 454, 490, L[5]); box(X, 492, h, 'Tige M6', C.rod, L[5], 1); ar(l, 552, 588, L[6]); box(X, 590, h, 'Étrier', C.yoke, L[6]);
    ar(l, 650, 690, L[7]); ar(r, 454, 690, L[7]); box(X, 692, w, 'Joues', C.az, L[7], 1); ar(m, 752, 788, L[8], ''); box(X, 790, w, 'Plateau d’azimut', C.az, L[8]); ar(m, 850, 886, L[9]); box(X, 888, w, 'Plaque de trépied', C.fix, L[9]); ar(m, 948, 984, t(2, .88)); box(X, 986, w, 'Trépied', C.soft, t(2, .88));
    ui.tag(px(P).slice(0, 2), 1735, 660, 'vers les deux joues', { a: t(1, .47, .5) * c.on(1, 1), c: C.red, size: 24 });
    ui.tag(px(W.F(-14, 14)).slice(0, 2), 1720, 330, 'Bride de la monture', { a: c.on(0, 1), c: C.soft });
    // the two places to remember
    const a3 = t(3, .22), a4 = t(3, .66); for (const x of [-47.5, 35.5]) ui.poly([[x, -29, 18.1], [x + 12, -29, 18.1], [x + 12, 35, 18.1], [x, 35, 18.1]].map(px), { a: a4, c: C.red, w: 5, fill: C.red, fo: .3, close: 1 });
    ui.tag(W.S(0, 48), 800, 330, 'Tige M6', { a: a3, c: C.rod, size: 30, sub: 'seule à tenir l’altitude' }); ui.tag([47.5, 0, 18.1], 1650, 1000, 'Pied des joues', { a: a4, c: C.red, size: 30, sub: 'tout le poids y passe' });
    ui.text(680, 1010, `Exemple à 48°, sans vent, télescope tourné de 55° depuis le haut : forces verticales.\nLe partage change quand il tourne : sur le côté, la tige est même tirée.`, { a: c.on(1, 2, .6), size: 24, fill: C.soft });
  },
};
