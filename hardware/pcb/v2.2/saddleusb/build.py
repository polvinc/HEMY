#!/usr/bin/env python3
"""Rebuild the saddle USB-C board (kit v2.2) from scratch.

PROTOTYPE: this board has never been made or tested.

Run with the Python shipped with KiCad 10 (it holds the pcbnew module):
  KICAD_CONFIG_HOME=/some/empty/folder \
  /Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3 build.py

All positions below are in SADDLE AXES, in mm: x = 0 on the connector axis,
y = -50 on the outer face of the drawer, y grows towards the rear.
KiCad's y axis points down, so K() converts: X = 100 + x, Y = 50 - y.
"""
import json, math, os
import pcbnew
from pcbnew import F_Cu, B_Cu, F_SilkS, B_SilkS, F_Fab, F_Mask, B_Mask, F_CrtYd, B_CrtYd, Edge_Cuts

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "saddleusb"
PCB = os.path.join(HERE, NAME + ".kicad_pcb")
LIBROOT = os.environ.get("KICAD10_FOOTPRINT_DIR",
                         "/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints")
KICAD_CLI = os.environ.get("KICAD_CLI", "/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli")
OWNLIB = os.path.join(HERE, NAME + ".pretty")
OX, OY = 100.0, 50.0
mm = pcbnew.FromMM


def K(x, y):
    return pcbnew.VECTOR2I(mm(round(OX + x, 6)), mm(round(OY - y, 6)))


for ext in (".kicad_pcb", ".kicad_pro", ".kicad_prl"):
    p = os.path.join(HERE, NAME + ext)
    if os.path.exists(p):
        os.remove(p)
board = pcbnew.NewBoard(PCB)
board.SetCopperLayerCount(2)

# ---------------------------------------------------------------- design rules
ds = board.GetDesignSettings()
ds.SetBoardThickness(mm(1.0))
ds.m_TrackMinWidth = mm(0.2)
ds.m_MinClearance = mm(0.2)
ds.m_CopperEdgeClearance = mm(0.3)
ds.m_HoleClearance = mm(0.2)
ds.m_HoleToHoleMin = mm(0.25)
ds.m_ViasMinSize = mm(0.5)
ds.m_ViasMinAnnularWidth = mm(0.1)
ds.m_MinThroughDrill = mm(0.3)
ds.m_MinSilkTextHeight = mm(0.8)
ds.m_MinSilkTextThickness = mm(0.1)
ds.m_SilkClearance = mm(0.0)
ds.SetAuxOrigin(K(-12, -48.6))      # origin of Gerber and drill files: front left corner

# ---------------------------------------------------------------- nets
NETS = {}
for n in ("GND", "VBUS_C", "VUSB", "D+", "D-", "CC1", "CC2", "BRAID"):
    ni = pcbnew.NETINFO_ITEM(board, n)
    board.Add(ni)
    NETS[n] = ni

# ---------------------------------------------------------------- outline
# Body 24 x 14.4 and tongue 10.4 wide. A half round relief (radius 1.0) at each inner corner lets a
# 2 mm router bit leave no fillet, which would touch the pocket of the drawer.
T, YF, YB, YR, X = 5.2, -48.6, -45.4, -31.0, 12.0
def edge_line(a, b):
    s = pcbnew.PCB_SHAPE(board, pcbnew.SHAPE_T_SEGMENT)
    s.SetStart(K(*a)); s.SetEnd(K(*b)); s.SetLayer(Edge_Cuts); s.SetWidth(mm(0.05)); board.Add(s)
def edge_arc(a, m, b):
    s = pcbnew.PCB_SHAPE(board, pcbnew.SHAPE_T_ARC)
    s.SetArcGeometry(K(*a), K(*m), K(*b)); s.SetLayer(Edge_Cuts); s.SetWidth(mm(0.05)); board.Add(s)
edge_line((-T, YF), (T, YF)); edge_line((T, YF), (T, YB))
edge_arc((T, YB), (T + 1, YB + 1), (T + 2, YB))
edge_line((T + 2, YB), (X, YB)); edge_line((X, YB), (X, YR)); edge_line((X, YR), (-X, YR))
edge_line((-X, YR), (-X, YB)); edge_line((-X, YB), (-T - 2, YB))
edge_arc((-T - 2, YB), (-T - 1, YB + 1), (-T, YB)); edge_line((-T, YB), (-T, YF))

# ---------------------------------------------------------------- own footprints
def text(parent, s, at, layer, size=0.8, th=0.12, just=None, mirror=False, angle=0):
    t = pcbnew.PCB_TEXT(parent, pcbnew.PCB_TEXT_T) if hasattr(pcbnew, "PCB_TEXT_T") else pcbnew.PCB_TEXT(parent)
    t.SetText(s); t.SetPosition(K(*at)); t.SetLayer(layer)
    t.SetTextSize(pcbnew.VECTOR2I(mm(size), mm(size))); t.SetTextThickness(mm(th))
    if just == "left": t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT)
    if just == "right": t.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_RIGHT)
    t.SetMirrored(mirror)
    if angle: t.SetTextAngleDegrees(angle)
    return t

def own_fp(name, descr):
    fp = pcbnew.FOOTPRINT(None)
    fp.SetFPID(pcbnew.LIB_ID(NAME, name)); fp.SetLibDescription(descr)
    fp.Reference().SetLayer(F_Fab); fp.Value().SetLayer(F_Fab)
    for f in (fp.Reference(), fp.Value()):
        f.SetTextSize(pcbnew.VECTOR2I(mm(0.8), mm(0.8))); f.SetTextThickness(mm(0.12))
    fp.Reference().SetPosition(pcbnew.VECTOR2I(0, 0)); fp.Value().SetPosition(pcbnew.VECTOR2I(0, mm(1.8)))
    return fp
def circle(fp, layer, r, w):
    s = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_CIRCLE)
    s.SetCenter(pcbnew.VECTOR2I(0, 0)); s.SetEnd(pcbnew.VECTOR2I(mm(r), 0)); s.SetLayer(layer); s.SetWidth(mm(w)); fp.Add(s)

def wire_pad():
    fp = own_fp("WirePad_D1.4mm_Drill0.9mm", "Solder pad for one 28 AWG wire, hole 0.9 mm, copper 1.4 mm")
    p = pcbnew.PAD(fp); p.SetNumber("1"); p.SetAttribute(pcbnew.PAD_ATTRIB_PTH)
    p.SetShape(pcbnew.PAD_SHAPE_CIRCLE); p.SetSize(pcbnew.VECTOR2I(mm(1.4), mm(1.4)))
    p.SetDrillSize(pcbnew.VECTOR2I(mm(0.9), mm(0.9))); p.SetLayerSet(p.PTHMask()); fp.Add(p)
    circle(fp, F_CrtYd, 0.85, 0.05); fp.SetAttributes(pcbnew.FP_THROUGH_HOLE | pcbnew.FP_EXCLUDE_FROM_BOM | pcbnew.FP_EXCLUDE_FROM_POS_FILES)
    return fp
def screw_hole():
    fp = own_fp("MountingHole_2.3mm_M2", "Unplated hole 2.3 mm for an M2 screw, no copper; courtyard 5.5 mm: room for a 5 mm washer")
    p = pcbnew.PAD(fp); p.SetNumber(""); p.SetAttribute(pcbnew.PAD_ATTRIB_NPTH)
    p.SetShape(pcbnew.PAD_SHAPE_CIRCLE); p.SetSize(pcbnew.VECTOR2I(mm(2.3), mm(2.3)))
    p.SetDrillSize(pcbnew.VECTOR2I(mm(2.3), mm(2.3))); p.SetLayerSet(p.UnplatedHoleMask()); fp.Add(p)
    circle(fp, F_CrtYd, 2.75, 0.05); circle(fp, F_Fab, 2.0, 0.1)
    fp.SetAttributes(pcbnew.FP_EXCLUDE_FROM_BOM | pcbnew.FP_EXCLUDE_FROM_POS_FILES)
    return fp

def link_0603():
    """R_0603 of the KiCad library, plus a note that the fitted 0 ohm part joins pads 1 and 2."""
    src = open(os.path.join(LIBROOT, "Resistor_SMD.pretty", "R_0603_1608Metric.kicad_mod")).read()
    src = src.replace('(footprint "R_0603_1608Metric"', '(footprint "R_0603_1608Metric_0ohm_link"', 1)
    src = src.replace("(duplicate_pad_numbers_are_jumpers no)", '(duplicate_pad_numbers_are_jumpers no)\n\t(jumper_pad_groups ("1" "2"))', 1)
    assert "jumper_pad_groups" in src
    open(os.path.join(OWNLIB, "R_0603_1608Metric_0ohm_link.kicad_mod"), "w").write(src)

os.makedirs(OWNLIB, exist_ok=True)
for f in os.listdir(OWNLIB):
    if f.endswith(".kicad_mod"): os.remove(os.path.join(OWNLIB, f))
io = pcbnew.PCB_IO_KICAD_SEXPR()
for f in (wire_pad(), screw_hole()):
    io.FootprintSave(OWNLIB, f)
link_0603()

LIBS = ("Connector_USB", "Package_TO_SOT_SMD", "Diode_SMD", "Resistor_SMD", "Capacitor_SMD", "Jumper")
with open(os.path.join(HERE, "fp-lib-table"), "w") as f:
    f.write("(fp_lib_table\n  (version 7)\n")
    f.write(f'  (lib (name "{NAME}")(type "KiCad")(uri "${{KIPRJMOD}}/{NAME}.pretty")(options "")(descr ""))\n')
    for l in LIBS:
        f.write(f'  (lib (name "{l}")(type "KiCad")(uri "${{KICAD10_FOOTPRINT_DIR}}/{l}.pretty")(options "")(descr ""))\n')
    f.write(")\n")

# ---------------------------------------------------------------- parts
R06, C06 = ("Resistor_SMD", "R_0603_1608Metric"), ("Capacitor_SMD", "C_0603_1608Metric")
WP, MH = (NAME, "WirePad_D1.4mm_Drill0.9mm"), (NAME, "MountingHole_2.3mm_M2")
LK = (NAME, "R_0603_1608Metric_0ohm_link")
# ref: footprint, value, x, y, angle, {pad: net}, reference text position (None = hidden on silkscreen)
PARTS = {
    "J1": (("Connector_USB", "USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal"), "USB4105-GF-A", 0, -45.025, 0,
           {"A1": "GND", "A12": "GND", "B1": "GND", "B12": "GND", "SH": "GND",
            "A4": "VBUS_C", "A9": "VBUS_C", "B4": "VBUS_C", "B9": "VBUS_C",
            "A5": "CC1", "B5": "CC2", "A6": "D+", "B6": "D+", "A7": "D-", "B7": "D-", "A8": None, "B8": None}, (-6.3, -43.9)),
    "U1": (("Package_TO_SOT_SMD", "SOT-23-6"), "USBLC6-2SC6", 0, -38.2, -90,
           {"1": "D+", "6": "D+", "3": "D-", "4": "D-", "2": "GND", "5": "VUSB"}, (-2.55, -38.05)),
    "R1": (R06, "5.1k 1%", -3.6, -39.2, 180, {"1": "CC1", "2": "GND"}, (-4.6, -38.05)),
    "R2": (R06, "5.1k 1%", 6.2, -39.2, 0, {"1": "CC2", "2": "GND"}, (6.2, -38.05)),
    "R3": (R06, "1k", 6.1, -42.5, -90, {"1": "VBUS_C", "2": "GND"}, (6.1, -40.5)),
    "R4": (LK, "0R link", 3.2, -38.2, 0, {"1": "VUSB", "2": "VUSB"}, (2.85, -36.5)),
    "D1": (("Diode_SMD", "D_SOD-523"), "PMEG2010AEB", 8.95, -40.25, 180, {"1": "VUSB", "2": "VBUS_C"}, (8.95, -39.05)),
    "JP1": (("Jumper", "SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm"), "open", 8.95, -42.5, 0,
            {"1": "VBUS_C", "2": "VUSB"}, (8.95, -44.2)),
    "C1": (C06, "1uF 25V", 5.6, -36.7, 0, {"1": "VUSB", "2": "GND"}, (5.6, -35.5)),
    "C2": (C06, "10nF", -8.0, -42.3, 0, {"1": "BRAID", "2": "GND"}, (-8.0, -43.6)),
    "P1": (WP, "BRAID", -10.4, -40, 0, {"1": "BRAID"}, None),
    "P2": (WP, "GND", -10.4, -38, 0, {"1": "GND"}, None),
    "P3": (WP, "D+", -10.4, -36, 0, {"1": "D+"}, None),
    "P4": (WP, "D-", -10.4, -34, 0, {"1": "D-"}, None),
    "P5": (WP, "VUSB", -10.4, -32, 0, {"1": "VUSB"}, None),
    "H1": (MH, "M2", -4, -33, 0, {}, None),
    "H2": (MH, "M2", 10, -33, 0, {}, None),
}
for ref, ((lib, name), value, x, y, ang, nets, tpos) in PARTS.items():
    fp = pcbnew.FootprintLoad(OWNLIB if lib == NAME else os.path.join(LIBROOT, lib + ".pretty"), name)
    assert fp, (lib, name)
    fp.SetFPID(pcbnew.LIB_ID(lib, name)); fp.SetReference(ref); fp.SetValue(value)
    board.Add(fp)
    fp.SetPosition(K(x, y)); fp.SetOrientationDegrees(ang)
    seen = set()
    for p in fp.Pads():
        n = p.GetNumber()
        if not n: continue
        assert n in nets, (ref, n)
        seen.add(n)
        if nets[n]: p.SetNet(NETS[nets[n]])
        # The narrow GND contacts get a 0.4 mm track to the shell slot instead of a cramped thermal cross
        if ref == "J1" and n in ("A1", "A12", "B1", "B12"): p.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_NONE)
    assert seen == set(nets), (ref, seen ^ set(nets))
    r = fp.Reference()
    if tpos:
        r.SetLayer(F_SilkS); r.SetPosition(K(*tpos)); r.SetTextAngleDegrees(0)
        r.SetTextSize(pcbnew.VECTOR2I(mm(0.8), mm(0.8))); r.SetTextThickness(mm(0.12))
    else:
        r.SetLayer(F_Fab)

# ---------------------------------------------------------------- tracks (all on the top side)
def track(net, w, *pts):
    for a, b in zip(pts, pts[1:]):
        t = pcbnew.PCB_TRACK(board); t.SetStart(K(*a)); t.SetEnd(K(*b)); t.SetWidth(mm(w))
        t.SetLayer(F_Cu); t.SetNet(NETS[net]); board.Add(t)
def via(x, y, d=0.6, h=0.3):
    v = pcbnew.PCB_VIA(board); v.SetPosition(K(x, y)); v.SetWidth(mm(d)); v.SetDrill(mm(h))
    v.SetNet(NETS["GND"]); board.Add(v)
YP = -41.345                                   # centre line of the J1 contact pads

# D+: A6 and B6 joined under the plastic rear part of J1, then U1 pin 6, round R4, U1 pin 1, P3
track("D+", 0.2, (-0.25, YP), (-0.25, -42.22), (0.75, -42.22), (0.75, YP))
track("D+", 0.2, (0.75, YP), (0.75, -40.47), (0.95, -40.27), (0.95, -39.3375))
track("D+", 0.3, (0.95, -39.3375), (1.2375, -39.05), (3.0, -39.05), (3.2, -38.85), (3.2, -37.3625), (2.9, -37.0625), (0.95, -37.0625))
track("D+", 0.4, (0.95, -37.0625), (0.95, -36.3), (0.65, -36.0), (-1.5, -36.0), (-2.0625, -36.5625), (-8.9, -36.5625), (-9.4625, -36.0), (-10.4, -36.0))
# D-: B7 and A7 joined behind the contacts, then U1 pin 4, pin 3, P4 (passes between P2 and P3)
track("D-", 0.2, (-0.75, YP), (-0.75, -40.47), (0.25, -40.47), (0.25, YP))
track("D-", 0.2, (-0.75, -40.47), (-0.95, -40.27), (-0.95, -39.3375))
track("D-", 0.3, (-0.95, -39.3375), (-0.95, -37.1625))
track("D-", 0.4, (-0.95, -37.1625), (-8.7, -37.1625))
track("D-", 0.2, (-8.7, -37.1625), (-9.1, -37.1625), (-9.2625, -37.0), (-11.2, -37.0), (-11.5, -36.7), (-11.5, -34.3), (-11.2, -34.0), (-10.4, -34.0))
# CC1 and CC2, one resistor each
track("CC1", 0.2, (-1.25, YP), (-1.25, -40.6), (-2.65, -39.2), (-2.775, -39.2))
track("CC2", 0.2, (1.75, YP), (1.75, -40.1), (2.2, -39.65), (4.925, -39.65), (5.375, -39.2))
# VBUS_C: both contact pairs joined under the plastic rear part of J1 (in front of the shell edge at y = -42.89)
track("VBUS_C", 0.25, (-2.225, YP), (-2.225, -42.42), (-2.0, -42.645), (2.0, -42.645), (2.225, -42.42), (2.225, YP))
track("VBUS_C", 0.5, (2.4, YP), (2.4, -40.25), (8.25, -40.25), (8.25, -42.5))
track("VBUS_C", 0.5, (6.1, -40.25), (6.1, -41.675))
# VUSB
track("VUSB", 0.5, (9.65, -42.5), (9.65, -36.9), (8.05, -35.3), (4.025, -35.3))   # passes outside the washer of H2
track("VUSB", 0.4, (4.025, -35.3), (-1.72, -35.3), (-2.38, -35.96), (-5.34, -35.96), (-9.3, -32.0), (-10.4, -32.0))
track("VUSB", 0.4, (4.025, -35.3), (4.025, -38.2))
track("VUSB", 0.4, (4.025, -36.7), (4.825, -36.7))
track("VUSB", 0.3, (2.375, -38.2), (0.45, -38.2), (0, -38.65), (0, -39.3375))
# BRAID
track("BRAID", 0.6, (-10.4, -40.0), (-10.4, -41.2), (-9.3, -42.3), (-8.775, -42.3))
# GND: contact pads tied to the shell slots, short links to the plane
track("GND", 0.4, (-3.2, YP), (-4.32, YP)); track("GND", 0.4, (3.2, YP), (4.32, YP))
track("GND", 0.3, (0, -37.0625), (0, -37.7), (-0.3, -38.0)); via(-0.3, -38.0, 0.5, 0.3)
track("GND", 0.4, (-3.2, YP), (-3.2, -40.3)); via(-3.2, -40.3)
track("GND", 0.4, (-4.425, -39.2), (-5.6, -39.2)); via(-5.6, -39.2)
track("GND", 0.4, (7.025, -39.2), (7.9, -38.3)); via(7.9, -38.3)
track("GND", 0.4, (6.375, -36.7), (7.4, -36.7)); via(7.4, -36.7)
track("GND", 0.4, (6.1, -43.325), (6.725, -43.95), (6.9, -43.95)); via(6.9, -43.95)
track("GND", 0.4, (-7.225, -42.3), (-6.1, -42.3)); via(-6.1, -42.3)
for v in ((-6.2, -38.1), (11.3, -44.7), (11.3, -37.0), (11.3, -42.2), (-11.3, -44.7), (-11.3, -42.0), (-7.9, -44.7),
          (-1.0, -32.0), (-1.0, -33.9), (7.0, -32.0), (7.0, -34.0), (-3.0, -47.9), (0, -47.9), (3.0, -47.9)):
    via(*v)

# ---------------------------------------------------------------- no copper under the M2 screw heads
# These two screws also go through the 12 V board. Their head, nut or washer must never reach the USB ground.
# A 5.0 mm washer shifted by the play of the screw in its hole (0.15 mm) covers a radius of 2.65 mm.
def keepout(x, y, r, layer):
    z = pcbnew.ZONE(board); z.SetIsRuleArea(True); z.SetLayer(layer)
    z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True); z.SetDoNotAllowPads(False)
    z.SetDoNotAllowZoneFills(True); z.SetDoNotAllowFootprints(False)
    pts = pcbnew.VECTOR_VECTOR2I()
    for i in range(48):
        a = 2 * math.pi * i / 48
        pts.append(K(x + r * math.cos(a), y + r * math.sin(a)))
    z.AddPolygon(pts); z.SetZoneName("screw head"); board.Add(z)
for hx, hy in ((-4, -33), (10, -33)):
    keepout(hx, hy, 2.75, F_Cu)
    keepout(hx, hy, 1.75, B_Cu)

# ---------------------------------------------------------------- ground copper on both sides
def gnd_zone(layer):
    e = 0.4                                    # copper stays 0.4 mm inside the edge
    z = pcbnew.ZONE(board); z.SetLayer(layer); z.SetNet(NETS["GND"])
    pts = pcbnew.VECTOR_VECTOR2I()
    r = 1.0 + e
    right = [(T - e, YF + e), (T - e, YB)]
    for i in range(1, 16):                     # around the half round relief
        a = math.pi - math.pi * i / 16
        right.append((T + 1 + r * math.cos(a), YB + r * math.sin(a)))
    right = [q for q in right if q[1] > YB + e + 0.02 or q[0] < T - e + 1e-6]
    right.append((T + 1 + math.sqrt(r * r - e * e), YB + e))
    right += [(X - e, YB + e), (X - e, YR - e)]
    left = [(-a, b) for a, b in reversed(right)]
    for q in right + left: pts.append(K(*q))
    z.AddPolygon(pts)
    z.SetLocalClearance(mm(0.25)); z.SetMinThickness(mm(0.2))
    z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)
    z.SetThermalReliefGap(mm(0.25)); z.SetThermalReliefSpokeWidth(mm(0.35))
    z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
    z.SetZoneName("GND " + board.GetLayerName(layer)); board.Add(z)
gnd_zone(F_Cu); gnd_zone(B_Cu)

# ---------------------------------------------------------------- silkscreen
for s, y in (("BRAID", -40.15), ("GND", -38), ("D+", -36), ("D-", -34), ("+5V", -32)):
    board.Add(text(board, s, (-9.35, y), F_SilkS, just="left"))
for s, y in (("SADDLE USB", -32.0), ("HEMY v2.x", -33.15), ("- prototype", -34.3)):
    board.Add(text(board, s, (3.0, y), F_SilkS))
board.Add(text(board, "K", (11.05, -40.25), F_SilkS))
for s, x, y in (("SADDLE USB-C  rev A", -0.5, -35.5), ("HEMY v2.x - prototype", -0.5, -36.8),
             ("NOT TESTED", 3.8, -38.05), ("5 V ONLY, NO 12 V", 1.0, -39.3)):
    board.Add(text(board, s, (x, y), B_SilkS, mirror=True))
for s, y in (("P1", -40), ("P2", -38), ("P3", -36), ("P4", -34), ("P5", -32)):
    board.Add(text(board, s, (-9.35, y), B_SilkS, mirror=True, just="right"))

# ---------------------------------------------------------------- title block, fill, save
tb = board.GetTitleBlock()
tb.SetTitle("Saddle USB-C board, kit v2.2"); tb.SetRevision("A"); tb.SetDate("2026-12-23")
tb.SetComment(0, "PROTOTYPE: never made, never tested")
board.BuildConnectivity()
pcbnew.SaveBoard(PCB, board)
with open(os.path.join(HERE, NAME + ".kicad_dru"), "w") as f:
    f.write("""(version 1)
# The maker's own land pattern (GCT USB4105 drawing, rev B4) leaves 0.194 mm between the GND contact
# pads (A1/B12, A12/B1) and the plastic peg holes. Everywhere else the limit stays at 0.20 mm.
(rule "USB4105 land pattern"
  (condition "A.memberOfFootprint('J1') && B.memberOfFootprint('J1')")
  (constraint hole_clearance (min 0.19mm)))
""")
# Turn on the checks that KiCad ignores by default, so that "all severities" means every check
pro = os.path.join(HERE, NAME + ".kicad_pro")
cfg = json.load(open(pro))
sev = cfg["board"]["design_settings"]["rule_severities"]
for k in sev:
    if sev[k] == "ignore": sev[k] = "warning"
json.dump(cfg, open(pro, "w"), indent=2)
# kicad-cli fills the zones: it applies every rule, including the clearance to the unplated holes
import subprocess
subprocess.run([KICAD_CLI, "pcb", "drc", "--severity-all", "--refill-zones", "--save-board",
                "-o", os.path.join(HERE, "drc-report.txt"), PCB], check=True, stdout=subprocess.DEVNULL,
               env=dict(os.environ, KICAD10_FOOTPRINT_DIR=LIBROOT))
print("saved", PCB)
