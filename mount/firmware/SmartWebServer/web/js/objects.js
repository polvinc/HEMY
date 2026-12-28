// Tab "Objects": search, lists, objects saved in the mount

const LISTS = [
  ["now", T("Best now", "En ce moment"), () => sky.dso.filter(o => (o.messier || o.caldwell || o.common) && (o.mag ?? 99) < 9.5)],
  ["planets", T("Planets", "Planètes"), () => sky.planets], ["messier", "Messier", () => sky.dso.filter(o => o.messier).sort((a, b) => a.messier - b.messier)],
  ["caldwell", "Caldwell", () => sky.dso.filter(o => o.caldwell).sort((a, b) => a.caldwell - b.caldwell)],
  ["galaxies", T("Galaxies", "Galaxies"), () => sky.dso.filter(o => o.type === 8 || o.type === 14)], ["nebulae", T("Nebulae", "Nébuleuses"), () => sky.dso.filter(o => [5, 6, 7, 13].includes(o.type))],
  ["clusters", T("Clusters", "Amas"), () => sky.dso.filter(o => o.type === 3 || o.type === 4)], ["stars", T("Stars", "Étoiles"), () => sky.named.filter(o => o.name !== o.words && o.common)], ["mine", T("Mine", "Les miens"), () => mine.list || []]
];
const mine = { list: null, busy: false };

// objects of the mount: catalog 0 of the library of OnStepX, shared by all the phones and by the hand controllers. 11 letters, positions of date
// Reading them takes the mount up to 4 seconds, and it does not hear STOP meanwhile: never during a movement.
const memoryFree = () => {
  if (!M.moving && !M.parking) return true;
  say(T("The list in the mount can be used when it has stopped.", "La liste de la monture est accessible quand elle est arrêtée."), "plain"); return false;
};
async function readMine() {
  if (mine.busy || !M.known || !memoryFree()) return;
  mine.busy = true; redraw("mine"); const list = [];
  let a = await ask("1Lo0", "*LI");
  for (let n = 0; a.ok && n < 200; n += 8) {
    a = await ask(...(n ? [] : ["1Lo0"]), ...Array(8).fill("*LR"));
    const rows = a.r.filter(r => r.includes(","));
    for (const r of rows) {
      const [name, code, ra, dec] = r.split(",");
      if (name && name[0] !== "$" && dec) { const p = point(parseMount(ra)*HOUR, parseMount(dec)*DEG, name.replace(/_/g, " "), code); p.key = "m" + list.length; p.mine = list.length; list.push(p); }
    }
    if (rows.length < 8 || rows.some(r => !r.split(",")[3])) break;
  }
  mine.busy = false; if (a.ok) mine.list = list;
  redraw("mine");
}
async function saveObject(o) {
  if (!memoryFree()) return;
  const at = locate(o), d = h("input", { type: "text", maxLength: 11, value: (o.codes[0] || o.name).replace(/\s+/g, o.codes[0] ? "" : " ").slice(0, 11) });
  if (!await question(T("Save in the mount", "Garder dans la monture"), [d, T("Every phone will find it in the list “Mine”. 11 letters at most, without accents.", "Tous les téléphones le trouveront dans la liste « Les miens ». 11 lettres au plus, sans accents.")], T("Save", "Garder"))) return;
  const name = d.value.normalize("NFD").replace(/[^\w +.()-]/g, "").trim().replace(/ /g, "_").slice(0, 11);
  if (!name) return say(T("Give it a name.", "Donnez-lui un nom."), "bad");
  if (await tell(T("Saved in the mount.", "Gardé dans la monture."), `1Sr${raCommand(at.ra)}`, `1Sd${decCommand(at.dec)}`, "1Lo0", `1LW${name},${o.code || "UNK"}`)) readMine();
}
async function forgetObject(o) {
  if (!memoryFree()) return;
  if (!await question(T(`Forget ${o.name}?`, `Oublier ${o.name} ?`), T("It is erased from the memory of the mount.", "Il est effacé de la mémoire de la monture."), T("Forget", "Oublier"), true)) return;
  // the list may have changed on another phone: look at the name before
  const a = await ask("1Lo0", `-LC${o.mine + 1}`, "*LI");
  if (a.ok && a.r[2].split(",")[0].replace(/_/g, " ") === o.name) await tell(T("Forgotten.", "Oublié."), "-LD"); else say(T("The list has changed. Look again.", "La liste a changé. Regardez de nouveau."), "bad");
  choose(null); readMine();
}

tabs.objects = { title: T("Objects", "Objets"), icon: "objects", make() {
  let list = store.get("list", "now"), limit = 40, rows = [], sorted = "";
  const query = h("input", { type: "search", placeholder: T("M31, Vega, Orion, NGC 7000…", "M31, Véga, Orion, NGC 7000…"), "aria-label": T("Search", "Rechercher"), autocomplete: "off", autocapitalize: "off", spellcheck: false, enterKeyHint: "search", oninput() { limit = 40; fill(); }, onkeydown(e) { if (e.key === "Enter" && rows[0]) { pickRow(rows[0].o); query.blur(); } } });
  const chips = h("div.chips", { role: "radiogroup", "aria-label": T("List", "Liste") }, LISTS.map(([id, text]) => { const b = h("button.chip", { role: "radio", onclick() { list = id; store.set("list", id); query.value = ""; limit = 40; if (id === "mine") readMine(); fill(); box.parentNode.scrollTop = 0; } }, text); b.dataset.id = id; return b; }));
  const order = h("button.quiet.small", { onclick() { sorted = sorted ? "" : "alt"; fill(); } });
  const count = h("small"), out = h("ul.objects"), more = h("button.quiet", { onclick() { limit += 80; fill(); } }, T("Show more", "En voir plus"));
  const pickRow = o => { if (!wideScreen.matches) openTab("sky"); choose(o, true); };
  const fill = () => {
    if (!sky.ready) { out.replaceChildren(h("li.empty", T("Loading the sky…", "Chargement du ciel…"))); return; }
    const text = query.value.trim();
    for (const c of chips.children) c.setAttribute("aria-checked", !text && c.dataset.id === list);
    let all = text ? search(text) : LISTS.find(l => l[0] === list)[2]();
    const ms = now(), [lat, lon] = place(), lst = siderealTime(ms, lon), high = o => { const p = locate(o, ms), [az, alt] = horizontal(p.ra, p.dec, lst, lat); return { o, az, alt }; };
    rows = all.map(high);
    const byHeight = !text && (list === "now" || list === "planets" || list === "galaxies" || list === "nebulae" || list === "clusters" || list === "stars" || sorted);
    if (list === "now" && !text) rows = rows.filter(r => r.alt > 25*DEG && !(r.alt > M.maxAlt*DEG)).map(r => ({ ...r, rank: r.alt/DEG/9 - r.o.mag*1.2 + (r.o.messier ? 2 : 0) + min(3, r.o.size/8) })).sort((a, b) => b.rank - a.rank);
    else if (byHeight) rows.sort((a, b) => b.alt - a.alt);
    show(order, !text && (list === "messier" || list === "caldwell")); setText(order, sorted ? T("In order of number", "Par numéro") : T("Highest first", "Les plus hauts d'abord"));
    setText(count, rows.length ? `${rows.length} ` + (rows.length > 1 ? T("objects", "objets") : T("object", "objet")) : "");
    show(more, rows.length > limit);
    if (!rows.length) return out.replaceChildren(h("li.empty", text ? T("Nothing with this name here. The page knows Messier, Caldwell and the brighter NGC and IC objects. For the others, type the coordinates in the tab Move.", "Rien à ce nom ici. La page connaît Messier, Caldwell et les objets NGC et IC les plus lumineux. Pour les autres, tapez les coordonnées dans l'onglet Bouger.")
      : list === "mine" && mine.busy ? T("Reading the memory of the mount…", "Lecture de la mémoire de la monture…") : list === "mine" ? T("Nothing saved yet. Choose an object or a point of the map, then press Save.", "Rien de gardé pour l'instant. Choisissez un objet ou un point de la carte, puis touchez Garder.") : T("Nothing high enough now.", "Rien d'assez haut en ce moment.")));
    out.replaceChildren(...rows.slice(0, limit).map(r => h("li", h("button.object" + (r.alt < 0 ? ".low" : ""), { onclick: () => pickRow(r.o) },
      h("span", h("b", r.o.name), h("small", [r.o.common, r.o.kindText].filter(Boolean).join(", "))),
      h("span.mag", r.o.mag !== null && r.o.mag !== undefined ? comma(numText(r.o.mag, 1)) : ""),
      h("span.alt", r.alt < 0 ? T("set", "couché") : [h("b", degText(r.alt)), " " + compass(r.az)])),
      r.o.mine !== undefined && h("button.quiet.square", { "aria-label": T("Forget", "Oublier"), onclick: () => forgetObject(r.o) }, icon("close")))));
  };
  const box = h("div", h("div.search", icon("objects"), query), chips, h("div.row.list-head", count, h("span.legend", T("mag", "mag")), order), out, h("div.row", more));
  let filledAt = 0;
  this.open = () => { if (list === "mine" && !mine.list) readMine(); fill(); filledAt = performance.now(); };
  this.update = names => { if (names.has("mine") || names.has("sky") || performance.now() - filledAt > 60000) { filledAt = performance.now(); fill(); } };
  return box;
} };
