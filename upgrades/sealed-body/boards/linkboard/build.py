#!/usr/bin/env python3
"""Rebuild the link board of HEMY v2.1 from its schematic: linkboard.kicad_pcb.

PROTOTYPE: this board has never been made or tested.

Run with the Python shipped with KiCad 10 (it holds the pcbnew module): see export.sh.
Parts, nets and LCSC numbers come from linkboard.kicad_sch (read through linkboard.net, written by export.sh).
Positions: placement.py, copper: routes.py, both in the axes of the mount.
"""
import json, math, os, re, shutil
import pcbnew
from pcbnew import F_Cu, B_Cu, F_SilkS, B_SilkS, F_Fab, F_CrtYd, Edge_Cuts
import stepbox as sb
from placement import OUTLINE, PLACE, U13, IN1, H1, POSTS
from routes import USB, TRACKS, VIAS, POURS
from texts import TEXTS

HERE = os.path.dirname(os.path.abspath(__file__)); NAME = "linkboard"
PCB, OWN = os.path.join(HERE, NAME + ".kicad_pcb"), os.path.join(HERE, NAME + ".pretty")
LIB = os.environ.get("KICAD10_FOOTPRINT_DIR", "/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints")
mm = pcbnew.FromMM
O = lambda x, y: pcbnew.VECTOR2I(mm(x), mm(y))
K = lambda y, z: pcbnew.VECTOR2I(mm(round(100 - y, 6)), mm(round(180 - z, 6)))      # sheet position of a point of the mount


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
        for e in n:
            if isinstance(e, list) and e[0] == "node": pads[(g(e, "ref")[1], g(e, "pin")[1])] = g(n, "name")[1]
    return comp, pads


COMP, PADS = netlist(os.path.join(HERE, NAME + ".net"))


# ---- own footprints
def line(fp, pts, layer, w, close=True):
    for a, b in zip(pts, pts[1:] + (pts[:1] if close else [])):
        s = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_SEGMENT); s.SetStart(O(*a)); s.SetEnd(O(*b)); s.SetLayer(layer); s.SetWidth(mm(w)); fp.Add(s)


def rect(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def strip(fp, *layers):
    for g in [g for g in fp.GraphicalItems() if g.GetLayer() in layers]: fp.Delete(g)


def hole(fp, num, x, y, pad, drill, square=False):
    p = pcbnew.PAD(fp); p.SetNumber(num); p.SetAttribute(pcbnew.PAD_ATTRIB_PTH if num else pcbnew.PAD_ATTRIB_NPTH); p.SetShape(pcbnew.PAD_SHAPE_RECT if square else pcbnew.PAD_SHAPE_CIRCLE)
    w, h = pad if isinstance(pad, tuple) else (pad, pad)
    if w != h and not square: p.SetShape(pcbnew.PAD_SHAPE_OVAL)
    p.SetSize(O(w, h)); p.SetDrillSize(O(drill, drill)); p.SetPosition(O(x, y)); p.SetLayerSet(p.PTHMask() if num else p.UnplatedHoleMask()); fp.Add(p); return p


def model(fp, name, off=(0, 0, 0), rot=(0, 0, 0)):
    m = pcbnew.FP_3DMODEL(); m.m_Filename = name if name.startswith("$") else "${KIPRJMOD}/3d/" + name; m.m_Offset = pcbnew.VECTOR3D(*off); m.m_Rotation = pcbnew.VECTOR3D(*rot); fp.Models().push_back(m)


def make_own():
    shutil.rmtree(OWN, ignore_errors=True); os.makedirs(OWN); os.makedirs(os.path.join(HERE, "3d"), exist_ok=True); out = {}
    white, metal, dark = (.93, .92, .88), (.75, .75, .72), (.13, .13, .14)
    new = lambda: pcbnew.FOOTPRINT(None)
    # JST PA, side entry (data sheet of JST, pages 3 and 6): pin 1 at 0, mouth 8.2 below the pins, two pegs, two legs up to 3.5 behind
    for n in (2, 5):
        name = f"JST_PA_S{n:02d}B-PASK-2"; fp = new(); fp.SetAttributes(pcbnew.FP_THROUGH_HOLE); a = 2.0 * (n - 1)
        for i in range(n): hole(fp, str(i + 1), 2.0 * i, 0, (1.4, 1.7), 0.8, i == 0)
        for x in (-1.5, a + 1.5): hole(fp, "", x, 2.1, 1.1, 1.1)
        x0, x1 = -2.0, a + 2.0; body = [(x0, -3.5), (x0 + .9, -3.5), (x0 + .9, .5), (x1 - .9, .5), (x1 - .9, -3.5), (x1, -3.5), (x1, 8.2), (x0, 8.2)]
        line(fp, body, F_Fab, 0.1); line(fp, rect(x0 - .02, -3.6, x1 + .02, 8.3), F_CrtYd, 0.05)
        line(fp, [(x0 + .1, 1.2), (x0 + .1, -3.3)], F_SilkS, 0.15, False); line(fp, [(x1 - .1, 1.2), (x1 - .1, -3.3)], F_SilkS, 0.15, False)
        # 3D: y up. Legs, back wall, floor, roof with its lock window, side walls, contacts
        R = lambda xa, ya, xb, yb: sb.rect(xa, ya, xb, yb)
        S = [(R(x0, -.5, x0 + .9, 3.5), 0, 4.5, white), (R(x1 - .9, -.5, x1, 3.5), 0, 4.5, white), (R(x0, -2.6, x1, -.5), 0, 6.5, white), (R(x0, -8.2, x1, -2.6), 0, .9, white),
             (R(x0, -8.2, x0 + .8, -2.6), .9, 6.5, white), (R(x1 - .8, -8.2, x1, -2.6), .9, 6.5, white), (R(x0 + .8, -8.2, x1 - .8, -2.6), 5.7, 6.5, white)]
        for i in range(n): S += [(R(2.0 * i - .25, -7.2, 2.0 * i + .25, -2.6), 3.0, 3.5, metal), (R(2.0 * i - .25, -.25, 2.0 * i + .25, .25), -2.6, 0, metal)]
        sb.write(os.path.join(HERE, "3d", f"jst-pa_s{n:02d}b-pask-2.step"), f"JST-PA-S{n:02d}B", S); model(fp, f"jst-pa_s{n:02d}b-pask-2.step"); out[name] = fp
    # JST PH, side entry, 4 contacts: KiCad footprint
    fp = pcbnew.FootprintLoad(os.path.join(LIB, "Connector_JST.pretty"), "JST_PH_S4B-PH-K_1x04_P2.00mm_Horizontal"); strip(fp, F_CrtYd, F_SilkS)
    line(fp, rect(-2.0, -1.45, 8.0, 6.35), F_CrtYd, 0.05); out["JST_PH_S4B-PH-K"] = fp
    # JST XH, side entry (data sheet of JST): KiCad footprint. Pin 1 at 0, mouth 9.2 below the pins
    for n in (2, 3):
        fp = pcbnew.FootprintLoad(os.path.join(LIB, "Connector_JST.pretty"), f"JST_XH_S{n}B-XH-A_1x{n:02d}_P2.50mm_Horizontal"); strip(fp, F_CrtYd, F_SilkS)
        line(fp, rect(-2.47, -2.4, 2.5 * n - .03, 9.3), F_CrtYd, 0.05); out[f"JST_XH_S{n}B-XH-A"] = fp
    # JST ZH, side entry through the board, 3 contacts (data sheet of JST, pages 2 and 4): pin 1 at 0, mouth 4.6 below the pins, 1.4 behind them, 3.7 high
    fp = new(); fp.SetAttributes(pcbnew.FP_THROUGH_HOLE)
    for i in range(3): hole(fp, str(i + 1), 1.5 * i, 0, (1.15, 1.6), 0.7, i == 0)
    line(fp, rect(-1.5, -1.4, 4.5, 4.6), F_Fab, 0.1); line(fp, rect(-1.6, -1.5, 4.6, 4.7), F_CrtYd, 0.05)
    R = sb.rect; S = [(R(-1.5, -.6, 4.5, 1.4), 0, 3.7, white), (R(-1.5, -4.6, 4.5, -.6), 0, .6, white), (R(-1.5, -4.6, -1.0, -.6), .6, 3.7, white), (R(4.0, -4.6, 4.5, -.6), .6, 3.7, white), (R(-1.0, -4.0, 4.0, -.6), 3.2, 3.7, white)]
    for i in range(3): S += [(R(1.5 * i - .25, -3.6, 1.5 * i + .25, -.6), 1.6, 2.1, metal), (R(1.5 * i - .25, -.25, 1.5 * i + .25, .25), -3.4, 0, metal)]
    sb.write(os.path.join(HERE, "3d", "jst-zh_s3b-zr-3.4.step"), "JST-ZH-S3B-ZR", S); model(fp, "jst-zh_s3b-zr-3.4.step"); out["JST_ZH_S3B-ZR"] = fp
    # plugs into the main board, drawn for the BACK: local x = y of the mount, local y = - z. Same numbers as on the main board
    for name, C, pad, drill, half, mod in (("Header_2x2_to_U13", U13, 1.6, 1.0, 1.27, "Connector_PinHeader_2.54mm.3dshapes/PinHeader_2x02_P2.54mm_Vertical.step"),
                                          ("Header_1x2_to_IN1", IN1, 1.7, 1.0, 1.27, "Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x02_P2.54mm_Vertical.step"),
                                          ("Socket_2x4_to_H1", H1, 0.95, 0.65, 0.85, "Connector_PinSocket_1.27mm.3dshapes/PinSocket_2x04_P1.27mm_Vertical.step"),
                                          ("Key_1x1", {"1": (0, 0)}, 1.5, 1.0, 1.27, "Connector_PinHeader_2.54mm.3dshapes/PinHeader_1x01_P2.54mm_Vertical.step")):
        fp = new(); fp.SetAttributes(pcbnew.FP_THROUGH_HOLE); ys, zs = [c[0] for c in C.values()], [c[1] for c in C.values()]; yc, zc = (min(ys) + max(ys)) / 2, (min(zs) + max(zs)) / 2
        for n, (y, z) in C.items(): hole(fp, n, round(y - yc, 4), round(zc - z, 4), pad, drill, n == "1" and "header" in name.lower())
        w, h = (max(ys) - min(ys)) / 2 + half, (max(zs) - min(zs)) / 2 + half
        if "H1" in name: h = 1.7
        line(fp, rect(-w, -h, w, h), F_Fab, 0.1); line(fp, rect(-w - .05, -h - .05, w + .05, h + .05), F_CrtYd, 0.05)
        # the 3D models of KiCad have pin 1 at 0, rows along +x and -y
        if "U13" in name: model(fp, "${KICAD10_3DMODEL_DIR}/" + mod, (-1.27, 1.27, 0))
        elif "IN1" in name: model(fp, "${KICAD10_3DMODEL_DIR}/" + mod, (0, 1.27, 0))
        elif "H1" in name: model(fp, "${KICAD10_3DMODEL_DIR}/" + mod, (1.905, -0.635, 0), (0, 0, 90))
        else: model(fp, "${KICAD10_3DMODEL_DIR}/" + mod)
        out[name] = fp
    # electrolytic capacitor 6.3 x 11, lying on the board, 2.5 between its wires
    fp = new(); fp.SetAttributes(pcbnew.FP_THROUGH_HOLE); hole(fp, "1", 0, 0, 1.5, 0.8, True); hole(fp, "2", 2.5, 0, 1.5, 0.8)
    line(fp, rect(-1.95, 1.5, 4.45, 12.9), F_Fab, 0.1); line(fp, [(-.85, -.85), (3.35, -.85), (3.35, 1.4), (4.5, 1.4), (4.5, 13.0), (-2.0, 13.0), (-2.0, 1.4), (-.85, 1.4)], F_CrtYd, 0.05)
    line(fp, [(-1.6, 1.2), (-0.4, 1.2)], F_SilkS, 0.15, False); line(fp, [(-1.0, 1.0), (-1.0, 1.4)], F_SilkS, 0.15, False)
    sb.write(os.path.join(HERE, "3d", "cap_6.3x11.step"), "CAPACITOR-6.3x11", [(sb.ngon(0, 0, 6.3, 32), 0, 11.0, dark)])
    sb.write(os.path.join(HERE, "3d", "cap_6.3x11_wires.step"), "CAPACITOR-WIRES", [(sb.rect(x - .25, -.25, x + .25, .25), -2.0, 3.2, metal) for x in (0, 2.5)] + [(sb.rect(x - .25, -1.8, x + .25, .25), 2.9, 3.4, metal) for x in (0, 2.5)])
    model(fp, "cap_6.3x11.step", (1.25, -1.6, 3.25), (-90, 0, 0)); model(fp, "cap_6.3x11_wires.step"); out["CP_Radial_lying_D6.3_L11"] = fp
    # resistor 1/4 W, 7.62 between its wires: KiCad footprint
    fp = pcbnew.FootprintLoad(os.path.join(LIB, "Resistor_THT.pretty"), "R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal"); strip(fp, F_CrtYd, F_SilkS); line(fp, rect(1.3, -1.05, 6.32, 1.05), F_SilkS, 0.15)
    for p in fp.Pads(): p.SetSize(O(1.6, 1.6))
    line(fp, rect(-.85, -1.28, 8.47, 1.28), F_CrtYd, 0.05); out["R_Axial_P7.62"] = fp
    fp = pcbnew.FootprintLoad(os.path.join(LIB, "Diode_SMD.pretty"), "D_SMA"); strip(fp, F_CrtYd, F_SilkS)
    for p in fp.Pads(): p.SetSize(O(2.0, 1.8)); p.SetPosition(O(math.copysign(2.15, p.GetPosition().x), 0))
    line(fp, rect(-3.2, -1.4, 3.2, 1.4), F_CrtYd, 0.05); line(fp, [(-3.4, -1.0), (-3.4, 1.0)], F_SilkS, 0.15, False); out["D_SMA"] = fp      # white line: cathode
    fp = pcbnew.FootprintLoad(os.path.join(LIB, "Diode_SMD.pretty"), "D_SOD-123"); strip(fp, F_SilkS); line(fp, [(-2.45, -0.6), (-2.45, 0.6)], F_SilkS, 0.15, False); out["D_SOD-123"] = fp
    fp = new(); fp.SetAttributes(pcbnew.FP_EXCLUDE_FROM_POS_FILES | pcbnew.FP_EXCLUDE_FROM_BOM); hole(fp, "", 0, 0, 3.2, 3.2)
    s = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_CIRCLE); s.SetCenter(O(0, 0)); s.SetEnd(O(2.95, 0)); s.SetLayer(F_CrtYd); s.SetWidth(mm(0.05)); fp.Add(s); out["M3_hole"] = fp
    # hole for the cable tie of the USB cable
    fp = new(); fp.SetAttributes(pcbnew.FP_EXCLUDE_FROM_POS_FILES | pcbnew.FP_EXCLUDE_FROM_BOM); hole(fp, "", 0, 0, 2.8, 2.8)
    s = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_CIRCLE); s.SetCenter(O(0, 0)); s.SetEnd(O(1.4, 0)); s.SetLayer(F_CrtYd); s.SetWidth(mm(0.05)); fp.Add(s); out["Tie_hole"] = fp
    io = pcbnew.PCB_IO_KICAD_SEXPR()
    for n, fp in out.items(): fp.SetFPID(pcbnew.LIB_ID(NAME, n)); fp.SetReference("REF**"); fp.SetValue(n); io.FootprintSave(OWN, fp)


def put(board, nets, ref):
    side, y, z, num, y2, z2 = PLACE[ref]; c = COMP[ref]; lib, name = c["footprint"].split(":")
    fp = pcbnew.FootprintLoad(OWN if lib == NAME else os.path.join(LIB, lib + ".pretty"), name); fp.SetFPID(pcbnew.LIB_ID(lib, name))
    fp.SetReference(ref); fp.SetValue(c["value"]); fp.SetPath(pcbnew.KIID_PATH(c["path"])); fp.Reference().SetVisible(False); fp.Value().SetVisible(False)
    for f, v in (("LCSC", c["lcsc"]), ("Datasheet", c["sheet"])):
        if v: fp.SetField(f, v); [q.SetVisible(False) for q in fp.GetFields() if q.GetName() == f]
    board.Add(fp); fp.SetPosition(K(y, z))
    if side == "B": fp.Flip(K(y, z), pcbnew.FLIP_DIRECTION_LEFT_RIGHT)
    if num:
        for a in (0, 90, 180, 270):
            fp.SetOrientationDegrees(a); p = fp.FindPadByNumber("1").GetPosition(); d = K(y, z) - p; fp.Move(d); q = fp.FindPadByNumber(num).GetPosition()
            if math.dist((q.x, q.y), tuple(K(y2, z2))) < mm(0.09): break
        else: raise SystemExit(f"{ref}: pad {num} is never at {y2}, {z2}")
    for p in fp.Pads():
        n = PADS.get((ref, p.GetNumber()))
        if n: p.SetNet(nets[n])


def new_board():
    for ext in (".kicad_pcb", ".kicad_pro", ".kicad_prl"):
        if os.path.exists(os.path.join(HERE, NAME + ext)): os.remove(os.path.join(HERE, NAME + ext))
    b = pcbnew.NewBoard(PCB); b.SetCopperLayerCount(2); ds = b.GetDesignSettings(); ds.SetBoardThickness(mm(1.6))
    ds.m_TrackMinWidth = mm(0.2); ds.m_MinClearance = mm(0.15); ds.m_CopperEdgeClearance = mm(0.28); ds.m_HoleClearance = mm(0.25); ds.m_HoleToHoleMin = mm(0.25)
    ds.m_ViasMinSize = mm(0.6); ds.m_ViasMinAnnularWidth = mm(0.13); ds.m_MinThroughDrill = mm(0.3); ds.m_MinSilkTextHeight = mm(1.0); ds.m_MinSilkTextThickness = mm(0.15)
    ds.m_MinResolvedSpokes = 1; ds.SetAuxOrigin(K(45.0, 57.0))
    c = ds.m_NetSettings.GetDefaultNetclass(); c.SetClearance(mm(0.15)); c.SetTrackWidth(mm(0.25)); c.SetViaDiameter(mm(0.6)); c.SetViaDrill(mm(0.3))
    nets = {}
    for n in sorted(set(PADS.values())): nets[n] = pcbnew.NETINFO_ITEM(b, n); b.Add(nets[n])
    for a, c in zip(OUTLINE, OUTLINE[1:] + OUTLINE[:1]):
        s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_SEGMENT); s.SetStart(K(*a)); s.SetEnd(K(*c)); s.SetLayer(Edge_Cuts); s.SetWidth(mm(0.05)); b.Add(s)
    return b, nets


def via(b, nets, n, y, z):
    v = pcbnew.PCB_VIA(b); v.SetPosition(K(y, z)); v.SetWidth(mm(0.6)); v.SetDrill(mm(0.3)); v.SetNet(nets[n]); b.Add(v); return v


def copper(b, nets):
    lay = {"F": F_Cu, "B": B_Cu}
    for n, l, w, pts in USB + TRACKS:
        for a, c in zip(pts, pts[1:]):
            if math.dist(a, c) < 0.01: continue
            t = pcbnew.PCB_TRACK(b); t.SetStart(K(*a)); t.SetEnd(K(*c)); t.SetWidth(mm(w)); t.SetLayer(lay[l]); t.SetNet(nets[n]); b.Add(t)
    for n, y, z in VIAS: via(b, nets, n, y, z)
    # no copper under the spacers (back) and under the heads of the screws (front)
    for y, z in POSTS.values():
        for l, r in ((B_Cu, 3.25), (F_Cu, 3.0)):
            z_ = pcbnew.ZONE(b); z_.SetIsRuleArea(True); z_.SetLayer(l); z_.SetDoNotAllowTracks(True); z_.SetDoNotAllowVias(True); z_.SetDoNotAllowZoneFills(True); z_.SetDoNotAllowPads(False); z_.SetDoNotAllowFootprints(False)
            o = z_.Outline(); o.NewOutline()
            for i in range(48): o.Append(K(y + r * math.cos(i * math.pi / 24), z + r * math.sin(i * math.pi / 24)))
            b.Add(z_)
    whole = pcbnew.SHAPE_POLY_SET(); whole.NewOutline()
    for p in OUTLINE: whole.Append(K(*p))
    whole.Deflate(mm(0.3), pcbnew.CORNER_STRATEGY_CHAMFER_ALL_CORNERS, mm(0.005)); o = whole.Outline(0); ring = [o.CPoint(i) for i in range(o.PointCount())]
    # stitching: ground vias on a grid of 2.5, wherever nothing else is near
    items = [t for t in b.GetTracks()] + [p for f in b.GetFootprints() for p in f.Pads()]; polys = []
    for n, s, p, c in POURS:
        q = pcbnew.SHAPE_POLY_SET(); q.NewOutline(); [q.Append(K(*e)) for e in c]; polys.append(q)
    n = 0
    for i in range(-30, 40):
        for j in range(45, 96):
            y, z = 1.25 * i, 1.25 * j; c = K(y, z)
            if (i + j) % 2 or (y, z) == (18.75, 108.75) or not whole.Contains(c) or min(math.dist((y, z), q) for q in POSTS.values()) < 3.7: continue
            if whole.Outline(0).Distance(c, True) < mm(0.45) or any(q.Contains(c) or q.Outline(0).Distance(c, True) < mm(0.6) for q in polys): continue
            if any(t.HitTest(c, mm(0.55 if t.GetNetname() != "GND" else 0.35)) for t in items): continue
            via(b, nets, "GND", y, z); n += 1
    for n_, side, prio, pts in [("GND", "F", 0, ring), ("GND", "B", 0, ring)] + [(n_, s, p, [K(*q) for q in c]) for n_, s, p, c in POURS]:
        z = pcbnew.ZONE(b); z.SetLayer(lay[side]); z.SetNet(nets[n_]); z.SetAssignedPriority(prio); o = z.Outline(); o.NewOutline()
        for p in pts: o.Append(p)
        z.SetLocalClearance(mm(0.2 if n_ == "GND" else 0.3)); z.SetMinThickness(mm(0.2)); z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL if n_ == "GND" else pcbnew.ZONE_CONNECTION_FULL); z.SetThermalReliefGap(mm(0.25)); z.SetThermalReliefSpokeWidth(mm(0.9 if n_ != "GND" else 0.8))
        z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS); b.Add(z)
    b.BuildConnectivity(); pcbnew.ZONE_FILLER(b).Fill(b.Zones()); print("ground vias", n)


def text(b, s, y, z, side="F", size=1.0, angle=0):
    t = pcbnew.PCB_TEXT(b); t.SetText(s); t.SetPosition(K(y, z)); t.SetLayer(F_SilkS if side == "F" else B_SilkS); t.SetMirrored(side == "B")
    w, h = size if isinstance(size, tuple) else (size, size); t.SetTextSize(pcbnew.VECTOR2I(mm(w), mm(h))); t.SetTextThickness(mm(max(0.15, 0.15 * h))); t.SetTextAngleDegrees(angle); b.Add(t)


if __name__ == "__main__":
    pcbnew.KIID.SeedGenerator(1)                  # same identifiers at each run: the files change only when the board changes
    make_own(); board, nets = new_board()
    for r in sorted(COMP): put(board, nets, r)
    copper(board, nets)
    for s in TEXTS: text(board, *s)
    t = board.GetTitleBlock(); t.SetTitle("Link board of HEMY v2.1 (sealed body)"); t.SetDate("2026-12-28"); t.SetRevision("B"); t.SetCompany("HEMY, open hardware")
    t.SetComment(0, "PROTOTYPE: never made, never tested. Calculated only.")
    board.BuildConnectivity(); pcbnew.SaveBoard(PCB, board)
    # Turn on the checks that KiCad ignores by default, so that "all severities" means every check
    pro = os.path.join(HERE, NAME + ".kicad_pro"); cfg = json.load(open(pro)); sev = cfg["board"]["design_settings"]["rule_severities"]
    for k in sev:                                  # all but one: our own footprints are not in the name filters of the KiCad symbols
        if sev[k] == "ignore" and k != "footprint_filters_mismatch": sev[k] = "warning"
    json.dump(cfg, open(pro, "w"), indent=2)
    print("parts", len(board.GetFootprints()), "saved", PCB)
