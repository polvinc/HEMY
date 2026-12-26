// Chapter 8: risks and tests
import { C, K, fr, BODY } from '../lib.js';
const grey = p => ({ c: '#c9d0d8', o: 1 }), nokit = p => !p.kit;
// a circle that calls the eye to a 3D point
const ring = (ui, W, p, r, a, col = C.red) => { const q = W.project(p); ui.circle(q[0], q[1], r, { a, c: '#fff', w: 11 }); ui.circle(q[0], q[1], r, { a, c: col, w: 6 }); };
// feet of the tripod, one of them away from the pole, or toward it
const feet = (R, north) => [270, 30, 150].map(g => { const b = (g + (north ? 180 : 0)) * K.D; return [R * Math.cos(b), R * Math.sin(b)]; });
export default {
  // three loose parts: a cone screw, a foot of a cheek, the rod in its bar
  defaillances(c, W, ui) {
    const a0 = c.on(0, 0), a1 = c.on(1, 1), a2 = c.on(2), k = c.ease(c.u(0, 0) * 1.6 - .5);
    if (c.t < c.at(1) - .1) {                                      // section through the pivot axis: the west screw goes back by 2.5 turns
      const back = 3.1 * k;
      W.draw({ lat: 48, floor: false, show: p => /^PL-B0[1234]|^PL-H06|PTFE cloth/.test(p.name) || (/^PL-H0[78]/.test(p.name) && /pivot/.test(p.name)), cut: { n: [0, -1, 0], d: -27, on: p => !/^PL-H0[78]|^PL-H06/.test(p.name) }, off: p => (p.name === "PL-H07 Cone screw M8 W pivot" ? [-back, 0, 0] : [0, 0, 0]), cam: { at: [-30, 27, 38], az: 0, el: 0, h: 78, lens: 5, shift: [330, 20] } });
      ui.tag([-38 - back, 27, 49], 860, 300, 'Vis pointeau', { a: a0, c: C.red, sub: `reculée de ${fr(back / 1.25, 1)} tour${back / 1.25 >= 2 ? 's' : ''}` });
      ui.tag([-35.25, 27, 43], 1380, 800, 'Jeu : 0,5 mm', { a: a0, c: C.tilt, sub: 'le plateau reste enfermé entre les joues' });
      ui.card(70, 190, 500, 'Une pointe se desserre', ['Elle entre de **2,6 mm** dans son cône', 'Le plateau ne peut glisser que de **0,5 mm**', 'Elle quitte son cône après **2 tours**', 'Avant cela : du jeu, et un trait de peinture rompu'], { a: a0, c: C.red });
    } else if (c.t < c.at(2) - .1) {                               // the foot of the west cheek and the feeler gauge
      const g = c.p(1, 5.6, 1.6), ag = a1 * c.p(1, 5.1, .5), x = -35.5 + 24 * (1 - g);
      W.draw({ lat: 48, floor: false, show: p => nokit(p) && /^PL-B0[123]|^PL-H06|PTFE cloth/.test(p.name), cut: { n: [0, -1, 0], d: -3, on: p => !/^PL-H06/.test(p.name) }, cam: { at: [-30, 3, 21], az: 0, el: 0, h: 52, lens: 5, shift: [330, 0] } });
      const q0 = W.project([x, 3, 18.35]), q1 = W.project([x + 30, 3, 18.35]); ui.line(q0[0], q0[1], q1[0], q1[1], { a: ag, c: C.red, w: 9 }); ui.tag([Math.min(x + 16, -4), 3, 18.5], 1560, 470, 'Cale de 0,05 mm', { a: ag, c: C.red, sub: 'elle ne doit pas entrer' });
      ui.tag([-41.5, 3, 11], 1160, 960, 'Vis de pied, cachée', { a: a1, c: C.az, sub: '0,6 mm de place sous sa tête' });
      ui.card(70, 190, 500, 'Une vis de pied se desserre', ['Six vis M6, **8 N·m**, sous le plateau d’azimut', 'Elles ne peuvent pas tomber', 'Contrôle : une cale de **0,05 mm** au pied des joues, du côté intérieur'], { a: a1, c: C.az });
    } else {                                                       // the rod leaves the bar while the altitude seems to be adjusted
      const u = c.ease((c.t - c.at(2) - 4) / 6), out = 9 * u, lat = 48 - out * .775;
      const w = K.strut(lat).lean * K.D, dw = [0, -Math.sin(w) * out, -Math.cos(w) * out];
      W.draw({ lat, rod: 104, floor: false, show: nokit, cut: { n: [1, 0, 0], d: 0 }, off: p => (/^PL-H14|^PL-H16 Stop|^PL-P05|^PL-H10 Nut M6 under|^PL-H11 Washer M6 above/.test(p.name) ? dw : [0, 0, 0]), cam: { at: [0, -30, 92], az: 90, el: 0, h: 100, lens: 5, shift: [330, 20] } });
      const A = W.S(0, 0, 0), a = lat * K.D, B = [0, 27 - 80 * Math.sin(a), 48 + 80 * Math.cos(a)], top = [B[0], B[1] + Math.sin(w) * 5.5, B[2] + Math.cos(w) * 5.5], tip = [0, top[1] + dw[1], top[2] + dw[2]];
      ui.tag(top, 1620, 300, 'Dessus de la barre', { a: a2, c: C.tilt }); if (out > .6) { ui.arrow3([14, top[1], top[2]], [14, tip[1], tip[2]], { a: a2, c: C.red, w: 7 }); }
      ui.tag(tip, 820, 300, u < .05 ? 'Bout de la tige : à fleur' : `Tige sortie de ${fr(out, 0)} mm sur 11`, { a: a2, c: u < .05 ? C.green : C.red });
      ui.card(70, 190, 500, 'La tige se dévisse de la barre', ['Un seul écrou la bloque : **6 N·m**', 'Il n’y a que **11 mm** de filet', 'L’altitude change comme dans un réglage normal'], { a: a2, c: C.red });
      ui.card(70, 475, 500, 'Contrôle', ['Le bout de la tige est **à fleur** de la barre', 'Après la première nuit, à chaque saison, et avant de changer de latitude'], { a: c.on(3), c: C.green });
      ui.card(70, 770, 500, 'À décider', ['Un **écrou-frein** au-dessus de la barre supprimerait ce risque. Proposé, pas encore dessiné'], { a: c.on(3, 99, 6.4), c: C.orange });
      ui.chip(70, 1030, 'Défaut dessiné pour montrer : 9 tours', { a: a2 * (u > .05), c: C.soft, size: 24 });
    }
  },
  // seen from above: the triangle of the feet, the centre of mass and the lever to the edge
  bascule(c, W, ui) {
    const s = .62, X = 560, Y = 610, P = (x, y) => [X + x * s, Y - y * s], st = c.on(2), nor = c.on(1, 1, 2), R = c.t < c.at(2) ? 475 : 475 + 75 * c.p(2, 0, 1), F = feet(R, 0), G = [201, 76];
    ui.rect(70, 170, 990, 860, { a: 1, sh: 1 }); ui.text(100, 215, 'Vu de dessus, à 48°', { size: 26, w: 'd', fill: C.soft });
    const tri = (f, col, a, dash) => { ui.poly(f.map(q => P(...q)), { close: 1, a, c: col, w: 5, fill: col, fo: .07, dash }); f.forEach(q => { const z = P(...q); ui.circle(z[0], z[1], 13, { a, c: '#fff', w: 3, fill: col }); }); };
    tri(F, C.blue, 1 - .75 * nor); if (nor > .01) tri(feet(475, 1), C.red, nor, '12 9');
    ui.arrow(150, 380, 150, 280, { c: C.soft, w: 6 }); ui.text(172, 338, 'Pôle', { size: 26, w: 'd', fill: C.soft });
    const O = P(0, 0), g = P(...G); ui.circle(O[0], O[1], 9, { c: C.ink, fill: C.ink }); ui.line(O[0], O[1], g[0], g[1], { c: C.soft, w: 3, dash: '8 8' }); ui.circle(g[0], g[1], 17, { c: '#fff', w: 4, fill: C.red });
    ui.tag(g, 850, 300, 'Centre de gravité', { c: C.red, size: 30, sub: 'télescope sur le côté' });
    const f = nor > .5 ? feet(475, 1) : F, e = nor > .5 ? [f[0], f[2]] : [f[0], f[1]], n0 = e[0], d = [e[1][0] - n0[0], e[1][1] - n0[1]], L = Math.hypot(...d), t = ((G[0] - n0[0]) * d[0] + (G[1] - n0[1]) * d[1]) / L / L, h = [n0[0] + d[0] * t, n0[1] + d[1] * t], H = P(...h);
    const arm = Math.hypot(h[0] - G[0], h[1] - G[1]); ui.arrow(g[0], g[1], H[0], H[1], { c: C.orange, w: 6, both: 1 }); ui.tag([(g[0] + H[0]) / 2, (g[1] + H[1]) / 2], 830, 900, `Reste ${fr(arm)} mm avant l’arête`, { c: C.orange });
    ui.text(100, 1000, nor > .5 ? 'Un pied vers le pôle : à éviter' : 'Un pied à l’opposé du pôle', { size: 27, w: 'b', fill: nor > .5 ? C.red : C.blue });
    ui.text(1120, 205, 'Poussée de côté qui soulève un pied', { size: 29, w: 'b' }); ui.text(1120, 243, '10,7 kg, poussé à 25 cm au-dessus du trépied, tête à 80 cm du sol', { size: 24, fill: C.soft });
    const bar = (y, name, sub, v, col, a, b) => { ui.text(1120, y, name, { a, size: 27, w: 'd' }); ui.text(1120, y + 33, sub, { a, size: 24, fill: C.soft }); const w = 620 * v / 40; ui.rect(1120, y + 50, 620, 40, { a, fill: '#dde3ea', r: 8 }); ui.rect(1120, y + 50, w * b, 40, { a: Math.min(a, b * 4), fill: col, r: 8 }); ui.text(1756, y + 80, `${v} N`, { a: b, size: 30, w: 'b', fill: col }); };
    bar(310, 'Trépied carbone, cercle de 950 mm', '2,3 kg, un pied à l’opposé du pôle', 20, C.orange, c.on(0, 99, 4), c.p(0, 11)); bar(480, 'Le même, un pied vers le pôle', 'à éviter', 9, C.red, c.on(1, 99, 2), c.p(1, 2.5)); bar(650, 'Trépied acier, cercle de 1 100 mm', '6 kg, un pied à l’opposé du pôle', 34, C.green, c.on(2), c.p(2, 2.9));
    const xl = 1120 + 620 * 30 / 40, la = c.on(2, 99, 4.6), g0 = 1120 + 620 * 13 / 40, g1 = 1120 + 620 * 20 / 40, ga = c.on(0, 99, 15); [360, 530, 700].forEach((y, i) => ui.rect(g0, y - 7, g1 - g0, 54, { a: Math.min(ga, c.on(i, 99, [0, 2, 0][i])), fill: 'rgba(192,64,48,.10)', stroke: C.red, sw: 2.5, r: 4 })); ui.text(1120, 786, 'Vent de 40 à 50 km/h : 13 à 20 N', { a: ga, size: 25, w: 'd', fill: C.red }); ui.line(xl, 292, xl, 748, { a: la, c: C.ink, w: 4, dash: '12 8' }); ui.text(1740, 786, 'Critère : 30 N', { a: la, size: 27, w: 'b', anchor: 'end' });
    ui.card(1120, 830, 740, 'Contrôle avant la première nuit', ['Télescope tenu à la main, tourné sur le côté, on tire au peson. Un pied s’allège avant **30 N** : autre trépied, ou lest.'], { a: la, c: C.green });
  },
  // the open points, each with what makes it acceptable or the test that decides
  faibles(c, W, ui) {
    const R = [
      ['Déjà vu : une seule tige M6, sans secours', 'Contrôle : bout à fleur de la barre', 0, 0], ['Frottement en azimut : supposé, de 0,06 à 0,12', 'Peson : 14 N au moins, à 0,5 m du centre', 0, 2.2], ['Azimut, au changement de sens : environ 16′ perdues', 'Toujours finir dans le même sens', 0, 4.5], ['Raideur : 20 à 40 % sous l’objectif', 'Comparateur, sous une charge connue', 0, 6.4],
      ['Rondelles Belleville guidées par le filet', 'Course entière à la main, sans point dur', 1, 0], ['Acier dans l’aluminium, sous la rosée', 'Vis zinguées, vis pointeau noires, base à l’abri', 2, .4]];
    ui.rect(70, 180, 1780, 850, { sh: 1 }); ui.rect(70, 180, 1780, 66, { fill: '#e3e8ee', r: 12 }); ui.text(150, 224, 'Ce qui reste discutable', { size: 28, w: 'b' }); ui.text(1080, 224, 'Ce qui le rend acceptable, ou qui tranche', { size: 28, w: 'b' });
    R.forEach((r, i) => { const y = 246 + i * 130, a = c.on(r[2], 99, r[3]); ui.group(a, () => { if (i) ui.line(95, y, 1825, y, { c: C.line, w: 1.6 }); ui.num(112, y + 65, i + 1, { c: C.orange, r: 23 }); ui.text(160, y + 74, r[0], { size: 29, w: 'd' }); ui.arrow(985, y + 65, 1050, y + 65, { c: C.dim, w: 5 }); ui.text(1080, y + 74, r[1], { size: 29, fill: C.green, w: 'd' }); }); });
  },
  // the faults that were found, before and after
  relectures(c, W, ui) {
    const R = [['Vis pointeau trop courtes', 'M8 x 16 : rien pour le contre-écrou', 'M8 x 20 : 4,4 à 4,9 mm de filet', 0], ['Trou de trépied dans le bord', '1,4 mm du bord', '10,5 mm du bord', 0], ['Vis de pied en butée au fond', '14,6 mm de vis pour 10 à 13 mm de filet', '10,6 mm de vis pour 11,5 mm de filet', 0], ['Pile de la molette trop haute', '22,4 mm pour une fenêtre de 22,3', '22,5 mm pour une fenêtre de 23,4', 0],
      ['Frottement oublié sous les rondelles', 'acier sur aluminium, non compté', 'un disque de toile sous chacune', 1], ['Molette contre l’étrier', '0,08 mm de jeu', 'chanfrein de 1 mm : 0,4 à 0,6 mm', 1], ['Pointes de l’étrier détendues au montage', 'jusqu’à la moitié de leur force', 'reprises en dernier, à 0,7 N·m', 1], ['Embout d’azimut qui roule', '20° autour de sa vis : 5′ perdues', 'une bague imprimée dessous : 1′ au plus', 2]];
    const y0 = 176; ui.rect(70, y0, 1780, 744, { sh: 1 }); ui.rect(70, y0, 1780, 62, { fill: '#e3e8ee', r: 12 }); [['Défaut', 150], ['Avant', 780], ['Après', 1330]].forEach(q => ui.text(q[1], y0 + 42, q[0], { size: 27, w: 'b' }));
    const col = [C.soft, C.blue, C.orange]; R.forEach((r, i) => { const y = y0 + 62 + i * 85, k = r[3], a = c.on(k, 99, [.3 + i * 1.3, [4.6, 7, 9.1][i - 4], 3.2][k]); ui.group(a, () => { if (i) ui.line(95, y, 1825, y, { c: i === 4 || i === 7 ? col[k] : C.line, w: i === 4 || i === 7 ? 3 : 1.6 }); ui.num(112, y + 42, i + 1, { c: col[k], r: 21 }); ui.text(152, y + 52, r[0], { size: 27, w: 'd', max: 0 }); ui.text(780, y + 52, r[1], { size: 26, fill: C.red }); ui.text(1330, y + 52, r[2], { size: 26, fill: C.green, w: 'd' }); }); });
    ui.group(c.on(0), () => { ui.circle(100, 965, 11, { c: C.soft, fill: C.soft }); ui.text(122, 974, 'Quatre relectures par IA', { size: 25 }); }); ui.group(c.on(1), () => { ui.circle(445, 965, 11, { c: C.blue, fill: C.blue }); ui.text(467, 974, 'Recalcul fait pour cette vidéo', { size: 25 }); }); ui.group(c.on(2), () => { ui.circle(850, 965, 11, { c: C.orange, fill: C.orange }); ui.text(872, 974, 'Vu par le propriétaire', { size: 25 }); });
    ui.chip(1850, 976, 'Personne d’extérieur n’a encore relu cette base', { a: c.on(2, 99, 5.6), c: C.red, size: 27, anchor: 'end' });
  },
  // the tests, in their order, each with its figure
  essais(c, W, ui) {
    const R = [['Pièces : planéité, filets', 'Filets à la main. Cale de 0,1 mm refusée sous les plateaux, sur une plaque de verre', 0, 4.4], ['Frottement en azimut', '14 N au moins, à 0,5 m du centre (18 à 37 N attendus)', 0, 6.4], ['Course entière des deux axes', 'Aucun point dur, aucun jeu au bout du plateau', 0, 7.7], ['Charge au-dessus de la base', '1,5 fois le poids du télescope et de la monture', 1, .9], ['Charge sur le côté', '45 N·m : 7,6 kg à 0,6 m, base vissée sur un établi, personne dessous. Retour à 0,03 mm', 1, 4.4], ['Raideur, au comparateur', 'Sous 45 N·m, à 300 mm du pivot, est et ouest : 0,3 à 0,4 mm. Refus au-delà de 0,45', 2, .4], ['Basculement du trépied', '30 N au peson, avec le vrai télescope tenu à la main', 2, 2.5]];
    const y0 = 180, last = R.filter(r => c.t > c.at(r[2]) + r[3]).length - 1; ui.rect(70, y0, 1780, 780, { sh: 1 });
    R.forEach((r, i) => { const y = y0 + 6 + i * 110, a = c.on(r[2], 99, r[3]); ui.group(.3 * c.on(0, 99, .2 + i * .15) * (1 - a), () => { ui.num(122, y + 55, i + 1, { c: C.soft, r: 26 }); ui.text(175, y + 65, r[0], { size: 30, w: 'b' }); }); ui.group(a, () => { if (i === last) ui.rect(78, y + 5, 1764, 100, { fill: '#fdf3df', r: 10 }); if (i) ui.line(95, y, 1825, y, { c: C.line, w: 1.6 }); ui.num(122, y + 55, i + 1, { c: i === 4 ? C.red : C.wheel, r: 26 }); ui.text(175, y + 65, r[0], { size: 30, w: 'b' }); ui.text(730, y + 65, r[1], { size: 27 }); }); });
    ui.chip(1000, 1015, 'De nouveau après un transport : serrages et frottement', { a: c.on(2, 99, 6.5), c: C.wheel, size: 25, anchor: 'middle' }); ui.chip(70, 1015, 'Arrêt au premier échec', { a: c.on(0, 0, 1.8), c: C.red, size: 27 }); ui.chip(70, 1015, 'Aucun télescope avant l’essai 5', { a: c.on(1, 99, 4.8), c: C.red, size: 27 }); ui.text(1850, 1015, '5 et 6 : critères proposés', { a: c.on(1, 99, 4.8), size: 25, fill: C.soft, anchor: 'end' });
  },
};
