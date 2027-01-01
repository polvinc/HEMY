#!/usr/bin/env python3
"""Mass and size of the base, from the solids: python mass.py [motors]. Bought parts are simplified, so +-10 %. A motor counts for 280 g (data of the seller)."""
import collections
import sys

import model as m
import electronics_box as e
import hood
import motors as k
import sensors
from check_collision import volume

MOTOR = 280.0
# g/mm3: first match wins. The pulleys, the L bracket, the motor plate and the spacers are aluminium
RHO = ((("PL-B", "PL-H37", "PL-H41", "PL-K02", "PL-K18", "PL-K21", "PL-B07"), 2.70e-3), (("PL-P",), 1.27e-3), (("PL-H13",), 2.2e-3), (("PL-K03", "PL-K33", "PL-K34", "PL-E12"), 1.3e-3), (("PL-",), 7.85e-3))


def grams(s):
    return MOTOR if "NEMA" in s.label else volume(s) * next(r for names, r in RHO if s.label.startswith(names))


if __name__ == "__main__":
    motors = "motors" in sys.argv
    parts = m.assembly(48.0, 0.0) + (k.assembly(48.0, 0.0) + e.assembly(48.0, 0.0) + hood.assembly(48.0, 0.0) + sensors.assembly(48.0, 0.0) if motors else [])
    tot, lo, hi = collections.Counter(), [1e9] * 3, [-1e9] * 3
    for s, g in parts:
        n, w = s.label, grams(s)
        tot["machined" if "-B" in n else "printed" if "-P" in n else "motor kit" if "-K" in n else "bought"] += w
        b = s.bounding_box()
        lo = [min(a, c) for a, c in zip(lo, tuple(b.min))]
        hi = [max(a, c) for a, c in zip(hi, tuple(b.max))]
        print(f"  {w:6.1f} g  {n}")
    print({q: round(v) for q, v in tot.items()}, "total", round(sum(tot.values())), "g,", len(parts), "parts")
    print("box at 48 deg:", " x ".join(f"{b - a:.0f}" for a, b in zip(lo, hi)), "mm; from", [round(q, 1) for q in lo], "to", [round(q, 1) for q in hi])
    print(f"middle of the mount flange {m.p.flange_centre(48)[1]:.1f} mm above the tripod")
