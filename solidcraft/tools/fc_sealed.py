"""Runs inside FreeCAD (see README.md): the mount in the sealed body, for assemble.py and bought.py.
OUT=<folder> ../../freecad/tools/fc.sh $PWD/fc_sealed.py
Writes sealed.json next to this script (the groups, the lines of the tree, the file of every part: the description of freecad/tools/sealed_body_assembly.py), and the bought parts of the sealed body as STEP files with their colours."""
import os, sys, json
if not os.environ.get('SEALEDDONE'):
    os.environ['SEALEDDONE']='1'; os.environ['SBADONE']='1'; T=os.environ['HEMY_OUTILS'].rstrip('/'); sys.path.insert(0,T); import FreeCAD as App, sealed_body_assembly as A
    m=A.m; S={k:v for k,v in A.se().items() if k in A.GROUPS+('ra_motor','brake')}; K=list(dict.fromkeys(p[0] for q in S.values() for p in q['parts']+q['vis'])); NOTE={n:note for n,_,note,_,_ in A.w.achetes()}
    json.dump(dict(name=A.NAME,lines=A.LINES,groups=S,files={k:list(m.fichier(k)) for k in K}),open(os.path.join(T,'..','..','solidcraft','tools','sealed.json'),'w'),ensure_ascii=False,indent=0)
    p=os.path.join(os.environ['OUT'],os.path.basename(A.LIB)); os.makedirs(p,exist_ok=True); d=App.openDocument(m.RACINE+A.LIB+'.FCStd',True)
    for o in d.Objects:
        if o.TypeId!='Part::Feature' or o.Label not in A.BOUGHT: continue
        s=o.Shape.copy(); s.Placement=App.Placement(); f=os.path.join(p,m.codes.simple(o.Label)); s.exportStep(f+'.step')
        json.dump(dict(key=o.Label,file=A.LIB,object=o.Name,label=o.Label,note=NOTE[o.Label],solids=[dict(volume=z.Volume,com=list(z.CenterOfMass),color=A.colour(o.Label)) for z in s.Solids],faces=len(s.Faces),colours=1,loose=0),open(f+'.json','w'),ensure_ascii=False)
    print('SEALED',len(S),'groups',len(K),'files',sum(len(q[2]) for v in S.values() for q in v['parts']+v['vis']),'parts',len(os.listdir(p))//2,'bought')
