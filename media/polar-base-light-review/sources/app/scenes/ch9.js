// Chapter 9: decision
import { C, K, fr, REAL, CAM } from '../lib.js';
export default {
  // requirement, calculation, verdict
  synthese(c, W, ui) {
    const G = C.green, O = C.orange, R = [['', 'Calculé', 'Limite ou objectif', 'Avis'],
      ['Aluminium, avec la rafale', 'environ 71 MPa', '240 à 276 MPa', '{green:Facteur 3 à 4}'], ['Tige M6, avec la flexion', 'environ 150 MPa', '640 MPa', '{green:Facteur 4}'], ['Vis d’azimut, en bout de course', 'proche de sa limite', '', '{orange:Rester près du milieu}'], ['Pointes du pivot', '718 N', '1 000 N de serrage', '{orange:Marge de 1,4}'], ['Ressorts contre la traction', '271 à 295 N', '386 N', '{orange:Marge de 1,3 à 1,4}'],
      ['Raideur à la bride, à 48°', '35 000 à 40 000 N·m/rad', '50 000 N·m/rad', '{orange:Non tenu, admis ?}'], ['Souplesse face à un réducteur', '5 à 6″ par N·m', '13 à 21″ (catalogue)', '{green:Base sans doute plus raide}'], ['Azimut, au changement de sens', 'environ 16′ perdues', '', '{orange:Finir dans le même sens}'], ['Frottement en azimut', '9 à 18 N·m', '7 N·m', '{orange:1,3 au moins, à mesurer}'], ['Frottement, raideur, tenue des serrages', 'valeurs réelles inconnues', '', '{red:À essayer}']];
    const at = [0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 2], dl = [0, 1.3, 2.6, 3.9, 7, 9.6, 0, 2, 5.4, 11.1, 0];
    ui.table(70, 185, [560, 400, 400, 420], R, { size: 28, rh: 73, al: i => c.on(at[i], 99, dl[i]), hl: c.t > c.at(1) + 11.4 && c.t < c.at(2) ? 9 : -1 });
    ui.chip(70, 1036, 'Tout est calculé. Rien n’est mesuré', { a: c.on(0), c: C.red, size: 26 }); ui.chip(1850, 1036, 'Marges : avec clé dynamométrique et filets graissés', { a: c.on(0, 99, 10.8), c: C.orange, size: 26, anchor: 'end' });
  },
  // three possible answers, and the conditions
  decision(c, W, ui) {
    W.draw({ lat: 48, az: 0, show: p => !p.kit, cam: { ...CAM.hero, az: -38 + c.t * 1.2, h: 250, shift: [-560, 40] } });
    const L = [['Accepté, pour un seul prototype', 'Essais dans l’ordre, puis nouvelle revue avec les mesures', C.green], ['Accepté avec réserves', 'Lesquelles : pièce, chiffre, essai de plus', C.orange], ['Refusé', 'Quelle pièce ou quel chiffre vous arrête', C.red]];
    L.forEach((q, i) => { const a = c.on(i ? 2 : 0, 99, i ? (i - 1) * .25 : 2), y = 185 + i * 128; ui.group(a, () => { ui.rect(860, y, 990, 110, { sh: 1 }); ui.rect(884, y + 32, 46, 46, { fill: '#fff', stroke: q[2], sw: 5, r: 8 }); ui.text(960, y + 48, q[0], { size: 31, w: 'b', fill: q[2] }); ui.text(960, y + 86, q[1], { size: 25, fill: C.soft }); }); });
    ui.card(860, 600, 990, 'Conditions', ['**1.** Un seul jeu de pièces', '**2.** Les essais faits dans l’ordre, arrêtés au premier échec', '**3.** Aucun télescope avant l’essai de charge sur le côté'], { a: c.on(1), c: C.blue, size: 29, ts: 31, al: [1.3, 2.7, 4.3].map(d => c.on(1, 99, d)) });
    ui.text(860, 940, 'Plans, modèle et calculs', { a: c.on(2, 99, 3.7), size: 27, w: 'd' }); ui.text(860, 978, 'upgrades/polar-base-light', { a: c.on(2, 99, 3.7), size: 27, fill: C.blue, w: 'd' });
  },
  // sources
  fin(c, W, ui) {
    ui.text(960, 330, 'Polar Base Light', { size: 72, w: 'b', anchor: 'middle' }); ui.text(960, 395, 'Revue de conception, 26 décembre 2026', { size: 32, anchor: 'middle', fill: C.soft });
    ui.rect(560, 455, 800, 74, { fill: '#fff', stroke: C.red, sw: 3 }); ui.text(960, 503, 'Calculé, jamais construit ni essayé', { size: 33, w: 'b', fill: C.red, anchor: 'middle' });
    const L = ['Images : modèle 3D de la base, déformées par éléments finis (CalculiX)', 'Voix de synthèse : Kyutai TTS 1.6B, voix 5790 du corpus CML-TTS (CC-BY 4.0)', 'Pages et calculs : upgrades/polar-base-light, dans le dépôt HEMY', 'À faire vérifier par une personne qualifiée avant toute fabrication']; L.forEach((l, i) => ui.text(960, 620 + i * 56, l, { size: 29, anchor: 'middle', fill: i === 3 ? C.ink : C.soft, w: i === 3 ? 'b' : 'm' }));
  },
};
