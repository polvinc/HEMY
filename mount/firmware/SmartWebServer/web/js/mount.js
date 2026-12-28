// What the raw answers of the mount mean. readMount() fills M before each redraw

const M = { linked: false, known: false };
const RATES = ["TQ", "TL", "TS", "TK"];

function readMount() {
  M.linked = link.open && V._link === "1";
  const gu = V.GU || "";
  M.known = M.linked && gu.length > 3;
  if (!M.known) { M.moving = M.slewing = M.tracking = false; return; }

  const flags = gu.slice(0, -3), has = c => flags.includes(c);
  const [pulse, guide, alarm] = gu.slice(-3);
  M.alarm = alarm.charCodeAt(0) - 48;
  M.pulseRate = +pulse; M.guideRate = +guide;
  M.tracking = !has("n");
  M.slewing = !has("N");
  M.parked = has("P"); M.parking = has("I"); M.parkFailed = has("F");
  M.home = has("H"); M.homing = has("h");
  M.waiting = has("w"); M.pauseAtHome = has("u");
  M.guiding = has("g") || has("G");
  M.autoFlip = has("a"); M.autoHome = has("B");
  M.pps = has("S"); M.pecRecorded = has("R");
  M.rate = has("(") ? "TL" : has("O") ? "TS" : has("k") ? "TK" : "TQ";
  M.compensation = has("r") ? (has("s") ? 1 : 2) : has("t") ? (has("s") ? 3 : 4) : 0;       // 1, 2: refraction; 3, 4: model; on one or two axes
  M.pier = has("T") ? "east" : has("W") ? "west" : "none";
  M.moving = M.slewing || M.homing || M.guiding || !!held;

  M.ra = parseMount(V.GRH)*HOUR; M.dec = parseMount(V.GDH)*DEG;
  M.az = parseMount(V.GZ)*DEG; M.alt = parseMount(V.GA)*DEG;
  M.targetRa = parseMount(V.Gr)*HOUR; M.targetDec = parseMount(V.Gd)*DEG;

  M.lat = parseMount(V.GtH)*DEG; M.lon = -parseMount(V.GgH)*DEG;                             // the mount counts west as positive
  M.placeKnown = !!V.GtH && !!V.GgH && (abs(M.lat) > 1e-6 || abs(M.lon) > 1e-6);
  M.timeKnown = V.GX89 === "0";
  M.minAlt = parseFloat(V.Gh); M.maxAlt = parseFloat(V.Go);
}

// The clock of the mount, as a difference with the clock of this phone, in ms. The seconds of the mount are whole: keep the largest value
const clock = { late: 0, samples: [] };
watchers.push(names => {
  if (!names.has("GX80") || !M.known || !V.GX81) return;
  const d = /^(\d\d)\/(\d\d)\/(\d\d)/.exec(V.GX81), t = parseMount(V.GX80);
  if (!d || isNaN(t)) return;
  clock.samples.push(Date.UTC(2000 + +d[3], d[1] - 1, +d[2]) + t*3600000 - Date.now());
  if (clock.samples.length > 8) clock.samples.shift();
  // the clock was set: forget the old samples
  const last = clock.samples.at(-1);
  clock.samples = clock.samples.filter(s => abs(s - last) < 4000);
  clock.late = max(...clock.samples);
});
// the time that counts for the sky, in ms since 1970 UT: the one of the mount when it is known
const now = () => Date.now() + (M.timeKnown ? clock.late : 0);

// the place that counts for the sky. Without a mount: the last one that was seen
const place = () => {
  if (M.placeKnown) { const p = [M.lat, M.lon]; if (String(store.get("place")) !== String(p)) store.set("place", p); return p; }
  return store.get("place", [46.5*DEG, 2.5*DEG]);
};

// one sentence for the state
function stateText() {
  if (!link.open) return T("Looking for the Wi-Fi module…", "Recherche du module Wi-Fi…");
  if (!M.linked) return T("The mount does not answer", "La monture ne répond pas");
  if (!M.known) return T("Reading the mount…", "Lecture de la monture…");
  if (M.parking) return T("Going to the park position", "Mise au parking");
  if (M.homing) return T("Going home", "Retour au départ");
  if (M.waiting) return T("Waiting for you: flip", "Vous attend : retournement");
  if (M.slewing) return T("Going to the target", "Pointage en cours");
  if (held) return T("Moving by hand", "Déplacement à la main");
  if (M.parked) return T("Parked", "Garée");
  if (M.guiding) return T("Tracking, guiding", "Suivi, autoguidage");
  if (M.tracking) return { TQ: T("Tracking the stars", "Suivi des étoiles"), TL: T("Tracking the Moon", "Suivi de la Lune"), TS: T("Tracking the Sun", "Suivi du Soleil"), TK: T("Tracking, King rate", "Suivi, vitesse King") }[M.rate];
  if (M.home) return T("At Home, not tracking", "Au départ, sans suivi");
  return T("Stopped, not tracking", "Arrêtée, sans suivi");
}
