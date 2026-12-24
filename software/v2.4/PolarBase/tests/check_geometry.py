#!/usr/bin/env python3
"""The formulas of src/hemy/geometry.h against the 3D model of the base (hardware/cad/v2.4/params.py)."""
import math, os, re, sys
sys.dont_write_bytecode = True
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "../../../../hardware/cad/v2.4"))
import params as p
src = open(os.path.join(here, "../src/hemy/geometry.h")).read()
def const(name): return float(re.search(name + r" = ([0-9.]+)", src).group(1))
K0, K1, off, arm, side = (const(n) for n in ("kK0", "kK1", "kOffsetDeg", "kArmMm", "kSideMm"))

def length(lat): return math.sqrt(K0 - K1 * math.sin(math.radians(lat + off)))
def nut(az): a = math.radians(az); return side * (1 / math.cos(a) - 1) + arm * math.tan(a)

alt = max(abs(length(d / 10) - p.strut_length(d / 10)) for d in range(197, 654))
# in the model the azimuth counts the other way (seen from below), and only the travel matters
model = lambda az: p.az_nut(az)[0] - p.az_nut(0)[0]
az = min(max(abs(s * nut(d / 10) - model(k * d / 10)) for d in range(-82, 83)) for s in (1, -1) for k in (1, -1))
print("largest difference with the 3D model: altitude %.5f mm, azimuth %.5f mm of screw" % (alt, az))
print("in angle: altitude %.4f arcmin, azimuth %.4f arcmin" % (alt * 60 * 180 / math.pi / 92, az * 60 * 180 / math.pi / arm))
teeth = {"kAzRawPerTurn": 3200 * p.Z_BZ / p.Z_MOT / p.PITCH, "kAltRawPerTurn": 3200 * p.Z_BA / p.Z_MOT / p.PITCH}
for name, value in teeth.items():
    assert const(name) == value, (name, const(name), value)
assert alt < 0.002 and az < 0.002, "geometry.h does not follow the model"
