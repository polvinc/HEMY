import sys,glob
sys.stdout.reconfigure(encoding='utf-8'); import Part, FreeCAD as App
V=App.Vector; H=__import__('os').path.abspath(__file__).rsplit('/freecad/',1)[0]+'/'; W=__import__('os').environ.get('HEMY_CALCUL','/tmp/hemy-calcul')+'/'
def rd(p): s=Part.Shape(); s.read(glob.glob(H+p,recursive=True)[0]); return s.Solids[0]
J=rd('hemy-v2.0/step/**/A10 Saddle clamp.step'); O=rd('hemy-v2.0/step/**/A09 Saddle.step'); N=rd('upgrades/saddle/step/SD-01 Saddle.step')
def mors(xc,zc): s=J.copy(); s.transformShape(App.Matrix(1,0,0,xc, 0,0,-1,53, 0,1,0,zc, 0,0,0,1)); return s
def coupe(s,L): b=Part.makeBox(L,60,60,V(0,0,-10)); return s.common(b).removeSplitter()
bouch=Part.makeBox(19.2,12.2,6.2,V(36-9.6,40.0,26)).common(Part.makeBox(40,8.5,20,V(16,41.5,20))).fuse(Part.makeBox(19.2,3,.5,V(26.4,40.4,26)).common(Part.makeBox(1,1,1,V(200,0,0)))) if 0 else None
def ferme():
    # the same saddle with the shoulder closed above the jaw, as in v2.0: 1.2 mm of metal above the bore
    b=Part.makeBox(19.0,8.5,32.2-20,V(26.5,41.5,20)); c=Part.makeCylinder(11.55,60,V(36,0,19.45),V(0,1,0)); return N.fuse(b.cut(c)).removeSplitter()
F=ferme()
for n,s,L,xc,zc in(('v22',N,60,36,19.45),('v22f',F,60,36,19.45),('v20',O,50,30,17.45)):
    p=coupe(s,L); print(n,p.isValid(),len(p.Solids),round(p.Volume),[round(x,1) for x in(p.BoundBox.XMin,p.BoundBox.XMax,p.BoundBox.YMin,p.BoundBox.YMax,p.BoundBox.ZMin,p.BoundBox.ZMax)]); p.Solids[0].exportBrep(W+n+'_p.brep'); m=mors(xc,zc); m.exportBrep(W+n+'_m.brep'); print('  clamp/saddle',round(m.common(p).Volume,4))
    l=p.common(Part.makeLine(V(xc,46,0),V(xc,46,40))); print('  material on the axis of the clamp at y=46',[(round(e.Vertexes[0].Z,2),round(e.Vertexes[-1].Z,2)) for e in l.Edges])
