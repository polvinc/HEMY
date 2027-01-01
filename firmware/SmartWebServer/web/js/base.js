// Tab "Base": the motorized Polar Base, through the mount. Only HEMY v2.1 has it: V._base is then "1".
// The commands are described in src/plugins/baseLink/BaseLink.h of OnStepX:
//   :XBS#  age of the last line of the base in 0.1 s, 1 if the computer has the base, length of its state, its last short answer
//   :XBP#  <Idle|MPos:azimuth,altitude,...>, 18000 = one degree      :XBR[n]#  its state <BASE|...>, in parts of 60 letters
//   :XBT[order]#  sends one order, 1 = sent
// The mount asks the base only while this page asks the mount. A move that nobody watches is stopped by the base after about ten seconds.
// What the base says is shown as text, never as HTML.

const base = { age: -1, used: false, length: 0, answer: "", az: NaN, alt: NaN, moving: false, state: {}, stateAt: -1e9, since: 0, ready: false, busy: false, stopped: 0 };
const BASE_PART = 60;

async function readBase() {
  const a = await ask("*XBS", "*XBP"), m = a.ok && /^(-?\d+),([01]),(\d+),(.*)$/.exec(a.r[0]);
  if (!m) return false;
  base.used = m[2] === "1"; base.age = +m[1]; base.length = +m[3]; base.answer = m[4];
  const p = /^<(\w+)\|MPos:(-?[\d.]+),(-?[\d.]+)/.exec(a.r[1]), moved = base.moving;
  base.moving = !!p && p[1] !== "Idle"; base.az = p ? p[2]/18000 : NaN; base.alt = p ? p[3]/18000 : NaN;
  if (moved && !base.moving) base.stateAt = -1e9;
  // while the computer has the base, nobody asks it for its state: the last one may be old
  const age = performance.now() - base.stateAt;
  if (base.length && !base.used && !base.moving && age > 4000) await readBaseState();
  return true;
}
// at most three parts together: a direction button of another phone must not wait
async function readBaseState() {
  let text = ""; const parts = min(10, Math.ceil(base.length/BASE_PART));
  for (let i = 0; i < parts; i += 3) {
    const a = await ask(...[i, i + 1, i + 2].filter(n => n < parts).map(n => "*XBR" + n));
    if (!a.ok) return;
    text += a.r.join("");
  }
  // it may have changed between two parts: then it is read again a second later
  if (text.length !== base.length || !/^<BASE\|.*\|>$/.test(text)) return;
  base.state = Object.fromEntries(text.slice(6, -2).split("|").map(f => [f.slice(0, f.indexOf(":")), f.slice(f.indexOf(":") + 1)]));
  base.stateAt = performance.now();
}
// Only with its tab open, or until the move that was started there has ended
(async () => {
  for (;; await wait(base.ready ? 900 : 200)) {
    if (V._base !== "1" || !M.linked || document.hidden || (current !== "base" && !base.moving)) { base.ready = false; base.age = -1; base.since = performance.now(); continue; }
    if (!base.ready) { base.ready = true; base.stateAt = -1e9; }
    if (!base.busy) await readBase();
    if (current === "base") redraw("base");
  }
})();
const baseAnswers = () => base.age >= 0 && base.age < 35;

// what the base says, in the language of the page. An unknown text is shown as it is
function baseText(text) {
  const t = String(text).replace(/^error:? ?/, "");
  const range = /with the rod of (\d+) mm the (gap|latitude) is ([\d.]+) to ([\d.]+)/.exec(t);
  if (range) {
    const [, rod, what, low, high] = range.map(comma);
    return what === "gap" ? T(`With the rod ${rod}, the gap is ${low} to ${high} mm. Check the rod and the measure.`, `Avec la tige ${rod}, la cote va de ${low} à ${high} mm. Vérifiez la tige et la mesure.`)
      : T(`With the rod ${rod}, the latitude is ${low}° to ${high}°.`, `Avec la tige ${rod}, la latitude va de ${low}° à ${high}°.`);
  }
  for (const [sign, en, fr] of [
    [/^with the rod/, "Not possible with this rod. Check the rod and the measure.", "Impossible avec cette tige. Vérifiez la tige et la mesure."],
    [/^the motor drivers/, "Its motors have no 12 V. Look at its main switch and at the fuse.", "Ses moteurs n'ont pas le 12 V. Regardez son interrupteur et le fusible."],
    [/^a motor driver is/, "A motor is too hot. Wait a moment.", "Un moteur est trop chaud. Attendez un moment."],
    [/^service mode/, "The base is in bench mode: end it from its own USB port, or wait 10 minutes.", "La base est en mode d'essai : arrêtez-le par sa propre prise USB, ou attendez 10 minutes."],
    [/^(the )?rod (is )?(not known|was never)/, "Tell the base which rod it has, below.", "Dites à la base quelle tige elle a, plus bas."],
    [/^the rod was changed/, "The rod was changed.", "La tige a été changée."],
    [/^position to conf|^to be conf/, "The base was switched off. Did anybody turn its wheels since then?", "La base a été coupée. Quelqu'un a-t-il tourné ses molettes depuis ?"],
    [/^position unkno|^never told/, "Tell the base where it stands, below.", "Dites à la base où elle est, plus bas."],
    [/^azimuth not kno/, "The azimuth is not known: put it in its middle, then use the first button.", "L'azimut n'est pas connu : mettez-le au milieu, puis utilisez le premier bouton."],
    [/^no place was to/, "First give the place of the middle, with the first button above.", "Donnez d'abord la place du milieu, avec le premier bouton ci-dessus."],
    [/^the mount is mov/, "The mount is moving: the base waits.", "La monture bouge : la base attend."],
    [/^wait until the /, "Wait until the motors stand still.", "Attendez l'arrêt des moteurs."],
    [/12 V was cut during/, "The 12 V was cut during a move.", "Le 12 V a été coupé pendant un mouvement."],
    [/^the drivers stop|^a driver switche|^lost during/, "A motor stopped by itself during a move.", "Un moteur s'est arrêté tout seul pendant un mouvement."],
    [/^not known since|^the last positio|^several power-u|^moves were count/, "Too much has happened since the last measure.", "Il s'est passé trop de choses depuis la dernière mesure."],
    [/^a motor was inve/, "The direction of a motor was changed.", "Le sens d'un moteur a été changé."],
    [/^$/, "The base refused.", "La base a refusé."]
  ]) if (sign.test(t)) return T(en, fr);
  return T("The base says: ", "La base dit : ") + t;
}

// Sends one order and waits for the answer of the base. Gives true if it is "ok"
async function tellBase(order, done) {
  base.busy = true;
  try {
    const a = await ask("*XBT" + order);
    if (!a.ok) { say(errorText(a.e), a.e === -3 ? "" : "bad"); return false; }
    if (a.r[0] !== "1") { say(T("Not sent: the computer is using the base.", "Pas envoyé : l'ordinateur utilise la base."), "bad"); return false; }
    base.answer = "";
    for (let i = 0; i < 12 && !base.answer; i++) { await wait(120); await readBase(); }
    if (/^ok/.test(base.answer)) { base.stateAt = -1e9; if (done) say(done); return true; }
    say(base.answer ? baseText(base.answer) : T("The base did not answer.", "La base n'a pas répondu."), "bad");
    return false;
  } finally { base.busy = false; }
}

// One step of one axis, in arcminutes. The answer "ok" only says that the order is understood: look at what the base really does
async function stepBase(az, alt) {
  const from = base.az, up = base.alt, limits = (base.state.limits || "").split(",").map(parseFloat), [low, high] = az ? limits : limits.slice(2);
  const to = az ? from + az/60 : up + alt/60;
  if (to < low - .001 || to > high + .001) {
    const [a, b] = [low, high].map(x => comma(numText(x, 1)) + "°");
    say(T(`End of the travel of the motor: ${a} to ${b}.`, `Limite du moteur : de ${a} à ${b}.`), "bad"); return;
  }
  const stops = base.stopped, missing = () => abs((az ? base.az - from : base.alt - up)*60 - (az || alt)) > .06;
  if (!await tellBase(`$R=${az},${alt}`)) return;
  base.busy = true;
  try {
    // it also takes up its play, there and back. The mount asks for the position once a second: too short a step is sure after three seconds only
    for (let still = 0, end = performance.now() + 90000; still < 7 && (base.moving || missing()) && performance.now() < end;) {
      await wait(400);
      if (!await readBase() || !baseAnswers() || base.stopped !== stops) return;
      still = base.moving ? 0 : still + 1; redraw("base");
    }
  } finally { base.busy = false; }
  if (missing()) say(T("The base stopped before the end of the step.", "La base s'est arrêtée avant la fin du pas."), "bad");
}

// STOP is for both: the module stops the mount, then the base. Here only: has the base heard it?
async function watchBaseStop() {
  base.stopped++;
  if (V._base !== "1" || (!base.moving && (current !== "base" || !baseAnswers()))) return;
  for (let i = 0; i < 4; i++) {
    await wait(500);
    if (await readBase() && baseAnswers() && /^ok/.test(base.answer)) { say(T("STOP received by the base.", "STOP reçu par la base."), "plain"); base.moving = false; redraw("base"); return; }
    await ask("*XBT!");
  }
  say(T("The base did not hear STOP: use its main switch.", "La base n'a pas reçu le STOP : coupez son interrupteur."), "bad");
}

tabs.base = { title: T("Base", "Base"), icon: "base", make() {
  const text = h("p.base-text", { role: "status" }), reason = h("p"), az = h("b"), alt = h("b"), gap = h("b");
  const part = (name, e) => h("div", h("small", name), e);
  let step = store.get("baseStep", 1);
  const steps = segmented(T("Size of one step, in arcminutes", "Taille d'un pas, en minutes d'arc"), [.1, 1, 5, 10, 30].map(n => [n, comma(n) + "′"]), n => { step = n; store.set("baseStep", n); steps.set(n); });
  steps.set(step);
  const arrow = (place_, picture, name, title, x, y) => { const b = action(name, () => stepBase(x*step, y*step), "." + place_); b.prepend(icon(picture)); b.setAttribute("aria-label", title); return b; };
  const up = arrow("up", "north", "ALT +", T("Raise the axis", "Monter l'axe"), 0, 1), down = arrow("down", "south", "ALT −", T("Lower the axis", "Baisser l'axe"), 0, -1);
  const left = arrow("left", "left", "AZ −", T("Turn anticlockwise", "Tourner dans le sens antihoraire"), -1, 0), right = arrow("right", "right", "AZ +", T("Turn clockwise", "Tourner dans le sens horaire"), 1, 0);
  const stop = h("button.base-stop", { onclick: stopAll }, "STOP");
  const arrows = h("div.arrows", up, left, stop, right, down);

  const confirm_ = action(T("Nobody turned them: same position", "Personne : même position"), () => tellBase("$BASE=confirm", T("The base knows where it is.", "La base sait où elle est.")), ".main");
  const rods = [["91", "91"], ["104", "104"], ["111", "111"]];
  const rod = segmented(T("Threaded rod", "Tige filetée"), rods, async v => {
    if (v === base.state.rod) return;
    if (await question(T(`Is the rod ${v} in the base?`, `La tige ${v} est-elle dans la base ?`), T(`It is ${+v + 9} mm long from end to end. Afterwards, tell the base again where it stands.`, `Elle mesure ${+v + 9} mm d'un bout à l'autre. Ensuite, redites à la base où elle est.`), T("Yes", "Oui"))) await tellBase("$BASE=rod," + v, T(`Rod ${v}.`, `Tige ${v}.`));
  });
  const size = h("input", { type: "text", inputMode: "decimal", autocomplete: "off", maxLength: 6, placeholder: comma("17.7") }); size.style.width = "6em";
  const tellGap = middle => async () => {
    const x = parseFloat(size.value.replace(",", "."));
    if (!(x >= 0 && x <= 60)) { say(T("Type the gap first, in mm.", "Tapez d'abord la cote, en mm."), "bad"); return; }
    if (await tellBase(`$BASE=gap,${x}${middle ? ",middle" : ""}`, T("The base knows where it is.", "La base sait où elle est."))) size.value = "";
  };
  const both = action(T("Azimuth in its middle, and this gap", "Azimut au milieu, et cette cote"), tellGap(true), ".main"), only = action(T("Only the gap", "Seulement la cote"), tellGap(false));
  const always = toggle(T("Always start there", "Toujours partir de là"), T("At power-up, the base takes this middle and this gap for granted: set both by hand first.", "À la mise sous tension, la base se croit à ce milieu et à cette cote : réglez les deux à la main avant."), on => tellBase("$BASE=start," + (on ? "marks" : "ask")));

  const now_ = panel("", text, reason, confirm_, h("div.now", part(T("Azimuth", "Azimut"), az), part("Latitude", alt), part(T("Gap", "Cote"), gap)));
  const move = panel(T("Move", "Bouger"), arrows, h("small", T("One press, one step:", "Un appui, un pas :")), steps, h("p.fine", T("AZ + turns the base clockwise, seen from above. ALT + raises the axis. No end switches: keep a hand near the main switch.", "AZ + tourne la base dans le sens horaire, vue de dessus. ALT + monte l'axe. Pas de fin de course : gardez une main près de l'interrupteur.")));
  const setup = panel(T("Where the base stands", "Où est la base"),
    h("small", T("1. The threaded rod in the base", "1. La tige filetée de la base")), rod,
    h("small", T("2. Its main switch off. Turn the azimuth wheel until the sides of the two plates are flush.", "2. Son interrupteur coupé. Tournez la molette d'azimut jusqu'à ce que les côtés des deux plaques soient alignés.")),
    h("small", T("3. Measure the gap with a caliper, from the nut under the bar to the metal of the yoke, to 0.3 mm.", "3. Mesurez la cote au pied à coulisse, de l'écrou sous la barre au métal de l'étrier, à 0,3 mm près.")),
    h("label.field", h("span", h("b", T("Gap", "Cote"))), h("span.value", size, h("em", "mm"))),
    h("small", T("4. Main switch on, then:", "4. Interrupteur en marche, puis :")), h("div.row", both, only),
    always);
  const box = h("div", now_, move, setup);

  this.update = () => {
    const s = base.state, here = M.linked && V._base === "1", talks = here && baseAnswers(), free = talks && !base.used;
    const read = free && base.stateAt > 0, known = read && s.pos === "known", blocked = read && s.blocked !== "no" ? s.blocked : "";
    const early = performance.now() - base.since < 4000;
    setText(text, !M.linked ? T("The mount does not answer.", "La monture ne répond pas.") : base.used ? T("The computer is using the base. Disconnect it there to use these buttons. STOP always works.", "L'ordinateur utilise la base. Déconnectez-la là-bas pour utiliser ces boutons. STOP marche toujours.")
      : !talks ? early ? T("Looking for the base…", "Recherche de la base…") : T("The base does not answer. Look at its cable and its main switch.", "La base ne répond pas. Regardez son câble et son interrupteur.")
      : base.moving ? T("The base is moving.", "La base bouge.") : !read ? T("Reading the base…", "Lecture de la base…") : blocked ? baseText(blocked) : T("Ready.", "Prête."));
    const why = read && !known && s.pos === "unknown" && !/never|asked/.test(s.why) ? baseText(s.why) : "";
    setText(reason, why); show(reason, !!why);
    show(confirm_, read && s.pos === "to-confirm" && !blocked.startsWith("rod"));
    const degrees = (x, sign) => comma((x > 0 && sign ? "+" : "") + numText(x, 2)) + "°";
    const shown = known && (!blocked || /^the mount/.test(blocked));   // after a power cut the two do not go together for a moment
    setText(az, shown && !isNaN(base.az) ? degrees(base.az, true) : "–"); setText(alt, shown && !isNaN(base.alt) ? degrees(base.alt) : "–"); setText(gap, shown && s.gap !== "-" ? comma(s.gap) + " mm" : "–");
    const limits = (s.limits || "").split(","), ready = known && !blocked && !base.moving && !base.busy;
    for (const [b, limit] of [[up, 2], [down, 2], [left, 0], [right, 0]]) if (!b.dataset.busy) b.disabled = !ready || limits[limit] === "none";
    const settable = read && !base.moving && !base.busy;
    rod.set(read ? s.rod : ""); for (const b of rod.children) b.disabled = !settable;
    for (const b of [both, only, confirm_, always]) if (!b.dataset.busy) b.disabled = !settable;
    if (!only.dataset.busy) only.disabled ||= !known; both.disabled ||= settable && !+s.rod;
    if (read) always.set(s.start === "marks");
    size.disabled = !settable;
  };
  return box;
} };
