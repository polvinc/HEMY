// node export_mount.mjs MODEL3D.js OUT.json : mount v2.0 and telescope, from the 3D model of the slides (media/presentation-film/slides/model3d.js)
// Only what is seen from outside. Units of the source: 100 mm. Bodies: f foot, r turns in RA, d turns in DEC, t tripod
import fs from 'fs';
const [src, out] = process.argv.slice(2); globalThis.window = {}; (0, eval)(fs.readFileSync(src, 'utf8')); const Q = window.MODEL3D, bin = Buffer.from(Q.bin, 'base64');
const INNER = new Set(['frein', 'ad', 'dec', 'elec', 'usb', 'cables']), TOP = new Set(['B02', 'gps', 'wifi', 'sma', 's11']);
const L = Q.objects.filter(o => o.g === 'ota' || o.g === 'trip' || (o.g === 'v20' && (!INNER.has(o.n.split('.')[0]) || TOP.has(o.k)) && !(o.k === 'vixen' || (o.n.split('.')[0] === 'pied' && o.k === 's08'))));
const use = [...new Set(L.map(o => o.m))], blob = [], heads = []; let n = 0; const add = b => {const p = n; blob.push(b); n += b.length; const q = -n & 3; if (q) {blob.push(Buffer.alloc(q)); n += q;} return p;};
for (const m of use) {const h = Q.meshes[m]; heads.push({...h, p: [add(bin.subarray(h.p[0], h.p[0] + h.v * 6)), add(bin.subarray(h.p[1], h.p[1] + h.v * 4)), add(bin.subarray(h.p[2], h.p[2] + h.i * (h.w ? 4 : 2)))]});}
const objs = L.map(o => ({m: use.indexOf(o.m), t: o.t, x: o.x, g: o.g, s: o.n.split('.')[0], k: o.k}));
for (const x of ['f', 'r', 'd', 't']) {let lo = [9, 9, 9], hi = [-9, -9, -9]; for (const o of objs) if (o.x === x) {const h = heads[o.m]; for (let c = 0; c < 8; c++) {const p = [0, 1, 2].map(i => (c >> i & 1 ? h.b : h.a)[i]); for (let r = 0; r < 3; r++) {const v = o.t[r] * p[0] + o.t[4 + r] * p[1] + o.t[8 + r] * p[2] + o.t[12 + r]; lo[r] = Math.min(lo[r], v); hi[r] = Math.max(hi[r], v);}}} console.log(x, objs.filter(o => o.x === x).length, lo.map(v => v.toFixed(3)), hi.map(v => v.toFixed(3)));}
console.log([...new Set(objs.map(o => o.x + ':' + o.g + ':' + o.s))].join(' ')); const f = objs.filter(o => o.x === 'f'); console.log(f.map(o => o.k + ' z ' + (o.t[14] + Math.min(heads[o.m].a[2] * o.t[10], heads[o.m].b[2] * o.t[10])).toFixed(3)).slice(0, 40).join(', '));
fs.writeFileSync(out, JSON.stringify({mats: Q.mats, meshes: heads, objects: objs, bin: Buffer.concat(blob).toString('base64')})); console.log(objs.length, 'objects', heads.reduce((a, h) => a + h.i / 3, 0), 'triangles', (fs.statSync(out).size / 1e6).toFixed(1), 'MB');
