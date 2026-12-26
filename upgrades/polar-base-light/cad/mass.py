#!/usr/bin/env python3
"""Mass and size of the base, from the solids: python mass.py. Bought parts are simplified, so +-10 %."""
import collections

import model as m

if __name__ == "__main__":
    tot, lines = collections.Counter(), []
    lo, hi = [1e9] * 3, [-1e9] * 3
    for s, g in m.assembly(48.0, 0.0):
        n = s.label
        rho, k = (m.ALU, "machined") if "-B" in n else (m.PETG, "printed") if "-P" in n else (m.STEEL, "bought")
        w = s.volume * rho * 1000
        tot[k] += w
        lines.append((w, n))
        b = s.bounding_box()
        lo = [min(a, c) for a, c in zip(lo, tuple(b.min))]
        hi = [max(a, c) for a, c in zip(hi, tuple(b.max))]
    for w, n in lines:
        print(f"  {w:6.1f} g  {n}")
    print({k: round(v) for k, v in tot.items()}, "total", round(sum(tot.values())), "g")
    print("box at 48 deg:", " x ".join(f"{b - a:.0f}" for a, b in zip(lo, hi)), "mm; from", [round(q, 1) for q in lo], "to", [round(q, 1) for q in hi])
