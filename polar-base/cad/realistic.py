#!/usr/bin/env python3
"""Play, stiffness and torque of the wheels with realistic spreads: 20 000 draws, 5 % / median / 95 %.

    python3 realistic.py      # needs numpy

calc.py gives one figure for one friction. Here friction, thread play and contact stiffness vary together. The ranges are ASSUMPTIONS from
general practice, nothing is measured: friction of PTFE 0.05 to 0.13, of the needle bearing 0.002 to 0.006, of greased threads 0.11 to 0.19; stiffness of threads, needle bearings,
cones and bushes 60 to 250 N/um each; play of the thread M8 6g in 6H 0.03 to 0.30 mm on the diameter;
counter nut set by hand to 60 to 150 N.
"""
import math

import numpy as np

import calc as c
import params as p

N, DEG = 20000, math.radians(30)
rng = np.random.default_rng(1)
arcmin = lambda rad: rad * 180 / math.pi * 60
Y = abs(p.Y_AZ)
K_FE = {"v2.0": (47000, 50300), "PW-01": (48500, 106000)}      # fe_study.py at 48 deg: altitude, side, without joints


def draw(lo, hi):
    """normal spread, lo to hi = two sigma on each side, cut there"""
    return np.clip(rng.normal((lo + hi) / 2, (hi - lo) / 4, N), lo, hi)


def show(a, n=1):
    return " / ".join(f"{np.percentile(a, q):.{n}f}" for q in (5, 50, 95))


MU_SHEET, MU_T, ROLL = draw(.05, .13), draw(.11, .19), draw(.002, .006)
CLEAR = np.clip(rng.normal(.16, .045, N), .028, .30)                                 # play of the thread M8 on the diameter
K_AZ, BALL, STICK = draw(7500, 11500), draw(.005, .02), draw(.05, .25)               # N/mm; mm; share of the friction lost when it starts to move
RHO = np.arctan(MU_T / math.cos(DEG))
PRE_CNT = draw(60, 150)                                                              # N, counter nut turned by hand until it just presses
PRESS = np.linspace(0, .35, 400)
FORCE = np.array([p.spring_force("16x8.2x0.9", s) for s in PRESS])


def azimuth(pre):
    """pre: N of one hold-down screw"""
    m = MU_SHEET * c.washer_face(pre) + ROLL * c.ring_table(pre)[0][0][2]
    f = 1000 * (m + c.swivel()) / Y
    nuts = PRE_CNT * c.R8 * (np.tan(RHO + c.LEAD8) + np.tan(RHO - c.LEAD8))
    wheel = (f * c.R8 * np.tan(RHO + c.LEAD8) + nuts + (f + 2 * p.spring_force("16x8.2x0.9", p.S_SPR_AZ)) * c.K_ROLL * 7.25) / 1000 + .05
    gap, bend, n = CLEAR * math.tan(DEG), 2 * f / K_AZ, p.CNT["n"]
    press = lambda q: np.interp(q / n, FORCE, PRESS)                    # mm, the disc springs of the counter nut, one in the other
    thread = np.clip(press(f) - press(PRE_CNT), 0, gap)                 # they give way until they carry the friction, or until the other side of the thread touches
    print(f"azimuth, {pre:.0f} N on each hold-down screw")
    print(f"  friction of the plate, N.m      {show(m)}   ")
    left = 1000 * np.maximum(c.GUST - m, 0) / Y                          # N: what the friction does not take in a gust goes into the screw
    opens = np.clip(press(left) - press(PRE_CNT), 0, gap)
    print(f"  a gust of 7 N.m moves the aim by {show(60 * arcmin((left / K_AZ + opens) / Y), 0)} arcsec; the springs of the counter nut give way in {100 * (opens > 0).mean():.0f} % of the draws")
    print(f"  force in the azimuth screw, N   {show(f, 0)}")
    print(f"  torque of the wheel, N.m        {show(wheel, 2)}")
    print(f"  lost when the wheel turns back  {show(arcmin((thread + bend + BALL) / Y))} arcmin: springs of the counter nut {show(arcmin(thread / Y))}, bending {show(arcmin(bend / Y))}")
    print(f"  ... without the counter nut     {show(arcmin((gap + bend + BALL) / Y))} arcmin: thread {show(arcmin(gap / Y))}")
    print(f"  smallest jump                   {show(arcmin(STICK * f / K_AZ / Y), 2)} arcmin")


def altitude():
    pre, w = c.preload() * rng.normal(1, .08, N), []
    for lat in c.LATS:
        arm = p.strut(lat)[1]
        fr = 2 * 2 * draw(.05, .12) * c.CLAMP * rng.uniform(.6, 1.2, N) * p.PIV["d"] / 2 / arm
        load = np.maximum(c.strut_forces(lat, 0)[1], 0) * rng.uniform(.5, 1, N) + fr
        w.append(((pre + load) * c.R2 * np.tan(RHO + c.LEAD) + pre * c.R2 * np.tan(RHO - c.LEAD) + (2 * pre + load) * c.K_ROLL * 6.5) / 1000)
    print(f"altitude wheel, N.m, no gust          {show(np.concatenate(w), 2)}")
    arm = p.strut(48)[1]
    loose = draw(0, .06) * math.tan(DEG)                     # each pair of cone screws pulled back by its thin nut
    print(f"altitude play at 48 deg: cones badly set {show(arcmin(2 * loose / arm))} arcmin, clamps of the pivot left open {show(arcmin(rng.uniform(.013, .09, N) / arm))}")


def stiffness():
    arm, out = p.strut(48)[1] / 1000, {}
    for name, (ka, ks) in K_FE.items():
        joints = 1 / draw(80, 250) + 1 / draw(100, 250) + 1 / draw(60, 180) + 1 / draw(60, 180) + 1 / draw(60, 200)      # um/N: needles, thread, two pairs of cones, pivot
        flat = 1 / draw(500000, 2000000)                                   # needle bearing between two faces that are not quite flat, assumed
        a = 1 / (1 / ka + joints / 1e6 / arm**2 + flat)
        s = 1 / (1 / ks + flat + 1 / draw(120000, 350000) + 1 / draw(150000, 500000))
        out[name] = a, s
        print(f"stiffness at 48 deg with joints, flange {name}: altitude {show(a, 0)}, side {show(s, 0)} N.m/rad; 1 N.m moves the aim by {show(206265 / a)} and {show(206265 / s)} arcsec")
    for name in c.CASES:
        most = max(abs(W * g[0]) / 1000 for n, h, W, g in c.cases(48) if n == name)
        print(f"  {name}: aim moves {show(arcmin(most / out['v2.0'][1]) * math.sin(math.radians(48)))} arcmin to each side on the sky, v2.0 flange")


if __name__ == "__main__":
    azimuth(c.hold_force(p.S_SPR_HOLD))
    altitude()
    stiffness()
