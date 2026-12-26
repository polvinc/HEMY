#!/usr/bin/env python3
"""Every pair of parts that shares volume, at one latitude and azimuth: python check_collision.py LAT AZ
Threads are drawn as plain cylinders, so a screw overlaps its thread: these pairs are listed in THREADS and only counted."""
import itertools
import sys

import model as m

THREADS = [("PL-H02", "PL-B01"), ("PL-H03", "PL-B01"), ("PL-H06", "PL-B03"), ("PL-H07", "PL-B03"), ("PL-H07", "PL-B04"), 
           ("PL-H18", "PL-H09"), ("PL-H07", "PL-H08"), ("PL-H14", "PL-B06"), ("PL-H19", "PL-B01"), ("PL-H05", "mount flange"),
           ("PL-H17", "PL-P01")]


def boxes_touch(a, b, g=0.0):
    return all(tuple(a.min)[i] - g <= tuple(b.max)[i] and tuple(b.min)[i] - g <= tuple(a.max)[i] for i in range(3))


def check(lat, az, tol=0.05):
    parts = [s for s, g in m.assembly(lat, az, mount=True)]
    bb = [s.bounding_box() for s in parts]
    bad, thr = [], 0
    for i, j in itertools.combinations(range(len(parts)), 2):
        if not boxes_touch(bb[i], bb[j]):
            continue
        q = parts[i] & parts[j]
        v = 0.0 if q is None else (sum(x.volume for x in q) if isinstance(q, (list, tuple)) else q.volume)
        if v > tol:
            a, b = parts[i].label, parts[j].label
            if any((a.startswith(x) and b.startswith(y)) or (b.startswith(x) and a.startswith(y)) for x, y in THREADS):
                thr += 1
                continue
            bad.append((round(v, 1), a, b))
    return sorted(bad, reverse=True), thr, len(parts)


if __name__ == "__main__":
    lat, az = float(sys.argv[1]), float(sys.argv[2])
    bad, thr, n = check(lat, az)
    print(f"lat {lat:g} az {az:g}: {n} parts, {thr} threads, {len(bad)} collisions")
    for b in bad:
        print("   ", *b)
