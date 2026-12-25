"""standard sheet: front view, view from above under it, view from the left beside it (first angle), 3D views, overall sizes, holes, notes"""
from mep import *
class Std:
    def __init__(s,p,ref,titre,mat,notes,etat,k=None,fini='',densite=1.27,face=None,gauche=None,isos=((1,-1,.8),(-1,1,-.8)),taps=None,axes=(True,True,True),tol='ISO 2768-m',iso_k=None,table='dessus',haut=0,monte=0,kmax=10,masse=None,trous_h=2.6,x_iso=338,noms=None,projet='HEMY'):
        """face = y of a section instead of the front view, gauche = x of a section instead of the view from the left; haut = extra room between the views"""
        p.taps=taps or {}; b=p.sh.optimalBoundingBox(False,False); L,P,Hh=b.XLength,b.YLength,b.ZLength; s.p,s.b=p,b
        n=1+sum(1+int(larg(t,2.6)*1.04//200) for t in notes); yn=16+n*2.6*1.75; bas=yn+6
        if k is None: k=next((q for q in (10,5,4,3,2,1.5,1,.5) if q<=kmax and (L+P)*q+78<=212 and (Hh+P)*q+66+haut<=284-bas),.5)
        s.k=k; f=s.f=p.feuille(ref,titre,mat,ech(k),'A3',fini,tol=tol,etat=etat,notes=notes,densite=densite,masse=masse,projet=projet)
        lib=284-bas-(Hh+P)*k; e=min(16+haut/2,lib/3); x1=22+24+L*k/2; yd=bas+max(18,e)+P*k/2+monte; yf=yd+P*k/2+max(26,min(38+haut,lib-max(18,e)-14-monte))+Hh*k/2; xg=x1+L*k/2+34+P*k/2; nm=noms or {}
        s.dessus=f.vue('dessus',(x1,yd),k,nm.get('dessus','VUE DE DESSUS'),axes=axes[1])
        s.face=f.vue('face',(x1,yf),k,nm.get('face','VUE DE FACE'),axes=axes[0]) if face is None else f.coupe(s.dessus,'A',(b.Center.x,face,b.Center.z),(0,-1,0),(x1,yf),k,U=(0,0,1))
        s.gauche=f.vue('gauche',(xg,yf),k,nm.get('gauche','VUE DE GAUCHE'),axes=axes[2]) if gauche is None else f.coupe(s.face,'B' if face is not None else 'A',(gauche,b.Center.y,b.Center.z),(-1,0,0),(xg,yf),k,U=(0,0,1))
        s.table,s.isos,s.iso_k,s.x_iso,s.trous_h,s.xg,s.yd=table,isos,iso_k,x_iso,trous_h,xg,yd
    def fin(s,L=True,P=True,H=True,x=None,y=None,**k):
        f,b=s.f,s.b
        rond=L and P and abs(b.XLength-b.YLength)<.01 and any(abs(c[2]-b.XLength/2)<.02 for c in s.dessus.cercles_vus())
        if L: s.dessus.h(b.XMin,b.XMax,'B',None,'Ø<>' if rond else '<>')
        if P and not rond: s.dessus.w(b.YMin,b.YMax,'G')
        if H: s.face.w(b.ZMin,b.ZMax,'G')
        r=f.x1-226; d=math.sqrt(b.XLength**2+b.YLength**2+b.ZLength**2); n=len(s.isos); kk=s.iso_k or max(q for q in (.25,.3,.4,.5,.6,.8,1,1.25,1.5,1.75,2,2.5,3,4,5,6,8,10) if q*d<=(95 if n>1 else 120)) ; y0=282
        if s.isos:
            pas_=(282-66)/n if not (s.table and getattr(getattr(s,s.table),'trous',None)) or n==1 else 100
            for i,q in enumerate(s.isos): iv=f.iso((s.x_iso,282-pas_*(i+.5)),kk,q,'VUE 3D' if q[2]>0 else 'VUE 3D, DE DESSOUS'); s.vues3d=getattr(s,'vues3d',[])+[iv]
        if s.table:
            v=getattr(s,s.table)
            if v.trous and not getattr(v,'orig',None) and 'zero' not in k:      # the zero of the table is always drawn: the axes of the model, or else a corner of the part
                q=k.get('sens',(1,1)); B=[((v.box[i]-v.f0[i])/v.k+v.o[i],(v.box[i+2]-v.f0[i])/v.k+v.o[i]) for i in(0,1)]; z=tuple(0 if lo-.01<=0<=hi+.01 else lo if e>0 else hi for (lo,hi),e in zip(B,q))
                v.origine(*z,k.get('noms','XY'),7.,q); k['zero']=z; k.setdefault('titre','TROUS, DEPUIS LE REPÈRE ROUGE')
            if v.trous: v.table_trous(x if x is not None else min(s.xg-10,235),y if y is not None else s.yd+s.b.YLength*s.k/2+4,h=s.trous_h,ligne=4.8,**k)
        f.notes(22,16+(1+sum(1+int(larg(t,2.6)*1.04//200) for t in f.liste))*2.6*1.75,200); return f
