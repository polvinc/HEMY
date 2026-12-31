// Tab "Settings"

let openSetting = () => {};
const DATE = s => /^(\d\d)\/(\d\d)\/(\d\d)$/.exec(s || "");
const send1 = command => ask(command).then(a => { if (!a.ok) say(errorText(a.e), "bad"); return !!a.ok; });
const sendAny = command => send1("-" + command);

// the settings of the Wi-Fi module need its password
const module = {
  password: "",
  async post(url, body, progress) {
    for (;;) {
      if (!module.password) { module.password = await askPassword(); if (!module.password) return null; }
      const a = await new Promise(done => {
        const x = new XMLHttpRequest();
        x.open("POST", url); x.setRequestHeader("X-Password", encodeURIComponent(module.password));
        if (progress) x.upload.onprogress = e => progress(e.loaded/e.total);
        x.onload = () => { let data = {}; try { data = JSON.parse(x.responseText); } catch { /* no JSON */ } done({ status: x.status, ...data }); };
        x.onerror = () => done({ status: 0, error: "network" });
        x.send(body);
      });
      if (a.status !== 403) return a;
      module.password = ""; say(T("Wrong password.", "Mot de passe incorrect."), "bad"); await wait(1000);
    }
  }
};
function askPassword() {
  return new Promise(done => {
    const input = h("input", { type: "password", autocomplete: "current-password", required: true });
    const d = h("dialog", h("form", { method: "dialog", onsubmit: () => { d.returnValue = "yes"; } }, h("h2", T("Password of the module", "Mot de passe du module")), h("p", V._pw === "default" ? T("At the first start it is: password", "Au premier démarrage c'est : password") : T("It protects the network settings and the update.", "Il protège les réglages du réseau et la mise à jour.")), input,
      h("div.row.end", h("button.quiet", { onclick: () => { input.value = ""; d.close(""); } }, T("Cancel", "Annuler")), h("button.main", { type: "submit", value: "yes" }, "OK"))));
    d.addEventListener("close", () => { d.remove(); done(input.value); });
    document.body.append(d); d.showModal(); input.focus();
  });
}
const moduleError = e => ({ too_short: T("Too short: 8 characters at least for a password.", "Trop court : 8 caractères au moins pour un mot de passe."), too_long: T("Too long.", "Trop long."), bad_address: T("This is not an address like 192.168.0.1.", "Ce n'est pas une adresse comme 192.168.0.1."), bad_value: T("This value is not possible.", "Cette valeur n'est pas possible."),
  moving: T("The mount is moving. Wait until it stops.", "La monture bouge. Attendez qu'elle s'arrête."), not_a_program: T("This file is not a program for the module.", "Ce fichier n'est pas un programme pour le module."), other_chip: T("This program is for another processor. Compile it for the ESP32-C3.", "Ce programme est pour un autre processeur. Compilez-le pour l'ESP32-C3."),
  no_room: T("The program is too large.", "Le programme est trop gros."), damaged: T("The file is damaged. The module keeps its old program.", "Le fichier est abîmé. Le module garde son ancien programme."), incomplete: T("The transfer was cut. The module keeps its old program.", "Le transfert a été coupé. Le module garde son ancien programme."), network: T("The transfer was cut. The module keeps its old program.", "Le transfert a été coupé. Le module garde son ancien programme.") }[e] || T("The module refused.", "Le module a refusé."));

tabs.settings = { title: T("Settings", "Réglages"), icon: "settings", make() {
  const fields = [], parts = {};
  const f = o => { const x = field(o); fields.push(x); return x; };
  const sw = (text, hint, read, write) => { const x = toggle(text, hint, async on => { x.disabled = true; const old = read(); if (await write(on) !== false) { x.set(on); await newValue(read, old); } x.disabled = false; x.update(); }); x.update = () => { if (!x.disabled) x.set(read()); }; fields.push(x); return x; };
  const part = (id, title, make) => {
    const body = h("div.body"), d = h("details.setting", { ontoggle() { if (d.open && !body.firstChild) { body.append(...make()); refresh(); } } }, h("summary", h("b", title), icon("down")), body);
    d.dataset.id = id; return parts[id] = d;
  };
  const number = (text, low, high) => { const x = parseFloat(text.replace(",", ".")); if (isNaN(x) || x < low || x > high) { say(T(`Between ${low} and ${high}.`, `Entre ${low} et ${high}.`), "bad"); return null; } return x; };
  const whole = (name, u, hint, item, command, low, high, show_ = x => x, back = x => x) => f({ label: name, unit: u, hint, width: "5.5em", read: () => V[item] === undefined || V[item] === "" ? "" : String(show_(parseFloat(V[item]))), write: async t => { const x = number(t, low, high); return x === null ? false : send1(command(back(round(x*10)/10))); } });

  // ---- place and time
  const clockText = h("p"), pasted = h("input", { type: "text", placeholder: "48.8584, 2.2945", autocomplete: "off", spellcheck: false });
  const angleField = (name, hint, item, west, command, most) => f({ label: name, hint, mode: "text", width: "9em", read: () => { const x = parseMount(V[item]); return isNaN(x) ? "" : comma((west ? -x : x).toFixed(4)) + "°"; }, write: async t => { const x = parseTyped(t); if (isNaN(x) || abs(x) > most) { say(T("Check this number.", "Vérifiez ce nombre."), "bad"); return false; } return send1(command(west ? -x : x)); } });
  const latCommand = x => { const p = split(x, 3, 1); return `1St${p[0]}${pad(p[1])}*${pad(p[2])}:${p[3]}`; }, lonCommand = x => { const p = split(x, 3, 1); return `1Sg${p[0]}${pad(p[1], 3)}*${pad(p[2])}:${p[3]}`; };
  const sites = segmented(T("Site", "Site"), [0, 1, 2, 3].map(n => ["" + n, "" + (n + 1)]), n => sendAny("W" + n));
  sites.update = () => { sites.set(V["W?"]); [..."MNOP"].forEach((c, i) => { const n = V["G" + c]; setText(sites.children[i], n && !/^(None|[A-P])$/.test(n) ? n.replace(/_/g, " ") : String(i + 1)); }); };
  clockText.update = () => { const z = parseMount(V.GG), d = new Date(now()); setText(clockText, !M.timeKnown ? T("The time is not set.", "L'heure n'est pas réglée.") : T("Mount: ", "Monture : ") + new Date(now() - z*3600000).toLocaleString(lang, { timeZone: "UTC", dateStyle: "medium", timeStyle: "medium" }) + `, UT ${z > 0 ? "−" : "+"}${abs(z)}. ` + T("Sidereal time: ", "Temps sidéral : ") + raText(siderealTime(+d, place()[1]), true) + "."); };
  fields.push(sites, clockText);
  part("place", T("Place and time", "Lieu et heure"), () => [
    clockText, h("div.row", action(T("Send the time of this device", "Envoyer l'heure de cet appareil"), sendTime)),
    h("p", T("The mount remembers four places.", "La monture retient quatre lieux.")), sites,
    f({ label: T("Name of this place", "Nom de ce lieu"), type: "text", max: 15, width: "9em", read: () => (V["G" + "MNOP"[+V["W?"] || 0]] || "").replace(/_/g, " ").replace(/^None$/, ""), write: t => send1("1S" + "MNOP"[+V["W?"] || 0] + t.normalize("NFD").replace(/[^\w .+-]/g, "").trim().replace(/ /g, "_").slice(0, 15)) }),
    h("label.field.tall", h("b", T("Paste the coordinates of a map", "Coller les coordonnées d'une carte")), h("small", T("Press long on your place in a map application, copy, paste here.", "Appuyez longtemps sur votre lieu dans une application de cartes, copiez, collez ici.")), h("span.value", pasted, action(T("Use", "Utiliser"), async () => {
      const m = /(-?\d+[.,]\d+)\s*[°]?\s*([NS])?\s*[,;\s]\s*(-?\d+[.,]\d+)\s*[°]?\s*([EWO])?/i.exec(pasted.value); if (!m) return say(T("Two numbers are needed, like 48.8584, 2.2945.", "Il faut deux nombres, comme 48.8584, 2.2945."), "bad");
      const num = t => parseFloat(t.replace(",", ".")), lat = num(m[1])*(/s/i.test(m[2] || "") ? -1 : 1), lon = num(m[3])*(/[wo]/i.test(m[4] || "") ? -1 : 1);
      if (abs(lat) > 90 || abs(lon) > 180) return say(T("Check the two numbers.", "Vérifiez les deux nombres."), "bad");
      if (await tell(T("Place saved.", "Lieu enregistré."), latCommand(lat), lonCommand(-lon))) pasted.value = "";
    }))),
    angleField(T("Latitude", "Latitude"), T("north is positive", "positive au nord"), "GtH", false, latCommand, 90), angleField(T("Longitude", "Longitude"), T("east is positive", "positive à l'est"), "GgH", true, lonCommand, 180),
    f({ label: T("Elevation", "Altitude"), unit: "m", width: "5.5em", read: () => V.Gv ? String(round(parseFloat(V.Gv))) : "", write: async t => { const x = number(t, -400, 6000); return x === null ? false : send1(`1Sv${x < 0 ? "-" : "+"}${abs(x)}`); } })
  ]);

  // ---- speeds
  part("speed", T("Speeds", "Vitesses"), () => [
    f({ label: T("Goto speed", "Vitesse de pointage"), hint: h("span", ""), options: [["", "–"], ["5", "50 %"], ["4", "67 %"], ["3", "100 %"], ["2", "150 %"], ["1", "200 %"]], read: () => { const now_ = parseFloat(V.GX92), base = parseFloat(V.GX93); return now_ && base ? { 50: "5", 67: "4", 100: "3", 150: "2", 200: "1" }[round(base/now_*100)] || "" : ""; },
      write: async v => { if (!v) return false; if (v < 3 && !await question(T("Faster than planned?", "Plus vite que prévu ?"), T("The motors of HEMY can stall above 100 % on 12 V. The telescope then no longer knows where it is.", "Les moteurs de HEMY peuvent décrocher au-dessus de 100 % en 12 V. Le télescope ne sait alors plus où il est."), T("Try", "Essayer"), true)) return false; return sendAny("SX93," + v); } }),
    (() => { const p = h("p"); p.update = () => setText(p, V.GX97 ? T(`${numText(parseFloat(V.GX97), 1)} degrees per second now.`, `${comma(numText(parseFloat(V.GX97), 1))} degrés par seconde actuellement.`) : ""); fields.push(p); return p; })(),
    f({ label: T("Autoguiding speed", "Vitesse d'autoguidage"), hint: T("changes only while the mount does not track", "change seulement quand la monture ne suit pas"), options: [["0", comma("0.25×")], ["1", comma("0.5×")], ["2", "1×"]], read: () => String(M.pulseRate ?? ""), write: async v => { if (M.tracking) { say(T("Stop tracking first.", "Arrêtez d'abord le suivi."), "bad"); return false; } return sendAny("R" + v); } }),
    f({ label: T("Tracking follows", "Le suivi corrige"), hint: T("on top of the turning of the sky", "en plus de la rotation du ciel"), options: [["0", T("nothing else", "rien d'autre")], ["1", T("refraction, RA", "la réfraction, AD")], ["2", T("refraction, both axes", "la réfraction, deux axes")], ["3", T("the alignment, RA", "l'alignement, AD")], ["4", T("the alignment, both axes", "l'alignement, deux axes")]], read: () => String(M.compensation ?? ""), write: v => ask(...{ 0: ["1Tn"], 1: ["1Tr", "1T1"], 2: ["1Tr", "1T2"], 3: ["1To", "1T1"], 4: ["1To", "1T2"] }[v]).then(a => { if (!a.ok) say(errorText(a.e), "bad"); return !!a.ok; }) })
  ]);

  // ---- limits and meridian
  const sign = x => (x < 0 ? "-" : "+") + pad(abs(round(x)));
  part("limits", T("Limits and meridian", "Limites et méridien"), () => [
    h("p", T("The mount refuses to go outside, and stops tracking there.", "La monture refuse d'aller au-delà, et y arrête le suivi.")),
    whole(T("Lowest altitude", "Hauteur minimale"), "°", null, "Gh", x => "1Sh" + sign(x), -30, 30), whole(T("Highest altitude", "Hauteur maximale"), "°", T("protects a tube that could touch the tripod", "protège un tube qui pourrait toucher le trépied"), "Go", x => "1So" + pad(round(x)), 60, 90),
    whole(T("Past the meridian, east side", "Après le méridien, côté est"), "°", T("telescope east of the pier", "télescope à l'est du pied"), "GXE9", x => "1SXE9," + round(x), -175, 175, x => x/4, x => x*4), whole(T("Past the meridian, west side", "Après le méridien, côté ouest"), "°", T("telescope west of the pier", "télescope à l'ouest du pied"), "GXEA", x => "1SXEA," + round(x), -175, 175, x => x/4, x => x*4),
    sw(T("Flip by itself", "Retournement automatique"), T("at the meridian limit, while it tracks", "à la limite du méridien, pendant le suivi"), () => M.autoFlip, on => send1("1SX95," + (on ? 1 : 0))),
    sw(T("Wait at home during the flip", "Attendre au départ pendant le retournement"), T("to look at the cables, then continue", "pour regarder les câbles, puis continuer"), () => M.pauseAtHome, on => send1("1SX98," + (on ? 1 : 0))),
    f({ label: T("Preferred side of the pier", "Côté du pied préféré"), options: [["B", T("the nearest", "le plus proche")], ["E", T("east", "est")], ["W", T("west", "ouest")]], read: () => V.GX96 || "", write: v => send1("1SX96," + v) })
  ]);
  part("play", T("Backlash", "Jeu des engrenages"), () => [
    h("p", T("Zero suits the harmonic drives of HEMY. Autoguiding works better without a value here.", "Zéro convient aux réducteurs harmoniques de HEMY. L'autoguidage marche mieux sans valeur ici.")),
    whole(T("Right ascension", "Ascension droite"), "″", null, "%BR", x => "1$BR" + round(x), 0, 3600), whole(T("Declination", "Déclinaison"), "″", null, "%BD", x => "1$BD" + round(x), 0, 3600)
  ]);

  // ---- home sensors, only with them
  const homePart = part("home", T("Home sensors", "Capteurs de départ"), () => [
    h("p", T("Find Home looks for the sensors. The offsets bring the telescope exactly to the pole.", "« Chercher le départ » trouve les capteurs. Les décalages amènent le télescope exactement au pôle.")),
    ...[1, 2].map(n => f({ label: T("Offset, ", "Décalage, ") + (n === 1 ? T("RA", "AD") : T("Dec", "Déc")), unit: "″", width: "6em", read: () => (V["h?"] || "").split(",")[n] || "", write: async t => { const x = number(t, -324000, 324000); return x === null ? false : sendAny(`hC${n},${round(x)}`); } })),
    sw(T("Look for home at each start", "Chercher le départ à chaque allumage"), T("the mount moves as soon as it is switched on", "la monture bouge dès qu'elle est allumée"), () => M.autoHome, on => sendAny("hA" + (on ? 1 : 0)))
  ]);

  // ---- direction of the motors, only on the board of HEMY v2.1
  const turns = n => (V.XR || "").split(",")[n - 1] === "1";
  const motorPart = part("motors", T("Direction of the motors", "Sens des moteurs"), () => [
    h("p", T("For the first start of a new mount. An axis moves the wrong way? Press Home (Reset) on the tab Move, which switches the motors off, then change it here. The mount remembers it.", "Pour la première mise en route d'une monture neuve. Un axe part dans le mauvais sens ? Touchez « La monture est au départ » (onglet Bouger), ce qui coupe les moteurs, puis changez-le ici. La monture s'en souvient.")),
    ...[1, 2].map(n => sw(n === 1 ? T("RA turns the other way", "AD tourne dans l'autre sens") : T("Dec turns the other way", "Déc tourne dans l'autre sens"), null, () => turns(n), async on => {
      const a = await ask(`1XR${n},${on ? 1 : 0}`); if (!a.ok) say(T("Not changed. The motors must be off: press Home (Reset) first.", "Pas changé. Les moteurs doivent être coupés : touchez d'abord « La monture est au départ »."), "bad"); return !!a.ok; }))
  ]);

  // ---- this device
  const cameraField = (name, key, u, low, high) => f({ label: name, unit: u, width: "5.5em", read: () => comma(camera[key]), write: async t => { const x = number(t, low, high); if (x === null) return false; camera[key] = x; store.set("camera", camera); dirty = true; return true; } });
  part("view", T("Display and camera", "Affichage et caméra"), () => [
    h("p", T("These settings stay on this phone or computer.", "Ces réglages restent sur ce téléphone ou cet ordinateur.")),
    f({ label: T("Colours", "Couleurs"), options: [["night", T("night", "nuit")], ["red", T("red, for the dark", "rouge, pour l'obscurité")], ["day", T("day", "jour")]], read: () => theme.name, write: async v => { theme.set(v); return true; } }),
    f({ label: T("Language", "Langue"), options: [["en", "English"], ["fr", "Français"]], read: () => lang, write: async v => { store.set("lang", v); location.reload(); return true; } }),
    sw(T("Frame of the camera on the map", "Cadre de la caméra sur la carte"), null, () => camera.on, async on => { camera.on = on; store.set("camera", camera); dirty = true; refresh(); }),
    cameraField(T("Focal length", "Focale"), "focal", "mm", 10, 20000), cameraField(T("Sensor width", "Largeur du capteur"), "width", "mm", .5, 100), cameraField(T("Sensor height", "Hauteur du capteur"), "height", "mm", .5, 100), cameraField(T("Angle", "Angle"), "angle", "°", -180, 360)
  ]);

  // ---- network of the module
  part("network", T("Wi-Fi", "Wi-Fi"), () => {
    const where = h("p"), out = h("div");
    where.update = () => { const bars = V._rssi && V._rssi !== "0" ? T(`, signal ${V._rssi} dBm`, `, signal ${V._rssi} dBm`).replace("-", "−") : ""; setText(where, (V._net === "sta" ? T("On your network, address ", "Sur votre réseau, adresse ") : T("Its own network, address ", "Son propre réseau, adresse ")) + (V._ip || "") + bars + "."); };
    fields.push(where);
    const load = async () => {
      const s = await module.post("/api/module", ""); if (!s) return; if (s.error) return say(moduleError(s.error), "bad");
      const inputs = {}, was = { ...s };
      const line = (name, text, type = "text", hint) => { inputs[name] = h("input", { type, value: s[name] || "", autocomplete: type === "password" ? "new-password" : "off", autocapitalize: "off", spellcheck: false, placeholder: type === "password" ? T("unchanged", "inchangé") : "" }); return h("label.field.tall", h("b", text), hint && h("small", hint), inputs[name]); };
      let mode = s.mode, dhcp = s.sta_dhcp; const own = h("div"), home = h("div"), fixed = h("div");
      const modes = segmented("Wi-Fi", [["ap", T("Its own network", "Son propre réseau")], ["sta", T("Join a network", "Rejoindre un réseau")]], v => { mode = v; paint(); });
      const auto = toggle(T("Automatic address", "Adresse automatique"), null, on => { dhcp = on ? "1" : "0"; paint(); });
      const paint = () => { modes.set(mode); show(own, mode === "ap"); show(home, mode === "sta"); auto.set(dhcp === "1"); show(fixed, dhcp !== "1"); };
      fixed.append(line("sta_ip", T("Address", "Adresse")), line("sta_gw", T("Gateway", "Passerelle")), line("sta_sn", T("Mask", "Masque")));
      home.append(h("p", T("If this network does not answer at the start, the module opens its own network again.", "Si ce réseau ne répond pas au démarrage, le module rouvre son propre réseau.")), line("sta_ssid", T("Name of the network", "Nom du réseau")), line("sta_password", T("Password of the network", "Mot de passe du réseau"), "password"), auto, fixed);
      own.append(line("ap_ssid", T("Name of the network", "Nom du réseau")), line("ap_password", T("Password of the network", "Mot de passe du réseau"), "password", T("8 characters at least", "8 caractères au moins")), line("ap_channel", T("Channel", "Canal"), "text", "1 – 13"), line("ap_ip", T("Address", "Adresse")));
      out.replaceChildren(modes, own, home, line("password", T("New password of the module", "Nouveau mot de passe du module"), "password", T("for these settings and the update", "pour ces réglages et la mise à jour")),
        h("div.row", action(T("Save and restart the module", "Enregistrer et redémarrer le module"), async () => {
          const lines = []; if (mode !== was.mode) lines.push("mode=" + mode); if (dhcp !== was.sta_dhcp) lines.push("sta_dhcp=" + dhcp);
          for (const [k, i] of Object.entries(inputs)) if (i.value !== (was[k] || "")) lines.push(`${k}=${i.value}`);
          if (!lines.length) return say(T("Nothing has changed.", "Rien n'a changé."), "plain");
          const a = await module.post("/api/module", [...lines, "restart=1"].join("\n"));
          if (!a) return; if (a.error) return say(moduleError(a.error), "bad");
          if (inputs.password.value) module.password = inputs.password.value;
          say(T("Saved. The module restarts: join its network again.", "Enregistré. Le module redémarre : rejoignez son réseau."), "good");
        }, ".main")));
      paint();
    };
    const weak = h("p.note", T("The password is still the one of the first start. Anyone nearby can drive the mount: change both passwords.", "Le mot de passe est encore celui du premier démarrage. N'importe qui à proximité peut commander la monture : changez les deux mots de passe.")); weak.update = () => show(weak, V._pw === "default"); fields.push(weak);
    out.append(h("div.row", action(T("Change the settings", "Modifier les réglages"), load)));
    return [where, weak, out, h("p", T("KStars, Stellarium or SkySafari connect to this address, port 9999 (or 9996 to 9998), protocol LX200.", "KStars, Stellarium ou SkySafari se connectent à cette adresse, port 9999 (ou 9996 à 9998), protocole LX200."))];
  });

  // ---- commands
  part("console", T("Commands", "Commandes"), () => {
    const log = h("ol.console", { "aria-live": "polite" }), input = h("input", { type: "text", placeholder: ":GVN#", autocomplete: "off", autocapitalize: "off", spellcheck: false, "aria-label": T("Command", "Commande") }), old = []; let at = 0;
    const run = async () => {
      const c = input.value.trim().replace(/^:/, "").replace(/#$/, ""); if (!c) return;
      old.push(input.value); at = old.length; input.value = "";
      const a = await ask("*" + c, "*GE"), e = a.ok ? +a.r[1] : 0;
      log.append(h("li", h("b", `:${c}#`), h("span", a.ok ? a.r[0] || T("(no answer)", "(sans réponse)") : errorText(a.e)), e && e !== 1 && e !== 25 ? h("small", errorText(e)) : ""));
      while (log.children.length > 60) log.firstChild.remove(); log.scrollTop = log.scrollHeight;
    };
    input.addEventListener("keydown", e => { if (e.key === "Enter") run(); if (e.key === "ArrowUp" && at) { input.value = old[--at]; e.preventDefault(); } if (e.key === "ArrowDown" && at < old.length) input.value = old[++at] || ""; });
    return [h("p", T("For those who know the commands of OnStepX. They run at once, without any question.", "Pour qui connaît les commandes d'OnStepX. Elles s'exécutent aussitôt, sans question.")), log, h("div.row", input, h("button", { onclick: run }, T("Send", "Envoyer")))];
  });

  // ---- program
  part("update", T("Update of the module", "Mise à jour du module"), () => {
    const bar = h("progress", { max: 1, value: 0, hidden: true }), file = h("input", { type: "file", accept: ".bin" });
    return [h("p", T("Choose the file SmartWebServer.ino.bin made by the Arduino IDE (Sketch, Export Compiled Binary). Keep the 12 V on until the page is back. If the new program does not start, the module returns to the old one.", "Choisissez le fichier SmartWebServer.ino.bin produit par l'IDE Arduino (Croquis, Exporter les binaires compilés). Gardez le 12 V jusqu'au retour de la page. Si le nouveau programme ne démarre pas, le module revient à l'ancien.")),
      file, bar, h("div.row", action(T("Update", "Mettre à jour"), async () => {
        const data = file.files[0]; if (!data) return say(T("Choose the file first.", "Choisissez d'abord le fichier."), "bad");
        const start = new Uint8Array(await data.slice(0, 16).arrayBuffer()); if (start[0] !== 0xE9) return say(moduleError("not_a_program"), "bad"); if (start[12] !== 5) return say(moduleError("other_chip"), "bad");
        show(bar, true); const a = await module.post("/api/update", data, x => { bar.value = x; }); show(bar, false);
        if (!a) return; if (a.error) return say(moduleError(a.error), "bad");
        say(T("Done. The module restarts, the page comes back in a few seconds.", "Terminé. Le module redémarre, la page revient dans quelques secondes."));
        await wait(6000); for (let i = 0; i < 40; i++) { try { if ((await fetch("/", { cache: "no-store" })).ok) return location.reload(); } catch { /* not yet */ } await wait(1500); }
      }, ".main"))];
  });

  // ---- state and restart
  const facts = h("dl"); let factsText = "";
  facts.update = () => {
    const driver = n => { const s = V["GXU" + n]; return s === undefined || s === "" || s === "0" ? "" : s.split(",").filter(Boolean).map(x => ({ ST: T("standstill", "à l'arrêt"), OA: T("open load A", "bobine A débranchée"), OB: T("open load B", "bobine B débranchée"), GA: T("short to ground A", "court-circuit A"), GB: T("short to ground B", "court-circuit B"), OT: T("too hot", "trop chaud"), PW: T("hot", "chaud"), GF: T("fault", "défaut") })[x] || x).join(", "); };
    const list = [[T("Mount", "Monture"), `${V.GVC || "–"} ${V.GVN || ""}, ${V.GVD || ""}`], [T("Module", "Module"), V._sws || "–"], [T("Temperature of the board", "Température de la carte"), V.GX9F ? comma(parseFloat(V.GX9F)) + " °C" : "–"], [T("RA motor", "Moteur AD"), driver(1) || T("no message", "aucun message")], [T("Dec motor", "Moteur Déc"), driver(2) || T("no message", "aucun message")],
      [T("Module on for", "Module allumé depuis"), V._up ? duration(+V._up*60) : "–"], [T("Free memory", "Mémoire libre"), V._heap ? V._heap + " kB" : "–"], [T("Delay of the Wi-Fi", "Délai du Wi-Fi"), link.open ? round(link.delay) + " ms" : "–"]];
    const text = JSON.stringify(list); if (text === factsText) return; factsText = text;
    facts.replaceChildren(...list.flatMap(([a, b]) => [h("dt", a), h("dd", b)]));
  };
  fields.push(facts);
  part("about", T("State and restart", "État et redémarrage"), () => [facts,
    h("div.row", action(T("Restart the mount", "Redémarrer la monture"), async () => { if (await question(T("Restart the mount?", "Redémarrer la monture ?"), T("Park it before. Otherwise it forgets where it points and must return to its home position.", "Garez-la avant. Sinon elle oublie où elle vise et doit revenir à sa position de départ."), T("Restart", "Redémarrer"), true)) await ask("*ERESET"); }),
      action(T("Reset all its settings", "Effacer tous ses réglages"), async () => { if (await question(T("Erase all the settings of the mount?", "Effacer tous les réglages de la monture ?"), T("Places, limits, park position, alignment, periodic error and saved objects are lost. The mount returns to the values of Config.h at the next start.", "Lieux, limites, position de parking, alignement, erreur périodique et objets gardés sont perdus. La monture reprend les valeurs de Config.h au prochain démarrage."), T("Erase", "Effacer"), true)) { const a = await tell("", "*ENVRESET"); if (a) { await wait(500); await ask("*ERESET"); } } }, ".quiet")),
    h("p.fine", T("Page made for the HEMY mount, on top of the Smart Web Server and OnStepX by Howard Dutton, GPL v3. Stars: Hipparcos and Tycho-2 (ESA). Objects: OpenNGC by Mattia Verga, CC BY-SA 4.0. Planets: VSOP87 and ELP-2000/82. Packed from KStars.", "Page faite pour la monture HEMY, à partir du Smart Web Server et d'OnStepX de Howard Dutton, GPL v3. Étoiles : Hipparcos et Tycho-2 (ESA). Objets : OpenNGC de Mattia Verga, CC BY-SA 4.0. Planètes : VSOP87 et ELP-2000/82. Données reprises de KStars."))]);

  openSetting = id => { openTab("settings"); parts[id].open = true; parts[id].scrollIntoView({ block: "start" }); };
  const box = h("div.settings", Object.values(parts));
  this.update = () => {
    show(homePart, (V["h?"] || "")[0] === "1"); show(motorPart, /^[01],[01]$/.test(V.XR));
    for (const x of fields) if (x.update && x.isConnected) x.update();
  };
  return box;
} };
