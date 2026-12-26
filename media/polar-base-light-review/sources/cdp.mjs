// Chrome without a window, driven through its debugging port. Google Chrome and Node 22 or later, nothing to install
import { spawn } from 'child_process'; import fs from 'fs';
export async function chrome(port, tmp) {
  const prof = fs.mkdtempSync(tmp.replace(/\/$/, '') + '/review-chrome-'), p = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${prof}`, '--no-first-run', '--no-default-browser-check', '--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1920,1080', 'about:blank'], { stdio: 'ignore' });
  let ws; for (let i = 0; i < 100 && !ws; i++) { try { const q = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(x => x.type === 'page'); if (q) ws = new WebSocket(q.webSocketDebuggerUrl); } catch { } if (!ws) await new Promise(r => setTimeout(r, 150)); }
  if (!ws) { p.kill(); throw new Error('Chrome did not start'); } await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; }); let id = 0; const w = new Map(), ev = [];
  ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id) { const [a, b] = w.get(d.id); w.delete(d.id); d.error ? b(new Error(JSON.stringify(d.error))) : a(d.result); } else ev.push(d); };
  const send = (method, params = {}) => new Promise((a, b) => { w.set(++id, [a, b]); ws.send(JSON.stringify({ id, method, params })); });
  const run = async e => { const r = await send('Runtime.evaluate', { expression: e, awaitPromise: true, returnByValue: true }); if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text); return r.result.value; };
  return { send, run, ev, close: () => { p.kill(); setTimeout(() => { try { fs.rmSync(prof, { recursive: true, force: true }); } catch { } }, 300); } };
}
