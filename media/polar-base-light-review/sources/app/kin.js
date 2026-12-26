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
export const rodOf = lat => (P.RODS.find(r => lat >= r[1] - .01 && lat <= r[2] + .01) || P.RODS[lat < 40 ? 2 : 0])[0];
export function stops(rod) {              // latitudes of the two stops of a rod, as check_design.py
  const s = P.RODS.find(r => r[0] === rod)[3], lo = latOf(P.YK.floor[0] - P.BAR.w + rod - 6.5), hi = latOf(P.YK_TOP + P.BAR.w + 5 + s); return [lo, hi];
}
// azimuth: distance from the hole of the west cheek to the axis of the rod end screw, for the plate turned by az (east = +)
export function azScrew(az) {
  const a = -az * D, hx = -(P.X_OUT + P.X_CHEEK) / 2, x = hx * Math.cos(a) - P.Y_AZ * Math.sin(a), y = hx * Math.sin(a) + P.Y_AZ * Math.cos(a);
  const dx = x - P.X_PIN, dy = y - P.Y_AZ; return { d: Math.hypot(dx, dy), ang: Math.atan2(dy, dx) / D - 180, hx, x, y };   // ang: direction of screw and rod end, always the same axis; x, y: middle of the hole
}
export const knobTurns = az => (azScrew(az).d - azScrew(0).d) / P.PITCH;            // + = the screw comes out of the rod end
export const ease = x => { x = x < 0 ? 0 : x > 1 ? 1 : x; return x * x * (3 - 2 * x); };
export const lerp = (a, b, k) => Array.isArray(a) ? a.map((v, i) => v + (b[i] - v) * k) : a + (b - a) * k;
