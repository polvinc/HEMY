// Shared by all scenes: chapters, frame of the page, usual cameras, small drawings
import { C, width } from './ui.js';
import * as K from './kin.js';
export { C, K };
export { REAL, BODY, COL } from "./world.js";
export const CHAPTERS = [
  { n: 0, t: 'Objet de la revue' }, { n: 1, t: 'Cahier des charges' }, { n: 2, t: 'Architecture' }, { n: 3, t: 'Cinématique' }, { n: 4, t: 'Jeux et liaisons' },
  { n: 5, t: 'Efforts' }, { n: 6, t: 'Déformations et contraintes' }, { n: 7, t: 'Fabrication et montage' }, { n: 8, t: 'Risques et essais' }, { n: 9, t: 'Décision' }];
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
// ---- exploded view: the same offsets as the exploded picture of the pages, world mm at 48 degrees. k: 0 closed, 1 open
const UZ = [0, 0, 1], add = (...L) => L.reduce((a, b) => a.map((v, i) => v + b[i]), [0, 0, 0]), sc = (v, k) => v.map(x => x * k);
export function dirs(lat = 48) { const a = lat * K.D, b = K.strut(lat).lean * K.D; return { u: [0, Math.cos(a), Math.sin(a)], n: [0, -Math.sin(a), Math.cos(a)], w: [0, Math.sin(b), Math.cos(b)], v: [0, Math.cos(b), -Math.sin(b)] }; }
export function explode(p, k = 1, lat = 48) {
  const n = p.name, F = (...q) => q.some(z => n.startsWith(z)), { u, n: nn, w, v } = dirs(lat), up = [0, 0, 62], sx = / (W\d?|west|-1)\b/.test(n) ? -1 : 1; let o = [0, 0, 0];
  const T = (a, b) => add(sc(nn, a), sc(u, b));
  if (F('PL-B01')) o = [0, 0, 0]; else if (F('PL-H01')) o = [0, 0, 26]; else if (F('PL-P03')) o = [0, 0, 20]; else if (F('PL-P15')) o = [0, 0, 14]; else if (F('PL-H02')) o = [0, 0, 92]; else if (F('PL-H09')) o = [0, 0, 62]; else if (n === 'PL-H11 Washers M6 rod end') o = [0, 0, 30]; else if (n === 'PL-H11 Washer M6 on the rod end') o = [0, 0, 78];
  else if (F('PL-B02')) o = [0, 0, 48]; else if (n === 'PL-H13 PTFE cloth') o = [0, 0, 30]; else if (F('PL-H13 PTFE disc hold')) o = [0, 0, 64]; else if (F('PL-H04 Washer 18 x')) o = [0, 0, 72]; else if (F('PL-H12 Disc springs hold')) o = [0, 0, 80]; else if (F('PL-H11 Washer M6 no')) o = [0, 0, 87]; else if (F('PL-H03', 'PL-H19')) o = [0, 0, 96];
  else if (F('PL-H05')) o = add(T(0, 28), up); else if (F('PL-H06')) o = [sx * 75, 0, 24]; else if (F('PL-B03')) o = [sx * 75, 0, 62];
  else if (/azimuth/i.test(n) && F('PL-H18', 'PL-H15', 'PL-H12', 'PL-H16', 'PL-P02')) o = [-75 + { 'PL-H16 Lock nut M6 azimuth': 36, 'PL-H12 Disc springs 12.5 azimuth': 26, 'PL-H15 Needle bearing azimuth inside': 18, 'PL-H15 Needle bearing azimuth outside': -14, 'PL-H18 Azimuth screw M6 x 40': -30, 'PL-P02 Azimuth knob': -62 }[n], 0, 62];
  else if (F('PL-H07', 'PL-H08')) { const e = F('PL-H07') ? 22 : 34; if (/ bar /.test(n)) { const s = /-1$/.test(n) ? 1 : -1; o = add(T(30, 62), [-s * (e + 6) * -1 * (p.box[0][0] > 0 ? -1 : 1) * s, 0, 62]); } else o = [sx * (75 + e), 0, 62]; }
  else if (F('PL-B04')) o = add(T(0, 62), up); else if (F('PL-B06')) o = add(T(30, 62), up); else if (F('PL-H14')) o = add(T(30, 62), up, sc(w, -20)); else if (F('PL-P05', 'PL-P06')) o = add(T(30, 62), up, sc(w, -24)); else if (F('PL-H11 Washer M6 above')) o = add(T(30, 62), up, sc(w, -17)); else if (F('PL-H10 Nut M6 under')) o = add(T(30, 62), up, sc(w, -10));
  else { const L = [['PL-H15', -14], ['PL-H11 Washer M6 altitude', -7], ['PL-P01', 10], ['PL-H10 Nut M6 altitude 1', 2], ['PL-P04', 22], ['PL-H17', 31], ['PL-H10 Nut M6 altitude 2', 38], ['PL-H12 Disc springs 12.5 altitude', 44], ['PL-H04 Washer 18 altitude', 51], ['PL-H13 PTFE disc', 56], ['PL-H16 Stop', -16], ['PL-B05', 0]].find(q => n.startsWith(q[0])), st = [0, -75, 62]; if (L) o = L[0] === 'PL-B05' || L[0] === 'PL-H16 Stop' ? add(st, sc(w, L[1])) : add(st, sc(v, -70), sc(w, L[1] - 12)); }
  return sc(o, k);
}
// step of build.md in which a part comes in (1 to 11). 0: motor kit
export function step(p) {
  const n = p.name, F = (...q) => q.some(z => n.startsWith(z)); if (p.kit) return 0; if (F('PL-B02', 'PL-B03', 'PL-H06')) return 1; if ((/azimuth/i.test(n) && F('PL-H18', 'PL-H15', 'PL-H12', 'PL-H16', 'PL-P02')) || F('PL-H09')) return 2; if (F('PL-B01', 'PL-H01', 'PL-P03') || n === 'PL-H13 PTFE cloth') return 3; if (F('PL-H03', 'PL-H19', 'PL-H13 PTFE disc hold', 'PL-H04 Washer 18 x', 'PL-H12 Disc springs hold', 'PL-H11 Washer M6 no')) return 4; if (F('PL-H02', 'PL-P15', 'PL-H11 Washers M6 rod', 'PL-H11 Washer M6 on')) return 5;
  if (F('PL-B05') || (/yoke/.test(n) && F('PL-H07', 'PL-H08'))) return 6; if (F('PL-B06', 'PL-H14', 'PL-P05', 'PL-P06', 'PL-H10 Nut M6 under', 'PL-H11 Washer M6 above')) return 7; if (F('PL-H16 Stop') || (/altitude/.test(n) && !F('PL-P04', 'PL-H17', 'PL-H10 Nut M6 altitude 2'))) return 8; if (F('PL-P04', 'PL-H17', 'PL-H10 Nut M6 altitude 2')) return 9; if (F('PL-B04', 'PL-H05')) return 10; return 11;
}
