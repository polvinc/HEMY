#!/usr/bin/env python3
"""The formulas of the firmware against the 3D model of the base, without a board.

  python3 check_geometry.py          the large base:  src/hemy/geometry.h        and upgrades/polar-base/cad
  python3 check_geometry.py light    the light base:  src/hemy/geometry_light.h  and upgrades/polar-base-light/cad
"""
import math, os, re, sys
sys.dont_write_bytecode = True

# LIGHT BASE, the only two switches.
FROM_CAD = True   # True: the numbers come from upgrades/polar-base-light/cad/params.py. False: only from the class Design below
TABLE = True      # True: also compare the table of the gap in upgrades/polar-base-light/use.md
here = os.path.dirname(os.path.abspath(__file__))
light = sys.argv[1:] == ["light"]
cad = os.path.join(here, "../../../polar-base-light/cad" if light else "../../cad")
if not light or FROM_CAD:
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


class Design:
    """The Polar Base Light, written here by hand from its design of 26 December 2026: mm and degrees. X east, Y north, Z up, from the centre
    of the azimuth on the top of the tripod."""
    pivot = (27.0, 47.0)          # Y, Z of the altitude pivot
    yoke = (-55.0, 38.0)          # Y, Z of the axis of the yoke
    bar = 83.0                    # from the pivot to the axis of the bar, along the normal of the tilt plate
    pitch_alt, pitch_az = 1.0, 1.25
    teeth_alt, teeth_az, teeth_motor = 60, 48, 16
    hole = (-(45.5 + 35.5) / 2, -43.35)   # X, Y of the azimuth screw in the middle of the west cheek, azimuth 0
    nut = (0.0, -43.5)                    # X, Y of the axis on which its nut swivels, on the tripod plate
    rods = [(91.0, 46.4, 60.5, 0.0), (104.0, 36.1, 50.9, 13.4), (111.0, 30.5, 47.8, 17.5)]   # name, from, to, sleeve
    rod_top = 9.0
    bar_half, nut_under, stop_nut = 6.0, 5.0, 6.5   # half of the bar, nut M6 under it, nut and tip at the low end of the rod
    yoke_floor, yoke_top = -7.5, 39.0     # under side and top of the yoke, from its axis
    hold = [(0.0, 31.0), (-26.0, -3.0), (26.0, -3.0)]   # screws that stop the azimuth, in slots of the azimuth plate
    slot, slot_for, screw = 7.6, 6.0, 6.0  # width of the slots, azimuth for which they were drawn, diameter of the screws

    @classmethod
    def rod_length(c, lat):
        """yoke axis to bar axis. The bar is on the normal of the tilt plate; the normal points north, lat degrees back from the vertical"""
        a = math.radians(lat)
        return math.dist(c.yoke, (c.pivot[0] - c.bar * math.sin(a), c.pivot[1] + c.bar * math.cos(a)))

    @classmethod
    def screw_length(c, az):
        """hole of the cheek to the nut. az + = the base turns clockwise seen from above, toward the east"""
        a, (x, y) = math.radians(az), c.hole
        return math.dist(c.nut, (x * math.cos(a) + y * math.sin(a), y * math.cos(a) - x * math.sin(a)))


def compare_with_cad(d):
    """params.py must say the same as the class Design: a new shape of the base must be looked at here, too"""
    for what, a, b in (("pivot", d.pivot, (p.Y_P, p.Z_P)), ("yoke", d.yoke, (p.Y_B, p.Z_B)), ("hole of the cheek", d.hole, (-(p.X_OUT + p.X_CHEEK) / 2, p.Y_AZ)), ("nut", d.nut, (p.X_PIN, p.Y_NUT)),
                       ("bar and pitches", (d.bar, d.pitch_alt, d.pitch_az), (p.N_A, p.PITCH, p.PITCH_AZ)), ("teeth", (d.teeth_alt, d.teeth_az), (p.WHEEL_ALT["z"], p.WHEEL_AZ["z"])),
                       ("yoke and bar", (d.bar_half, d.nut_under, d.stop_nut, d.yoke_floor, d.yoke_top, d.rod_top), (p.BAR["w"], p.H6, p.STOP_LOW, p.YK["floor"][0], p.YK_TOP, p.ROD_TOP)),
                       ("slots", (d.slot, d.slot_for), (p.W_SLOT, p.AZ))) + tuple(("rod", x, y) for x, y in zip(d.rods, sorted((*p.RODS, p.ROD_MOTOR)))) + tuple(("hold-down screw", x, y) for x, y in zip(d.hold, p.HOLD)):
        for x, y in zip(a, b): same("params.py: " + what, x, y)
    if (len(p.RODS) + 1, len(p.HOLD)) != (len(d.rods), len(d.hold)): sys.exit("ERROR: another number of rods or of hold-down screws in params.py")
    away = max(abs(d.rod_length(x) - p.strut(x)[0]) for x in range(18, 67)) + max(abs(d.screw_length(x) - p.az_screw(x)[2]) for x in range(-7, 8))
    if away > 1e-9: sys.exit("ERROR: params.py and check_geometry.py do not move the base in the same way")


def small():
    d = Design
    if FROM_CAD: compare_with_cad(d)

    def thread(axis):
        K0, K1, off = (const("k%s%s" % (axis, n)) for n in ("K0", "K1", "OffsetDeg"))
        return lambda deg: math.sqrt(K0 - K1 * math.sin(math.radians(deg + off)))
    length, travel = thread("Alt"), thread("Az")
    alt = max(abs(length(q / 10) - d.rod_length(q / 10)) for q in range(180, 671))
    az = max(abs(travel(q / 10) - d.screw_length(q / 10)) for q in range(-70, 71))
    same("kAltRawPerTurn", const("kAltRawPerTurn"), 3200 * d.teeth_alt / d.teeth_motor)
    same("kAzRawPerTurn", const("kAzRawPerTurn"), 3200 * d.teeth_az / d.teeth_motor)
    same("kAltPitchMm", const("kAltPitchMm"), d.pitch_alt)
    same("kAzPitchMm", const("kAzPitchMm"), d.pitch_az)

    # Rods, metal stops, soft limits
    rods = [tuple(float(v) for v in r) for r in re.findall(r"\{(\d+), ([0-9.]+), ([0-9.]+), ([0-9.]+), (?:true|false)\}", src)]
    if rods != [(n, sleeve, lo, hi) for n, lo, hi, sleeve in d.rods]: sys.exit("ERROR: the rods are %r in the firmware, %r in the model" % (rods, d.rods))
    same("kRodTopMm", const("kRodTopMm"), d.rod_top)
    same("kLowStopMm", const("kLowStopMm"), d.bar_half + d.stop_nut - d.yoke_floor)
    same("kGapZeroMm", const("kGapZeroMm"), d.bar_half + d.nut_under + d.yoke_top)
    for n, lo, hi, sleeve in d.rods:              # mm before the nut on the tip and before the sleeve touch the yoke
        room = n - const("kLowStopMm") - d.rod_length(lo), d.rod_length(hi) - const("kGapZeroMm") - sleeve
        print("rod %g, %g to %g deg: %.2f and %.2f mm before the metal" % (n, lo, hi, *room))
        if min(room) < const("kStopRoomMm"): sys.exit("ERROR: less than kStopRoomMm before a metal stop")
    slot = lambda x, y: d.slot - 1.0 + 2 * math.hypot(x, y) * math.sin(math.radians(d.slot_for))
    stop = min(math.degrees(math.asin((slot(x, y) - d.screw) / 2 / math.hypot(x, y))) for x, y in d.hold)
    if not const("kAzLimitDeg") + 0.5 <= stop or not const("kAzStopDeg") <= stop <= const("kAzStopDeg") + 0.1: sys.exit("ERROR: the azimuth stops at %.2f degrees in the model" % stop)

    if TABLE:                                     # the table of the gap in use.md
        use = open(os.path.join(cad, "../use.md")).read()
        row = lambda name: [float(v) for v in re.findall(r"[0-9.]+", re.search(r"^ *\| *%s *\|(.*)$" % name, use, re.M).group(1))]
        lats, gaps = row("Latitude"), row("Gap, mm")
        if len(lats) != len(gaps) or len(lats) < 10: sys.exit("ERROR: the table of the gap in use.md was not understood")
        for lat, gap in zip(lats, gaps): same("the gap at %g degrees" % lat, length(lat) - const("kGapZeroMm"), gap, 0.051)
    else: print("NOT compared: the table of the gap in use.md (TABLE = False)")

    # Which way the motors turn for "+": right-hand threads, belts that keep the direction. +1 = clockwise.
    longer_alt = 1 if d.rod_length(49) > d.rod_length(48) else -1  # does the length grow for "+"?
    longer_az = 1 if d.screw_length(1) > d.screw_length(0) else -1
    nut = longer_alt          # seen from above: a nut that turns clockwise goes down the still rod. The yoke holds it, so the rod goes up: longer
    screw = -longer_az        # seen from the west, on the wheel: a screw that turns clockwise goes into its nut and draws the cheek there: shorter
    shafts = {"altitude": nut, "azimuth": -screw}  # the altitude shaft points up: seen from above is seen on its end. The azimuth shaft points east, away from the west
    reversed_ = {a: -1 if re.search(r"\b%s = true" % n, src) else 1 for a, n in (("azimuth", "kReversedX"), ("altitude", "kReversedY"))}
    if shafts != reversed_: sys.exit("ERROR: for + the model turns the shafts %r, the firmware %r" % (shafts, reversed_))
    print("numbers from %s; rods and stops agree; for +, seen on the shaft end: azimuth motor clockwise, altitude motor anticlockwise" % ("params.py, equal to those of this file" if FROM_CAD else "this file only"))
    arm = lambda f, x: abs(f(x + 0.01) - f(x - 0.01)) / math.radians(0.02)
    return alt, az, arm(d.rod_length, 48), arm(d.screw_length, 0)


alt, az, arm_alt, arm_az = small() if light else large()
print("largest difference with the 3D model: altitude %.5f mm, azimuth %.5f mm of screw" % (alt, az))
print("in angle: altitude %.4f arcmin, azimuth %.4f arcmin" % (alt * 60 * 180 / math.pi / arm_alt, az * 60 * 180 / math.pi / arm_az))
if not (alt < 0.002 and az < 0.002): sys.exit("ERROR: the firmware does not follow the model")
