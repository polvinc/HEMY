#!/usr/bin/env python3
"""HEMY Polar Base: every dimension and the kinematics.

DESIGNED AND CALCULATED ONLY, NEVER BUILT OR TESTED. This base carries a telescope above people and equipment:
a qualified person must check the design before anybody makes or uses it.

    python3 params.py      # tables and self-checks, standard library only

FRAME (fixed)    X east, Y toward the pole, Z up. Origin on the azimuth axis. The top of the tripod is at Z_HEAD, 11.86 below it. mm, degrees.
FRAME T (tilts)  origin on the altitude pivot axis P. x = -X. u along the RA axis (up), n across it, up and away from the pole.
                 world: Y = Y_P + u cos(lat) - n sin(lat) ;  Z = Z_P + u sin(lat) + n cos(lat)
FRAME S (strut)  origin on the axis B of the yoke. x = X. w along the threaded rod, up. v across it, north side.
                 world: Y = Y_B + v cos(a) + w sin(a) ;  Z = Z_B - v sin(a) + w cos(a) ;  a = lean of the rod

Altitude drive: the threaded rod M6 hangs on the tilt plate and does not turn. The hand wheel is a bought GT2 pulley of 80 teeth. Its bore is
tapped M6, so it is the nut. It turns in the window of the yoke between two needle bearings. A second, thin nut turns with the pulley: a printed
clip on the hub of the pulley holds it. Disc springs between this nut and the upper bearing take out the play of the thread and of the bearings.
Altitude pivot: two shoulder screws, tight in the tilt plate, turn in two plain bushes with PTFE. A slit in each cheek and a small screw close
the hole round the bush: no play. A shim ring on each side sets the plate between the cheeks.
Azimuth: the plate B02 lies on a bought needle thrust bearing of 70 x 95, round a raised disc of the tripod plate. Three screws with disc springs press it down.
Under the springs, three washers slide on PTFE: their friction holds the plate against the wind. A thin ball bearing on a boss of the tripod plate is the centre. Small
screws with washers hold its two rings: no glue. The azimuth axis stands 18 mm closer to the cheeks' north end than in the first drawing: a longer arm for the
azimuth screw, and the weight of the telescope nearer to the middle of the bearing.
Azimuth drive: a hexagon screw M8 turns with the hand wheel, a bought GT2 pulley of 60 teeth, outside the west cheek. The cheek holds it between
two thrust bearings, with disc springs under a lock nut. It screws into a bought barrel nut that turns in a plain bush, in a clamped hole of the
tripod plate. A thin nut on the same screw is the counter nut: two disc springs between both nuts take out most of the play of the thread. A printed
clip holds the counter nut, two set screws in it stand on the tripod plate, so that it cannot turn.

Rules of the parts: 6061, general tolerance ISO 2768-m, NO tight fit. Every seat of a bearing or a bush is FIT wider than the bought part, and a
clamp or screws hold it: no glue anywhere. Inside corners R0.75 or more. For the low-price offer of JLCCNC (read on 25 December 2026) also: at
most 100 x 90 x 55 mm with side holes, 200 x 200 x 15 mm without; coarse metric threads only, never in a part thicker than 14 mm. PL-B01 (longer than
90, thick, 3/8"-16 in the middle) and PL-B04 (16 thick) are outside this offer: ordinary price.
"""
import math

# ---------------------------------------------------------------- 1. ranges
LAT = (30.5, 60.5)
AZ = 6.0            # deg each side. Metal stops at 6.5 (6.6 with a real screw of 5.9 mm): ends of the slots of B02 on the hold-down screws
TAP = {"M3": 2.5, "M4": 3.3, "M5": 4.2, "M6": 5.0, "M8": 6.8, "3/8": 8.0}     # 3/8"-16 UNC: the screw of the tripod
PITCH, PITCH_AZ = 1.0, 1.25  # M6 altitude, M8 azimuth
FIT = 0.1                    # every seat is this much wider than the bought part in it

# ---------------------------------------------------------------- 2. main points
SHIFT = 18.0                 # the azimuth axis stands this much closer to the pole than in the first drawing: everything on the cheeks is this much further south
Y_P, Z_P = 27.0 - SHIFT, 47.0        # altitude pivot
Y_B, Z_B = -55.0 - SHIFT, 38.0       # axis of the yoke
N_A = 83.0                   # joint A: axis of the bar B06 on the tilt plate (u = 0)
S_RA = 29.0                  # RA axis, along n
T_TILT, U_LOW = 16.0, 7.0    # tilt plate: thickness, and how far its lower face is below the pivot axis
U_FL = T_TILT - U_LOW        # flange plane
# the six M5 holes of the mount flange: x, n from the RA axis. Then two screws M6 near the rim, only for the flange PW-01 of the Power kit
FLANGE = ((0, 20), (0, -20), (6.75, 11.69), (-6.75, 11.69), (6.75, -11.69), (-6.75, -11.69))
RIM = ((-26.87, 0.0), (19.5, -13.0))
L_FLANGE, H_WASH5 = 25.0, 2.0    # these eight screws are 25 long, with two thin washers under each head: 2 x 1.0 for M5, 2 x H_WASH for M6

# ---------------------------------------------------------------- 3. heights
RING = (70.0, 95.0, 6.0)     # needle thrust bearing AXK7095 with its two washers AS7095, 1 thick: bore, outside, height
T_B02 = 8.0
T_FILM = 0.14                # glass cloth coated with PTFE, cut with scissors: three discs under the hold-down washers. Thickness (0.13 to 0.14)
Z_RING = 4.14                # face of B01 under the needle bearing
Z_DISC = 9.74                # top of the disc in its middle, and of the tongue: 0.4 below B02
D_DISC = RING[0] - 2 * FIT   # this disc centres the needle bearing
Z_TONGUE = 0.14              # under side of the tongue: 9.6 of metal round the azimuth nut
Z_HEAD = -11.86              # under side of B01 = top of the tripod: nothing of the base, motors included, hangs below it
Z1 = Z_RING + RING[2]        # under side of B02
Z2 = Z1 + T_B02              # its top, the cheeks stand here

# ---------------------------------------------------------------- 4. widths
T_CHEEK = 10.0
X_TILT = 34.5                # half width of the tilt plate at the pivots
GAP = 1.0                    # one shim ring 10 x 16 x 1 on each side
X_CHEEK = X_TILT + GAP       # inner face of the cheeks
X_OUT = X_CHEEK + T_CHEEK    # 45.5
X_PLATE = 48.5               # half width of the two plates: the needle bearing, 47.5, and metal round the counterbores of B02
X_FOOT = X_CHEEK + T_CHEEK / 2
Y_FOOT = tuple(y - SHIFT for y in (-26.0, 3.0, 18.0))  # M6 x 12 low head, from below through B02 into the cheeks. The last one stays clear of the slit of the pivot
H_FOOT, F_FOOT, L_FOOT = 13.2, 10.2, 12.0   # depth of these holes, full thread at least (a tap with a lead of 3 threads), length of the screws
C_FOOT = 4.6                 # counterbore of B02 for their heads
TIP = 2.6                    # the point of a set screw M8 (90 deg, flat of 2 mm) goes this deep into its seat
L_CONE, L_CONE_W = 20.0, 20.0   # the four cone point screws M8: length, and length of the one of the yoke on the west side
SEAT = (4.5, 7.2)            # their seat: plain hole, chamfer 45 deg to this diameter
SEAT_M = 5.0                 # its depth
R_P, R_B = 8.5, 8.0          # outline of the cheek round the pivot and round the yoke axis. With 10 at the pivot, the flange PW-01 would touch it
R_LEG = 2.0                  # inside corner between the leg of the cheek and its foot: 1.3 mm clear of the edge of B02

# ---------------------------------------------------------------- 5. tripod side
R_TRI, A_TRI = 30.0, (30.0, 150.0, 270.0)              # 3 x M6 for the tripod, in PL-B01
HOLD = ((0.0, 30.0), (-26.0, -3.0), (26.0, -3.0))      # 3 x M6 hold-down screws with springs: inside the needle bearing
L_TAP6, L_TAP38 = 12.0, 15.0                           # length of the threads in B01: M6, from its disc or from below; 3/8", from below
D_TOP38 = 11.0                                         # above its thread, the hole of the tripod screw is this wide
R_PLATE = 5.0                                          # outside corners
CUT = 68.5                                             # corners cut at 45 deg: X + Y on this line. 48.4 from the axis: just outside the needle bearing
Y_N, Y_S = 48.5, -48.5                                 # north edge of B01 and B02. South edge of B02 between its two ears
X_TONGUE, Y_TONGUE = 18.0, -52.8 - SHIFT               # tongue of B01 for the azimuth nut
Y_EAR, X_EAR2 = -32.8 - SHIFT, 34.0                    # south end of B02 under the legs of the cheeks, clear of the needle bearing of the azimuth screw. Inner side of these two ears
R_EAR = 3.0                                            # corners at their inner side
# centre: a boss of B01, with the thread 3/8"-16 for the screw of the tripod below it. The ball bearing sits on its ledge
BOSS = dict(d=24.9, top=16.34, ledge=27.4, r=9.9)  # outside, top, outside of the ledge, circle of the three M3 on its top that hold the inner ring
BALL, Z_BALL = (25.0, 32.0, 4.0), Z1 + 2.5         # ball bearing 6705-2RS: bore, outside, height; it stands on this level
LIP = 29.6                   # opening of B02 above the bearing: its outer ring lies against this edge
CLAMP_B = dict(r=18.2, a=(90.0, 210.0, 330.0), d=7.6, more=0.1)   # three M3 from below hold its outer ring: circle, angles, pocket for the washer
D_PLAIN = 7.0                # plain hole for M6. Never 6.8: the shop reads 6.8 as a thread M8
W_SLOT = 7.6
H_WASH = 1.2                             # washers M6, narrow (12) and large (18), as French shops sell them: NF E 25-513. DIN 125 and DIN 9021 are 1.6
# north-east corner: the home sensor of the azimuth and its scale (sensors.py). Two threads M3 in B01 for the flag, two in B02 for the bracket of the sensor
FLAG_M3, L_FLAG_M3 = ((44.5, 27.5), (27.5, 44.5)), 10.0      # in the top of B01, hole this deep
HOME_M3 = ((34.0, 25.0), (25.0, 34.0))                       # right through B02

# ---------------------------------------------------------------- 6. drives
AF6, H6, C6 = 10.0, 5.0, 11.55           # M6 nut DIN 934: flats, height, corners
H_THIN = 3.2                             # thin nut M6 ISO 4035
AXK = (6.0, 19.0, 4.0)                   # AXK0619 + 2 AS0619: bore, outside, height
AXK8 = (8.0, 21.0, 4.0)                  # AXK0821 + 2 AS0821: the azimuth wheel stays clear of the nut of the yoke screw
F816 = (8.0, 16.0, 5.0)                  # ball thrust bearing F8-16M
SPR = {"12.5x6.2x0.7": (12.5, 6.2, 0.7, 0.30), "16x8.2x0.9": (16.0, 8.2, 0.9, 0.35)}     # disc springs: outside, bore, thickness, free cone height
N_SPR_HOLD, N_NEST, FLATS_HOLD = 6, 2, 5 # hold-down: disc springs 12.5 on each screw, six pairs in series, in a pair one lies in the other; the screw turned by this many flats past the first touch
S_SPR_HOLD = FLATS_HOLD / 6 / N_SPR_HOLD # one flat is a sixth of a turn, the thread M6 has 1 mm: about 850 N
L_HOLD, N_WASH_HOLD = 30.0, 1            # length of these screws M6; one washer M6 between the springs and the head: the bore of a spring, 6.2, would sit on the round corner under it
# bought GT2 pulleys: teeth, outside, flange, height of the toothed part, tooth face, bore, hub: outside, height. Flanges and hubs are assumed
WHEEL_ALT = dict(z=80, od=50.45, flange=55.0, h=10.0, slot=7.0, bore=5.0, hub=20.0, hh=7.0)
WHEEL_AZ = dict(z=60, od=37.72, flange=44.0, h=10.0, slot=7.0, bore=8.0, hub=20.0, hh=7.0)
# altitude
N_SPR_ALT, FLATS_ALT = 3, 3              # disc springs 12.5 in series; the thin nut turned by this many flats past the first touch: about 500 N
S_SPR_ALT = FLATS_ALT / 6 * PITCH / N_SPR_ALT
YK = dict(x=X_CHEEK - 0.8, v=9.0, floor=(-7.5, 2.0), ceil=5.0, win=29.5, r=5.0, c=2.0)   # yoke B05, frame S: half length x, half width v, floor, ceiling
# thickness, half width of the window, its corners, chamfer 45 deg on the four outer edges
D_FLOOR = 6.6                            # hole of the rod in the floor of the yoke
WIN = 32.0                               # window of the yoke, floor to ceiling
YK_TOP = YK["floor"][1] + WIN + YK["ceil"]
H_CLIP = 4.2                             # clip P04: so far above the hub of the pulley
# the clip is also the crown that a finger turns: outside, from and to above the toothed part of the pulley, grips round it: number, diameter, circle
CROWN_ALT = dict(d=44.0, z=(7.7, 13.5), n=14, grip=6.0, r=22.6)
W_PUL = YK["floor"][1] + AXK[2]          # under side of the pulley
W_BELT = W_PUL + WHEEL_ALT["h"] / 2
W_CEIL = YK["floor"][1] + WIN
W_HUB = W_PUL + WHEEL_ALT["h"] + WHEEL_ALT["hh"]
W_THIN = W_CEIL - AXK[2] - N_SPR_ALT * (1.0 - S_SPR_ALT) - H_THIN       # under side of the thin nut when the springs are set
DX_ALT = 18.6                            # the altitude motor stands this much east of the rod: it leaves the room on its west side to the azimuth motor
YOKE_M5 = dict(x=(DX_ALT - 10, DX_ALT + 10), w=-2.9, l=6.5)   # two threads M5 in the south face, made at home with the motor bracket as a template. 6.5 at full diameter and not deeper: rod and cone seat behind them
# bar B06 at joint A: half x, half v, half w. The threaded rod M6 is screwed through it, with a nut below and a self-locking nut on top
BAR = dict(x=13.0, v=6.0, w=6.0)
BAR_M3 = dict(x=5.3, l=4.5, thread=3.3)  # two blind threads M3 in its south face, for the scale. Never through: the end holes would open into them. 1.3 mm of metal is left on each side
# latitude scale P21, frame of the bar B06 (x, v, w = 0 in its middle). A flat part, two screws M3 x 6 hold it on the south face of the bar, in front of the yoke: two tongues, read
# at the top edge of the yoke. Nothing of it stands above the bar, where the mount turns. half: half width of the plate; under: plastic under the heads;
# arm: w from, to; tongues: x from, to, back, thickness, thickness at the inner edge, width of this slope, length from the middle of the bar: west, east
SCALE = dict(half=12.9, under=3.0, head=6.4, arm=(-10.8, -6.2), x=(27.4, 34.6), back=-9.5, t=1.8, edge=0.8, slope=2.8, l=(-52.5, -47.4))
N_FORK, X_FORK = 63.0, 13.8              # bottom of the fork of the tilt plate, half width of its slot
X_EAR = 26.0                             # outside of the ears of the tilt plate
# altitude pivot. Shoulder screw ISO 7379, class 12.9: shoulder, its length, head, its height, thread M8 long; bush SF-1 10 x 12 x 10: outside
PIV = dict(d=10.0, l=12.0, dk=16.0, k=7.0, b=13.0, bush=12.0)
H_PIV = 17.0                             # threads M8 for them in the tilt plate: this deep
X_BUSH = X_CHEEK + T_CHEEK / 2           # middle of the bush in the cheek
# the cheek clamps the bush: a straight slit below the hole, width; height of the clamp screw M4; under side of the finger. Nothing below the finger,
# so the slit is short and open. A slit with a closed end would not clamp
SLIT = dict(w=3.0, zm=37.9, low=33.0)
N_EDGE = -8.5                            # end of the tilt plate behind the pivot
# azimuth, screw parallel to X
Y_AZ, Z_AZ = -43.35 - SHIFT, 20.3        # hole of the cheek
X_PIN, Y_NUT = 2.5, -43.65 - SHIFT       # axis of the barrel nut in the tripod plate. A little to the east: with the longer arm the screw leans less at both ends of the travel
D_BN = 14.0                              # bush SF-1 12 x 14 x 10 round the barrel nut, in the clamped hole
D_NUT, H_NUT = 12.0, (0.3, 26.5)         # barrel nut M8, 12 x 40, sawn to 26.2: from, to
X_CL, Y_CL, Z_CL = 13.0, -43.5 - SHIFT, 4.94      # clamp screw M4 x 16, along Y in the tongue; slit of W_CL at this Y
W_CL = 2.0
NOTCH = (9.0, -48.8 - SHIFT, 2.0)                # corner of the tongue cut away for the head of this screw: from X, up to Y, inside radius. Without it, the
# stop nut of the rod touches the head near 60 deg of latitude, with the base turned to the end
N_SPR_AZ, S_SPR_AZ = 2, 0.167            # disc springs 16 in series, each pressed by this: 1.6 flats of the lock nut
L_AZ, K8 = 90.0, 5.3                     # hexagon screw M8 x 90, full thread; height of its head
# counter nut, on the west side of the barrel nut. x along the screw from the axis of the barrel nut, z from the axis of the screw.
# flat: filed on the barrel nut, distance to its axis, and down to this z; n disc springs 16 NESTED, all the same way, small edge on the flat; wash: washer
# M8 of 16, NF E 25-513 series Z; nut: thin nut M8. pre: N, the nut turned by hand until it just presses, 60 to 150. The springs are stiff on purpose: the friction of the plate
# is larger than their force, so they give way by the difference when the wheel turns back. More force would stall the motor
CNT = dict(flat=5.5, low=-9.6, n=2, wash=1.5, nut=4.0, pre=100.0)
# clip P22 round this nut: outside, pocket with 12 corners, wall behind the nut, bore; the two ears outside the circle of the lock nut: half width, from, to;
# set screws M3 x 5 in them: behind the nut by, to each side of the screw, length. grip: a third one, from the north, above PL-B02, blocks the nut in the clip: on the south side
# the stop nut of the rod 91 would touch it near 52 deg. Degrees above the horizontal (halfway between two flats of the nut, in both ways it can lie in the 12 corners), in front of the back of the nut by, boss from
# the axis to, width of the boss. Without it the nut could turn by 2 to 4 degrees in its pocket: 100 to 200 N more on the springs one way than the other
CLIP22 = dict(d=17.6, af=13.2, lip=1.4, bore=9.2, free=8.0, ear=9.0, z=(-8.2, -4.6), back=1.95, y=6.7, l=5.0, grip=(15.0, 1.25, 11.4, 6.0))
# crown P20 on the head of this screw, with the motors: a finger turns it. rim: height of its straight part, then a slope of 45 deg, as the hood above it
CROWN_AZ = dict(d=44.0, t=6.0, rim=1.4, off=0.2, af=13.3, n=12, grip=7.0, r=21.6)
# three threads M4 in each cheek (Y, Z). On the west one they hold the plate PL-B07 of the azimuth motor (motors.py), on the east one
# the third one holds the hood (hood.py), the two others the electronics box (electronics_box.py)
CHEEK_M4 = tuple((y - SHIFT, z) for y, z in ((-10.4368, 46.5695), (-32.5479, 43.2389), (-16.6171, 27.5484)))
HOOD_M3 = ((-62.5 - SHIFT, 50.5), (-45.0 - SHIFT, 50.5))        # two threads M3 in PL-B07 (Y, Z), for the hood (hood.py). At least 3.7 of metal round them


# ================================================================ kinematics
def az_screw(az):
    """Azimuth screw: from the middle of the hole in the west cheek to the axis of the barrel nut, which turns with it.
    Gives the middle of the hole (world x, y), the length to the axis of the nut, the angle of the screw from X in the world, and its lean
    in the cheek (deg). The cheek has no joint, so the screw leans in its hole when the base turns"""
    a, h = math.radians(-az), -(X_OUT + X_CHEEK) / 2
    x, y = h * math.cos(a) - Y_AZ * math.sin(a), h * math.sin(a) + Y_AZ * math.cos(a)
    ang = math.degrees(math.atan2(Y_NUT - y, X_PIN - x))
    return x, y, math.hypot(X_PIN - x, Y_NUT - y), ang, ang + az


def tilt(lat, n, u):
    p = math.radians(lat)
    return Y_P + u * math.cos(p) - n * math.sin(p), Z_P + u * math.sin(p) + n * math.cos(p)


def strut(lat):
    """length B-A, arm about the pivot, lean of the rod (deg, + = top toward the pole), angle to the plate normal"""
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


# threaded rod: length below the top face of the bar B06, from latitude, to latitude, height of the stop: nuts and washers under the nut of the bar. This length is the
# name of the rod; the rod is ROD_TOP longer: 113, 100 and 120 mm. The first one serves all of France without a change. Without these
# nuts, the tips of the two longer rods would reach the tripod before the nut under the bar reaches the yoke
RODS = ((104.0, 36.1, 52.5, 11.2), (91.0, 46.4, 60.5, 0.0), (111.0, 30.5, 47.8, 17.4))
STOP_NUTS = {104.0: (2, 1), 91.0: (0, 0), 111.0: (3, 2)}      # what makes this height: nuts M6 PL-H10 locked under the nut of the bar, washers PL-H11 between them
ROD_TOP = 9.0       # the rod above the bar: one washer M6 and one self-locking nut, tight against the bar. 1 to 1.5 mm of rod shows above the nut
H_LOCK = 6.0        # self-locking nut M6 DIN 985
STOP_LOW = 6.5      # height of the stop nut on the tip of the rod, with the 0.5 mm of rod below it


def rod_length(lat):
    """the rod for this latitude. Where two will do, the one that comes first in the list"""
    return next(l for l, a, b, c in RODS if a - 0.01 <= lat <= b + 0.01)


def stop_height(rod):
    """height of the stop of this rod, nuts and washers, 0 = none"""
    return next(c for l, a, b, c in RODS if l == rod)


def stop_length(lat):
    return stop_height(rod_length(lat))


def strut_point(lat, v, w):
    a = math.radians(strut(lat)[2])
    return Y_B + v * math.cos(a) + w * math.sin(a), Z_B - v * math.sin(a) + w * math.cos(a)


def rod_stops():
    """for each rod: name, height of its stop, from, to, latitude at its low stop, at its high stop, height of its tip above the top of the tripod at the high stop"""
    out, lats, length = [], [x / 50 for x in range(500, 3750)], lambda a: strut(a)[0]
    for l, a, b, s in RODS:
        lo = next(x for x in lats if length(x) + BAR["w"] - l + STOP_LOW <= YK["floor"][0])
        hi = next(x for x in lats if length(x) - BAR["w"] - H6 - s <= YK_TOP)
        tip = strut_point(hi, 0, length(hi) + BAR["w"] - l)[1] - 3 * math.sin(math.radians(abs(strut(hi)[2]))) - Z_HEAD
        out.append((l, s, a, b, lo, hi, tip))
    return out


def flange_centre(lat):
    return tilt(lat, S_RA, U_FL)


def spring_force(name, s, E=206000.0, nu=0.3):
    """N, one disc spring pressed by s mm (DIN 2092)"""
    De, Di, t, h0 = SPR[name]
    d = De / Di
    k1 = 1 / math.pi * ((d - 1) / d) ** 2 / ((d + 1) / (d - 1) - 2 / math.log(d))
    return 4 * E / (1 - nu * nu) * t**4 / (k1 * De * De) * (s / t) * ((h0 / t - s / t) * (h0 / t - s / (2 * t)) + 1)


def hold_pile():
    """height of the disc springs of one hold-down screw, set"""
    t, h0 = SPR["12.5x6.2x0.7"][2:]
    return N_SPR_HOLD * (N_NEST * t + h0 - S_SPR_HOLD)


def nested_height():
    """height of the disc springs of the counter nut, one in the other, pressed by its preload"""
    t, h0 = SPR["16x8.2x0.9"][2:]
    return CNT["n"] * t + h0 - compress("16x8.2x0.9", CNT["pre"] / CNT["n"])


def counter_nut():
    """x of the counter nut, from the axis of the barrel nut: its west face, its east face"""
    x = -CNT["flat"] - nested_height() - CNT["wash"]
    return x - CNT["nut"], x


def compress(name, force):
    lo, hi = 0.0, SPR[name][3]
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if spring_force(name, m) < force else (lo, m)
    return lo


if __name__ == "__main__":
    for lat in (31, 35, 40, 43, 48, 50, 55, 60):
        L, arm, lean, skew = strut(lat)
        l = rod_length(lat)
        tip = strut_point(lat, 0, L + BAR["w"] - l)
        gap = YK["floor"][0] - (L + BAR["w"] - l + STOP_LOW)
        print(f"rod {l:g}, tip Y {tip[0]:.1f} Z {tip[1]:.1f}, free {gap:.1f} mm to the stop, {L - BAR['w'] - 5 - YK_TOP:.1f} mm to the other stop;", end=" ")
        print(f"{lat}: B-A {L:5.1f}  arm {arm:4.1f}  {math.degrees(PITCH/arm)*60:4.1f}'/turn  lean {lean:5.1f}  skew {skew:4.1f}  flange z {flange_centre(lat)[1]:.1f}")
    for l, s, a, b, lo, hi, tip in rod_stops():
        print(f"rod {l:g}, stop {s:g}: use {a:g} to {b:g} deg, stops at {lo:.1f} and {hi:.1f}, tip {tip:.1f} mm above the tripod")
    turn = lambda az: 60 * PITCH_AZ / (az_screw(az + 0.5)[2] - az_screw(az - 0.5)[2])
    print("azimuth, arcmin per turn at -6, 0, +6 deg:", *(f"{abs(turn(q)):.1f}" for q in (-6, 0, 6)), "; lean in the cheek", *(f"{az_screw(q)[4]:.2f}" for q in (-6.5, 0, 6.5)))
    for nm in SPR:
        print(nm, [(round(s, 2), round(spring_force(nm, s))) for s in (0.05, 0.1, 0.15, 0.2, 0.25, 0.3)])
