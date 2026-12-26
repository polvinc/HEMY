#!/usr/bin/env python3
"""The motor kit on the base: python check_motors.py LAT AZ [ROD]
Overlaps between all parts of the base and of the kit, room for the telescope and the mount, tripod plane. Each motor stands on the base only
where it may: altitude up to 51.3 deg, azimuth from 40 deg on (motors.py). Teeth are plain cylinders here.
Telescope: its saddle face is 78.5 mm from the RA axis and turns 105 deg to each side. The tube can point anywhere, so it clears a part when its
wall is further from the saddle face than this part. Everything but the azimuth motor must stay behind the saddle face. The azimuth motor does not,
on the west side: the script gives the distance that the telescope must have, and compares it with the figures below, which are those of the page."""
import math
import sys

import model as m
import motors as k
import params as p
from check_collision import THREADS, pairs

ALL_THREADS = THREADS + [("PL-K19", "PL-B03"), ("PL-K22", "PL-B05"), ("PL-K07", "PL-K01"), ("PL-K26", "PL-K01"), ("PL-K02", "PL-K01"),
                         ("PL-K03", "PL-H41"), ("PL-K03", "PL-K02"), ("PL-K24", "PL-H37"), ("PL-K24", "PL-K02")]

R_SADDLE, H_SADDLE, RA_END = 78.5, 100.5, 105      # saddle face from the RA axis, its middle above the flange plane, deg to each side
ROOM = 5.0                                         # mm between motor and telescope, our choice
WALL, WALL_70, REAR = 51.0, 29.0, 95.0             # what the page asks: saddle face to tube, the same if RA stays within 70 deg, plate and rings from the middle of the saddle
OUTSIDE = ("PL-K01 Az", "PL-K23", "PL-K18", "PL-K19", "PL-K20", "PL-K07", "PL-K02 Pulley GT2 16 teeth azimuth", "PL-K03")    # the azimuth motor and what holds it


def zone(lat, az, shapes):
    """flange: largest radius above the flange plane. low: lowest point near the middle of the tripod. rest: how far a part stands beyond the
    saddle face, without the azimuth motor. east, wall: the same for the azimuth motor, telescope on the east side, and on the west side for RA up
    to 70, 90 and 105 deg. rear: its nearest point beyond the saddle face, from the middle of the saddle. west: distances from the centre where it
    is less than 2 mm above the tripod plane"""
    a, r = math.radians(lat), math.radians(az)
    flange, low, rest, east, wall, rear, west = (0, ""), (99, ""), (-99, ""), -99, {70: -99, 90: -99, RA_END: -99}, 999, []
    turn = [(math.sin(math.radians(q)), math.cos(math.radians(q))) for q in range(-RA_END, 1)]      # deg of RA, - = west
    for s in shapes:
        out = s.label.startswith(OUTSIDE)
        for v in s.tessellate(0.15, 0.2)[0]:
            x, y = v.X * math.cos(r) - v.Y * math.sin(r), v.X * math.sin(r) + v.Y * math.cos(r)
            dy, dz = y - p.Y_P, v.Z - p.Z_P
            n, u = -dy * math.sin(a) + dz * math.cos(a) - p.S_RA, dy * math.cos(a) + dz * math.sin(a) - p.U_FL
            d = math.hypot(x, n)
            if u > 0.1:
                flange = max(flange, (d, s.label))
            if math.hypot(v.X, v.Y) < 75:
                low = min(low, (v.Z, s.label))
            if out and v.Z < 2:
                west.append(math.hypot(v.X, v.Y))
            q = math.degrees(math.atan2(x, n))
            beyond = lambda a0, a1: d * math.cos(math.radians(max(a0 - q, q - a1, 0.0))) - R_SADDLE      # most, for RA from a0 to a1. + = beyond the face
            if not out:
                rest = max(rest, (beyond(-RA_END, RA_END), s.label))
                continue
            east = max(east, beyond(0, RA_END))
            for e in wall:
                wall[e] = max(wall[e], beyond(-e, 0))
            if d > R_SADDLE:
                for sn, cs in turn:
                    if x * sn + n * cs > R_SADDLE:
                        rear = min(rear, math.hypot(u - H_SADDLE, x * cs - n * sn))
    return flange, low, rest, east, wall, rear, (min(west), max(west)) if west else None


if __name__ == "__main__":
    lat, az = float(sys.argv[1]), float(sys.argv[2])
    m.TEETH = False
    rod = float(sys.argv[3]) if len(sys.argv) > 3 else p.rod_length(lat)
    base, kit = m.assembly(lat, az, mount=True, rod=rod), k.assembly(lat, az)
    names = " and ".join(n for n, g in (("altitude", "alt"), ("azimuth", "az")) if any(q[1] == g for q in kit))
    bad, thr, gaps = pairs(kit + base, ALL_THREADS)
    flange, low, rest, east, wall, rear, west = zone(lat, az, [s for s, g in kit])
    print(f"lat {lat:g} az {az:g}, motors: {names}; rod {rod:g}: {len(kit) + len(base) - 1} parts, {thr} threads and belts, {len(bad)} overlaps")
    for b in bad:
        print("   ", *b)
    print("    smallest gaps of the kit:", "; ".join(f"{d} {a[3:28]} / {b[3:28]}" for d, a, b in [q for q in gaps if q[1].startswith("PL-K")][:6]))
    print(f"    above the flange plane r {flange[0]:.1f} (limit 57) {flange[1]}; lowest inside r 75: z {low[0]:.2f} {low[1]}")
    fail = bool(bad) or flange[0] > 57 or low[0] < 0
    if rest[0] > -99:
        print(f"    telescope: the altitude motor and its parts stay {-rest[0]:.1f} mm behind the saddle face, {rest[1]}")
        fail |= rest[0] > 0
    if "azimuth" in names:
        print(f"    telescope on the east side: the azimuth motor stays {-east:.1f} mm behind the saddle face")
        print(f"    on the west side it stands {wall[70]:.1f} mm beyond the saddle face for RA within 70 deg (page {WALL_70:g} with {ROOM:g} mm of room), {wall[90]:.1f} at 90, {wall[RA_END]:.1f} at {RA_END} (page {WALL:g})")
        print(f"    its nearest point beyond the saddle face: {rear:.1f} mm from the middle of the saddle (page {REAR:g} with {ROOM:g} mm of room)." + (f" Less than 2 mm above the tripod plane from {west[0]:.0f} to {west[1]:.0f} mm from the centre" if west else ""))
        fail |= east > 0 or wall[70] + ROOM > WALL_70 or wall[RA_END] + ROOM > WALL or rear < REAR + ROOM
    sys.exit(fail)
