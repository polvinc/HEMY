// 3D pictures of the review film. Every frame is a pure function of its state: W.draw({...}) sets everything again.
import * as T from 'three';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { LineSegments2 } from 'three/examples/jsm/lines/LineSegments2.js';
import { LineSegmentsGeometry } from 'three/examples/jsm/lines/LineSegmentsGeometry.js';
import { LineMaterial } from 'three/examples/jsm/lines/LineMaterial.js';
import * as K from './kin.js';
const { D, P } = K, V3 = T.Vector3, M4 = T.Matrix4;
export const bytes = s => { const r = atob(s), b = new Uint8Array(r.length); for (let i = 0; i < r.length; i++) b[i] = r.charCodeAt(i); return b.buffer; };
const f32 = s => new Float32Array(bytes(s)), u32 = s => new Uint32Array(bytes(s));
const tr = (x, y, z) => new M4().makeTranslation(x, y, z), rx = a => new M4().makeRotationX(a * D), ry = a => new M4().makeRotationY(a * D), rz = a => new M4().makeRotationZ(a * D);
const mul = (...L) => L.reduce((a, b) => a.multiply(b), new M4());
const basis = (x, y, z, o) => new M4().makeBasis(new V3(...x), new V3(...y), new V3(...z)).setPosition(...o);
export const frameT = lat => { const c = Math.cos(lat * D), s = Math.sin(lat * D); return basis([-1, 0, 0], [0, -s, c], [0, c, s], [0, P.Y_P, P.Z_P]); };
// colours: one for each rigid body
export const COL = { fix: '#a9b1ba', nut: '#c9535a', az: '#7fb48a', azs: '#2f62bd', tilt: '#e0805c', yoke: '#a48fd0', rod: '#d9a52f', wheel: '#2f62bd', pinion: '#e07b28', pulley: '#e07b28', steel: '#8b939c', spring: '#c06a1e', brass: '#cfa646', cloth: '#8a6d45' };
const is = (...q) => new RegExp('^PL-(' + q.join('|') + ')\\b');
const SPRING = is('H12', 'H25'), BEARING = is('H15', 'H23', 'H27', 'H29', 'H30', 'H36', 'H24', 'H40'), CLOTH = is('H13'), MOTOR = is('K01'), BELT = is('K03', 'K24'), BRACKET = is('K21', 'K23'), SMALL = is('K02', 'K25'), WHEELS = is('H37', 'H41'), ALU = is('B\\d\\d'), PRINT = is('P\\d\\d');
export const REAL = p => { const n = p.name; return ALU.test(n) ? '#c9ced5' : PRINT.test(n) ? '#e08a2a' : WHEELS.test(n) ? '#2b5cb0' : SPRING.test(n) ? COL.spring : CLOTH.test(n) ? COL.cloth : BEARING.test(n) || SMALL.test(n) ? COL.brass : MOTOR.test(n) ? '#2d3138' : BELT.test(n) ? '#17191c' : BRACKET.test(n) ? '#2f9a72' : COL.steel; };
export const BODY = p => { const n = p.name; return SPRING.test(n) ? COL.spring : BEARING.test(n) ? '#e3c77c' : CLOTH.test(n) ? COL.cloth : MOTOR.test(n) ? '#3a4048' : BELT.test(n) ? '#17191c' : BRACKET.test(n) ? '#2f9a72' : /^PL-[HK]/.test(n) && ['fix', 'az', 'tilt', 'yoke'].includes(p.body) ? COL.steel : COL[p.body]; };

export function world(canvas, model, mount, fes, SS = 2) {
  K.load(model.par);
  const R = new T.WebGLRenderer({ canvas, antialias: true, alpha: true, stencil: true, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
  R.setPixelRatio(SS); R.setSize(1920, 1080, false); R.localClippingEnabled = true; R.toneMapping = T.NoToneMapping; R.shadowMap.enabled = true; R.shadowMap.type = T.PCFShadowMap; R.sortObjects = true; R.setClearColor(0, 0);
  const S = new T.Scene(), persp = new T.PerspectiveCamera(20, 16 / 9, 10, 9000); persp.up.set(0, 0, 1); let cam = persp;
  const pm = new T.PMREMGenerator(R); S.environment = pm.fromScene(new RoomEnvironment(), .04).texture; S.environmentRotation.set(Math.PI / 2, 0, 0); S.environmentIntensity = .5;
  const key = new T.DirectionalLight(0xffffff, 1.45), fill = new T.DirectionalLight(0xdfe8ff, .6), back = new T.DirectionalLight(0xffffff, .6); S.add(key, key.target, fill, fill.target, back, back.target);
  key.castShadow = true; key.shadow.mapSize.set(4096, 4096); key.shadow.bias = -.0004; key.shadow.normalBias = .25; key.shadow.radius = 5;
  const bodies = {}; for (const b of ['fix', 'nut', 'az', 'azs', 'tilt', 'yoke', 'rod', 'wheel', 'pinion', 'pulley', 'mf', 'mr', 'md', 'free']) { const g = new T.Group(); g.matrixAutoUpdate = false; bodies[b] = g; S.add(g); }
  const plane = new T.Plane(new V3(-1, 0, 0), 0), planes = [plane], INK = new T.Color('#1b2530');
  const mat = {}, getMat = (c, o, cut) => { const k = c + '|' + o.toFixed(2) + '|' + cut; return mat[k] ||= new T.MeshStandardMaterial({ color: c, metalness: .08, roughness: .55, transparent: o < .995, opacity: o, depthWrite: o > .5, side: cut ? T.DoubleSide : T.FrontSide, clippingPlanes: cut ? planes : null, clipShadows: true, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 }); };
  const lmat = {}, getLine = (c, w, o, cut) => { const k = [c, w, o.toFixed(2), cut].join('|'); if (lmat[k]) return lmat[k]; const m = lmat[k] = new LineMaterial({ color: new T.Color(c), linewidth: w * SS, transparent: true, opacity: o, clippingPlanes: cut ? planes : null }); m.resolution.set(1920 * SS, 1080 * SS); return m; };
  const st = side => new T.MeshBasicMaterial({ colorWrite: false, depthWrite: false, depthTest: false, side, clippingPlanes: planes, stencilWrite: true, stencilFunc: T.AlwaysStencilFunc, ...(side === T.BackSide ? { stencilFail: T.IncrementWrapStencilOp, stencilZFail: T.IncrementWrapStencilOp, stencilZPass: T.IncrementWrapStencilOp } : { stencilFail: T.DecrementWrapStencilOp, stencilZFail: T.DecrementWrapStencilOp, stencilZPass: T.DecrementWrapStencilOp }) }), sB = st(T.BackSide), sF = st(T.FrontSide);
  const capGeo = new T.PlaneGeometry(900, 900), capMat = {}, getCap = (c, h, o) => capMat[c + h + o.toFixed(2)] ||= new T.ShaderMaterial({ uniforms: { c: { value: new T.Color(c) }, h: { value: h }, s: { value: SS }, o: { value: o } }, vertexShader: 'void main(){gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: 'uniform vec3 c;uniform float h;uniform float s;uniform float o;void main(){vec2 p=gl_FragCoord.xy/s;float q=h<.5?1.:(h<1.5?mod(p.x+p.y,11.):(h<2.5?mod(p.x-p.y+4000.,11.):mod(p.x+p.y,7.)));float e=h<.5?0.:1.-smoothstep(.9,1.7,abs(q-2.));vec3 k=mix(c,vec3(1.),.30);gl_FragColor=vec4(mix(k,c*.42,e*.75),o);\n#include <colorspace_fragment>\n}', polygonOffset: true, polygonOffsetFactor: 1.5, polygonOffsetUnits: 4, stencilWrite: true, stencilRef: 0, stencilFunc: T.NotEqualStencilFunc, stencilFail: T.ReplaceStencilOp, stencilZFail: T.ReplaceStencilOp, stencilZPass: T.ReplaceStencilOp, side: T.DoubleSide });
  const parts = model.parts.map((q, i) => {
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(f32(q.v), 3)); g.setAttribute('normal', new T.BufferAttribute(f32(q.n), 3)); g.setIndex(new T.BufferAttribute(u32(q.i), 1)); g.computeBoundingSphere(); g.computeBoundingBox();
    const m = new T.Mesh(g, getMat('#cccccc', 1, false)); m.castShadow = m.receiveShadow = true; const mk = a => { const l = new LineSegmentsGeometry(); l.setPositions(a); return new LineSegments2(l, getLine('#1b2530', 1.1, .85, false)); };
    const h = new T.Group(); h.matrixAutoUpdate = false; h.add(m); const e = f32(q.e), el = e.length ? mk(e) : null, hl = q.h ? mk(f32(q.h)) : null; if (el) h.add(el); if (hl) h.add(hl);
    const b = new T.Mesh(g, sB), f = new T.Mesh(g, sF), c = new T.Mesh(capGeo, getCap('#cccccc', 1, 1)); c.matrixAutoUpdate = false; c.onAfterRender = r => r.clearStencil(); h.add(b, f); S.add(c); [b, f, c].forEach(z => { z.visible = false; z.castShadow = false; });
    const ol = new LineSegments2(new LineSegmentsGeometry(), getLine('#10161d', 2.2, 1, false)); ol.visible = false; ol.frustumCulled = false; ol.renderOrder = 320; h.add(ol); bodies[q.body].add(h); return { ol, pos: g.attributes.position.array, ix: g.index.array, ...q, v: 0, n: 0, i: 0, e: 0, h: 0, id: q.name.split(' ')[0], idx: i, g, m, el, hl, grp: h, sb: b, sf: f, cap: c };
  });
  // ---- mount v2.0 and telescope, units of 100 mm
  const mparts = []; if (mount) { const buf = bytes(mount.bin), mm = mount.mats.map(m => ({ c: new T.Color(m[0], m[1], m[2]), me: m[3], r: m[4] }));
    const geo = mount.meshes.map(h => { const g = new T.BufferGeometry(), q = new Uint16Array(buf, h.p[0], h.v * 3), p = new Float32Array(h.v * 3); for (let i = 0; i < h.v; i++) for (let k = 0; k < 3; k++) p[i * 3 + k] = h.a[k] + q[i * 3 + k] / 65535 * (h.b[k] - h.a[k]); g.setAttribute('position', new T.BufferAttribute(p, 3)); g.setAttribute('normal', new T.InterleavedBufferAttribute(new T.InterleavedBuffer(new Int8Array(buf, h.p[1], h.v * 4), 4), 3, 0, true)); g.setIndex(new T.BufferAttribute(h.w ? new Uint32Array(buf, h.p[2], h.i) : new Uint16Array(buf, h.p[2], h.i), 1)); let a = 0; h.g.forEach(([x, n], i) => { g.addGroup(a, n, i); a += n; }); return g; });
    const cache = {}; for (const o of mount.objects) { if (o.g === 'trip') continue; const h = mount.meshes[o.m], ms = h.g.map(([x]) => cache[x] ||= new T.MeshStandardMaterial({ color: mm[x].c, metalness: Math.min(.5, mm[x].me), roughness: Math.max(.4, mm[x].r) })), m = new T.Mesh(geo[o.m], ms); m.matrixAutoUpdate = false; m.matrix.copy(mul(new M4().makeScale(100, 100, 100), new M4().fromArray(o.t))); m.castShadow = m.receiveShadow = true; bodies[{ f: 'mf', r: 'mr', d: 'md' }[o.x]].add(m); mparts.push({ m, ms, ota: o.g === 'ota', o }); } }
  const ghost = new T.MeshStandardMaterial({ color: '#8fa0b3', transparent: true, opacity: .13, depthWrite: false, roughness: .8 }), grey = new T.MeshStandardMaterial({ color: '#c4cad1', roughness: .6 });
  // ---- tripod, simple: a head and three legs. One leg away from the pole (south), as build.md asks
  const trip = new T.Group(); S.add(trip); const tm = new T.MeshStandardMaterial({ color: '#4a525c', roughness: .55, metalness: .2 }), tl = new T.MeshStandardMaterial({ color: '#2f353c', roughness: .5 });
  function tripod(R0, H, turn) { trip.clear(); const cy = (r0, r1, h, m) => { const q = new T.Mesh(new T.CylinderGeometry(r0, r1, h, 48), m); q.castShadow = q.receiveShadow = true; return q; }; const h = cy(62, 62, 26, tm); h.rotation.x = Math.PI / 2; h.position.z = -13; trip.add(h); const n = cy(34, 34, 60, tm); n.rotation.x = Math.PI / 2; n.position.z = -56; trip.add(n); for (let i = 0; i < 3; i++) { const a = (-90 + turn + 120 * i) * D, A = new V3(44 * Math.cos(a), 44 * Math.sin(a), -30), B = new V3(R0 * Math.cos(a), R0 * Math.sin(a), -H), q = cy(17, 14, A.distanceTo(B), tl); q.position.copy(A).add(B).multiplyScalar(.5); q.quaternion.setFromUnitVectors(new V3(0, -1, 0), B.clone().sub(A).normalize()); trip.add(q); const f = cy(20, 24, 14, tm); f.rotation.x = Math.PI / 2; f.position.copy(B); trip.add(f); } } let tk = '';
  const floor = new T.Mesh(new T.PlaneGeometry(9000, 9000), new T.ShadowMaterial({ opacity: .20 })); floor.receiveShadow = true; S.add(floor);
  // ---- finite elements: nodes, displacement for the load of the study, stress
  const FE = {}; for (const k in fes || {}) { const q = fes[k], gr = new T.Group(); gr.visible = false; S.add(gr); const L = q.parts.map(a => { const v = f32(a.v), u = f32(a.u), s = f32(a.s), g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(new Float32Array(v), 3)); g.setIndex(new T.BufferAttribute(u32(a.i), 1)); g.setAttribute('val', new T.BufferAttribute(new Float32Array(s.length), 1)); const m = new T.Mesh(g, null); m.castShadow = m.receiveShadow = true; gr.add(m); const eb = f32(a.e), eu = f32(a.eu), lg = new LineSegmentsGeometry(); lg.setPositions(eb); const ln = new LineSegments2(lg, getLine('#1b2530', 1, .6, false)); gr.add(ln); return { name: a.name, v, u, s, g, m, eb, eu, lg, ln }; }); FE[k] = { ...q, gr, L }; }
  const RAMP = 'vec3 ramp(float t){t=clamp(t,0.,1.);vec3 a=vec3(.16,.27,.62),b=vec3(.16,.58,.78),c=vec3(.55,.78,.47),d=vec3(.97,.80,.28),e=vec3(.82,.19,.13);return t<.25?mix(a,b,t*4.):t<.5?mix(b,c,(t-.25)*4.):t<.75?mix(c,d,(t-.5)*4.):mix(d,e,(t-.75)*4.);}';
  const feMat = new T.MeshStandardMaterial({ roughness: .75, metalness: 0, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1, side: T.DoubleSide }); feMat.onBeforeCompile = s => { s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float val;varying float vv;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvv=val;'); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vv;\n' + RAMP).replace('#include <color_fragment>', '#include <color_fragment>\nfloat bb=floor(clamp(vv,0.,.9999)*12.)/11.;diffuseColor.rgb=pow(ramp(bb),vec3(2.2));'); };
  const W = { parts, bodies, FE, K, P, T, last: null };
  const vp = new M4(), q4 = new V3();
  W.project = p => { q4.set(p[0], p[1], p[2]).applyMatrix4(vp); return [(q4.x + 1) * 960, (1 - q4.y) * 540, q4.z]; };
  W.bodyPoint = (b, p) => { q4.set(p[0], p[1], p[2]).applyMatrix4(bodies[b].matrix); return [q4.x, q4.y, q4.z]; };         // point given in the frame of a body -> world
  W.T = (n, u, x = 0) => W.bodyPoint('tilt', [-x, n, u]);        // on the tilt plate: n across the RA axis, u along it, x east
  W.S = (v, w, x = 0) => W.bodyPoint('yoke', [x, v, w]);        // in the yoke: w along the rod (up), v across
  W.F = (r, h, x = 0) => W.bodyPoint('tilt', [-x, P.S_RA + r, P.U_FL + h]);     // from the middle of the mount flange: r toward the saddle at the meridian, h along the RA axis
  W.center = id => { const p = parts.find(q => q.name.startsWith(id)); const c = p.g.boundingBox.getCenter(new V3()).applyMatrix4(p.grp.matrixWorld); return [c.x, c.y, c.z]; };
  function pose(s) {
    const lat = s.lat ?? 48, az = s.az ?? 0, a = rz(-az), q = K.strut(lat), T_ = mul(a, frameT(lat)), S_ = mul(a, tr(0, P.Y_B, P.Z_B), rx(-q.lean)), zs = K.azScrew(az);
    // frame S of the parts: x = X, w up along the rod, v north. build123d gives local y = z cross x
    const wt = s.wheel ?? (K.strut(48).L - q.L) / P.PITCH, zt = s.knob ?? K.knobTurns(az);
    bodies.fix.matrix.identity(); bodies.az.matrix.copy(a); bodies.tilt.matrix.copy(T_); bodies.yoke.matrix.copy(S_); bodies.rod.matrix.copy(mul(S_, tr(0, 0, q.L + (s.lift || 0)))); bodies.wheel.matrix.copy(mul(S_, tr(0, 0, s.wlift || 0), rz(wt * 360)));
    bodies.azs.matrix.copy(mul(tr(zs.x, zs.y, P.Z_AZ), rz(zs.ang), tr(-zs.hx, 0, 0), rx(-zt * 360))); bodies.nut.matrix.copy(mul(tr(P.X_PIN, P.Y_NUT, 0), rz(zs.ang)));
    bodies.pinion.matrix.copy(mul(S_, tr(0, -P.C_ALT, 0), rz(wt * 360 * 60 / 16))); bodies.pulley.matrix.copy(mul(a, tr(0, P.Y_AZM, P.Z_AZM), rx(-zt * 360 * 3)));
    // mount: x_r, y_r, h -> x = -y_r... same matrix as in the pictures of the pages
    const c = Math.cos(lat * D), n = Math.sin(lat * D), M = new M4().set(0, -1, 0, 0, n, 0, c, P.Y_P + P.U_FL * c - P.S_RA * n, -c, 0, n, P.Z_P + P.U_FL * n + P.S_RA * c, 0, 0, 0, 1), F = mul(a, M, tr(0, 0, 27.5)); bodies.mf.matrix.copy(F); const ra = mul(F, rz(s.ra || 0)); bodies.mr.matrix.copy(ra); bodies.md.matrix.copy(mul(ra, tr(0, 0, 70), rx(s.dec || 0), tr(0, 0, -70)));
    bodies.free.matrix.identity(); return { lat, az };
  }
  const im = new M4(), ln = new V3(), l0 = new V3();
  function outline(p, n, d) {              // the line where the plane cuts the part
    im.multiplyMatrices(bodies[p.body].matrix, p.grp.matrix); const e = im.elements, a = e[0] * n.x + e[1] * n.y + e[2] * n.z, b = e[4] * n.x + e[5] * n.y + e[6] * n.z, c = e[8] * n.x + e[9] * n.y + e[10] * n.z, k = e[12] * n.x + e[13] * n.y + e[14] * n.z - d - 1e-4, q = p.pos, I = p.ix, o = [], N = q.length / 3, h = outline.h && outline.h.length >= N ? outline.h : (outline.h = new Float32Array(N + 5000));
    for (let i = 0; i < N; i++) h[i] = q[3 * i] * a + q[3 * i + 1] * b + q[3 * i + 2] * c + k;
    const add = (i, j) => { const t = h[i] / (h[i] - h[j]); for (let m = 0; m < 3; m++) o.push(q[3 * i + m] + t * (q[3 * j + m] - q[3 * i + m])); };
    for (let t = 0; t < I.length; t += 3) { const x = I[t], y = I[t + 1], z = I[t + 2], A = h[x] > 0, B = h[y] > 0, C_ = h[z] > 0; if (A === B && B === C_) continue; if (A !== B) add(x, y); if (B !== C_) add(y, z); if (C_ !== A) add(z, x); }
    if (o.length) { p.ol.geometry.dispose(); p.ol.geometry = new LineSegmentsGeometry(); p.ol.geometry.setPositions(o); p.ol.visible = true; }
  }
  W.pose = pose;
  W.draw = s => {
    const { lat, az } = pose(s), rod = s.rod || K.rodOf(lat), cut = s.cut, cutOn = !!cut;
    if (cutOn) { plane.normal.set(...cut.n).negate(); plane.constant = cut.d; }                          // keeps the side n.x < d
    let order = 0; const base = s.base !== false;
    for (const p of parts) {
      let v = !!(base && (!p.rod || p.rod === rod) && (!p.kit || s.kit)); if (v && s.show) v = !!s.show(p); p.grp.visible = v; p.cap.visible = p.ol.visible = false; if (!v) continue;
      const o = s.off ? s.off(p) : null; p.grp.matrix.identity();
      if (o) { const inv = new M4().extractRotation(bodies[p.body].matrix).invert(), d = new V3(...o).applyMatrix4(inv); p.grp.matrix.setPosition(d); }
      let c = (s.paint || BODY)(p), op = 1; if (c && typeof c === 'object') { op = c.o ?? 1; c = c.c; } c ||= '#c9ced5'; if (op < .02) { p.grp.visible = false; continue; }
      const k = cutOn && (cut.on ? cut.on(p) : !/^PL-H(03|05|06|07|14|17|18|19|28|34|35|39)|^PL-K(07|19|22|26)/.test(p.name));
      p.m.material = getMat(c, op, k); p.m.castShadow = op > .6; p.m.renderOrder = op < .995 ? 300 : 200; const lo = (s.lines ?? 1) * (op < .995 ? Math.min(1, op * 1.6) : 1); if (p.el) { p.el.visible = lo > .03; p.el.material = getLine('#1b2530', s.lw || 1.15, .85 * lo, k); p.el.renderOrder = 310; } if (p.hl) { p.hl.visible = lo > .03; p.hl.material = getLine('#1b2530', .8, .5 * lo, k); p.hl.renderOrder = 310; }
      const kc = k && op > .99; p.sb.visible = p.sf.visible = kc; if (kc) { order++; p.sb.renderOrder = p.sf.renderOrder = order; p.cap.renderOrder = order + .5; p.cap.visible = true; p.cap.material = getCap(c, /^PL-H1[23]|PL-H25|PL-H04|PL-H11/.test(p.name) ? 0 : 1 + (p.idx * 7 + (p.body === 'az' ? 1 : 0)) % 2, op); }
    }
    for (const b in bodies) bodies[b].matrixWorldNeedsUpdate = true; for (const p of parts) p.grp.matrixWorldNeedsUpdate = true;
    if (cutOn) { const n = new V3(...cut.n), pt = n.clone().multiplyScalar(cut.d), q = new T.Quaternion().setFromUnitVectors(new V3(0, 0, 1), n), m = new M4().compose(pt, q, new V3(1, 1, 1)); for (const p of parts) if (p.cap.visible) { p.cap.matrix.copy(m); p.cap.matrixWorldNeedsUpdate = true; outline(p, n, cut.d); } }
    for (const q of mparts) { const v = q.ota ? s.ota : s.mount; q.m.visible = !!v; q.m.material = v === 'ghost' ? ghost : v === 'grey' ? q.ms.map(() => grey) : q.ms; q.m.castShadow = v !== 'ghost'; q.m.renderOrder = v === 'ghost' ? 400 : 200; }
    trip.visible = !!s.tripod; if (s.tripod) { const q = { R: 475, H: 900, turn: 0, ...(s.tripod === true ? {} : s.tripod) }, k = JSON.stringify(q); if (k !== tk) { tk = k; tripod(q.R, q.H, q.turn); } }
    floor.visible = s.floor !== false && !cutOn; floor.position.z = s.floor ?? (s.tripod ? -(s.tripod.H || 900) - 7 : 0);
    for (const k in FE) { const mix = s.fe && s.fe.mix, f = FE[k], on = s.fe && (mix ? Object.keys(mix)[0] : s.fe.key) === k; f.gr.visible = !!on; if (!on) continue; const { scale = 0, field = 'u', max = 1, unit = 1, hide } = s.fe; for (let n = 0; n < f.L.length; n++) { let a = f.L[n]; if (mix) { const u = new Float32Array(a.u.length), eu = new Float32Array(a.eu.length); for (const j in mix) { const b = FE[j].L[n]; for (let i = 0; i < u.length; i++) u[i] += mix[j] * b.u[i]; for (let i = 0; i < eu.length; i++) eu[i] += mix[j] * b.eu[i]; } a = { ...a, u, eu }; } a.m.visible = a.ln.visible = !(hide && hide(a.name)); const p = a.g.attributes.position.array, w = a.g.attributes.val.array; for (let i = 0; i < a.v.length; i++) p[i] = a.v[i] + scale * unit * a.u[i]; for (let i = 0; i < w.length; i++) w[i] = field === 's' ? a.s[i] * unit / max : Math.hypot(a.u[3 * i], a.u[3 * i + 1], a.u[3 * i + 2]) * unit / max; a.g.attributes.position.needsUpdate = a.g.attributes.val.needsUpdate = true; a.g.computeVertexNormals(); a.m.material = feMat; const e = new Float32Array(a.eb.length); for (let i = 0; i < e.length; i++) e[i] = a.eb[i] + scale * unit * a.eu[i]; a.lg.setPositions(e); a.m.frustumCulled = a.ln.frustumCulled = false; } }
    // ---- camera. at: point looked at; az: from which side (0 = from the south, 90 = from the east, -90 = from the west); el: height; d: distance; h: height of the picture in mm at the point (in place of d); shift: moves the picture, in pixels
    const k = { at: [0, 0, 60], az: -40, el: 18, h: 220, lens: 14, shift: [0, 0], ...s.cam }, fov = k.lens, d = k.h / 2 / Math.tan(fov * D / 2), a = k.az * D, e = k.el * D, at = new V3(...k.at);
    cam.fov = fov; cam.near = Math.max(5, d - 2500); cam.far = d + 5000; cam.position.set(at.x + d * Math.sin(a) * Math.cos(e), at.y - d * Math.cos(a) * Math.cos(e), at.z + d * Math.sin(e)); cam.up.set(0, 0, 1); if (Math.abs(k.el) > 89) cam.up.set(-Math.sin(a), Math.cos(a), 0); cam.lookAt(at); cam.setViewOffset(1920, 1080, -k.shift[0], -k.shift[1], 1920, 1080); cam.updateProjectionMatrix(); cam.updateMatrixWorld(true);
    vp.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); const u = cam.position.clone().sub(at).normalize(), sd = new V3(-u.y, u.x, 0); if (sd.length() < .01) sd.set(1, 0, 0); sd.normalize(); const Q = Math.max(260, k.h) * 2;
    key.target.position.copy(at); key.position.copy(at).addScaledVector(u, Q).addScaledVector(sd, -Q * .9).add(new V3(0, 0, Q * 1.5)); fill.target.position.copy(at); fill.position.copy(at).addScaledVector(u, Q).addScaledVector(sd, Q * 1.4).add(new V3(0, 0, Q * .2)); back.target.position.copy(at); back.position.copy(at).addScaledVector(u, -Q).add(new V3(0, 0, Q)); const sh = key.shadow.camera, f = Math.max(160, k.h * 1.1); sh.left = sh.bottom = -f; sh.right = sh.top = f; sh.near = 10; sh.far = Q * 6; sh.updateProjectionMatrix();
    S.updateMatrixWorld(); R.clear(true, true, true); R.render(S, cam); W.last = s; W.sign = signature(s);
  };
  // a number that changes with anything visible: places of the bodies, camera, colours and offsets of the parts
  function signature(s) { let h = 7; const f = x => { h = (Math.imul(h, 31) + Math.round(x * 4096)) | 0; }, g = x => { for (let i = 0; i < x.length; i++) h = (Math.imul(h, 33) ^ x.charCodeAt(i)) | 0; }; vp.elements.forEach(f); for (const b in bodies) bodies[b].matrix.elements.forEach(f); for (const p of parts) if (p.grp.visible) { f(p.idx); g(p.m.material.uuid); const e = p.grp.matrix.elements; f(e[12]); f(e[13]); f(e[14]); } g(JSON.stringify([s.mount, s.ota, s.tripod, s.floor, s.cut, s.fe, s.lines, s.lw]) || ''); return h; }
  W.blank = () => { R.clear(true, true, true); };
  return W;
}
