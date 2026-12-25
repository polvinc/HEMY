#!/usr/bin/env python3
"""Rebuild the link board (Saddle and Homing kits) from its schematic: linkboard.kicad_pcb.

PROTOTYPE: this board has never been made or tested.

Run with the Python shipped with KiCad 10 (it holds the pcbnew module): see export.sh.
Parts, nets and LCSC numbers come from linkboard.kicad_sch (read through linkboard.net, written by export.sh).
Positions are in mm in the axes of the Gerber files of the main board, seen from its component side: x to the right,
y up. FRONT = the side turned away from the main board (three connectors). BACK = the side that faces the main board
(plug for U13, connector to H1, all the other parts).
"""
import json, math, os, re, shutil, sys
import pcbnew
from pcbnew import F_Cu, B_Cu, F_SilkS, B_SilkS, F_Fab, F_CrtYd, F_Mask, F_Paste, Edge_Cuts

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "linkboard"
PCB = os.path.join(HERE, NAME + ".kicad_pcb")
LIB = os.environ.get("KICAD10_FOOTPRINT_DIR", "/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints")
OUTLINE = ((-6.2, -3.3), (21.0, -3.3), (21.0, -2.1), (25.4, -2.1), (25.4, -9.5), (15.5, -9.5), (15.5, -14.0), (-6.2, -14.0))
HOLE, HEAD = (23.0, -5.0), 3.1                 # M3 screw to the spacer C23, radius kept free round it
OX, OY = 106.2, 86.0                           # sheet position of (0, 0); the lower left corner is at 100, 100
mm = pcbnew.FromMM
O = lambda x, y: pcbnew.VECTOR2I(mm(x), mm(y))
K = lambda x, y: pcbnew.VECTOR2I(mm(round(OX + x, 6)), mm(round(OY - y, 6)))

exec(open(os.path.join(HERE, "placement.py")).read())      # PLACE = {reference: (side, x, y, angle)}
TEXTS = (("USB", 0.1, -4.2), ("<RA", 7.35, -7.3), ("DEC", 11.35, -7.3), ("OFF", 12.0, -4.1), ("HEMY", 17.3, -5.6), ("LINK A", 17.3, -7.4),
         ("JST", 13.7, -10.6, B_SilkS), ("=H1", 13.7, -12.2, B_SilkS), ("HEMY", 18.4, -5.7, B_SilkS), ("LINK A", 18.0, -8.4, B_SilkS))


def sexpr(t):
    out, st = [], []
    for q, w, b in re.findall(r'"((?:[^"\\]|\\.)*)"|([^\s()"]+)|([()])', t):
        if b == "(": st.append(out); n = []; out.append(n); out = n
        elif b == ")": out = st.pop()
        else: out.append(w or q)
    return out[0]


def netlist(path):
    g = lambda x, k: next((e for e in x if isinstance(e, list) and e[0] == k), None)
    d = sexpr(open(path, encoding="utf-8").read()); comp, pads = {}, {}
    for c in g(d, "components")[1:]:
        f = {q[1][1]: (q[2] if len(q) > 2 else "") for q in (g(c, "fields") or [])[1:]}
        comp[g(c, "ref")[1]] = dict(value=g(c, "value")[1], footprint=g(c, "footprint")[1], lcsc=f.get("LCSC", ""), sheet=f.get("Datasheet", ""), path="/" + g(c, "tstamps")[1])
    for n in g(d, "nets")[1:]:
        name = g(n, "name")[1]
        for e in n:
            if isinstance(e, list) and e[0] == "node": pads[(g(e, "ref")[1], g(e, "pin")[1])] = name
    return comp, pads


COMP, PADS = netlist(os.path.join(HERE, NAME + ".net"))

# ---- own footprints
OWN = os.path.join(HERE, NAME + ".pretty")


def shape(fp, pts, layer, w):
    for a, b in zip(pts, pts[1:] + pts[:1]):
        s = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_SEGMENT); s.SetStart(O(*a)); s.SetEnd(O(*b)); s.SetLayer(layer); s.SetWidth(mm(w)); fp.Add(s)


def make_own():
    shutil.rmtree(OWN, ignore_errors=True); os.makedirs(OWN)
    io = pcbnew.PCB_IO_KICAD_SEXPR(); out = {}
    for name, src, court in (("JST_SH_SM04B-SRSS-TB", "JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal", [(-2.2, -3.0), (2.2, -3.0), (2.2, -1.2), (3.6, -1.2), (3.6, 3.0), (-3.6, 3.0), (-3.6, -1.2), (-2.2, -1.2)]),
                             ("JST_GH_SM05B-GHS-TB", "JST_GH_SM05B-GHS-TB_1x05-1MP_P1.25mm_Horizontal", [(-3.1, -2.95), (3.1, -2.95), (3.1, -1.9), (5.1, -1.9), (5.1, 2.95), (-5.1, 2.95), (-5.1, -1.9), (-3.1, -1.9)])):
        fp = pcbnew.FootprintLoad(os.path.join(LIB, "Connector_JST.pretty"), src)      # KiCad footprint with a tighter outline
        for g in [g for g in fp.GraphicalItems() if g.GetLayer() == F_CrtYd]: fp.Delete(g)
        if "SH_" in name:                                                              # 0.15 mm shorter at the tip: more room between J3 and the solder of J1
            for p in fp.Pads():
                if p.GetNumber() in "1234": p.SetSize(O(0.6, 1.4)); p.SetPosition(O(p.GetPosition().x / 1e6, -1.925))
        shape(fp, court, F_CrtYd, 0.05); fp.SetFPID(pcbnew.LIB_ID(NAME, name)); out[name] = fp
    fp = pcbnew.FootprintLoad(os.path.join(LIB, "Diode_SMD.pretty"), "D_SOD-123F")     # pads of the DSK34 data sheet, a little closer
    for p in fp.Pads(): p.SetSize(O(1.2, 1.2)); p.SetPosition(O(1.5 if p.GetNumber() == "2" else -1.5, 0))
    fp.SetFPID(pcbnew.LIB_ID(NAME, "D_SOD-123FL")); out["D_SOD-123FL"] = fp
    # male header for U13: pads named as U13, holes 1.0 mm, pads narrower along y to leave room for J3 and for the USB pair.
    # Drawn for the BACK of the board: local x = x of the main board reversed by the turn-over.
    fp = pcbnew.FOOTPRINT(None); fp.SetFPID(pcbnew.LIB_ID(NAME, "Header_2x2_to_U13")); fp.SetAttributes(pcbnew.FP_THROUGH_HOLE)
    for num, x, y in (("1", 1.27, 1.27), ("2", 1.27, -1.27), ("3", -1.27, 1.27), ("4", -1.27, -1.27)):
        p = pcbnew.PAD(fp); p.SetNumber(num); p.SetAttribute(pcbnew.PAD_ATTRIB_PTH); p.SetShape(pcbnew.PAD_SHAPE_RECT if num == "1" else pcbnew.PAD_SHAPE_OVAL)
        p.SetSize(O(1.5, 1.4)); p.SetDrillSize(O(1.0, 1.0)); p.SetPosition(O(x, y)); p.SetLayerSet(p.PTHMask()); fp.Add(p)
    q = 2.54; shape(fp, [(-q, -q), (q, -q), (q, q), (-q, q)], F_Fab, 0.1); q = 2.75; shape(fp, [(-q, -q), (q, -q), (q, q), (-q, q)], F_CrtYd, 0.05)
    q = 2.62; shape(fp, [(-q, -q), (q, -q), (q, q), (-q, q)], F_SilkS, 0.12); out["Header_2x2_to_U13"] = fp
    m = pcbnew.FP_3DMODEL(); m.m_Filename = "${KICAD10_3DMODEL_DIR}/Connector_PinHeader_2.54mm.3dshapes/PinHeader_2x02_P2.54mm_Vertical.step"
    m.m_Offset = pcbnew.VECTOR3D(-1.27, 1.27, 0); fp.Models().push_back(m)
    fp = pcbnew.FOOTPRINT(None); fp.SetFPID(pcbnew.LIB_ID(NAME, "TestPad")); fp.SetAttributes(pcbnew.FP_EXCLUDE_FROM_POS_FILES | pcbnew.FP_EXCLUDE_FROM_BOM)
    p = pcbnew.PAD(fp); p.SetNumber("1"); p.SetAttribute(pcbnew.PAD_ATTRIB_CONN); p.SetShape(pcbnew.PAD_SHAPE_CIRCLE); p.SetSize(O(1.2, 1.2))
    l = pcbnew.LSET(); l.AddLayer(F_Cu); l.AddLayer(F_Mask); p.SetLayerSet(l); fp.Add(p); q = 0.75; shape(fp, [(-q, -q), (q, -q), (q, q), (-q, q)], F_CrtYd, 0.05); out["TestPad"] = fp
    fp = pcbnew.FOOTPRINT(None); fp.SetFPID(pcbnew.LIB_ID(NAME, "M3_hole")); fp.SetAttributes(pcbnew.FP_EXCLUDE_FROM_POS_FILES | pcbnew.FP_EXCLUDE_FROM_BOM)
    p = pcbnew.PAD(fp); p.SetAttribute(pcbnew.PAD_ATTRIB_NPTH); p.SetShape(pcbnew.PAD_SHAPE_CIRCLE); p.SetSize(O(3.2, 3.2)); p.SetDrillSize(O(3.2, 3.2)); p.SetLayerSet(p.UnplatedHoleMask()); fp.Add(p)
    s = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_CIRCLE); s.SetCenter(O(0, 0)); s.SetEnd(O(HEAD, 0)); s.SetLayer(F_CrtYd); s.SetWidth(mm(0.05)); fp.Add(s); out["M3_hole"] = fp
    for n, fp in out.items(): fp.SetReference("REF**"); fp.SetValue(n); io.FootprintSave(OWN, fp)


def load(ref):
    lib, name = COMP[ref]["footprint"].split(":")
    fp = pcbnew.FootprintLoad(OWN if lib == NAME else os.path.join(LIB, lib + ".pretty"), name)
    fp.SetFPID(pcbnew.LIB_ID(lib, name)); return fp


def put(board, nets, ref):
    side, x, y, a = PLACE[ref]; fp = load(ref); c = COMP[ref]
    fp.SetReference(ref); fp.SetValue(c["value"]); fp.SetPath(pcbnew.KIID_PATH(c["path"]))
    fp.Reference().SetVisible(False); fp.Value().SetVisible(False)
    if c["lcsc"]: fp.SetField("LCSC", c["lcsc"]); [f.SetVisible(False) for f in fp.GetFields() if f.GetName() == "LCSC"]
    if c["sheet"]: fp.SetField("Datasheet", c["sheet"]); [f.SetVisible(False) for f in fp.GetFields() if f.GetName() == "Datasheet"]
    board.Add(fp); fp.SetPosition(K(x, y))
    if side == "B": fp.Flip(K(x, y), pcbnew.FLIP_DIRECTION_LEFT_RIGHT)
    fp.SetOrientationDegrees(a)
    for p in fp.Pads():
        n = PADS.get((ref, p.GetNumber()))
        if n: p.SetNet(nets[n])
    return fp


def new_board():
    for ext in (".kicad_pcb", ".kicad_pro", ".kicad_prl"):
        if os.path.exists(os.path.join(HERE, NAME + ext)): os.remove(os.path.join(HERE, NAME + ext))
    b = pcbnew.NewBoard(PCB); b.SetCopperLayerCount(4); ds = b.GetDesignSettings(); ds.SetBoardThickness(mm(1.6))
    ds.m_TrackMinWidth = mm(0.2); ds.m_MinClearance = mm(0.15); ds.m_CopperEdgeClearance = mm(0.25); ds.m_HoleClearance = mm(0.2); ds.m_HoleToHoleMin = mm(0.25)
    ds.m_ViasMinSize = mm(0.5); ds.m_ViasMinAnnularWidth = mm(0.1); ds.m_MinThroughDrill = mm(0.3); ds.m_MinSilkTextHeight = mm(1.0); ds.m_MinSilkTextThickness = mm(0.15)
    ds.m_MinResolvedSpokes = 1; ds.SetAuxOrigin(K(-6.2, -14.0))
    c = ds.m_NetSettings.GetDefaultNetclass(); c.SetClearance(mm(0.15)); c.SetTrackWidth(mm(0.2)); c.SetViaDiameter(mm(0.5)); c.SetViaDrill(mm(0.3))
    nets = {}
    for n in sorted(set(PADS.values())): nets[n] = pcbnew.NETINFO_ITEM(b, n); b.Add(nets[n])
    for a, c in zip(OUTLINE, OUTLINE[1:] + OUTLINE[:1]):
        s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_SEGMENT); s.SetStart(K(*a)); s.SetEnd(K(*c)); s.SetLayer(Edge_Cuts); s.SetWidth(mm(0.05)); b.Add(s)
    return b, nets


def copper(b, nets):
    g = {}; exec(open(os.path.join(HERE, "routes.py")).read(), g)
    lay = {"F": F_Cu, "B": B_Cu, "I": pcbnew.In2_Cu, "G": pcbnew.In1_Cu}
    for n, l, w, pts in g["USB"] + g["TRACKS"]:
        for a, c in zip(pts, pts[1:]):
            t = pcbnew.PCB_TRACK(b); t.SetStart(K(*a)); t.SetEnd(K(*c)); t.SetWidth(mm(w)); t.SetLayer(lay[l]); t.SetNet(nets[n]); b.Add(t)
    for n, x, y in g["VIAS"]:
        v = pcbnew.PCB_VIA(b); v.SetPosition(K(x, y)); v.SetWidth(mm(0.5)); v.SetDrill(mm(0.3)); v.SetNet(nets[n]); b.Add(v)
    e, q = 0.3, HOLE[0] - HEAD - 0.1             # ground planes 0.3 mm inside the edge, none round the screw
    ring = [(-6.2 + e, -3.3 - e), (q, -3.3 - e), (q, -9.5 + e), (15.5 - e, -9.5 + e), (15.5 - e, -14.0 + e), (-6.2 + e, -14.0 + e)]
    for n, l, prio, pts in [("GND", q, 0, ring) for q in "FGIB"] + g["POURS"]:
        z = pcbnew.ZONE(b); z.SetLayer(lay[l]); z.SetNet(nets[n]); z.SetAssignedPriority(prio); o = z.Outline(); o.NewOutline()
        for p in pts: o.Append(K(*p))
        z.SetLocalClearance(mm(0.15)); z.SetMinThickness(mm(0.2)); z.SetThermalReliefGap(mm(0.2)); z.SetThermalReliefSpokeWidth(mm(0.25))
        z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL if n == "/CGND" else pcbnew.ZONE_CONNECTION_THERMAL); z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS); b.Add(z)
    for r, n in (("F1", "2"), ("D2", "2")):       # fault current: whole copper, no thermal spokes
        b.FindFootprintByReference(r).FindPadByNumber(n).SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)
    b.BuildConnectivity(); pcbnew.ZONE_FILLER(b).Fill(b.Zones())


def text(b, s, x, y, layer=F_SilkS, size=1.0, angle=0):
    t = pcbnew.PCB_TEXT(b); t.SetText(s); t.SetPosition(K(x, y)); t.SetLayer(layer); t.SetMirrored(layer == B_SilkS)
    t.SetTextSize(pcbnew.VECTOR2I(mm(size), mm(size))); t.SetTextThickness(mm(0.15)); t.SetTextAngleDegrees(angle); b.Add(t)


if __name__ == "__main__":
    make_own(); board, nets = new_board()
    for r in sorted(COMP): put(board, nets, r)
    if os.path.exists(os.path.join(HERE, "routes.py")): copper(board, nets)
    for s in TEXTS: text(board, *s)
    t = board.GetTitleBlock(); t.SetTitle("Link board: saddle USB and home sensors"); t.SetDate("2026-12-25"); t.SetRevision("A"); t.SetCompany("HEMY, open hardware")
    t.SetComment(0, "PROTOTYPE: never made, never tested. Calculated only.")
    board.BuildConnectivity(); pcbnew.SaveBoard(PCB, board)
    # Turn on the checks that KiCad ignores by default, so that "all severities" means every check
    pro = os.path.join(HERE, NAME + ".kicad_pro"); cfg = json.load(open(pro)); sev = cfg["board"]["design_settings"]["rule_severities"]
    for k in sev:                                  # all but one: our own footprints are not in the name filters of the KiCad symbols
        if sev[k] == "ignore" and k != "footprint_filters_mismatch": sev[k] = "warning"
    json.dump(cfg, open(pro, "w"), indent=2)
    print("parts", len(board.GetFootprints()), "saved", PCB)
