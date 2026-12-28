// Stars and objects: sky.bin, made by make_sky.py

const sky = { ready: false, stars: null, dso: [], lines: null, planets: [] };
const TYPES = {
  3: ["Open cluster", "Amas ouvert", "OC"], 4: ["Globular cluster", "Amas globulaire", "GC"], 5: ["Nebula", "Nébuleuse", "DN"], 6: ["Planetary nebula", "Nébuleuse planétaire", "PN"],
  7: ["Supernova remnant", "Reste de supernova", "SNR"], 8: ["Galaxy", "Galaxie", "GAL"], 13: ["Cluster with nebula", "Amas et nébuleuse", "CN"], 14: ["Cluster of galaxies", "Amas de galaxies", "GAL"],
  0: ["Star", "Étoile", "STR"], 1: ["Double star", "Étoile double", "STR"]
};
const GREEK = { alp: "α", bet: "β", gam: "γ", del: "δ", eps: "ε", zet: "ζ", eta: "η", the: "θ", iot: "ι", kap: "κ", lam: "λ", mu: "μ", nu: "ν", xi: "ξ", omi: "ο", pi: "π", rho: "ρ", sig: "σ", tau: "τ", ups: "υ", phi: "φ", chi: "χ", psi: "ψ", ome: "ω" };
const GREEK_NAMES = { alp: "alpha", bet: "beta", gam: "gamma", del: "delta", eps: "epsilon", zet: "zeta", the: "theta", iot: "iota", kap: "kappa", lam: "lambda", omi: "omicron", sig: "sigma", ups: "upsilon", ome: "omega" };
const plain = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[’']/g, " ").replace(/œ/g, "oe");

async function loadSky() {
  for (;;) {
    try {
      const r = await fetch("/sky.bin?v=__SKY__");
      if (!r.ok) throw r.status;
      readSky(await r.arrayBuffer()); break;
    } catch { await wait(2000); }
  }
  redraw("sky");
}
function readSky(buffer) {
  const data = new DataView(buffer), length = data.getUint32(0, true), head = JSON.parse(new TextDecoder().decode(new Uint8Array(buffer, 4, length)));
  let p = 4 + length;
  const byte = () => data.getUint8(p++), short = () => { p += 2; return data.getUint16(p - 2, true); }, three = () => (byte() + byte()*256 + byte()*65536)/0x1000000;
  const direction = () => { const ra = three()*TURN; return vec(ra, three()*PI - PI/2); };

  const n = head.stars;
  sky.stars = { n, v: new Float32Array(3*n), mag: new Float32Array(n), color: new Float32Array(n), names: head.starNames };
  for (let i = 0; i < n; i++) { sky.stars.v.set(direction(), 3*i); sky.stars.mag[i] = byte()/20 - 2; sky.stars.color[i] = byte()/50 - .5; }

  const messier = new Map(head.messier.map((k, i) => [k, i + 1]).filter(x => x[1] !== 102)), caldwell = new Map(head.caldwell.map((k, i) => [k, i + 1]));
  for (let i = 0; i < head.dso; i++) {
    const number = short(), type = byte(), v = direction(), mag = byte(), size = byte();
    const o = { kind: "dso", key: "d" + number, type, v, mag: mag === 255 ? null : mag/10, size: size ? .1*6000**((size - 1)/254) : 0, messier: messier.get(i) || 0, caldwell: caldwell.get(i) || 0 };
    const ngc = number > 8000 ? "IC " + (number - 8000) : number > 7900 ? "" : "NGC " + number;
    const common = (head.names[i] || "").split(", ").filter(Boolean), french = FRENCH[number];
    o.codes = [o.messier && "M " + o.messier, ngc, o.caldwell && "C " + o.caldwell].filter(Boolean);
    o.name = o.codes[0];
    o.common = lang === "fr" && french || common[0] || "";
    o.words = plain([...common, french || ""].join(" "));
    o.kindText = (TYPES[type] || ["Object", "Objet"])[lang === "fr" ? 1 : 0];
    o.code = (TYPES[type] || [])[2] || "UNK";
    sky.dso.push(o);
  }
  sky.lines = new Uint16Array(2*head.lines);
  for (let i = 0; i < sky.lines.length; i++) sky.lines[i] = short();
  tables = head; lastFrame = null;

  // where to write the names of the constellations: the middle of their lines
  const middle = {};
  for (const i of sky.lines) {
    const con = (sky.stars.names[i] || "").split("|")[0].slice(-3); if (!constellation[con]) continue;
    const m = middle[con] ??= [0, 0, 0]; for (let k = 0; k < 3; k++) m[k] += sky.stars.v[3*i + k];
  }
  sky.names = Object.entries(middle).map(([con, v]) => ({ text: constellation[con], v: unit(v) }));

  // the stars that have a name can be found and chosen
  sky.named = Object.entries(sky.stars.names).map(([i, text]) => star(+i, text));
  sky.planets = PLANETS.map(([id, en, fr]) => ({ kind: "planet", key: "p" + id, id, name: T(en, fr), common: "", words: plain(en + " " + fr), codes: [], code: "PLA",
    kindText: id === "sun" ? T("Star", "Étoile") : id === "moon" ? "" : T("Planet", "Planète") }));
  sky.ready = true;
}
function star(i, text = sky.stars.names[i] || "") {
  const [short, long] = text.split("|"), [letter, con] = short ? short.split(" ") : [];
  const base = (letter || "").replace(/\d+$/, ""), greek = GREEK[base] ? GREEK[base] + (letter.slice(base.length).replace(/\d/g, d => "⁰¹²³⁴⁵⁶⁷⁸⁹"[d])) : letter;
  const bayer = short ? `${greek} ${con}` : "";
  return { kind: "star", key: "s" + i, star: i, name: long || bayer || T("Star", "Étoile"), common: long ? bayer : "", codes: [], v: [...sky.stars.v.subarray(3*i, 3*i + 3)], mag: sky.stars.mag[i], size: 0, con,
    words: plain([long || "", short, GREEK_NAMES[base] || base, constellation[con] || ""].join(" ")), kindText: T("Star", "Étoile"), code: "STR" };
}
// a point of the sky, or an object that is saved in the mount: position of date
const point = (ra, dec, name, code) => ({ kind: "point", key: `x${ra.toFixed(4)}${dec.toFixed(4)}`, date: vec(ra, dec), name: name || T("Point of the sky", "Point du ciel"), common: "", codes: [], words: "", mag: null, size: 0, kindText: "", code: code || "UNK" });

// where it is now: {ra, dec, v} of date
function locate(o, ms = now()) {
  let v;
  if (o.kind === "point") v = o.date;
  else if (o.kind === "planet") { const p = planetAt(o.id, ms); v = p.v; o.mag = p.mag; o.size = p.size; o.lit = p.lit; }
  else v = ofDate(o.v, frame(ms));
  const [ra, dec] = angles(v);
  return { ra, dec, v };
}
function heightOf(o, ms = now()) {
  const p = locate(o, ms), [lat, lon] = place(), [az, alt] = horizontal(p.ra, p.dec, siderealTime(ms, lon), lat);
  return { ...p, az, alt };
}

function search(text) {
  const q = plain(text).trim();
  if (!q || !sky.ready) return [];
  const number = /^(m|messier|ngc|ic|c|caldwell)?\s*(\d+)$/.exec(q);
  if (number) {
    const n = +number[2], k = (number[1] || "")[0];
    const good = o => (!k || k === "m") && o.messier === n || (!k || k === "c") && o.caldwell === n || (!k || k === "n") && o.codes.includes("NGC " + n) || (!k || k === "i") && o.codes.includes("IC " + n);
    return sky.dso.filter(good);
  }
  const words = q.split(/\s+/), found = [];
  for (const list of [sky.planets, sky.named, sky.dso]) for (const o of list) {
    let score = 0; const own = plain(o.name);
    for (const w of words) {
      const at = (" " + o.words).indexOf(" " + w);
      if (at < 0) { score = -1; break; }
      score += at === 0 ? 3 : 1;
    }
    if (score < 0) continue;
    if (own === q || o.words === q) score += 20;
    if (o.common || o.messier) score += 1;
    found.push([score*4 - (o.mag ?? 12), o]);
  }
  return found.sort((a, b) => b[0] - a[0]).slice(0, 60).map(x => x[1]);
}
