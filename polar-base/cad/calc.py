#!/usr/bin/env python3
"""HEMY Polar Base: loads, rod, pivot, azimuth plate on its pads, wheel torque, accident. numpy only.  python calc.py
Calculated, never measured. Frame: X east, Y toward the pole, Z up, origin on the tripod plane at the azimuth axis. N, mm, N.m where said."""
import math

import numpy as np

import params as p

G = 9.81
# ---------------------------------------------------------------- what HEMY can carry (page hemy-v2.0/order): 25 N.m on the RA axis, 15 kg at most
CASES = {"13.4 kg at 20 cm": (13.4, 0.200), "15 kg at 15 cm": (15.0, 0.150), "15 kg at 12 cm": (15.0, 0.120), "Esprit 11 kg at 12 cm": (11.0, 0.120), "6 kg at 10 cm": (6.0, 0.100)}
LATS = (30, 35, 43, 48, 55, 60)
# the largest weight by latitude, for each distance: a case above is cut down to it
MMAX = {0.20: {20: 9.4, 30: 10.3, 35: 10.9, 43: 12.2, 48: 13.4, 55: 13.4, 60: 13.4, 65: 13.4},
        0.15: {20: 11.5, 30: 12.5, 35: 13.3, 43: 14.9, 48: 15.0, 55: 15.0, 60: 15.0, 65: 15.0},
        0.12: {20: 13.3, 30: 14.4, 35: 15.0, 43: 15.0, 48: 15.0, 55: 15.0, 60: 15.0, 65: 15.0}}
MB, UB, DB = 4.49, 80.0, 17.6          # mount with kits: kg, centre of mass above F on the RA axis, toward the saddle
GUST = 7.0                             # N.m on any axis: our design gust, about a wind of 55 to 65 km/h on a refractor of 100 to 130 mm
CLAMP = 1000.0                         # N, assumed force of a clamp screw M4 on its bush: two at the pivot, one at the azimuth nut
MU_THREAD, MU_BUSH = 0.12, 0.12        # assumed: greased thread; bush with PTFE, the high end
MU_HIGH = 0.15                         # the high end: ordinary grease
K_ROLL = 0.004                         # needle and ball thrust bearings, assumed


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
    return min(m, MMAX[min(q for q in MMAX if c <= q + 1e-6)][lat])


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


def screw(d2, pitch):
    """pitch radius mm, lead angle"""
    return d2 / 2, math.atan(pitch / (math.pi * d2))


R2, LEAD = screw(5.35, p.PITCH)                       # M6, altitude
R8, LEAD8 = screw(7.188, p.PITCH_AZ)                  # M8, azimuth
angle = lambda mu: math.atan(mu / math.cos(math.radians(30)))          # friction angle in a thread of 60 deg
A6, A8 = 20.1, 36.6                                   # mm2, stress area of M6 and M8


def wheel_torque(load, pre, mu=MU_THREAD):
    """N.m at the altitude wheel to lift: the round nut carries preload + load, the thin nut the preload. Needle bearings on both sides"""
    n1, rho = pre + max(load, 0), angle(mu)
    return (n1 * R2 * math.tan(rho + LEAD) + pre * R2 * math.tan(rho - LEAD) + (n1 + pre) * K_ROLL * 6.5) / 1000


def preload(flats=p.FLATS_ALT):
    """N, altitude springs after the thin nut has turned this many sixths of a turn past the first touch"""
    return p.spring_force("12.5x6.2x0.7", flats / 6 * p.PITCH / p.N_SPR_ALT)


def pivot_friction(mu=MU_BUSH):
    """N.m about the altitude axis: two clamped bushes with PTFE"""
    return 2 * 2 * mu * CLAMP * p.PIV["d"] / 2 / 1000


def swivel(mu=MU_BUSH):
    """N.m to turn the azimuth nut in its clamped bush"""
    return 2 * mu * CLAMP * p.D_NUT / 2 / 1000


def az_force(moment):
    """N in the azimuth screw to turn the plate against the friction moment N.m, and the nut in its clamp"""
    return 1000 * (moment + swivel()) / abs(p.Y_AZ)


def knob_torque(moment, mu=MU_THREAD, counter=p.CNT["pre"]):
    """N.m at the azimuth wheel; thrust bearings on both sides of the cheek, springs under the lock nut, 0.05 N.m for the lock nut and the bush (assumed).
    counter: N of the springs of the counter nut. They press on both threads: one turns with the screw, the other against it"""
    f, pre = az_force(moment), p.spring_force("16x8.2x0.9", p.S_SPR_AZ)
    nuts = counter * R8 * (math.tan(angle(mu) + LEAD8) + math.tan(angle(mu) - LEAD8))
    return (f * R8 * math.tan(angle(mu) + LEAD8) + nuts + (f + 2 * pre) * K_ROLL * 7.25) / 1000 + 0.05


# ---------------------------------------------------------------- azimuth plate on its four pads: stiff plates, no tension
def within(x, y, poly):
    """is the point inside the polygon"""
    c = False
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0:
            c = not c
    return c


def ring_points(step=1.0):
    """points where the azimuth plate rests: the four pads, without the openings and the holes of the two plates"""
    pts = []
    for name, sx, y0, y1 in p.TAPE:
        for ax in np.arange(p.X_PLATE - p.W_TAPE + step / 2, p.X_PLATE, step):
            for y in np.arange(y0 + step / 2, y1, step):
                x = sx * ax
                if any(within(ax, y, list(w)) for w in (*p.WINDOWS_B01, p.WINDOW_B02)):
                    continue
                if any(math.hypot(x - hx, y - hy) < 6.0 for hx, hy in p.HOLD) or any(math.hypot(ax - p.X_FOOT, y - fy) < 5.5 for fy in p.Y_FOOT):
                    continue
                if any(math.hypot(x - hx, y - hy) < 3.0 for hx, hy in p.COL):
                    continue
                if math.hypot(ax - p.R_TRI * math.cos(math.radians(30)), y - p.R_TRI / 2) < 2.5:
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
    """N of one hold-down screw: single disc springs in series, each pressed s mm"""
    return p.spring_force("12.5x6.2x0.7", s)


def hold_thread(wash=p.H_WASH):
    """mm of a hold-down screw in the tripod plate, springs set. wash: thickness of its washers"""
    return p.L_HOLD - (p.N_WASH_HOLD + 1) * wash - p.N_SPR_HOLD * (1.0 - p.S_SPR_HOLD) - 2 * p.T_FILM - p.T_B02


def thread_shear(length):
    """N that shears a thread M6 cut in 6061-T6, yield 240 MPa: 12.1 mm2 for each mm, the first turn not counted"""
    return 12.1 * (length - 1.0) * 0.577 * 240


def thin_nut(height=2.9, chamfer=0.5, limit=340.0):
    """N that shears the thread of the rod, class 4.8, inside the thin nut PL-H21. The least favourable nut of ISO 4035: 2.9 high, a chamfer at each end that
    holds nothing. 8.65 mm2 for each mm: thread M6 6g in 6H, on the smallest sizes"""
    return 8.65 * (height - 2 * chamfer) * 0.577 * limit


def hold_accident(moment=150.0):
    """N in the most loaded hold-down screw when a push of this moment, N.m, tips a stiff azimuth plate round one edge of its pads. The weight is left out"""
    pads = (p.X_PLATE, max(y1 for _, _, _, y1 in p.TAPE), -min(y0 for _, _, y0, _ in p.TAPE))
    arms = ([pads[0] - x for x, _ in p.HOLD], [pads[1] - y for _, y in p.HOLD], [pads[2] + y for _, y in p.HOLD])
    return max(1000 * moment * max(a) / sum(q * q for q in a) for a in arms)


def washer_face(pre):
    """N.m per unit of friction on top of the azimuth plate: the three large washers do not turn with it. A disc of the PTFE sheet lies under each"""
    return sum(math.hypot(x, y) for x, y in p.HOLD) * pre / 1000


def lift_moment(lat, pre):
    """N.m about the pole edge of the tripod plate that lifts the azimuth plate off it, stiff plates: the whole moment of the three
    springs, and what is left for a push when the telescope already leans toward the pole"""
    springs = sum(p.Y_N - y for x, y in p.HOLD) * pre / 1000
    return springs, springs + min(W * (p.Y_N - g[1]) for _, _, W, g in cases(lat)) / 1000


# ---------------------------------------------------------------- side test of build.md: a weight on a bar, on the pole side of the base
def side_test(lat, kg, reach=600.0, gauge=300.0):
    """rod force N (+ = pull), lift of the wheel on its springs mm, movement mm at the gauge from this lift. reach: horizontal, from the azimuth axis"""
    arm = p.strut(lat)[1]
    f = kg * G * (reach - p.Y_P) / arm
    lift = max(0.0, p.compress("12.5x6.2x0.7", f) * p.N_SPR_ALT - p.FLATS_ALT / 6 * p.PITCH) if f > preload() else 0.0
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


# ---------------------------------------------------------------- altitude pivot
def pivot_loads(lat, gust=GUST):
    """largest radial load on one pivot bush, N: weight + rod, side moment on the 81 mm between the bushes"""
    best = 0
    L, arm, lean, _ = p.strut(lat)
    a = math.radians(lean)
    for name, h, W, g in cases(lat):
        for s in (-1, 1):
            f = (-W * (g[1] - p.Y_P) + s * 1000 * gust) / arm
            R = np.array([0 + f * math.sin(a), -W + f * math.cos(a)])     # pushed on the plate by rod and weight
            side = (abs(W * g[0]) + 1000 * gust) / (2 * p.X_BUSH)
            best = max(best, np.hypot(R[0] / 2, abs(R[1]) / 2 + side))
    return best


def pin_bending(f):
    """MPa in the neck of a shoulder screw, core of the thread M8, for f N in the middle of the bush. The shoulder on the tilt plate helps: left out"""
    return f * (p.X_BUSH - p.X_TILT) / (math.pi * 6.47**3 / 32)


if __name__ == "__main__":
    print(f"altitude springs: {p.N_SPR_ALT} in series, thin nut {p.FLATS_ALT} flats past the first touch: {preload():.0f} N")
    pull = max(150000 / p.strut(q)[1] - strut_forces(q, 0)[0] for q in LATS)
    print(f"thin nut PL-H21: it holds the springs, {preload():.0f} N at all times, not the telescope; with a gust the rod pulls {-min(strut_forces(q)[2] for q in LATS):.0f} N at most, less than the springs. "
          f"Its thread shears at {thin_nut():.0f} N = {thin_nut() / preload():.1f} times the springs, {thin_nut() / pull:.1f} times the accident of 150 N.m; proof load of a nut of class 04: 7640 N")
    print(f"altitude pivot: clamp screws of {CLAMP:.0f} N, friction {pivot_friction(0.05):.1f} to {pivot_friction():.1f} N.m about the axis for 0.05 to 0.12")
    print("lat   arm  arcmin/turn |  rod force N (+ = compression), without gust | with gust | wheel N.m lift with the friction of the pivot, no gust / gust / gust and friction 0.15 | load on one bush N")
    for lat in LATS:
        L, arm, *_ = p.strut(lat)
        a, b, c, d = strut_forces(lat)
        fr = 1000 * pivot_friction() / arm
        print(f"{lat:3d}  {arm:5.1f}   {math.degrees(p.PITCH/arm)*60:4.1f}    |  {a:6.0f} .. {b:5.0f}   |  {c:6.0f} .. {d:5.0f}   |  {wheel_torque(b + fr, preload()):.2f} / {wheel_torque(d + fr, preload()):.2f} / {wheel_torque(d + fr, preload(), MU_HIGH):.2f}  |  {pivot_loads(lat):.0f}  |  preload / largest pull {-preload() / c:.2f}, while it turns {-preload() / (c - fr):.2f}")
    most = max(pivot_loads(q) for q in LATS)
    print(f"pivot: largest load on one bush without a gust {min(pivot_loads(q, 0) for q in LATS):.0f} to {max(pivot_loads(q, 0) for q in LATS):.0f} N, with it {most:.0f} = {most / (p.PIV['d'] * p.T_CHEEK):.1f} MPa on the bush, {pin_bending(most):.0f} MPa in the neck of the screw")
    h = hold_force(p.S_SPR_HOLD)
    print(f"hold-down screws M6 x {p.L_HOLD:.0f}: {hold_thread():.1f} mm in the tripod plate; accident {hold_accident():.0f} N in one screw, its thread shears at {thread_shear(hold_thread()):.0f} N")
    print(f"hold-down springs: 3 screws, {h:.0f} N each, {p.FLATS_HOLD} flats past the first touch; half a flat less or more: {hold_force(p.S_SPR_HOLD - 1 / 12 / p.N_SPR_HOLD):.0f} to {hold_force(p.S_SPR_HOLD + 1 / 12 / p.N_SPR_HOLD):.0f} N")
    res, area = ring_table(h)
    print(f"area of the four pads under the plate {area:.0f} mm2")
    top = washer_face(h)
    for lat, (fr, q, name, ha), mf in res:
        print(f"{lat:3d}  worst: {100*fr:.0f} % of the pads still pressed, peak {q:.1f} MPa ({name}, RA {ha}), for stiff plates")
    mf = res[0][2]
    print(f"friction x radius, N.m per unit of friction: {mf:.0f} below the plate, {top:.0f} above it, under the three large washers; the nut in its bush {swivel():.1f} N.m more, at the screw")
    turn = [60 * p.PITCH_AZ / abs(p.az_screw(q + 0.5)[2] - p.az_screw(q - 0.5)[2]) for q in (-6, 0, 6)]
    print("azimuth: one turn of the wheel = " + " / ".join(f"{q:.1f}" for q in turn) + f" arcmin at -6 / 0 / +6 deg, one tooth {turn[1] / p.WHEEL_AZ['z']:.2f}")
    for mu in (0.06, 0.08, 0.12):
        a, b = mu * (mf + top), mu * (1.5 * mf + top)
        print(f"  friction {mu}: holds {a:.1f} N.m, {b:.1f} if the plate is bent: {a/GUST:.1f} times the gust, {2*a:.0f} to {2*b:.0f} N on the scale at 0.5 m; screw {az_force(a):.0f} to {az_force(b):.0f} N, wheel {knob_torque(a):.2f} to {knob_torque(b):.2f} N.m")
    print(f"  with no friction at all in the plate, the gust gives {1000 * GUST / abs(p.Y_AZ):.0f} N in the azimuth screw. Its springs give {p.spring_force('16x8.2x0.9', p.S_SPR_AZ):.0f} N")
    # accident: 200 N at the end of the tube = 150 N.m on any axis
    print("accident 150 N.m:")
    for lat in (30, 48, 60):
        L, arm, *_ = p.strut(lat)
        f = 150000 / arm
        f += max(abs(v) for v in strut_forces(lat, 0))                 # the weight of the telescope is there as well
        side = 150000 / (2 * p.X_BUSH) + pivot_loads(lat, 0)
        print(f"  lat {lat}: altitude: rod {f:.0f} N = {f/A6:.0f} MPa on 20.1 mm2 (4.8: 340), Euler {math.pi**2*206000*math.pi/64*4.773**4/L**2:.0f} N; side: {side:.0f} N on one pivot screw, {pin_bending(side):.0f} MPa in its neck (class 12.9: 1080); the azimuth plate lifts at {lift_moment(lat, h)[0]:.0f} N.m in all, {lift_moment(lat, h)[1]:.0f} N.m of push with the telescope toward the pole")
    print("side test, weight 600 mm toward the pole, gauge 300 mm from the pivot on the other side:")
    for lat in LATS:
        a, b = side_test(lat, 7.6), side_test(lat, 4.5)
        print(f"  lat {lat}: 7.6 kg pull {a[0]:.0f} N, springs {preload():.0f} N, wheel lifts {a[1]:.2f} mm = {a[2]:.2f} mm at the gauge; 4.5 kg pull {b[0]:.0f} N, lift {b[1]:.2f} mm")
    for name, kg, r in (("7.6 kg east or west", 7.6, 600.0), ("7.6 kg toward the pole, without the lift", 7.6, 600.0 - p.Y_P), ("7.6 kg away from the pole", 7.6, 600.0 + p.Y_P), ("4.5 kg toward the pole", 4.5, 600.0 - p.Y_P)):
        q = kg * G * r / 1000
        print(f"  {name}: {q:.0f} N.m = " + ", ".join(f"{300 * q / k:.2f}" for k in (25000, 31000, 35000)) + " mm at the gauge for 25 000, 31 000, 35 000 N.m/rad")
