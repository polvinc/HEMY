"""FreeCAD headless: every library shape -> npz mesh with a colour per triangle, and the list of instances of each mount."""
import os,sys,json,time
if not os.environ.get('XDONE'):
    os.environ['XDONE']='1'; S=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,S+'../../../freecad/tools')
    import monture as m, FreeCAD as App, Part, numpy as np, glob
    App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True)
    part=int(os.environ.get('PARTIE','0')); n=int(os.environ.get('SUR','1'))
    SE=m.se(); inst={}
    for h,(f,lab,L) in m.HAUT.items(): inst[h]=[k for k,_ in L]
    ses={k:dict(label=s['label'],parts=[[kk,l,M] for kk,l,M in s['parts']],vis=[[kk,l,M] for kk,l,M in s['vis']],sub=[[kk,p] for kk,p in s['sub']]) for k,s in SE.items()}
    if part==0: json.dump(dict(haut=inst,se=ses,pose={str(l):m.pose24(l,0) for l in (20,48,65)}),open(S+'mesh/scene.json','w'))
    keys=sorted({q[0] for h in inst.values() for k in h for q in ses[k]['parts']+ses[k]['vis']}|{q[0] for q in ses['frein']['parts']+ses['frein']['vis']})
    by={}
    for k in keys: by.setdefault(m.fichier(k)[0],[]).append(k)
    col={}
    for j in glob.glob(m.ICI+'/json/couleurs/*.json'): col[os.path.basename(j)[:-5].replace('__','/')]=json.load(open(j))
    F=sorted(f for f in by if not f.startswith('parts/cables/')); F=[f for f in F if any(not os.path.exists(S+'mesh/'+k.replace(':','_')+('_up' if k in('B01','B02','B03') else '')+'.npz') for k in by[f])]; F=[f for i,f in enumerate(F) if i%n==part]; tot=0
    for f in F:
        t=time.time(); d=App.openDocument(m.RACINE+f+'.FCStd',True)
        for k in by[f]:
            out=S+'mesh/'+k.replace(':','_')+('_up' if k in('B01','B02','B03') else '')+'.npz'
            if os.path.exists(out): continue
            nm=m.fichier(k)[1]; o=d.getObject(nm) if nm else next(o for o in d.Objects if o.TypeId=='PartDesign::Body'); s=o.Shape.copy(); s.Placement=App.Placement()
            c=None
            if k in m.P20: c=m.C[m.P20[k][2]]
            elif k in m.PK: c=m.C[m.PK[k][1]]
            else: c=col.get(f,{}).get(nm)
            fc=[]
            if c and isinstance(c[0],list):
                for q,x in c: fc+= [x]*q
            else: fc=[c or [.5,.5,.5]]*len(s.Faces)
            tol={'pcb01':.3,'red_sortie':.4,'red_onde':.4,'red_corps':.4,'pcb07':.25,'pcb08':.25,'frein':.2,'contrepoids':.12}.get(k,.25 if k.startswith('fils') else .07)
            s.tessellate(tol); V=[];T=[];CC=[];b=0
            for fa,x in zip(s.Faces,fc):
                v,tr=fa.tessellate(tol)
                if not tr: continue
                V.append(np.array([(p.x,p.y,p.z) for p in v],'f4')); T.append(np.array(tr,'i4')+b); b+=len(v); CC.append(np.tile(np.array(x[:3],'f4'),(len(tr),1)))
            V=np.vstack(V);T=np.vstack(T);CC=np.vstack(CC)
            q=np.round(V,3); u,i,inv=np.unique(q,axis=0,return_index=True,return_inverse=True); T=inv.reshape(-1)[T]; ok=(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2])
            np.savez(out,v=V[i],t=T[ok].astype('i4'),c=CC[ok],nf=len(s.Faces),nc=len(fc)); tot+=ok.sum()
        App.closeDocument(d.Name); print(f,len(by[f]),'pieces',round(time.time()-t,1),'s',tot,flush=True)
    print('FINI',part,tot)
