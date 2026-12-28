// Positions in the sky. Vectors are [x, y, z]. "J2000": the fixed frame of the catalogs. "of date": the frame of the mount
// (apparent place: precession, nutation, aberration, without refraction, like MOUNT_COORDS TOPOCENTRIC in OnStepX).

const vec = (ra, dec) => [cos(dec)*cos(ra), cos(dec)*sin(ra), sin(dec)];
const angles = v => [mod(atan2(v[1], v[0]), TURN), atan2(v[2], hypot(v[0], v[1]))];
const dot = (a, b) => a[0]*b[0] + a[1]*b[1] + a[2]*b[2];
const unit = v => { const n = hypot(...v); return [v[0]/n, v[1]/n, v[2]/n]; };
const apply = (m, v) => [dot(m[0], v), dot(m[1], v), dot(m[2], v)];
const product = (a, b) => a.map(r => [0, 1, 2].map(j => r[0]*b[0][j] + r[1]*b[1][j] + r[2]*b[2][j]));
const turned = m => [0, 1, 2].map(i => [m[0][i], m[1][i], m[2][i]]);
const rotX = a => [[1, 0, 0], [0, cos(a), sin(a)], [0, -sin(a), cos(a)]];
const rotY = a => [[cos(a), 0, -sin(a)], [0, 1, 0], [sin(a), 0, cos(a)]];
const rotZ = a => [[cos(a), sin(a), 0], [-sin(a), cos(a), 0], [0, 0, 1]];
const separation = (a, b) => atan2(hypot(a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]), dot(a, b));

const DAY = 86400000, J2000 = 946728000000;        // 2000-01-01 12:00 in ms
const DELTA_T = 69200;                             // ms between the time of the planets and UT, for 2025 to 2035
const AS = DEG/3600;
const TILT0 = 23.4392911*DEG;                      // of the Earth, J2000

// sidereal time at longitude 0, then at a longitude (east positive)
const siderealZero = ms => { const d = (ms - J2000)/DAY; return (280.46061837 + 360.98564736629*d + 0.000387933*(d/36525)**2)*DEG; };
const siderealTime = (ms, lon) => { const f = frame(ms); return mod(siderealZero(ms) + f.dpsi*cos(f.tilt) + lon, TURN); };

// everything that changes slowly, for one date
let lastFrame = null;
function frame(ms) {
  if (lastFrame && abs(ms - lastFrame.ms) < 20*60000) return lastFrame;
  const t = (ms + DELTA_T - J2000)/DAY/36525;
  // precession, IAU 2006, then the largest terms of the nutation
  const zeta = (2.650545 + 2306.083227*t + 0.2988499*t*t + 0.01801828*t**3)*AS, z = (-2.650545 + 2306.077181*t + 1.0927348*t*t + 0.01826837*t**3)*AS;
  const theta = (2004.191903*t - 0.4294934*t*t - 0.04182264*t**3)*AS;
  const node = (125.04452 - 1934.136261*t)*DEG, sun = (280.4665 + 36000.7698*t)*DEG, moon = (218.3165 + 481267.8813*t)*DEG;
  const dpsi = (-17.20*sin(node) - 1.32*sin(2*sun) - 0.23*sin(2*moon) + 0.21*sin(2*node))*AS;
  const deps = (9.20*cos(node) + 0.57*cos(2*sun) + 0.10*cos(2*moon) - 0.09*cos(2*node))*AS;
  const mean = TILT0 - (46.836769*t + 0.0001831*t*t)*AS, tilt = mean + deps;
  const p = product(rotZ(-z), product(rotY(theta), rotZ(-zeta)));
  const m = product(rotX(-tilt), product(rotZ(-dpsi), product(rotX(mean), p)));
  // speed of the Earth, in units of the speed of light: aberration
  const a = earthAt(ms - DAY/2), b = earthAt(ms + DAY/2);
  return lastFrame = { ms, t, m, dpsi, tilt, speed: a ? b.map((x, i) => (x - a[i])/173.1446) : [0, 0, 0] };
}
// from J2000 to "of date"
const ofDate = (v, f) => apply(f.m, unit([v[0] + f.speed[0], v[1] + f.speed[1], v[2] + f.speed[2]]));

// ---- planets, Sun, Moon: tables of sky.bin -------------------------------------------
let tables = null;
const PLANETS = [
  ["sun", "Sun", "Soleil"], ["moon", "Moon", "Lune"], ["mercury", "Mercury", "Mercure"], ["venus", "Venus", "Vénus"], ["mars", "Mars", "Mars"],
  ["jupiter", "Jupiter", "Jupiter"], ["saturn", "Saturn", "Saturne"], ["uranus", "Uranus", "Uranus"], ["neptune", "Neptune", "Neptune"]
];
// around the Sun, in au, J2000 equator
function heliocentric(name, ms) {
  const t = (ms + DELTA_T - J2000)/DAY/365250;
  const [l, b, r] = tables.planets[name].map(powers => powers.reduceRight((sum, s) => {
    let x = 0;
    for (let i = 0; i < s.length; i += 3) x += s[i]*cos(s[i + 1] + s[i + 2]*t);
    return sum*t + x;
  }, 0)*1e-8);
  const x = r*cos(b)*cos(l), y = r*cos(b)*sin(l), z = r*sin(b);
  return [x, y*cos(TILT0) - z*sin(TILT0), y*sin(TILT0) + z*cos(TILT0)];
}
const earthAt = ms => tables && heliocentric("earth", ms);

// Meeus, Astronomical Algorithms, chapter 47: distance in km, equator of date
function moonAt(ms) {
  const f = frame(ms), t = (ms + DELTA_T - J2000)/DAY/36525;
  const L = 218.3164477 + 481267.88123421*t - 0.0015786*t*t, D = (297.8501921 + 445267.1114034*t - 0.0018819*t*t)*DEG;
  const S = (357.5291092 + 35999.0502909*t - 0.0001536*t*t)*DEG, A = (134.9633964 + 477198.8675055*t + 0.0087414*t*t)*DEG, F = (93.272095 + 483202.0175233*t - 0.0036539*t*t)*DEG;
  const e = 1 - 0.002516*t - 0.0000074*t*t;
  let l = 3958*sin((119.75 + 131.849*t)*DEG) + 1962*sin(L*DEG - F) + 318*sin((53.09 + 479264.29*t)*DEG), r = 0, b = -2235*sin(L*DEG) + 382*sin((313.45 + 481266.484*t)*DEG) + 175*sin((119.75 + 131.849*t)*DEG - F) + 175*sin((119.75 + 131.849*t)*DEG + F) + 127*sin(L*DEG - A) - 115*sin(L*DEG + A);
  const [lr, bb] = tables.moon;
  for (let i = 0; i < lr.length; i += 6) { const a = lr[i]*D + lr[i + 1]*S + lr[i + 2]*A + lr[i + 3]*F, k = e**abs(lr[i + 1]); l += lr[i + 4]*k*sin(a); r += lr[i + 5]*k*cos(a); }
  for (let i = 0; i < bb.length; i += 5) b += bb[i + 4]*e**abs(bb[i + 1])*sin(bb[i]*D + bb[i + 1]*S + bb[i + 2]*A + bb[i + 3]*F);
  const lon = (L + l*1e-6)*DEG + f.dpsi, lat = b*1e-6*DEG, d = 385000.56 + r/1000;
  const v = apply(rotX(-f.tilt), vec(lon, lat));
  return v.map(x => x*d);
}
// {v: direction of date, seen from the place, mag, size in arcmin, lit: part of the disk}
function planetAt(name, ms) {
  const f = frame(ms), earth = earthAt(ms);
  if (name === "moon") {
    const [lat, lon] = place(), g = siderealTime(ms, lon), u = atan2(0.99664719*sin(lat), cos(lat));
    const v = moonAt(ms), seat = [cos(u)*cos(g), cos(u)*sin(g), 0.99664719*sin(u)].map(x => x*6378.14);
    const seen = v.map((x, i) => x - seat[i]), sun = ofDate(earth.map(x => -x), f);
    const phase = PI - separation(unit(v), sun), lit = (1 + cos(phase))/2;
    return { v: unit(seen), mag: -12.7 + 0.026*phase/DEG + 4e-9*(phase/DEG)**4, size: 2*asin(1737.4/hypot(...seen))/DEG*60, lit };
  }
  if (name === "sun") return { v: ofDate(earth.map(x => -x), f), mag: -26.7, size: 31.99/hypot(...earth), lit: 1 };
  let p, d = 0;
  for (let i = 0; i < 2; i++) { p = heliocentric(name, ms - d*499.005*1000).map((x, k) => x - earth[k]); d = hypot(...p); }     // the light takes time
  const sunward = p.map((x, k) => x + earth[k]), r = hypot(...sunward), a = separation(sunward, p)/DEG;
  const mag = { mercury: -0.6 + 0.038*a - 2.73e-4*a*a + 2e-6*a**3, venus: -4.47 + 0.0009*a + 2.39e-4*a*a - 6.5e-7*a**3, mars: -1.52 + 0.016*a, jupiter: -9.4 + 0.005*a, saturn: -9.1 + 0.044*a, uranus: -7.19, neptune: -6.87 }[name] + 5*Math.log10(r*d);
  const width = { mercury: 6.74, venus: 16.92, mars: 9.36, jupiter: 196.94, saturn: 165.6, uranus: 70.04, neptune: 67 }[name];
  return { v: ofDate(p, f), mag, size: width/d/60, lit: (1 + cos(a*DEG))/2 };
}
const sunNow = () => tables ? planetAt("sun", now()).v : null;

// ---- height above the horizon ----------------------------------------------------------
function horizontal(ra, dec, lst, lat) {
  const ha = lst - ra;
  return [mod(atan2(-cos(dec)*sin(ha), cos(lat)*sin(dec) - sin(lat)*cos(dec)*cos(ha)), TURN), asin(clamp(sin(lat)*sin(dec) + cos(lat)*cos(dec)*cos(ha), -1, 1))];
}
function equatorial(az, alt, lst, lat) {
  const dec = asin(clamp(sin(lat)*sin(alt) + cos(lat)*cos(alt)*cos(az), -1, 1));
  return [mod(lst - atan2(-cos(alt)*sin(az), cos(lat)*sin(alt) - sin(lat)*cos(alt)*cos(az)), TURN), dec];
}
// "equator of date" to north, east, up
const toHorizon = (lst, lat) => {
  const c = cos(lst), s = sin(lst), a = sin(lat), b = cos(lat);
  return [[-a*c, -a*s, b], [-s, c, 0], [b*c, b*s, a]];
};
