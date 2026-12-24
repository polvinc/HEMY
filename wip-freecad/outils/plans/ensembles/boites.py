"""boxes of every part of every sub-assembly, in the axes of its sub-assembly -> boites.json. ../../fc.sh boites.py"""
import os,sys,json,time
if not os.environ.get('BFAIT'):
    os.environ['BFAIT']='1'; sys.stdout.reconfigure(encoding='utf-8'); sys.dont_write_bytecode=True
    I=os.environ['ICI_ENS']; sys.path.insert(0,os.path.dirname(os.path.dirname(I))); import monture as m, FreeCAD as App
    App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True); D={}; F={}
    def forme(k):
        if k not in F:
            f,n=m.fichier(k)
            if f not in D: D[f]=App.openDocument(m.RACINE+f+'.FCStd',True)
            o=D[f].getObject(n) if n else next(o for o in D[f].Objects if o.TypeId=='PartDesign::Body')
            s=o.Shape.copy(); s.Placement=App.Placement(); F[k]=(s,o.Name,round(s.Volume,1) if s.Solids else 0)
        return F[k]
    R={}
    for k,s in m.se().items():
        L=[]
        for g in('parts','vis'):
            for kk,lab,M in s[g]:
                sh,nom,vol=forme(kk); B=[]
                for r in M:
                    x=sh.copy(); x.Placement=App.Placement(App.Matrix(*[q for l in r for q in l],0,0,0,1)); b=x.BoundBox; B.append([round(q,2) for q in(b.XMin,b.YMin,b.ZMin,b.XMax,b.YMax,b.ZMax)])
                L.append(dict(key=kk,label=lab,g=g,fichier=m.fichier(kk)[0],objet=nom,M=M,boites=B,vol=vol))
        R[k]=dict(label=s['label'],note=s['note'],pieces=L,sub=[(a,M) for a,M in s['sub']])
    json.dump(R,open(I+'/boites.json','w'),ensure_ascii=False); print('fait',len(R),sum(len(q['pieces']) for q in R.values())); sys.stdout.flush(); os._exit(0)
