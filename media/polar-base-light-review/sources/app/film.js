// The film: scenes one after the other, each a pure function of its time. window.seek(seconds), window.FILM
import { world, COL, REAL, BODY } from './world.js';
import { UI, C, width, wrap } from './ui.js';
import * as K from './kin.js';
import * as LIB from './lib.js';
import SCENES from './scenes/index.js';
import { speak } from './speak.js';
const DATA = window.DATA, W = world(document.getElementById('gl'), DATA.model, DATA.mount, DATA.fe, window.SS || 1.5), ui = new UI(document.getElementById('ov'), W);
const LEAD = .5, GAP = .55, GAP0 = .32, TAIL = .7, spoken = s => typeof s === 'string' ? speak(s) : s.v ?? speak(s.t), shown = s => typeof s === 'string' ? s : s.t;
// smooth and always forward through the pairs (Fritsch and Carlson)
function smooth(w) {
  const P = w.filter((p, i) => !i || p[0] > w[i - 1][0] + 1e-6), n = P.length, h = [], m = [], d = []; for (let i = 0; i < n - 1; i++) { h.push(P[i + 1][0] - P[i][0]); m.push((P[i + 1][1] - P[i][1]) / h[i]); }
  for (let i = 0; i < n; i++) d.push(!i ? m[0] : i === n - 1 ? m[n - 2] : m[i - 1] * m[i] <= 0 ? 0 : 3 * (h[i - 1] + h[i]) / ((2 * h[i] + h[i - 1]) / m[i - 1] + (h[i] + 2 * h[i - 1]) / m[i]));
  return t => { let i = 0; while (i < n - 2 && t > P[i + 1][0]) i++; const u = (t - P[i][0]) / h[i], a = 1 - u; return P[i][1] * a * a * (1 + 2 * u) + h[i] * d[i] * u * a * a + P[i + 1][1] * u * u * (3 - 2 * u) - h[i] * d[i + 1] * u * u * a; };
}
const guess = s => Math.max(1.2, spoken(s).length * .064), dur = DATA.voice || {};
export const CHAPTERS = LIB.CHAPTERS;
// Two clocks. The drawings were set, word by word, on a first reading of the voice (o: its length). When a sentence is read again, w gives pairs
// [new time, first time] of the same words: the film runs on the new time, the drawings on the first one
const clock = (s, len, gap) => { const say = s.say || [], at = [], en = []; let t = s.lead ?? LEAD; say.forEach((q, i) => { t += (q.wait || 0); at.push(t); t += len(s.id + '.' + i, q); en.push(t); t += q.gap ?? gap; }); return { at, en, T: Math.max(s.min || 0, t - (say.length ? (say.at(-1).gap ?? gap) : 0) + (s.tail ?? TAIL)) }; };
let t0 = 0; const list = SCENES.map(s => { const n = clock(s, (k, q) => dur[k]?.d ?? guess(q), GAP), o = clock(s, (k, q) => dur[k]?.o ?? dur[k]?.d ?? guess(q), GAP0), w = [[0, 0]]; n.at.forEach((a, i) => { w.push([a, o.at[i]]); for (const [x, y] of dur[s.id + '.' + i]?.w || []) w.push([a + x, o.at[i] + y]); w.push([n.en[i], o.en[i]]); }); w.push([n.T, o.T]); const q = { ...s, ...n, d: o, warp: smooth(w), t0 }; t0 += n.T; return q; });
const total = t0, clamp = x => x < 0 ? 0 : x > 1 ? 1 : x;
function ctx(s, t) { return { t, T: s.T, at: i => s.at[i] ?? s.T, end: i => s.en[i] ?? s.T,
  p: (i, delay = 0, d = .8) => K.ease((t - (s.at[i] ?? 1e9) - delay) / d),                                   // 0 -> 1 when sentence i starts
  on: (i, j = 99, delay = 0) => Math.min(K.ease((t - (s.at[i] ?? 1e9) - delay) / .45), j >= s.at.length ? 1 : 1 - K.ease((t - (s.at[j + 1] ?? 1e9) + .1) / .35)),  // visible from sentence i to the end of sentence j
  u: (i, j = i) => clamp((t - (s.at[i] ?? 0)) / Math.max(.1, (s.en[j] ?? s.T) - (s.at[i] ?? 0))),       // 0 -> 1, linear, during sentences i to j
  ease: K.ease, lerp: K.lerp }; }
function frame(s, t) {
  const c = ctx({ ...s, ...s.d }, s.warp(t)); c.now = t; c.len = s.T; ui.begin(); W.used = false; const dr = W.draw; W.draw = q => { W.used = true; dr(q); }; s.draw(c, W, ui); W.draw = dr; if (!W.used) W.blank();
  const ch = CHAPTERS[s.ch]; if (!s.bare) { LIB.chrome(ui, s, c, ch); }
  const f = Math.min(1, t / .3, (s.T - t) / .3), k = s.cut ? 1 : K.ease(clamp(f)); if (k < 1) ui.raw(`<rect width='1920' height='1080' fill='#eef1f4' opacity='${(1 - k).toFixed(3)}'/>`);
  LIB.progress(ui, list, s, t, total); ui.end();
}
window.seek = t => { let i = list.findIndex(s => t < s.t0 + s.T); if (i < 0) i = list.length - 1; frame(list[i], Math.min(list[i].T - 1e-3, t - list[i].t0)); return list[i].id; };
window.scene = (id, t) => { const s = list.find(q => q.id === id); if (!s) throw new Error('no scene ' + id); frame(s, t); return s.T; };
window.FILM = { total, list: list.map(s => ({ id: s.id, ch: s.ch, title: s.title, t0: s.t0, T: s.T, at: s.at, en: s.en, say: (s.say || []).map(q => ({ t: shown(q), v: spoken(q) })) })), chapters: CHAPTERS };
let sig = 0; const hash = s => { let h = 5381; for (let i = 0; i < s.length; i++) h = (h * 33 ^ s.charCodeAt(i)) >>> 0; return h; };
window.SIGN = () => hash(document.getElementById('ov').innerHTML) + ':' + (W.used ? W.sign : 0);        // same value = same picture
window.W = W; document.fonts.load('500 20px "Avenir Next"').then(() => { window.READY = true; });
