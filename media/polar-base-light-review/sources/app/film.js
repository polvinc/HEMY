// The film: scenes one after the other, each a pure function of its time. window.seek(seconds), window.FILM
import { world, COL, REAL, BODY } from './world.js';
import { UI, C, width, wrap } from './ui.js';
import * as K from './kin.js';
import * as LIB from './lib.js';
import SCENES from './scenes/index.js';
import { speak } from './speak.js';
const DATA = window.DATA, W = world(document.getElementById('gl'), DATA.model, DATA.mount, DATA.fe, window.SS || 1.5), ui = new UI(document.getElementById('ov'), W);
const LEAD = .5, GAP = .32, TAIL = .7, spoken = s => typeof s === 'string' ? speak(s) : s.v ?? speak(s.t), shown = s => typeof s === 'string' ? s : s.t;
const guess = s => Math.max(1.2, spoken(s).length * .064), dur = DATA.voice || {};
export const CHAPTERS = LIB.CHAPTERS;
let t0 = 0; const list = SCENES.map(s => { const say = s.say || [], at = [], en = []; let t = s.lead ?? LEAD; say.forEach((q, i) => { t += (q.wait || 0); at.push(t); const d = dur[s.id + '.' + i]?.d ?? guess(q); t += d; en.push(t); t += q.gap ?? GAP; }); const T = Math.max(s.min || 0, t - (say.length ? (say.at(-1).gap ?? GAP) : 0) + (s.tail ?? TAIL)); const o = { ...s, at, en, T, t0 }; t0 += T; return o; });
const total = t0, clamp = x => x < 0 ? 0 : x > 1 ? 1 : x;
function ctx(s, t) { return { t, T: s.T, at: i => s.at[i] ?? s.T, end: i => s.en[i] ?? s.T,
  p: (i, delay = 0, d = .8) => K.ease((t - (s.at[i] ?? 1e9) - delay) / d),                                   // 0 -> 1 when sentence i starts
  on: (i, j = 99, delay = 0) => Math.min(K.ease((t - (s.at[i] ?? 1e9) - delay) / .45), j >= s.at.length ? 1 : 1 - K.ease((t - (s.at[j + 1] ?? 1e9) + .1) / .35)),  // visible from sentence i to the end of sentence j
  u: (i, j = i) => clamp((t - (s.at[i] ?? 0)) / Math.max(.1, (s.en[j] ?? s.T) - (s.at[i] ?? 0))),       // 0 -> 1, linear, during sentences i to j
  ease: K.ease, lerp: K.lerp }; }
function frame(s, t) {
  const c = ctx(s, t); ui.begin(); W.used = false; const dr = W.draw; W.draw = q => { W.used = true; dr(q); }; s.draw(c, W, ui); W.draw = dr; if (!W.used) W.blank();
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
