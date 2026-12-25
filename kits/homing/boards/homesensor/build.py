#!/usr/bin/env python3
"""Rebuild the home sensor board (kit v2.5) from scratch: two identical boards, one per axis, in one break-apart panel.

PROTOTYPE: this board has never been made or tested.

Run with the Python shipped with KiCad 10 (it holds the pcbnew module): see export.sh.
Positions are in mm from the lower left corner of the board, seen from the component side: u to the
right, v up. On the mount, the component side faces the axis and v goes away from the 70-tooth pulley.
The second board of the panel is the first one turned by half a turn: the two upper edges face each other. Its parts
have the same numbers plus 10 (U1 and U11), its nets end with _2.
"""
import json, math, os, shutil, subprocess
import pcbnew
from pcbnew import F_Cu, B_Cu, F_SilkS, B_SilkS, F_Fab, F_CrtYd, F_Mask, F_Paste, Edge_Cuts

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "homesensor"
PCB = os.path.join(HERE, NAME + ".kicad_pcb")
LIB = os.environ.get("KICAD10_FOOTPRINT_DIR", "/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints")
W, H, GAP = 24.0, 8.6, 2.0          # one board, and the slot between the two
TABS = ((0.0, 5.0), (19.0, 24.0))   # bridges between the boards, with break-off holes: JLCPCB asks for 5 mm at least
FORK = (10.0, 3.2)                  # centre of the sensor
HOLES = ((1.6, 5.6), (14.3, 5.6))   # M2
HEAD = 2.0                          # radius kept free of parts and copper round each hole: screw head 3.8
OX, OY = 100.0, 50.0
mm = pcbnew.FromMM


COPY = 0                            # 0 = first board, 1 = second board


def K(u, v):
    if COPY: u, v = W - u, 2 * H + GAP - v
    return pcbnew.VECTOR2I(mm(round(OX + u, 6)), mm(round(OY - v, 6)))


for ext in (".kicad_pcb", ".kicad_pro", ".kicad_prl"):
    p = os.path.join(HERE, NAME + ext)
    if os.path.exists(p):
        os.remove(p)
board = pcbnew.NewBoard(PCB)
board.SetCopperLayerCount(2)
ds = board.GetDesignSettings()
ds.SetBoardThickness(mm(1.6))
ds.m_TrackMinWidth = mm(0.2)
ds.m_MinClearance = mm(0.2)
ds.m_CopperEdgeClearance = mm(0.2)
ds.m_HoleClearance = mm(0.2)
ds.m_HoleToHoleMin = mm(0.25)
ds.m_ViasMinSize = mm(0.6)
ds.m_ViasMinAnnularWidth = mm(0.13)
ds.m_MinThroughDrill = mm(0.3)
ds.m_MinSilkTextHeight = mm(0.7)
ds.m_MinSilkTextThickness = mm(0.1)
ds.SetAuxOrigin(K(0, 0))

ALL = [{}, {}]
for k in (0, 1):
    for n in ("GND", "+5V", "LED_A", "SENSE", "BUF", "OUT", "IND_A"):
        ALL[k][n] = pcbnew.NETINFO_ITEM(board, n + ("_2" if k else ""))
        board.Add(ALL[k][n])
NETS = ALL[0]

# outline of the panel: outside rectangle, then the closed slot in the middle
(a0, a1), (b0, b1), T = TABS[0], TABS[1], H + GAP
for loop in (((0, 0), (W, 0), (W, T + H), (0, T + H)),
             ((a1, H), (b0, H), (b0, T), (a1, T))):
    for a, b in zip(loop, loop[1:] + loop[:1]):
        s = pcbnew.PCB_SHAPE(board, pcbnew.SHAPE_T_SEGMENT)
        s.SetStart(K(*a)); s.SetEnd(K(*b)); s.SetLayer(Edge_Cuts); s.SetWidth(mm(0.05)); board.Add(s)


def text(s, u, v, layer=F_SilkS, size=0.8, mirror=False, angle=0):
    t = pcbnew.PCB_TEXT(board)
    t.SetText(s); t.SetPosition(K(u, v)); t.SetLayer(layer)
    t.SetTextSize(pcbnew.VECTOR2I(mm(size), mm(size))); t.SetTextThickness(mm(0.15))
    t.SetMirrored(mirror)
    if angle or COPY: t.SetTextAngleDegrees(angle + 180 * COPY)
    board.Add(t)


def finish(fp, ref, value, nets, lcsc=None):
    if COPY: ref = ref[0] + str(int(ref[1:]) + 10)
    fp.SetReference(ref); fp.SetValue(value)
    fp.Reference().SetVisible(False); fp.Value().SetVisible(False)
    for p in fp.Pads():
        n = nets.get(p.GetNumber())
        if n: p.SetNet(NETS[n])
    if lcsc: fp.SetField("LCSC", lcsc); [f.SetVisible(False) for f in fp.GetFields() if f.GetName() == "LCSC"]
    board.Add(fp)
    return fp


def part(lib, name, ref, value, at, angle, nets, lcsc):
    fp = pcbnew.FootprintLoad(os.path.join(LIB, lib + ".pretty"), name)
    fp.SetFPID(pcbnew.LIB_ID(lib, name))
    fp.SetPosition(K(*at)); fp.SetOrientationDegrees(angle + 180 * COPY)
    return finish(fp, ref, value, nets, lcsc)


OWN = os.path.join(HERE, NAME + ".pretty"); shutil.rmtree(OWN, ignore_errors=True)
os.makedirs(OWN)
io = pcbnew.PCB_IO_KICAD_SEXPR()


def own(fp):
    """Save a footprint of this board in its own library, at the origin."""
    c = pcbnew.FOOTPRINT(fp); c.SetPosition(pcbnew.VECTOR2I(0, 0)); c.SetOrientationDegrees(0)
    io.FootprintSave(OWN, c)


for COPY in (0, 1):
    NETS = ALL[COPY]
    # ---- sensor: own footprint, from the Vishay drawing 6.541-5062.01-4. Local x = across the slot, emitter at x < 0.
    fp = pcbnew.FOOTPRINT(board)
    fp.SetFPID(pcbnew.LIB_ID(NAME, "TCPT1300X01")); fp.SetAttributes(pcbnew.FP_SMD)
    smd = pcbnew.LSET()
    for q in (F_Cu, F_Paste, F_Mask): smd.AddLayer(q)
    O = lambda x, y: pcbnew.VECTOR2I(mm(x), mm(y))
    # top view, y down: A (upper left), Cath (lower left), Coll (upper right), E (lower right); the two NC contacts have no pad
    # the two pads of the emitter are 0.1 mm shorter, to stay 0.35 mm from the edge of the board
    for num, x, y, l in (("A", -2.175, -1.4, 1.35), ("K", -2.175, 1.4, 1.35), ("C", 2.225, -1.4, 1.45), ("E", 2.225, 1.4, 1.45)):
        p = pcbnew.PAD(fp); p.SetNumber(num); p.SetAttribute(pcbnew.PAD_ATTRIB_SMD); p.SetShape(pcbnew.PAD_SHAPE_RECT)
        p.SetSize(O(l, 0.8)); p.SetPosition(O(x, y)); p.SetLayerSet(smd); fp.Add(p)
        if num == "K": p.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)      # too close to the edge for thermal spokes


    def fline(a, b, layer, w):
        s = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_SEGMENT)
        s.SetStart(O(*a)); s.SetEnd(O(*b)); s.SetLayer(layer); s.SetWidth(mm(w)); fp.Add(s)


    for r, layer, w in ((((-2.75, -2), (2.75, -2), (2.75, 2), (-2.75, 2)), F_Fab, 0.1), (((-3.0, -2.15), (3.0, -2.15), (3.0, 2.15), (-3.0, 2.15)), F_CrtYd, 0.05)):
        for i in range(4): fline(r[i], r[(i + 1) % 4], layer, w)
    fline((-2.6, -2.2), (2.75, -2.2), F_SilkS, 0.12); fline((-2.6, 2.2), (2.75, 2.2), F_SilkS, 0.12)
    own(fp)
    fp.SetPosition(K(*FORK)); fp.SetOrientationDegrees(90 + 180 * COPY)      # emitter at the bottom edge, detector on top
    finish(fp, "U1", "TCPT1300X01", {"A": "LED_A", "K": "GND", "C": "SENSE", "E": "GND"}, "C80426")

    part("Package_TO_SOT_SMD", "SOT-23-5", "U2", "SN74LVC1G17DBVR", (5.8, 6.1), 0, {"2": "SENSE", "3": "GND", "4": "BUF", "5": "+5V"}, "C7836")
    # connector: KiCad footprint, with a tighter outline so that the M2 screw may stand beside the contacts
    fp = pcbnew.FootprintLoad(os.path.join(LIB, "Connector_JST.pretty"), "JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal")
    fp.SetFPID(pcbnew.LIB_ID(NAME, "JST_SH_SM04B-SRSS-TB"))
    for g in [g for g in fp.GraphicalItems() if g.GetLayer() == F_CrtYd]: fp.Delete(g)
    c = [(-2.2, -3.0), (2.2, -3.0), (2.2, -1.2), (3.6, -1.2), (3.6, 3.0), (-3.6, 3.0), (-3.6, -1.2), (-2.2, -1.2)]
    for i in range(8): fline(c[i], c[(i + 1) % 8], F_CrtYd, 0.05)
    fp.SetPosition(K(20.0, 3.1)); fp.SetOrientationDegrees(180 + 180 * COPY)
    own(fp)
    finish(fp, "J1", "SM04B-SRSS-TB", {"1": "GND", "2": "+5V", "4": "OUT", "MP": "GND"}, "C160404")
    R, C, L = "R_0603_1608Metric", "C_0402_1005Metric", "LED_0603_1608Metric"
    part("Resistor_SMD", R, "R1", "390R", (5.0, 0.8), 0, {"1": "+5V", "2": "LED_A"}, "C23151")
    part("Resistor_SMD", R, "R2", "47k", (5.95, 3.45), 0, {"1": "+5V", "2": "SENSE"}, "C25819")
    part("Resistor_SMD", R, "R3", "100R", (13.75, 0.9), 0, {"1": "BUF", "2": "OUT"}, "C22775")
    part("Capacitor_SMD", C, "C1", "100nF", (5.2, 2.15), 0, {"1": "+5V", "2": "GND"}, "C1525")
    part("LED_SMD", L, "D1", "red", (1.6, 0.95), 180, {"1": "GND", "2": "IND_A"}, "C2286")
    part("Resistor_SMD", R, "R4", "1k", (1.6, 2.6), 180, {"1": "BUF", "2": "IND_A"}, "C21190")
    for i, h in enumerate(HOLES):
        fp = pcbnew.FOOTPRINT(board); fp.SetFPID(pcbnew.LIB_ID(NAME, "M2_hole"))
        fp.SetAttributes(pcbnew.FP_EXCLUDE_FROM_POS_FILES | pcbnew.FP_EXCLUDE_FROM_BOM)
        p = pcbnew.PAD(fp); p.SetAttribute(pcbnew.PAD_ATTRIB_NPTH); p.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
        p.SetSize(O(2.2, 2.2)); p.SetDrillSize(O(2.2, 2.2)); p.SetLayerSet(p.UnplatedHoleMask()); fp.Add(p)
        q = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_CIRCLE); q.SetCenter(O(0, 0)); q.SetEnd(O(HEAD, 0)); q.SetLayer(F_CrtYd); q.SetWidth(mm(0.05)); fp.Add(q)
        own(fp)
        fp.SetPosition(K(*h)); finish(fp, f"H{i + 1}", "M2", {})
        k = pcbnew.ZONE(board); k.SetIsRuleArea(True); k.SetDoNotAllowZoneFills(True)            # no copper area under the screw head
        k.SetDoNotAllowTracks(True); k.SetDoNotAllowVias(True); k.SetDoNotAllowPads(False); k.SetDoNotAllowFootprints(False)
        ls = pcbnew.LSET(); ls.AddLayer(F_Cu); ls.AddLayer(B_Cu); k.SetLayerSet(ls)
        o = k.Outline(); o.NewOutline()
        for a in range(24): o.Append(K(h[0] + HEAD * math.cos(math.pi * a / 12), h[1] + HEAD * math.sin(math.pi * a / 12)))
        board.Add(k)

    exec(open(os.path.join(HERE, "routes.py")).read())

    dot = pcbnew.PCB_SHAPE(board, pcbnew.SHAPE_T_CIRCLE)          # contact A of U1
    dot.SetCenter(K(7.3, 1.5)); dot.SetEnd(K(7.55, 1.5)); dot.SetLayer(F_SilkS); dot.SetFilled(True); dot.SetWidth(mm(0.05)); board.Add(dot)
    text("HEMY v2.5 HOME  rev B", 12.0, 7.5, B_SilkS, 1.0, True)
    text("5V!  1 GND  2 5V  4 OUT", 12.0, 1.4, B_SilkS, 1.0, True)
COPY = 0
for a, b in TABS:                                                 # break-off holes, on the edge line of each board
    for v in (H, H + GAP):
        for i in range(6):
            fp = pcbnew.FOOTPRINT(board); fp.SetFPID(pcbnew.LIB_ID(NAME, "break_hole")); fp.SetReference("X"); fp.Reference().SetVisible(False)
            fp.SetAttributes(pcbnew.FP_EXCLUDE_FROM_POS_FILES | pcbnew.FP_EXCLUDE_FROM_BOM | pcbnew.FP_BOARD_ONLY)
            p = pcbnew.PAD(fp); p.SetAttribute(pcbnew.PAD_ATTRIB_NPTH); p.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
            p.SetSize(O(0.5, 0.5)); p.SetDrillSize(O(0.5, 0.5)); p.SetLayerSet(p.UnplatedHoleMask()); fp.Add(p)
            q = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_CIRCLE); q.SetCenter(O(0, 0)); q.SetEnd(O(0.3, 0)); q.SetLayer(F_CrtYd); q.SetWidth(mm(0.05)); fp.Add(q)
            if (a, v, i) == (TABS[0][0], H, 0): own(fp)
            fp.SetPosition(K((a + b) / 2 + 0.8 * (i - 2.5), v)); board.Add(fp)
for i, h in enumerate(((22.3, 7.2), (1.7, 12.0))):                 # tooling holes for the assembly at JLCPCB: 1.152 mm, mask + 0.148 mm
    fp = pcbnew.FOOTPRINT(board); fp.SetFPID(pcbnew.LIB_ID(NAME, "tooling_hole")); fp.SetReference("X"); fp.Reference().SetVisible(False)
    fp.SetAttributes(pcbnew.FP_EXCLUDE_FROM_POS_FILES | pcbnew.FP_EXCLUDE_FROM_BOM | pcbnew.FP_BOARD_ONLY)
    p = pcbnew.PAD(fp); p.SetAttribute(pcbnew.PAD_ATTRIB_NPTH); p.SetShape(pcbnew.PAD_SHAPE_CIRCLE)
    p.SetSize(O(1.152, 1.152)); p.SetDrillSize(O(1.152, 1.152)); p.SetLocalSolderMaskMargin(mm(0.148)); p.SetLayerSet(p.UnplatedHoleMask()); fp.Add(p)
    q = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_CIRCLE); q.SetCenter(O(0, 0)); q.SetEnd(O(0.8, 0)); q.SetLayer(F_CrtYd); q.SetWidth(mm(0.05)); fp.Add(q)
    if i == 0: own(fp)
    fp.SetPosition(K(*h)); board.Add(fp)
board.BuildConnectivity()
pcbnew.SaveBoard(PCB, board)
# Turn on the checks that KiCad ignores by default, so that "all severities" means every check
pro = os.path.join(HERE, NAME + ".kicad_pro")
cfg = json.load(open(pro)); sev = cfg["board"]["design_settings"]["rule_severities"]
for k in sev:
    if sev[k] == "ignore": sev[k] = "warning"
json.dump(cfg, open(pro, "w"), indent=2)
# kicad-cli fills the ground areas: it applies every rule, including the clearance to the unplated holes
subprocess.run([os.environ.get("KICAD_CLI", "/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"), "pcb", "drc", "--severity-all",
                "--refill-zones", "--save-board", "-o", os.path.join(HERE, "drc-report.txt"), PCB], check=True, stdout=subprocess.DEVNULL,
               env=dict(os.environ, KICAD10_FOOTPRINT_DIR=LIB))
print("parts", len(board.GetFootprints()), "saved", PCB)
