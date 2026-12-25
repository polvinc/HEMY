import os,sys,json
if not os.environ.get('YD'):
    os.environ['YD']='1'; S=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,S+'../../../freecad/tools')
    import monture as m, FreeCAD as App, glob
    App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True)
    sc=json.load(open(S+'mesh/scene.json')); ks={q[0] for s in sc['se'].values() for q in s['parts']+s['vis']}; by={}; R={}
    for k in ks:
        f=m.fichier(k)[0]
        if not f.startswith('parts/cables/'): by.setdefault(f,[]).append(k)
    for f in by:
        d=App.openDocument(m.RACINE+f+'.FCStd',True)
        for k in by[f]:
            nm=m.fichier(k)[1]; o=d.getObject(nm) if nm else next(o for o in d.Objects if o.TypeId=='PartDesign::Body'); q=o.Shape.Placement.Matrix.A; R[k]=list(q)
        App.closeDocument(d.Name)
    json.dump(R,open(S+'mesh/plc.json','w')); print('fini',len(R),sum(1 for v in R.values() if abs(v[3])+abs(v[7])+abs(v[11])>1e-6))
