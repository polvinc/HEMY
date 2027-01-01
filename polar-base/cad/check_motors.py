#!/usr/bin/env python3
"""The two motors, their hood and the electronics box on the base: python check_motors.py LAT AZ [ROD]
Overlaps between all parts, room for the mount and the telescope, tripod plane. Teeth are plain cylinders here.
Telescope: the face of the saddle that carries its bar is 87 mm from the RA axis on HEMY v2.1 and 78.5 mm on v2.0. It turns 105 deg to each side. The tube
can point anywhere, so it clears a part when its wall is further from the saddle face than this part. The script gives how far the hood and the box
stand beyond this face: a tube needs that, plus ROOM, between the saddle face and its wall. The bar and the rings of a telescope take more than that."""
import math
import sys

import model as m
import motors as k
import params as p
from check_collision import THREADS, pairs
from check_envelope import room

ALL_THREADS = THREADS + [("PL-K19", "PL-B03"), ("PL-K22", "PL-B05"), ("PL-K07", "PL-K01"), ("PL-K26", "PL-K01"),
                         ("PL-K33", "PL-H41"), ("PL-K03", "PL-H37"), ("PL-K03", "PL-K02"), ("PL-K33", "PL-K02"), ("PL-E08", "PL-B01"), ("PL-E08", "PL-B02"), ("PL-E08", "PL-P18"), ("PL-E13", "PL-P18"), ("PL-E13", "PL-P24"), ("PL-H49", "PL-P25"),
                         ("PL-K29", "PL-B07"), ("PL-K30", "PL-B03"), ("PL-K29", "PL-K32"), ("PL-H47", "PL-B06")]

FACE = {"HEMY v2.1": 87.0, "HEMY v2.0": 78.5}      # saddle face from the RA axis
RA_END = 105                                       # deg to each side
ROOM = 5.0                                         # mm between the hood and the telescope, our choice
WALL = {"HEMY v2.1": 25.0, "HEMY v2.0": 35.0}      # what the page asks: saddle face to tube


def zone(lat, az, shapes):
    """flange: least room, mm, below the knobs of the saddle and the mount, above the flange plane (zone of check_envelope.py). low: lowest point, the top of the tripod is at params.Z_HEAD. far: how far a part stands from
    the RA axis on the side of the telescope, for RA up to 105 deg"""
    a, r = math.radians(lat), math.radians(az)
    flange, low, far = (999, ""), (999, ""), (0, "")
    for s in shapes:
        for v in s.tessellate(0.15, 0.2)[0]:
            x, y = v.X * math.cos(r) - v.Y * math.sin(r), v.X * math.sin(r) + v.Y * math.cos(r)
            dy, dz = y - p.Y_P, v.Z - p.Z_P
            n, u = -dy * math.sin(a) + dz * math.cos(a) - p.S_RA, dy * math.cos(a) + dz * math.sin(a) - p.U_FL
            d = math.hypot(x, n)
            if u > 0.1:
                flange = min(flange, (room(d, u, x, n + p.S_RA) if d > 57 else 22.0 - u, s.label))
            low = min(low, (v.Z, s.label))
            q = abs(math.degrees(math.atan2(x, n)))
            far = max(far, (d * math.cos(math.radians(max(q - RA_END, 0.0))), s.label))
    return flange, low, far


def kit(lat, az, box=True):
    q = k.assembly(lat, az)
    if box:
        import electronics_box as e
        import hood
        import sensors
        q = q + e.assembly(lat, az) + hood.assembly(lat, az) + sensors.assembly(lat, az)
    return q


if __name__ == "__main__":
    lat, az = float(sys.argv[1]), float(sys.argv[2])
    m.TEETH = m.MARKS = False
    rod = next((float(q) for q in sys.argv[3:] if q[0].isdigit()), None) or p.rod_length(lat)
    base, mot = m.assembly(lat, az, mount=True, rod=rod), kit(lat, az, "nobox" not in sys.argv)
    bad, thr, gaps = pairs(mot + base, ALL_THREADS)
    mine = ("PL-K01", "PL-K02", "PL-K21", "PL-B07", "PL-P17", "PL-P18", "PL-P19", "PL-P20", "PL-P21", "PL-P22", "PL-P23", "PL-P24", "PL-P25", "PL-E12", "PL-H41", "PL-P04")
    ours = [(s, s.bounding_box()) for s, g in mot + base if s.label != "mount flange"]
    apart = lambda a, b: math.sqrt(sum(max(u - v, w - x, 0) ** 2 for u, v, w, x in ((a.min.X, b.max.X, b.min.X, a.max.X), (a.min.Y, b.max.Y, b.min.Y, a.max.Y), (a.min.Z, b.max.Z, b.min.Z, a.max.Z))))
    near = sorted((round(s.distance_to(q), 1), s.label, q.label) for i, (s, a) in enumerate(ours) for q, b in ours[i + 1:] if s.label.startswith(mine) and apart(a, b) < 6)
    near = [q for q in near if q[0] > 0.05 and not (q[1][:6] in ("PL-K21", "PL-B07", "PL-B08", "PL-K28", "PL-P17", "PL-P18", "PL-P19") and q[2][:6] in ("PL-K22", "PL-K26", "PL-K27", "PL-K25", "PL-K07", "PL-K18", "PL-K19", "PL-E08", "PL-E02", "PL-E10", "PL-E11", "PL-H06", "PL-H11", "PL-K29", "PL-K30"))]
    flange, low, far = zone(lat, az, [s for s, g in mot])
    print(f"lat {lat:g} az {az:g}, rod {rod:g}: {len(mot) + len(base) - 1} parts, {thr} threads and belts, {len(bad)} overlaps")
    for b in bad:
        print("   ", *b)
    print("    smallest gaps:", "; ".join(f"{d} {a[3:28]} / {b[3:28]}" for d, a, b in near[:6]))
    print(f"    above the flange plane: {flange[0]:.1f} mm of room to the mount (2 at least) {flange[1]}; lowest point {low[0] - p.Z_HEAD:+.1f} mm from the top of the tripod, {low[1]}")
    fail = bool(bad) or flange[0] < 2 or low[0] < p.Z_HEAD - 0.01
    for name, f in FACE.items():
        out = far[0] - f
        print(f"    {name}: {out:+.1f} mm beyond the saddle face, {far[1]}. Saddle face to tube, asked on the page: {WALL[name]:g}")
        fail |= out + ROOM > WALL[name]
    sys.exit(fail)
