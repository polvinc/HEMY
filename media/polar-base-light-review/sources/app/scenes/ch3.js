// Chapter 3: kinematics
import { C, K, fr, BODY } from '../lib.js';
const joints = lat => { const a = lat * K.D; return { P: [0, 27, 48], B: [0, -55, 38], A: [0, 27 - 80 * Math.sin(a), 48 + 80 * Math.cos(a)] }; };
// ---- helpers
const PAPER = '#f1f4f7', deg = r => r / K.D, hyp = (p, q) => Math.hypot(q[0] - p[0], q[1] - p[1]);
const seg = (c, i, a, b) => c.ease((c.u(i) - a) / (b - a));                                        // 0 -> 1 between two fractions of sentence i
const veil = (ui, a) => ui.rect(0, 0, 1920, 1080, { a, fill: PAPER, r: 0 });                       // makes the 3D picture pale
const mid = (p, q, k = .5) => [p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k];
// text along the line p-q, off pixels to its left (seen from p to q)
function along(ui, p, q, off, s, o = {}) { const g = Math.atan2(q[1] - p[1], q[0] - p[0]), m = mid(p, q), r = Math.cos(g) < -1e-6 ? g + Math.PI : g; ui.group(o.a ?? 1, () => ui.text(0, (o.size || 26) * .35, s, { anchor: 'middle', w: 'b', halo: 8, ...o, a: 1 }), `translate(${m[0] + off * Math.sin(g)} ${m[1] - off * Math.cos(g)}) rotate(${deg(r)})`); }
// dimension: line parallel to p-q at off pixels, two arrows, text beyond it
function dim(ui, p, q, off, s, { a = 1, c = C.ink, size = 26, gap = 29 } = {}) { const g = Math.atan2(q[1] - p[1], q[0] - p[0]), n = [Math.sin(g), -Math.cos(g)], f = (z, k) => [z[0] + n[0] * k, z[1] + n[1] * k], e = Math.sign(off), P1 = f(p, off), Q1 = f(q, off); for (const [z, Z] of [[p, P1], [q, Q1]]) { const z0 = f(z, e * 22), z1 = [Z[0] + n[0] * e * 8, Z[1] + n[1] * e * 8]; ui.line(...z0, ...z1, { a: a * .7, c, w: 1.8 }); } ui.arrow(...P1, ...Q1, { a, c, w: 2.6, s: 15, both: 1 }); if (s) along(ui, P1, Q1, e * gap, s, { a, fill: c, size }); }
const pivot = (ui, q, c, a, n, dx, dy) => { ui.circle(q[0], q[1], 15, { a, c, w: 6, fill: '#fff' }); if (n) ui.text(q[0] + dx, q[1] + dy, n, { a, size: 36, w: 'h', fill: c, anchor: 'middle', halo: 9 }); };
// screw joint of a mechanism drawing: a box on the rod with a wave in it. q middle, g angle of the rod
const helix = (ui, q, g, c, a) => ui.group(a, () => { ui.rect(-34, -25, 68, 50, { fill: '#fff', stroke: c, sw: 6, r: 4 }); ui.path('M-26 0 C-19 -22 -12 -22 -6 0 S8 22 14 0 S22 -14 27 0', { c: C.rod, w: 5 }); }, `translate(${q[0]} ${q[1]}) rotate(${deg(g)})`);
const mix = (c, k, to = PAPER) => { const h = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)), a = h(c), b = h(to), q = Math.round(k * 10) / 10; return '#' + a.map((v, i) => Math.round(v + (b[i] - v) * q).toString(16).padStart(2, '0')).join(''); };
const altitudeOnly = p => !p.kit && !/^PL-(H09|H02|H05|H11 Washers? M6 (rod end|on)|H15 Needle bearing az|H18|P02|H12 Disc springs 12.5 az|H16 Lock)/.test(p.name);
const rodPart = p => p.body === 'rod' && !/^PL-(B06|H10)/.test(p.name);

// ---- azimuth screw in the cheek, seen from above, in the frame of the cheek. X, Y: pixels of the middle of the hole, S pixels for 1 mm, D from the hole to the
// ball, e lean as drawn (radians, + = rod end to the north). Sizes of params.py. x along the hole (east), y to the north
function screwInCheek(ui, X, Y, S, D, e, a, press) {
  const R = (x0, x1, y0, y1, fill, o = {}) => ui.rect(X + x0 * S, Y - y1 * S, (x1 - x0) * S, (y1 - y0) * S, { r: 0, stroke: C.ink, sw: 2.2, fill, ...o }), sh = -5 * Math.sin(Math.abs(e)), tip = 30 - sh;
  const both = (x0, x1, y0, y1, fill, o) => { R(x0, x1, y0, y1, fill, o); R(x0, x1, -y1, -y0, fill, o); };
  ui.group(a, () => {
    ui.raw(`<defs>${[['hA', '#a9cdb0', '#3f7a4d', 45], ['hR', '#dd9296', '#8f2d34', -45]].map(([i, f, l, g]) => `<pattern id='${i}' width='13' height='13' patternUnits='userSpaceOnUse' patternTransform='rotate(${g})'><rect width='13' height='13' fill='${f}'/><line x1='0' y1='0' x2='0' y2='13' stroke='${l}' stroke-width='2.4'/></pattern>`).join('')}</defs>`);
    // foot of the west cheek, with its plain hole of 7
    R(-6, 6, 3.5, 8.1, 'url(#hA)', { sw: 3 }); R(-6, 6, -9.8, -3.5, 'url(#hA)', { sw: 3 });
    R(-6, 6, -3.5, 3.5, '#ffffff', { stroke: 'none', a: .85 }); for (const s of [1, -1]) ui.line(X - 6 * S, Y - s * 3.5 * S, X + 6 * S, Y - s * 3.5 * S, { w: 3 });
    // needle bearings, flat on the cheek: washer, needles, washer. The loaded edge turns red
    for (const s of [-1, 1]) { const q = s < 0 ? [-10, -9, -7, -6] : [6, 7, 9, 10]; both(q[0], q[1], 3.1, 9.5, '#dfe3e8'); both(q[2], q[3], 3.1, 9.5, '#dfe3e8'); for (const t of [1, -1]) { const hot = press && s === t ? press : 0; R(q[1], q[2], t > 0 ? 3.7 : -8.9, t > 0 ? 8.9 : -3.7, '#e3c77c'); if (hot) R(q[1], q[2], t > 0 ? 3.7 : -8.9, t > 0 ? 8.9 : -3.7, C.red, { a: hot }); } }
    // everything that leans: knob, screw, lock nut, rod end
    const tf = `rotate(${-deg(e)} ${X} ${Y})`;
    ui.group(1, () => {
      const up = [], lo = [];
      R(D - 30, D - 9, -5, 5, 'url(#hR)', { sw: 3 }); R(D - 30, D - 25, -6.5, 6.5, 'url(#hR)', { sw: 3 }); ui.circle(X + D * S, Y, 10 * S, { fill: 'url(#hR)', w: 3 }); R(D - 25.4, D - 24.6, -4.9, 4.9, 'url(#hR)', { stroke: 'none' }); R(D - 11, D - 8, -4.9, 4.9, 'url(#hR)', { stroke: 'none' });
      ui.circle(X + D * S, Y, 6.2 * S, { fill: '#cfd5dc', w: 3 }); ui.circle(X + D * S, Y, 3 * S, { fill: C.soft, w: 3 });
      R(Math.min(D - 18, tip), D - 18, -2.7, 2.7, '#ffffff', { sw: 2.4 });
      // screw M6, pitch 1 mm: outline with its thread, from the head to the tip
      for (let x = -10 + sh; x < tip - .01; x++) { up.push([X + x * S, Y - 2.5 * S], [X + (x + .5) * S, Y - 3 * S]); lo.push([X + x * S, Y + 3 * S], [X + (x + .5) * S, Y + 2.5 * S]); }
      up.push([X + tip * S, Y - 2.5 * S]); lo.push([X + tip * S, Y + 2.5 * S]); ui.poly([...up, ...lo.reverse()], { fill: '#6f97dd', w: 2.4, close: 1 }); for (let i = 1; i < up.length - 1; i += 2) ui.line(...up[i], up[i][0] - .5 * S, Y + 3 * S, { w: 1.1, a: .55, c: '#17305f' });
      // disc springs: pressed more on one side. Drawn between the flat washer (vertical in the frame of the cheek) and the nut
      const nx = 11.67 + sh;
      for (const t of [1, -1]) { const y0 = t * 3.2, y1 = t * 6.25, a0 = 10 + y0 * Math.tan(e), a1 = 10 + y1 * Math.tan(e), m = v => (v + nx) / 2; ui.poly([[X + a0 * S, Y - y0 * S], [X + a1 * S, Y - y1 * S], [X + nx * S, Y - y1 * S], [X + nx * S, Y - y0 * S]], { fill: '#e8a868', w: 2, close: 1 }); ui.line(X + m(a0) * S, Y - y0 * S, X + m(a1) * S, Y - y1 * S, { w: 2.4, c: '#7a3d08' }); }
      R(nx, nx + 6, -5, 5, '#9aa3ad', { sw: 3 }); ui.line(X + nx * S, Y - 1.6 * S, X + (nx + 6) * S, Y - 1.6 * S, { w: 1.6 }); ui.line(X + nx * S, Y + 1.6 * S, X + (nx + 6) * S, Y + 1.6 * S, { w: 1.6 });
      R(-26.3 + sh, -12.5 + sh, -15, 15, '#7f9fdc', { sw: 3, r: 5 }); for (let y = -14; y <= 14; y += 2) ui.line(X + (-26 + sh) * S, Y + y * S, X + (-12.8 + sh) * S, Y + y * S, { w: 1.2, a: .45, c: '#17305f' }); R(-12.5 + sh, -10.3 + sh, -12, 12, '#7f9fdc', { sw: 3 }); R(-14 + sh, -10 + sh, -5, 5, '#6f97dd', { sw: 3 });
    }, tf);
  });
}
// middle line of a dash-dot axis
const axis = (ui, p, q, c, a = 1, w = 2.4) => ui.line(...p, ...q, { a, c, w, dash: '26 8 3 8' });

export default {
  schema(c, W, ui) {
    // 0: the triangle over the pale section, its third side changes. 1: one movement in the plane, then the wheel stops. 2: the camera turns, the three pairs of points and the squareness
    const s0 = c.u(0), s1 = c.u(1), k0 = c.ease((s0 - .66) / .34), k1 = c.ease(s1 / .62), lat = 48 - (c.t < c.at(1) ? 8 * Math.sin(Math.PI * k0) ** 2 : c.t < c.at(2) ? 5 * Math.sin(Math.PI * k1) ** 2 : 0), st = K.strut(lat), { P, B, A } = joints(lat);
    const v = c.p(2, 0, 3.2), pale = p => { const n = p.name; return v < .02 ? BODY(p) : /^PL-H0[78]/.test(n) ? '#5f6b78' : /^PL-(B0[56]|H14)/.test(n) ? mix(BODY(p), .35 * v) : mix(BODY(p), .72 * v); };
    W.draw({ lat, floor: false, show: altitudeOnly, paint: pale, lines: 1 - .45 * v, cut: { n: [1, 0, 0], d: 62 * v }, cam: { at: c.lerp([0, -14, 60], [0, -12, 62], v), az: c.lerp(90, 47, v), el: c.lerp(0, 24, v), h: c.lerp(160, 178, v), lens: c.lerp(5, 9, v), shift: c.lerp([330, 24], [334, 20], v) } });
    veil(ui, .66 * c.p(0, .1, 1.2) * (1 - v));
    const f = 1 - c.p(2, 0, .8), q = z => W.project(z).slice(0, 2), p = q(P), b = q(B), a = q(A), n = q(W.S(0, 17, 0)), g = Math.atan2(a[1] - b[1], a[0] - b[0]);
    const fix = seg(c, 0, .25, .32) * f, aPB = seg(c, 0, .31, .38) * f, aPA = seg(c, 0, .44, .52) * f, aBA = seg(c, 0, .6, .68) * f, s = c.on(1) * f;      // fix: the two fixed sides, then each length on its word
    // frame (cheeks, hatched), tilt plate, rod
    const gb = deg(Math.atan2(p[1] - b[1], p[0] - b[0])); ui.ground(b[0], b[1] + 5, hyp(b, p), { a: fix, c: C.az, ang: gb }); ui.line(...b, ...p, { a: fix, c: C.az, w: 10 }); ui.line(...p, ...a, { a: fix, c: C.tilt, w: 10 }); ui.line(...b, ...a, { a: aBA, c: C.rod, w: 10 });
    dim(ui, b, p, -56, '82,6 mm, fixe', { a: aPB, c: C.az }); dim(ui, a, p, 74, '80 mm, fixe', { a: aPA, c: C.tilt }); dim(ui, b, a, 92, `${fr(st.L, 1)} mm`, { a: aBA, c: C.rod });
    if (s) { ui.line(...b, ...mid(b, n, .75), { a: s, c: C.yoke, w: 12 }); helix(ui, n, g, C.yoke, s); }
    pivot(ui, b, C.yoke, fix, 'B', -44, 26); pivot(ui, p, C.tilt, fix, 'P', 46, 14); pivot(ui, a, C.rod, fix, 'A', 8, -32);
    // the wheel turns, then stops
    const turn = s * c.ease(Math.min(1, s1 * 12)) * (1 - seg(c, 1, .6, .66)), stop = s * seg(c, 1, .66, .74), ring = []; for (let i = 20; i <= 160; i += 5) ring.push([152 * Math.cos(i * K.D), 50 * Math.sin(i * K.D)]);
    if (s) { ui.group(turn, () => { ui.poly(ring, { c: C.wheel, w: 8 }); ui.head(157, 4, -.75, C.wheel, 28); ui.head(-157, 4, Math.PI + .75, C.wheel, 28); }, `translate(${n[0]} ${n[1]}) rotate(${deg(g) + 90})`); ui.tag(W.S(-22, 9, 0), 760, 716, 'Le seul mouvement :\nla molette', { a: turn * seg(c, 1, .22, .3), c: C.wheel }); ui.tag(W.S(-22, 9, 0), 760, 716, 'Molette arrêtée :\ntout est figé', { a: stop, c: C.red }); }
    ui.card(70, 190, 500, 'Un triangle', ['{az:**P–B**}  joues : **82,6 mm**, fixe', '{tilt:**P–A**}  plateau basculant : **80 mm**, fixe', `{rod:**B–A**}  tige : **${fr(st.L, 1)} mm**, variable`], { a: c.on(0, 1), c: C.blue, al: [seg(c, 0, .31, .38), seg(c, 0, .44, .52), seg(c, 0, .6, .68)] });
    ui.card(70, 470, 500, 'Dans le plan', ['4 pièces : joues, plateau, tige, étrier', '3 pivots et 1 vis', '3 × (4 − 1) − 2 × 4 = **1** mouvement', 'Molette arrêtée : **0**, triangle figé'], { a: c.on(1, 1), c: C.wheel, al: [1, seg(c, 1, .04, .12), seg(c, 1, .2, .3), stop] });
    // in space
    const sp = c.on(2, 99, 2.2), done = seg(c, 2, .3, .5), four = seg(c, 2, .52, .6); if (c.t < c.at(2)) return;
    [[P, 32.4, 52.4, 'P'], [B, 32.1, 52.1, 'B'], [A, 10.4, 30.4, 'A']].forEach(([z, i, o, m], k) => { const at = x => [x, z[1], z[2]], col = mix(C.red, done, C.green); axis(ui, q(at(-o - 14)), q(at(o + 14)), C.ink, sp * .8); for (const e of [-1, 1]) { ui.dot3(at(e * i), { a: sp, c: col, r: 7 }); ui.arrow3(at(e * (o + 24 - 4 * done)), at(e * (o + 5 - 4 * done)), { a: sp, c: col, w: 7 }); } const e = q(at(o + 33)); ui.num(e[0], e[1], k + 1, { a: sp, c: col, r: 21 }); ui.text(e[0], e[1] + 58, m, { a: sp, size: 32, w: 'h', fill: C.ink, anchor: 'middle', halo: 8 }); });
    const m4 = q(W.S(0, 35, 0)); ui.num(m4[0] - 84, m4[1] - 30, 4, { a: sp, c: mix(C.red, four, C.green), r: 21 }); ui.line(m4[0] - 62, m4[1] - 22, m4[0] - 10, m4[1] - 2, { a: sp, c: mix(C.red, four, C.green), w: 2.6 });
    ui.card(70, 190, 560, 'Dans l’espace : hyperstatisme 4', ['**1, 2, 3** : l’écart entre les deux pointes, à P, B et A. {green:**Réglé au montage**}', '**4** : l’équerrage de la tige dans l’étrier. {green:**Absorbé par le jeu**}'], { a: c.on(2, 99, .3), c: C.blue, al: [seg(c, 2, .22, .3), four] });
    // the hole of 7 round the rod of 6, at its true proportions: the rod touches at 1.42 degrees
    const X = 235, Y = 772, S = 6.6, h = c.on(2) * four, tl = 1.42 * Math.sin(2 * Math.PI * c.ease((c.t - c.at(2) - .62 * (c.end(2) - c.at(2))) / (.36 * (c.end(2) - c.at(2)))));
    ui.group(h, () => {
      ui.rect(70, 500, 560, 545, { sh: 1 }); ui.rect(70, 514, 6, 517, { fill: C.yoke, r: 3 }); ui.raw(`<defs><pattern id='hY' width='12' height='12' patternUnits='userSpaceOnUse' patternTransform='rotate(45)'><rect width='12' height='12' fill='#cdbfe6'/><line x1='0' y1='0' x2='0' y2='12' stroke='#5b4391' stroke-width='2.2'/></pattern></defs>`);
      for (const [w0, w1] of [[-20.2, -8.2], [15.2, 20.2]]) for (const e of [-1, 1]) ui.rect(e < 0 ? X - 14 * S : X + 3.5 * S, Y - w1 * S, 10.5 * S, (w1 - w0) * S, { fill: 'url(#hY)', stroke: C.ink, sw: 2.4, r: 0 });
      axis(ui, [X, Y - 34 * S], [X, Y + 34 * S], C.dim); ui.group(1, () => { ui.rect(X - 3 * S, Y - 31 * S, 6 * S, 62 * S, { fill: '#e2b95a', stroke: C.ink, sw: 2.6, r: 2 }); for (let i = -30; i < 31; i++) ui.line(X - 3 * S, Y + i * S, X + 3 * S, Y + (i - .5) * S, { c: '#7a5a10', w: 1, a: .5 }); }, `rotate(${tl} ${X} ${Y})`);
      ui.text(X + 125, Y - 120, 'Étrier : trou de **7 mm**', { size: 26, fill: C.yoke }); ui.text(X + 125, Y - 76, 'Tige : **6 mm**', { size: 26, fill: C.rod }); ui.text(X + 125, Y + 24, 'Elle peut pencher\nde **1,4°** avant\nde toucher l’étrier', { size: 26 }); ui.text(X + 125, Y + 190, 'Proportions exactes', { size: 24, fill: C.soft });
    });
  },
  altitude(c, W, ui) {
    // sentences 0 and 1: up and down over the range of the rod of 104 mm. Sentence 2: from 51 to 48 degrees
    const go = c.u(0, 1), lat = c.t < c.at(2) ? 35.5 + 15.5 * (.5 - .5 * Math.cos(go * Math.PI * 3)) : 51 - 3 * c.p(2, 0, 2.5), st = K.strut(lat), { P, B, A } = joints(lat), up = Math.sin(go * Math.PI * 3) < 0;
    W.draw({ lat, cam: { at: [0, -14, 60], az: 90, el: 0, h: 160, lens: 5, shift: [330, 6] }, cut: { n: [1, 0, 0], d: 0 }, floor: false, show: p => !p.kit });
    ui.tag(P, 1660, 330, 'Pivot', { a: c.on(0), c: C.tilt }); ui.tag(A, 790, 236, 'Barre : la tige y est fixée', { a: c.on(0), c: C.rod }); ui.tag(W.S(-21, 14, 0), 720, 500, 'Molette : elle tourne', { a: c.on(0), c: C.wheel }); ui.tag(B, 740, 860, 'Étrier : il pivote', { a: c.on(1), c: C.yoke });
    if (c.t < c.at(2)) ui.arrow3(W.S(-14, up ? 42 : 60, 0), W.S(-14, up ? 60 : 42, 0), { a: c.on(0, 1) * Math.min(1, Math.abs(Math.sin(go * Math.PI * 3)) * 4), c: C.rod, w: 8 });
    ui.card(70, 190, 470, 'Position', [`Latitude : **${fr(lat, 1)}°**`, `Tige, d’axe en axe : **${fr(st.L, 1)} mm**`, `Tours depuis 48° : **${fr(st.L - K.strut(48).L, 1)}**`, `Inclinaison de l’étrier : **${fr(st.lean, 1)}°**`], { a: c.on(0), c: C.wheel });
    const ln = [20, 65].map(v => K.strut(v).lean); ui.card(70, 500, 470, 'Étrier, sur toute la plage', [`À 20° de latitude : **${fr(ln[0], 1)}°**`, `À 65° de latitude : **${fr(ln[1], 1)}°**`, `Il pivote d’environ **${fr(ln[0] - ln[1])}°**`], { a: c.on(1, 1), c: C.yoke, al: [1, 1, seg(c, 1, .36, .46)] });      // the 20 degrees of the voice are for the three rods together
    ui.card(70, 500, 470, 'À 48°', ['1 tour = 1 mm ≈ **46′**', '46 dents : 1 dent ≈ **1′**', 'Sens horaire, vu de dessus : le côté du pôle **descend**'], { a: c.on(2), c: C.rod, al: [seg(c, 2, .3, .4), seg(c, 2, .6, .68), seg(c, 2, .64, .72)] });
  },
  loi(c, W, ui) {
    // 0: from 20 to 65 degrees while the curve is drawn. 1: back to 20, then 48, with the angle between rod and lever. The rod is drawn as a line: its real length changes with the range
    const s1 = c.t >= c.at(1), lat = !s1 ? 20 + 45 * seg(c, 0, .45, .66) : c.lerp(65, 20, seg(c, 1, .03, .5)) + 28 * seg(c, 1, .6, .95), st = K.strut(lat), { P, B, A } = joints(lat), ang = deg(Math.asin(st.arm / 80));
    W.draw({ lat, rod: 104, floor: false, show: p => altitudeOnly(p) && !rodPart(p), cut: { n: [1, 0, 0], d: 0 }, cam: { at: [0, -10, 60], az: 90, el: 0, h: 192, lens: 5, shift: [480, 10] } }); veil(ui, .62);
    const q = z => W.project(z).slice(0, 2), p = q(P), b = q(B), a = q(A), k = ((p[0] - b[0]) * (a[0] - b[0]) + (p[1] - b[1]) * (a[1] - b[1])) / hyp(a, b) ** 2, foot = mid(b, a, k), d0 = c.on(0, 0), d1 = c.on(1);
    ui.line(...b, ...p, { c: C.az, w: 9 }); ui.line(...p, ...a, { c: C.tilt, w: 9 }); ui.line(...b, ...a, { c: C.rod, w: 9 });
    ui.line(...p, ...foot, { a: d0, c: C.wheel, w: 4, dash: '12 8' }); if (d0 > .01) { const ra = Math.atan2(a[1] - b[1], a[0] - b[0]), u = [18 * Math.cos(ra), 18 * Math.sin(ra)], w = Math.atan2(p[1] - foot[1], p[0] - foot[0]), t = [18 * Math.cos(w), 18 * Math.sin(w)]; ui.poly([[foot[0] + u[0], foot[1] + u[1]], [foot[0] + u[0] + t[0], foot[1] + u[1] + t[1]], [foot[0] + t[0], foot[1] + t[1]]], { a: d0, c: C.wheel, w: 3 }); along(ui, foot, p, -24, `${fr(st.arm, 1)} mm`, { a: d0, fill: C.wheel, size: 28 }); }
    // angle at A between the rod and the lever
    if (d1 > .01) { const t0 = Math.atan2(b[1] - a[1], b[0] - a[0]), t1 = Math.atan2(p[1] - a[1], p[0] - a[0]), r = 88, at = (t, z) => [a[0] + z * Math.cos(t), a[1] + z * Math.sin(t)], L = []; for (let i = 0; i <= 24; i++) L.push(at(t0 + (t1 - t0) * i / 24, r)); ui.poly([a, ...L], { a: d1 * .25, fill: C.blue, c: 'none', w: 0, close: 1 }); ui.poly(L, { a: d1, c: C.blue, w: 5 }); const m = at((t0 + t1) / 2, 142); ui.text(m[0], m[1] + 14, `${fr(ang)}°`, { a: d1, size: 40, w: 'h', fill: C.blue, anchor: 'middle', halo: 10 }); }
    along(ui, a, p, 34, 'Levier : 80 mm', { fill: C.tilt, size: 26 }); along(ui, b, a, 34, 'Tige', { fill: C.rod, size: 26 });
    for (const [z, o] of [[b, C.yoke], [p, C.tilt], [a, C.rod]]) pivot(ui, z, o, 1); ui.text(1440, 1012, `Latitude : **${fr(lat, 1)}°**`, { size: 32, anchor: 'middle' });
    // curve
    const x = 150, y = 245, w = 760, h = 330, ax = ui.axes(x, y, w, h, { X: [18, 67], Y: [40, 56], xt: [20, 30, 40, 50, 60], yt: [40, 44, 48, 52, 56], xl: 'Latitude (degrés)', yl: 'Minutes d’arc par tour de molette', size: 24, a: c.on(0), xf: v => v + '°', yf: v => v + '′' });
    const flat = seg(c, 0, .74, .86); ui.rect(ax.px(43), y, ax.px(53) - ax.px(43), h, { a: flat * .22, fill: C.green, r: 0 }); ui.text(ax.px(48), y + 34, '48 ± 5° :', { a: flat, size: 24, w: 'd', fill: C.green, anchor: 'middle' }); ui.text(ax.px(48), y + 66, '± 2 %', { a: flat, size: 28, w: 'b', fill: C.green, anchor: 'middle' });
    const pt = [], end = s1 ? 65 : lat; for (let z = 20; z < end; z += .75) pt.push([ax.px(z), ax.py(K.perTurn(z))]); pt.push([ax.px(end), ax.py(K.perTurn(end))]); if (pt.length > 1) ui.poly(pt, { c: C.wheel, w: 6 });
    const hit = z => s1 ? 1 : c.ease((lat - z) / 3); ui.text(ax.px(20) + 4, ax.py(54) + 58, '54′', { a: s1 ? 1 : seg(c, 0, .24, .3), size: 30, w: 'b', fill: C.wheel }); ui.text(ax.px(65), ax.py(44) + 46, '44′', { a: s1 ? 1 : c.ease((lat - 62) / 3), size: 30, w: 'b', fill: C.wheel, anchor: 'middle' });
    const near = Math.min(1, Math.abs(lat - 20) / 4, Math.abs(lat - 65) / 4), cy = ax.py(K.perTurn(lat)); ui.circle(ax.px(lat), cy, 11, { a: c.on(0), c: '#fff', w: 3, fill: C.red }); ui.text(ax.px(lat) + 8, cy - 24, `${fr(K.perTurn(lat), 1)}′`, { a: c.on(0) * near * 1, size: 30, w: 'b', fill: C.red, halo: 8 });
    ui.card(70, 740, 840, 'Un tour de molette', ['1 tour = 1 mm de tige', `Distance du pivot à la tige : **${fr(st.arm, 1)} mm**`, `1 mm ÷ ${fr(st.arm, 1)} mm = **${fr(K.perTurn(lat), 1)}′**`], { a: seg(c, 0, .08, .16) * d0, c: C.wheel });
    // scale of the angle: 0 = dead point, 90 = best
    if (d1 > .01) ui.group(d1, () => { ui.rect(70, 705, 860, 335, { sh: 1 }); ui.rect(70, 719, 6, 307, { fill: C.blue, r: 3 }); ui.text(96, 752, 'Angle entre la tige et le levier', { size: 28, w: 'b', fill: C.blue }); const X = v => 140 + v / 90 * 720, y = 880; ui.rect(X(0), y, 720, 30, { fill: '#e3e8ee', r: 6 }); ui.rect(X(0) - 4, y - 8, 9, 46, { fill: C.red, r: 3 }); ui.rect(X(52.7), y, X(77.2) - X(52.7), 30, { fill: C.green, r: 0 }); for (const v of [0, 53, 77, 90]) ui.text(X(v), y + 66, `${v}°`, { size: 26, w: 'd', fill: v === 0 ? C.red : v === 90 ? C.soft : C.green, anchor: 'middle' }); ui.text(X(0) - 14, y + 104, 'Point mort', { size: 24, fill: C.red }); ui.text(X(65), y + 104, 'De 20 à 65° de latitude', { size: 24, fill: C.green, anchor: 'middle' }); ui.poly([[X(ang), y - 4], [X(ang) - 15, y - 30], [X(ang) + 15, y - 30]], { fill: C.blue, c: C.blue, w: 1, close: 1 }); ui.text(X(ang), y - 42, `${fr(ang)}°`, { size: 32, w: 'b', fill: C.blue, anchor: 'middle' }); });
  },
  tiges(c, W, ui) {
    // 0: one rod for the whole range goes through the plane of the tripod. 1: the three ranges, the rod is changed twice. 2: the two stops of the rod of 104 mm
    const S = [[122, 18.82, 39.33, 20, 36, 35], [104, 34.36, 51.47, 36, 50, 19.5], [86, 48.71, 66.05, 50, 65, 0]], t = c.t, a1 = c.at(1), a2 = c.at(2);
    let lat, rod, o = 1; if (t < a1) { lat = 20 + 45 * seg(c, 0, .1, .82); rod = 122; } else if (t < a2) { const x = c.u(1); lat = 65 - 15 * seg(c, 1, .16, .52) - 8 * seg(c, 1, .68, .98); rod = x < .08 ? 122 : x < .6 ? 86 : 104; o = Math.min(1, x < .08 ? 1 - x / .08 : x < .6 ? Math.min((x - .08) / .08, (.6 - x) / .06) : (x - .6) / .06); } else { lat = 42 - 7.64 * seg(c, 2, 0, .24) + 17.11 * seg(c, 2, .32, .5); rod = 104; }
    const long = t < a1 || (t < a2 && rod === 122), st = K.strut(lat), z = c.p(2, 0, 2.2);
    W.draw({ lat, rod, floor: false, show: p => (altitudeOnly(p) || /^PL-H05/.test(p.name)) && !(long && /^PL-(P06|H11 Washer M6 above the stop)/.test(p.name)), paint: p => rodPart(p) && o < .995 ? { c: BODY(p), o } : BODY(p), cut: { n: [1, 0, 0], d: 0 }, cam: { at: [0, -14, c.lerp(52, 60, z)], az: 90, el: 0, h: c.lerp(202, 164, z), lens: 5, shift: c.lerp([410, 18], [400, 42], z) } });
    // plane of the tripod
    const q = z => W.project(z).slice(0, 2), g0 = q([0, -92, 0]), g1 = q([0, 56, 0]), gr = c.on(0) * (1 - z); ui.ground(g0[0], g0[1] + 2, g1[0] - g0[0], { a: gr, c: C.soft }); ui.text(g1[0], g1[1] + 48, 'Dessus du trépied', { a: gr, size: 25, w: 'd', fill: C.soft, anchor: 'end' });
    const tip = W.S(0, st.L + 5.5 - 122, 0); if (long) { const u = c.on(0, 0) * c.ease(-tip[2] / 4), e = q(tip), e0 = q([0, tip[1], 0]); dim(ui, [e[0] - 40, e[1]], [e0[0] - 40, e0[1]], 30, '', { a: u, c: C.red }); ui.text(e[0] - 86, Math.max((e[1] + e0[1]) / 2 + 12, e0[1] + 50), `${fr(-tip[2])} mm trop bas`, { a: u, size: 30, w: 'b', fill: C.red, anchor: 'end', halo: 8 }); }
    { const b = q([0, -55, 38]), h = gr * c.on(0, 0) * seg(c, 0, .4, .5); ui.line(1000, b[1], b[0] - 30, b[1], { a: h * .7, c: C.yoke, w: 1.8 }); ui.arrow(1000, b[1], 1000, g0[1], { a: h, c: C.yoke, w: 2.6, s: 15, both: 1 }); ui.text(984, (b[1] + g0[1]) / 2 + 10, '38 mm', { a: h, size: 28, w: 'b', fill: C.yoke, anchor: 'end', halo: 8 }); }
    ui.card(70, 190, 780, 'Une seule tige, de 20 à 65° ?', [`Latitude : **${fr(lat, 1)}°**`, `Tige, d’axe en axe : de 101,2 à 44,8 mm`, 'Course nécessaire : **56,4 mm**', 'Hauteur de l’étrier : **38 mm** seulement'], { a: c.on(0, 0), c: C.red, al: [1, 1, seg(c, 0, .12, .2), seg(c, 0, .4, .5)] });
    ui.card(70, 190, 780, 'Une tige par tranche de 15° environ', ['Prix d’une base basse : bride à **71 mm** de haut, à 48°', 'Changer de tige : télescope et monture déposés'], { a: seg(c, 1, .26, .32) * c.on(1, 1), c: C.blue, al: [seg(c, 1, .5, .56), seg(c, 1, .68, .75)] });
    ui.card(70, 190, 780, 'Butées', ['En bas : l’écrou du bout contre l’étrier', 'En haut : l’entretoise imprimée contre l’étrier', 'Tige de 86, sans entretoise : l’écrou de la barre'], { a: c.on(2), c: C.red, al: [1, seg(c, 2, .4, .48), seg(c, 2, .52, .6)] });
    // ranges: one line for each rod, with the rod at scale
    const X = v => 172 + (v - 18.82) * 12.2, Y = i => 512 + i * 155, a = c.on(1), cur = S.findIndex(r => r[0] === rod);
    if (a > .01) { ui.rect(70, 452, 780, 590, { a, sh: 1 }); ui.rect(96, 984, 46, 26, { a, fill: C.wheel, r: 0 }); ui.text(156, 1006, 'plage d’usage', { a, size: 24, fill: C.soft }); ui.line(400, 978, 400, 1016, { a, c: C.red, w: 5 }); ui.text(418, 1006, 'butée', { a, size: 24, fill: C.soft }); ui.text(824, 1006, 'Latitude, en degrés', { a, size: 24, fill: C.soft, anchor: 'end' }); S.forEach(([r, lo, hi, u0, u1, sl], i) => { const ai = a * seg(c, 1, .04 + .05 * i, .1 + .05 * i), y = Y(i), on = i === cur; ui.group(ai, () => { ui.text(96, y, `Tige de **${r} mm**`, { size: 26, fill: C.rod }); const x0 = 330, s = 2.9, rx = m => x0 + m * s; ui.rect(rx(0), y - 17, r * s, 14, { fill: '#e2b95a', stroke: C.ink, sw: 1.6, r: 1 }); ui.rect(rx(0), y - 26, 11 * s, 32, { fill: '#d9a52f', stroke: C.ink, sw: 1.8, r: 2 }); ui.rect(rx(11), y - 23, 5 * s, 26, { fill: '#9aa3ad', stroke: C.ink, sw: 1.6, r: 1 }); if (sl) ui.rect(rx(16), y - 25, sl * s, 30, { fill: '#efcf86', stroke: C.ink, sw: 1.8, r: 2 }); ui.rect(rx(r - 6.5), y - 23, 6 * s, 26, { fill: '#9aa3ad', stroke: C.ink, sw: 1.6, r: 1 });
      ui.rect(X(lo), y + 30, X(hi) - X(lo), 26, { fill: C.wheel, a: .3, r: 0 }); ui.rect(X(u0), y + 30, X(u1) - X(u0), 26, { fill: C.wheel, a: on ? 1 : .75, r: 0 }); for (const v of [lo, hi]) ui.line(X(v), y + 24, X(v), y + 62, { c: C.red, w: 5 }); ui.text(X(lo) - 10, y + 52, `${fr(lo, 1)}°`, { size: 24, w: 'd', fill: C.red, anchor: 'end' }); ui.text(X(hi) + 10, y + 52, `${fr(hi, 1)}°`, { size: 24, w: 'd', fill: C.red }); }); });
      const mx = X(lat), mk = rod === 122 ? 0 : Math.min(o, seg(c, 1, .04 + .05 * cur, .1 + .05 * cur)); ui.line(mx, Y(cur) + 18, mx, Y(cur) + 68, { a: a * mk, c: C.ink, w: 5 }); ui.text(mx, Y(cur) + 96, `${fr(lat, 1)}°`, { a: a * mk, size: 28, w: 'b', anchor: 'middle' }); }
    // contacts
    const near = (v, e) => c.on(2) * c.ease(1 - Math.abs(lat - v) / e), lo = near(34.36, .5), hi = near(51.47, .5), ring = (p, k, s, x, y) => { const e = q(p); ui.circle(e[0], e[1], 62, { a: k, c: C.red, w: 7 }); ui.tag([e[0] + (x < e[0] ? -62 : 62) * .72, e[1] + (y < e[1] ? -62 : 62) * .72], x, y, s, { a: k, c: C.red }); };
    if (lo > .01) ring(W.S(0, -8, 0), lo, 'L’écrou du bout\ntouche l’étrier', 1000, 1000); if (hi > .01) ring(W.S(0, 33.5, 0), hi, 'L’entretoise\ntouche l’étrier', 980, 330);
  },
  azimut(c, W, ui) {
    // seen from above, section at the height of the azimuth screw. 0: to the east, to the west, back. 1: one turn of the knob. 2: to the east stop
    let T1 = 0; for (let b = 3, i = 0; i < 30; i++) { const m = (T1 + b) / 2; K.knobTurns(m) < 1 ? T1 = m : b = m; }
    const k = c.ease(c.u(0) * 1.03), az = c.t < c.at(1) ? 6 * Math.sin(2 * Math.PI * k) : c.t < c.at(2) ? T1 * seg(c, 1, .22, .6) : T1 + (6 - T1) * seg(c, 2, .02, .34) + .5 * seg(c, 2, .42, .56), r = az * K.D, zs = K.azScrew(az);
    topView(W, az, { at: [0, 0, 15.7], h: 162, shift: [350, 48] });
    const q = (x, y) => W.project([x, y, 15.7]).slice(0, 2), on = (x, y) => q(x * Math.cos(r) + y * Math.sin(r), y * Math.cos(r) - x * Math.sin(r)), O = q(0, 0), R = q(11.2, -40), H = on(-41.5, -40), a = c.on(0), s1 = c.on(1, 1), a0 = seg(c, 0, .14, .22), a2 = seg(c, 0, .3, .37), a3 = seg(c, 0, .64, .72);
    // fixed line to the pole, and the triangle: tripod plate (fixed), cheek, screw
    ui.text(O[0], 186, 'Côté du pôle', { a, size: 24, w: 'd', fill: C.soft, anchor: 'middle' });
    ui.line(...O, ...R, { a: a0, c: C.ink, w: 9 }); ui.line(...O, ...H, { a: a0, c: C.az, w: 9 }); ui.line(...R, ...H, { a: a0, c: C.wheel, w: 9 }); for (const [p, o] of [[O, C.ink], [R, C.red], [H, C.wheel]]) pivot(ui, p, o, a0);
    ui.tag(O, 1772, O[1], 'Centre', { a: a0, c: C.ink }); ui.tag(mid(H, R, .42), 1128, 1012, 'Vis M6', { a: a2, c: C.wheel }); ui.tag(R, 1440, 1000, 'Embout à rotule, fixé\nà la plaque de trépied', { a: a3, c: C.red }); ui.tag(on(-60, -25), 742, 690, 'Bouton', { a: a2, c: C.wheel });
    // direction of the force of the screw on the cheek, and of the rotation
    const v = c.t < c.at(1) ? Math.cos(2 * Math.PI * k) * Math.min(1, 4 * c.u(0), 4 * (1 - c.u(0))) : 0, f = Math.min(1, Math.abs(v) * 2.5) * a2, w = on(-69, -40), g = [w[0] - 105, w[1] - 105 * Math.sin(r)], w1 = [w[0] - 8, w[1]];
    if (f > .01) { v > 0 ? ui.arrow(...w1, ...g, { a: f, w: 9 }) : ui.arrow(...g, ...w1, { a: f, w: 9 }); ui.text(g[0] + 45, g[1] - 26, v > 0 ? 'pousse' : 'tire', { a: f, size: 28, w: 'b', fill: C.red, anchor: 'middle', halo: 8 }); ui.arc3([0, 0, 15.7], [0, 1, 0], [1, 0, 0], 56, v > 0 ? -17 : 17, v > 0 ? 17 : -17, { a: f, col: C.az, w: 8 }); }
    ui.card(70, 190, 520, 'Encore un triangle', ['Centre – rotule : **41,5 mm**, fixe', '{az:Centre – joue} : **57,6 mm**, fixe', `{wheel:Rotule – joue} : **${fr(zs.d, 1)} mm**, variable`], { a: a0, c: C.blue });
    // the arm of 40 mm
    if (s1 > .01) { const t = ((O[0] - H[0]) * (R[0] - H[0]) + (O[1] - H[1]) * (R[1] - H[1])) / hyp(H, R) ** 2, F = mid(H, R, t); ui.line(...O, ...F, { a: s1, c: C.red, w: 4, dash: '12 8' }); along(ui, F, O, 30, 'bras 40 mm', { a: s1, fill: C.red, size: 28 }); }
    ui.card(70, 425, 520, 'Un tour de bouton', ['1 mm de vis, sur un bras de **40 mm**', '1 mm ÷ 40 mm = **86′**', 'Objectif : 60′. {red:**Non atteint**}'], { a: c.on(1), c: C.wheel, al: [seg(c, 1, .02, .12), seg(c, 1, .42, .52), seg(c, 1, .68, .78)] });
    // scale of the position
    const X = z => 330 + z * 33, Y = 900, s2 = c.on(2); ui.rect(70, 672, 520, 368, { a, sh: 1 }); ui.rect(70, 686, 6, 340, { a, fill: C.az, r: 3 });
    ui.text(96, 718, 'Position de la base', { a, size: 28, w: 'b', fill: C.az }); ui.text(96, 762, `Angle : **${fr(Math.abs(az) < .05 ? 0 : Math.abs(az), 1)}°**${Math.abs(az) < .05 ? '' : az > 0 ? ' vers l’est' : ' vers l’ouest'}`, { a, size: 26 }); ui.text(96, 800, `Bouton : **${fr(Math.abs(K.knobTurns(az)), 1)}** ${Math.abs(K.knobTurns(az)) >= 1.95 ? 'tours' : 'tour'}`, { a, size: 26 });
    ui.rect(X(-6.5), Y, 13 * 33, 24, { a, fill: '#dfe5eb', r: 0 }); ui.rect(X(-6), Y, 12 * 33, 24, { a: Math.max(.35 * a, s2 * .9), fill: C.az, r: 0 }); for (const z of [-6, -3, 0, 3, 6]) ui.text(X(z), Y + 58, z ? `${Math.abs(z)}°` : '0', { a, size: 24, fill: C.soft, anchor: 'middle' });
    for (const z of [-6.5, 6.5]) ui.line(X(z), Y - 10, X(z), Y + 34, { a: s2, c: C.red, w: 7 }); ui.text(X(-6.5) - 2, Y + 100, 'Ouest', { a, size: 24, w: 'd' }); ui.text(X(6.5) + 2, Y + 100, 'Est', { a, size: 24, w: 'd', anchor: 'end' }); ui.text(X(0), Y + 100, 'Butées à 6,5° environ', { a: s2, size: 24, w: 'd', fill: C.red, anchor: 'middle' });
    ui.poly([[X(az), Y - 4], [X(az) - 14, Y - 30], [X(az) + 14, Y - 30]], { a, fill: C.ink, c: C.ink, w: 1, close: 1 });
    // north hold-down screw against the end of its slot
    const st = c.on(2) * seg(c, 2, .54, .62), n = q(0, 31); ui.circle(...n, 52, { a: st, c: C.red, w: 7 }); ui.tag([n[0] + 45, n[1] - 26], 1680, 200, 'Vis de maintien au bout\nde sa lumière', { a: st, c: C.red });
  },
  travers(c, W, ui) {
    // 0: the camera goes to the screw, then a drawing takes the place of the 3D model, at the same place and scale. 1: the base turns to the east stop, the screw leans (drawn 3 times too much). 2: thread left, then back to the middle
    const X = 615, Y = 450, S = 17, z = c.p(0, .1, 2), k = c.p(0, 2.3, 1), az = 6.5 * (c.t < c.at(2) ? seg(c, 1, .04, .42) : 1 - seg(c, 2, .66, .96)), zs = K.azScrew(az), lean = zs.ang + az, e = 3 * lean * K.D, press = Math.max(0, lean / 1.53), D = zs.d, inn = 60 - D;
    if (k < 1) topView(W, 0, { at: c.lerp([0, 0, 15.7], [-41.5, -40, 15.7], z), h: c.lerp(162, 1080 / S, z), shift: c.lerp([350, 48], [X - 960, Y - 540], z) }, p => /azimuth|Cheek west|Rod end/i.test(p.name) && p.id !== 'PL-B02');
    veil(ui, k); const p = (x, y) => [X + S * (x * Math.cos(e) - y * Math.sin(e)), Y - S * (x * Math.sin(e) + y * Math.cos(e))], a = k, s1 = c.on(1), s2 = c.on(2);
    screwInCheek(ui, X, Y, S, D, e, a, .8 * press);
    axis(ui, [110, Y], [1850, Y], C.ink, a * .7); axis(ui, p(-29, 0), p(72, 0), C.red, s1, 3);
    // angle, at the right end
    if (s1 > .01 && lean > .03) { const L = []; for (let i = 0; i <= 12; i++) L.push([X + 1185 * Math.cos(e * i / 12), Y - 1185 * Math.sin(e * i / 12)]); ui.poly(L, { a: s1, c: C.red, w: 5 }); } ui.text(1852, Y - 1185 * Math.sin(e) - 22, `${fr(lean, 1)}°`, { a: s1 * Math.min(1, lean * 6), size: 40, w: 'h', fill: C.red, anchor: 'end', halo: 9 });
    ui.chip(1850, 756, 'Joue dessinée fixe. Angle de la vis dessiné × 3', { a: s1, c: C.blue, size: 24, anchor: 'end' });
    ui.tag([X, Y - 3.4 * S], X, 236, 'Trou simple\nde 7 mm', { a: a * seg(c, 0, .62, .72), c: C.az }); ui.tag(p(D, -4.5), 1511, 676, 'Rotule : elle pivote', { a: a * seg(c, 0, .45, .55), c: C.red }); ui.tag(p(20, -2.6), 985, 640, 'Vis M6', { a: a * c.on(0, 0), c: C.wheel });
    ui.tag([X + 8 * S, Y - 7 * S], 950, 236, 'Aiguilles chargées\nsur un bord, en rouge', { a: s1 * seg(c, 1, .7, .76) * Math.min(1, press * 2), c: C.red }); ui.tag(p(10.9, -5.4), 985, 640, 'Rondelles Belleville', { a: s1 * seg(c, 1, .4, .5) * c.on(1, 1), c: C.orange });
    // cards
    const f = c.on(0, 99, 1.7); ui.rect(70, 778, 560, 262, { a: f, sh: 1 }); ui.rect(70, 792, 6, 234, { a: f, fill: C.blue, r: 3 });
    ui.group(f, () => { const tri = (o, s, L, col, hole) => { const g = L.map(v => [o[0] + v[0] * s, o[1] - v[1] * s]); [[0, 1], [1, 2], [2, 0]].forEach(([i, j], n) => ui.line(...g[i], ...g[j], { c: col[n], w: 6 })); g.forEach((v, i) => i === hole ? ui.circle(...v, 17, { c: C.red, w: 4, fill: '#fff', dash: '6 7' }) : ui.circle(...v, 11, { c: C.ink, w: 5, fill: '#fff' })); };
      ui.text(100, 820, 'Altitude', { size: 26, w: 'b' }); tri([190, 890], 1.3, [[-41, -45], [41, -35], [-18.5, 18.5]], [C.az, C.tilt, C.rod], -1); ui.text(100, 1018, '3 articulations', { size: 25 });
      ui.text(365, 820, 'Azimut', { size: 26, w: 'b' }); tri([495, 842], 1.95, [[0, 0], [11.2, -40], [-41.5, -40]], [C.ink, C.wheel, C.az], 2); ui.text(365, 1018, '2, et {red:**un simple trou**}', { size: 25 }); });
    ui.card(650, 778, 560, 'La vis penche dans la joue', [az < .05 ? 'Base au milieu : **0°**' : `Base tournée de **${fr(az, 1)}°** vers l’est`, `Vis : **${fr(lean, 1)}°**. En butée ouest : 1,2°`, 'En butée est : Belleville presque à plat, le bouton peut durcir'], { a: s1, c: C.red, h: 262, al: [1, 1, seg(c, 1, .84, .9)] });
    // thread in the rod end
    const d0 = p(D - 30, -6.5), d1 = p(30, -6.5); dim(ui, d0, d1, -44, '', { a: s2, c: C.ink }); ui.text((d0[0] + d1[0]) / 2, Math.max(d0[1], d1[1]) + 90, `${fr(inn, 1)} mm`, { a: s2, size: 34, w: 'h', anchor: 'middle', halo: 9 });
    ui.rect(1230, 778, 620, 262, { a: s2, sh: 1 }); ui.rect(1230, 792, 6, 234, { a: s2, fill: C.wheel, r: 3 }); ui.text(1256, 820, 'Filet en prise dans la rotule', { a: s2, size: 28, w: 'b', fill: C.wheel }); [['Butée ouest', 11.9, C.wheel], ['Milieu', 7.3, C.green], ['Butée est', 2.8, C.red]].forEach(([t, v, o], i) => { const y = 862 + i * 58, b = Math.abs(inn - v) < .25 ? 1 : .55; ui.text(1256, y + 8, t, { a: s2, size: 26, w: b === 1 ? 'b' : 'm' }); ui.rect(1420, y - 14, 12 * 24, 28, { a: s2, fill: '#e7ebf0', r: 3 }); ui.rect(1420, y - 14, v * 24, 28, { a: s2 * b, fill: o, r: 3 }); ui.text(1832, y + 9, `${fr(v, 1)} mm`, { a: s2, size: 26, w: 'b', anchor: 'end' }); });
  },
};
// section of the base at the height of the azimuth screw, seen from above: north (the pole) is up, east on the right
function topView(W, az, cam, only = () => true) { W.draw({ lat: 48, az, floor: false, show: p => !p.kit && /^(fix|rodend|az|azs)$/.test(p.body) && only(p), cut: { n: [0, 0, 1], d: 15.7, on: p => !/^PL-H18/.test(p.name) }, cam: { az: 0, el: 89.9, lens: 5, ...cam } }); }
