"""boxes and places of every part of every sub-assembly file, in the axes of its sub-assembly -> boites.json.  ICI_ENS=<this folder> ../../fc.sh boites.py"""
import os,sys,json
if not os.environ.get('BFAIT'):
    os.environ['BFAIT']='1'; sys.stdout.reconfigure(encoding='utf-8'); sys.dont_write_bytecode=True
    I=os.environ['ICI_ENS']; sys.path.insert(0,os.path.dirname(os.path.dirname(I))); import monture as m, FreeCAD as App, Part
    App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True); R={}; F={}
    def rangs(P): q=P.toMatrix(); return [[q.A[4*i+j] for j in range(4)] for i in range(3)]
    for k,s in m.se().items():
        d=App.openDocument(m.RACINE+s['file']+'.FCStd',True); L=[]; vis={l for _,l,_ in s['vis']}
        for o in d.Objects:
            if o.TypeId!='App::Link' or o.LinkedObject is None or not hasattr(o.LinkedObject,'Shape'): continue
            src=o.LinkedObject; P=[o.Placement*q for q in o.PlacementList] if o.ElementCount else [o.Placement]; c=(src.Document.Name,src.Name)
            if c not in F: F[c]=src.Shape.copy(); F[c].Placement=App.Placement()
            B=[]
            for p in P: x=F[c].copy(); x.Placement=p; b=x.BoundBox if 'cab_' in src.Name or 'fils' in src.Name else x.optimalBoundingBox(False,False); B.append([round(q,2) for q in(b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax)])
            f=os.path.relpath(src.Document.FileName,m.RACINE)[:-6]; L.append(dict(key=f'{f}|{src.Name}',label=o.Label,note=o.Label2,g='vis' if o.Name.startswith('V') and o.Name[1:2].isdigit() else 'parts',fichier=f,objet=src.Name,M=[rangs(p) for p in P],boites=B))
        R[k]=dict(label=s['label'],note=s['note'],pieces=L,sub=[(a,M) for a,M in s['sub']])
    for k in R:      # a file also lists the parts of its own sub-assembly: keep them once
        for a,_ in R[k]['sub']: F2={p['label'] for p in R[a]['pieces']}; R[k]['pieces']=[p for p in R[k]['pieces'] if p['label'] not in F2 and not (k!='frein' and p['label'].startswith('C05')) and not p['label'].startswith('Visserie - ')]
    json.dump(R,open(I+'/boites.json','w'),ensure_ascii=False); print('fait',len(R),sum(len(q['pieces']) for q in R.values())); sys.stdout.flush(); os._exit(0)
