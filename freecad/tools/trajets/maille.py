import os,sys,time
if not os.environ.get('MAI'):
    os.environ['MAI']='1'; sys.stdout.reconfigure(encoding='utf-8'); import FreeCAD as App, Part, json, numpy as np
    O=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,O); import monture as m
    h=os.environ['HAUT']; t=time.time()
    App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True); d=App.openDocument(m.RACINE+m.HAUT[h][0]+'.FCStd',True); asm=d.getObject('Assemblage'); R=[]
    def va(o,chemin,se):
        t=o.getLinkedObject(True)
        if o.TypeId=='Assembly::AssemblyLink' or t.TypeId=='App::Part':
            for c in (o if o.TypeId=='Assembly::AssemblyLink' else t).Group:
                if hasattr(c,'Placement') and c.TypeId!='App::Origin': va(c,chemin+c.Name+'.',se)
        else: R.append((se,o.Label,Part.getShape(asm,chemin,needSubElement=False)))
    for o in asm.Group:
        if o.TypeId=='Assembly::AssemblyLink': va(o,o.Name+'.',o.Label)
    P=[];T=[];N=[];K=[];n=0
    for se,l,s in R:
        for i,q in enumerate(s.Solids):
            v,f=q.tessellate(.15); 
            if not v: continue
            P.append(np.array([(a.x,a.y,a.z) for a in v],'f4')); T.append(np.array(f,'i4')+n); K.append(np.full(len(f),len(N),'i4')); N.append(se+' | '+l+f' #{i}'); n+=len(v)
    np.savez(os.environ.get('HEMY_TRAJETS','/tmp/hemy-trajets')+'/maille_'+h+'.npz',P=np.concatenate(P),T=np.concatenate(T),K=np.concatenate(K),N=np.array(N)); print(h,len(N),'solides',n,'points',sum(map(len,T)),'triangles',round(time.time()-t),'s',flush=True); os._exit(0)
