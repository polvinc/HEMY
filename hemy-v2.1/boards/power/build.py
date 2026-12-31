#!/usr/bin/env python3
"""Rebuild the power board of HEMY v2.1 from its schematic: power.kicad_pcb.

PROTOTYPE: this board has never been made or tested.

Run with the Python shipped with KiCad 10 (it holds the pcbnew module): see export.sh.
Parts, nets and LCSC numbers come from power.kicad_sch (read through power.net, written by export.sh).
Positions, copper areas and tracks: placement.py. White texts: texts.py.
KiCad x = 100 + u, KiCad y = 119 - w. Nothing is mirrored.
"""
import json, math, os, re, shutil
import pcbnew
from pcbnew import F_Cu, B_Cu, F_SilkS, B_SilkS, F_Fab, F_CrtYd, F_Mask, B_Mask, Edge_Cuts
import stepbox as sb
from placement import BW, BH, T, HOLES, PLACE, ZONES, VIAS, TRACKS
from texts import TEXTS, LINES

HERE = os.path.dirname(os.path.abspath(__file__)); NAME = "power"
PCB, OWN, D3 = (os.path.join(HERE, n) for n in (NAME + ".kicad_pcb", NAME + ".pretty", "3d"))
LIB = os.environ.get("KICAD10_FOOTPRINT_DIR", "/Applications/KiCad/KiCad.app/Contents/SharedSupport/footprints")
mm = pcbnew.FromMM
V = lambda x, y: pcbnew.VECTOR2I(mm(round(x, 6)), mm(round(y, 6)))
P = lambda u, w: V(100 + u, 119 - w)
POWER = ("+12V_IN", "+12V_P", "+12V_SADDLE", "+12V_F2", "+12V_MOUNT")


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
def new(descr):
    fp = pcbnew.FOOTPRINT(None); fp.SetAttributes(pcbnew.FP_THROUGH_HOLE); fp.SetLibDescription(descr); return fp
def lset(*layers):
    s = pcbnew.LSET(); [s.AddLayer(l) for l in layers]; return s
def pad(fp, num, x, y, size, drill, square=False, layers=None):
    p = pcbnew.PAD(fp); p.SetNumber(num); w, h = size if isinstance(size, tuple) else (size, size); p.SetSize(V(w, h)); p.SetPosition(V(x, y))
    p.SetShape(pcbnew.PAD_SHAPE_RECT if square else pcbnew.PAD_SHAPE_CIRCLE if w == h else pcbnew.PAD_SHAPE_OVAL)
    if drill: p.SetAttribute(pcbnew.PAD_ATTRIB_PTH if num else pcbnew.PAD_ATTRIB_NPTH); p.SetDrillSize(V(drill, drill)); p.SetLayerSet(p.PTHMask() if num else p.UnplatedHoleMask())
    else: p.SetAttribute(pcbnew.PAD_ATTRIB_SMD)
    if layers is not None: p.SetLayerSet(layers)
    p.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL); fp.Add(p); return p
def line(fp, pts, layer, w, close=True):
    for a, b in zip(pts, pts[1:] + (pts[:1] if close else [])):
        s = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_SEGMENT); s.SetStart(V(*a)); s.SetEnd(V(*b)); s.SetLayer(layer); s.SetWidth(mm(w)); fp.Add(s)
def rect(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def model(fp, name):
    m = pcbnew.FP_3DMODEL(); m.m_Filename = "${KIPRJMOD}/3d/" + name; fp.Models().push_back(m)


def holder():
    """Keystone 3549-2, catalogue page 42: rows 10.2 apart, clips 7.5 apart, holes 1.93 (fuse side) and 1.17. Same footprint as on the fuse board of the Power kit."""
    fp = new("Horizontal MINI blade fuse holder, Keystone 3549-2, 20 A, 17.8 x 10.0 x 5.8 mm, fuse enters at the 1.93 mm holes"); nomask = lset(F_Cu, B_Cu, B_Mask)
    for n, x in (("1", -3.75), ("2", 3.75)):       # parts side: pads covered with solder mask except a narrow ring, so that no solder can lift the fuse
        for y, d, h, r in ((-5.1, 3.5, 1.93, 2.2), (5.1, 2.2, 1.17, 1.5)): pad(fp, n, x, y, d, h, layers=nomask); pad(fp, "", x, y, r, None, layers=lset(F_Mask))
    x, a, b = 8.9, -5.0, 5.0; line(fp, rect(-x, a, x, b), F_Fab, .1); line(fp, rect(-5.45, -13.8, 5.45, -5), F_Fab, .1); s = 8.82
    for p in ([(-s, a + .08), (-s, b - .08)], [(s, a + .08), (s, b - .08)], *[[(p, b - .08), (q, b - .08)] for p, q in ((-s, -5.2), (-2.3, 2.3), (5.2, s))], *[[(p, a + .08), (q, a + .08)] for p, q in ((-s, -5.9), (-1.6, 1.6), (5.9, s))],
              *[[(t * 5.45, -7.4), (t * 5.45, -13.8)] for t in (-1, 1)], [(-5.45, -13.8), (5.45, -13.8)]): line(fp, p, F_SilkS, .15, False)
    c = .05; line(fp, [(-x - c, a - c), (-5.5, a - c), (-5.5, -13.85), (5.5, -13.85), (5.5, a - c), (x + c, a - c), (x + c, b + c), (5.0, b + c), (5.0, 6.25), (-5.0, 6.25), (-5.0, b + c), (-x - c, b + c)], F_CrtYd, .05)
    BLK, TIN, AMB = (.12, .12, .13), (.8, .8, .82), (.85, .45, .1); r = sb.rect
    S = [(r(-8.9, -5, 8.9, 5), 0, 5.8, BLK)] + [q for x in (-3.75, 3.75) for q in ((r(x - .9, 5.0, x + .9, 5.15), -3.3, 2.0, TIN), (r(x - .5, -5.15, x + .5, -5.0), -3.3, 2.0, TIN))]      # tails cut to 1.7 behind the board
    sb.write(D3 + "/keystone_3549-2.step", "keystone_3549-2", S); sb.write(D3 + "/fuse_mini_297.step", "fuse_mini_297", [(r(-5.45, 5.16, 5.45, 13.8), .2, 4.0, AMB)])
    model(fp, "keystone_3549-2.step"); model(fp, "fuse_mini_297.step"); return fp
def wires(minus_dy, hole, size, descr):
    """Two wire holes: 1 = + rounded pad at the origin, 2 = - square pad"""
    fp = new(descr); pad(fp, "1", 0, 0, size, hole); pad(fp, "2", 0, minus_dy, size, hole, True); a, b = size[0] / 2, size[1] / 2
    line(fp, rect(-a, min(0, minus_dy) - b, a, max(0, minus_dy) + b), F_CrtYd, .05); return fp
def button():
    """Four holes for the wires of the push button, 26 AWG: 1 LAMP +, 2 LAMP - (ground), 3 CONTACT, 4 GND"""
    fp = new("Four 26 AWG wires, holes 0.9 mm: 1 LAMP +, 2 LAMP -, 3 CONTACT, 4 GND")
    for n, x, y, q in (("1", 0, 0, False), ("2", 2.25, 0, True), ("3", 4.5, 0, False), ("4", 6.75, 0, True)): pad(fp, n, x, y, 1.6, .9, q)
    line(fp, rect(-.85, -.85, 7.6, .85), F_CrtYd, .05); return fp
def make_own():
    for d in (OWN, D3): shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    out = {"Fuseholder_Mini_Keystone_3549-2": holder(), "Wires_16AWG_plus_up": wires(3.6, 2.0, (3.3, 2.8), "IN: two 16 AWG wires, plus above minus"), "Wires_16AWG_plus_down": wires(-3.6, 2.0, (3.3, 2.8), "SADDLE: two 16 AWG wires, plus below minus"),
           "Wires_18AWG_plus_up": wires(3.3, 1.5, (2.3, 2.3), "MOUNT: two wires, 18 to 22 AWG, plus above minus"), "Wires_26AWG_x4": button()}
    fp = new("Hole for an M3 screw, no copper"); fp.SetAttributes(pcbnew.FP_EXCLUDE_FROM_POS_FILES | pcbnew.FP_EXCLUDE_FROM_BOM); pad(fp, "", 0, 0, 3.2, 3.2)
    s = pcbnew.PCB_SHAPE(fp, pcbnew.SHAPE_T_CIRCLE); s.SetCenter(V(0, 0)); s.SetEnd(V(2.95, 0)); s.SetLayer(F_CrtYd); s.SetWidth(mm(.05)); fp.Add(s); out["M3_hole"] = fp
    # copies of the footprints of KiCad, wide pads for hand soldering, without their white lines (ours are in texts.py)
    for n, lib, src, court in (("TO-252", "Package_TO_SOT_SMD", "TO-252-2", (-6.3, -3.45, 4.6, 3.45)), ("SOT-23", "Package_TO_SOT_SMD", "SOT-23_Handsoldering", (-2.6, -1.7, 2.6, 1.7)), ("D_SMB", "Diode_SMD", "D_SMB", (-3.55, -1.97, 3.55, 1.97)),
                               ("D_SOD-123", "Diode_SMD", "D_SOD-123", (-2.5, -1.05, 2.5, 1.05)), ("R_1206", "Resistor_SMD", "R_1206_3216Metric_Pad1.30x1.75mm_HandSolder", (-2.35, -1.0, 2.35, 1.0)),
                               ("R_0805", "Resistor_SMD", "R_0805_2012Metric_Pad1.20x1.40mm_HandSolder", (-1.75, -.85, 1.75, .85)),
                               ("C_1206", "Capacitor_SMD", "C_1206_3216Metric_Pad1.33x1.80mm_HandSolder", (-2.35, -1.02, 2.35, 1.02)), ("C_0805", "Capacitor_SMD", "C_0805_2012Metric_Pad1.18x1.45mm_HandSolder", (-1.75, -.78, 1.75, .78))):
        fp = pcbnew.FootprintLoad(os.path.join(LIB, lib + ".pretty"), src)
        for g in [g for g in fp.GraphicalItems() if g.GetLayer() in (F_SilkS, F_CrtYd)]: fp.Delete(g)
        line(fp, rect(*court), F_CrtYd, .05); out[n] = fp
        for p in fp.Pads():
            p.SetLocalZoneConnection(pcbnew.ZONE_CONNECTION_FULL)
            if n == "D_SOD-123": p.SetSize(V(1.3, 1.2)); p.SetPosition(V(math.copysign(1.8, p.GetPosition().x), 0))      # wider than in KiCad, for the iron
    io = pcbnew.PCB_IO_KICAD_SEXPR()
    for n, fp in out.items(): fp.SetFPID(pcbnew.LIB_ID(NAME, n)); fp.SetReference("REF**"); fp.SetValue(n); fp.Reference().SetLayer(F_Fab); fp.Value().SetVisible(False); io.FootprintSave(OWN, fp)


# ---- project and rules
def project():
    cls = lambda n, c, w, pr: dict(name=n, clearance=c, track_width=w, via_diameter=.8, via_drill=.4, microvia_diameter=.3, microvia_drill=.1, diff_pair_gap=.25, diff_pair_width=.2, diff_pair_via_gap=.25, bus_width=12, wire_width=6, line_style=0, pcb_color="rgba(0, 0, 0, 0.000)", schematic_color="rgba(0, 0, 0, 0.000)", priority=pr)
    path = os.path.join(HERE, NAME + ".kicad_pro"); d = json.load(open(path)) if os.path.exists(path) else {}
    ds = d.setdefault("board", {}).setdefault("design_settings", {}); sev = ds.setdefault("rule_severities", {})
    ds["rules"] = {**ds.get("rules", {}), "min_clearance": .2, "min_track_width": .25, "min_copper_edge_clearance": .3, "min_hole_clearance": .25, "min_hole_to_hole": .45, "min_through_hole_diameter": .3, "min_via_diameter": .6, "min_via_annular_width": .15,
                   "min_text_height": .8, "min_text_thickness": .1, "min_silk_clearance": .0, "solder_mask_to_copper_clearance": .0, "min_resolved_spokes": 1, "max_error": .005, "min_connection": .25}
    for k in list(sev):                             # every check that KiCad ignores by default is turned on, but one: our own footprints are not in the name filters of the KiCad symbols
        if sev[k] == "ignore" and k != "footprint_filters_mismatch": sev[k] = "warning"
    d["meta"] = {"filename": NAME + ".kicad_pro", "version": 3}
    d["net_settings"] = {"classes": [cls("Default", .2, .3, 2147483647), cls("Power12V", .3, 2.0, 0)], "meta": {"version": 5}, "netclass_patterns": [{"netclass": "Power12V", "pattern": "/" + n} for n in POWER]}
    json.dump(d, open(path, "w"), indent=2)
    open(os.path.join(HERE, NAME + ".kicad_dru"), "w").write("""(version 1)
# 12 V copper stays 0.5 mm from the board edge
(rule "12V to edge"
  (condition "A.NetClass == 'Power12V'")
  (constraint edge_clearance (min 0.5mm)))
# two 12 V nets, or a 12 V net and the ground: 0.5 mm. To the small signals: 0.3 mm (class Power12V)
(rule "12V to 12V"
  (condition "A.NetClass == 'Power12V' && B.NetClass == 'Power12V' && A.NetName != B.NetName")
  (constraint clearance (min 0.5mm)))
(rule "12V to ground"
  (condition "A.NetClass == 'Power12V' && B.NetName == 'GND'")
  (constraint clearance (min 0.5mm)))
""")


def put(b, nets, ref):
    u, w, a = PLACE[ref]; c = COMP[ref]; lib, name = c["footprint"].split(":")
    fp = pcbnew.FootprintLoad(OWN, name); fp.SetFPID(pcbnew.LIB_ID(lib, name))
    fp.SetReference(ref); fp.SetValue(c["value"]); fp.SetPath(pcbnew.KIID_PATH(c["path"])); fp.Reference().SetVisible(False); fp.Value().SetVisible(False)
    for f, v in (("LCSC", c["lcsc"]), ("Datasheet", c["sheet"])):
        if v: fp.SetField(f, v); [q.SetVisible(False) for q in fp.GetFields() if q.GetName() == f]
    b.Add(fp); fp.SetPosition(P(u, w)); fp.SetOrientationDegrees(a)
    for p in fp.Pads():
        n = PADS.get((ref, p.GetNumber()))
        if n: p.SetNet(nets[n])


def outline(b):
    def edge(kind): s = pcbnew.PCB_SHAPE(b, kind); s.SetLayer(Edge_Cuts); s.SetWidth(mm(.1)); b.Add(s); return s
    r, k = 1.0, 1 - math.sqrt(.5)
    for p, q in (((r, 0), (BW - r, 0)), ((BW, r), (BW, BH - r)), ((BW - r, BH), (r, BH)), ((0, BH - r), (0, r))): s = edge(pcbnew.SHAPE_T_SEGMENT); s.SetStart(P(*p)); s.SetEnd(P(*q))
    for p, m, q in (((0, r), (k * r, k * r), (r, 0)), ((BW - r, 0), (BW - k * r, k * r), (BW, r)), ((BW, BH - r), (BW - k * r, BH - k * r), (BW - r, BH)), ((r, BH), (k * r, BH - k * r), (0, BH - r))): edge(pcbnew.SHAPE_T_ARC).SetArcGeometry(P(*p), P(*m), P(*q))


def build():
    make_own(); project()
    if os.path.exists(PCB): os.remove(PCB)
    b = pcbnew.NewBoard(PCB); b.SetCopperLayerCount(2); ds = b.GetDesignSettings(); ds.SetBoardThickness(mm(T)); ds.SetAuxOrigin(P(0, 0)); ds.SetGridOrigin(P(0, 0)); nets = {}
    for n in sorted(set(PADS.values())): nets[n] = nets[n.lstrip("/")] = pcbnew.NETINFO_ITEM(b, n); b.Add(nets[n])      # labels of the schematic: "/CONTACT"
    for r in sorted(COMP): put(b, nets, r)
    outline(b)
    for r, h in HOLES.items():                      # no copper within 4 mm of the screws
        z = pcbnew.ZONE(b); z.SetIsRuleArea(True); z.SetZoneName("no copper 4 mm " + r); z.SetLayerSet(lset(F_Cu, B_Cu)); z.SetDoNotAllowZoneFills(True); z.SetDoNotAllowTracks(True); z.SetDoNotAllowVias(True); z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False)
        o = z.Outline(); o.NewOutline(); rr = 4.0 / math.cos(math.pi / 48); [o.Append(P(h[0] + rr * math.cos(i * math.pi / 24), h[1] + rr * math.sin(i * math.pi / 24))) for i in range(48)]; b.Add(z)
    L = {"F": F_Cu, "B": B_Cu}
    for net, side, pts, prio in ZONES:
        z = pcbnew.ZONE(b); z.SetLayer(L[side]); z.SetNet(nets[net]); z.SetAssignedPriority(prio); o = z.Outline(); o.NewOutline(); [o.Append(P(*q)) for q in pts]
        z.SetPadConnection(pcbnew.ZONE_CONNECTION_FULL); z.SetLocalClearance(mm(.3)); z.SetMinThickness(mm(.3)); z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS); z.SetZoneName(f"{net}_{side}_{prio}"); z.SetCornerSmoothingType(2); z.SetCornerRadius(mm(.3)); b.Add(z)
    for net, u, w in VIAS: v = pcbnew.PCB_VIA(b); v.SetPosition(P(u, w)); v.SetWidth(mm(.8)); v.SetDrill(mm(.4)); v.SetNet(nets[net]); b.Add(v)
    for net, side, wd, pts in TRACKS:
        for p, q in zip(pts, pts[1:]): t = pcbnew.PCB_TRACK(b); t.SetStart(P(*p)); t.SetEnd(P(*q)); t.SetWidth(mm(wd)); t.SetLayer(L[side]); t.SetNet(nets[net]); b.Add(t)
    for t_, u, w, size, side, *k in TEXTS:
        t = pcbnew.PCB_TEXT(b); t.SetText(t_); t.SetPosition(P(u, w)); t.SetLayer(F_SilkS if side == "F" else B_SilkS); t.SetMirrored(side == "B"); t.SetTextSize(V(size, size)); t.SetTextThickness(mm(max(.15, size * .17))); t.SetTextAngleDegrees(k[0] if k else 0); b.Add(t)
    for u0, w0, u1, w1, wd in LINES: s = pcbnew.PCB_SHAPE(b, pcbnew.SHAPE_T_SEGMENT); s.SetLayer(F_SilkS); s.SetWidth(mm(wd)); s.SetStart(P(u0, w0)); s.SetEnd(P(u1, w1)); b.Add(s)
    t = b.GetTitleBlock(); t.SetTitle("Power board of HEMY v2.1"); t.SetDate("2026-12-31"); t.SetRevision("A"); t.SetCompany("HEMY, open hardware"); t.SetComment(0, "PROTOTYPE: never made, never tested. Calculated and simulated only.")
    b.BuildConnectivity(); pcbnew.SaveBoard(PCB, b); project()
    b = pcbnew.LoadBoard(PCB); pcbnew.ZONE_FILLER(b).Fill(b.Zones()); b.BuildConnectivity(); pcbnew.SaveBoard(PCB, b)      # filled again with the rules of power.kicad_dru in force
    stackup(); project(); print("parts", len(b.GetFootprints()), "saved", PCB)


def stackup():
    """2 oz copper written into the file (0.070 mm on both faces)."""
    s = open(PCB).read(); assert "(stackup" not in s; i = s.index("(setup"); j = s.index("\n", i) + 1
    lay = [("F.SilkS", "Top Silk Screen", None), ("F.Mask", "Top Solder Mask", .01), ("F.Cu", "copper", .07), ("dielectric 1", "core", 1.44), ("B.Cu", "copper", .07), ("B.Mask", "Bottom Solder Mask", .01), ("B.SilkS", "Bottom Silk Screen", None)]
    fr4 = ' (material "FR4") (epsilon_r 4.5) (loss_tangent 0.02)'
    st = "\t\t(stackup\n" + "".join('\t\t\t(layer "%s" (type "%s")%s%s)\n' % (n, t, f" (thickness {h})" if h else "", fr4 if t == "core" else "") for n, t, h in lay) + '\t\t\t(copper_finish "HAL lead-free")\n\t\t\t(dielectric_constraints no)\n\t\t)\n'
    open(PCB, "w").write(s[:j] + st + s[j:])


if __name__ == "__main__":
    pcbnew.KIID.SeedGenerator(1)                    # same identifiers at each run: the files change only when the board changes
    build()
