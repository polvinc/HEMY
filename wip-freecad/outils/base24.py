"""Kit v2.4 (alt/az base): library of its bought parts, and of the made parts that are not final. Run with freecadcmd.
HEMY_BASE = folder "pour-freecad" given by the session that designs the base (read only). Two steps: LIRE=1 cuts the 7 groups and finds the series of identical parts
(json/positions/base24.json), then without LIRE the library is written."""
import os,sys,json,re
if not os.environ.get('B24DONE'):
    os.environ['B24DONE']='1'; sys.stdout.reconfigure(encoding='utf-8'); O='/Users/paulvincent/PyProg/HEMY/wip-freecad/outils'; sys.path.insert(0,O); sys.dont_write_bytecode=True; import FreeCAD as App, Part
    V=App.Vector; SRC=os.environ.get('HEMY_BASE','/Users/paulvincent/PyProg/HEMY/.claude/worktrees/v2.4-altaz-base/wip-v2.4/pour-freecad')+'/'; J=O+'/json/positions/base24.json'; W=os.environ.get('HEMY_STEP','/tmp/hemy-step')+'/base24/'
    def brep(n): return W+re.sub(r'\W','_',n)+'.brep'
    if os.environ.get('LIRE'):
        import Import; os.makedirs(W,exist_ok=True); OUT={}; ROT=[App.Rotation()]+[App.Rotation(V(*a),t) for a in((0,0,1),(1,0,0),(0,1,0)) for t in(180,90,-90,120,-120)]; D=SRC+'groupes, avec moteurs/'
        bb=lambda s:(lambda b:(b.XMin,b.XMax,b.YMin,b.YMax,b.ZMin,b.ZMax))(s.optimalBoundingBox(False,False)); court=lambda n:re.sub(r'(_(alt|az|low|up|W|E|in|out)?_?[EW]?\d*)$','',n).split('_')[0]
        for f in sorted(os.listdir(D)):
            d=App.newDocument('g'); Import.insert(D+f,d.Name); F=[]
            for o in d.Objects:
                if o.TypeId!='Part::Feature' or o.Shape.isNull(): continue
                if o.InList and o.InList[0].Label.startswith('K09_'): o.Label=o.InList[0].Label+'_'+str(o.InList[0].Group.index(o))   # terminals of a switch: several solids in one group
                s=o.Shape.copy(); s.Placement=o.getGlobalPlacement(); c=s.CenterOfMass; v=s.Volume; b=bb(s); done=False
                for q in F:
                    if court(q['nom'])!=court(o.Label) or abs(q['v']-v)>2e-3*max(1,v): continue
                    for r in ROT:
                        p=App.Placement(c-r.multVec(q['c']),r); t=q['s'].copy(); t.Placement=p.multiply(q['s'].Placement)
                        if max(abs(x-y) for x,y in zip(bb(t),b))<2e-3 and abs(t.common(s).Volume-v)<2e-3*max(1,v): q['L'].append([o.Label,[[round(x,9) for x in p.toMatrix().A[4*i:4*i+4]] for i in range(3)]]); done=True; break
                    if done: break
                if not done: F.append(dict(nom=o.Label,v=v,c=c,s=s,L=[])); s.exportBrep(brep(o.Label))
            for q in F: OUT[q['nom']]=dict(groupe=int(f[0]),vol=round(q['v'],3),copies=q['L'])
            print(f,sum(1+len(q['L']) for q in F),'pièces,',len(F),'formes'); App.closeDocument(d.Name)
        d=App.newDocument('g'); Import.insert(SRC+'groupes, a la main/4 Berceau.step',d.Name); o=next(o for o in d.Objects if o.Label=='P11_latitude_pointer'); OUT[o.Label]=dict(groupe=4,vol=round(o.Shape.Volume,3),copies=[])   # by hand only: the cam P18 replaces it in the motor kit
        json.dump(OUT,open(J,'w'),ensure_ascii=False,indent=0); print('OK',len(OUT),'formes')
    else:
        import monture as m
        f=m.LIB24; p=m.RACINE+f+'.FCStd'; os.makedirs(os.path.dirname(p),exist_ok=True); d=App.newDocument('lib'); d.Label=f.split('/')[1]; G={}; col={}; x=y=h=0
        for k,(n,l,note,c) in sorted(m.V24.items(),key=lambda t:t[1][1]):
            if k in m.PK: continue   # rebuilt with sketches and features (kit_v24.py)
            s=Part.Shape(); s.importBrep(brep(n)); q0=s.Placement; s.Placement=App.Placement(); s.transformShape(q0.toMatrix(),True); o=d.addObject('Part::Feature',k); o.Shape=s; o.Label=l; o.Label2=note; b=o.Shape.BoundBox
            if x and x+b.XLength>380: x,y,h=0,y-h-8,0
            o.Placement=App.Placement(V(x-b.XMin,y-b.YMax,-b.ZMin),App.Rotation()); x+=b.XLength+8; h=max(h,b.YLength)
            q=n[0]; g={'B':'Pièces usinées','P':'Bagues imprimées P12','H':'Commerce','K':'Commerce - kit moteurs'}[q]
            if g not in G: G[g]=d.addObject('App::DocumentObjectGroup','G'); G[g].Label=g
            G[g].addObject(o); col[k]=list(m.C[c])
        d.recompute(); d.saveAs(p); json.dump(col,open(O+'/json/couleurs/'+f.replace('/','__')+'.json','w')); print('OK',f,len(col),'pièces',round(os.path.getsize(p)/1e6,2),'Mo')
