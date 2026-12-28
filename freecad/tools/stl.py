"""STL files of the printed parts, laid on the bed as they must be printed. fc.sh stl.py. OUT=<root of the repository>, PARTS=PW-|B0 limits the numbers.
The Polar Base Light has its own script: upgrades/polar-base-light/cad/export.py."""
import sys,os,math,struct; sys.stdout.reconfigure(encoding='utf-8'); sys.dont_write_bytecode=True; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); import FreeCAD as App, Part, MeshPart, codes; V=App.Vector
OUT=os.environ.get('OUT',os.path.dirname(os.path.dirname(H)))+'/'
# side of the part (in its own axes) that goes on the bed. SLS and MJF: the side does not matter
BED={'B01':(0,0,-1),'B02':(0,0,-1),'B03':(0,0,-1),
 'PW-02':(0,0,-1),'PW-03':(0,0,1),'PW-04':(0,0,-1),'PW-05':(0,0,1),'PW-06':(0,1,0),'PW-07':(0,1,0),'PW-08':(0,1,0),'PW-09':(0,1,0),'PW-10':(-1,0,0),'PW-11':(0,0,-1),
 'SD-03':(0,0,1),'SD-04':(0,0,1),'SD-05':(0,-1,0),'SD-06':(0,-1,0),'HM-01':(0,0,1),'HM-02':(0,0,1),'HM-03':(0,0,-1),'HM-04':(0,0,-1),'HM-05':(0,0,-1),'HM-06':(0,0,-1)}
def main():
    L=tuple(os.environ.get('PARTS','').split('|')); ko=0
    for c,d in BED.items():
        if not c.startswith(L): continue
        doc=App.newDocument('p')
        if c[0]=='B': s=Part.Shape(); s.read(OUT+codes.publie(c)); s=s.Solids[0].copy()       # v2.0: from the published STEP, same axes. The FreeCAD model of B02 gives a mesh that touches itself
        else: doc=App.openDocument(os.path.dirname(H)+'/'+codes.fichier(c)+'.FCStd',True); s=next(o for o in doc.Objects if o.TypeId=='PartDesign::Body').Shape.copy()
        s.Placement=App.Placement(App.Vector(),App.Rotation(V(*d),V(0,0,-1)))*s.Placement
        m=MeshPart.meshFromShape(Shape=s,LinearDeflection=.02,AngularDeflection=.2,Relative=False); b=m.BoundBox; m.translate(-b.Center.x,-b.Center.y,-b.ZMin); b=m.BoundBox
        f=OUT+os.path.dirname(codes.STEP[codes.dossier(c)])+'/stl/'+codes.simple(codes.label(c))+'.stl'; os.makedirs(os.path.dirname(f),exist_ok=True); base=sum(t.Area for t in m.Facets if t.Normal.z<-.999 and max(p[2] for p in t.Points)<.01)
        T=sorted(tuple(round(q,4) for p in t.Points for q in p) for t in m.Facets)
        with open(f,'wb') as w:
            w.write(codes.simple('HEMY '+codes.label(c)).encode().ljust(80,b' ')+struct.pack('<I',len(T)))
            for t in T:
                a,bb,cc=V(*t[:3]),V(*t[3:6]),V(*t[6:]); n=(bb-a).cross(cc-a); n=n.normalize() if n.Length>1e-12 else V(); w.write(struct.pack('<12fH',n.x,n.y,n.z,*t,0))
        bon=m.isSolid() and not m.hasNonManifolds() and abs(m.Volume/s.Volume-1)<.004; ko+=not bon
        print(f'{"OK " if bon else "KO "} {codes.label(c):32} {b.XLength:6.1f} x {b.YLength:5.1f} x {b.ZLength:5.1f} mm | on the bed {base:7.1f} mm2 | {len(T):6} triangles | {m.Volume/1000:.2f} cm3'); App.closeDocument(doc.Name)
    print('not good:',ko)
main(); sys.stdout.flush(); os._exit(0)
