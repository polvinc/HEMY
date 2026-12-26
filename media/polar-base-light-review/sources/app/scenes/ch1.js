// Chapter 1: the requirements
import { C, K, COL, BODY, fr } from '../lib.js';
import { width } from '../ui.js';
const NB = '\u00a0', mm = (v, d = 0) => fr(v, d) + NB + 'mm', GREY = '#d5dae0';
// 0 -> 1 when the fraction f of sentence i is said
const say = (c, i, f, d = .7) => c.ease((c.t - c.at(i) - f * (c.end(i) - c.at(i))) / d);
// colour b mixed into a, in steps, so that few materials are made
const mix = (a, b, k) => { k = Math.round(k * 12) / 12; const h = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)), q = h(b); return '#' + h(a).map((v, i) => Math.round(v + (q[i] - v) * k).toString(16).padStart(2, '0')).join(''); };
// dimension line between two points of the page, its text in the middle, on a small plate
function dim(ui, x0, y0, x1, y1, s, { a = 1, c = C.ink, size = 25, fill = '#f6f8fa' } = {}) { const x = (x0 + x1) / 2, y = (y0 + y1) / 2, w = width(s, size, 'b') + 16; ui.arrow(x0, y0, x1, y1, { a, c, w: 2.6, s: 15, both: 1 }); ui.rect(x - w / 2, y - size * .7, w, size * 1.4, { a, fill, r: 6 }); ui.text(x, y + size * .36, s, { a, size, w: 'b', fill: c, anchor: 'middle' }); }
// yes or no, in a circle
function mark(ui, x, y, ok, a) { ui.circle(x, y, 17, { a, c: 'none', w: 0, fill: ok ? C.green : C.red }); if (ok) ui.poly([[x - 8, y], [x - 2, y + 7], [x + 8, y - 7]], { a, c: '#fff', w: 4 }); else { ui.line(x - 6, y - 6, x + 6, y + 6, { a, c: '#fff', w: 4 }); ui.line(x + 6, y - 6, x - 6, y + 6, { a, c: '#fff', w: 4 }); } }

// Section of real parts by a plane: o a point of it, u and v its two directions. Gives one closed path for each part, for the last pose
function section(W, o, u, v, test) {
  const n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], dot = (p, q) => p[0] * q[0] + p[1] * q[1] + p[2] * q[2], key = q => Math.round(q[0] * 50) + ',' + Math.round(q[1] * 50);
  return W.parts.filter(test).map(p => {
    const m = W.bodies[p.body].matrix.elements, P = p.pos, h = [], A = [], B = [], seg = new Map();
    for (let i = 0; i < P.length; i += 3) { const w = [0, 1, 2].map(r => m[r] * P[i] + m[4 + r] * P[i + 1] + m[8 + r] * P[i + 2] + m[12 + r] - o[r]); h.push(dot(w, n) + .0137); A.push(dot(w, u)); B.push(dot(w, v)); }
    const cut = (i, j) => { const t = h[i] / (h[i] - h[j]); return [A[i] + t * (A[j] - A[i]), B[i] + t * (B[j] - B[i])]; }, put = (a, b) => { const k = key(a); if (!seg.has(k)) seg.set(k, []); seg.get(k).push(b); };
    for (let t = 0; t < p.ix.length; t += 3) { const q = []; for (let e = 0; e < 3; e++) { const i = p.ix[t + e], j = p.ix[t + (e + 1) % 3]; if (h[i] > 0 !== h[j] > 0) q.push(cut(i, j)); } if (q.length === 2 && key(q[0]) !== key(q[1])) { put(q[0], q[1]); put(q[1], q[0]); } }
    let d = ''; for (const k0 of seg.keys()) { let k = k0, s = ''; while (seg.get(k)?.length) { const b = seg.get(k).pop(), r = seg.get(key(b)), z = r ? r.findIndex(q => key(q) === k) : -1; if (z >= 0) r.splice(z, 1); s += (s ? 'L' : 'M') + b[0].toFixed(2) + ' ' + b[1].toFixed(2); k = key(b); } if (s) d += s + 'Z'; }
    return { name: p.name, body: p.body, d };
  }).filter(q => q.d);
}
// draws it: point (0, 0) of the plane at x, y of the page, k pixels for 1 mm, only inside box
function drawSection(ui, S, id, x, y, k, box, a, paint) {
  if (a <= .004) return; const s = 9 / k, hatch = [45, -45].map((r, i) => `<pattern id='${id}${i}' width='${s}' height='${s}' patternUnits='userSpaceOnUse' patternTransform='rotate(${r})'><path d='M0 0V${s}' stroke='#1b2530' stroke-opacity='.4' stroke-width='${2.2 / k}'/></pattern>`).join('');
  ui.raw(`<defs><clipPath id='${id}'><rect x='${box[0]}' y='${box[1]}' width='${box[2]}' height='${box[3]}' rx='10'/></clipPath>${hatch}</defs><g opacity='${a.toFixed(3)}' clip-path='url(#${id})'><rect x='${box[0]}' y='${box[1]}' width='${box[2]}' height='${box[3]}' fill='#f3f5f7'/><g transform='translate(${x} ${y}) scale(${k} ${-k})'>` + S.map(q => { const [c, h] = paint(q); return `<path d='${q.d}' fill='${c}' fill-rule='evenodd' stroke='#1b2530' stroke-width='${2 / k}' stroke-linejoin='round'/>${h < 2 ? `<path d='${q.d}' fill='url(#${id}${h})' fill-rule='evenodd'/>` : ''}`; }).join('') + '</g></g>');
}
// the three ways to take out the play, cut in the real model. Computed once
let SEC = null;
function real(W) {
  if (SEC) return SEC; W.pose({ lat: 48 }); const st = K.strut(48).lean * K.D, has = (...L) => p => !p.kit && (!p.rod || p.rod === 104) && L.some(q => p.name.startsWith(q));
  return SEC = {
    cone: section(W, [0, 27, 48], [1, 0, 0], [0, 0, 1], has('PL-B03 Cheek east', 'PL-B04', 'PL-H08 Thin nut M8 E pivot', 'PL-H07 Cone screw M8 E pivot')),
    spring: section(W, [0, -55, 38], [0, Math.cos(st), -Math.sin(st)], [0, Math.sin(st), Math.cos(st)], has('PL-B05', 'PL-H15 Needle bearing AXK', 'PL-H11 Washer M6 altitude', 'PL-P01', 'PL-P04', 'PL-H10 Nut M6 altitude', 'PL-H12 Disc springs 12.5 altitude', 'PL-H04 Washer 18 altitude', 'PL-H13 PTFE disc altitude', 'PL-H14')),
    ring: section(W, [0, 0, 0], [0, 1, 0], [0, 0, 1], has('PL-B01', 'PL-B02', 'PL-P03', 'PL-H13 PTFE cloth')) };
}

export default {
  // Goals written before the drawing, and what comes out. On the right, the part that each miss is about
  exigences(c, W, ui) {
    const turn = c.p(1, -.1, 2.6), F = [.13, .24, .42, .87], w = F.map((f, i) => say(c, 1, f - .02, .5) * (i < 3 ? 1 - say(c, 1, F[i + 1] + [.05, 0, -.065][i], .45) : 1) * (1 - c.p(2, 0, 1))), dimm = say(c, 1, F[0] - .02) * (1 - c.p(2, 0, 1));
    const hot = p => p.name.startsWith('PL-B04') ? w[0] : p.name.startsWith('PL-P02') ? w[1] : p.name.startsWith('PL-P01') ? w[2] : 0, alu = p => p.name.startsWith('PL-B') ? w[3] : 0;
    W.draw({ lat: 48, cam: { at: [0, -4, 54], az: c.lerp(90, -42, turn), el: c.lerp(2, 24, turn), h: 330, lens: 10, shift: [c.lerp(625, 575, turn), c.lerp(-20, -30, turn)] }, floor: 0, show: p => !p.kit, paint: p => mix(BODY(p), GREY, Math.max(0, dimm - Math.max(hot(p), alu(p)))) });
    const x = 60, y = 172, col = [400, 270, 220, 300], rh = 74, hh = 54, X = col.reduce((q, v) => [...q, q.at(-1) + v], [x]), R = [
      ['Masse', `1,4${NB}kg max`, `1,05${NB}kg`, `25${NB}% de marge`, 1], ['Hauteur de la bride, à 48°', `80${NB}mm max`, `71${NB}mm`, `11${NB}% de marge`, 1], ['Pièces usinées', `8 max`, `7`, 'une de moins', 1], ['Latitude', `20 à 65°`, `20 à 65°`, 'avec 3 tiges', 1],
      ['Raideur en altitude, à 48°', `50${NB}000 N·m/rad min`, `≈${NB}40${NB}000`, `20${NB}% trop souple`, 0], ['Azimut, pour un tour', `60′ max`, `86′`, `43${NB}% trop rapide`, 0], ['Couple à la molette, rafale', `0,6${NB}N·m max`, `0,67${NB}N·m`, `12${NB}% trop dur`, 0], ['Prix, sans offre spéciale', `250${NB}€ max`, `≈${NB}340${NB}€`, `36${NB}% trop cher`, 0]];
    ui.rect(x, y, X[4] - x, hh + rh * 8 + 6, { a: c.on(0), sh: 1 }); ui.rect(x, y, X[4] - x, hh, { a: c.on(0), fill: '#e3e8ee' }); ['Exigence', 'Objectif', 'Obtenu', 'Écart'].forEach((s, j) => ui.text(j ? (X[j] + X[j + 1]) / 2 : X[0] + 22, y + 36, s, { a: c.on(0), size: 24, w: 'd', fill: C.soft, anchor: j ? 'middle' : 'start' }));
    R.forEach((r, i) => {
      const yy = y + hh + rh * i, a = i < 4 ? say(c, 0, [.34, .47, .83, .91][i]) : say(c, 1, F[i - 4]), b = say(c, 0, .03 + .03 * i), t = yy + rh / 2 + 9; if (i > 3) ui.rect(x + 4, yy + 3, X[4] - x - 8, rh - 5, { a: a * .9, fill: '#fbe9e7', r: 8 }); if (i) ui.line(x + 14, yy, X[4] - 14, yy, { a: b * .6, c: C.line, w: 1.4 });
      ui.text(X[0] + 22, t, r[0], { a: b, size: 26 }); ui.text((X[1] + X[2]) / 2, t, r[1], { a: b, size: 25, anchor: 'middle' }); ui.text((X[2] + X[3]) / 2, t, r[2], { a, size: 27, w: 'b', anchor: 'middle' }); mark(ui, X[3] + 32, yy + rh / 2, r[4], a); ui.text(X[3] + 62, t, r[3], { a, size: 25, w: 'd', fill: r[4] ? C.green : C.red });
    });
    const a2 = c.on(2), yb = y + hh + rh * 8 + 26; ui.card(x, yb, X[4] - x, '', [], { a: a2, h: 170, c: C.red }); ui.text(x + 26, yb + 40, 'À vous de juger : ce que ces écarts changent', { a: a2, size: 27, w: 'b', fill: C.red }); ui.text(x + 26, yb + 88, `Raideur : 5″ par N·m, au lieu de 4″\nAzimut : une dent du bouton vaut 1,8′`, { a: a2, size: 25, lh: 1.75 }); ui.text(x + 610, yb + 88, `Molette : 28${NB}N au bord, au lieu de 25${NB}N\nPrix : 170 à 190${NB}€ si l’offre passe`, { a: a2, size: 25, lh: 1.75 });
    // on the 3D picture
    const s = 1 - c.p(1, -.45, .4), h = say(c, 0, .54) * s, fl = K.tilt(48, 26, 7), at = (n, u) => W.T(n, u); ui.line3([0, ...fl], [0, -86, fl[1]], { a: h, c: C.red, w: 2.6, dash: '10 8' }); ui.dot3([0, ...fl], { a: h, c: C.red }); { const p = W.project([0, -86, 0]), q = W.project([0, -86, fl[1]]); dim(ui, p[0], p[1], q[0], q[1], mm(71), { a: h, c: C.red }); }
    const g = say(c, 0, .91) * s; ui.arc3([0, 27, 48], [0, -1, 0], [0, 0, 1], 104, 70, 25, { a: g, both: 1, w: 4, col: C.blue }); { const p = W.project([0, 27 - 116 * Math.cos(1), 48 + 116 * Math.sin(1)]); ui.text(p[0] + 30, p[1] - 26, 'Latitude 20 à 65°', { a: g, size: 26, w: 'b', fill: C.blue, anchor: 'middle', halo: 8 }); }
    ui.tag(at(20, 7), 1690, 270, 'Plateau basculant :\nla pièce la plus souple', { a: w[0], c: C.tilt }); ui.tag(W.center('PL-P02'), 1420, 890, 'Bouton d’azimut :\n86′ pour un tour', { a: w[1], c: C.blue }); ui.tag(W.center('PL-P01'), 1715, 890, `Molette d’altitude :\n0,67${NB}N·m avec rafale`, { a: w[2], c: C.wheel }); ui.tag(null, 1580, 890, `Sept pièces usinées :\n≈${NB}265${NB}€ sur ≈${NB}340${NB}€`, { a: w[3], c: C.ink });
  },

  // One machined part and the rules of the shop, then what a normal play would do, then the three ways used in place of a fit
  fabrication(c, W, ui) {
    const o = 1 - c.p(1, -.5, .5), q = c.on(0), spin = c.ease(c.t / 12); if (o > .03) W.draw({ lat: 48, cam: { at: [0, 9, 13], az: -28 - 16 * spin, el: -46, h: 142, lens: 12, shift: [320, 40] }, floor: false, lines: o, show: p => p.name.startsWith('PL-B02'), paint: p => ({ c: COL.az, o }) }); else W.blank();
    ui.card(70, 180, 540, 'Règles de l’offre d’usinage', ['Aluminium 6061', 'Poches sur une seule face', `Tolérances : ±${NB}0,2 à ±${NB}0,3${NB}mm`, 'Aucun ajustement précis'], { a: q, c: C.blue, size: 27, gap: 14, al: [say(c, 0, .25), say(c, 0, .45), say(c, 0, .58), say(c, 0, .86)] });
    const a = say(c, 0, .45) * o; ui.tag([41.5, -22, 11], 1650, 330, 'Toutes les poches\nsur cette face', { a, c: C.az }); const b = say(c, 0, .64) * o; ui.tag([-48.5, 24, 13], 790, 330, `Épaisseur 10${NB}mm\n±${NB}0,2${NB}mm`, { a: b, c: C.ink }); if (b > .004) { const p = [-1, 1].map(q => W.project([48.5 * q, 68, 8.1])); [-1, 1].forEach(q => ui.line3([48.5 * q, 38, 8.1], [48.5 * q, 71, 8.1], { a: b, w: 1.6 })); dim(ui, ...p[0].slice(0, 2), ...p[1].slice(0, 2), `97 ±${NB}0,3${NB}mm`, { a: b }); } ui.text(1330, 1035, 'Plateau d’azimut, vu de dessous', { a: q * o, size: 25, w: 'd', fill: C.soft, anchor: 'middle' });
    // two pivots with play. 10 pixels for 1 mm, play and angle 15 times larger
    const E = 15, xl = 915, xr = 1615, y0 = 400, r = 40, j = .2 * 10 * E, k = say(c, 1, .55, 2.6), up = j * k, ang = Math.atan2(up, xr - xl) / K.D, A = c.on(1, 99, .1);
    ui.group(A, () => {
      ui.rect(xl - 90, 548, xr - xl + 180, 26, { fill: COL.az, stroke: '#1b2530', r: 3 });
      for (const x of [xl, xr]) { ui.rect(x - 45, 262, 90, y0 + r - j - r * 2 - 262, { fill: COL.az, stroke: '#1b2530', r: 3 }); ui.rect(x - 45, y0 + r, 90, 548 - y0 - r, { fill: COL.az, stroke: '#1b2530', r: 3 }); }
      ui.group(1, () => { ui.rect(xl - 70, y0 - r, xr - xl + 140, 2 * r, { fill: COL.steel, stroke: '#1b2530', r: 4 }); ui.rect(xl + 62, y0 - 58, xr - xl - 124, 116, { fill: COL.tilt, stroke: '#1b2530', r: 4 }); ui.text((xl + xr) / 2, y0 - 22, 'Plateau basculant', { size: 26, w: 'd', fill: '#fff', anchor: 'middle' }); }, `rotate(${-ang.toFixed(3)} ${xl} ${y0})`);
    });
    ui.text(670, 206, 'Avec des axes ordinaires', { a: A, size: 26, w: 'b' });
    const d = say(c, 1, .08) * A, e = say(c, 1, .3) * A; ui.tag([xl - 30, y0 - r - j / 2], 760, 300, `Jeu : 0,2${NB}mm`, { a: d, c: C.red }); dim(ui, xl, 598, xr, 598, `70${NB}mm`, { a: e }); ui.line(xl, 548, xl, 606, { a: e, c: C.ink, w: 1.6 }); ui.line(xr, 548, xr, 606, { a: e, c: C.ink, w: 1.6 });
    const g = say(c, 1, .55) * A; ui.line(xl, y0, xr - 50, y0, { a: g, c: C.red, w: 2.6, dash: '12 8' }); ui.text(1265, 212, '0,2 ÷ 70 = 0,0029 rad, soit', { a: g, size: 26, w: 'd', anchor: 'middle' }); ui.text(1265, 276, `${fr(Math.atan(.2 * k / 70) / K.D * 60, 1)}′`, { a: g, size: 56, w: 'b', fill: C.red, anchor: 'middle' }); ui.text(1348, 272, '≈ 10′, soit 1/6°', { a: say(c, 1, .8) * A, size: 27, w: 'b', fill: C.red }); ui.path('M1175 478Q1265 540 1350 484', { a: g, c: C.red, w: 6 }); ui.head(1360, 476, -.72, C.red, 22, g); ui.text(1265, 540, 'Télescope sur le côté', { a: g, size: 24, w: 'd', anchor: 'middle' });
    ui.chip(1850, 200, 'Jeu grossi 15 fois', { size: 24, a: A, c: C.violet, anchor: 'end' });
    // the three ways
    const S = c.t > c.at(2) - .2 ? real(W) : null; if (!S) return; ui.card(70, 486, 540, 'Une exception', ['Le filet de la vis d’azimut garde du jeu'], { a: say(c, 2, .67), c: C.red, size: 25, h: 120 }); const yc = 636, w = 580, hh = 408, X = [70, 670, 1270], tt = ['Des cônes', 'Des ressorts', 'Une bague imprimée'], cap = ['La pointe est serrée jusqu’au contact', 'Ils poussent toujours dans le même sens', `On la réimprime, à 0,05${NB}mm près`], al = [.19, .28, .38].map(f => say(c, 2, f)); X.forEach((x, i) => { ui.rect(x, yc, w, hh, { a: al[i], sh: 1 }); ui.text(x + 24, yc + 42, tt[i], { a: al[i], size: 28, w: 'b', fill: C.blue }); ui.text(x + 24, yc + hh - 22, cap[i], { a: al[i], size: 24, fill: C.ink }); });
    const bx = x => [x + 18, yc + 60, w - 36, 286], cl = b => (COL[b] || COL.steel), nm = (n, ...L) => L.some(s => n.startsWith(s));
    drawSection(ui, S.cone, 'sc', X[0] + 290 - 36 * 12, yc + 203, 12, bx(X[0]), al[0], p => p.name.startsWith('PL-H') ? [COL.steel, p.name.startsWith('PL-H08') ? 1 : 2] : [cl(p.body), p.body === 'az' ? 0 : 1]);
    drawSection(ui, S.spring, 'ss', X[1] + 230, yc + 203 + 21 * 9, 9, bx(X[1]), al[1], p => nm(p.name, 'PL-H12') ? [COL.spring, 2] : nm(p.name, 'PL-H14') ? [COL.rod, 0] : nm(p.name, 'PL-H10') ? [COL.steel, 1] : nm(p.name, 'PL-H') ? ['#c3c9d0', 2] : p.body === 'wheel' ? ['#6f93d6', 0] : [COL.yoke, 1]);
    drawSection(ui, S.ring, 'sr', X[2] + 290, yc + 203 + 11 * 12, 12, bx(X[2]), al[2], p => nm(p.name, 'PL-P03') ? [COL.wheel, 2] : p.body === 'az' ? [COL.az, 0] : [COL.fix, 1]);
    const y1 = yc + 203; ui.arrow(X[0] + 500, y1, X[0] + 400, y1, { a: al[0], w: 9 }); ui.tag([X[0] + 262, y1 + 26], X[0] + 130, yc + 312, 'Cône', { a: al[0], c: C.tilt, size: 24 }); ui.text(X[0] + 366, yc + 325, 'Joue', { a: al[0], size: 24, w: 'd', anchor: 'middle', halo: 7 });
    ui.arrow(X[1] + 230, yc + 72, X[1] + 230, yc + 190, { a: al[1], w: 9 }); ui.tag([X[1] + 252, yc + 172], X[1] + 440, yc + 110, 'Ressorts', { a: al[1], c: C.orange, size: 24 });
    ui.tag([X[2] + 110, yc + 180], X[2] + 290, yc + 96, 'Bague', { a: al[2], c: C.blue, size: 24 }); ui.tag([X[2] + 470, yc + 180], X[2] + 290, yc + 96, 'Bague', { a: al[2], c: C.blue, size: 24 });
  },

  // Telescope on top, seen from the east. Then on the west side, seen from the south: lever arm. Then the gust, then the push at the end of the tube
  charges(c, W, ui) {
    const cam1 = c.p(1, 0, 3), cam2 = c.p(2, 0, 2.5), cam3 = c.p(3, 0, 3.2), h = -90 * c.p(1, 1.4, 3), cs = Math.cos(h * K.D), sn = Math.sin(h * K.D), S = (r, u) => W.F(r * cs, u, r * sn), J = (...v) => { let q = v[0]; [cam1, cam2, cam3].forEach((k, i) => q = c.lerp(q, v[i + 1], k)); return q; };
    W.draw({ lat: 48, ra: h, dec: 0, mount: true, ota: true, tripod: true, floor: false, show: p => !p.kit, cam: { at: J([0, 20, 200], [-60, 40, 170], [-40, 40, 170], [0, 200, 385]), az: J(90, 0, -28, 90), el: J(3, 3, 16, 2), h: J(760, 660, 700, 1080), lens: 8, shift: [J(330, 330, 330, 290), 40 + 60 * Math.sin(Math.PI * cam1)] } });
    const G = S(278.5, 100.5), M = S(17.6, 80), Q = S(78.5, 100.5), px = p => W.project(p), m = say(c, 0, .1), t = say(c, 0, .25), d = say(c, 0, .36), one = c.on(0, 0), two = say(c, 1, .7) * c.on(1, 1), three = c.on(2, 2), four = c.p(3, 2.4, .8);
    // masses and centre of gravity
    ui.dot3(M, { a: m * one, c: C.ink, r: 8 }); ui.dot3(G, { a: t * c.on(0, 1), c: C.red, r: 9 }); if (d * c.on(0, 1) > .004) dim(ui, ...px(Q).slice(0, 2), ...px(G).slice(0, 2), `20${NB}cm`, { a: d * c.on(0, 1), c: C.red });
    ui.tag(M, 1690, 760, 'Monture', { a: m * one, c: C.ink }); ui.tag(G, 800, 330, 'Centre de gravité', { a: t * one, c: C.red }); ui.text(620, 400, 'Cas le plus lourd : plus loin que\nsur la lunette dessinée', { a: d * one, size: 24, fill: C.soft });
    ui.card(70, 180, 500, 'Masses', [`Monture : **4,5${NB}kg**`, `Télescope, à 48° : **10,7${NB}kg** max`, `Télescope, à 43° : **9,8${NB}kg** max`, `Total : **15,2${NB}kg** max, soit 149${NB}N`], { a: c.on(0), c: C.blue, al: [m, say(c, 0, .5), say(c, 0, .82), say(c, 0, .92)] });
    // lever arm: from the middle of the base to the centre of gravity
    { const g = px(G), o = px([0, G[1], G[2]]), y = 196; ui.line(g[0], g[1], g[0], y - 12, { a: two, c: C.red, w: 1.8, dash: '8 7' }); ui.line(o[0], o[1] - 125, o[0], y - 12, { a: two, c: C.red, w: 1.8, dash: '8 7' }); if (two > .004) dim(ui, g[0], y, o[0], y, `28${NB}cm`, { a: two, c: C.red }); ui.arrow(g[0], g[1] + 12, g[0], g[1] + 190, { a: two, w: 10 }); ui.text(g[0] - 22, g[1] + 130, `105${NB}N`, { a: two, size: 30, w: 'b', fill: C.red, anchor: 'end' }); }
    const no = say(c, 1, .08) * c.on(1, 1) * c.p(1, 3.6, .8); ui.path('M1482 590H1590M1590 540H1690V640H1590Z', { a: no, c: C.dim, w: 3, dash: '10 9' }); ui.text(1640, 690, 'Pas de contrepoids', { a: say(c, 1, .05) * c.on(1, 1), size: 25, w: 'd', fill: C.soft, anchor: 'middle' });
    // gust: wind on the tube, moment round the three axes
    for (const [i, y] of [360, 470, 580].entries()) ui.arrow(650, y, 800 + 14 * i, y + 4, { a: say(c, 2, .02 + .04 * i) * three, c: C.blue, w: 7 }); ui.text(725, 640, 'Rafale', { a: say(c, 2, .1) * three, size: 26, w: 'd', fill: C.blue, anchor: 'middle' });
    const O = [235, 0, 215], ax = [[1, 0, 0], [0, 1, 0], [0, 0, 1]], on = (u, k) => O.map((v, i) => v + k * u[i]); ui.line3([0, 0, 80], O, { a: say(c, 2, .14) * three, c: C.dim, w: 2.4, dash: '9 9' });
    ax.forEach((u, i) => { const a = say(c, 2, .14 + .07 * i) * three; ui.arrow3(O, on(u, 118), { a, c: C.soft, w: 3 }); ui.arc3(on(u, 74), ax[(i + 1) % 3], ax[(i + 2) % 3], 27, i === 1 ? 60 : 130, i === 1 ? 380 : 450, { a, both: 1, w: 5 }); }); ui.text(1690, 222, `{red:7${NB}N·m} autour\nde chaque axe`, { a: say(c, 2, .14) * three, size: 28, w: 'b', anchor: 'middle' });
    // accident: a tube long enough to push at 0,75 m from the altitude pivot
    if (four > .004) { const E = 743, r = 67, R0 = -78, lead = (u, a, b) => ui.line3(W.F(a, u, -172), W.F(b, u, -172), { a: four, c: C.red, w: 1.8, dash: '8 7' }), P = [W.F(-26 + R0 - 60, -7, -172), W.F(-26 + R0 - 60, E, -172)]; ui.poly([W.F(r, 366, -172), W.F(r, E, -172), W.F(-r, E, -172), W.F(-r, 366, -172)].map(px), { a: four, c: C.dim, w: 3, dash: '12 9' }); lead(E, -r, -178); lead(-7, -178, -110); dim(ui, ...px(P[0]).slice(0, 2), ...px(P[1]).slice(0, 2), `0,75${NB}m`, { a: four, c: C.red }); const e = px(W.F(r + 4, E - 12, -172)), f = px(W.F(r + 130, E - 12, -172)); ui.arrow(f[0], f[1], e[0], e[1], { a: four, w: 11 }); ui.text(f[0] - 16, f[1] + 12, `200${NB}N`, { a: four, size: 34, w: 'b', fill: C.red, anchor: 'end' }); const z = px(W.F(0, 540, -172)); ui.text(z[0] - 100, z[1] - 70, 'Tube plus long\nque celui dessiné', { a: four, size: 24, fill: C.soft, anchor: 'end' }); }
    // the four moments at the same scale
    ui.group(say(c, 1, .7), () => { ui.card(70, 480, 500, 'Moments sur la base, même échelle', [], { h: 490, c: C.red, ts: 26 }); [['Poids, télescope sur le côté', 30, `30${NB}N·m`, C.ink, say(c, 1, .74)], ['Rafale de calcul', 7, `7${NB}N·m`, C.orange, say(c, 2, .16)], ['Pour comparer : vent de 30 km/h', 1.7, `1,4 à 2${NB}N·m`, C.blue, say(c, 2, .84)], ['Appui au bout du tube', 150, `150${NB}N·m`, C.red, say(c, 3, .7)]].forEach(([l, v, u, col, a], i) => { const y = 580 + 100 * i, w = 330 * v / 150 * a; ui.text(96, y, l, { a, size: 25 }); ui.rect(96, y + 14, w, 30, { a, fill: col, r: 3 }); ui.text(96 + w + 12, y + 38, u, { a, size: 26, w: 'b', fill: col }); }); ui.text(96 + width('Rafale de calcul', 25), 680, `, ≈${NB}55 à 65${NB}km/h`, { a: say(c, 2, .65), size: 25 }); });
  },
};
