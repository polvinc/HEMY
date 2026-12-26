#!/usr/bin/env python3
"""The formulas of the firmware against the 3D model of the base, without a board.

  python3 check_geometry.py          the large base:  src/hemy/geometry.h        and upgrades/polar-base/cad
  python3 check_geometry.py light    the light base:  src/hemy/geometry_light.h  and upgrades/polar-base-light/cad
"""
import math, os, re, sys
sys.dont_write_bytecode = True
here = os.path.dirname(os.path.abspath(__file__))
light = sys.argv[1:] == ["light"]
cad = os.path.join(here, "../../../polar-base-light/cad" if light else "../../cad")
sys.path.insert(0, cad)
import params as p
src = open(os.path.join(here, "../src/hemy", "geometry_light.h" if light else "geometry.h")).read()


def const(name):
    """A number of the header, also a negative one."""
    m = re.search(r"\b" + name + r" = (-?[0-9.]+)", src)
    if m is None: sys.exit("ERROR: %s not found in the header" % name)
    return float(m.group(1))


def same(what, found, expected, tolerance=1e-9):
    if abs(found - expected) > tolerance: sys.exit("ERROR: %s is %r in the firmware, %r in the model" % (what, found, expected))


def large():
    K0, K1, off, arm, side = (const(n) for n in ("kK0", "kK1", "kOffsetDeg", "kArmMm", "kSideMm"))

    def length(lat): return math.sqrt(K0 - K1 * math.sin(math.radians(lat + off)))
    def nut(az): a = math.radians(az); return side * (1 / math.cos(a) - 1) + arm * math.tan(a)

    alt = max(abs(length(d / 10) - p.strut_length(d / 10)) for d in range(197, 654))
    # in the model the azimuth counts the other way (seen from below), and only the travel matters
    model = lambda az: p.az_nut(az)[0] - p.az_nut(0)[0]
    az = min(max(abs(s * nut(d / 10) - model(k * d / 10)) for d in range(-82, 83)) for s in (1, -1) for k in (1, -1))
    same("kAzRawPerTurn", const("kAzRawPerTurn"), 3200 * p.Z_BZ / p.Z_MOT / p.PITCH)
    same("kAltRawPerTurn", const("kAltRawPerTurn"), 3200 * p.Z_BA / p.Z_MOT / p.PITCH)
    return alt, az, 92, arm


def small():
    def screw(axis):
        K0, K1, off = (const("k%s%s" % (axis, n)) for n in ("K0", "K1", "OffsetDeg"))
        return lambda deg: math.sqrt(K0 - K1 * math.sin(math.radians(deg + off)))
    length, travel = screw("Alt"), screw("Az")

    # Azimuth: the lines of model.py itself that place the hole of the west cheek, so that a change there is seen.
    body = open(os.path.join(cad, "model.py")).read().split("def rod_end(az):")[1].split("\ndef ")[0]
    lines = [re.search(r"^\s*(%s = .*)$" % n, body, re.M) for n in ("a", "hx, hy", "x, y")]
    if None in lines: sys.exit("ERROR: rod_end() of model.py has changed: look at check_geometry.py")

    def model(az):  # hole of the cheek to the ball of the rod end. az + = clockwise seen from above, as in the firmware
        v = {"az": az, "p": p, "math": math}
        for line in lines: exec(line.group(1), v)
        return math.hypot(v["x"] - p.X_PIN, v["y"] - p.Y_AZ)

    alt = max(abs(length(d / 10) - p.strut(d / 10)[0]) for d in range(180, 671))
    az = max(abs(travel(d / 10) - model(d / 10)) for d in range(-70, 71))
    same("kAltRawPerTurn", const("kAltRawPerTurn"), 3200 * p.GEAR["zw"] / p.GEAR["zp"] / p.PITCH)
    same("kAzRawPerTurn", const("kAzRawPerTurn"), 3200 * p.Z_KNOB / 16 / p.PITCH)  # 16 teeth on the motor

    # Rods and metal stops, as in check_design.py
    rods = [(float(a), float(b)) for a, b in re.findall(r"\{(\d+), ([0-9.]+), (?:true|false)\}", src)]
    if rods != [(r[0], r[3]) for r in p.RODS]: sys.exit("ERROR: rods and sleeves are %r in the firmware, %r in the model" % (rods, [(r[0], r[3]) for r in p.RODS]))
    same("kLowStopMm", const("kLowStopMm"), p.BAR["w"] + 6.5 - p.YK["floor"][0])
    same("kGapZeroMm", const("kGapZeroMm"), p.BAR["w"] + p.H6 + p.YK_TOP)
    stop = min(math.degrees(math.asin((p.slot_length(x, y) / 2 - 3.0) / math.hypot(x, y))) for x, y in p.HOLD)
    if not const("kAzLimitDeg") + 1.0 <= stop or not const("kAzStopDeg") <= stop <= const("kAzStopDeg") + 0.1: sys.exit("ERROR: the azimuth stops at %.2f degrees in the model" % stop)

    # The table of the ruler in use.md
    row = lambda name: [float(v) for v in re.findall(r"[0-9.]+", re.search(r"^ *\| *%s *\|(.*)$" % name, use, re.M).group(1))]
    use = open(os.path.join(cad, "../use.md")).read()
    lats, gaps = row("Latitude"), row("Gap, mm")
    if len(lats) != len(gaps) or len(lats) < 10: sys.exit("ERROR: the table of the gap in use.md was not understood")
    for lat, gap in zip(lats, gaps): same("the gap at %g degrees" % lat, length(lat) - const("kGapZeroMm"), gap, 0.051)

    # Which way the motors turn for "+": right-hand threads, gears for the altitude, belt for the azimuth.
    # +1 = clockwise. Altitude seen from above, on the shaft end; azimuth seen from the west, the shaft points east.
    longer_alt = 1 if p.strut(49)[0] > p.strut(48)[0] else -1  # does the screw get longer for "+"?
    longer_az = 1 if model(1) > model(0) else -1
    wheel = longer_alt        # clockwise from above lifts the rod out of the yoke: longer
    knob = -longer_az         # clockwise from the knob draws the cheek to the rod end: shorter
    shafts = {"altitude": -wheel, "azimuth": -knob}  # gears turn the other way; the belt does not, but its shaft end looks the other way
    if set(shafts.values()) != {1}: sys.exit("ERROR: geometry_light.h says clockwise on both shaft ends, the model says %r" % shafts)
    print("rods, stops and table of the gap agree; for + both motors turn clockwise on their shaft ends")
    return alt, az, p.strut(48)[1], abs(p.Y_AZ)


alt, az, arm_alt, arm_az = small() if light else large()
print("largest difference with the 3D model: altitude %.5f mm, azimuth %.5f mm of screw" % (alt, az))
print("in angle: altitude %.4f arcmin, azimuth %.4f arcmin" % (alt * 60 * 180 / math.pi / arm_alt, az * 60 * 180 / math.pi / arm_az))
if not (alt < 0.002 and az < 0.002): sys.exit("ERROR: the firmware does not follow the model")
