#!/usr/bin/env python3
"""HEMY Polar Base Light: loads, strut, cones, azimuth ring, wheel torque, accident. numpy only.  python calc.py
Calculated, never measured. Frame: X east, Y toward the pole, Z up, origin on the tripod plane at the azimuth axis. N, mm, N.m where said."""
import math

import numpy as np

import params as p

G = 9.81
# ---------------------------------------------------------------- what HEMY v2.0 can carry (page mount/order)
CASES = {"10.7 kg at 20 cm": (10.7, 0.200), "13 kg at 12 cm": (13.0, 0.120), "Esprit 11 kg at 12 cm": (11.0, 0.120), "6 kg at 10 cm": (6.0, 0.100)}
LATS = (20, 30, 35, 43, 48, 55, 60, 65)
MMAX20 = {20: 7.5, 30: 8.2, 35: 8.7, 43: 9.8, 48: 10.7, 55: 10.7, 60: 10.7, 65: 10.7}
MMAX12 = {20: 10.5, 30: 11.5, 35: 12.1, 43: 13.0, 48: 13.0, 55: 13.0, 60: 13.0, 65: 13.0}
MB, UB, DB = 4.49, 80.0, 17.6          # mount with kits: kg, centre of mass above F on the RA axis, toward the saddle
GUST = 7.0                             # N.m on any axis: our design gust, about a wind of 55 to 65 km/h on a refractor of 100 to 130 mm
MU_THREAD, MU_PTFE, MU_STEEL = 0.12, 0.08, 0.12   # assumed, greased
MU_HIGH = 0.15, 0.12                   # thread and PTFE, the high end: ordinary grease, dirty cloth


def com(lat, H, m, c):
    """total mass and its centre in the fixed frame, mm"""
    a, h = math.radians(lat), math.radians(H)
    ax = np.array([0, math.cos(a), math.sin(a)])
    up = np.array([0, -math.sin(a), math.cos(a)])
    r = math.cos(h) * up + math.sin(h) * np.array([1.0, 0, 0])
    F = np.array([0.0, *p.flange_centre(lat)])
    M = m + MB
    return M, F + (m * (100.5 * ax + (78.5 + 1000 * c) * r) + MB * (UB * ax + DB * r)) / M


def mass_at(lat, m, c):
    return min(m, (MMAX20 if c > 0.16 else MMAX12)[lat])


def cases(lat, H=range(-105, 106, 5)):
    for name, (m, c) in CASES.items():
        mm = mass_at(lat, m, c)
        for h in H:
            M, g = com(lat, h, mm, c)
            yield name, h, M * G, g


# ---------------------------------------------------------------- altitude strut
def strut_forces(lat, gust=GUST):
    """N, + = compression: smallest and largest over all the cases, without and with gust"""
    arm = p.strut(lat)[1]
    f = [-W * (g[1] - p.Y_P) / arm for _, _, W, g in cases(lat)]
    d = 1000 * gust / arm
    return min(f), max(f), min(f) - d, max(f) + d


R2 = 5.35 / 2                                         # M6 pitch radius
LEAD = math.atan(1.0 / (math.pi * 5.35))
RHO = math.atan(MU_THREAD / math.cos(math.radians(30)))


def wheel_torque(load, pre, mu=MU_THREAD, ptfe=MU_PTFE):
    """N.m at the altitude wheel to lift: nut 1 carries preload + load, nut 2 the preload; springs rub on PTFE cloth, needle bearing below"""
    n1, rho = pre + max(load, 0), math.atan(mu / math.cos(math.radians(30)))
    t = n1 * R2 * math.tan(rho + LEAD) + pre * R2 * math.tan(rho - LEAD) + pre * ptfe * 4.6 + n1 * 0.004 * 6.5
    return t / 1000


def preload(flats):
    """N, altitude springs after nut 2 has turned this many sixths of a turn past the first touch"""
    return p.spring_force("12.5x6.2x0.7", flats / 6 * p.PITCH / p.N_SPR_ALT)


def knob_torque(moment):
    """N.m at the azimuth knob to turn the plate against the friction moment N.m; needle bearings on both sides of the cheek, springs under
    the lock nut. With plain steel washers in place of the bearings it would be about four times more"""
    f = 1000 * moment / abs(p.Y_AZ)
    pre = p.spring_force("12.5x6.2x0.7", p.S_SPR_AZ)
    return (f * R2 * math.tan(RHO + LEAD) + (f + 2 * pre) * 0.004 * 6.5) / 1000


# ---------------------------------------------------------------- azimuth ring: stiff plates, no tension
def ring_points(step=1.0):
    pts = []
    for x in np.arange(-50, 50.01, step):
        for y in np.arange(-50, 50.01, step):
            r = math.hypot(x, y)
            if abs(x) > p.X_B01 or r < p.D_BORE / 2 or y < -29 or (y < -22.5 and abs(x) < 31) or y > 40 or y - 40 > -(abs(x) - 30.5):
                continue
            if any(math.hypot(x - hx, y - hy) < 6.0 for hx, hy in p.HOLD):
                continue
            if any(abs(abs(x) - p.X_FOOT) < 5.5 and math.hypot(abs(x) - p.X_FOOT, y - fy) < 5.5 for fy in p.Y_FOOT):
                continue
            if math.hypot(abs(x) - 25.98, y - 15) < p.D_WELL / 2:
                continue
            if 13 < abs(x) < 31 and 25 < y < 41:
                continue
            pts.append((x, y))
    return np.array(pts), step * step


def ring(N, mx, my, pts, dA):
    """pressure N/mm2 at pts for the force N down and moments: mx = N*y0, my = N*x0 (centre of force x0, y0)"""
    act = np.ones(len(pts), bool)
    A = np.c_[np.ones(len(pts)), pts]
    q = np.zeros(len(pts))
    for _ in range(200):
        a = A[act]
        K = a.T @ a * dA
        c = np.linalg.solve(K, np.array([N, my, mx]))
        q = A @ c
        new = q > 0
        if (new == act).all():
            break
        act = new
    return np.where(q > 0, q, 0.0)


def hold_force(s):
    """one hold-down screw: 3 nested pairs of disc springs in series, each pressed s mm"""
    return 2 * p.spring_force("12.5x6.2x0.7", s)


def washer_face(pre):
    """N.m per unit of friction on top of the azimuth plate: the three large washers do not turn with it. A disc of PTFE cloth lies under each"""
    return sum(math.hypot(x, y) for x, y in p.HOLD) * pre / 1000


def lift_moment(lat, pre):
    """N.m about the pole edge of the tripod plate (Y = 40) that lifts the azimuth plate off it, stiff plates: the whole moment of the three
    springs, and what is left for a push when the telescope already leans toward the pole"""
    springs = sum(40.0 - y for x, y in p.HOLD) * pre / 1000
    return springs, springs + min(W * (40.0 - g[1]) for _, _, W, g in cases(lat)) / 1000


# ---------------------------------------------------------------- side test of build.md: a weight on a bar, on the pole side of the base
def side_test(lat, kg, reach=600.0, gauge=300.0):
    """rod force N (+ = pull), lift of the wheel on its springs mm, movement mm at the gauge from this lift. reach: horizontal, from the azimuth axis"""
    arm, flats = p.strut(lat)[1], 3 if lat >= 43 else 4
    f = kg * G * (reach - p.Y_P) / arm
    lift = max(0.0, p.compress("12.5x6.2x0.7", f) * p.N_SPR_ALT - flats / 6 * p.PITCH) if f > preload(flats) else 0.0
    return f, lift, lift / arm * gauge


def ring_table(pre=800.0, gust=GUST):
    pts, dA = ring_points()
    H = np.array(p.HOLD)
    res = []
    for lat in LATS:
        worst = None
        for name, h, W, g in cases(lat, range(-105, 106, 15)):
            for ang in range(0, 360, 30):
                gx, gy = 1000 * gust * math.cos(math.radians(ang)), 1000 * gust * math.sin(math.radians(ang))
                N = W + 3 * pre
                q = ring(N, W * g[1] + pre * H[:, 1].sum() + gy, W * g[0] + pre * H[:, 0].sum() + gx, pts, dA)
                frac = (q > 0).mean()
                if worst is None or frac < worst[0]:
                    worst = (frac, q.max(), name, h)
        q0 = ring(3 * pre + 170, 170 * 0 + pre * H[:, 1].sum(), 0, pts, dA)
        fr = (q0 * np.hypot(pts[:, 0], pts[:, 1])).sum() * dA / 1000
        res.append((lat, worst, fr))
    return res, len(pts) * dA


# ---------------------------------------------------------------- cones
def cone_loads(lat, gust=GUST):
    """largest radial load on one pivot cone at P, N: weight + strut, side moment on the 70 mm between the cones"""
    best = 0
    L, arm, lean, _ = p.strut(lat)
    a = math.radians(lean)
    for name, h, W, g in cases(lat):
        for s in (-1, 1):
            f = (-W * (g[1] - p.Y_P) + s * 1000 * gust) / arm
            R = np.array([0 + f * math.sin(a), -W + f * math.cos(a)])     # pushed on the plate by strut and weight
            side = (abs(W * g[0]) + 1000 * gust) / (2 * p.X_TILT)
            tw = abs(W * g[0]) * 0                                     # no torque about the vertical from the weight
            best = max(best, np.hypot(R[0] / 2, abs(R[1]) / 2 + side))
    return best


if __name__ == "__main__":
    print("altitude springs: 4 in series. Nut 2: 3 flats from 43 deg, 4 flats below. Preload", *(f"{f} flats {preload(f):.0f} N" for f in (3, 4)))
    print("lat   arm  arcmin/turn |  strut force N (+ = compression), without gust | with gust | wheel N.m lift, no gust / gust | cone P N")
    for lat in LATS:
        L, arm, *_ = p.strut(lat)
        a, b, c, d = strut_forces(lat)
        pre = preload(3 if lat >= 43 else 4)
        print(f"{lat:3d}  {arm:5.1f}   {math.degrees(p.PITCH/arm)*60:4.1f}    |  {a:6.0f} .. {b:5.0f}   |  {c:6.0f} .. {d:5.0f}   |  {wheel_torque(b, pre):.2f} / {wheel_torque(d, pre):.2f}  |  {cone_loads(lat):.0f}  |  preload / largest pull {-pre / c:.2f}")
    print("the same wheel torque with a gust, friction %.2f in the thread and %.2f on the PTFE:" % MU_HIGH, ", ".join(f"{lat} deg {wheel_torque(strut_forces(lat)[3], preload(3 if lat >= 43 else 4), *MU_HIGH):.2f}" for lat in LATS), "N.m")
    pre = 1034.0                                                       # N, cone screw of the pivot at 1.5 N.m, friction 0.15
    print(f"pivot cone, preload about {pre:.0f} N: contact all round is lost above {pre / 2:.0f} N across, the cone comes off above {pre:.0f} N. Largest load without a gust: {min(cone_loads(q, 0) for q in LATS):.0f} to {max(cone_loads(q, 0) for q in LATS):.0f} N. The point leaves its seat after {p.TIP / 1.25:.1f} turns")
    h = hold_force(p.S_SPR_HOLD)
    print(f"hold-down springs: 3 screws, {h:.0f} N each")
    res, area = ring_table(h)
    print(f"ring area {area:.0f} mm2")
    top = washer_face(h)
    for lat, (fr, q, name, ha), mf in res:
        print(f"{lat:3d}  worst: {100*fr:.0f} % of the ring still pressed, peak {q:.1f} MPa ({name}, RA {ha}), for stiff plates")
    mf = res[0][2]
    print(f"friction x radius, N.m per unit of friction: {mf:.0f} below the plate, {top:.0f} above it, under the three large washers")
    print("the cones bend B02 a little: it then rests on its two sides, and the friction below it grows by up to 1.5 (review, beam model)")
    for mu in (0.06, 0.08, 0.12):
        a, b = mu * (mf + top), mu * (1.5 * mf + top)
        print(f"  friction {mu}: holds {a:.1f} N.m, {b:.1f} with the plate bent: {a/GUST:.1f} times the gust, {2*a:.0f} to {2*b:.0f} N on the scale at 0.5 m; screw {1000*a/abs(p.Y_AZ):.0f} to {1000*b/abs(p.Y_AZ):.0f} N, knob {knob_torque(a):.2f} to {knob_torque(b):.2f} N.m")
    pre = 2 * p.spring_force("12.5x6.2x0.7", p.S_SPR_AZ)
    f = 1000 * 0.08 * (mf + top) / abs(p.Y_AZ)
    print(f"  the knob with steel washers in place of the needle bearings, friction 0.08: {(f * R2 * math.tan(RHO + LEAD) + (f + pre) * MU_STEEL * 4.6) / 1000:.2f} in place of {knob_torque(0.08 * (mf + top)):.2f} N.m")
    # accident: 200 N at the end of the tube = 150 N.m on any axis
    print("accident 150 N.m:")
    for lat in (20, 48, 65):
        L, arm, *_ = p.strut(lat)
        f = 150000 / arm
        f += max(abs(v) for v in strut_forces(lat, 0))                 # the weight of the telescope is there as well
        side = 150000 / (2 * p.X_TILT) + cone_loads(lat, 0)
        print(f"  lat {lat}: altitude: screw {f:.0f} N = {f/20.1:.0f} MPa on 20.1 mm2 (8.8: 640), Euler {math.pi**2*206000*math.pi/64*4.773**4/L**2:.0f} N; side: cone {side:.0f} N; the azimuth plate lifts at {lift_moment(lat, h)[0]:.0f} N.m in all, {lift_moment(lat, h)[1]:.0f} N.m of push with the telescope toward the pole")
    print("side test, weight 600 mm toward the pole, gauge 300 mm from the pivot on the other side:")
    for lat in LATS:
        a, b = side_test(lat, 7.6), side_test(lat, 4.5)
        print(f"  lat {lat}: 7.6 kg pull {a[0]:.0f} N, springs {preload(3 if lat >= 43 else 4):.0f} N, wheel lifts {a[1]:.2f} mm = {a[2]:.2f} mm at the gauge; 4.5 kg pull {b[0]:.0f} N, lift {b[1]:.2f} mm")
    for name, kg, r in (("7.6 kg east or west", 7.6, 600.0), ("7.6 kg toward the pole, without the lift", 7.6, 600.0 - p.Y_P), ("7.6 kg away from the pole", 7.6, 600.0 + p.Y_P), ("4.5 kg toward the pole", 4.5, 600.0 - p.Y_P)):
        q = kg * G * r / 1000
        print(f"  {name}: {q:.0f} N.m = " + ", ".join(f"{300 * q / k:.2f}" for k in (30000, 35000, 40000)) + " mm at the gauge for 30 000, 35 000, 40 000 N.m/rad")
