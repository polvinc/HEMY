"""Polar Base, second step: library of its bought parts (shapes only), and the place of every part in its group. Run with freecadcmd.
HEMY_BASE = folder written by polar_base_export.py. It finds the parts that are the same, even turned, and writes json/positions/polar-base.json:
key -> [label, number, {group: [matrices]}]. Names, notes and colours are in monture.py (V27). The motor PL-K01 gets a real socket for its lead: polar_base_box.py, motor()."""
import os,sys,json,re,math,traceback
if not os.environ.get('L27DONE'):
    os.environ['L27DONE']='1'; sys.stdout.reconfigure(encoding='utf-8'); O=os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,O); sys.dont_write_bytecode=True; import FreeCAD as App, Part
    V=App.Vector; W=os.environ['HEMY_BASE']+'/'; J=O+'/json/positions/polar-base.json'
    try:
        cube=[r for r in (App.Rotation(V(*x),V(),V(*z),'ZXY') for z in((0,0,1),(0,0,-1),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0)) for x in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)) if not sum(a*b for a,b in zip(x,z)))]
        f=math.radians(10); motor=App.Rotation(V(0,-math.cos(f),-math.sin(f)),V(),V(-1,0,0),'ZXY'); clip=App.Rotation(V(1,0,0),15); cap=App.Rotation(V(1,0,0),33); ROT=cube+[t*r for t in(motor,clip,cap,cap.inverted()) for r in cube]      # the azimuth motor is turned by 10 degrees, the third set screw of the clip PL-P22 by 15, the one of the flag PL-P25 by 33
        bb=lambda s:(lambda b:(b.XMin,b.XMax,b.YMin,b.YMax,b.ZMin,b.ZMax))(s.optimalBoundingBox(False,False)); ecart=lambda a,b:max(abs(x-y) for x,y in zip(a,b)); centre=lambda s:sum((x.CenterOfMass*x.Volume for x in s.Solids),V())*(1/s.Volume); F=[]
        for i in json.load(open(W+'index.json')):
            n=i['label']; c=n.split(' ')[0]
            if c[3] in 'BPE': continue      # made parts: polar_base.py. Electronics: polar_base_box.py
            s=Part.Shape(); s.importBrep(W+i['file']); s=s.Solids[0].copy() if len(s.Solids)==1 else s; q0=s.Placement; s.Placement=App.Placement(); s.transformShape(q0.toMatrix(),True); v=s.Volume; b=bb(s); g=centre(s); done=False
            for q in F:
                if q['code']!=c or abs(q['v']-v)>2e-4*v+1e-3: continue
                for r in ROT:
                    p=App.Placement(g-r.multVec(q['g']),r); t=q['s'].copy(); t.Placement=p
                    if ecart(bb(t),b)<1e-3 and (v>3000 and len(s.Faces)>300 or abs(t.common(s).Volume-v)<2e-3*v+1e-3): q['L'].setdefault(i['group'],[]).append(p); done=True; break
                if done: break
            if not done:
                o=App.Placement(V(*(round((b[k]+b[k+1])/2,4) for k in(0,2,4))),App.Rotation()); s.transformShape(o.inverse().toMatrix(),True); F.append(dict(n=n,code=c,v=v,g=centre(s),s=s,L={i['group']:[o]}))      # origin in the middle of the part
        seen={}; OUT={}
        for q in F:
            k='l'+q['code'][3:].lower(); seen[k]=seen.get(k,0)+1; q['k']=k=k+('' if seen[k]==1 else 'abcdefgh'[seen[k]-1])
            OUT[k]=[q['n'],q['code'],{g:[[[round(x,9) for x in p.toMatrix().A[4*i:4*i+4]] for i in range(3)] for p in L] for g,L in q['L'].items()}]
        json.dump(OUT,open(J,'w'),ensure_ascii=False,indent=0); print('OK',len(OUT),'shapes,',sum(len(L) for q in F for L in q['L'].values()),'places')
        if os.environ.get('LIRE'):
            for k,(n,c,L) in OUT.items(): print('  ',k,'|',n,'|',{g:len(x) for g,x in L.items()})
        else:
            import monture as m, polar_base_box as x27; f=m.LIB27; p=m.RACINE+f+'.FCStd'; os.makedirs(os.path.dirname(p),exist_ok=True); d=App.newDocument('lib'); d.Label=m.codes.titre(f); G={}; col={}; x=y=h=0
            for q in sorted(F,key=lambda q:m.V27[q['k']][0]):
                l,note,c=m.V27[q['k']]; o=d.addObject('Part::Feature',q['k']); o.Shape=q['s']; col[q['k']]=list(m.C[c]); o.Label=l
                if q['k']=='lk01': M=x27.motor(); g0=x27.solids(M); g0.transformShape(App.Placement(V(-3.25,0,8),App.Rotation()).toMatrix(),True); assert ecart(bb(g0),bb(q['s']))<1e-3; o.Shape=g0; col['lk01']=[[len(t.Faces),list(u)] for t,u in M]      # the origin is in the middle of the part
                o.Label2=note; b=o.Shape.BoundBox
                if x and x+b.XLength>300: x,y,h=0,y-h-8,0
                o.Placement=App.Placement(V(x-b.XMin,y-b.YMax,-b.ZMin),App.Rotation()); x+=b.XLength+8; h=max(h,b.YLength); g='Bought parts - motor kit' if q['code'][3]=='K' else 'Bought parts'
                if g not in G: G[g]=d.addObject('App::DocumentObjectGroup','G'); G[g].Label=g
                G[g].addObject(o)
            d.recompute(); d.saveAs(p); json.dump(col,open(O+'/json/couleurs/'+f.replace('/','__')+'.json','w')); print('OK',f,len(col),'parts',round(os.path.getsize(p)/1e6,2),'MB, not valid:',[o.Label for o in d.Objects if o.TypeId=='Part::Feature' and not o.Shape.isValid()])
    except Exception: traceback.print_exc(file=sys.stdout)
