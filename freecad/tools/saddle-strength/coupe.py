import sys,json
sys.stdout.reconfigure(encoding='utf-8'); import Part, FreeCAD as App
V=App.Vector; W=__import__('os').environ.get('HEMY_CALCUL','/tmp/hemy-calcul')+'/'; O={}
for n,xc in(('v22',36),('v20',30)):
    p=Part.Shape(); p.read(W+n+'_p.brep'); j=Part.Shape(); j.read(W+n+'_m.brep')
    for nom,s,x in(('platine',p,xc),('levres',p,xc+10.6),('mors',j,xc)):
        pl=Part.makePlane(80,80,V(x,-10,-20),V(1,0,0),V(0,1,0)); c=s.common(pl); O[n+'_'+nom]=[[[[round(q.y,3),round(q.z,3)] for q in w.discretize(Deflection=.02)] for w in [f.OuterWire]+[w for w in f.Wires if not w.isSame(f.OuterWire)]] for f in c.Faces]; print(n,nom,len(c.Faces))
json.dump(O,open(W+'coupe.json','w'))
