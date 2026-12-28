// Tab "Move": direction buttons, tracking, park, home, goto to typed coordinates

tabs.move = { title: T("Move", "Bouger"), icon: "move", make() {
  const next = h("div.next"), padBox = directionPad();
  const track = toggle(T("Tracking", "Suivi"), T("follows the turning sky", "suit la rotation du ciel"), on => tell("", on ? "1Te" : "1Td"));
  const rate = segmented(T("Tracking rate", "Vitesse de suivi"), [["TQ", T("Stars", "Étoiles")], ["TL", T("Moon", "Lune")], ["TS", T("Sun", "Soleil")], ["TK", "King"]], v => tell("", "-" + v));
  const park = action(T("Park", "Garer"), () => tell(T("On its way to the park position.", "En route vers la position de parking."), "1hP"));
  const unpark = action(T("Un-Park", "Sortir du parking"), () => tell(T("The mount is ready.", "La monture est prête."), "1hR"), ".main");
  const home = action(T("Go Home", "Aller au départ"), () => tell(T("On its way home.", "En route vers la position de départ."), "-hC"));
  const more = h("details", h("summary", T("Park and home positions", "Positions de parking et de départ")),
    h("p", T("The park position is where the mount waits between two nights. It can be switched off there and it finds the sky again.", "La position de parking est celle où la monture attend entre deux nuits. On peut la couper là, elle retrouve le ciel ensuite.")),
    action(T("Park here from now on", "Garer ici désormais"), async () => { if (await question(T("Change the park position?", "Changer la position de parking ?"), T("The mount will park at the place where it is now.", "La monture se garera à l'endroit où elle est maintenant."), T("Park here", "Garer ici"))) await tell(T("Park position saved.", "Position de parking enregistrée."), "1hQ"); }),
    h("p", T("Home is the position where the saddle is above the mount and its groove points at the pole. If the mount was turned by hand, put it there, then tell it.", "Au départ, la selle est au-dessus de la monture et sa rainure vise le pôle. Si la monture a été tournée à la main, mettez-la dans cette position, puis dites-le-lui.")),
    action(T("Home (Reset)", "La monture est au départ"), async () => { if (await question(T("Is the mount really at its home position?", "La monture est-elle vraiment à sa position de départ ?"), [T("Saddle above the mount, its groove pointing at the pole.", "Selle au-dessus de la monture, sa rainure vers le pôle."), T("Hold the tube: this switches the motors off, and DEC has no brake.", "Tenez le tube : les moteurs seront coupés, et l'axe DEC n'a pas de frein."), T("The mount will forget where it was and its alignment.", "La monture oubliera où elle était et son alignement.")], T("It is at home", "Elle y est"), true)) await tell(T("Home position set.", "Position de départ réglée."), "-hF"); }));

  // goto to numbers
  const kind = segmented(T("Coordinates", "Coordonnées"), [["eq", T("RA, Dec", "AD, Déc")], ["hz", T("Altitude, azimuth", "Hauteur, azimut")]], v => { way = v; kind.set(v); names(); });
  let way = "eq";
  const one = h("input", { type: "text", autocomplete: "off", spellcheck: false }), two = h("input", { type: "text", autocomplete: "off", spellcheck: false }), oneText = h("b"), twoText = h("b"), hint = h("small");
  const names = () => {
    setText(oneText, way === "eq" ? T("Right ascension", "Ascension droite") : T("Altitude", "Hauteur")); setText(twoText, way === "eq" ? T("Declination", "Déclinaison") : T("Azimuth", "Azimut"));
    one.placeholder = way === "eq" ? "5h 35m 17s" : "45°"; two.placeholder = way === "eq" ? "-5° 23′ 28″" : "180°"; one.value = two.value = "";
    setText(hint, way === "eq" ? T("Coordinates of now, or J2000 with the button below. Hours then degrees, spaces are enough: 5 35 17", "Coordonnées du jour, ou J2000 avec le bouton. Des heures puis des degrés, des espaces suffisent : 5 35 17") : T("The mount goes there, then follows the stars.", "La monture y va, puis suit les étoiles."));
    show(show2000, way === "eq");
  };
  const typed = () => {
    const a = parseTyped(one.value), b = parseTyped(two.value);
    const good = way === "eq" ? a >= 0 && a < 24 && abs(b) <= 90 : abs(a) <= 90 && b >= 0 && b <= 360;
    if (!good) say(T("Check the two numbers.", "Vérifiez les deux nombres."), "bad");
    return good ? [a, b] : null;
  };
  const show2000 = toggle("J2000", T("as in most lists and books", "comme dans la plupart des listes et des livres"), on => { show2000.set(on); });
  show2000.set(true);
  const toPoint = () => {
    const t = typed(); if (!t) return null;
    if (way === "hz") return t;
    let v = vec(t[0]*HOUR, t[1]*DEG); if (show2000.getAttribute("aria-checked") === "true") v = ofDate(v, frame(now()));
    return point(...angles(v), `${raText(t[0]*HOUR, true)} ${decText(t[1]*DEG, true)}`);
  };
  const go = action(T("Go to", "Pointer"), async () => {
    const p = toPoint(); if (!p) return;
    if (way === "eq") { choose(p); return goTo(p); }
    const v = vec(...equatorial(p[1]*DEG, p[0]*DEG, siderealTime(now(), place()[1]), place()[0]));
    if (nearSun(v) < 10 && !await question(T("This is very close to the Sun", "C'est tout près du Soleil"), T("Go there only if the solar filter is in place.", "N'y allez que si le filtre solaire est en place."), T("The filter is in place", "Le filtre est en place"), true)) return;
    const lines = [`1Sa${decCommand(p[0]*DEG)}`, `1Sz${azCommand(p[1]*DEG)}`, "0MA"]; if (M.parked) lines.unshift("1hR"); else if (!M.tracking) lines.unshift("1Te");
    await tell(T("On its way.", "En route."), ...lines);
  }, ".main.grow");
  kind.set(way);

  const flip = action(T("Change the side of the pier", "Changer de côté du pied"), async () => { if (await question(T("Turn the telescope to the other side?", "Passer le télescope de l'autre côté ?"), T("The mount makes a large movement and comes back to the same target. Watch the cables.", "La monture fait un grand mouvement et revient sur la même cible. Surveillez les câbles."), T("Turn", "Retourner"))) await tell(T("Meridian flip.", "Retournement en cours."), "0MN"); });
  const resume = action(T("Continue the flip", "Continuer le retournement"), () => tell("", "-SX99,1"), ".main");

  const box = h("div",
    next, panel("", padBox),
    panel("", track, rate),
    panel(T("Park and home", "Parking et départ"), h("div.row", park, unpark, home, resume), more),
    panel(T("Go to coordinates", "Pointer des coordonnées"), kind, h("div.two", h("label.field.tall", oneText, one), h("label.field.tall", twoText, two)), hint, show2000, h("div.row", go)),
    panel(T("Meridian", "Méridien"), h("div.row", flip)));
  names();
  this.update = () => {
    padBox.update(); track.set(M.tracking); rate.set(M.rate);
    show(park, !M.parked); show(unpark, M.parked); show(resume, !!M.waiting);
    const usable = M.known && !M.slewing && !M.homing && !M.parking;
    for (const b of [park, home, flip, go]) if (!b.dataset.busy) b.disabled = !usable; home.disabled ||= M.parked;
    track.disabled = !M.known || M.parked; for (const b of rate.children) b.disabled = !M.known || M.parked;
    show(rate, M.tracking);
    if (!home.dataset.busy) setText(home, /^1/.test(V["h?"]) ? T("Find Home", "Chercher le départ") : T("Go Home", "Aller au départ"));
    const text = M.parked ? T("The mount is parked. Unpark it to begin.", "La monture est garée. Sortez-la du parking pour commencer.")
      : M.known && M.timeKnown && !M.tracking && !M.moving && M.home ? T("Ready. Choose an object, or start tracking.", "Prête. Choisissez un objet, ou lancez le suivi.") : "";
    if (next.textContent !== text) next.replaceChildren(text ? h("p", text) : ""); show(next, !!text);
  };
  return box;
} };
