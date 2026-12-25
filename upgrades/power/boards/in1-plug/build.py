#!/usr/bin/env python3
"""Rebuild the IN1 plug board (Power kit) from its schematic: in1plug.kicad_pcb.

PROTOTYPE: this board has never been made or tested.

Run with the Python shipped with KiCad 10 (it holds the pcbnew module): see export.sh.
Parts, nets and LCSC numbers come from in1plug.kicad_sch (read through in1plug.net, written by export.sh).
Positions: placement.py, in the axes of the mount.
"""
import json, math, os, re, shutil
import pcbnew
from pcbnew import F_Cu, B_Cu, F_SilkS, B_SilkS, F_Fab, F_CrtYd, Edge_Cuts
import stepbox as sb
from placement import OUTLINE, PLACE, TEXTS, BOX, POURS, VIAS

HERE = os.path.dirname(os.path.abspath(__file__)); NAME = "in1plug"
PCB, OWN = os.path.join(HERE, NAME + ".kicad_pcb"), os.path.join(HERE, NAME + ".pretty")
LIB = os.environ.get("KICAD10_FOOTPRINT_DIR", "/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints")
mm = pcbnew.FromMM
O = lambda x, y: pcbnew.VECTOR2I(mm(x), mm(y))
K = lambda x, y: pcbnew.VECTOR2I(mm(round(70 + x, 6)), mm(round(120 + y, 6)))      # sheet position of a point of the mount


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
        comp[g(c, "ref")[1]] = dict(value=g(c, "value")[1], footprint=g(c, "footprint")[1], lcsc=f.get("LCSC", ""), path="/" + g(c, "tstamps")[1])
    for n in g(d, "nets")[1:]:
        for e in n:
            if isinstance(e, list) and e[0] == "node": pads[(g(e, "ref")[1], g(e, "pin")[1])] = g(n, "name")[1]
    return comp, pads


COMP, PADS = netlist(os.path.join(HERE, NAME + ".net"))


# ---- own footprints
def line(fp, pts, layer, w, close=True):
    for a, b in zip(pts, pts[1:] + (pts[:1] if close else [])):
        s = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_SEGMENT); s.SetStart(O(*a)); s.SetEnd(O(*b)); s.SetLayer(layer); s.SetWidth(mm(w)); fp.Add(s)


def rect(x, y): return [(-x, -y), (x, -y), (x, y), (-x, y)]


def strip(fp, *layers):
    for g in [g for g in fp.GraphicalItems() if g.GetLayer() in layers]: fp.Delete(g)


def wide(fp):
    """white lines of 0.15 mm, the smallest that the maker prints"""
    for g in fp.GraphicalItems():
        if g.GetLayer() == F_SilkS: g.SetWidth(mm(0.15))


def make_own():
    shutil.rmtree(OWN, ignore_errors=True); os.makedirs(OWN); out = {}
    # KiCad footprints with their outline cut to the largest size of the real part: the parts are close together
    fp = pcbnew.FootprintLoad(os.path.join(LIB, "Capacitor_SMD.pretty"), "CP_Elec_5x5.8"); strip(fp, F_CrtYd, F_SilkS)
    for p in fp.Pads(): p.SetSize(O(2.55, 1.3)); p.SetPosition(O(math.copysign(2.025, p.GetPosition().x), 0))
    line(fp, [(-2.7, -2.7), (2.7, -2.7), (2.7, -0.8), (3.35, -0.8), (3.35, 0.8), (2.7, 0.8), (2.7, 2.7), (-2.7, 2.7), (-2.7, 0.8), (-3.35, 0.8), (-3.35, -0.8), (-2.7, -0.8)], F_CrtYd, 0.05); out["CP_Elec_5x5.8"] = fp
    fp = pcbnew.FootprintLoad(os.path.join(LIB, "Diode_SMD.pretty"), "D_SMA"); strip(fp, F_CrtYd, F_SilkS)
    for p in fp.Pads(): p.SetSize(O(2.0, 1.8)); p.SetPosition(O(math.copysign(2.15, p.GetPosition().x), 0))
    line(fp, rect(3.2, 1.4), F_CrtYd, 0.05); line(fp, [(-3.4, -1.0), (-3.4, 1.0)], F_SilkS, 0.15, False); out["D_SMA"] = fp      # white line: cathode
    fp = pcbnew.FootprintLoad(os.path.join(LIB, "Connector_Molex.pretty"), "Molex_Pico-Lock_205338-0002_1x02-1MP_P2.00mm_Horizontal"); strip(fp, F_CrtYd); wide(fp)
    line(fp, [(-4.6, 1.15), (-4.0, 1.15), (-4.0, -3.45), (-1.6, -3.45), (-1.6, -4.15), (1.6, -4.15), (1.6, -3.45), (4.0, -3.45), (4.0, 1.15), (4.6, 1.15), (4.6, 4.2), (-4.6, 4.2)], F_CrtYd, 0.05)
    c2 = pcbnew.FootprintLoad(os.path.join(LIB, "Capacitor_SMD.pretty"), "C_1206_3216Metric"); wide(c2); out["C_1206_3216Metric"] = c2
    # KiCad has no 3D model of this part: simplified shape, 2.6 mm high (data of the maker)
    os.makedirs(os.path.join(HERE, "3d"), exist_ok=True); dark, metal = (.13, .13, .14), (.75, .75, .72)
    sb.write(os.path.join(HERE, "3d", "pico-lock_205338-0002.step"), "PICO-LOCK_205338-0002", [(sb.rect(-3.97, -2.2, 3.97, 3.43), 0.02, 2.6, dark), (sb.rect(-3.97, -4.16, -2.1, -2.2), 0.02, 2.6, dark), (sb.rect(2.1, -4.16, 3.97, -2.2), 0.02, 2.6, dark)]
             + [(sb.rect(x - .25, 3.43, x + .25, 3.95), 0, .5, metal) for x in (-1, 1)] + [(sb.rect(x - .25, -3.6, x + .25, -2.2), 1.0, 1.5, metal) for x in (-1, 1)] + [(sb.rect(min(s * 3.97, s * 4.5), -3.7, max(s * 3.97, s * 4.5), -1.6), 0, .3, metal) for s in (-1, 1)])
    fp.Models().clear(); m = pcbnew.FP_3DMODEL(); m.m_Filename = "${KIPRJMOD}/3d/pico-lock_205338-0002.step"; fp.Models().push_back(m); out["Pico-Lock_205338-0002"] = fp
    # pin headers: hole 1.0 mm, round pads 1.6 mm, square pad for contact 1 of IN1 only
    for name, n, square, pad in (("Header_1x2_to_IN1", 2, True, 1.7), ("Key_1x2", 2, False, 1.5), ("Key_1x1", 1, False, 1.5)):
        fp = pcbnew.FOOTPRINT(None); fp.SetAttributes(pcbnew.FP_THROUGH_HOLE); x0 = -1.27 * (n - 1)
        for i in range(n):
            p = pcbnew.PAD(fp); p.SetNumber(str(i + 1)); p.SetAttribute(pcbnew.PAD_ATTRIB_PTH); p.SetShape(pcbnew.PAD_SHAPE_RECT if square and i == 0 else pcbnew.PAD_SHAPE_CIRCLE)
            p.SetSize(O(pad, pad)); p.SetDrillSize(O(1.0, 1.0)); p.SetPosition(O(x0 + 2.54 * i, 0)); p.SetLayerSet(p.PTHMask()); fp.Add(p)
        line(fp, rect(1.27 * n, 1.27), F_Fab, 0.1); line(fp, rect(1.27 * n - 0.005, 1.265), F_CrtYd, 0.05)
        m = pcbnew.FP_3DMODEL(); m.m_Filename = f"${{KICAD10_3DMODEL_DIR}}/Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x{n:02d}_P2.54mm_Vertical.step"
        m.m_Offset = pcbnew.VECTOR3D(x0, 0, 0); m.m_Rotation = pcbnew.VECTOR3D(0, 0, -90); fp.Models().push_back(m); out[name] = fp
    io = pcbnew.PCB_IO_KICAD_SEXPR()
    for n, fp in out.items(): fp.SetFPID(pcbnew.LIB_ID(NAME, n)); fp.SetReference("REF**"); fp.SetValue(n); io.FootprintSave(OWN, fp)


def put(board, nets, ref):
    side, x, y, num, px, py = PLACE[ref]; c = COMP[ref]; lib, name = c["footprint"].split(":")
    fp = pcbnew.FootprintLoad(OWN if lib == NAME else os.path.join(LIB, lib + ".pretty"), name); fp.SetFPID(pcbnew.LIB_ID(lib, name))
    fp.SetReference(ref); fp.SetValue(c["value"]); fp.SetPath(pcbnew.KIID_PATH(c["path"])); fp.Reference().SetVisible(False); fp.Value().SetVisible(False)
    fp.SetField("LCSC", c["lcsc"]); [f.SetVisible(False) for f in fp.GetFields() if f.GetName() == "LCSC"]
    board.Add(fp); fp.SetPosition(K(x, y))
    if side == "B": fp.Flip(K(x, y), pcbnew.FLIP_DIRECTION_LEFT_RIGHT)
    for a in (0, 90, 180, 270):
        fp.SetOrientationDegrees(a); q = fp.FindPadByNumber(num).GetPosition()
        if math.dist((q.x, q.y), tuple(K(px, py))) < mm(0.03): break
    else: raise SystemExit(f"{ref}: pad {num} is never at {px}, {py}")
    for p in fp.Pads():
        n = PADS.get((ref, p.GetNumber()))
        if n: p.SetNet(nets[n])


def new_board():
    for ext in (".kicad_pcb", ".kicad_pro", ".kicad_prl"):
        if os.path.exists(os.path.join(HERE, NAME + ext)): os.remove(os.path.join(HERE, NAME + ext))
    b = pcbnew.NewBoard(PCB); b.SetCopperLayerCount(2); ds = b.GetDesignSettings(); ds.SetBoardThickness(mm(1.6))
    ds.m_TrackMinWidth = mm(0.2); ds.m_MinClearance = mm(0.2); ds.m_CopperEdgeClearance = mm(0.29); ds.m_HoleClearance = mm(0.25); ds.m_HoleToHoleMin = mm(0.25)
    ds.m_ViasMinSize = mm(0.55); ds.m_ViasMinAnnularWidth = mm(0.12); ds.m_MinThroughDrill = mm(0.3); ds.m_MinSilkTextHeight = mm(1.0); ds.m_MinSilkTextThickness = mm(0.15)
    ds.SetAuxOrigin(K(29.0, 2.15))
    c = ds.m_NetSettings.GetDefaultNetclass(); c.SetClearance(mm(0.2)); c.SetTrackWidth(mm(0.5)); c.SetViaDiameter(mm(0.55)); c.SetViaDrill(mm(0.3))
    nets = {}
    for n in sorted(set(PADS.values())): nets[n] = pcbnew.NETINFO_ITEM(b, n); b.Add(nets[n])
    for a, c in zip(OUTLINE, OUTLINE[1:] + OUTLINE[:1]):
        s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_SEGMENT); s.SetStart(K(*a)); s.SetEnd(K(*c)); s.SetLayer(Edge_Cuts); s.SetWidth(mm(0.05)); b.Add(s)
    return b, nets


def copper(b, nets):
    for n, x, y in VIAS:
        v = pcbnew.PCB_VIA(b); v.SetPosition(K(x, y)); v.SetWidth(mm(0.55)); v.SetDrill(mm(0.3)); v.SetNet(nets[n]); b.Add(v)
    whole = pcbnew.SHAPE_POLY_SET(); whole.NewOutline()
    for p in OUTLINE: whole.Append(K(*p))
    whole.Deflate(mm(0.3), pcbnew.CORNER_STRATEGY_CHAMFER_ALL_CORNERS, mm(0.005)); o = whole.Outline(0); ring = [o.CPoint(i) for i in range(o.PointCount())]
    for n, side, prio, pts in [("GND", "F", 0, ring), ("GND", "B", 0, ring)] + [(n, s, p, [K(*q) for q in c]) for n, s, p, c in POURS]:
        z = pcbnew.ZONE(b); z.SetLayer(F_Cu if side == "F" else B_Cu); z.SetNet(nets[n]); z.SetAssignedPriority(prio); o = z.Outline(); o.NewOutline()
        for p in pts: o.Append(p)
        z.SetLocalClearance(mm(0.3)); z.SetMinThickness(mm(0.3)); z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL)      # up to 5 A: no thermal spokes
        z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS); b.Add(z)
    b.BuildConnectivity(); pcbnew.ZONE_FILLER(b).Fill(b.Zones())


def text(b, s, x, y, side="F", size=1.0):
    t = pcbnew.PCB_TEXT(b); t.SetText(s); t.SetPosition(K(x, y)); t.SetLayer(F_SilkS if side == "F" else B_SilkS); t.SetMirrored(side == "B")
    t.SetTextSize(pcbnew.VECTOR2I(mm(size), mm(size))); t.SetTextThickness(mm(0.15)); b.Add(t)


if __name__ == "__main__":
    pcbnew.KIID.SeedGenerator(1)                  # same identifiers at each run: the files change only when the board changes
    make_own(); board, nets = new_board()
    for r in sorted(COMP): put(board, nets, r)
    copper(board, nets)
    for s in TEXTS: text(board, *s)
    for p, q in zip(BOX, BOX[1:] + BOX[:1]):
        g = pcbnew.PCB_SHAPE(board, pcbnew.SHAPE_T_SEGMENT); g.SetStart(K(*p)); g.SetEnd(K(*q)); g.SetLayer(F_SilkS); g.SetWidth(mm(0.15)); board.Add(g)
    t = board.GetTitleBlock(); t.SetTitle("IN1 plug board: 12 V input of the main board"); t.SetDate("2026-12-25"); t.SetRevision("A"); t.SetCompany("HEMY, open hardware")
    t.SetComment(0, "PROTOTYPE: never made, never tested. Calculated only.")
    board.BuildConnectivity(); pcbnew.SaveBoard(PCB, board)
    # Turn on the checks that KiCad ignores by default, so that "all severities" means every check
    pro = os.path.join(HERE, NAME + ".kicad_pro"); cfg = json.load(open(pro)); sev = cfg["board"]["design_settings"]["rule_severities"]
    for k in sev:                                  # all but one: our own footprints are not in the name filters of the KiCad symbols
        if sev[k] == "ignore" and k != "footprint_filters_mismatch": sev[k] = "warning"
    json.dump(cfg, open(pro, "w"), indent=2)
    print("parts", len(board.GetFootprints()), "saved", PCB)
