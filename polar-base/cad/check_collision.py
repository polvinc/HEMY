#!/usr/bin/env python3
"""Every pair of parts that shares volume, at one position, by hand: python check_collision.py LAT AZ [ROD]
With the motor kit: check_motors.py. ROD: another threaded rod than the usual one, where two will do (91, 104 or 111).
Then the axis of the azimuth screw and the axis of the thread in the barrel nut, measured on the solids: they must be one line.
Threads are drawn as plain cylinders, so a screw overlaps its thread: these pairs are listed in THREADS and only counted."""
import itertools
import sys

import model as m

THREADS = [("PL-H03", "PL-B01"), ("PL-H19", "PL-B01"), ("PL-H28", "PL-B01"), ("PL-H06", "PL-B03"), ("PL-H07", "PL-B03"), ("PL-H07", "PL-B04"),
           ("PL-H07", "PL-H08"), ("PL-H44", "PL-B04"), ("PL-H28", "PL-B03"), ("PL-H47", "PL-B01"), ("PL-H47", "PL-B02"), ("PL-H47", "PL-B06"), ("PL-H14", "PL-B06"), ("PL-H18", "PL-H26"), ("PL-H18", "PL-H08"), ("PL-H49", "PL-P22"),
           ("PL-H48", "PL-H37"), ("PL-H14", "PL-H37"), ("PL-H05", "mount flange"), ("PL-H35", "mount flange")]
NEAR = 0.8            # mm: gaps smaller than this between parts that move against each other are printed


def boxes_touch(a, b, g=0.0):
    return all(tuple(a.min)[i] - g <= tuple(b.max)[i] and tuple(b.min)[i] - g <= tuple(a.max)[i] for i in range(3))


def volume(q):
    return 0.0 if q is None else sum(x.volume for x in q) if isinstance(q, (list, tuple)) else q.volume


def pairs(parts, threads=THREADS, tol=0.05):
    """parts: list of (shape, group). Overlaps (mm3, a, b), number of threads, small gaps (mm, a, b) between two groups"""
    bb, bad, gaps, thr = [s.bounding_box() for s, g in parts], [], [], 0
    for i, j in itertools.combinations(range(len(parts)), 2):
        (s, g), (t, h) = parts[i], parts[j]
        a, b = s.label, t.label
        if not boxes_touch(bb[i], bb[j], NEAR):
            continue
        v = volume(s & t) if boxes_touch(bb[i], bb[j]) else 0.0
        if v > tol:
            if any((a.startswith(x) and b.startswith(y)) or (b.startswith(x) and a.startswith(y)) for x, y in threads):
                thr += 1
            else:
                bad.append((round(v, 2), a, b))
        elif g != h:
            d = s.distance_to(t)
            if 0.02 < d < NEAR:
                gaps.append((round(d, 2), a, b))
    return sorted(bad, reverse=True), thr, sorted(gaps)


def axes(lat, az):
    """angle (deg) and distance (mm) between the azimuth screw and the thread of its nut"""
    parts = {s.label[:6]: s for s, g in m.assembly(lat, az) if s.label.startswith(("PL-H18", "PL-H26"))}

    def axis(code, r):
        f = [q for q in parts[code].faces() if q.geom_type == m.bd.GeomType.CYLINDER and q.radius and abs(q.radius - r) < 0.02]
        return max(f, key=lambda q: q.area).axis_of_rotation

    u, v = axis("PL-H18", 4.0), axis("PL-H26", m.p.TAP["M8"] / 2)
    t = u.direction.get_angle(v.direction)
    return min(t, 180 - t), (m.bd.Vector(*v.position) - m.bd.Vector(*u.position)).cross(u.direction).length


if __name__ == "__main__":
    lat, az = float(sys.argv[1]), float(sys.argv[2])
    rod = float(sys.argv[3]) if len(sys.argv) > 3 else None
    m.TEETH = m.MARKS = False
    parts = m.assembly(lat, az, mount=True, rod=rod)
    bad, thr, gaps = pairs(parts)
    print(f"lat {lat:g} az {az:g}, rod {rod or m.p.rod_length(lat):g}: {len(parts) - 1} parts, {thr} threads, {len(bad)} overlaps")
    for b in bad:
        print("   ", *b)
    print("    smallest gaps:", "; ".join(f"{d} {a[3:26]} / {b[3:26]}" for d, a, b in gaps[:6]))
    t, d = axes(lat, az)
    print(f"    azimuth screw and its nut: {t:.3f} deg and {d:.3f} mm between their axes, lean {m.p.az_screw(az)[4]:.2f} deg in the cheek")
    sys.exit(bool(bad) or t > 0.02 or d > 0.02)
