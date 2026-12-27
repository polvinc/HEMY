// Kinematics of the Polar Base Light: the same equations as upgrades/polar-base-light/cad/params.py. mm, degrees.
// World: X east, Y toward the pole, Z up, origin on the tripod plane.
export const D = Math.PI / 180;
export const P = {};                      // filled from model.json
export const load = par => Object.assign(P, par);
export const tilt = (lat, n, u) => { const a = lat * D; return [P.Y_P + u * Math.cos(a) - n * Math.sin(a), P.Z_P + u * Math.sin(a) + n * Math.cos(a)]; };
export function strut(lat) {              // length B-A, arm about the pivot, lean of the rod, A
  const A = tilt(lat, P.N_A, 0), dy = A[0] - P.Y_B, dz = A[1] - P.Z_B, L = Math.hypot(dy, dz);
  return { L, arm: Math.abs(dy * (P.Z_P - P.Z_B) - dz * (P.Y_P - P.Y_B)) / L, lean: Math.atan2(dy, dz) / D, A };
}
export const perTurn = lat => P.PITCH / strut(lat).arm / D * 60;                    // arcmin for one turn of the altitude wheel
export function latOf(L) { let a = 5, b = 85; for (let i = 0; i < 60; i++) { const m = (a + b) / 2; strut(m).L > L ? a = m : b = m; } return (a + b) / 2; }
export const rodOf = lat => (P.RODS.find(r => lat >= r[1] - .01 && lat <= r[2] + .01) || P.RODS[lat < 47 ? 1 : 0])[0];
export function stops(rod) {              // latitudes of the two stops of a rod, as rod_stops() of params.py
  const s = P.RODS.find(r => r[0] === rod)[3], lo = latOf(P.YK.floor[0] - P.BAR.w + rod - P.STOP_LOW), hi = latOf(P.YK_TOP + P.BAR.w + P.H6 + s); return [lo, hi];
}
// azimuth, plate turned by az (east = +): middle of the hole of the west cheek (x, y), distance to the axis of the round nut, direction of the screw.
// Screw and nut always stand on one line: the nut turns in the tripod plate
export function azScrew(az) {
  const a = -az * D, hx = -(P.X_OUT + P.X_CHEEK) / 2, x = hx * Math.cos(a) - P.Y_AZ * Math.sin(a), y = hx * Math.sin(a) + P.Y_AZ * Math.cos(a);
  const dx = P.X_PIN - x, dy = P.Y_NUT - y; return { d: Math.hypot(dx, dy), ang: Math.atan2(dy, dx) / D, hx, x, y };
}
export const knobTurns = az => (azScrew(az).d - azScrew(0).d) / P.PITCH_AZ;      // turns of the azimuth wheel from the middle
export const ease = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);
export const lerp = (a, b, k) => Array.isArray(a) ? a.map((v, i) => v + (b[i] - v) * k) : a + (b - a) * k;
