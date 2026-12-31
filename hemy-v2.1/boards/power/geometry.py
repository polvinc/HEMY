#!/usr/bin/env python3
"""Reads the filled copper of a board back into a json file, for check_current.py. Run with KiCad's Python: geometry.py board.kicad_pcb out.json
u to the right, w up, from the lower left corner, seen from the parts side."""
import json, sys, pcbnew
b = pcbnew.LoadBoard(sys.argv[1]); mm = pcbnew.ToMM; U = lambda p: (round(mm(p.x) - 100, 3), round(119 - mm(p.y), 3)); g = dict(zones=[], pads=[], vias=[])
for z in b.Zones():
    if z.GetIsRuleArea(): continue
    for l in z.GetLayerSet().Seq():
        ps = z.GetFilledPolysList(l); g["zones"] += [dict(net=z.GetNetname().lstrip("/"), layer=b.GetLayerName(l), pts=[U(ps.Outline(i).CPoint(k)) for k in range(ps.Outline(i).PointCount())]) for i in range(ps.OutlineCount())]
for f in b.GetFootprints():
    for p in f.Pads():
        for l in (pcbnew.F_Cu, pcbnew.B_Cu):
            if p.GetNumber() and p.IsOnLayer(l):
                s = pcbnew.SHAPE_POLY_SET(); p.TransformShapeToPolygon(s, l, 0, 5000, pcbnew.ERROR_INSIDE); o = s.Outline(0)
                g["pads"].append(dict(ref=f.GetReference(), pad=p.GetNumber(), net=p.GetNetname().lstrip("/"), layer=b.GetLayerName(l), c=U(p.GetPosition()), drill=mm(p.GetDrillSize().x), pts=[U(o.CPoint(k)) for k in range(o.PointCount())]))
g["vias"] = [dict(net=t.GetNetname().lstrip("/"), c=U(t.GetPosition()), drill=mm(t.GetDrillValue())) for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T]
json.dump(g, open(sys.argv[2], "w"))
