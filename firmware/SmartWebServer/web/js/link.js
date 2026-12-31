// The link with the Wi-Fi module: one web socket, opened again when it closes. The other side is src/web/MountLink.cpp

const V = {};                       // the raw answers of the mount: V.GU, V.GRH... see the list in MountLink.cpp
const link = { open: false, delay: 0 };
const changes = new Set();          // names that have changed since the last redraw
const watchers = [];                // called with these names, once per picture at most
let socket = null, heardAt = 0, askedAt = 0, requestNumber = 0, redrawWanted = false;
const waitingFor = new Map();       // requests without an answer yet

function redraw(name) {
  changes.add(name);
  if (redrawWanted) return;
  redrawWanted = true;
  // a hidden page has no pictures: a timer does the same
  (document.hidden ? f => setTimeout(f, 200) : requestAnimationFrame)(() => {
    redrawWanted = false;
    const names = new Set(changes); changes.clear();
    readMount();
    for (const w of watchers) w(names);
  });
}

function connect() {
  if (socket) return;
  const s = socket = new WebSocket(`${location.protocol === "https:" ? "wss" : "ws"}://${location.host}/ws`);
  heardAt = performance.now();
  s.onopen = () => { link.open = true; heardAt = performance.now(); redraw("link"); };
  s.onmessage = event => {
    heardAt = performance.now();
    let m; try { m = JSON.parse(event.data); } catch { return; }
    if (m.v) for (const k in m.v) { V[k] = m.v[k]; redraw(k); }
    if (m.h) link.delay = performance.now() - askedAt;
    if ("q" in m) { const f = waitingFor.get(m.q); waitingFor.delete(m.q); if (f) f(m); }
    if ("mv" in m) say(errorText(m.mv), "bad");
  };
  s.onclose = s.onerror = () => {
    if (socket !== s) return;
    socket = null; link.open = false;
    for (const f of waitingFor.values()) f({ ok: 0, e: -2, r: [] });
    waitingFor.clear(); hold("");
    redraw("link");
    setTimeout(connect, 700);
  };
}
function send(text) { if (socket && socket.readyState === 1) { socket.send(text); return true; } return false; }

// Wi-Fi can go without closing the socket: ask, and start again if nothing comes back
setInterval(() => {
  const now = performance.now();
  if (socket && now - heardAt > 6000) { const s = socket; s.onclose(); s.close(); return; }
  askedAt = now; send("h");
}, 2000);
document.addEventListener("visibilitychange", () => {
  if (document.hidden) hold(""); else { heardAt = performance.now(); askedAt = heardAt; send("h"); connect(); }
});
addEventListener("pagehide", () => hold(""));

// ask("1Sr12:00:00", "0MS"): these commands together, in this order. The first character is the expected answer
// ("*": any, "!": not 0, "-": there is none, but it must have worked).
// The rest is not sent after a refusal. Gives {ok, e: error number, r: [answers]}
function ask(...lines) {
  return new Promise(done => {
    const id = ++requestNumber;
    if (!send(`q${id} ${lines.join("\n")}`)) return done({ ok: 0, e: -2, r: [] });
    waitingFor.set(id, done);
    setTimeout(() => { if (waitingFor.delete(id)) done({ ok: 0, e: -1, r: [] }); }, 15000);
  });
}
// the same, and says what went wrong, or what was done
async function tell(done, ...lines) {
  const a = await ask(...lines);
  if (!a.ok) say(errorText(a.e), a.e === -3 ? "" : "bad"); else if (done) say(done);
  return a.ok ? a : null;
}

// Direction buttons. The direction is sent again and again while the button is held: if the messages stop, the mount stops
let held = "", holdTimer = 0;
function hold(directions) {
  if (directions === held) return;
  held = directions;
  clearInterval(holdTimer);
  send("m" + held);
  if (held) holdTimer = setInterval(() => send("m" + held), 200);
  redraw("held");
}
function stopAll() {
  hold(""); tour = null;
  if (!send("s")) say(T("No link with the mount. Switch off the 12 V if it must stop.", "Pas de liaison avec la monture. Coupez le 12 V si elle doit s'arrêter."), "bad");
  else { say(T("Stopped.", "Arrêté."), "plain"); watchBaseStop(); }
}
let tour = null;                    // what is in progress and must be dropped by STOP (alignment goto)
