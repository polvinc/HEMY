// The sky map: the sky of now, seen from the place of the mount, with the telescope on it

const view = { az: PI, alt: 35*DEG, scale: 0, follow: true, width: 0, height: 0 };     // scale: pixels per radian at the middle
let chosen = null;                                  // the object that is selected
let canvas, ctx, sheet, colors = {}, dirty = true, tele = null;
const camera = store.get("camera", { focal: 550, width: 23.5, height: 15.7, angle: 0, on: true });

const redrawSky = () => { dirty = true; };
function readColors() {
  const s = getComputedStyle(document.documentElement);
  for (const n of ["sky", "ground", "grid", "line", "star", "dso", "label", "tele", "target", "horizon", "limit", "moon"]) colors[n] = s.getPropertyValue("--map-" + n).trim();
  colors.tint = s.getPropertyValue("--map-tint").trim() === "1";
  dirty = true;
}

// ---- projection: stereographic, the shapes stay right even with a wide view -------------
let toView = null, fromEquator = null, fromCatalog = null, middleX = 0, middleY = 0;
function prepare() {
  const ms = now(), [lat, lon] = place(), f = frame(ms);
  const a = view.az, h = view.alt, horizon = toHorizon(siderealTime(ms, lon), lat);
  // north, east, up -> right, up, forward
  toView = [[-sin(a), cos(a), 0], [-sin(h)*cos(a), -sin(h)*sin(a), cos(h)], [cos(h)*cos(a), cos(h)*sin(a), sin(h)]];
  fromEquator = product(toView, horizon);
  fromCatalog = product(fromEquator, f.m);
  middleX = view.width/2; middleY = view.middle ?? view.height/2;
}
function project(m, x, y, z) {
  const f = m[2][0]*x + m[2][1]*y + m[2][2]*z;
  if (f < -.75) return null;
  const k = 2*view.scale/(1 + f);
  return [middleX + k*(m[0][0]*x + m[0][1]*y + m[0][2]*z), middleY - k*(m[1][0]*x + m[1][1]*y + m[1][2]*z)];
}
const inside = (p, margin = 0) => p && p[0] > -margin && p[1] > -margin && p[0] < view.width + margin && p[1] < view.height + margin;
// from a place on the screen to azimuth and altitude
function unproject(px, py) {
  const x = (px - middleX)/view.scale/2, y = -(py - middleY)/view.scale/2, r2 = x*x + y*y;
  const v = [2*x/(1 + r2), 2*y/(1 + r2), (1 - r2)/(1 + r2)], w = apply(turned(toView), v);
  return [mod(atan2(w[1], w[0]), TURN), asin(clamp(w[2], -1, 1))];
}
const across = () => 4*atan2(view.width/2, 2*view.scale)/DEG;           // width of the view in degrees
const scaleFor = degrees => view.width/2/(2*tan(degrees*DEG/4));

function look(az, alt, degrees, smooth = true) {
  const to = { az, alt: clamp(alt, -20*DEG, PI/2), scale: degrees ? scaleFor(degrees) : view.scale };
  if (!smooth || matchMedia("(prefers-reduced-motion: reduce)").matches || !view.width) { Object.assign(view, to); glide = null; dirty = true; return; }
  glide = { from: { az: view.az, alt: view.alt, scale: view.scale }, to, start: performance.now(), turn: half(to.az - view.az) };
}
let glide = null;

// ---- drawing ----------------------------------------------------------------------------
function circleAtHeight(h) {                         // the line of equal height above the horizon: a circle, or a straight line
  const a = view.alt, s = view.scale;
  if (abs(h + a) < .004) return null;
  const y1 = 2*tan((h - a)/2), y2 = 2*tan((PI - h - a)/2);
  return { y: middleY - s*(y1 + y2)/2, r: abs(s*(y2 - y1)/2), inverse: y2 < y1 };
}
function skyRegion(h) {                              // path of what is above this height
  const c = circleAtHeight(h), p = new Path2D(), w = view.width, H = view.height;
  if (!c || c.r > 3e5) p.rect(-9, -9, w + 18, middleY + 9 - view.scale*2*tan((h - view.alt)/2));
  else if (c.inverse) { p.rect(-9, -9, w + 18, H + 18); p.moveTo(middleX + c.r, c.y); p.arc(middleX, c.y, c.r, 0, TURN, true); }
  else p.arc(middleX, c.y, c.r, 0, TURN);
  return p;
}

function curve(m, f, a, b, steps) {                  // a line on the sky, point by point
  let on = false;
  for (let i = 0; i <= steps; i++) {
    const v = f(a + (b - a)*i/steps), p = project(m, v[0], v[1], v[2]);
    if (!p || abs(p[0]) > 9000 || abs(p[1]) > 9000) { on = false; continue; }
    if (on) ctx.lineTo(p[0], p[1]); else ctx.moveTo(p[0], p[1]);
    on = true;
  }
}
const starColors = [[-.3, "#A9C4FF"], [0, "#CFE0FF"], [.35, "#F6F7FF"], [.65, "#FFF3DC"], [1.0, "#FFDFAE"], [1.4, "#FFC587"], [9, "#FFAF70"]];
const starColor = bv => colors.tint ? starColors.find(c => bv <= c[0])[1] : colors.star;

const labels = [];                                   // boxes that are taken by a text
function label(text, x, y, color, size = 11, force) {
  ctx.font = `${size}px system-ui, sans-serif`;
  const w = ctx.measureText(text).width, box = [x, y - size, x + w, y + 3];
  if (box[0] < 2 || box[2] > view.width - 2 || box[1] < 2 || box[3] > view.height - 2) return false;
  if (!force && labels.some(b => box[0] < b[2] + 3 && box[2] > b[0] - 3 && box[1] < b[3] + 1 && box[3] > b[1] - 1)) return false;
  labels.push(box); ctx.fillStyle = color; ctx.fillText(text, x, y);
  return true;
}

let shown = [];                                      // what is on the screen, to find what a finger touches
function draw() {
  const { width: w, height: H } = view, wide = across();
  prepare(); shown = []; labels.length = 0;
  ctx.setTransform(view.ratio, 0, 0, view.ratio, 0, 0);
  ctx.fillStyle = colors.sky; ctx.fillRect(0, 0, w, H);
  ctx.textBaseline = "alphabetic"; ctx.lineCap = "round"; ctx.lineJoin = "round";

  // grid of right ascension and declination
  ctx.strokeStyle = colors.grid; ctx.lineWidth = 1; ctx.beginPath();
  const stepDec = wide > 70 ? 30 : wide > 25 ? 10 : wide > 9 ? 5 : 1, stepRa = wide > 70 ? 2 : wide > 25 ? 1 : wide > 9 ? .5 : .25;
  if (wide > 25) {
    for (let d = -90 + stepDec; d < 90; d += stepDec) curve(fromEquator, a => vec(a, d*DEG), 0, TURN, 120);
    for (let r = 0; r < 24; r += stepRa) curve(fromEquator, d => vec(r*HOUR, d), -80*DEG, 80*DEG, 48);
  } else {
    const [az, alt] = [view.az, view.alt], [lat, lon] = place(), [ra0, dec0] = equatorial(az, alt, siderealTime(now(), lon), lat);
    const dr = min(12, wide/15/max(.08, cos(dec0))), dd = wide*max(1, H/w);
    for (let d = floor((dec0/DEG - dd)/stepDec)*stepDec; d <= dec0/DEG + dd; d += stepDec) if (abs(d) < 90) curve(fromEquator, a => vec(a, d*DEG), ra0 - dr*HOUR, ra0 + dr*HOUR, 40);
    for (let r = floor((ra0/HOUR - dr)/stepRa)*stepRa; r <= ra0/HOUR + dr; r += stepRa) curve(fromEquator, d => vec(r*HOUR, d), max(-89*DEG, dec0 - dd*DEG), min(89*DEG, dec0 + dd*DEG), 24);
  }
  ctx.stroke();

  if (sky.ready) {
    drawFigures(wide); drawObjects(wide); drawStars(wide); drawPlanets(wide);
    if (wide > 30 && wide < 170) for (const c of sky.names) { const p = project(fromCatalog, ...c.v); if (inside(p)) { ctx.font = "11px system-ui"; label(c.text, p[0] - ctx.measureText(c.text).width/2, p[1], colors.line); } }
  }
  drawGround(wide);
  drawTelescope(wide);
}

function drawFigures() {
  const v = sky.stars.v; ctx.strokeStyle = colors.line; ctx.lineWidth = 1; ctx.globalAlpha = .55; ctx.beginPath();
  for (let i = 0; i < sky.lines.length; i += 2) {
    const a = 3*sky.lines[i], b = 3*sky.lines[i + 1], p = project(fromCatalog, v[a], v[a + 1], v[a + 2]), q = project(fromCatalog, v[b], v[b + 1], v[b + 2]);
    if (!p || !q || !(inside(p, 400) || inside(q, 400))) continue;
    // a small space around the stars
    const d = hypot(q[0] - p[0], q[1] - p[1]); if (d < 14 || d > 3000) continue;
    const x = (q[0] - p[0])/d*5, y = (q[1] - p[1])/d*5;
    ctx.moveTo(p[0] + x, p[1] + y); ctx.lineTo(q[0] - x, q[1] - y);
  }
  ctx.stroke(); ctx.globalAlpha = 1;
}

function drawStars(wide) {
  const { v, mag, color, n, names } = sky.stars, limit = wide > 110 ? 4.3 : wide > 70 ? 4.8 : 6.5, gain = wide > 90 ? .5 : wide > 40 ? .6 : .72, top = wide > 110 ? 1.0 : wide > 60 ? 1.7 : wide > 25 ? 2.8 : 6;
  for (let i = 0; i < n; i++) {
    if (mag[i] > limit) break;
    const p = project(fromCatalog, v[3*i], v[3*i + 1], v[3*i + 2]);
    if (!inside(p, 4)) continue;
    const r = max(.7, .85 + gain*(4.8 - mag[i]));
    ctx.fillStyle = starColor(color[i]); ctx.beginPath(); ctx.arc(p[0], p[1], min(r, 6), 0, TURN); ctx.fill();
    shown.push([p[0], p[1], 7 - mag[i], "star", i]);
    if (mag[i] < top && names[i]) {
      const [short, long] = names[i].split("|");
      if (long || wide < 25) label(long || star(i).name, p[0] + r + 4, p[1] + 4, colors.label);
    }
  }
}

function drawObjects(wide) {
  const limit = wide > 110 ? 5 : wide > 70 ? 7 : wide > 40 ? 8.6 : wide > 20 ? 10 : 13;
  ctx.lineWidth = 1.2;
  for (const o of sky.dso) {
    if ((o.mag ?? (o.messier || o.common ? 8 : 12)) > limit && o !== chosen) continue;
    const p = project(fromCatalog, o.v[0], o.v[1], o.v[2]);
    if (!inside(p, 10)) continue;
    const r = clamp(o.size*DEG/60*view.scale/2, wide > 60 ? 2.6 : 4, 400), [x, y] = p;
    ctx.strokeStyle = colors.dso; ctx.globalAlpha = r > 60 ? .5 : .95; ctx.beginPath();
    if (o.type === 8 || o.type === 14) ctx.ellipse(x, y, r, r*.5, -.5, 0, TURN);
    else if (o.type === 3) { ctx.setLineDash([2, 2.5]); ctx.arc(x, y, r, 0, TURN); }
    else if (o.type === 4) { ctx.arc(x, y, r, 0, TURN); ctx.moveTo(x - r, y); ctx.lineTo(x + r, y); ctx.moveTo(x, y - r); ctx.lineTo(x, y + r); }
    else if (o.type === 6) { const k = max(2, r*.55); ctx.arc(x, y, k, 0, TURN); for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { ctx.moveTo(x + a*k, y + b*k); ctx.lineTo(x + a*(k + 3.5), y + b*(k + 3.5)); } }
    else ctx.rect(x - r*.9, y - r*.9, r*1.8, r*1.8);
    ctx.stroke(); ctx.setLineDash([]); ctx.globalAlpha = 1;
    shown.push([x, y, 5 - (o.mag ?? 9)*.3, "dso", o]);
    if (wide < 28 || wide < 60 && (o.messier || (o.mag ?? 12) < 6.5)) label(wide < 14 && o.common ? `${o.name}  ${o.common}` : o.name, x + min(r, 60) + 4, y + 4, colors.dso, 10.5);
  }
}

function drawPlanets() {
  const ms = now();
  for (const o of sky.planets) {
    const q = locate(o, ms), p = project(fromEquator, ...q.v);
    if (!inside(p, 40)) continue;
    const big = o.id === "sun" || o.id === "moon", r = max(big ? 8 : clamp(4.6 - o.mag*.5, 2.6, 6), o.size/60*DEG*view.scale/2), [x, y] = p;
    ctx.fillStyle = colors.moon;
    if (o.id === "moon") {
      // the lit side looks at the Sun
      const s = project(fromEquator, ...unit(planetAt("sun", ms).v.map((k, i) => q.v[i] + .02*k))) || [x + 1, y], a = atan2(s[1] - y, s[0] - x), k = 1 - 2*o.lit;
      ctx.globalAlpha = .28; ctx.beginPath(); ctx.arc(x, y, r, 0, TURN); ctx.fill(); ctx.globalAlpha = 1;
      ctx.beginPath(); ctx.arc(x, y, r, a - PI/2, a + PI/2); ctx.ellipse(x, y, r*abs(k), r, a, PI/2, -PI/2, k > 0); ctx.fill();
    } else { ctx.beginPath(); ctx.arc(x, y, r, 0, TURN); ctx.fill(); }
    if (o.id === "saturn") { ctx.strokeStyle = colors.moon; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.ellipse(x, y, r*2.1, r*.7, -.35, 0, TURN); ctx.stroke(); }
    if (o.id === "sun") { ctx.strokeStyle = colors.moon; ctx.lineWidth = 1.5; ctx.beginPath(); for (let i = 0; i < 8; i++) { const a = i*PI/4; ctx.moveTo(x + (r + 3)*cos(a), y + (r + 3)*sin(a)); ctx.lineTo(x + (r + 7)*cos(a), y + (r + 7)*sin(a)); } ctx.stroke(); }
    shown.push([x, y, 9, "planet", o]);
    label(o.name, x + r + (o.id === "sun" ? 10 : 6), y + 4, colors.label, 12, true);
  }
}

function drawGround(wide) {
  const w = view.width, H = view.height, ground = new Path2D();
  ground.rect(0, 0, w, H); ground.addPath(skyRegion(0));
  ctx.fillStyle = colors.ground; ctx.fill(ground, "evenodd");
  // the limits of the mount: between them the goto is allowed
  if (M.known && !isNaN(M.minAlt)) {
    ctx.strokeStyle = colors.limit; ctx.lineWidth = 1; ctx.setLineDash([5, 5]);
    if (M.minAlt > 0) ctx.stroke(skyRegion(M.minAlt*DEG));
    if (M.maxAlt < 90) ctx.stroke(skyRegion(M.maxAlt*DEG));
    ctx.setLineDash([]);
  }
  ctx.strokeStyle = colors.horizon; ctx.lineWidth = 1.5; ctx.stroke(skyRegion(0));
  for (let i = 0; i < 8; i++) {
    const a = i*PI/4, p = project(toView, cos(a), sin(a), 0);
    if (!p || !inside(p, 0)) continue;
    const size = i % 2 ? 11 : 15; ctx.font = `${size}px system-ui, sans-serif`;
    label(COMPASS[i], p[0] - ctx.measureText(COMPASS[i]).width/2, p[1] + size + 6, colors.horizon, size, true);
  }
}

function drawTelescope(wide) {
  if (chosen) {
    const p = project(fromEquator, ...locate(chosen).v);
    if (inside(p, 20)) {
      ctx.strokeStyle = colors.target; ctx.lineWidth = 2; const r = max(13, min(60, (chosen.size || 0)*DEG/60*view.scale/2 + 7));
      ctx.beginPath(); for (let i = 0; i < 4; i++) { const a = i*PI/2 + PI/4; ctx.moveTo(p[0] + r*cos(a - .45), p[1] + r*sin(a - .45)); ctx.arc(p[0], p[1], r, a - .45, a + .45); } ctx.stroke();
    }
  }
  if (!M.known || !tele) return;
  const v = vec(tele.ra, tele.dec), p = project(fromEquator, ...v);
  // on its way: a line to the target
  if (M.slewing && !isNaN(M.targetRa)) {
    const q = project(fromEquator, ...vec(M.targetRa, M.targetDec));
    if (p && q) { ctx.strokeStyle = colors.tele; ctx.lineWidth = 1.5; ctx.setLineDash([3, 6]); ctx.beginPath(); ctx.moveTo(...p); ctx.lineTo(...q); ctx.stroke(); ctx.setLineDash([]); }
  }
  if (!inside(p, -6)) {                              // out of the view: an arrow at the edge says where
    const f = apply(fromEquator, v), a = atan2(-f[1], f[0]), k = min((view.width/2 - 26)/abs(cos(a) || 1e-9), ((sin(a) < 0 ? middleY - 16 : H_low() - middleY) - 10)/abs(sin(a) || 1e-9));
    const x = middleX + k*cos(a), y = middleY + k*sin(a);
    ctx.save(); ctx.translate(x, y); ctx.rotate(a); ctx.fillStyle = colors.tele; ctx.beginPath(); ctx.moveTo(12, 0); ctx.lineTo(-7, -8); ctx.lineTo(-3, 0); ctx.lineTo(-7, 8); ctx.fill(); ctx.restore();
    shown.push([x, y, 99, "tele", null]);
    return;
  }
  ctx.strokeStyle = colors.tele; ctx.lineWidth = 2;
  // the field of the camera, turned like the sky at this place
  const fw = 2*atan2(camera.width/2, camera.focal), fh = 2*atan2(camera.height/2, camera.focal), pw = fw*view.scale, ph = fh*view.scale;
  const up = project(fromEquator, ...vec(tele.ra, min(tele.dec + .002, PI/2 - 1e-6))), a = tele.dec > 89.9*DEG ? 0 : atan2(up[0] - p[0], p[1] - up[1]);
  if (camera.on && pw > 16) {
    ctx.save(); ctx.translate(...p); ctx.rotate(a + camera.angle*DEG); ctx.lineWidth = 1.6; ctx.strokeRect(-pw/2, -ph/2, pw, ph);
    ctx.beginPath(); ctx.moveTo(-6, 0); ctx.lineTo(6, 0); ctx.moveTo(0, -6); ctx.lineTo(0, 6); ctx.stroke(); ctx.restore();
  } else {
    ctx.beginPath(); ctx.arc(p[0], p[1], 9, 0, TURN);
    for (const [x, y] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { ctx.moveTo(p[0] + x*5, p[1] + y*5); ctx.lineTo(p[0] + x*16, p[1] + y*16); }
    ctx.stroke();
  }
}
const H_low = () => view.height - (view.cover || 0) - 26;

// ---- the picture is made again only when something has moved ------------------------------
let drawnAt = 0;
function skyLoop(time) {
  requestAnimationFrame(skyLoop);
  if (!view.width || !canvas.offsetParent) return;
  // the telescope: glide from one position of the mount to the next, they come 4 to 8 times per second
  if (M.known && !isNaN(M.ra)) {
    if (!tele) { tele = { ra: M.ra, dec: M.dec }; dirty = true; }
    const dr = half(M.ra - tele.ra), dd = M.dec - tele.dec;
    if (abs(dr) + abs(dd) > 1e-6) { const k = abs(dr) + abs(dd) > .5 ? 1 : .14; tele.ra += dr*k; tele.dec += dd*k; dirty = true; }
  } else if (tele) { tele = null; dirty = true; }
  if (glide) {
    const k = clamp((time - glide.start)/450, 0, 1), e = k*k*(3 - 2*k), { from, to } = glide;
    view.az = mod(from.az + glide.turn*e, TURN); view.alt = from.alt + (to.alt - from.alt)*e; view.scale = from.scale*(to.scale/from.scale)**e;
    if (k === 1) glide = null; dirty = true;
  } else if (view.follow && tele && M.placeKnown) {
    // the telescope leaves the middle of the map: the map follows
    const [lat, lon] = place(), [az, alt] = horizontal(tele.ra, tele.dec, siderealTime(now(), lon), lat), far = separation(vec(az, alt), vec(view.az, view.alt));
    prepare(); const p = project(fromEquator, ...vec(tele.ra, tele.dec)), hidden = wideScreen.matches && view.cover && p && p[0] < 420 && p[1] > view.height - view.cover - 50;
    if (hidden || far*view.scale > min(view.width, view.height)*.3) look(az, alt);
  }
  if (!dirty && time - drawnAt < 1000) return;
  dirty = false; drawnAt = time;
  draw();
}

// ---- fingers and mouse ----------------------------------------------------------------------
const fingers = new Map(); let gesture = null;
function touch(event) {
  const box = canvas.getBoundingClientRect(), x = event.clientX - box.left, y = event.clientY - box.top;
  if (event.type === "pointerdown") {
    canvas.setPointerCapture(event.pointerId); fingers.set(event.pointerId, [x, y]); glide = null;
    gesture = { x, y, moved: fingers.size > 1, grip: unproject(x, y), apart: spread(), scale: view.scale };
  } else if (event.type === "pointermove") {
    if (!fingers.has(event.pointerId)) return;
    fingers.set(event.pointerId, [x, y]);
    if (!gesture.moved && hypot(x - gesture.x, y - gesture.y) < 7) return;
    gesture.moved = true; view.follow = false; updateMapButtons();
    if (fingers.size === 2) { const s = spread(); if (gesture.apart) zoomTo(gesture.scale*s/gesture.apart); return; }
    drag(x, y);
  } else {
    if (!fingers.delete(event.pointerId)) return;
    if (gesture && !gesture.moved && event.type === "pointerup") pick(x, y);
    if (fingers.size === 1) { const [[a, b]] = fingers.values(); gesture = { x: a, y: b, moved: true, grip: unproject(a, b), apart: 0, scale: view.scale }; }
  }
}
const spread = () => { const f = [...fingers.values()]; return f.length > 1 ? hypot(f[0][0] - f[1][0], f[0][1] - f[1][1]) : 0; };
function drag(x, y) {                                 // the point of the sky that was gripped stays under the finger
  for (let i = 0; i < 3; i++) {
    const at = unproject(x, y);
    view.az = mod(view.az + half(gesture.grip[0] - at[0]), TURN); view.alt = clamp(view.alt + gesture.grip[1] - at[1], -20*DEG, PI/2);
    prepare();
  }
  dirty = true;
}
function zoomTo(scale) { view.scale = clamp(scale, scaleFor(200), scaleFor(.6)); dirty = true; }

function pick(x, y) {
  let best = null, bestScore = 0;
  for (const s of shown) {
    const d = hypot(s[0] - x, s[1] - y); if (d > 24) continue;
    const score = (s[2] + 3)/(d + 5); if (score > bestScore) { bestScore = score; best = s; }
  }
  if (!best) {
    const [az, alt] = unproject(x, y), [lat, lon] = place();
    if (chosen) return choose(null);
    if (alt < 0) return;
    return choose(point(...equatorial(az, alt, siderealTime(now(), lon), lat)));
  }
  if (best[3] === "tele") { view.follow = true; updateMapButtons(); return showTelescope(); }
  choose(best[3] === "star" ? star(best[4]) : best[4]);
}
function showTelescope(degrees) {
  if (!tele) return;
  const [lat, lon] = place(), [az, alt] = horizontal(tele.ra, tele.dec, siderealTime(now(), lon), lat);
  look(az, alt, degrees);
}

let mapButtons = {};
const updateMapButtons = () => mapButtons.follow?.setAttribute("aria-pressed", view.follow);

function makeMap() {
  canvas = h("canvas", { tabIndex: 0, "aria-label": T("Map of the sky. Drag to turn, pinch or wheel to zoom, tap an object to choose it.", "Carte du ciel. Glissez pour tourner, pincez ou utilisez la molette pour zoomer, touchez un objet pour le choisir.") });
  ctx = canvas.getContext("2d", { alpha: false });
  for (const e of ["pointerdown", "pointermove", "pointerup", "pointercancel"]) canvas.addEventListener(e, touch);
  canvas.addEventListener("wheel", e => {
    e.preventDefault(); const box = canvas.getBoundingClientRect(), x = e.clientX - box.left, y = e.clientY - box.top;
    gesture = { grip: unproject(x, y) }; zoomTo(view.scale*exp(-clamp(e.deltaY, -80, 80)*.004)); prepare(); drag(x, y); view.follow = false; updateMapButtons();
  }, { passive: false });
  canvas.addEventListener("keydown", e => {
    const step = across()*DEG*.12, k = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, 1], ArrowDown: [0, -1] }[e.key];
    if (k) { view.az = mod(view.az + k[0]*step, TURN); view.alt = clamp(view.alt + k[1]*step, -20*DEG, PI/2); view.follow = false; updateMapButtons(); dirty = true; e.preventDefault(); }
    if (e.key === "+" || e.key === "=") zoomTo(view.scale*1.3);
    if (e.key === "-") zoomTo(view.scale/1.3);
  });
  mapButtons.follow = h("button.map-button", { title: T("Keep the telescope on the map", "Garder le télescope sur la carte"), onclick() { view.follow = !view.follow; updateMapButtons(); if (view.follow) showTelescope(); } }, icon("aim"));
  const zoom = k => () => { const s = clamp(view.scale*k, scaleFor(200), scaleFor(.6)); glide = { from: { ...view }, to: { alt: view.alt, scale: s }, turn: 0, start: performance.now() }; };
  const box = h("section.map", { "aria-label": T("Sky", "Ciel") }, canvas,
    h("div.map-buttons", h("button.map-button", { title: T("Zoom in", "Agrandir"), onclick: zoom(1.9) }, icon("plus")), h("button.map-button", { title: T("Zoom out", "Réduire"), onclick: zoom(1/1.9) }, icon("minus")), mapButtons.follow));
  new ResizeObserver(() => {
    const w = box.clientWidth, height = box.clientHeight; if (!w || !height) return;
    const degrees = view.width ? across() : w > 700 ? 110 : 75;
    view.ratio = min(devicePixelRatio || 1, 2.5); canvas.width = round(w*view.ratio); canvas.height = round(height*view.ratio);
    view.width = w; view.height = height; view.scale = scaleFor(degrees); dirty = true;
  }).observe(box);
  updateMapButtons();
  requestAnimationFrame(skyLoop);
  return box;
}
