#!/usr/bin/env python3
"""The base against the zone of the mount and the telescope: python check_envelope.py LAT [AZ] [motors]
motors: with the motor kit, each motor only where it may stand (motors.py).
Zone (measured on the v2.0 model): r = distance to the RA axis, h = height above the flange plane.
  r < 57       : free up to h = 20
  r > 57       : the knobs of the saddle pass here when RA and DEC turn, up to 140 deg from the upper side (RA stops at 105, and the
                 saddle is 35 deg wide on each side of its middle). KNOBS gives the lowest height that they reach when they are open by
                 8 mm, with the saddle of the Saddle kit (estimated; the v2.0 saddle stays 2.5 mm higher). The base must stay 2 mm below.
                 Beyond r = 70: nothing above the flange plane. On the lower side, past 140 deg: free up to h = 20
  south-up side: nothing beyond r = 78.5 at any depth (telescope tube, parallel to the RA axis)
The last lines give the room to the flange and the fuse box of the Power kit, measured on the solids. Its fuse box hangs beside the nut on top of
the bar: too little room above 55 deg. The cable arm of its flange passes the west pivot. These lines are only printed, for the README."""
import math
import os
import sys

import build123d as bd

import model as m
import motors as k
import params as p

KNOBS = ((57.0, 11.0), (60.0, 10.6), (66.0, 8.8), (70.0, 5.0))
POWER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../upgrades/power/step/Power kit - base flange complete.step")


def room(r, h, x, n):
    """mm from a point of the base, beyond r = 57, up to the knobs of the saddle"""
    if math.degrees(math.atan2(abs(x), n - p.S_RA)) > 140:
        return 22.0 - h
    if r >= KNOBS[-1][0]:
        return -h
    (r0, h0), (r1, h1) = next((a, b) for a, b in zip(KNOBS, KNOBS[1:]) if r < b[0])
    return h0 + (h1 - h0) * (r - r0) / (r1 - r0) - h


def points(s, tol=0.15):
    v, _ = s.tessellate(tol, 0.2)
    return v


def check(lat, az=0.0, motors=False):
    a = math.radians(lat)
    ca, sa, r = math.cos(a), math.sin(a), math.radians(az)
    out = []
    for s, g in m.assembly(lat, az) + (k.assembly(lat, az) if motors else []):
        far = hi = tele = None
        for v in points(s):
            x, y, z = v.X, v.Y, v.Z
            x, y = x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r)    # undo the azimuth (turned by -az)
            y, z = y - p.Y_P, z - p.Z_P
            n, u = -y * sa + z * ca, y * ca + z * sa
            h, q = u - p.U_FL, n - p.S_RA
            d = math.hypot(x, q)
            if h > 0.01 and d > 57 and (far is None or room(d, h, x, n) < room(*far)):
                far = (d, h, x, n)
            if h > 0.01 and d <= 57 and (hi is None or h > hi[0]):
                hi = (h, d, x, n)
            if q > 0 and (tele is None or d > tele[0]):
                tele = (d, h, x, n)
        out.append((s.label, far, hi, tele))
    return out


def power_kit(lat):
    """mm from the flange and the fuse box of the Power kit to the bar with its rod and screws, then to the nut on top of the bar and to a thin
    nut alone in its place, each at any angle and with one flat parallel to the bar. In the file of the kit the under side of the flange is at
    Z -30.5, its lower side at +X, west at +Y"""
    place = m.frame_s(lat).inverse() * m.frame_t(lat) * bd.Pos(0, p.S_RA, p.U_FL + 30.5) * bd.Rot(0, 0, -90)
    kit = [place * q for q in bd.import_step(POWER).children if q.label.startswith(("PW-01", "PW-04", "PW-06", "Screw_M3x8,_countersunk"))]
    own = [m.frame_s(lat).inverse() * s for s, g in m.assembly(lat, 0.0) if s.label.startswith(("PL-B06", "PL-H14", "PL-H07 Cone screw M8 bar", "PL-H08 Thin nut M8 bar", "PL-H11 Washer M6 on top"))]
    w, room = p.strut(lat)[0] + p.BAR["w"], lambda *s: min(a.distance_to(b) for a in kit for b in s)
    return room(*own), [(room(m.cyl(p.C6, w + z, w + z + h)), room(m.hexa(p.AF6, w + z, w + z + h))) for z, h in ((p.H_WASH, p.H_LOCK), (0.0, 3.2))]



def cable_arm():
    """mm from the cable arm of the flange PW-01 to the west cheek, to the shim ring beside it and to the head of the pivot screw. The same at every
    latitude: all are round the pivot"""
    arm = bd.Pos(0, p.S_RA, p.U_FL + 30.5) * bd.Rot(0, 0, -90) * next(q for q in bd.import_step(POWER).children if q.label == "PW-01_Base_flange")
    x = p.X_TILT + p.PIV["l"]
    return [arm.distance_to(q) for q in (m.cyl_x(2 * p.R_P, p.X_CHEEK, p.X_OUT), m.cyl_x(16.0, p.X_TILT, p.X_CHEEK), m.cyl_x(p.PIV["dk"], x, x + p.PIV["k"]))]


if __name__ == "__main__":
    lat = float(sys.argv[1])
    m.TEETH, m.MARKS, motors = False, False, "motors" in sys.argv
    az = float(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != "motors" else 0.0
    res = check(lat, az, motors)
    A = min((q for q in res if q[1]), key=lambda q: room(*q[1]), default=None)
    B = max((q for q in res if q[2]), key=lambda q: q[2][0])
    C = max((q for q in res if q[3]), key=lambda q: q[3][0])
    print(f"lat {lat:g} az {az:g} {'with motors' if motors else 'by hand'}")
    bad = 0
    for q in res:
        if q[1] and room(*q[1]) < 2:
            bad += 1
            print(f"   UNDER THE KNOBS, r {q[1][0]:.1f} at h {q[1][1]:.1f}, {room(*q[1]):.1f} mm left  x {q[1][2]:.0f} n {q[1][3]:.0f}: {q[0]}")
        if q[2] and q[2][0] > 20:
            bad += 1
            print(f"   TOO HIGH, h {q[2][0]:.1f} at r {q[2][1]:.1f}: {q[0]}")
        if q[3] and q[3][0] > 78.5 and not q[0].startswith(("PL-K", "PL-B07", "PL-P20")):      # for the motors: check_motors.py
            bad += 1
            print(f"   TELESCOPE, r {q[3][0]:.1f} at h {q[3][1]:.1f} x {q[3][2]:.0f} n {q[3][3]:.0f}: {q[0]}")
    if A:
        print(f"   least room to the knobs of the saddle {room(*A[1]):.1f} mm (r {A[1][0]:.1f}, h {A[1][1]:.1f}) {A[0]}")
    print(f"   worst: top h {B[2][0]:.1f} {B[0]}; telescope r {C[3][0]:.1f} (h {C[3][1]:.1f}) {C[0]}")
    own, ((a1, a2), (b1, b2)) = power_kit(lat)
    print(f"   with the Power kit: {own:.1f} mm to the bar; to the nut on top of it {a1:.1f} mm at any angle, {a2:.1f} with a flat parallel to the bar; to a thin nut of 3.2 mm alone {b1:.1f} and {b2:.1f}")
    print("   its cable arm: {:.2f} mm to the west cheek, {:.2f} to the shim ring, {:.2f} to the head of the pivot screw".format(*cable_arm()))
    sys.exit(bad > 0)
