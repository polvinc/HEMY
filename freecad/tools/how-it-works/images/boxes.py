"""Place and box of every part of every sub-assembly file, in the axes of its sub-assembly -> boxes.json (read by scenes.py, which needs no FreeCAD).
../../fc.sh boxes.py                    all the sub-assemblies, about 2 minutes
ONLY=foot,frame ../../fc.sh boxes.py    only these ones, the others are kept as they are"""
import os,sys,json
if not os.environ.get('BOXES_DONE'):      # FreeCAD runs a script twice: once is enough
    os.environ['BOXES_DONE']='1'; sys.stdout.reconfigure(encoding='utf-8'); sys.dont_write_bytecode=True
    TOOLS=os.environ['HEMY_OUTILS']; OUT=os.environ.get('BOXES',TOOLS+'/how-it-works/images/boxes.json'); sys.path.insert(0,TOOLS); import monture as m, FreeCAD as App, Part
    App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True)
    ONLY=[k for k in os.environ.get('ONLY','').split(',') if k]; SUBS=m.se(); R=json.load(open(OUT)) if ONLY and os.path.exists(OUT) else {}; shapes={}
    def rows(P): q=P.toMatrix(); return [[q.A[4*i+j] for j in range(4)] for i in range(3)]
    for k,s in SUBS.items():
        if ONLY and k not in ONLY: continue
        d=App.openDocument(m.RACINE+s['file']+'.FCStd',True); L=[]
        for o in d.Objects:
            if o.TypeId!='App::Link' or o.LinkedObject is None or not hasattr(o.LinkedObject,'Shape'): continue
            src=o.LinkedObject; P=[o.Placement*q for q in o.PlacementList] if o.ElementCount else [o.Placement]; c=(src.Document.Name,src.Name)
            if c not in shapes: shapes[c]=src.Shape.copy(); shapes[c].Placement=App.Placement()
            B=[]
            for p in P:
                x=shapes[c].copy(); x.Placement=p; b=x.BoundBox if 'cab_' in src.Name or 'fils' in src.Name else x.optimalBoundingBox(False,False)      # the exact box of a cable takes too long
                B.append([round(q,2) for q in(b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax)])
            f=os.path.relpath(src.Document.FileName,m.RACINE)[:-6]
            L.append(dict(key=f'{f}|{src.Name}',label=o.Label,note=o.Label2,file=f,object=src.Name,M=[rows(p) for p in P],boxes=B))
        for a,_ in s['sub']:      # a file also lists the parts of its own sub-assembly: keep them once
            own={l for _,l,_ in SUBS[a]['parts']+SUBS[a]['vis']}; L=[p for p in L if p['label'] not in own and not p['label'].startswith('Screws - ')]
        R[k]=dict(label=s['label'],note=s['note'],parts=L,sub=[(a,M) for a,M in s['sub']])
    json.dump({k:R[k] for k in SUBS if k in R},open(OUT,'w'),ensure_ascii=False); print('done:',len(R),'sub-assemblies,',sum(len(q['parts']) for q in R.values()),'parts'); sys.stdout.flush(); os._exit(0)
