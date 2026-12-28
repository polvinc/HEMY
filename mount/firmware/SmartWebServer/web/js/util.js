// Small helpers: elements, angles, numbers

const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];

// h("button.go", {onclick: f}, "Go"): makes an element. A string is always text, never HTML
function h(tag, ...rest) {
  const [name, ...classes] = tag.split(".");
  const e = document.createElement(name || "div");
  if (classes.length) e.className = classes.join(" ");
  if (name === "button") e.type = "button";
  let props = rest[0];
  if (props && typeof props === "object" && !props.nodeType && !Array.isArray(props)) {
    rest.shift();
    for (const [k, v] of Object.entries(props)) {
      if (v === undefined || v === null || v === false) continue;
      if (k.startsWith("on")) e.addEventListener(k.slice(2), v);
      else if (k in e && k !== "list" && k !== "role") e[k] = v;
      else e.setAttribute(k, v === true ? "" : v);
    }
  }
  e.append(...rest.flat(9).filter(x => x !== null && x !== undefined && x !== false).map(x => x.nodeType ? x : String(x)));
  return e;
}
function svg(tag, props, ...children) {
  const e = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [k, v] of Object.entries(props || {})) if (v !== undefined) e.setAttribute(k, v);
  e.append(...children);
  return e;
}
const setText = (e, text) => { if (e && e.textContent !== text) e.textContent = text; };
const show = (e, on) => { if (e && e.hidden === !!on) e.hidden = !on; };

// what the page remembers on this phone or computer
const store = {
  get(name, other) { try { const v = localStorage.getItem("hemy." + name); return v === null ? other : JSON.parse(v); } catch { return other; } },
  set(name, value) { try { localStorage.setItem("hemy." + name, JSON.stringify(value)); } catch { /* private window */ } }
};

const PI = Math.PI, TURN = 2*PI, DEG = PI/180, HOUR = PI/12;
const { sin, cos, tan, asin, acos, atan2, hypot, abs, floor, round, min, max, sqrt, exp } = Math;
const mod = (x, m) => ((x % m) + m) % m;
const clamp = (x, a, b) => min(b, max(a, x));
const half = x => mod(x + PI, TURN) - PI;            // -180 to 180 degrees
const pad = (n, width = 2) => String(n).padStart(width, "0");
const wait = ms => new Promise(r => setTimeout(r, ms));

// "12:34:56.7", "-12*34:56", "+12*34" to a number of hours or degrees, NaN if it is something else
function parseMount(text) {
  const m = /^([+-]?)(\d{1,3})[:*°](\d{1,2}(?:\.\d+)?)(?:[:'](\d{1,2}(?:\.\d+)?))?#?$/.exec(text || "");
  return m ? (m[1] === "-" ? -1 : 1)*(+m[2] + m[3]/60 + (m[4] || 0)/3600) : NaN;
}
// what a person types: "5 34 32", "5h34m32s", "5:34.5", "-5° 23' 28\"", "83.63". Only the numbers and the sign count
function parseTyped(text) {
  const t = String(text).trim().replace(/[−–]/g, "-").replace(/,/g, ".");
  if (!/^[+-]?[\d\s.:*°'"hmsd′″]+$/i.test(t)) return NaN;
  const n = t.replace(/^[+-]/, "").match(/\d+(\.\d+)?/g);
  if (!n || n.length > 3 || n.slice(1).some(x => x >= 60) || n.slice(0, -1).some(x => x.includes("."))) return NaN;
  return (t[0] === "-" ? -1 : 1)*(+n[0] + (n[1] || 0)/60 + (n[2] || 0)/3600);
}
// value split in units, units/60 and units/3600, rounded to the last one shown
function split(value, parts, decimals = 0) {
  const unit = parts === 3 ? 3600 : 60, k = 10**decimals;
  let n = round(abs(value)*unit*k); const s = value < 0 && n > 0 ? "-" : "+";
  const last = n % (60*k); n = (n - last)/(60*k);
  const l = (last/k).toFixed(decimals).padStart(decimals ? decimals + 3 : 2, "0");
  return parts === 3 ? [s, floor(n/60), n % 60, l] : [s, n, l];
}
// for people
const raText = (rad, short) => { const p = split(mod(rad, TURN)/HOUR, short ? 2 : 3); p[1] %= 24; return short ? `${pad(p[1])}h ${p[2]}m` : `${pad(p[1])}h ${pad(p[2])}m ${p[3]}s`; };
const decText = (rad, short) => { const p = split(rad/DEG, short ? 2 : 3); return (p[0] === "-" ? "−" : "+") + (short ? `${pad(p[1])}° ${p[2]}′` : `${pad(p[1])}° ${pad(p[2])}′ ${p[3]}″`); };
const degText = (rad, digits = 0) => (rad < 0 && (rad/DEG).toFixed(digits) != 0 ? "−" : "") + abs(rad/DEG).toFixed(digits) + "°";
const numText = (x, digits) => (x < 0 ? "−" : "") + abs(x).toFixed(digits);
// for the mount
const raCommand = rad => { const p = split(mod(rad, TURN)/HOUR, 3); return `${pad(p[1] % 24)}:${pad(p[2])}:${p[3]}`; };
const decCommand = rad => { const p = split(rad/DEG, 3); return `${p[0]}${pad(p[1])}*${pad(p[2])}:${p[3]}`; };
const azCommand = rad => { const p = split(mod(rad, TURN)/DEG, 3); return `${pad(p[1] % 360, 3)}*${pad(p[2])}:${p[3]}`; };
