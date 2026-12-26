#!/usr/bin/env python3
"""HEMY Polar Base Light: every dimension and the kinematics.

DESIGNED AND CALCULATED ONLY, NEVER BUILT OR TESTED. This base carries a telescope above people and equipment:
a qualified person must check the design before anybody makes or uses it.

    python3 params.py      # tables and self-checks, standard library only

FRAME (fixed)    X east, Y toward the pole, Z up. Origin on the tripod plane, on the azimuth axis. mm, degrees.
FRAME T (tilts)  origin on the altitude pivot axis P. x = X. u along the RA axis (up), n across it, up and away from the pole.
                 world: Y = Y_P + u cos(lat) - n sin(lat) ;  Z = Z_P + u sin(lat) + n cos(lat)
FRAME S (strut)  origin on the axis B of the yoke. x = X. w along the altitude screw, up. v across it, north side.
                 world: Y = Y_B + v cos(a) + w sin(a) ;  Z = Z_B - v sin(a) + w cos(a) ;  a = lean of the screw

Altitude drive: the threaded rod M6 hangs on the tilt plate and does not turn. A hand wheel holds two ordinary M6 nuts, nut 1 in its
hexagon pocket, nut 2 by a printed clip. The wheel sits in the window of the yoke: needle bearing on the floor, disc springs under
the ceiling. The springs push nut 2, nut 2 pushes the screw, the screw pushes nut 1 on the bearing: one set of springs takes out the
play of the thread and of the bearing. A self-locking nut on top of the bar B06 keeps the rod in the bar.
Azimuth drive: a hexagon screw M6 turns with the knob outside the west cheek. It is held on the cheek by its head on one side and by a
lock nut on disc springs on the other side, and it screws into a standard rod end (female, M6) that swivels on the tripod plate.

Rules of the parts: made for the low-price offer of JLCCNC (read on 25 December 2026): 6061, general tolerance ISO 2768-m, NO tight
fit; at most 100 x 90 x 55 mm with side holes, 200 x 200 x 15 mm without; coarse metric threads only, never in a part thicker than
14 mm; pockets on one face only; inside corners R0.75 or more. So cones, springs and printed rings remove the play, never a fit.
"""
import math

# ---------------------------------------------------------------- 1. ranges
LAT = (20.0, 65.0)
AZ = 6.0            # deg each side. Metal stops at 6.5 (6.6 with a real screw of 5.9 mm): ends of the slots of B02 on the hold-down screws
TAP = {"M3": 2.5, "M4": 3.3, "M5": 4.2, "M6": 5.0, "M8": 6.8}
PITCH = 1.0         # M6, both axes

# ---------------------------------------------------------------- 2. main points
Y_P, Z_P = 27.0, 48.0        # altitude pivot
Y_B, Z_B = -55.0, 38.0       # axis of the yoke
N_A = 80.0                   # joint A: axis of the bar B06 on the tilt plate (u = 0)
S_RA = 26.0                  # RA axis, along n
T_TILT = 14.0                # tilt plate, pivot axis in its middle
U_FL = T_TILT / 2            # flange plane
# the six M5 holes of the mount flange: x, n from the RA axis
FLANGE = ((0, 20), (0, -20), (6.75, 11.69), (-6.75, 11.69), (6.75, -11.69), (-6.75, -11.69))

# ---------------------------------------------------------------- 3. heights
X_B01 = 47.5                 # half width of the tripod plate
T_B01, H_BOSS = 8.0, 6.0     # tripod plate; centre boss above it: 14 in all
T_FILM = 0.12                # PTFE-coated glass cloth (baking or heat-press sheet)
T_B02 = 10.0
Z1 = T_B01 + T_FILM          # under side of B02
Z2 = Z1 + T_B02              # its top, the cheeks stand here

# ---------------------------------------------------------------- 4. widths
T_CHEEK = 12.0
X_TILT = 35.0                # half width of the tilt plate at the pivots
GAP = 0.5
X_CHEEK = X_TILT + GAP       # inner face of the cheeks
X_OUT = X_CHEEK + T_CHEEK    # 47.5
X_B02 = X_OUT + 1.0          # half width of the azimuth plate: metal round the counterbores
TIP = 2.6                    # the point of a set screw M8 (90 deg, flat of 2 mm) goes this deep into its seat
L_CONE = 20.0                # length of the six cone-point screws
X_FOOT = X_CHEEK + T_CHEEK / 2
Y_FOOT = (-22.0, 3.0, 28.0)  # M6 x 16 low head, from below through B02 into the cheeks
R_END = 8.0                  # cheek outline round the pivot and round the yoke axis
LEG = 0.7                    # lower edge of the leg of the cheek above the under side of B02: from 4 deg of azimuth on, the leg passes over the edge of B01

# ---------------------------------------------------------------- 5. tripod side
R_TRI, A_TRI = 30.0, (30.0, 150.0, 270.0)              # 3 x M6 for the tripod
HOLD = ((0.0, 31.0), (-26.0, -3.0), (26.0, -3.0))      # 3 x M6 hold-down screws with springs
D_BOSS = 26.0
NUT38 = (14.29, 8.5, 16.5)   # 3/8"-16 hexagon nut: across flats, height, across corners
Z_NUT38 = 3.0                # metal under this nut
D_WELL, H_WELL = 14.0, 3.0   # pockets under B02 above two tripod holes: a tripod screw that is a little too long does not lift B02
D_PLAIN = 7.0                # plain hole for M6. Never 6.8: the shop reads 6.8 as a thread M8
W_SLOT = 7.6
D_BORE = 34.0                # bore of B02; printed ring P03 between boss and bore

# ---------------------------------------------------------------- 6. drives
AF6, H6, C6 = 10.0, 5.0, 11.55           # M6 nut DIN 934: flats, height, corners
AXK = (6.0, 19.0, 4.0)                   # AXK0619 + 2 AS0619: bore, outside, height
SPR = {"12.5x6.2x0.7": (12.5, 6.2, 0.7, 0.30)}
H_WASH = 1.6                             # washer M6
# altitude
N_SPR_ALT = 4                            # disc springs 12.5 x 6.2 x 0.7 in series
S_SPR_ALT = 0.125                        # each pressed by this much, 3 flats of nut 2: about 390 N
S_SPR_HOLD = 0.13                        # hold-down: the same springs, 3 nested pairs on each screw, each pressed by this: 0.4 turn
WIN = 23.4                               # window of the yoke, floor to ceiling
GEAR = dict(m=1.0, zw=46, zp=10, xw=-0.2, xp=0.4)   # teeth of the wheel P01: grip by hand, gear for the motor kit. zp: pinion of the kit
R_WHEEL = GEAR["m"] * (GEAR["zw"] / 2 + 1 + GEAR["xw"])   # 23.8
Z_WHEEL = (-4.7, 6.1)                    # wheel, from 0.3 mm above the bearing and its washer: rim down, top face
H_PACK = 4.0 + 1.6                       # bearing and washer under nut 1
D_CLIP, R_CLIP = 36.0, 14.0               # clip P04: outside, radius of its two screws M3 x 8
T_CLIP = 4.5                             # clip P04 on the wheel, holds nut 2
# yoke B05, frame S: half length x, half width v, floor, ceiling thickness, half width of the window
YK = dict(x=X_TILT - 0.3, v=10.0, floor=(-7.5, 4.5), ceil=5.0, win=25.0)
YK_TOP = YK["floor"][1] + WIN + YK["ceil"]
# under side of nut 2 when the springs are set. Above it: springs, washer 18, disc of PTFE cloth, ceiling
Z_NUT2 = WIN - H_PACK - 0.3 - H6 - N_SPR_ALT * (1.0 - S_SPR_ALT) - H_WASH - T_FILM
# bar B06 at joint A: half x, half v, half w. The threaded rod M6 is screwed through it, with a nut below and a self-locking nut on top
BAR = dict(x=13.0, v=6.5, w=5.5)
SEAT = (4.5, 7.2)                        # cone seat: plain hole, chamfer 45 deg to this diameter
N_FORK = 60.0                            # bottom of the fork of the tilt plate
X_EAR = 26.0                             # outside of the ears of the tilt plate
# azimuth, screw parallel to X
ROD = dict(B=9.0, D=20.0, C=6.75, h=30.0, l=12.0, w=11.0, d=10.0)
# rod end SI 6 T/K or GIKR 6-PB (series K, never SI 6 E or GIR 6), female M6: ball width, head, head width, centre to end, thread,
# flats, neck
Y_AZ, Z_AZ = -40.0, T_B01 + 2 * H_WASH + 4.5   # two washers under the ball
REST = dict(d=12.7, D=16.0, h=round(2 * H_WASH + 0.9, 2))   # printed ring P15 round the two washers: it stops the rod end from rolling round the azimuth
# screw. Height: the two washers as measured + 0.9 mm
X_PIN = 11.2                             # hexagon screw M6 x 20 in the tripod plate, through the ball of the rod end
Z_KNOB, T_KNOB, H_NECK = 48, 16.0, 2.2   # knob outside the west cheek: 48 belt teeth GT2, grip by hand and pulley for the motor kit
R_KNOB = Z_KNOB / math.pi - 0.254        # 15.02
N_SPR_AZ = 2                             # each pressed by S_SPR_AZ: 2 flats of the lock nut
S_SPR_AZ = 0.167
X_YHOLE, W_YHOLE, D_YHOLE = 22.5, -1.5, 4.5   # two plain holes through the floor of the yoke, along v: bracket of the altitude motor
L_AZ = 40.0                              # hexagon screw M6 x 40, full thread


# ================================================================ kinematics
def az_screw(az):
    """Azimuth screw and rod end always have the same axis: from the middle of the hole in the west cheek to the ball of the rod end.
    Gives the middle of the hole (world x, y), the length to the ball, the angle of the axis from X in the world, and its lean in the
    cheek (deg). The cheek has no joint, so the screw leans in its 7 mm hole when the base turns"""
    a, h = math.radians(-az), -(X_OUT + X_CHEEK) / 2
    x, y = h * math.cos(a) - Y_AZ * math.sin(a), h * math.sin(a) + Y_AZ * math.cos(a)
    ang = math.degrees(math.atan2(Y_AZ - y, X_PIN - x))
    return x, y, math.hypot(X_PIN - x, Y_AZ - y), ang, ang + az


def tilt(lat, n, u):
    p = math.radians(lat)
    return Y_P + u * math.cos(p) - n * math.sin(p), Z_P + u * math.sin(p) + n * math.cos(p)


def strut(lat):
    """length B-A, arm about the pivot, lean of the screw (deg, + = top toward the pole), angle to the plate normal"""
    ay, az = tilt(lat, N_A, 0.0)
    dy, dz = ay - Y_B, az - Z_B
    L = math.hypot(dy, dz)
    arm = abs(dy * (Z_P - Z_B) - dz * (Y_P - Y_B)) / L
    p = math.radians(lat)
    skew = math.degrees(math.acos((dy * math.cos(p) + dz * math.sin(p)) / L))
    return L, arm, math.degrees(math.atan2(dy, dz)), skew


def slot_length(x, y):
    """slot of B02 at the hold-down screw (x, y): the screw stops the plate at AZ + about 0.5 deg"""
    return W_SLOT - 1.0 + 2 * math.hypot(x, y) * math.sin(math.radians(AZ))


# threaded rod: length below the top face of the bar B06, from latitude, to latitude, length of the stop sleeve P05 or P06. This length is the
# name of the rod; the rod is sawn ROD_TOP longer: 95, 113 and 131 mm. Without the sleeve, the tip of the two longer rods
# would reach the tripod before the nut under the bar reaches the yoke. 19.5 also stops the plate at 51.5 deg, before the altitude motor of
# the motor kit can come near the telescope
RODS = ((86.0, 50.0, 65.5, 0.0), (104.0, 36.0, 50.0, 19.5), (122.0, 19.9, 36.0, 35.0))
ROD_TOP = 9.0       # the rod above the bar: one washer M6 and one self-locking nut, tight against the bar. 1 to 1.5 mm of rod shows above the nut
H_LOCK = 6.0        # self-locking nut M6 DIN 985


def rod_length(lat):
    return next(l for l, a, b, c in RODS if a - 0.01 <= lat <= b + 0.01)


def sleeve_length(lat):
    return next(c for l, a, b, c in RODS if a - 0.01 <= lat <= b + 0.01)


def strut_point(lat, v, w):
    a = math.radians(strut(lat)[2])
    return Y_B + v * math.cos(a) + w * math.sin(a), Z_B - v * math.sin(a) + w * math.cos(a)


def flange_centre(lat):
    return tilt(lat, S_RA, U_FL)


def spring_force(name, s, E=206000.0, nu=0.3):
    """N, one disc spring pressed by s mm (DIN 2092)"""
    De, Di, t, h0 = SPR[name]
    d = De / Di
    k1 = 1 / math.pi * ((d - 1) / d) ** 2 / ((d + 1) / (d - 1) - 2 / math.log(d))
    return 4 * E / (1 - nu * nu) * t**4 / (k1 * De * De) * (s / t) * ((h0 / t - s / t) * (h0 / t - s / (2 * t)) + 1)


def compress(name, force):
    lo, hi = 0.0, SPR[name][3]
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if spring_force(name, m) < force else (lo, m)
    return lo


if __name__ == "__main__":
    for lat in (20, 25, 30, 37, 40, 48, 53, 55, 60, 65):
        L, arm, lean, skew = strut(lat)
        l = rod_length(lat)
        tip = strut_point(lat, 0, L + BAR["w"] - l)
        gap = YK["floor"][0] - (L + BAR["w"] - l + 0.5 + 6)
        print(f"rod {l:g}, tip Y {tip[0]:.1f} Z {tip[1]:.1f}, free {gap:.1f} mm to the stop, {L - BAR['w'] - 5 - YK_TOP:.1f} mm to the other stop;", end=" ")
        print(f"{lat}: B-A {L:5.1f}  arm {arm:4.1f}  {math.degrees(PITCH/arm)*60:4.1f}'/turn  lean {lean:5.1f}  skew {skew:4.1f}  flange z {flange_centre(lat)[1]:.1f}")
    for nm in SPR:
        print(nm, [(round(s, 2), round(spring_force(nm, s))) for s in (0.05, 0.1, 0.15, 0.2, 0.25, 0.3)])
