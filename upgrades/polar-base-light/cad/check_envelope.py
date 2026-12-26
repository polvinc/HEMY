#!/usr/bin/env python3
"""The base against the zone of the mount and the telescope: python check_envelope.py LAT [AZ]
Zone (measured on the v2.0 model, engineering report 01-mount): r = distance to the RA axis, h = height above the flange plane.
  h > 0        : nothing beyond r = 57
  r < 57       : free up to h = 20
  south-up side: nothing beyond r = 78.5 at any depth (telescope tube, parallel to the RA axis)"""
import math
import sys

import model as m
import params as p


def points(s, tol=0.15):
    v, _ = s.tessellate(tol, 0.2)
    return v


def check(lat, az=0.0):
    a = math.radians(lat)
    ca, sa, r = math.cos(a), math.sin(a), math.radians(az)
    out = []
    for s, g in m.assembly(lat, az):
        far = hi = tele = None
        for v in points(s):
            x, y, z = v.X, v.Y, v.Z
            x, y = x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r)    # undo the azimuth (turned by -az)
            y, z = y - p.Y_P, z - p.Z_P
            n, u = -y * sa + z * ca, y * ca + z * sa
            h, q = u - p.U_FL, n - p.S_RA
            d = math.hypot(x, q)
            if h > 0.01 and (far is None or d > far[0]):
                far = (d, h, x, n)
            if h > 0.01 and d <= 57 and (hi is None or h > hi[0]):
                hi = (h, d, x, n)
            if q > 0 and (tele is None or d > tele[0]):
                tele = (d, h, x, n)
        out.append((s.label, far, hi, tele))
    return out


if __name__ == "__main__":
    lat = float(sys.argv[1])
    az = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    res = check(lat, az)
    A = max((q for q in res if q[1]), key=lambda q: q[1][0])
    B = max((q for q in res if q[2]), key=lambda q: q[2][0])
    C = max((q for q in res if q[3]), key=lambda q: q[3][0])
    print(f"lat {lat:g} az {az:g}")
    for q in res:
        if q[1] and q[1][0] > 57:
            print(f"   ABOVE FLANGE, r {q[1][0]:.1f} > 57 at h {q[1][1]:.1f}  x {q[1][2]:.0f} n {q[1][3]:.0f}: {q[0]}")
        if q[2] and q[2][0] > 20:
            print(f"   TOO HIGH, h {q[2][0]:.1f} at r {q[2][1]:.1f}: {q[0]}")
        if q[3] and q[3][0] > 78.5:
            print(f"   TELESCOPE, r {q[3][0]:.1f} at h {q[3][1]:.1f} x {q[3][2]:.0f} n {q[3][3]:.0f}: {q[0]}")
    print(f"   worst: beside the flange r {A[1][0]:.1f} (h {A[1][1]:.1f}) {A[0]}; top h {B[2][0]:.1f} {B[0]}; telescope r {C[3][0]:.1f} (h {C[3][1]:.1f}) {C[0]}")
