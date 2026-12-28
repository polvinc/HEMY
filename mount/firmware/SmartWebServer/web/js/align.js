// Tab "Align": alignment on stars, polar alignment, periodic error

tabs.align = { title: T("Align", "Aligner"), icon: "align", make() {
  let count = 3, target = null, skipped = new Set(), before = "";
  const used = [];                                    // stars that are done, to choose the next one far from them
  const steps = h("div"), padBox = directionPad(true);

  // bright stars at a comfortable height, on both sides of the meridian, far from the ones already used
  const suggest = () => {
    const ms = now(), [lat, lon] = place(), lst = siderealTime(ms, lon);
    return sky.named.filter(o => o.mag < 2.7 && !skipped.has(o.key) && !used.some(u => u.key === o.key)).map(o => {
      const p = locate(o, ms), alt = horizontal(p.ra, p.dec, lst, lat)[1]/DEG, ha = half(lst - p.ra);
      let score = -abs(alt - 50)/25 - o.mag*.35 - abs(p.dec/DEG - 15)/60;
      if (alt < 22 || alt > 80 || abs(p.dec) > 75*DEG) score -= 99;
      if (abs(ha) < 8*DEG) score -= 2;                // too close to the meridian: the mount could choose any side
      const same = used.filter(u => u.ha*ha > 0); score -= same.length*1.2;
      for (const u of used) score -= max(0, 1 - separation(u.v, p.v)/(40*DEG))*4;
      return { o, ha, v: p.v, alt, score };
    }).filter(s => s.score > -50).sort((a, b) => b.score - a.score);
  };
  const state = () => { const m = /^(\d)(\d)(\d)/.exec(V["A?"] || ""); return m ? { max: +m[1], now: +m[2], of: +m[3], on: +m[3] > 0 && +m[2] > 0 && +m[2] <= +m[3], done: +m[3] > 0 && +m[2] > +m[3] } : { on: false }; };

  const number = segmented(T("Number of stars", "Nombre d'étoiles"), [1, 2, 3, 4, 6, 9].map(n => [n, n]), n => { count = n; number.set(n); setText(advice, adviceText()); });
  const adviceText = () => count === 1 ? T("One star corrects the place where the mount points. It says nothing about the polar alignment.", "Une étoile corrige l'endroit où la monture vise. Elle ne dit rien de la mise en station.")
    : count === 2 ? T("Two stars also give an idea of the error of the polar axis.", "Deux étoiles donnent aussi une idée de l'erreur de l'axe polaire.")
    : count < 6 ? T("Three or four stars also correct the polar axis and the telescope tube. The best choice to point well.", "Trois ou quatre étoiles corrigent aussi l'axe polaire et le tube. Le bon choix pour bien pointer.") : T("Six stars or more: the best choice to set the polar axis. With three or four stars its figure can be wrong by several minutes of arc.", "Six étoiles ou plus : le bon choix pour régler l'axe polaire. Avec trois ou quatre, sa mesure peut se tromper de plusieurs minutes d'arc.");
  const advice = h("p", adviceText());
  const begin = action(T("Start the alignment", "Commencer l'alignement"), async () => {
    if (!await question(T("Is the mount at its home position?", "La monture est-elle à sa position de départ ?"), [T("The alignment starts from there: saddle above the mount, its groove pointing at the pole.", "L'alignement part de là : selle au-dessus de la monture, sa rainure vers le pôle."), T("The previous alignment is forgotten.", "L'alignement précédent est oublié.")], T("Start", "Commencer"))) return;
    used.length = 0; skipped.clear(); target = lastGoto = null;
    await tell("", "1A" + count);
  }, ".main.grow");

  const chosenText = h("b"), chosenHint = h("small"), title = h("h3");
  const goStar = action(T("Go to this star", "Pointer cette étoile"), async () => { if (target) { choose(target.o); await goTo(target.o); } }, ".main.grow");
  const accept = action(T("It is in the middle", "Elle est au milieu"), async () => {
    if (!target) return;
    // OnStepX compares the place of the last goto with the place where the buttons have brought the telescope.
    // Not :CM#, that also accepts a star: it mixes positions with and without refraction, and finds errors on a perfect mount
    const at = locate(target.o), a = await tell("", `1Sr${raCommand(at.ra)}`, `1Sd${decCommand(at.dec)}`, "1A+"); if (!a) return;
    used.push(target); target = null; choose(null);
    say(state().of > used.length ? T("Good. Next star.", "Bien. Étoile suivante.") : T("Alignment finished.", "Alignement terminé."));
  }, ".main.grow");
  const working = h("div", title, h("div.star-now", icon("star"), h("span", chosenText, chosenHint)), h("div.row", goStar), h("p", T("Then bring the star to the middle of the picture with the buttons. Finish with the same two directions each time.", "Amenez ensuite l'étoile au milieu de l'image avec les touches. Finissez toujours par les deux mêmes directions.")), padBox, h("div.row", accept),
    h("div.row", action(T("Another star", "Une autre étoile"), async () => { if (target) skipped.add(target.o.key); target = null; }, ".quiet"), action(T("Give up", "Abandonner"), async () => { if (await question(T("Give up the alignment?", "Abandonner l'alignement ?"), T("Return the mount to its home position to start again.", "Ramenez la monture à sa position de départ pour recommencer."), T("Give up", "Abandonner"), true)) await tell("", "-hC"); }, ".quiet")));
  const start = h("div", number, advice, h("div.row", begin));

  const altError = h("b"), azError = h("b"), altHow = h("small"), azHow = h("small");
  const refine = action(T("Correct the polar axis", "Corriger l'axe polaire"), async () => {
    if (await question(T("Correct the polar axis", "Corriger l'axe polaire"), [T("First go to a bright star near the meridian, not far from the celestial equator, and bring it to the middle.", "Pointez d'abord une étoile brillante près du méridien, pas loin de l'équateur céleste, et amenez-la au milieu."), T("The mount then moves away by the measured error. Bring the star back to the middle with the screws of the tripod head, not with the buttons.", "La monture s'écarte alors de l'erreur mesurée. Ramenez l'étoile au milieu avec les vis de la tête du trépied, pas avec les touches."), T("Then make a new alignment.", "Refaites ensuite un alignement.")], T("Move away", "S'écarter"))) await tell(T("Now use the screws of the head.", "Utilisez maintenant les vis de la tête."), "0MP");
  });
  const saveModel = action(T("Keep this alignment", "Garder cet alignement"), () => tell(T("Alignment saved in the mount.", "Alignement gardé dans la monture."), "1AW"));
  const polar = panel(T("Polar axis", "Axe polaire"), h("div.now", h("div", h("small", T("In altitude", "En hauteur")), altError, altHow), h("div", h("small", T("In azimuth", "En azimut")), azError, azHow)), h("p", T("Measured by the last alignment. Take six stars for a good figure.", "Mesuré par le dernier alignement. Prenez six étoiles pour une bonne mesure.")), h("div.row", refine, saveModel));

  // periodic error correction
  const pecText = h("p");
  const pecPlay = toggle(T("Correction in use", "Correction active"), T("replays what was learned", "rejoue ce qui a été appris"), on => tell("", on ? "-$QZ+" : "-$QZ-"));
  const pecLearn = action(T("Learn", "Apprendre"), async () => { if (await question(T("Learn the periodic error?", "Apprendre l'erreur périodique ?"), [T(`Autoguiding must run during a full turn of the worm: ${pecTurn()}. The recording begins by itself at the next turn.`, `L'autoguidage doit fonctionner pendant un tour complet : ${pecTurn()}. L'enregistrement commence de lui-même au tour suivant.`), T("It is mixed with what was already learned.", "Il est mélangé à ce qui était déjà appris.")], T("Learn", "Apprendre"))) await tell("", "-$QZ/"); });
  const pecTurn = () => `${round((parseFloat(V.GXE8) || 864)/60)} minutes`;
  const pecSave = action(T("Save", "Enregistrer"), () => tell(T("Saved.", "Enregistré."), "-$QZ!")), pecErase = action(T("Erase", "Effacer"), async () => { if (await question(T("Erase what was learned?", "Effacer ce qui a été appris ?"), T("The recording has to be made again.", "L'enregistrement sera à refaire."), T("Erase", "Effacer"), true)) await tell(T("Erased.", "Effacé."), "-$QZZ"); }, ".quiet");
  const pec = panel(T("Periodic error in right ascension", "Erreur périodique en ascension droite"), pecText, pecPlay, h("div.row", pecLearn, pecSave, pecErase));

  const error = (e, plus, minus) => isNaN(e) || !e ? ["–", ""] : [abs(e) < 90 ? round(abs(e)) + "″" : comma((abs(e)/60).toFixed(1)) + "′", e > 0 ? plus : minus];
  const box = h("div", panel(T("Alignment on stars", "Alignement sur des étoiles"), start, working), polar, pec);
  this.update = () => {
    const s = state(), busy = !M.known || M.slewing || M.homing;
    show(start, !s.on); show(working, s.on); number.set(count);
    if (!begin.dataset.busy) begin.disabled = busy || !M.timeKnown || M.parked;
    if (s.on && sky.ready) {
      setText(title, T(`Star ${s.now} of ${s.of}`, `Étoile ${s.now} sur ${s.of}`));
      const list = target ? null : suggest();
      if (!target) target = list[0] || null;
      // a star chosen on the map is good too
      if (chosen && chosen.kind === "star" && chosen.key !== target?.o.key && !M.slewing) { const a = heightOf(chosen), st = siderealTime(now(), place()[1]); target = { o: chosen, v: a.v, ha: half(st - a.ra), alt: a.alt/DEG }; }
      if (target) { const a = heightOf(target.o); setText(chosenText, target.o.name); setText(chosenHint, `${target.o.common ? target.o.common + ", " : ""}mag ${comma(numText(target.o.mag, 1))}, ${degText(a.alt)} ${compass(a.az)}`); }
      else { setText(chosenText, T("No bright star is high enough", "Aucune étoile brillante n'est assez haute")); setText(chosenHint, T("Choose one on the map.", "Choisissez-en une sur la carte.")); }
      const there = !!target && lastGoto?.key === target.o.key && separation(vec(M.ra, M.dec), locate(target.o).v) < 15*DEG;   // the goto to this star was made
      if (!goStar.dataset.busy) goStar.disabled = busy || !target; if (!accept.dataset.busy) accept.disabled = busy || !target || !there;
      goStar.classList.toggle("main", !there); accept.classList.toggle("main", there);
    }
    padBox.update();
    const lat = place()[0], a = parseFloat(V.GX02), z = parseFloat(V.GX03);
    const [at, ah] = error(a, T("the axis points too high", "l'axe pointe trop haut"), T("the axis points too low", "l'axe pointe trop bas")), [zt, zh] = error(z/max(.05, cos(lat)), T("left of the pole, when you face it", "à gauche du pôle, en lui faisant face"), T("right of the pole, when you face it", "à droite du pôle, en lui faisant face"));
    setText(altError, at); setText(altHow, ah); setText(azError, zt); setText(azHow, zh);
    for (const b of [refine, saveModel]) if (!b.dataset.busy) b.disabled = busy || !(a || z);
    const q = (V["$QZ?"] || "I")[0];
    setText(pecText, { I: M.pecRecorded ? T("A recording is ready, not in use.", "Un enregistrement est prêt, pas utilisé.") : T("Nothing learned yet.", "Rien d'appris pour l'instant."), p: T("The correction starts at the next turn.", "La correction commence au prochain tour."), P: T("The correction is in use.", "La correction est utilisée."), r: T("The recording starts at the next turn.", "L'enregistrement commence au prochain tour."), R: T("Recording. Keep the autoguiding on.", "Enregistrement. Gardez l'autoguidage.") }[q] || "");
    pecPlay.set(q === "p" || q === "P"); pecPlay.disabled = !M.pecRecorded && q !== "p" && q !== "P"; if (!pecLearn.dataset.busy) pecLearn.disabled = !M.tracking || !"IpP".includes(q);
    for (const b of [pecSave, pecErase]) if (!b.dataset.busy) b.disabled = !M.pecRecorded;
  };
  return box;
} };
