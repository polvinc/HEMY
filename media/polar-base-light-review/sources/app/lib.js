// Shared by all scenes: chapters, frame of the page, usual cameras, small drawings
import { C, width } from './ui.js';
import * as K from './kin.js';
export { C, K };
export { REAL, BODY, COL } from "./world.js";
export const CHAPTERS = ['Objet', 'Charges', 'Architecture', 'Altitude', 'Azimut', 'Résistance', 'Raideur et précision', 'Moteurs', 'Fabrication', 'Points faibles et essais'].map((t, n) => ({ n, t }));
// number written the French way
export const fr = (v, d = 0) => (v < 0 && Math.abs(v) >= .5 * 10 ** -d ? '−' : '') + Math.abs(v).toFixed(d).replace('.', ',').replace(/\B(?=(\d{3})+(?!\d))(?<!,\d*)/g, '\u202f');
export function chrome(ui, s, c, ch) {
  ui.text(70, 74, `${ch.n ? ch.n + '  ·  ' : ''}${ch.t}`, { size: 23, w: 'd', fill: C.blue, ls: .4 }); ui.text(70, 124, s.title, { size: 43, w: 'b' });
  const t = 'Calculé, jamais construit', w = width(t, 20, 'd') + 26; ui.rect(1850 - w, 50, w, 34, { fill: '#fff', stroke: C.red, sw: 2, r: 8 }); ui.text(1850 - w / 2, 74, t, { size: 20, w: 'd', fill: C.red, anchor: 'middle' });
}
export function progress(ui, list, s, t, total) { const y = 1072, g = 6, W = 1920 - 140 - g * 9; let x = 70; for (let n = 0; n < CHAPTERS.length; n++) { const L = list.filter(q => q.ch === n); if (!L.length) continue; const a = L[0].t0, d = L.at(-1).t0 + L.at(-1).T - a, w = W * d / total, now = s.t0 + t; ui.rect(x, y, w, 4, { fill: '#c9d1da', r: 2 }); const k = Math.max(0, Math.min(1, (now - a) / d)); if (k > 0) ui.rect(x, y, w * k, 4, { fill: C.blue, r: 2 }); x += w + g; } }
// usual views
export const CAM = {
  hero: { at: [0, -8, 50], az: -38, el: 24, h: 235, lens: 14 }, side: { at: [0, -14, 56], az: 90, el: 0, h: 190, lens: 6 }, top: { at: [0, -6, 20], az: 0, el: 89.9, h: 190, lens: 6 },
};
// ---- the machined parts, moved apart. k: 0 closed, 1 open
export function explode(p, k = 1) {
  const n = p.name, east = / east|E yoke/.test(n), o = n.startsWith('PL-B01') ? [0, 0, -22] : n.startsWith('PL-B03') ? [east ? 62 : -62, 0, 18] : n.startsWith('PL-B04') ? [0, 0, 62] : n.startsWith('PL-B05') ? [0, -62, 14] : n.startsWith('PL-B06') ? [0, -42, 74] : [0, 0, 0];
  return o.map(v => v * k);
}
