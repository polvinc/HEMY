#!/usr/bin/env python3
"""HEMY v2.4 alt/az base: every dimension, the kinematics, forces, preloads, belts and price.

DESIGNED AND CALCULATED ONLY, NEVER BUILT OR TESTED. This base carries a telescope above people and
equipment: a qualified person must check the design before anybody makes or uses it.
The base does not raise the payload of the mount (10.7 kg at 48 deg, 9.8 kg at 43 deg).

Two M6 screws (pitch 1.0) with a hand wheel straight on each. Spring brakes hold the aim. Motor kit: one closed
GT2 belt per axis, from the motor straight to the screw.

    python3 params.py          # tables and self-checks, about 1 second, standard library only
    import params as p         # used by all other files of this folder

47 of 52 self-checks pass. Five fail on purpose: they are goals that this design does not meet (see README.md).

FRAME (fixed)    X east, Y toward the pole, Z up. Origin on the tripod plane, on the azimuth axis. mm, degrees.
FRAME T (tilts)  origin on the altitude pivot axis. x = X. u = along the RA axis, up. n = across it, zenith side (south).
                 world: Y = Y_P + u cos(lat) - n sin(lat) ;  Z = Z_P + u sin(lat) + n cos(lat)
FRAME S (strut)  origin on the swing axis B of the yoke. x = X. w = along the strut, toward joint A. v = across it, north side.
                 world: Y = Y_B + v cos(a) + w sin(a) ;  Z = Z_B - v sin(a) + w cos(a) ;  a = lean of the strut

Parts:   B = machined, P = printed, H = bought (hand version), K = bought (motor kit).
Sources: [C] FEA or measured on the model, [K] calculated, [W] web page, [S] search result only,
         [H] assumption or estimate, [Q] a real JLCCNC basket of the earlier design revision 4 (December 2026).
"""

import math


# ------------ 0. drill sizes: every thread is a plain hole of this diameter in the STEP files
TAP = {"M3": 2.5, "M4": 3.3, "M5": 4.2, "M6": 5.0, "M8": 6.8, "M10": 8.5, "M12": 10.2, "3/8-16": 8.0}
# inside corners, inside corners of the deep channel of the cradle, outside edges
R_POCKET, R_CRADLE, CHAMFER = 3.0, 6.0, 0.5


# ------------ 1. ranges
LAT_MIN, LAT_MAX = 20.0, 65.0
# deg, metal stops: shoulder of the brake screw at the ends of the arc slot of the east cheek
LAT_STOP = (19.7, 65.3)
AZ_RANGE = 8.0  # deg each side, range of use
AZ_SLOT = 7.1  # deg each side, centres of the ends of the four spring-screw slots
AZ_POCKET = 8.5  # deg each side, the wider pocket under the slot (free way for the washers)
AZ_STOP = 8.29  # deg each side = AZ_SLOT + 1.0 mm / 48 mm


# ------------ 2. heights and kinematics
T_B01, T_FILM, T_B02 = 15.0, 0.5, 12.0  # tripod plate, PTFE sheet (plain, no glue), azimuth plate
Z_AZ0, Z_AZ1 = T_B01 + T_FILM, T_B01 + T_FILM + T_B02  # 15.5, 27.5
Y_P, Z_P = 14.0, Z_AZ1 + 35.0  # altitude pivot axis (62.5)
S_RA = 46.0  # RA axis south of the pivot, along n
H_FL = 22.0  # flange underside above the pivot, along u
A_N, A_U = 92.5, 8.6  # joint A (cross pin B07) in frame T
Y_B, Z_B = -80.6, Z_AZ1 + 43.9  # swing axis of the yoke (71.4)
X_S = 25.0  # plane of the strut
PITCH = 1.0  # an ordinary M6 screw has a pitch of 1.0 mm. Both axes
# azimuth screw axis, parallel to X (24.0), inside the thickness of the azimuth plate
Y_AZ, Z_AZ = -87.5, Z_AZ1 - 3.5
X_NUT = 2.0  # x of the azimuth cross nut B08 in the tripod plate


# ------------ 3. round plates (z)
R_DISC = 66.0
Y_N1, Y_N2 = 53.5, 49.0  # north flats of B01 and B02 (stay under the flange plane at 20 deg)
Y_S2 = -57.5  # south flat of B02
TONGUE = (13.0, -101.0)  # tripod plate: half width of the V-way zone round X_NUT, end y
# outline of the tongue: wider to the east; to the west up to the way of the azimuth wheel
TONGUE_PTS = ((-12.5, -101.0), (44.0, -101.0), (45.5, -47.0), (-19.5, -57.0), (-17.5, -66.0))
R_FILM = (44.0, 65.5)
R_SPRING, A_SPRING, F_SPRING = 48.0, (55.0, 125.0, 235.0, 305.0), 950.0  # four equal spring screws M6, N each
# pocket under B01: depth from below, width; width of the through slot
D_SPOCK, W_SPOCK, W_AZSLOT = 11.5, 17.0, 8.0
R_M6, A_M6 = 30.0, (30.0, 150.0, 270.0)
R_EQ, A_EQ = 43.0, (30.0, 90.0, 150.0, 270.0)
# sliding washers under B01: flanged PTFE-bronze bush 8 x 10, flange 15 x 1 (PAF08075 or PAF08055), its tube sawn and
# filed off flush with the back of the flange. It lies on a washer M8 (16 x 8.4 x 1.6). No lathe needed
RING_WASHER = (8.0, 15.0, 1.0)
RING_BACK = (8.4, 16.0, 1.6)
RING_PILE = RING_WASHER[2] + RING_BACK[2] + 1.6  # with the washer M6 under them
# the two north corners of B01 are cut to this distance from the axis, 8.29 deg off north: less stands above the
# flange plane at 20 deg and full azimuth. 2 mm of metal stay beside the spring pockets
CORNER = 56.1
POST = (20.0, 34.0, 4.0)  # centre post Ø20 h6 in a ring groove: inner and outer diameter, depth
CLIP = (28.0, 22.0)  # M5 in B02 for the 12 V cable clip


# ------------ 3b. azimuth cross nut B08 on a V-way of the tongue
# deg, slope of the two sides of the V-way (= 120 deg between them), and of the cone of B08
V_ANGLE = 30.0
# cone of B08: small and large radius, z of its large end; half width of the flat floor of the way; width of the
# through slot; north end of the way
V_NUT = dict(r_in=6.5, r_out=11.0, z_out=15.3, r_floor=6.0, slot=8.0, north=-74.5)
V_POCKET = (19.0, 8.9)  # pocket under it: width, depth from below
# B08 is a plain turned part: radius of the neck, slit width; z of the shoulder, end of the slit, pinch screw M3, top
NUT_R, NUT_SLIT, NUT_Z = 6.5, 1.5, (16.9, 18.0, 29.9, 33.0)
# its M6 hole from below ends here (6.5 deep). The tip of a normal 118 deg drill then ends 0.3 mm below the cross
# thread
NUT_AXIAL = 19.2


# ------------ 4. east-west stack
X_CRADLE = 40.0  # half width of the cradle
T_WALL = 15.0  # its two walls, x 25 .. 40
GAP = 0.3
X_CHEEK = X_CRADLE + GAP  # 40.3 inner face of the cheeks
T_CHEEK = 15.0
X_OUT = X_CHEEK + T_CHEEK  # 55.3
# y of the foot screws M6 x 16, x = +-X_FOOT. West: none under the motor seat
FEET_E, FEET_W = (-52.5, -32.0, 0.0, 33.0), (-99.2, -76.0, -62.9, -11.5, 10.0, 33.0)
# B02 goes under both cheeks to this y; x of the outer edge. East: as far as the altitude wheel allows
TONGUE_E, TONGUE_W = (55.3, -60.5), (-55.3, -107.0)
# B02 is filled between the disc and the west tongue: x, y of the corner. 2 mm to the azimuth wheel
GUSSET = (-22.0, -63.5)
R_B02 = 4.0  # its inside corners
# screw length; the hole is drilled 17 deep, thread 13 or more. 11.2 mm of the screw are in the thread
L_FOOT, D_FOOT_HOLE = 16.0, 17.0
X_FOOT = 47.8


# ------------ 5. cradle B04 (frame T)
T_PLATE = 17.0  # u 5 .. 22
N_PLATE = (-10.0, 73.5)
R_WALL = 18.5  # round the pivot
# the lower edge of the east / west wall runs from the pivot circle to this point (n, u). West: ends there, room for
# both motors
WALL_S = {1: (78.0, -2.0), -1: (56.0, 3.0)}
FLOOR = ((-10.0, 52.0, 1.0),)  # floor of the channel between the walls: n0, n1, u
FORK = (11.5, 102.5, -2.0, 69.0)  # joint A: x of the west side, end n, lowest u, n of its square root
FORK_SLOT = (19.0, 32.0, 80.0)  # slot for the altitude screw: x0, x1, start n
D_A = 14.0  # cross pin B07
GRUB_X = (15.25, 36.0)  # two M4 set screws from the top press the cross pin on the wall of its bore
M5_FL = [(0, 20), (0, -20), (6.75, 11.69), (-6.75, 11.69), (6.75, -11.69), (-6.75, -11.69)]  # (x, n - S_RA)
U_HEAD, D_HEAD = 12.5, 9.5  # seat of the M5 heads: 9.5 mm of metal stay above; width of the pockets
# centring pins D4: radius, angles from the low side (toward the pole) to the west
PIN_R, PIN_A = 34.15, (215.0, 320.0, 375.0)
PIN_DEEP = 5.7  # depth of their holes (plain, pins glued): the 4 x 8 pins stand 2.3 out
D_PIN_HOLE = 4.05  # +0.05 / 0: the pins 4 m6 are 4.004 to 4.012


# ------------ 6. pivots = friction joints
# hardened ring IR 12 x 16 x 20 (inner ring of a needle bearing), clamped on the cradle by M12
D_SHOULDER, L_SHOULDER = 16.0, 20.0
PIV_SCREW = (35.0, 18.0, 7.0)  # low head screw DIN 7984 M12 x 35: length, head diameter, head height (8 mm key)
PIV_CAP = (24.0, 2.5)  # washer DIN 125 M12 under its head: carries the inner edge of the springs
# the ring (and the shoulder of the brake screw) goes this deep into a counterbore of the cradle wall
SEAT = 1.5
D_BUSH, L_BUSH = 18.0, 10.0
R_CHEEK = 20.5  # cheek outline round the pivot
WASHER = (20.0, 36.0, 1.5)  # PTFE-bronze, inside and outside of each cheek
REC_IN, REC_OUT = (36.6, 1.2), (36.6, 5.0)  # recesses of the cheek: diameter, depth
# steel washer DIN 125 M18: carries the OUTER edge (31.5) of the two parallel springs. A printed ring P12 centres it
PIV_WASHER = (19.0, 34.0, 3.0)
PIV_SHIM = (16.0, 22.0, 1.0)  # DIN 988 shims 16 x 22 under the washer M12: 2 x 0.5, and 0.1 to correct
F_PIVOT = 3800.0  # N per side
# M4 x 16 screw that closes the bush: y, head seat above the pivot axis, width of the seat
Y_CLAMP, H_SEAT, W_SEAT = Y_P + 14.0, 7.0, 7.4
X_CLAMP, L_CLAMP = 45.9, 16.0


# ------------ 6b. arc brake, east side only: shoulder screw ISO 7379 12 x 20, M10, head 18 x 9
BR_NU = (34.2, -11.1)  # its place in the cradle (n, u)
BR_D, BR_HEAD, BR_THREAD = 12.0, (18.0, 9.0), 16.0
BR_WASHER = (12.0, 24.0, 1.5)  # PTFE-bronze, inside and outside of the cheek
BR_BOSS = 11.5  # radius of the metal of the cradle wall round it
BR_SLOT = 12.5  # width of the arc slot
BR_BAND = 26.0  # width of the arc recesses, inside REC_IN[1] deep, outside REC_OUT[1] deep
BR_LUG = 12.3  # radius of the cheek outline round the slot ends
# y0, y1, z0: above z0 the horn has the thickness of the recess floors
BR_CUT = ((-20.0, 40.0, 66.0), (-42.0, -12.0, 78.0))
# frame T at the high stop: north of n the horn ends at u, below the flange plane (22); then it rises at 45 deg to (n,
# u). So nothing stands above the plane outside R 57
HORN_CUT = (19.5, 21.5, 30.5, 32.5)
BR_SHIM = 0.5  # setting shim: in = heavy telescope, out = light telescope
BR_STACK = 1.5 + 2.5 + 0.5  # PTFE-bronze washer, steel washer M12, support shim 12 x 18 x 0.5


# ------------ 7. strut (frame S)
YOKE_X, YOKE_V, YOKE_T = 39.3, (-25.5, 16.5), 12.0  # half length, v range, thickness: a flat bar
YOKE_CUT = 10.0  # its two south corners (telescope at 65 deg)
EAR_R = 8.5  # radius of the cheek round joint B
HUB = dict(
    top=27.4,
    thr0=9.5,
    d_j=12.0,
    fl=(-14.0, -10.0),
    d_fl=26.0,
    d_seat=16.0,
    bot=-26.6,
    bore=6.6,
    # plain turned brass. M12 x 1 outside thread for the lock nut KM1; Ø10 top for the clamp collar, with two
    # crossed saw cuts (at home): four fingers
    m12=(11.5, 18.2),
    d_top=10.0,
    slit=(18.8, 1.0),
)
W_KM1 = (13.8, 17.8)  # lock nut KM1 (M12 x 1, Ø22 x 4) presses the hub springs
# clamp collar 10 x 24 x 9, screw M3: closes the slit thread on the screw
W_COLLAR, D_COLLAR, D_COLLAR_SWING = (18.3, 27.3), 24.0, 26.3
F_HUB = 1200.0  # N in the hub springs

# ------------ 7b. belts of the motor kit: GT2 (2 mm pitch), closed, 6 wide. From the motor straight to the
# screw
# teeth: bought pulley on both motors; altitude hand wheel P01; azimuth pulley P04 on the head of the screw
Z_MOT, Z_BA, Z_BZ = 20, 90, 48
BELT_ALT, BELT_AZ = 200.0, 180.0  # 100 and 90 teeth
# pitch line above the land of the pulley, back of the belt above the land, tooth, width
GT2_PLD, BELT_BACK, BELT_TOOTH, BELT_W = 0.254, 0.63, 0.75, 6.0


def r_pitch(z):
    return z / math.pi  # mm


def r_land(z):
    return z / math.pi - GT2_PLD


def belt_length(c, r1, r2):
    b = math.asin((r1 - r2) / c)
    return 2 * c * math.cos(b) + math.pi * (r1 + r2) + 2 * b * (r1 - r2)


def belt_centres(l, r1, r2):
    lo, hi = abs(r1 - r2) + 0.01, l
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if belt_length(m, r1, r2) < l else (lo, m)
    return lo


# 38.32, 55.28
C_ALT, C_AZ = (
    belt_centres(BELT_ALT, r_pitch(Z_BA), r_pitch(Z_MOT)),
    belt_centres(BELT_AZ, r_pitch(Z_BZ), r_pitch(Z_MOT)),
)


# the motor comes this much closer: then the belt slides sideways over the large pulley (it has no flange)
def slip_on(z, l):
    return belt_centres(l, r_pitch(z), r_pitch(Z_MOT)) - belt_centres(
        l, r_land(z) + BELT_TOOTH + GT2_PLD, r_pitch(Z_MOT)
    )


# bought pulley, 20 teeth, bore 5, 16 long
PUL = dict(d_fl=18.0, d_hub=18.0, fl=1.0, teeth=7.0, hub=7.0)
# outer face of the pulley from the motor face: THE setting gauge, the same on both motors (caliper)
PUL_END = 24.5
W_WHEEL = (-27.0, -10.5)  # altitude wheel P01: teeth above, finger grooves below
W_TEETH = -17.3  # border between them
# below the teeth a neck, 1.8 deep, down to this w: room for the flange of the small pulley
W_NECK = -19.2
GRIP = (20, 1.8)  # both hand wheels: number of finger grooves, depth. One groove = about 2 arcmin
L_SCREW = 100.0  # altitude screw: hexagon screw ISO 4017 M6 x 100, full thread, 8.8
# under side of its head above axis A (flat of the cross pin). The cross pin is tapped M6
W_HEAD = 5.5


# ------------ 8. azimuth screw (x positions, axis Y_AZ, Z_AZ)
# bearing faces = the two sides of the tongue of B02. The bush 6 x 8 x 10 lies in a groove, 8 wide, open to the top
X_AZEAR = (-55.3, -40.3)
D_AZBUSH = 8.0
# relief in both sides of the west cheek above the thrust bearings: radius, depth. The bearings touch B02 only
RELIEF = (8.0, 0.5)
F_AZ = 600.0  # N, preload of its two thrust bearings
AZ_WASHER = 1.6  # washers M6 on both sides of the springs and under the head
R_AZWHEEL = 20.5  # azimuth hand wheel P02
# the cover P07 ends this far east of the axis of B08: tip of the altitude screw at 65 deg
NUT_EAST = 6.5


# ------------ 8b. printed covers and latitude scale
COVER_T = 1.6  # wall of the printed covers
# latitude scale on the west cheek: radii round the pivot, thickness of the plate P10
SCALE_R, SCALE_T = (22.0, 33.0), 1.6


# deg in the (Y, Z) plane from +Y: place of a latitude on the scale and of the pointer. The middle (42.5) is straight
# below the pivot
def scale_angle(lat):
    return lat - 90 - (LAT_MIN + LAT_MAX) / 2


# ------------ 8c. brake flag P03 on the head of the arc brake screw: a red arrow and a stop arm. The arrow
# points at the pivot screw = brake closed. Both screws turn with the cradle, so this is true at
# every latitude
FLAG_R = 22.0  # length of the arrow from the axis of the brake screw
# stop arm: reach, width, angle behind the arrow (deg, opening side), x of its inner face. It hits the head of the
# pivot screw before one full turn: the arrow can never come round to "closed" while the brake is open
FLAG_ARM = (30.0, 6.0, 45.0, 62.0)
# turns of the brake screw that are enough for the fine adjustment (M10, pitch 1.5)
BRAKE_BACK = 0.75


def flag_free():
    """turns of the brake screw until the stop arm touches the head of the pivot screw: (opening, reserve when
    closing)"""
    d = math.hypot(*BR_NU)
    R, w, a, _ = FLAG_ARM
    c = R - w / 2
    q = PIV_SCREW[1] / 2 + w / 2
    t = math.degrees(math.acos((d * d + c * c - q * q) / (2 * d * c)))
    return (360 - a - t) / 360, (a - t) / 360


# ------------ 8d. tension hook P08 (tool)
# depth of its rim (flange of the pulley 1.0, then the belt starts); flat side toward the large pulley, from the
# pulley axis
HOOK_RIM, HOOK_FLAT = 1.3, 8.0


# ------------ 9. motor kit
L_MOTOR, Q_MOTOR, L_SHAFT = 40.0, 42.3, 24.0
# altitude motor: v of its axis. Chosen so that the body stays out of the telescope zone at every latitude
V_M = -4.0
X_M = X_S - math.sqrt(C_ALT**2 - V_M**2)  # -13.11, belt tight
SL_ALT = (2.4, -1.2)  # way of the altitude motor along X from there: toward the wheel, away from it
W_FACE = YOKE_T / 2  # motor face on top of the yoke
# depth of the counterbore under the north / south motor screw. North: the azimuth wheel is only 14 to 16 mm below the
# yoke, so this screw is short and sits in the yoke. South: no room beside the cut corner
SEAT_ALT = (4.0, 0.0)
L_MS_ALT = (12.0, 16.0)  # their lengths: both have 3.5 mm in the motor
# two motor screws from below, north M3 x 12 and south M3 x 16, (x, v) from the motor axis
MS_ALT = ((-15.5, 15.5), (-15.5, -15.5))
# two M3 for the cover P06, (x, v) from the motor axis
COVER_ALT = ((0.0, -15.9), (-17.0, 0.0))
Z_AZM = 49.8  # azimuth motor axis
Y_AZM = Y_AZ + math.sqrt(C_AZ**2 - (Z_AZM - Z_AZ) ** 2)  # -38.61, belt tight
SL_AZ = (-2.1, 1.0)  # way of the azimuth motor along Y: toward the screw, away from it
X_FACE = -X_CHEEK  # motor face on the inside of the west cheek
# slot for the round boss of the motor (Ø22 x 2), depth of it in the cheek, slot behind it for the small pulley
D_BOSS, BOSS_DEEP, W_PASS = 22.4, 2.5, 19.6
# groove in the inner face: width, depth, knee (dy, dz from the motor axis), from there straight up. Way of the small
# pulley
GROOVE_AZ = (21.0, 4.5, (7.0, 16.0))
# two motor screws M3 x 16 from outside, (y, z) from the motor axis: both clear of the belt
MS_AZ = ((-15.5, 15.5), (15.5, -15.5))
SEAT_AZ = 3.0  # depth of their counterbores
SLOT_M3, HEAD_M3 = 3.4, 6.8


# room between the flanges of the small azimuth pulley
def x_belt():
    return X_FACE - PUL_END + PUL["fl"], X_FACE - PUL_END + PUL["fl"] + PUL["teeth"]


def w_belt():
    return W_FACE - PUL_END + PUL["fl"], W_FACE - PUL_END + PUL["fl"] + PUL["teeth"]


# two M3 for the cover P05, (y, z)
COVER_AZ = ((-56.0, 40.7), (-20.0, 52.0))
X_COVER = (-67.6, -55.6)  # azimuth belt cover P05
R_TELE = 78.5  # nothing of the fixed base outside this radius on the telescope side


# ============ kinematic functions
def tilt(lat, n, u):
    p = math.radians(lat)
    return Y_P + u * math.cos(p) - n * math.sin(p), Z_P + u * math.sin(p) + n * math.cos(p)


def strut(lat):
    """length A-B (mm), arm about the pivot (mm), lean (deg, + = top toward the pole)"""
    ay, az = tilt(lat, A_N, A_U)
    dy, dz = ay - Y_B, az - Z_B
    length = math.hypot(dy, dz)
    return length, abs(dy * (Z_P - Z_B) - dz * (Y_P - Y_B)) / length, math.degrees(math.atan2(dy, dz))


def strut_length(lat):
    return strut(lat)[0]


def arm_alt(lat):
    return strut(lat)[1]


def lean(lat):
    return strut(lat)[2]


def strut_point(lat, v, w):
    a = math.radians(lean(lat))
    return Y_B + v * math.cos(a) + w * math.sin(a), Z_B - v * math.sin(a) + w * math.cos(a)


def alt_arcmin_per_turn(lat):
    return math.degrees(PITCH / arm_alt(lat)) * 60


def az_nut(az):
    """x of the cross nut on the screw, and its distance from the screw line, seen from the turning parts. The nut
    can move along Y on its V-way, so only x counts"""
    # the turning parts have turned by +az (west is left): the fixed line x = X_NUT meets the screw line
    a = math.radians(az)
    y = (Y_AZ + X_NUT * math.sin(a)) / math.cos(a)  # world y of the nut
    return X_NUT * math.cos(a) + y * math.sin(a), y


def az_arcmin_per_turn(az=0.0):
    d = 1e-3
    return 60 * 2 * d / abs(az_nut(az + d)[0] - az_nut(az - d)[0]) * PITCH


def flange_centre(lat):
    return tilt(lat, S_RA, H_FL)


L_MIN = strut_length(LAT_STOP[1])


def screw_tip_w(lat):
    return strut_length(lat) + W_HEAD - L_SCREW


def screw_tip_z(lat):
    return strut_point(lat, 0, screw_tip_w(lat))[1]


def brake_polar():
    return math.hypot(*BR_NU), math.degrees(math.atan2(BR_NU[1], BR_NU[0]))


R_BRAKE = brake_polar()[0]


def brake_world(lat):
    return brake_polar()[1] + 90 - lat  # deg above the south horizontal


# ============ springs
# De, Di, t, h0
SPRINGS = {
    "12.5x6.2x0.7": (12.5, 6.2, 0.7, 0.30),
    "16x8.2x0.9": (16, 8.2, 0.9, 0.35),
    "25x12.2x1.5": (25, 12.2, 1.5, 0.55),
    "31.5x16.3x1.25": (31.5, 16.3, 1.25, 0.90),
}
# 58.5 under side of the heads of all three shoulder screws
X_HEAD = X_CRADLE - SEAT + L_SHOULDER
# room for the two brake springs without the setting shim
H_BRAKE = X_HEAD - (X_OUT - REC_OUT[1]) - BR_STACK
# 2.70, room for the two pivot springs
R_PIV_ROOM = X_HEAD - (X_OUT - REC_OUT[1]) - WASHER[2] - PIV_WASHER[2] - PIV_SHIM[2]


def spring_force(name, s, E=206000.0, nu=0.3):
    """N, one disc spring pressed by s mm (DIN 2092, no friction)"""
    De, Di, t, h0 = SPRINGS[name]
    d = De / Di
    k1 = 1 / math.pi * ((d - 1) / d) ** 2 / ((d + 1) / (d - 1) - 2 / math.log(d))
    return 4 * E / (1 - nu * nu) * t**4 / (k1 * De * De) * (s / t) * ((h0 / t - s / t) * (h0 / t - s / (2 * t)) + 1)


F_BR_LIGHT = spring_force("25x12.2x1.5", (2 * 2.05 - H_BRAKE) / 2)  # N, brake without the setting shim
F_BR_FULL = spring_force("25x12.2x1.5", (2 * 2.05 - H_BRAKE + BR_SHIM) / 2)  # N, with it
# place: spring, force of the stack N, springs in parallel, groups in series
STACKS = {
    "ring, each of 4": ("16x8.2x0.9", F_SPRING, 1, 2),
    "azimuth cross nut": ("16x8.2x0.9", F_SPRING, 1, 2),
    "azimuth screw": ("12.5x6.2x0.7", F_AZ, 1, 2),
    "altitude hub": ("25x12.2x1.5", F_HUB, 1, 2),
    "pivot, each side": ("31.5x16.3x1.25", F_PIVOT, 2, 1),
    "arc brake, light": ("25x12.2x1.5", F_BR_LIGHT, 1, 2),
    "arc brake, heavy": ("25x12.2x1.5", F_BR_FULL, 1, 2),
}


def shorten(place, factor=1.0):
    name, force, par, ser = STACKS[place]
    lo, hi = 0.0, SPRINGS[name][3]
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if spring_force(name, m) * par < force * factor else (lo, m)
    return ser * lo


# 2.73, height of the two parallel springs at 3800 N
NEED_PIV = 2 * 1.25 + 0.90 - shorten("pivot, each side")
H_AZSPR = 2 * 1.0 - shorten("azimuth screw")  # 1.59, height of its two springs
# -61.9, under side of the head of the azimuth screw ISO 4017 M6 x 90: tongue, bearing, washer. The springs are on the
# other side, inside the wheel
X_AZHEAD = X_AZEAR[0] - 5.0 - AZ_WASHER
# -30.5 .. -25.5, nut DIN 934 inside the wheel
X_AZN = (X_AZEAR[1] + 5.0 + 2 * AZ_WASHER + H_AZSPR, X_AZEAR[1] + 10.0 + 2 * AZ_WASHER + H_AZSPR)
X_AZWHEEL = (-38.3, X_AZN[1])  # azimuth wheel P02
# east end of its rim: 1 mm to the tongue of B01 at 8.29 deg. Only a small hub round the nut goes further, above the
# tongue
X_AZRIM, R_AZHUB = -28.0, 8.4
X_AZTIP = X_AZHEAD + 90.0
X_AZPUL = (X_AZHEAD - 4.6, X_AZEAR[0] - 1.0)  # azimuth pulley P04


def sum_force(place, s):
    name, _, par, ser = STACKS[place]
    return par * spring_force(name, s / ser)


# ============ friction
# assumptions. MU_AZ: sliding sheet and PTFE-bronze washers under B01. MU_PIN: greased cross pin
MU_THREAD, MU_ALT, MU_AZ, MU_PIN = 0.15, 0.10, 0.06, 0.12
D2 = 5.35  # M6 pitch diameter


def screw_torque(force, mu=MU_THREAD, mu_bearing=0.004, r_bearing=9.5):
    return force * (PITCH / (2 * math.pi) + mu * D2 / 2 / math.cos(math.radians(30)) + mu_bearing * r_bearing) / 1000


# mean friction radius of the washers inside (20-36) and outside (20-34, loaded at 31.5 through the steel washer)
# [estimate]
R_PIV_IN, R_PIV_OUT = 14.4, 14.5
# two bushes, closed with about 500 N each (M4, 0.4 N.m)
BUSH_TORQUE = 2 * 2 * 500 * 0.08 * 0.008


def pivot_torque(mu=MU_ALT):
    return 2 * mu * F_PIVOT * (R_PIV_IN + R_PIV_OUT) / 1000 + BUSH_TORQUE


def brake_force(heavy=True):
    """N on each face of the arc brake. heavy = True / False: setting for 15 / 10 kg. None = screw turned back by
    BRAKE_BACK for the fine adjustment (worst case, heavy shim in)"""
    if heavy is None:
        return max(0.0, spring_force("25x12.2x1.5", max(0.0, (2 * 2.05 - H_BRAKE + BR_SHIM - 1.5 * BRAKE_BACK) / 2)))
    return F_BR_FULL if heavy else F_BR_LIGHT


def arc_torque(mu=MU_ALT, heavy=True, faces=2):
    return faces * mu * brake_force(heavy) * R_BRAKE / 1000


def brake_torque(mu=MU_ALT, heavy=True):
    return pivot_torque(mu) + arc_torque(mu, heavy)


# stiffness of the strut alone, all friction joints slipping, N.m/rad (independent FEA, 5 mm mesh, all hinges free to
# turn; 48 deg interpolated) [C], and of the way through the head of the brake screw [K]
K_STRUT = {20: 4.47e4, 43: 5.43e4, 48: 5.65e4, 65: 6.19e4}
K_HEAD = 3.0e4


def night_slip(lat, swing, mu=0.06, heavy=True):
    """arcmin. Load swing (N.m) of a night. The pivots and the inner face of the arc brake are stiff: they hold first.
    The outer face hangs on the head of the shoulder screw: it is a spring K_HEAD until it slips too."""
    k = K_STRUT[lat]
    rest = swing - pivot_torque(mu) - arc_torque(mu, heavy, 1)
    lim = arc_torque(mu, heavy, 1)
    if rest <= 0:
        return 0.0
    a = rest / (k + K_HEAD)
    if a * K_HEAD > lim:
        a = (rest - lim) / k
    return a * 3437.7


R_FILM_MEAN = 53.3


def ring_torque(mu=MU_AZ, weight=211.0, springs=4 * F_SPRING, mu_wash=None):
    mu_wash = mu if mu_wash is None else mu_wash
    return (mu * (springs + weight) * R_FILM_MEAN + mu_wash * springs * R_SPRING) / 1000


# N.m, drag of the two closed M6 threads (setting, felt at the free wheel)
DRAG_HUB, DRAG_AZ = 0.05, 0.05


# 500 N, the two M4 with brass tip on the cross pin, 0.2 N.m each
F_TIPS = 2 * 0.2 / (0.2 * 0.004)


def pin_drag(lat, f):
    """N.m at the altitude axis: friction of the cross pin, which turns in the fork by the change of (latitude +
    lean)"""
    turn = abs((lat + 0.5 + lean(lat + 0.5)) - (lat - 0.5 + lean(lat - 0.5)))
    return MU_PIN * (f + F_TIPS) * D_A / 2 / 1000 * turn


def altitude_knob_torque(lat, moment, mu=MU_THREAD, mu_brake=MU_ALT, heavy=True):
    """N.m at the hand wheel to move against moment (N.m) and brake, and the screw force"""
    f = (moment + brake_torque(mu_brake, heavy)) / arm_alt(lat) * 1e3
    f += pin_drag(lat, f) / arm_alt(lat) * 1e3
    # the hub springs load BOTH needle bearings
    return screw_torque(f, mu) + 2 * F_HUB * 0.004 * 0.0095 + DRAG_HUB, f


def azimuth_knob_torque(moment, mu=MU_AZ, mu_thread=MU_THREAD):
    f = (moment + ring_torque(mu)) / 85.0 * 1e3  # 85 = smallest arm in the range
    return screw_torque(f, mu_thread, r_bearing=5.0) + F_AZ * 0.004 * 0.005 + DRAG_AZ, f


# N on the azimuth screw before one side of the V-way lets go
def v_nut_limit(force=F_SPRING):
    return force * math.tan(math.radians(V_ANGLE))


# load moments N.m on the pivot, min .. max over the telescope angles, + = pole goes down (separate load calculation,
# telescope tube out of balance by 20 mm) [K]
LOAD = {
    "15 kg": {20: (1.9, 24.3), 30: (-7.0, 22.9), 43: (-18.2, 20.1), 48: (-22.3, 18.8), 65: (-34.7, 13.6)},
    "Esprit 9.5 kg": {20: (4.7, 16.0), 30: (0.0, 14.6), 43: (-6.2, 12.2), 48: (-8.6, 11.2), 65: (-15.8, 7.1)},
}
GUST_ALT, GUST_AZ, TILT_AZ = 7.2, 6.7, 2.3
M_NOM, I_NOM = 0.40, 1.5  # a cheap 40 mm motor: N.m at A


# usable N.m: 75 % of the holding torque, in proportion to the current [H]
def motor_torque(rms, nominal=M_NOM, i_nom=I_NOM):
    return 0.75 * nominal * rms / i_nom


EFF = 0.95  # belt and motor bearings [H]
RATIO_ALT, RATIO_AZ = Z_BA / Z_MOT * EFF, Z_BZ / Z_MOT * EFF  # 4.5 and 2.4 x efficiency
# luggage scale on the small pulley while the motor screws are tightened, both axes
SCALE_KG = 2.8
# N.m, friction from the side pull of the belt on the hub (0.11 x 28 N x 8 mm) [K]
T_SIDE = 0.025
CURRENT = {"15 kg": 1.4, "Esprit 9.5 kg": 1.0}  # A rms


# ============ belts
def teeth_in_mesh(z, c):
    return Z_MOT * (math.pi - 2 * math.asin((r_pitch(z) - r_pitch(Z_MOT)) / c)) / (2 * math.pi)


# N per unit strain, belt 6 wide (Gates / SDP sheet 17611-T, 18000 lb per inch of width) [W, K]
EA_BELT = 15500.0


# N at the pitch circle, torque on the wheel in N.m
def belt_pull(torque, z):
    return torque / (r_pitch(z) / 1000)


def free_span(z, c):
    return math.sqrt(c * c - (r_pitch(z) - r_pitch(Z_MOT)) ** 2)


def strand(z, c):
    return SCALE_KG * 9.81 / 2 / (free_span(z, c) / c)  # N in each strand at rest


# Hz of a plucked strand (Gates 550C, 1.4 g per m and mm of width)
def tone(z, c):
    return math.sqrt(strand(z, c) / (4 * 1.4 * BELT_W * 1e-3 * (free_span(z, c) / 1000) ** 2))


# N, change of each strand when the large pulley runs e mm off centre
def off_centre(z, c, e):
    return EA_BELT / free_span(z, c) * e * (c / free_span(z, c)) / 1


# the same when the whole belt shares the stretch (lower limit)
def off_centre_soft(z, length, c, e):
    return 2 * EA_BELT * e * free_span(z, c) / c / length


def belt_lost(torque, z, c, arcmin_turn, play=0.05):
    """arcmin at the telescope on reversal: tooth clearance of two pulleys (mm each) and stretch of both strands,
    both ways"""
    x = 2 * play + 2 * belt_pull(torque, z) / (2 * EA_BELT / free_span(z, c))  # mm at the circle of the wheel
    return x / (2 * math.pi * r_pitch(z)) * arcmin_turn


# ============ lost motion on reversal: friction x softness of the loop
# micron per 1000 N of screw force, 43 deg, all brakes stuck, screw cut open: FEA, 5 mm mesh, plus hand values: thread
# and bores 3, brass hub 1.7 (altitude)
# azimuth: M6 screw from its head (x -61.9) to the nut (x -4.5), 57.4 mm on 20.1 mm2 = 13.9 (the springs are at the
# east bearing, so the load goes to the head), less 1.9 that the FEA holds already; ball bearings 8 [H], threads 3
ADD_AZ = 13.9 - 1.9 + 8.0 + 3.0
# more softness when the greased cone of B08 slides on its two contact lines in place of a glued 6 mm strip: upper end
# of the range (FEA of the strength check, 83 to 108 in place of 64 to 87) [C]
V_WAY_SOFT = 21.0
# OFF = arc brake backed off: its washers no longer tie the cradle to the east cheek, so the loop is softer
SOFT_ALT, SOFT_ALT_OFF, SOFT_AZ = 103.8 + 4.7, 131.1 + 4.7, 63.9 + ADD_AZ


def lost_alt(mu, heavy=True, soft=None, lat=43):
    return (
        2
        * brake_torque(mu, heavy)
        / arm_alt(lat)
        * (soft or (SOFT_ALT_OFF if heavy is None else SOFT_ALT))
        / 1000
        / arm_alt(lat)
        * 3437.7
    )


def lost_az(mu, soft=None):
    return 2 * ring_torque(mu) / 87.5 * (soft or SOFT_AZ) / 1000 / 87.5 * 3437.7


# ============ arc brake backed off: what holds, and how far the aim moves when it is closed again
# N.m on the brake screw M10, heavy setting. A thin film of grease on its thread and under its head
T_BRAKE_KEY = 10.0
T_BRAKE_LIGHT = 7.0  # N.m, light setting


def brake_seat(torque, heavy=True, mu=0.15):
    """(N.m that the springs alone take, N left on the seat of the shoulder at the hard stop: 0 = the brake does not
    close). mu = friction in the thread and under the head"""
    a = 1.5 / 2 / math.pi + mu * 9.026 / 2 / math.cos(math.radians(30))
    t0 = brake_force(heavy) * (a + mu * 7.55) / 1000
    return t0, max(0.0, (torque - t0) * 1000 / (a + mu * 5.6))


# m, bar on the flange holes for the friction test and for the first move of the cradle
BAR = 0.40


# N.m/rad, stiffness of the altitude axis through the screw alone (arm in mm, softness in micron per kN: mm2 x
# kN/micron = N.m)
def k_loop(lat):
    return arm_alt(lat) ** 2 / SOFT_ALT_OFF * 1000


def brake_shift(lat, mu=0.06, k_held=2.0e5):
    """arcmin. The key turns the cradle with T_BRAKE_KEY while the brake closes. (while you pull, what stays after
    you let go, worst case: everything is locked in, then relaxes with the stiffness of the closed brakes)"""
    a = T_BRAKE_KEY / k_loop(lat) * 3437.7
    return a, a - T_BRAKE_KEY / k_held * 3437.7


# ============ price. Everything is an estimate, except the JLCCNC basket of the earlier design revision 4 of
# 24 December 2026: one piece each, 6061, blasted and anodised, without tax and shipping [Q]
# 288.22 EUR
QUOTE4 = {
    "B04": 60.23,
    "B06": 43.45,
    "B01": 38.14,
    "B03E": 35.47,
    "B03W": 28.88,
    "B02": 23.92,
    "B08": 21.96,
    "B07": 19.11,
    "B05": 17.06,
}
# the later basket, material and finish not stated: 440.94 paid for one set
BASKET4 = dict(goods=316.83, shipping=44.91, tax=77.23, fee=1.97, five_sets=1574.95)
# this design (revision 5), goods, one set: low, likely, high. Each likely value = the quote of revision 4 + the
# change of stock and of work [K, H]. Later the same day a basket of revision 5 gave 300.53 goods for one set, in the
# right materials (not ordered). The values below were not changed: they give about the same total.
# The basket quoted all nine parts in 6061. B06, B07, B08 are simpler now but must be brass: no price for that is
# known, so nearly the old price is kept (79 of 84.52)
GOODS5 = {
    "B01": (37, 39, 43),
    "B02": (26, 30, 35),
    "B03E": (33, 35, 38),
    "B03W": (29, 32, 37),
    "B04": (50, 57, 62),
    "B05": (16, 17.5, 20),
    "B06": (24, 39, 48),
    "B07": (17, 19, 22),
    "B08": (16, 21, 25),
}
STOCK = {
    "B01": (132, 155, 15),
    "B02": (111, 156, 12),
    "B03E": (131.5, 77, 15),
    "B03W": (149, 56, 15),
    "B04": (80, 121, 44.6),
    "B05": (78.6, 42, 12),
    "B06": (26, 26, 55),
    "B07": (14, 14, 29),
    "B08": (22, 22, 22),
}


# 1.21 EUR paid for each EUR of goods, 56 EUR fixed for one parcel
def paid(goods, shipping=BASKET4["shipping"]):
    return (goods + shipping) * (1 + BASKET4["tax"] / (BASKET4["goods"] + BASKET4["shipping"])) + BASKET4["fee"]


# 1.10: the later basket was dearer for the same nine parts
SCALE = BASKET4["goods"] / sum(QUOTE4.values())

# bought parts of the hand version: line, text, pieces, EUR for the pieces that are used or for the smallest pack,
# with French VAT, no shipping [W, S, H]
BOUGHT = [
    ("H01", "tap 3/8-16 UNC for the centre thread of B01 (not needed when the shop cuts this thread)", 1, 15.0),
    ("H02", "ball bearing 6804-2RS, 20 x 32 x 7", 1, 3.4),
    ("H03", "PTFE sheet 0.5, plain, no glue, 150 x 150 at least", 1, 12.0),
    (
        "H04",
        "PTFE-bronze sliding washers: 20 x 36 x 1.5 (4, pivots), 12 x 24 x 1.5 (2, brake), flanged bush 8 x 10, flange 15 x 1, PAF08075 or PAF08055 (4, ring: tube filed off)",
        10,
        35.3,
    ),
    ("H05", "disc spring DIN 2093 16 x 8.2 x 0.9: ring 8, cross nut 2", 10, 2.2),
    ("H06", "disc spring DIN 2093 12.5 x 6.2 x 0.7: azimuth screw", 2, 0.4),
    ("H07", "disc spring DIN 2093 25 x 12.2 x 1.5: hub 2, brake 2", 4, 1.0),
    ("H08", "disc spring DIN 2093 31.5 x 16.3 x 1.25: pivots", 4, 1.3),
    ("H09", "thrust needle bearing AXK1226 (2) + washers AS1226 (4): hub", 6, 7.8),
    ("H10", "thrust ball bearing F6-14M, 6 x 14 x 5: azimuth screw (sold in tens)", 2, 13.8),
    (
        "H11",
        "pivots: ring IR 12 x 16 x 20 (2), low head screw DIN 7984 M12 x 35 (2). Brake: shoulder screw ISO 7379 12 x 20 M10 (1)",
        5,
        15.2,
    ),
    (
        "H12",
        "steel washers DIN 125: M18, 19 x 34 x 3 (2, pivots), M12 (3: 2 pivots, 1 brake), M8 (4, ring), M6 (7); DIN 9021 M6, 18 x 1.6 (1)",
        17,
        2.3,
    ),
    ("H13", "shims DIN 988: 16 x 22 x 0.5 (4) and 0.1 (4); 12 x 18 x 0.5 (2) and 0.1 (8)", 18, 3.0),
    ("H14", "PTFE-lined bushes 16 x 18 x 10 (2) and 6 x 8 x 10 (1)", 3, 5.5),
    ("H15", "cone-point set screw ISO 4027 M8 x 25 (2), nut DIN 934 M8 (2)", 4, 0.9),
    ("H16", "hexagon screw ISO 4017, 8.8, full thread, M6 x 100 (2; the azimuth one is cut to 90)", 2, 1.4),
    (
        "H17",
        "nuts: M6 DIN 934, 5.0 high (3, two of them only as a tool), thin M6 ISO 4035 (1), M4 (3, wheel P01)",
        7,
        0.5,
    ),
    ("H18", "bearing lock nut KM1, M12 x 1: hub springs", 1, 2.6),
    ("H19", "clamp collar 10 x 24 x 9, steel, one piece, screw M3: hub thread (sold in twos)", 1, 13.9),
    ("H20", "dowel pins ISO 8734 4 x 8", 3, 0.5),
    ("H21", "set screw M4 x 6 (5: three in wheel P01, two at joint A with 3 mm of copper wire in front)", 5, 0.5),
    (
        "H22",
        "low head DIN 7984 8.8 M6 x 20 (5: four ring, one cut to 12 for the cross nut); ISO 4762 8.8 M6 x 16 (10, feet)",
        15,
        3.0,
    ),
    (
        "H23",
        "ISO 4762 8.8: M5 x 16 (7: six flange, one cut to 10 for the cable clip), M4 x 16 (2, bush clamps), M3 x 16 (1, cut to 10, cross nut)",
        10,
        1.6,
    ),
    ("H25", "printing material (PETG or ASA, 110 g), thread lock, grease, cable clip, double tape", 1, 17.0),
]
SHIP_HAND = 30.0  # four baskets, the first one filled up to 60 EUR for free delivery [W, H]
KIT = [
    ("K01", "NEMA 17, 40 long, 0.40 N.m or more, 1.5 to 1.7 A, shaft 5 x 24 with a flat", 2, 28.0),
    ("K02", "GT2 pulley, 20 teeth, bore 5, for belt 6 wide, 16 long, two set screws", 2, 6.4),
    ("K03", "FYSETC E4 board (ESP32, 4 x TMC2209) with heat sinks, fan 40 x 10", 1, 41.0),
    ("K04", "closed GT2 belts 6 wide: 200 mm (1, altitude), 180 mm (1, azimuth)", 2, 7.1),
    (
        "K05",
        "screws: M3 x 16 (4), M3 x 12 (1), M3 x 8 (3), small washers M3, 6 outside (4), set screws M3 x 6 (3) with nuts M3 (3)",
        1,
        3.0,
    ),
    ("K06", "12 V lead with 3 A fuse, motor cable, GX12 plugs, switch, gland, USB cable, straps", 1, 24.5),
    (
        "K07",
        "printing material for covers, pulley P04, hook, box P13 and lid P14 of the controller, end switch parts P15 to P18",
        1,
        5.5,
    ),
    ("K08", "for the controller box: brass inserts M3 (8), screws M3 with nuts (12), two motor leads JST-XH", 1, 3.5),
    (
        "K09",
        "end switches: Omron D2SW-3L2H (3), screws M2 x 12 (5) and M2 x 10 (2), nuts M2 (6), M3 x 12 (3), nuts M3 (3)",
        1,
        22.0,
    ),
    (
        "K10",
        "end switches, in the box: 12 V car relay with socket, START button, GX12 plug 2 pins, small plugs (2), diodes 1N4007 (3), resistor 330 ohm 2 W, resettable fuse 0.4 A, 3 m cable 2 x 0.25",
        1,
        15.0,
    ),
]
SHIP_KIT = 21.0  # two or three shops [H]


def price_table():
    g4, q4 = sum(QUOTE4.values()), BASKET4["goods"]
    lo, li, hi = (sum(v[i] for v in GOODS5.values()) for i in range(3))
    b = sum(q[3] for q in BOUGHT) + SHIP_HAND
    k = sum(q[3] for q in KIT) + SHIP_KIT
    five4 = BASKET4["five_sets"] / 5
    five5 = five4 - (q4 - li * SCALE) * 0.7 * 1.2135
    return dict(
        goods4=g4,
        goods5=(lo, li, hi),
        paid4=(paid(g4), paid(q4)),
        paid5=(paid(lo), paid(li), paid(li * SCALE), paid(hi * SCALE)),
        bought5=b,
        kit5=k,
        five=(five4, five5),
    )


# ============ self-checks
def under_plane(y, z, lat):
    return H_FL - ((y - Y_P) * math.cos(math.radians(lat)) + (z - Z_P) * math.sin(math.radians(lat)))


def check():
    n, bad = 0, 0

    def ok(name, cond, value=""):
        nonlocal n, bad
        n += 1
        bad += not cond
        print(("ok   " if cond else "FAIL ") + name, value)

    lats = [LAT_STOP[0] + i * (LAT_STOP[1] - LAT_STOP[0]) / 200 for i in range(201)]
    ls = [strut_length(p) for p in lats]
    ok("strut length falls all along the range", all(a > b for a, b in zip(ls, ls[1:])))
    e = max(
        abs((strut_length(p + 0.01) - strut_length(p - 0.01)) / math.radians(0.02) + arm_alt(p)) for p in lats[1:-1]
    )
    ok("dL/dlat = - arm (numerical derivative)", e < 1e-3, f"{e:.1e} mm")
    q = max(map(alt_arcmin_per_turn, lats))
    ok("altitude <= 45 arcmin per turn", q <= 45, f"max {q:.1f}")
    q = max(az_arcmin_per_turn(a) for a in (-8, -4, 0, 4, 8))
    ok("azimuth <= 45 arcmin per turn", q <= 45, f"max {q:.1f}")
    y, z = flange_centre(48)
    ok("flange centre at 48 deg <= 110", z <= 110, f"{z:.1f} mm")
    q = D_FOOT_HOLE - 4.0 - (Z_AZ0 + 7.2 + L_FOOT - Z_AZ1)
    ok(
        "foot screws end 1.5 mm or more before the end of a 13 mm deep thread",
        q >= 1.5,
        f"{q:.1f} mm, {Z_AZ0 + 7.2 + L_FOOT - Z_AZ1:.1f} mm in the thread",
    )
    q = R_PIV_ROOM
    ok(
        "room for the pivot springs = springs + 0.05 mm or less",
        abs(q - NEED_PIV) <= 0.05,
        f"{q:.2f}, needed {NEED_PIV:.2f}",
    )
    q = X_CRADLE - SEAT - (X_HEAD + PIV_CAP[1] - PIV_SCREW[0])
    r = X_HEAD + PIV_CAP[1] - PIV_SCREW[0] - (X_CRADLE - T_WALL)
    ok(
        "pivot screw M12 x 35: 12 mm or more in the thread, end inside the wall",
        q >= 12 and r >= 0,
        f"{q:.1f} mm, end {r:.1f} mm inside",
    )
    q = min(map(screw_tip_z, lats)) - 3 - T_B01
    ok("altitude screw stays above the tripod plate", q > 1.0, f"{q:.2f} mm")
    q = HUB["top"] - max(HUB["thr0"], screw_tip_w(LAT_STOP[0]))
    ok("thread engaged at the low stop >= 12 mm (2 d)", q >= 12, f"{q:.1f} mm")
    q = (
        L_MIN
        - (A_U - FORK[2]) / math.cos(math.radians(90 - LAT_STOP[1] - lean(LAT_STOP[1])))
        - W_COLLAR[1]
        - D_COLLAR_SWING / 2 * math.tan(math.radians(90 - LAT_STOP[1] - lean(LAT_STOP[1])))
    )
    ok("clamp collar clear of the fork at the high stop", q >= 1.0, f"{q:.2f} mm")
    q = X_S - (X_M + SL_ALT[0]) - Q_MOTOR / 2 - D_COLLAR_SWING / 2
    ok("clamp collar clear of the altitude motor, motor pushed in", q >= 1.0, f"{q:.2f} mm")
    for nm, yy, zz in (
        ("tripod plate", Y_N1, T_B01),
        ("azimuth plate", Y_N2, Z_AZ1),
        ("head of the bush clamp", Y_CLAMP + 3.5, Z_P + H_SEAT + 4),
    ):
        q = min(under_plane(yy, zz, p) for p in lats)
        ok(f"{nm} stays under the flange plane, azimuth 0", q >= 0, f"{q:.2f} mm")
    top = R_BRAKE * math.sin(math.radians(brake_polar()[1] + LAT_STOP[1] - LAT_STOP[0])) + BR_LUG - H_FL
    ok(
        "horn of the east cheek above the flange plane <= 8 mm (allowed inside R 57)",
        top <= 8,
        f"{top:.2f} mm at the high stop",
    )
    q = X_HEAD + BR_HEAD[1]
    r = X_HEAD + PIV_CAP[1] + PIV_SCREW[2]
    ok(
        "screw heads and covers inside X 70",
        max(q, r, -X_COVER[0], -X_AZHEAD + 4) <= 70,
        f"brake {q:.1f}, pivots {r:.1f}, belt cover {-X_COVER[0]:.1f}",
    )
    ok("azimuth wheel above the tripod plane", Z_AZ - R_AZWHEEL >= 1.5, f"{Z_AZ - R_AZWHEEL:.2f}")
    ok(
        "brake flag: arrow clear of the pivot washer",
        R_BRAKE - FLAG_R - PIV_CAP[0] / 2 >= 1.5,
        f"{R_BRAKE - FLAG_R - PIV_CAP[0] / 2:.2f}",
    )
    q, r = flag_free()
    ok(
        "brake flag: the stop arm lets the screw open 3/4 turn but never a full turn, 20 deg or more reserve when closing",
        BRAKE_BACK + 0.02 <= q < 0.95 and r * 360 >= 20,
        f"{q:.2f} turn open, {r * 360:.0f} deg reserve",
    )
    ok(
        "springs of the arc brake free after 0.75 turn, heavy",
        brake_force(None) == 0,
        f"free after {(2 * 2.05 - H_BRAKE + BR_SHIM) / 1.5:.2f} turn",
    )
    for nm, T, h in (("heavy", T_BRAKE_KEY, True), ("light", T_BRAKE_LIGHT, False)):
        q = brake_seat(T, h)
        ok(
            f"arc brake {nm}: {T:.0f} N.m reach the hard stop with 1000 N left on the seat, greased (0.15)",
            q[1] >= 1000,
            f"springs take {q[0]:.1f} N.m, {q[1]:.0f} N left; dry 0.20: {brake_seat(T, h, 0.20)[1]:.0f} N, 0.25: {brake_seat(T, h, 0.25)[1]:.0f} N"
            + (" (0 = does not close)" if brake_seat(T, h, 0.25)[1] == 0 else ""),
        )
    q = PUL["fl"]
    ok(
        "tension hook: rim holds the flange of the small pulley and ends below the belt",
        q < HOOK_RIM <= q + (PUL["teeth"] - BELT_W) / 2,
        f"{HOOK_RIM} for {q} .. {q + (PUL['teeth'] - BELT_W) / 2}",
    )
    q = C_ALT - 1.0 - r_land(Z_BA) - HOOK_FLAT
    ok("tension hook: flat side clear of the altitude wheel, motor up to 1 mm nearer", q >= 0.5, f"{q:.2f} mm")
    q = PUL["fl"]
    q = 2.5 / math.tan(math.radians(59))
    ok(
        "B08: tip of a normal drill from below ends under the cross thread",
        NUT_AXIAL + q <= Z_AZ - 3.0 - 0.2,
        f"{NUT_AXIAL + q:.2f} for {Z_AZ - 3.0}",
    )
    ok(
        "B06: inside thread M6 not longer than 3 d",
        HUB["top"] - HUB["thr0"] <= 18,
        f"{HUB['top'] - HUB['thr0']:.1f} mm",
    )
    q = W_FACE - YOKE_T + SEAT_ALT[0] - 0.5 + L_MS_ALT[0] - W_FACE
    r = -W_FACE - 0.5 + L_MS_ALT[1] - W_FACE
    ok("altitude motor screws: 3 to 4 mm in the motor", all(3 <= v <= 4 for v in (q, r)), f"{q:.1f} / {r:.1f}")
    ok(
        "belt lengths fit the pulley centres",
        abs(belt_length(math.hypot(X_M - X_S, V_M), r_pitch(Z_BA), r_pitch(Z_MOT)) - BELT_ALT) < 1e-6
        and abs(belt_length(math.hypot(Y_AZM - Y_AZ, Z_AZM - Z_AZ), r_pitch(Z_BZ), r_pitch(Z_MOT)) - BELT_AZ) < 1e-6,
        f"altitude {C_ALT:.2f} (motor at x {X_M:.2f}, v {V_M}), azimuth {C_AZ:.2f} (motor at y {Y_AZM:.2f}, z {Z_AZM:.2f})",
    )
    ok(
        "6 teeth or more in mesh on the small pulleys",
        min(teeth_in_mesh(Z_BA, C_ALT), teeth_in_mesh(Z_BZ, C_AZ)) >= 6,
        f"{teeth_in_mesh(Z_BA, C_ALT):.2f} / {teeth_in_mesh(Z_BZ, C_AZ):.2f}",
    )
    ok(
        "motor way long enough to slip the belts on",
        SL_ALT[0] * (X_S - X_M) / C_ALT >= slip_on(Z_BA, BELT_ALT) + 0.2
        and -SL_AZ[0] * (Y_AZM - Y_AZ) / C_AZ >= slip_on(Z_BZ, BELT_AZ) + 0.2,
        f"altitude {SL_ALT[0] * (X_S - X_M) / C_ALT:.2f} for {slip_on(Z_BA, BELT_ALT):.2f}, azimuth {-SL_AZ[0] * (Y_AZM - Y_AZ) / C_AZ:.2f} for {slip_on(Z_BZ, BELT_AZ):.2f}",
    )
    q = max(math.hypot(X_AZHEAD - 4.6, rr) for rr in (0,))
    r = max(
        math.hypot(
            x, (-(Y_AZ - Y_P) * math.sin(math.radians(65)) + (Z_AZ - Z_P) * math.cos(math.radians(65)) - S_RA) + rad
        )
        for x, rad in ((x_belt()[0] + 0.5, r_land(Z_BZ) + BELT_BACK), (X_AZHEAD - 4.6, 10.4))
    )
    ok("azimuth pulley and belt inside the free radius of the telescope at 65 deg", r <= R_TELE, f"{r:.2f} of {R_TELE}")
    t = max((max(abs(a), abs(b)) + GUST_ALT + brake_torque()) / arm_alt(l) * 1e3 for l, (a, b) in LOAD["15 kg"].items())
    ok("hub preload above the largest normal screw force, gust included", t < F_HUB, f"{t:.0f} < {F_HUB:.0f} N")
    F = 153e3 / min(map(arm_alt, lats))
    ok("accident 153 N.m on the screw alone <= 3000 N", F <= 3000, f"{F:.0f} N")
    q = brake_torque(0.06)
    ok(
        "altitude friction >= 24 N.m at 0.06, heavy setting",
        q >= 24,
        f"{q:.1f} N.m, of them {pivot_torque(0.06) + arc_torque(0.06, True, 1):.1f} on stiff faces",
    )
    q = max(night_slip(l, LOAD["15 kg"][l][1] - LOAD["15 kg"][l][0]) for l in (43, 48, 65))
    ok("night slip, 15 kg, friction 0.06 <= 1.0 arcmin", q <= 1.0, f"{q:.2f}")
    q = max(night_slip(l, LOAD["Esprit 9.5 kg"][l][1] - LOAD["Esprit 9.5 kg"][l][0], 0.06, False) for l in (43, 48, 65))
    ok("night slip, 9.5 kg, light setting <= 1.0 arcmin", q <= 1.0, f"{q:.2f}")
    q = altitude_knob_torque(48, 11.2 + GUST_ALT, heavy=False)[0]
    ok("wheel, 9.5 kg at 48 deg, light setting, gust <= 0.6 N.m", q <= 0.6, f"{q:.2f}")
    w = max(altitude_knob_torque(l, max(abs(a), abs(b)) + GUST_ALT)[0] for l, (a, b) in LOAD["15 kg"].items())
    ok("wheel, 15 kg worst case with gust <= 0.8 N.m", w <= 0.8, f"{w:.2f}")
    i = CURRENT["15 kg"]
    q = motor_torque(i) * RATIO_ALT / (w + T_SIDE)
    r = motor_torque(i, 0.40, 1.7) * RATIO_ALT / (w + T_SIDE)
    ok(
        f"altitude motor margin at 15 kg, gust, side pull, {i} A rms, cheap motor >= 1.15",
        min(q, r) >= 1.15,
        f"{q:.2f}; {r:.2f} with a motor of 0.40 N.m at 1.7 A",
    )
    i = CURRENT["Esprit 9.5 kg"]
    w = max(
        altitude_knob_torque(l, max(abs(a), abs(b)) + GUST_ALT, heavy=False)[0]
        for l, (a, b) in LOAD["Esprit 9.5 kg"].items()
    )
    ok(
        f"altitude motor margin at 9.5 kg, light, gust, {i} A rms >= 1.15",
        motor_torque(i) * RATIO_ALT / (w + T_SIDE) >= 1.15,
        f"{motor_torque(i) * RATIO_ALT / (w + T_SIDE):.2f}",
    )
    g, f = azimuth_knob_torque(TILT_AZ + GUST_AZ, 0.10)
    ok("azimuth wheel, friction 0.10, gust <= 0.6", g <= 0.6, f"{g:.2f}")
    i = CURRENT["15 kg"]
    ok(
        f"azimuth motor margin, friction 0.10, gust, {i} A rms >= 1.15",
        motor_torque(i, 0.40, 1.7) * RATIO_AZ / (g + 0.01) >= 1.15,
        f"{motor_torque(i) * RATIO_AZ / (g + 0.01):.2f}; {motor_torque(i, 0.40, 1.7) * RATIO_AZ / (g + 0.01):.2f} with a motor of 0.40 N.m at 1.7 A",
    )
    w = max(altitude_knob_torque(l, max(abs(a), abs(b)) + GUST_ALT)[0] for l, (a, b) in LOAD["15 kg"].items())
    q = min(strand(Z_BA, C_ALT) / belt_pull(w, Z_BA), strand(Z_BZ, C_AZ) / belt_pull(g, Z_BZ))
    ok("slack strand stays tight, worst case (rest tension >= 0.45 x pull)", q >= 0.45, f"{q:.2f}")
    ok(
        "pull on the motor shaft <= 28 N (typical data sheet, 20 mm from the flange)",
        SCALE_KG * 9.81 <= 28,
        f"{SCALE_KG * 9.81:.1f} N at {PUL_END - PUL['fl'] - PUL['teeth'] / 2:.1f} mm",
    )
    g = azimuth_knob_torque(TILT_AZ, 0.06)[1]
    ok(
        "V-way of the cross nut stays closed at the normal drive force",
        v_nut_limit() >= g,
        f"{v_nut_limit():.0f} N for {g:.0f} N; friction 0.10 with gust {f:.0f} N",
    )
    ok("9 machined pieces", len(STOCK) == 9)
    q = price_table()
    b = q["paid5"][2] - (paid(0) - 0) + sum(v[3] for v in BOUGHT)
    ok(
        "budget of the hand version without shipping <= 300 EUR",
        b <= 300,
        f"{b:.0f} EUR; paid with shipping {q['paid5'][2] + q['bought5']:.0f}",
    )
    b = sum(v[3] for v in KIT)
    q = b - sum(v[3] for v in KIT if v[0] in ("K09", "K10"))
    ok(
        "budget of the motor kit without shipping and without its end switches <= 130 EUR",
        q <= 130,
        f"{q:.0f} EUR; {b:.0f} EUR with the end switches",
    )
    q = lost_alt(0.06, None)
    ok(
        "lost motion on reversal, altitude, arc brake backed off, friction 0.06 <= 1.5 arcmin",
        q <= 1.5,
        f"{q:.2f}; at 0.04 {lost_alt(0.04, None):.2f}, at 0.10 {lost_alt(0.10, None):.2f}; brake closed: light {lost_alt(0.06, False):.2f}, heavy {lost_alt(0.06):.2f}",
    )
    q = lost_az(0.06)
    ok(
        "lost motion on reversal, azimuth, friction 0.06 <= 1.5 arcmin",
        q <= 1.5,
        f"{q:.2f} to {lost_az(0.06, SOFT_AZ + V_WAY_SOFT):.2f}; at 0.04 {lost_az(0.04):.2f} to {lost_az(0.04, SOFT_AZ + V_WAY_SOFT):.2f}, at 0.10 {lost_az(0.10):.2f} to {lost_az(0.10, SOFT_AZ + V_WAY_SOFT):.2f}",
    )
    q = max(brake_shift(l)[0] for l in (20, 43, 65))
    ok(
        "aim shift when the arc brake is closed again <= 1.0 arcmin",
        q <= 1.0,
        f"{q:.2f} while the key pulls, {max(brake_shift(l)[1] for l in (20, 43, 65)):.2f} at most stays",
    )
    print(f"{n - bad} of {n} checks passed")
    return bad == 0


def tables():
    print("| lat | strut mm | arm mm | lean deg | arcmin / turn | flange centre y, z | screw tip w, z |")
    for p in (20, 30, 43, 48, 55, 65):
        L, a, le = strut(p)
        f = flange_centre(p)
        print(
            f"| {p} | {L:.1f} | {a:.1f} | {le:.1f} | {alt_arcmin_per_turn(p):.1f} | {f[0]:.1f}, {f[1]:.1f} | {screw_tip_w(p):.1f}, {screw_tip_z(p):.1f} |"
        )
    print(
        "azimuth: arcmin per turn",
        {a: round(az_arcmin_per_turn(a), 1) for a in (-8, 0, 8)},
        "nut x",
        {a: round(az_nut(a)[0], 2) for a in (-8, 0, 8)},
        "nut y",
        {a: round(az_nut(a)[1], 2) for a in (-8, 0, 8)},
    )
    print(
        f"arc brake at R {R_BRAKE:.1f}, {brake_polar()[1]:.1f} deg; springs room {H_BRAKE:.2f}; light {F_BR_LIGHT:.0f} N, heavy {F_BR_FULL:.0f} N, backed off by {BRAKE_BACK} turn with the heavy shims {brake_force(None):.0f} N"
    )
    for k, (nm, F, par, ser) in STACKS.items():
        s = shorten(k)
        print(
            f"springs, {k}: {ser * par} x {nm}, {F:.0f} N, shorten by {s:.2f} mm; 0.05 mm less gives {100 * (1 - sum_force(k, s - 0.05) / F):.0f} % less; one spring flat at {spring_force(nm, SPRINGS[nm][3]):.0f} N"
        )
    for h, t in ((True, "heavy"), (False, "light"), (None, "backed off")):
        print(
            f"altitude friction, {t}: {brake_torque(0.04, h):.1f} / {brake_torque(0.06, h):.1f} / {brake_torque(0.10, h):.1f} N.m at 0.04 / 0.06 / 0.10 (pivots {pivot_torque(0.06):.1f} / {pivot_torque():.1f}, arc brake {arc_torque(0.06, h):.1f} / {arc_torque(0.10, h):.1f} at 0.06 / 0.10)"
        )
    print(
        f"measure under the heads, washers in, no springs and shims: pivots {R_PIV_ROOM + PIV_SHIM[2]:.2f} (right: {NEED_PIV + PIV_SHIM[2]:.2f}), brake {H_BRAKE + 0.5:.2f}; pin drag at 20 deg, 1000 N: {pin_drag(20, 1000):.2f} N.m"
    )
    print(f"ring {ring_torque(0.04):.1f} / {ring_torque(0.06):.1f} / {ring_torque(0.10):.1f} at 0.04 / 0.06 / 0.10")
    for k, t in LOAD.items():
        for lat in (43, 48, 65):
            sw = t[lat][1] - t[lat][0]
            print(
                f"night slip {k} {lat}: swing {sw:.0f} N.m, heavy {night_slip(lat, sw):.2f} / {night_slip(lat, sw, 0.10):.2f}, light {night_slip(lat, sw, 0.06, False):.2f} / {night_slip(lat, sw, 0.10, False):.2f}, brake forgotten open {night_slip(lat, sw, 0.06, None):.2f} arcmin at friction 0.06 / 0.10"
            )
    for lat, (a, b) in LOAD["15 kg"].items():
        M = max(abs(a), abs(b)) + GUST_ALT
        print(
            f"brake backed off, 15 kg, {lat} deg: moment with gust {M:.1f} N.m, screw {M / arm_alt(lat) * 1e3:.0f} N without any friction (hub springs open at {F_HUB:.0f} N), {(M + brake_torque(0.10, None)) / arm_alt(lat) * 1e3:.0f} N while you turn; aim shift when the brake is closed {brake_shift(lat)[0]:.2f} / {brake_shift(lat)[1]:.2f} arcmin"
        )
    for h, t in ((True, "heavy"), (False, "light")):
        print(
            f"friction test and first move of the cradle, arc brake {t}: {brake_torque(0.06, h):.1f} N.m at friction 0.06 = {brake_torque(0.06, h) / BAR:.0f} N at the end of a bar of {BAR * 1000:.0f} mm; at 0.04 {brake_torque(0.04, h) / BAR:.0f}, at 0.10 {brake_torque(0.10, h) / BAR:.0f} N"
        )
    m1, m2 = motor_torque(1.0), motor_torque(1.4)
    for k, heavy in (
        ("15 kg", True),
        ("15 kg", None),
        ("Esprit 9.5 kg", False),
        ("Esprit 9.5 kg", True),
        ("Esprit 9.5 kg", None),
    ):
        for lat, (a, b) in LOAD[k].items():
            M = max(abs(a), abs(b))
            c, f = altitude_knob_torque(lat, M, heavy=heavy)
            g, fg = altitude_knob_torque(lat, M + GUST_ALT, heavy=heavy)
            print(
                f"altitude {k} { {True: 'heavy', False: 'light', None: 'brake backed off'}[heavy] } {lat}: calm {f:.0f} N, wheel {c:.2f} N.m; gust {fg:.0f} N, {g:.2f} N.m; motor margin with gust 1.0 A {m1 * RATIO_ALT / (g + T_SIDE):.2f}, 1.4 A {m2 * RATIO_ALT / (g + T_SIDE):.2f}; belt pull {belt_pull(g, Z_BA):.0f} N"
            )
    for mu in (0.04, 0.06, 0.10):
        c, f = azimuth_knob_torque(TILT_AZ, mu)
        g, fg = azimuth_knob_torque(TILT_AZ + GUST_AZ, mu)
        print(
            f"azimuth friction {mu:.2f}: calm {f:.0f} N, wheel {c:.2f}; gust {fg:.0f} N, {g:.2f} N.m; motor margin with gust 1.0 A {m1 * RATIO_AZ / (g + 0.01):.2f}, 1.4 A {m2 * RATIO_AZ / (g + 0.01):.2f}; belt pull {belt_pull(g, Z_BZ):.0f} N"
        )
    for nm, z, c, t, a in (
        (
            "altitude, brake backed off",
            Z_BA,
            C_ALT,
            altitude_knob_torque(43, 0, heavy=None)[0],
            alt_arcmin_per_turn(43),
        ),
        ("azimuth", Z_BZ, C_AZ, azimuth_knob_torque(TILT_AZ, 0.06)[0], az_arcmin_per_turn()),
    ):
        print(
            f"belt {nm}: {z}:{Z_MOT}, centres {c:.2f}, free span {free_span(z, c):.1f}, {teeth_in_mesh(z, c):.2f} teeth in mesh, {SCALE_KG} kg on the scale = {strand(z, c):.1f} N per strand = {tone(z, c):.0f} Hz; 0.03 mm off centre changes a strand by {off_centre_soft(z, BELT_ALT if z == Z_BA else BELT_AZ, c, 0.03):.1f} N (whole belt stretches) to {off_centre(z, c, 0.03):.1f} N (free strands only); land diameter {2 * r_land(z):.2f}; lost motion {belt_lost(t, z, c, a, 0.007):.2f} to {belt_lost(t, z, c, a, 0.13):.2f}, likely {belt_lost(t, z, c, a):.2f} arcmin; one motor turn {a * Z_MOT / z:.2f} arcmin, one full step {a * Z_MOT / z / 200:.3f}"
        )
    for lat in (20, 30, 43, 48, 65):
        print(
            f"lost motion altitude at {lat} deg, friction 0.06: brake backed off {lost_alt(0.06, None, lat=lat):.2f}, light {lost_alt(0.06, False, lat=lat):.2f}, heavy {lost_alt(0.06, True, lat=lat):.2f}"
        )
    t = price_table()
    print(
        "PRICE",
        {k: ([round(x) for x in v] if isinstance(v, tuple) else round(v)) for k, v in t.items()},
        f"basket factor {SCALE:.3f}",
    )


if __name__ == "__main__":
    tables()
    raise SystemExit(0 if check() else 1)
