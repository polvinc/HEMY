"""Writes the bought parts and the cables of the FreeCAD libraries as STEP files, one per part, with the colour of every solid. Run with freecadcmd (bought.sh does it).
OUT=<folder>  SETS=v20,kits,base: the complete mounts whose parts are wanted  LIB=<text>: only the libraries with this text in their name"""
import os, sys, json
if not os.environ.get('BOUGHTDONE'):
    os.environ['BOUGHTDONE']='1'; H=os.environ['HERE']; sys.path.insert(0,H+'/../../freecad/tools'); import monture as m, FreeCAD as App, Part
    OUT=os.environ['OUT']; S=m.se(); K=[]
    def walk(k):
        for q in S[k]['parts']+S[k]['vis']: K.append(q[0])
        for q in S[k]['sub']: walk(q[0])
    for h in os.environ.get('SETS','v20').split(','):
        for k,_ in m.cles(h): walk(k)
        if h=='base': walk('q5r')      # rim screws: only with a mount on the base
    D={}
    for k in dict.fromkeys(K):
        f,n=m.fichier(k)
        if n is None or os.environ.get('LIB','') not in f: continue
        if f not in D: D[f]=App.openDocument(m.RACINE+f+'.FCStd',True)
        o=D[f].getObject(n); s=o.Shape.copy(); s.Placement=App.Placement(); ko=[i for i,z in enumerate(s.Solids) if not z.isValid()]; print('   not valid in FreeCAD:',ko) if ko else None; C=json.load(open(m.ICI+'/json/couleurs/'+f.replace('/','__')+'.json')).get(n)
        F=[c for q,c in C for _ in range(q)] if isinstance(C[0],list) else [C]*len(s.Faces); L=[]; i=0; hs={}
        for x,c in zip(s.Faces,F): hs.setdefault(x.hashCode(),[]).append((x,c))
        for z in s.Solids:
            a=z.Faces[0]; c=next((c for x,c in hs.get(a.hashCode(),[]) if x.isSame(a)),F[0]); g=z.CenterOfMass; L.append(dict(volume=z.Volume,com=[g.x,g.y,g.z],color=c))
        lab=(m.BIB.get(n) or (0,o.Label))[1]; lab=lab if m.codes.coupe(lab)[0]!=m.codes.coupe(o.Label)[0] else o.Label   # p16 has a wrong name in the library
        p=os.path.join(OUT,os.path.basename(f)); os.makedirs(p,exist_ok=True); p=os.path.join(p,m.codes.simple(lab)); s.exportStep(p+'.step'); w=getattr(m,'WIRES',{}).get(n)
        if w and len(s.Solids)>w: Part.makeCompound(s.Solids[w:]).exportStep(p+'.plugs.step')      # HEMY v2.1: the wires are drawn again, only the plugs are taken as they are
        json.dump(dict(key=k,file=f,object=n,label=lab,note=o.Label2,solids=L,faces=len(s.Faces),colours=len(F),loose=len(s.Shells)-sum(len(z.Shells) for z in s.Solids)),open(p+'.json','w'),ensure_ascii=False)
        print('OK',f.split('/')[-1],'|',lab,'|',len(L),'solids',len(s.Faces),'faces, loose shells',len(s.Shells)-sum(len(z.Shells) for z in s.Solids),'colours',len(F),flush=True)
