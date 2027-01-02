"""HEMY Homing kit: home sensors: printed parts, in the axes of the v2.0 assembly.

PROTOTYPE: calculated and checked in the 3D model only, never made, never tested.

Run:    cad run homing_kit.py
Check:  cad model dfm "$ID" --process printing --technology sls --material pa12
        One error is normal: the thin end of the gauge (0.6 mm).
Axes:   the RA axis is Z. The DEC axis is parallel to X, at y = 0, z = 70.
        Each axis has a LOCAL frame: local z = 0 on the outer face of its 70-tooth pulley, z grows
        away from the pulley, local x points from the axis to the sensor.
        RA pulley face: z = 42.5. DEC pulley face: x = -11.5 (local z = global +X).
        "Plane" axes are the same without the turn: global (x, y) for RA, global (y, z - 70) for DEC.
Tubes:  the flags sit on the ends of the cable tubes of the Power kit (RA, 66.5 mm long, one notch on the
        -X side) and of the Saddle kit (DEC, 66.0 mm long, two notches on the Z axis). Both tubes end 4.0 mm above the
        pulley; their notches are 1.9 mm wide and 3.4 mm deep. The Homing kit has no tube of its own.
Fixing: the brackets sit on brass spacers, 5 or 5.5 mm across flats, that do not follow the belt tension: RA on the free spacer
        of the brake unit; DEC on the motor spacer next to the pivot of the motor support, which moves
        by 0.35 mm when the motor moves by 1 mm. With the 166 mm belt the DEC motor sits 1.3 mm closer
        than in the 3D model (Assembly guide, step 9): DEC_SPACER below takes this into account.
"""
import math
import build123d as bd
from cad import model

# ---- heights above the pulley face, common to both axes -------------------------------------------
SHIM, GAUGE = 0.6, 1.6     # printed gauge: thin end = height of the brackets, thick end = distance from the sensor to the hub
CENTRE = SHIM + 3.2        # middle of the slot of the sensor (3.8)
DISC_T = 1.0               # thickness of the flag: with 0.8 a printing service warned of a risk
FLAG = CENTRE - 0.2        # middle of the flag: a little low, to stay clear of the DEC belt (3.6)
HUB_Z0, HUB_TOP = 0.8, FLAG + DISC_T / 2             # hub 0.8 to 4.1
TUBE_END, NOTCH_W, NOTCH_D = 4.0, 1.9, 3.4           # cable tubes of the Power and Saddle kits
PLATE_TOP, CLAMP_TOP = 8.0, 8.0  # under the brake support (8.5) and the boss of the DEC motor (8.5)
# ---- radii, common to both axes -------------------------------------------------------------------
TIP_R, HUB_R, FLAG_R, EDGE = 11.0, 9.4, 12.9, 0.2    # tips of the sensor, hub (1.6 = the gauge), flag (1.9 in the slot); edges broken on the side of the wires
# ---- Vishay TCPT1300X01: 5.5 across the slot, 4 wide, 4 high, slot 3 x 2.8, optical axis 1.0 below the tips
FORK_L, FORK_W, FORK_H, SLOT, SLOT_D = 5.5, 4.0, 4.0, 3.0, 2.8
BOARD_R = TIP_R + FORK_H                             # front face of the board
# ---- sensor board, see upgrades/homing/boards/homesensor/build.py: local y = 10 - u, local z = SHIM + v
PCB_T, PCB_H, PCB_Y0, PCB_Y1 = 1.6, 8.6, -14.0, 10.0
HOLES = ((8.4, 5.6), (-4.3, 5.6))                    # M2 holes: local y, height above the bottom edge
PLUG_Y0, PLUG_Y1, PLUG_H, PLUG_V0, PLUG_V1 = -13.0, -7.0, 2.95, 1.4, 7.7     # JST SH connector with its plug (6.25 long, JST data sheet), cable leaves upwards
BACK = BOARD_R + PCB_T                               # back of the board, front of the plate
PLATE_T = 3.0
CLAMP_GAP = 1.2     # between the two halves of a clamp: it must stay open when the spacer is tight
SEAT_R = 3.2        # seat of the spacer: a 5.5 mm hexagon just fits (corners 3.18). A 5 mm one is held too: the halves come 0.7 closer, 0.5 is left between them, and the bracket sits 0.36 to the side, along plane x. The gauge takes care of it


class Axis:
    def __init__(self, tube_od, tube_id, spacer, sensor_a, notch, side):
        self.tube_od, self.tube_id, self.spacer, self.a = tube_od, tube_id, spacer, sensor_a    # plane axes, degrees
        self.notch = notch                                                                     # plane angle of the notch used
        self.side = side                                                                       # local side of the half disc: +1 = y > 0, -1 = y < 0


def swung(point, pivot, deg):
    a = math.radians(deg); x, y = point[0] - pivot[0], point[1] - pivot[1]
    return (pivot[0] + x * math.cos(a) - y * math.sin(a), pivot[1] + x * math.sin(a) + y * math.cos(a))


DEC_PIVOT, DEC_SWING = (9.58, 35.74), -4.07            # motor support pivot; turn that brings the motor 1.3 mm closer
DEC_SPACER = swung((10.88, 42.11), DEC_PIVOT, DEC_SWING)
# The RA half disc is on the side of the bottom plate (+X): on the other side the DEC belt would be in the way when the flag goes down on its tube.
RA = Axis(16.0, 13.2, (16.33, 42.09), 90, 180, -1)
DEC = Axis(16.4, 14.0, DEC_SPACER, 70, 270, 1)

RA_FRAME = bd.Location((0, 0, 42.5), (0, 0, RA.a))
# DEC: local z -> global +X, plane axes -> global (y, z), then turned to the sensor
DEC_FRAME = bd.Location(bd.Plane(origin=(-11.5, 0, 70), x_dir=(0, 1, 0), z_dir=(1, 0, 0))) * bd.Location((0, 0, 0), (0, 0, DEC.a))

WHITE, BLACK, GREEN, ORANGE = "#d9d6cf", "#33373d", "#2f7d4f", "#e07b39"


def cyl(r, z0, z1, x=0, y=0):
    return bd.Pos(x, y, (z0 + z1) / 2) * bd.Cylinder(r, z1 - z0)


def disc(r, z0, z1, c=EDGE):
    """Cylinder with a chamfer on its top edge."""
    return cyl(r, z0, z1 - c) + bd.Pos(0, 0, z1 - c / 2) * bd.Cone(r, r - c, c)


def box(x0, x1, y0, y1, z0, z1):
    return bd.Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * bd.Box(x1 - x0, y1 - y0, z1 - z0)


def prism(points, z0, z1):
    return bd.extrude(bd.make_face(bd.Polyline(*points, points[0])), z1 - z0).moved(bd.Location((0, 0, z0)))


# ---- flags ----------------------------------------------------------------------------------------
def flag_body(ax, name):
    """Hub and half disc. The edge at local y = 0, x > 0 is the home edge: it stays sharp. The round edges on the side of the
    wires are broken, so that they do not wear a wire that touches them.
    The tongue stands on the floor of the notch of the tube. Three thin ribs grip the outside of the tube.
    The RA flag has the smaller hole: it does not go on the DEC tube."""
    body = disc(HUB_R, HUB_Z0, HUB_TOP, 0.25) + (disc(FLAG_R, FLAG - DISC_T / 2, FLAG + DISC_T / 2) & box(-30, 30, min(0, 30 * ax.side), max(0, 30 * ax.side), 0, 30))
    r = ax.tube_od / 2
    body -= cyl(r + 0.15, -1, 30)
    t = ax.notch - ax.a                                               # local angle of the tongue
    tongue = box(r - 0.8, r + 0.6, -NOTCH_W / 2 + 0.2, NOTCH_W / 2 - 0.2, TUBE_END - NOTCH_D, TUBE_END)
    body += bd.Rot(0, 0, t) * tongue
    for k in (60, 160, 300):                                          # crush ribs: 0.15 mm of interference on the radius, none in front of the second notch of the DEC tube
        body += bd.Rot(0, 0, t + k) * (box(r - 0.15, r + 0.6, -0.5, 0.5, HUB_Z0 + 0.6, TUBE_END))
    assert len(body.solids()) == 1, "the flag must be one piece"
    body = body.solids()[0]
    body.label, body.color = name, BLACK
    return body


# ---- brackets -------------------------------------------------------------------------------------
def plate_body(y0=PCB_Y0 - 0.2, y1=PCB_Y1 + 0.2, top=PLATE_TOP):
    """Plate behind the board, local axes."""
    return box(BACK, BACK + PLATE_T, y0, y1, SHIM, top)


def finish_bracket(b, name):
    b -= box(-90, BACK, PCB_Y0 - 0.6, 90, -1, 30)                     # the board and all that is in front of it
    for y, v in HOLES:                                                # M2x5 screws of the board, cut their thread in the plastic
        b -= bd.Pos(BACK + 1.9, y, SHIM + v) * bd.Rot(0, 90, 0) * bd.Cylinder(0.85, 4.2)
    assert len(b.solids()) == 1, "the bracket must be one piece"
    b = b.solids()[0]
    b.label, b.color = name, WHITE
    return b


# ---- clamp, the same on both axes: the left half is part of the bracket, the right half is a loose bar with the nuts.
# Two M2x10 screws parallel to plane x, one below and one above the spacer, heads on the left.
# RA:  above = towards lateral plate B, right = towards the bottom plate.
# DEC: above = towards the top plate, right = towards the DEC motor. The main board and the USB adapter PCB09 hang under
#      the top plate, at plane x < 3 above plane y = 26: the bracket stays at plane x > 4 there.
CLAMP_L, CLAMP_R, CLAMP_Y0, CLAMP_Y1 = 7.1, 5.9, -7.9, 5.9       # left, right, bottom, top (from the spacer)
SCREW_Z, M2_LOW, M2_HIGH, M2_HEAD, M2_NUT = 4.2, -4.95, 4.5, -5.0, 3.1   # screws; seat of the heads; inner face of the nuts. Upper screw: 0.3 from the corner of a 5.5 mm spacer, its head 0.5 from lateral plate B (RA) and 0.6 from the top plate (DEC)


def clamp_cuts(ax, b):
    sx, sy = ax.spacer
    b -= cyl(SEAT_R, -1, 30, sx, sy) + box(sx - 1.2, sx + 1.2, sy - SEAT_R - 0.1, sy, -1, 30) + box(sx - 1.7, sx + 1.7, sy, sy + M2_HIGH, -1, 30)      # the corners pass the lips
    for s, dy in ((-1, M2_LOW), (1, M2_HIGH)):
        y = sy + dy
        at = lambda x: bd.Pos(sx + x, y, SCREW_Z) * bd.Rot(0, 90, 0)
        b -= at(0) * bd.Cylinder(1.1, 40)
        b -= at(M2_HEAD - 10) * bd.Cylinder(2.1, 20)                                   # head, flush
        end = y + s * 20
        b -= box(sx + M2_NUT, sx + M2_NUT + 1.9, *sorted((y - s * (2.25 if s > 0 else 2.45), end)), SCREW_Z - 2.2, SCREW_Z + 2.2)  # nut, slides in: room for its corners, the screw centres it
        if s > 0:                                                                      # upper screw: open slot, no room for a wall
            b -= box(sx - 20, sx + 20, y, end, SCREW_Z - 1.1, SCREW_Z + 1.1)
            b -= box(sx - 20, sx + M2_HEAD, y, end, SCREW_Z - 2.1, SCREW_Z + 2.1)
    return b


def bracket_body(ax, arm, name):
    """Plate behind the board, arm (points in plane axes), left half of the clamp."""
    sx, sy = ax.spacer
    b = prism(arm, SHIM, CLAMP_TOP) + box(sx - CLAMP_L, sx - CLAMP_GAP / 2, sy + CLAMP_Y0, sy + CLAMP_Y1, SHIM, CLAMP_TOP)
    return finish_bracket(plate_body() + bd.Rot(0, 0, -ax.a) * clamp_cuts(ax, b), name)


def ra_bracket_body():
    sx, sy = RA.spacer
    x0, x1, y = sx - CLAMP_L, sx - CLAMP_GAP / 2, sy + CLAMP_Y0
    return bracket_body(RA, [(x0, y + 1), (2.0, 21), (2.0, 15), (12.8, 15), (12.8, 28), (x1, y), (x1, y + 1)], "RA sensor bracket")


def dec_bracket_body():
    sx, sy = DEC.spacer
    x0, x1, y = sx - CLAMP_L, sx - CLAMP_GAP / 2, sy + CLAMP_Y0
    return bracket_body(DEC, [(x0, y + 1), (x0, 23.5), (0.5, 20.5), (0.5, 15), (13.4, 12), (13.4, 31), (x1, y), (x1, y + 1)], "DEC sensor bracket")


def clamp_bar_body(ax):
    """Loose half of the clamp, with the two nuts. The same part on both axes."""
    sx, sy = ax.spacer
    b = clamp_cuts(ax, box(sx + CLAMP_GAP / 2, sx + CLAMP_R, sy + CLAMP_Y0, sy + CLAMP_Y1, SHIM, CLAMP_TOP))
    b -= prism([(sx + 3.1, sy - 9), (sx + 9, sy - 9), (sx + 9, sy - 5.6), (sx + 5.9, sy - 5.6), (sx + 3.1, sy - 7.9)], 6.3, 30)   # bearing of the brake shaft
    b -= box(sx + 5.4, sx + 9, sy - 9, sy + 9, 6.8, 30)               # nut of the brake unit, when the bar goes in (RA)
    b = bd.Rot(0, 0, -ax.a) * b
    b.label, b.color = "Clamp bar", WHITE
    return b


# ---- parts that are bought or that belong to other kits: only for the pictures and the checks ---------
def screws_body(ax):
    """Clamp screws and nuts: head, shank, nut. Local axes."""
    (sx, sy), out = ax.spacer, []
    for dy in (M2_LOW, M2_HIGH):
        at = lambda x: bd.Pos(sx + x, sy + dy, SCREW_Z) * bd.Rot(0, 90, 0)
        out.append(at(M2_HEAD - 1) * bd.Cylinder(1.9, 2) + at(M2_HEAD + 5) * bd.Cylinder(1.0, 10) + at(M2_NUT + 0.95) * bd.extrude(bd.RegularPolygon(2.0, 6, major_radius=False, rotation=30), 0.8, both=True))
    out = [bd.Rot(0, 0, -ax.a) * k for k in out]
    for y, v in HOLES:                                                # M2x5 socket screws of the board
        at = lambda r: bd.Pos(r, y, SHIM + v) * bd.Rot(0, 90, 0)
        out.append(at(BOARD_R - 1) * bd.Cylinder(1.9, 2) + at(BOARD_R + 2.5) * bd.Cylinder(1.0, 5))
    for k in out: k.label, k.color = "Screw", "#8c9197"
    return out


def board_body():
    """Envelope of the sensor board: laminate, sensor, connector with its plug. Local axes."""
    r = BOARD_R
    pcb = box(r, r + PCB_T, PCB_Y0, PCB_Y1, SHIM, SHIM + PCB_H)
    for y, v in HOLES:
        pcb -= bd.Pos(r, y, SHIM + v) * bd.Rot(0, 90, 0) * bd.Cylinder(1.1, 8)
    fork = box(r - FORK_H, r, -FORK_W / 2, FORK_W / 2, CENTRE - FORK_L / 2, CENTRE + FORK_L / 2)
    fork -= box(r - FORK_H - 1, r - FORK_H + SLOT_D, -5, 5, CENTRE - SLOT / 2, CENTRE + SLOT / 2)
    plug = box(r - PLUG_H, r, PLUG_Y0, PLUG_Y1, SHIM + PLUG_V0, SHIM + PLUG_V1)
    pcb.label, pcb.color = "Sensor board", GREEN
    fork.label, fork.color = "Sensor TCPT1300X01", BLACK
    plug.label, plug.color = "Connector JST SH", WHITE
    return pcb, fork, plug


def tube_end_body(ax, length=20):
    """End of the cable tube (Power or Saddle kit), with its notches. Local axes."""
    t = cyl(ax.tube_od / 2, TUBE_END - length, TUBE_END) - cyl(ax.tube_id / 2, -90, 90)
    for a in ((ax.notch,) if ax is RA else (ax.notch, ax.notch + 180)):
        t -= bd.Rot(0, 0, a - ax.a) * box(0, 20, -NOTCH_W / 2, NOTCH_W / 2, TUBE_END - NOTCH_D, TUBE_END + 1)
    t.label, t.color = "Cable tube (Power or Saddle kit)", ORANGE
    return t


# ---- models ---------------------------------------------------------------------------------------
@model
def ra_flag():
    return flag_body(RA, "RA flag")


@model
def dec_flag():
    return flag_body(DEC, "DEC flag")


@model
def ra_bracket():
    return ra_bracket_body()


@model
def dec_bracket():
    return dec_bracket_body()


@model
def clamp_bar():
    b = bd.Pos(-RA.spacer[0], -RA.spacer[1], -SHIM) * bd.Rot(0, 0, RA.a) * clamp_bar_body(RA)
    b.label, b.color = "Clamp bar", WHITE
    return b


@model
def gauge():
    b = box(0, 45, 0, 6, 0, SHIM) + box(30, 45, 0, 6, 0, GAUGE)
    b.label, b.color = "Gauge 0.6 - 1.6 mm", ORANGE
    return b


def axis_parts(ax):
    ra = ax is RA
    return [ra_bracket_body() if ra else dec_bracket_body(), flag_body(ax, "RA flag" if ra else "DEC flag"),
            clamp_bar_body(ax), *board_body(), *screws_body(ax), tube_end_body(ax)]


@model
def kit():
    """Everything in place on the mount, both axes at home. The tube ends are shown, they belong to the Power and Saddle kits."""
    groups = [bd.Compound(label=n, children=[f * p for p in axis_parts(ax)]) for ax, f, n in ((RA, RA_FRAME, "RA homing"), (DEC, DEC_FRAME, "DEC homing"))]
    return bd.Compound(label="HEMY Homing kit", children=groups)


if __name__ == "__main__":
    for m in (ra_flag, dec_flag, ra_bracket, dec_bracket, clamp_bar, gauge, kit):
        m()
