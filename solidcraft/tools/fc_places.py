"""The place of every part in a complete FreeCAD file: [part file, object, 3x4 matrix]. Run with freecadcmd (compare.py does it). ASM=<file name without .FCStd>  OUT=<json>"""
import FreeCAD as App, os, json
R=os.path.normpath(os.path.join(os.environ['HERE'],'..','..','freecad'))+'/'; out=[]
def leaf(o,P):
    L=getattr(o,'LinkedObject',None)
    if not hasattr(o,'Placement') or o.TypeId=='Assembly::AssemblyLink' and not o.Visibility: return   # a rod or a motor that is not shown at this latitude
    if o.TypeId=='App::Link' and L is not None:
        for q in ([P*o.Placement*x for x in o.PlacementList] if o.ElementCount else [P*o.Placement]):
            if L.TypeId=='App::Link': leaf(L,q*L.Placement.inverse())
            elif L.TypeId in('App::Part','Assembly::AssemblyObject'): [leaf(c,q) for c in L.Group]
            else: m=q.Matrix.A; out.append([os.path.relpath(L.Document.FileName,R)[:-6],L.Name if L.TypeId!='PartDesign::Body' else None,[list(m[4*i:4*i+4]) for i in range(3)]])
    elif o.TypeId=='Assembly::AssemblyLink': [leaf(c,P*o.Placement) for c in L.Group]
    elif o.TypeId in('App::Part','Assembly::AssemblyObject'): [leaf(c,P*o.Placement) for c in o.Group]
d=App.openDocument(R+os.environ['ASM']+'.FCStd')
for o in d.RootObjects: leaf(o,App.Placement())
json.dump(out,open(os.environ['OUT'],'w')); print(len(out),'parts in FreeCAD')
