// node say.mjs OUT.json : the sentences of the film as the voice reads them, {"scene.0": "...", ...}
import fs from 'fs'; import { SCRIPT } from './app/script.js'; import { speak } from './app/speak.js';
const o = {}; for (const s of SCRIPT) s.say.forEach((q, i) => { o[s.id + '.' + i] = typeof q === 'string' ? speak(q) : q.v ?? speak(q.t); });
fs.writeFileSync(process.argv[2], JSON.stringify(o, null, 1)); console.log(Object.keys(o).length, 'sentences,', Object.values(o).join('').length, 'characters');
