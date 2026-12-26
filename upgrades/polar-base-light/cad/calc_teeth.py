#!/usr/bin/env python3
"""Printed teeth of the altitude gear (PL-P07 on PL-P01): bending at the root. python calc_teeth.py
Calculated, never measured. The whole force is put on the tip of one tooth: the worst case, two pairs often share it.
The sharp corner at the root is counted with a factor of 1.5 (assumed). Strength of printed PETG assumed: 45 MPa inside a layer. The teeth bend inside the layers, not across them."""
import math

import calc as c
import calc_motors as cm
import model as m
import motors as k
import params as p

LOW = p.YK["floor"][1] + p.H_PACK + 0.3 + p.Z_WHEEL[0] + 1.0         # teeth of the wheel, frame S: above the chamfer of 1 mm
HIGH = LOW - 1.0 - p.Z_WHEEL[0] + p.Z_WHEEL[1]
WIDTH, STRENGTH, CORNER = min(HIGH, k.W_PIN[1]) - max(LOW, k.W_PIN[0]), 45.0, 1.5      # mm of teeth in contact, MPa, corner at the root
SHAFT = 28.0                                   # N, side load that catalogues of common NEMA 17 motors allow 20 mm from the motor face


def root_stress(z, x, force, width):
    """largest bending stress over the height of the tooth, force at the tip along the line of action"""
    pts = m.gear_pts(z, x, n=40)[:82]
    half = [(q[0], abs(q[1])) for q in pts[:41]]                     # one flank: along the tooth, half thickness
    ra = p.GEAR["m"] * (z / 2 + 1 + x)
    tip = half[-1]
    a = math.acos(p.GEAR["m"] * z / 2 * math.cos(math.radians(20)) / ra) - math.atan2(tip[1], tip[0])    # force against the across direction
    return CORNER * max(6 * force * math.cos(a) * (tip[0] - h) / (width * (2 * t) ** 2) for h, t in half[:-2])


if __name__ == "__main__":
    g = p.GEAR
    base = g["m"] * g["zp"] / 2 * math.cos(math.radians(20)) / 1000  # m, base radius of the pinion
    need = [max(c.wheel_torque(c.strut_forces(lat)[3], c.preload(cm.flats(lat)), *mu) for lat in (20, 30, 35, 43, 48)) for mu in cm.FRICTION]
    calm = c.wheel_torque(c.strut_forces(48)[0], c.preload(3))
    rows = (("telescope on, no wind, 48 deg", calm / (cm.R_ALT * cm.ETA_GEAR)), ("worst latitude with a gust", need[0] / (cm.R_ALT * cm.ETA_GEAR)),
            ("the same with friction %.2f and %.2f" % cm.FRICTION[1], need[1] / (cm.R_ALT * cm.ETA_GEAR)),
            ("motor of 0.42 N.m blocked, 1.2 A", 0.42 * 1.2 / 1.5), ("motor of 0.45 N.m blocked, 1.2 A", 0.45 * 1.2 / 1.5),
            ("the same at 1.35 A, the most that the firmware takes", 0.45 * 1.35 / 1.5))
    print(f"teeth in contact over {WIDTH:.1f} mm, their middle {max(LOW, k.W_PIN[0]) + WIDTH / 2 - k.W_FACE:.1f} mm from the motor face")
    for name, t in rows:
        f = t / base
        s = root_stress(g["zp"], g["xp"], f, WIDTH), root_stress(g["zw"], g["xw"], f, WIDTH)
        print(f"{name:54s} motor {t:.3f} N.m, {f:4.0f} N on the teeth: pinion {s[0]:4.0f} MPa, wheel {s[1]:4.0f} MPa, strength / stress {STRENGTH / max(s):.2f}, side load on the shaft {f / SHAFT:.1f} times {SHAFT:g} N")
    d, bore = 2 * g["m"] * (g["zp"] / 2 + g["xp"] - 1.25), 5.1
    j = math.pi * (d**4 - bore**4) / 32
    print(f"pinion twisted by a blocked motor: {1000 * 0.405 * d / 2 / j:.0f} MPa across the layers")
