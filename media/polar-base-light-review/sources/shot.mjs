// node shot.mjs PAGE_DIR OUT_DIR id:seconds ... | all : still pictures of the film, to check a scene. "all" takes the middle of every sentence
import fs from 'fs'; import path from 'path'; import { chrome } from './cdp.mjs';
const [dir, out, ...L] = process.argv.slice(2), port = 9600 + (process.pid % 300), c = await chrome(port, process.env.TMPDIR || '/tmp'); fs.mkdirSync(out, { recursive: true });
try {
  await c.send('Page.enable'); await c.send('Runtime.enable'); await c.send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: 1, mobile: false }); await c.send('Page.navigate', { url: 'file://' + path.resolve(dir) + '/index.html' });
  for (let i = 0; i < 200 && !(await c.run('!!window.READY').catch(() => false)); i++) { await new Promise(r => setTimeout(r, 150)); const e = c.ev.find(q => q.method === 'Runtime.exceptionThrown'); if (e) throw new Error(e.params.exceptionDetails.exception?.description || e.params.exceptionDetails.text); }
  const film = JSON.parse(await c.run('JSON.stringify(window.FILM)')); let q = [];
  for (const a of L) { const [id, t] = a.split(':'); for (const s of film.list) if (a === 'all' || s.id === id || (id.endsWith('*') && s.id.startsWith(id.slice(0, -1)))) { if (t !== undefined) q.push([s.id, +t]); else if (s.at.length) s.at.forEach((x, i) => q.push([s.id, (s.en[i] - .08)])); else q.push([s.id, s.T * .6]); } }
  const small = process.env.SMALL ? +process.env.SMALL : 1; let n = 0, ms = 0;
  for (const [id, t] of q) { const a = Date.now(); await c.run(`window.scene(${JSON.stringify(id)},${t})`); const r = await c.send('Page.captureScreenshot', { format: 'jpeg', quality: 88, clip: { x: 0, y: 0, width: 1920, height: 1080, scale: small } }); ms += Date.now() - a; const f = `${out}/${id}_${t.toFixed(1).padStart(5, '0')}.jpg`; fs.writeFileSync(f, Buffer.from(r.data, 'base64')); if (q.length < 40) console.log(f); n++; }
  console.log(n, 'pictures,', Math.round(ms / n), 'ms each; film', film.total.toFixed(1), 's'); const bad = c.ev.filter(e => e.method === 'Runtime.exceptionThrown' || (e.method === 'Runtime.consoleAPICalled' && ['error', 'warning'].includes(e.params.type))); for (const b of bad.slice(0, 6)) console.log('!!', JSON.stringify(b.params.exceptionDetails?.exception?.description || b.params.args?.map(x => x.value)).slice(0, 700));
} finally { c.close(); }
