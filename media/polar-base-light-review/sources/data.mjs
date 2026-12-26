// node data.mjs OUT/data.js MODEL.json MOUNT.json [FE.json] [VOICE.json] : all that the page needs, in one file
import fs from 'fs'; const [out, model, mount, fe, voice] = process.argv.slice(2), r = f => f && fs.existsSync(f) ? fs.readFileSync(f, 'utf8') : 'null';
fs.writeFileSync(out, `window.DATA={model:${r(model)},mount:${r(mount)},fe:${r(fe)},voice:${r(voice)}};`); console.log((fs.statSync(out).size / 1e6).toFixed(1), 'MB');
