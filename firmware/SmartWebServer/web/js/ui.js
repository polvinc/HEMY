// The frame of the page: status strip, tabs, messages, questions, and the pieces that several tabs use

const ICONS = {
  stop: "M8 4h8l4 4v8l-4 4H8l-4-4V8z", plus: "M12 5v14M5 12h14", minus: "M5 12h14", close: "M6 6l12 12M18 6L6 18", check: "M5 12.5l4.5 4.5L19 7.5", down: "M6 9l6 6 6-6",
  aim: "M12 3v5M12 16v5M3 12h5M16 12h5M17.5 12a5.5 5.5 0 1 1-11 0a5.5 5.5 0 0 1 11 0",
  move: "M12 3v18M3 12h18M9 6l3-3 3 3M9 18l3 3 3-3M6 9l-3 3 3 3M18 9l3 3-3 3",
  sky: "M12 3.5l1.7 5.1 5.3.2-4.2 3.3 1.5 5.2-4.3-3-4.3 3 1.5-5.2L5 8.8l5.3-.2zM4 20.5h16",
  objects: "M10.5 17a6.5 6.5 0 1 1 0-13a6.5 6.5 0 0 1 0 13M15.3 15.3L20.5 20.5",
  align: "M12 21L7 3M12 21l5-18M8.4 8.5h7.2M12 21v-7", settings: "M4 7h9M17 7h3M4 17h3M11 17h9M15 9.5a2.5 2.5 0 1 0 0-5a2.5 2.5 0 0 0 0 5M9 19.5a2.5 2.5 0 1 0 0-5a2.5 2.5 0 0 0 0 5",
  base: "M4 10h16M4 14.5h16M7 14.5L5 20.5M17 14.5l2 6M12 10V4M9 4h6",
  north: "M6 14l6-6 6 6", south: "M6 10l6 6 6-6", left: "M14 6l-6 6 6 6", right: "M10 6l6 6-6 6", star: "M12 4l2.3 5.4 5.7.5-4.4 3.8 1.4 5.8-5-3.2-5 3.2 1.4-5.8L4 9.900l5.700-.5z"
};
const icon = name => svg("svg", { viewBox: "0 0 24 24", class: "icon", "aria-hidden": "true" }, svg("path", { d: ICONS[name] }));

// ---- messages and questions ------------------------------------------------------------------
let messages, messageTimer;
function say(text, kind = "good") {
  messages.replaceChildren(h("p." + (kind || "plain"), text));
  messages.dataset.on = 1; clearTimeout(messageTimer);
  messageTimer = setTimeout(() => delete messages.dataset.on, 2600 + text.length*45);
}
// question("Title", "Text", "Do it") gives true or false
function question(title, text, yes, danger) {
  return new Promise(done => {
    const d = h("dialog", h("form", { method: "dialog" }, h("h2", title), [text].flat().map(t => h("p", t)),
      h("div.row.end", h("button.quiet", { onclick: () => d.close("") }, T("Cancel", "Annuler")), h("button" + (danger ? ".danger" : ".main"), { onclick: () => d.close("yes") }, yes))));
    d.addEventListener("close", () => { d.remove(); done(d.returnValue === "yes"); });
    d.addEventListener("click", e => { if (e.target === d) d.close(""); });
    document.body.append(d); d.showModal();
  });
}

// ---- small pieces --------------------------------------------------------------------------
// a button that shows that it works, and cannot be pressed twice
const action = (text, f, style = "") => {
  const b = h("button" + style, { async onclick() { if (b.disabled) return; b.disabled = true; b.dataset.busy = 1; try { await f(b); } finally { b.disabled = false; delete b.dataset.busy; refresh(); } } }, text);
  return b;
};
// one choice among a few: segmented([[value, text]...], f)
function segmented(name, options, choose_) {
  const buttons = options.map(([value, text]) => h("button", { role: "radio", onclick: () => choose_(value) }, text));
  const box = h("div.segmented", { role: "radiogroup", "aria-label": name }, buttons);
  box.set = value => buttons.forEach((b, i) => b.setAttribute("aria-checked", options[i][0] === value));
  return box;
}
function toggle(text, hint, f) {
  const box = h("button.switch", { role: "switch", onclick: () => f(box.getAttribute("aria-checked") !== "true") }, h("span", h("b", text), hint && h("small", hint)), h("i"));
  box.set = on => box.setAttribute("aria-checked", !!on);
  return box;
}
// after a change: until the mount says the new value, one second at most
async function newValue(read, old) { for (let i = 0; i < 20 && read() === old; i++) await wait(50); }
// a value of the mount that can be changed. read() gives the text to show, write(text) sends it and gives true if it is done.
function field({ label: text, hint, unit: u, read, write, options, mode, type, width, max: longest }) {
  let editing = false;
  const input = options
    ? h("select", { onchange: save }, options.map(([v, t]) => h("option", { value: v }, t)))
    : h("input", { type: type || "text", inputMode: mode || (type ? undefined : "decimal"), maxLength: longest || 60, autocomplete: "off", autocapitalize: "off", spellcheck: false, onfocus() { editing = true; }, oninput() { editing = true; }, onchange: save, onblur() { editing = false; box.update(); }, onkeydown(e) { if (e.key === "Enter") input.blur(); if (e.key === "Escape") { input.value = read() ?? ""; input.blur(); e.stopPropagation(); } } });
  if (width) input.style.width = width;
  async function save() {
    editing = false;
    if (input.value === String(read() ?? "")) return;
    input.disabled = true;
    const old = read(), good = await write(input.value.trim());
    if (good) await newValue(read, old);
    input.disabled = false; box.dataset.result = good ? "good" : "bad"; setTimeout(() => delete box.dataset.result, 1800);
    if (!good) input.value = read() ?? "";
  }
  const box = h("label.field", h("span", h("b", text), hint && h("small", hint)), h("span.value", input, u && h("em", u)));
  box.update = () => { const v = String(read() ?? ""); if (!editing && !input.disabled && input.value !== v) input.value = v; };
  box.input = input;
  return box;
}
const panel = (title, ...content) => h("section.panel", title && h("h2", title), ...content);

// ---- direction buttons -----------------------------------------------------------------------
const SPEEDS = ["¼×", "½×", "1×", "2×", "4×", "8×", "20×", "48×", T("half", "moitié"), T("full", "maxi")];
const pads = [];
function directionPad(compact) {
  const pressed = new Map();                          // finger or key -> direction
  const sendPressed = () => hold([...new Set(pressed.values())].sort((a, b) => "nsew".indexOf(a) - "nsew".indexOf(b)).join(""));
  const make = (dir, name, picture, text) => {
    const b = h("button.dir." + name, { "aria-label": text, oncontextmenu: e => e.preventDefault() }, icon(picture), h("span", { n: "N", s: "S", e: "E", w: T("W", "O") }[dir]));
    const free = e => { if (pressed.delete(e.pointerId)) sendPressed(); };
    b.addEventListener("pointerdown", e => { if (e.button) return; e.preventDefault(); b.setPointerCapture(e.pointerId); pressed.set(e.pointerId, dir); if (navigator.vibrate) navigator.vibrate(12); sendPressed(); });
    for (const n of ["pointerup", "pointercancel", "lostpointercapture"]) b.addEventListener(n, free);
    b.dir_ = dir;
    return b;
  };
  const buttons = [make("n", "up", "north", T("North", "Nord")), make("e", "left", "left", T("East", "Est")), make("w", "right", "right", T("West", "Ouest")), make("s", "down", "south", T("South", "Sud"))];
  const speedText = h("output"), speed = h("input", { type: "range", min: 0, max: 9, step: 1, "aria-label": T("Speed of the direction buttons", "Vitesse des touches de direction"), oninput() { setText(speedText, SPEEDS[speed.value]); }, onchange() { ask("-R" + speed.value).then(a => a.ok || say(errorText(a.e), "bad")); } });
  const arrows = { ArrowUp: "n", ArrowDown: "s", ArrowLeft: "e", ArrowRight: "w" };
  const cross = h("div.cross", { tabIndex: 0, role: "group", "aria-label": T("Direction buttons. The arrow keys also work.", "Touches de direction. Les flèches du clavier marchent aussi."),
    onkeydown(e) { const d = arrows[e.key]; if (!d) return; e.preventDefault(); if (!e.repeat) { pressed.set(e.key, d); sendPressed(); } },
    onkeyup(e) { if (pressed.delete(e.key)) sendPressed(); }, onblur() { for (const k of Object.values(arrows).length ? Object.keys(arrows) : []) pressed.delete(k); sendPressed(); } }, buttons, h("div.speed", speedText, h("small", T("speed", "vitesse"))));
  const box = h("div.pad" + (compact ? ".compact" : ""), cross, speed);
  box.update = () => {
    if (document.activeElement !== speed && M.known) { speed.value = M.guideRate; setText(speedText, SPEEDS[M.guideRate] || ""); }
    for (const b of buttons) b.toggleAttribute("data-held", held.includes(b.dir_));
    box.toggleAttribute("inert", !M.known || M.parked);
  };
  pads.push(box);
  return box;
}

// ---- tabs --------------------------------------------------------------------------------------
const tabs = {};                                       // name -> {title, icon, box, update()}
let current = "", wideScreen = matchMedia("(min-width: 900px)");
function openTab(name) {
  if (wideScreen.matches && name === "sky") name = "move";
  if (current !== name && held) hold("");
  current = name; store.set("tab", name);
  document.body.dataset.tab = name;
  for (const [n, t] of Object.entries(tabs)) { show(t.box, n === name); t.button.setAttribute("aria-selected", n === name); }
  $(".tab-content").scrollTop = 0;
  if (tabs[name].open) tabs[name].open();
  refresh();
}
const refresh = () => redraw("tab");

// ---- strip at the top -----------------------------------------------------------------------
const strip = {};
function makeStrip() {
  strip.state = h("strong"); strip.dot = h("i.dot"); strip.ra = h("b"); strip.dec = h("b"); strip.alt = h("b"); strip.az = h("b"); strip.pier = h("b"); strip.time = h("b");
  const part = (name, e, extra = "") => h("span" + extra, h("small", name), e);
  strip.numbers = h("div.numbers", part(T("RA", "AD"), strip.ra), part(T("Dec", "Déc"), strip.dec), part(T("Alt", "Haut"), strip.alt), part("Az", strip.az), part(T("Side of pier", "Côté du pied"), strip.pier, ".wide"), part(T("Time", "Heure"), strip.time, ".wide"));
  const stop = h("button.stop", { "aria-label": T("Stop all movements", "Arrêter tous les mouvements"), onpointerdown(e) { e.preventDefault(); stopAll(); }, onclick(e) { if (!e.detail) stopAll(); } }, "STOP");
  return h("header.strip", h("div.state", { role: "status" }, strip.dot, strip.state), strip.numbers, stop);
}
function updateStrip() {
  setText(strip.state, stateText());
  const k = !M.known ? "off" : M.alarm && M.alarm !== 14 ? "bad" : M.moving || M.parking ? "move" : M.tracking ? "good" : "idle";
  if (strip.dot.dataset.k !== k) strip.dot.dataset.k = k;
  const dash = "–";
  setText(strip.ra, M.known && !isNaN(M.ra) ? raText(M.ra, innerWidth < 900) : dash); setText(strip.dec, M.known && !isNaN(M.dec) ? decText(M.dec, innerWidth < 900) : dash);
  setText(strip.alt, M.known && !isNaN(M.alt) ? degText(M.alt) : dash); setText(strip.az, M.known && !isNaN(M.az) ? azText(M.az) : dash);
  setText(strip.pier, !M.known ? dash : { east: T("East", "Est"), west: T("West", "Ouest"), none: dash }[M.pier]);
  setText(strip.time, M.known && !M.timeKnown ? T("not set", "à régler") : new Date(now()).toLocaleTimeString(lang, { hour: "2-digit", minute: "2-digit" }));
}

// ---- warnings above the tab ------------------------------------------------------------------
let warnings;
const warnParts = {};
function warn(name, on, build) {
  const old = warnParts[name];
  if (!on) { if (old) { old.remove(); delete warnParts[name]; } return; }
  if (!old) warnings.append(warnParts[name] = build());
}
const nearSun = v => { const s = sunNow(); return s ? separation(v, s)/DEG : 180; };
function updateWarnings() {
  const setup = M.alarm === 14 && (!M.timeKnown || !M.placeKnown);                        // said by the two warnings that follow
  warn("alarm", M.known && M.alarm && !setup, () => h("div.warning.bad", h("p")));
  if (warnParts.alarm) setText($("p", warnParts.alarm), alarmText(M.alarm));
  warn("time", M.known && !M.timeKnown, () => h("div.warning", h("p", h("b", T("The mount does not know the time. ", "La monture ne connaît pas l'heure. ")), T("Gotos and tracking wait for it.", "Les pointages et le suivi l'attendent.")), action(T("Send the time of this device", "Envoyer l'heure de cet appareil"), sendTime, ".main")));
  warn("place", M.known && V.GtH && !M.placeKnown, () => h("div.warning", h("p", h("b", T("The place is not set. ", "Le lieu n'est pas réglé. ")), T("Without it the mount points to the wrong part of the sky.", "Sans lui la monture vise au mauvais endroit du ciel.")), h("button", { onclick() { openSetting("place"); } }, T("Set the place", "Régler le lieu"))));
  const lateSeconds = M.timeKnown && clock.samples.length > 3 ? clock.late/1000 : 0;
  warn("late", abs(lateSeconds) > 20 && !M.slewing, () => h("div.warning", h("p"), action(T("Set the clock of the mount", "Régler l'horloge de la monture"), sendTime)));
  if (warnParts.late) setText($("p", warnParts.late), T("The clock of the mount and the one of this device differ by ", "L'horloge de la monture et celle de cet appareil diffèrent de ") + duration(abs(lateSeconds)) + ".");
  const close = M.known && !isNaN(M.ra) && M.timeKnown && M.placeKnown && sky.ready && nearSun(vec(M.ra, M.dec)) < 12 && heightOf(sky.planets[0]).alt > -2*DEG;
  warn("sun", close, () => h("div.warning.bad", h("p", h("b", T("The telescope is close to the Sun. ", "Le télescope est tout près du Soleil. ")), T("Never look through it, and keep the cap on, unless a solar filter covers the front.", "Ne regardez jamais dedans et gardez le bouchon, sauf si un filtre solaire couvre l'avant."))));
}
const duration = s => s < 100 ? T(`${round(s)} seconds`, `${round(s)} secondes`) : s < 6000 ? `${round(s/60)} minutes` : s < 172800 ? T(`${round(s/3600)} hours`, `${round(s/3600)} heures`) : T(`${round(s/86400)} days`, `${round(s/86400)} jours`);

// date, time and time zone of this device
function sendTime() {
  const d = new Date(Date.now() + 300), west = d.getTimezoneOffset(), a = abs(west);      // the serial line and the Wi-Fi take a moment
  clock.samples = [];
  return tell(T("The mount has the time.", "La monture est à l'heure."), `1SG${west < 0 ? "-" : "+"}${pad(floor(a/60))}:${pad(a % 60)}`, `1SC${pad(d.getMonth() + 1)}/${pad(d.getDate())}/${pad(d.getFullYear() % 100)}`, `1SL${pad(d.getHours())}:${pad(d.getMinutes())}:${pad(d.getSeconds())}`);
}

// the last goto of this page, forgotten when another program sends the mount somewhere else: the alignment needs it
// The target is read once a second: during the first seconds of a goto it can still be the one before.
let lastGoto = null;
watchers.push(() => { if (lastGoto && M.slewing && performance.now() - lastGoto.at > 3000 && !isNaN(M.targetRa) && separation(vec(M.targetRa, M.targetDec), lastGoto.v) > .2*DEG) lastGoto = null; });

// ---- goto and sync -----------------------------------------------------------------------------
async function goTo(o) {
  const at = heightOf(o), name = o.name;
  if (o.id === "sun" || nearSun(at.v) < 10 && heightOf(sky.planets[0]).alt > -3*DEG) {
    if (!await question(T("This is the Sun, or very close to it", "C'est le Soleil, ou tout près"), [T("Without a filter that covers the front of the telescope, the Sun burns the eye and the camera at once.", "Sans un filtre qui couvre l'avant du télescope, le Soleil brûle l'œil et la caméra aussitôt."), T("Go there only if the solar filter is in place, on the finder too.", "N'y allez que si le filtre solaire est en place, sur le chercheur aussi.")], T("The filter is in place", "Le filtre est en place"), true)) return;
  }
  const lines = [`1Sr${raCommand(at.ra)}`, `1Sd${decCommand(at.dec)}`, "0MS"];
  if (M.parked) lines.unshift("1hR"); else if (!M.tracking) lines.unshift("1Te");      // it switches the motors on
  const a = await tell("", ...lines);
  if (!a) return;
  lastGoto = { key: o.key, v: at.v, at: performance.now() };
  say(T(`On its way to ${name}`, `En route vers ${name}`), "plain");
  view.follow = true; updateMapButtons(); if (!wideScreen.matches) foldCard(true);
  const rate = o.id === "moon" ? "TL" : o.id === "sun" ? "TS" : "TQ";
  if (rate !== M.rate) ask("-" + rate);
}
async function syncOn(o) {
  if (!await question(T(`Is ${o.name} in the middle of the picture?`, `${o.name} est-il au milieu de l'image ?`), T("The mount will take this position as exact, and correct the next gotos.", "La monture prendra cette position pour exacte, et corrigera les prochains pointages."), T("Synchronise", "Synchroniser"))) return;
  const at = locate(o);
  await tell(T(`Synchronised on ${o.name}.`, `Synchronisée sur ${o.name}.`), `1Sr${raCommand(at.ra)}`, `1Sd${decCommand(at.dec)}`, "NCM");
}

// ---- the card of the chosen object --------------------------------------------------------------
let card;
function choose(o, center) {
  chosen = o; dirty = true;
  card.replaceChildren(); show(card, !!o); view.cover = 0; view.middle = undefined;
  if (!o) return;
  const lines = {}, line = (name, text) => h("div", h("small", text), lines[name] = h("b"));
  const extra = [o.kindText, o.mag !== null && o.mag !== undefined && `magnitude ${comma(numText(o.mag, 1))}`].filter(Boolean);
  const size = o.size >= 60 ? comma((o.size/60).toFixed(1)) + "°" : o.size >= 1 ? comma(o.size.toFixed(o.size < 10 ? 1 : 0)) + "′" : o.size ? round(o.size*60) + "″" : "";
  if (size) extra.push(T("size ", "taille ") + size);
  card.append(
    h("div.card-head", h("div", h("h2", o.name), h("p", o.common || o.codes.slice(1).join(", ") || constellation[o.con] || "")), h("button.quiet.square.fold", { "aria-label": T("More or less", "Plus ou moins"), onclick: () => foldCard(!card.classList.contains("folded")) }, icon("down")), h("button.quiet.square", { "aria-label": T("Close", "Fermer"), onclick: () => choose(null) }, icon("close"))),
    h("p.facts", extra.join(", ")),
    h("div.now", line("alt", T("Altitude", "Hauteur")), line("az", T("Direction", "Direction")), line("best", T("Highest", "Au plus haut"))),
    altitudeCurve(o), lines.limit = h("p.limit"),
    h("div.row", action(T("Go to", "Pointer"), () => goTo(o), ".main.grow"), action(T("Sync", "Synchro"), () => syncOn(o)), action(T("Save", "Garder"), () => saveObject(o))));
  card.lines = lines;
  updateCard();
  if (center && view.width) { const at = heightOf(o); view.follow = false; updateMapButtons(); look(at.az, max(at.alt, -5*DEG), min(across(), 60)); }
  foldCard(false);
}
// on a phone the card covers the bottom of the map: it can be folded, and the middle of the view moves up
function foldCard(fold) {
  card.classList.toggle("folded", fold);
  requestAnimationFrame(() => { if (card.hidden) return; view.cover = card.offsetHeight; if (!wideScreen.matches) view.middle = max(60, (view.height - view.cover)/2); dirty = true; });
}
function updateCard() {
  if (!chosen || !card.lines || !sky.ready) return;
  const a = heightOf(chosen), later = heightOf(chosen, now() + 120000);
  setText(card.lines.alt, degText(a.alt) + " " + (later.alt > a.alt ? T("rising", "monte") : T("sinking", "descend")));
  setText(card.lines.az, azText(a.az));
  const limit = !M.known || M.alarm === 14 ? "" : a.alt < M.minAlt*DEG ? T(`Below the limit of the mount, ${M.minAlt}°.`, `Sous la limite de la monture, ${M.minAlt}°.`) : a.alt > M.maxAlt*DEG ? T(`Above the limit of the mount, ${M.maxAlt}°.`, `Au-dessus de la limite de la monture, ${M.maxAlt}°.`) : "";
  setText(card.lines.limit, limit); show(card.lines.limit, !!limit);
  const [, lon] = place(), to = mod(a.ra - siderealTime(now(), lon), TURN)/TURN*86164000;
  setText(card.lines.best, new Date(now() + to).toLocaleTimeString(lang, { hour: "2-digit", minute: "2-digit" }));
}

// the height of the object from noon to noon, with the night behind it
function altitudeCurve(o) {
  const W = 320, H = 104, left = 24, bottom = 16, w = W - left - 4, height = H - bottom - 6;
  const start = new Date(now()); if (start.getHours() < 12) start.setDate(start.getDate() - 1); start.setHours(12, 0, 0, 0);
  const t0 = +start, x = ms => left + (ms - t0)/86400000*w, y = alt => 6 + height*(1 - clamp(alt/DEG, 0, 90)/90), at = k => t0 + k*900000;
  const alts = [], suns = []; const sun = sky.planets[0];
  // the object hardly moves among the stars in one day, except the Moon
  const fixed = o.id === "moon" ? null : locate(o), s0 = locate(sun), [lat, lon] = place();
  for (let k = 0; k <= 96; k++) { const p = fixed || locate(o, at(k)), g = siderealTime(at(k), lon); alts.push(horizontal(p.ra, p.dec, g, lat)[1]); suns.push(horizontal(s0.ra, s0.dec, g, lat)[1]); }
  if (o.id) locate(o);
  const g = svg("svg", { viewBox: `0 0 ${W} ${H}`, class: "curve", role: "img", "aria-label": T("Altitude of the object from noon to noon", "Hauteur de l'objet de midi à midi") });
  for (let k = 0; k < 96; k++) { const a = suns[k]/DEG, dark = a < -18 ? 3 : a < -12 ? 2 : a < -6 ? 1 : 0; if (dark) g.append(svg("rect", { x: x(at(k)).toFixed(1), y: 6, width: (w/96 + .4).toFixed(2), height, class: "dark" + dark })); }
  for (const a of [0, 30, 60, 90]) g.append(svg("line", { x1: left, x2: W - 4, y1: y(a*DEG), y2: y(a*DEG), class: a ? "guide" : "base" }), svg("text", { x: left - 4, y: y(a*DEG) + 3, "text-anchor": "end" }, a + "°"));
  for (let k = 0; k <= 96; k += 16) g.append(svg("text", { x: clamp(x(at(k)), left + 8, W - 14), y: H - 3, "text-anchor": "middle" }, pad(new Date(at(k)).getHours()) + " h"));
  let d = "", on = false; alts.forEach((a, k) => { if (a > 0) { d += `${on ? "L" : "M"}${x(at(k)).toFixed(1)} ${y(a).toFixed(1)}`; on = true; } else on = false; });
  g.append(svg("path", { d: d || "M0 0", class: "height" }));
  const nowX = x(now()), mark = svg("line", { x1: nowX, x2: nowX, y1: 6, y2: 6 + height, class: "now-line" }), cursor = svg("g", { class: "cursor", visibility: "hidden" }, svg("line", { y1: 6, y2: 6 + height }), svg("circle", { r: 4 })), tip = h("output.tip", { hidden: true });
  g.append(mark, cursor);
  const box = h("div.curve-box", g, tip);
  const move = e => {
    const r = g.getBoundingClientRect(), k = clamp(round(((e.clientX - r.left)/r.width*W - left)/w*96), 0, 96), px = x(at(k)), a = alts[k];
    cursor.setAttribute("visibility", "visible"); cursor.children[0].setAttribute("x1", px); cursor.children[0].setAttribute("x2", px); cursor.children[1].setAttribute("cx", px); cursor.children[1].setAttribute("cy", y(a));
    tip.hidden = false; tip.style.left = clamp(px/W*100, 16, 84) + "%"; setText(tip, `${new Date(at(k)).toLocaleTimeString(lang, { hour: "2-digit", minute: "2-digit" })}  ${degText(a)}`);
  };
  box.addEventListener("pointermove", move); box.addEventListener("pointerdown", move); box.addEventListener("pointerleave", () => { tip.hidden = true; cursor.setAttribute("visibility", "hidden"); });
  return box;
}
