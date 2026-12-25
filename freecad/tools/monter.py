"""Builds one sub-assembly (SE=<key of monture.se()>) or one complete mount (HAUT=v20|kits|base|tout). Run with freecadcmd."""
import os,sys,json,math,traceback
if not os.environ.get('MONDONE'):
    os.environ['MONDONE']='1'; sys.stdout.reconfigure(encoding='utf-8')
    O=os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,O); import monture as m, Part, FreeCAD as App
    sys.path.append(App.getHomePath()+'Mod/Assembly'); import JointObject, UtilsAssembly
    App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True)
    V=App.Vector; P0=App.Placement()
    def mat(r): return App.Placement(App.Matrix(*[x for l in r for x in l],0,0,0,1))
    DOCS={}
    def source(k):
        f,n=m.fichier(k)
        if f not in DOCS: DOCS[f]=App.openDocument(m.RACINE+f+'.FCStd',True)
        d=DOCS[f]; return d.getObject(n) if n else next(o for o in d.Objects if o.TypeId=='PartDesign::Body')
    CER={}
    def cercles(o):
        """circular edges of a source object, in its own axes: (centre, axis, radius, name)"""
        if o not in CER:
            s=Part.getShape(o) if getattr(o,'ElementCount',0) else o.Shape.copy(); s=s.copy(); s.Placement=P0; r=[]
            for i,e in enumerate(s.Edges,1):
                try: c=e.Curve
                except Exception: continue
                if c.TypeId=='Part::GeomCircle' and c.Radius>.45: r.append((c.Center,c.Axis,c.Radius,f'Edge{i}'))
            if len(r)>1500: r=[x for x in r if 1.4<x[2]<4][:1500]
            CER[o]=r
        return CER[o]
    def droite(c,a):
        """key of an axis line, for the search of parts on the same axis"""
        a=V(a).normalize(); a=-a if (round(a.x,4),round(a.y,4),round(a.z,4))<(0,0,0) else a; q=c-a*c.dot(a); return tuple(round(x,2)+0. for x in(*a,*q))
    class Piece:
        def __init__(s,comp,sub,src,pl): s.comp,s.sub,s.src,s.pl=comp,sub,src,pl
        def liste(s): return [(s.pl.multVec(c),s.pl.Rotation.multVec(a),r,s.sub+n) for c,a,r,n in cercles(s.src)]
    def meilleur(A,B,axe=None):
        """best pair of circles on the same axis: contact first, then same radius, then the first part (the base)"""
        T={}; best=None
        for ip,p in enumerate(A):
            for x in p.liste(): T.setdefault(droite(x[0],x[1]),[]).append((ip,p,x))
        for q in B:
            for y in q.liste():
                k=droite(y[0],y[1])
                if axe and k!=axe: continue
                for ip,p,x in T.get(k,()):
                    n=(round((x[0]-y[0]).Length,2),round(abs(x[2]-y[2]),2),ip,-round(x[2],2))
                    if best is None or n<best[0]: best=(n,p,x,q,y)
        return best
    ecarts=[]
    def liaison(jg,typ,nom,A,B,axe=None):
        b=meilleur(A,B,axe); j=jg.newObject('App::FeaturePython','Liaison')
        if not b:  # no common axis: the first corner of each part, with the offset read from the drawing
            p,q=A[0],B[0]; x=y=(0,0,0,None); vx=lambda P:P.sub+'Vertex1'; ra,rb=[p.comp,[vx(p)]*2],[q.comp,[vx(q)]*2]; JointObject.Joint(j,0); j.Label='Fixe - '+nom; j.Label2='Position reprise du dessin d\'origine'
        else:
            n,p,x,q,y=b; JointObject.Joint(j,typ); j.Label=nom if typ else 'Fixe - '+nom; j.Label2=f'{"Axe commun" if typ else "Trou commun"} avec {p.comp.Label}'; ra,rb=[p.comp,[x[3]]*2],[q.comp,[y[3]]*2]
        pa,pb=UtilsAssembly.findPlacement(ra),UtilsAssembly.findPlacement(rb)
        d=(p.pl*pa).inverse()*(q.pl*pb); j.Offset1=d; j.Proxy.setJointConnectors(j,[ra,rb]); remet(); ecarts.append((nom,p.comp.Label,round(d.Base.Length,3))); return j
    def tige(asm,k,lab,L,nom):
        o=asm.newObject('App::Link',nom); src=source(k); o.LinkedObject=src; o.Label=lab; o.Label2=src.Label2
        if len(L)>1: o.ShowElement=False; o.ElementCount=len(L); o.PlacementList=[mat(x) for x in L]
        else: o.Placement=mat(L[0])
        return o,src
    def nouveau(f,lab,note):
        p=m.RACINE+f+'.FCStd'; os.makedirs(os.path.dirname(p),exist_ok=True); d=App.newDocument('Assemblage'); d.saveAs(p); d.Label=lab
        if os.environ.get('HAUT') in('base','tout'): d.addObject('App::VarSet','Reglages')   # made first: it is then at the top of the tree
        a=d.addObject('Assembly::AssemblyObject','Assemblage'); a.Type='Assembly'; a.Label=lab; a.Label2=note; jg=UtilsAssembly.getJointGroup(a); jg.Label='Liaisons'; return d,a,jg
    def lien_se(asm,k,S):
        f=S[k]['file']; DOCS.setdefault(f,None)
        if DOCS[f] is None: DOCS[f]=App.openDocument(m.RACINE+f+'.FCStd',True)
        l=asm.newObject('Assembly::AssemblyLink','SE_'+k); l.LinkedObject=DOCS[f].getObject('Assemblage'); l.Rigid=True; l.Label=S[k]['label']; l.Label2=S[k]['note']; return l
    def pieces_se(l,bloc=None):
        """the parts seen inside a sub-assembly link, for the joints; bloc = the block of the tree that holds the link"""
        R=[]
        for o in l.Group:
            if o.TypeId!='App::Link': continue
            t=o.getLinkedObject(True)
            if t.TypeId=='App::Part' or t.isDerivedFrom('App::Part'): continue
            if getattr(o.LinkedObject,'ElementCount',0): continue
            R.append(Piece(bloc or l,(l.Name+'.' if bloc else '')+o.Name+'.',t,(bloc.Placement if bloc else P0)*l.Placement*o.Placement))
        return R
    S=m.se(); NOM={}
    def remet():
        for n,q in NOM.items():
            if d.getObject(n).Placement!=q: d.getObject(n).Placement=q
    def nominal():
        d.recompute(); NOM.update({o.Name:App.Placement(o.Placement) for o in asm.Group if hasattr(o,'Placement')})
    try:
        if os.environ.get('SE'):
            k=os.environ['SE']; s=S[k]; d,asm,jg=nouveau(s['file'],s['label'],s['note']); PC=[]
            for kk,lab,L in s['parts']:
                if len(L)>1:  # several copies: one folder with the series in it, because a joint cannot hold a series directly
                    g=asm.newObject('App::Part','G_'+kk); g.Label=lab; o,src=tige(g,kk,lab.split(' (×')[0]+' - série',L,kk); PC.append((g,(src,L,o)))
                else: o,src=tige(asm,kk,lab,L,kk); PC.append((o,(src,L)))
            for kk,pl in s['sub']: l=lien_se(asm,kk,S); d.recompute(); l.Placement=mat(pl); PC.append((l,None))
            vis=None
            if s['vis']:
                vis=asm.newObject('App::Part','Visserie'); vis.Label='Visserie - '+s['label']; vis.Label2='Vis, écrous, rondelles et entretoises'; vis.Origin.Visibility=False if hasattr(vis,'Origin') else None; VP=[]
                for i,(kk,lab,L) in enumerate(s['vis']):
                    o,src=tige(vis,kk,lab,L,f'V{i+1}_{kk}'); VP.append((o,src,L))
            d.recompute(); PC=[(o,pieces_se(o) if q is None else [Piece(o,'',q[0],mat(q[1][0])) if len(q)<3 else Piece(o,q[2].Name+'.',q[2],P0)]) for o,q in PC]; VP=[Piece(vis,o.Name+'.',q if len(L)<2 else o,mat(L[0]) if len(L)<2 else P0) for o,q,L in (VP if vis else [])]
            nominal(); g=jg.newObject('App::FeaturePython','Base'); JointObject.GroundedJoint(g,PC[0][0]); g.Label='Base - '+PC[0][0].Label; g.Label2='Pièce de référence du sous-ensemble'; pose=list(PC[0][1])
            for o,q in PC[1:]: liaison(jg,0,o.Label,pose,q); pose+=q
            if vis: liaison(jg,0,vis.Label,pose,VP)
        else:
            f,lab,L=m.HAUT[os.environ['HAUT']]; d,asm,jg=nouveau(f,lab,'Position home : télescope au pôle. Conçu dans les axes de la monture : AD = Z, DEC = X à 70 mm' if os.environ['HAUT'] in('v20','kits') else 'Réglée à 48° de latitude. X = est, Y = vers le pôle, Z = en haut'); K={}
            haut=os.environ['HAUT']; pose=m.pose24(48,0) if haut in('base','tout') else {}; Fm=mat(pose['monture']) if pose else P0
            BL={}; tient=dict(L); tete=[]      # BL: block of the tree that holds a sub-assembly; tete = what is directly in the assembly
            for q in m.ARBRE:
                P=[k for k in((q,) if isinstance(q,str) else q[1]) if k in tient]
                if not P: continue
                b=None if isinstance(q,str) else asm.newObject('App::Part','Bloc')
                if b: b.Label=q[0]; b.Label2=q[2]
                for k in P:
                    K[k]=lien_se(b or asm,k,S)
                    if b: BL[k]=b
                    if k in m.CACHE24: K[k].Visibility=False
                tete.append((b or K[P[0]],P[0]))
            if pose:
                d.recompute()
                for k,l in K.items(): l.Placement=mat(pose[k]) if k in pose else P0 if k in BL else Fm
                if 'chassis' in BL: BL['chassis'].Placement=Fm
            def vu(R,F): i=F.inverse(); return [Piece(q.comp,q.sub,q.src,i*q.pl) for q in R]   # the same parts, in the axes of the mount or of a group of the base
            nominal(); brut={k:pieces_se(l,BL.get(k)) for k,l in K.items()}; ref={k:vu(R,Fm) for k,R in brut.items() if k not in pose}; base=None
            if pose:   # the base is a closed loop (cradle, arm, screw): FreeCAD cannot drag it with the mouse. A table of angles places every sub-assembly
                R=d.getObject('Reglages'); R.Label='Réglages - '+('latitude, azimut, AD et DEC' if haut=='tout' else 'latitude et azimut'); R.Label2='Tapez un angle : tout se place, volants compris'
                for n,v,t in(('Latitude','48 deg','De 19,7° à 65,3° (butées du frein)'),('Azimut','0 deg','De -8,29° à +8,29° ; + = vers l\'ouest'))+((('AD','0 deg','De -105° à +90° (limites du firmware) ; 0 = position home'),('DEC','0 deg','De -180° à +180° ; 0 = position home')) if haut=='tout' else ()): R.addProperty('App::PropertyAngle',n,'1 À régler',t); setattr(R,n,v)
                for n,ty,e,t in m.CALCUL24+(m.CALCUL24_AXES if haut=='tout' else []): R.addProperty('App::Property'+ty,n,'2 Calculé',t); R.setExpression(n,e); R.setEditorMode(n,1)
                d.recompute(); F0=mat(m.inv(pose['b4']))*Fm
                mont=m.EXPR24['b4']+' * '+m.place24(F0)
                for l,e in [(l,m.EXPR24[k]) for k,l in K.items() if k in m.EXPR24]+[(l,mont+('' if k=='pied24' else m.EXPR24_AD+(m.EXPR24_DEC if tient[k]=='DEC' else ''))) for l,k in tete if k not in m.EXPR24]:
                    q=App.Placement(l.Placement); l.setExpression('Placement',e); d.recompute(); x=(q.inverse()*l.Placement); assert x.Base.Length<1e-6 and min(x.Rotation.Angle,2*math.pi-x.Rotation.Angle)<1e-8,(l.Label,x)
                for l,k in tete:
                    g=jg.newObject('App::FeaturePython','Base'); JointObject.GroundedJoint(g,l); g.Label='Placé par Réglages - '+l.Label
                nominal()
            for k,h in L:
                l=K[k]
                if pose or (h=='fixe' and k in BL): continue      # fixed inside its block
                if h=='sol': g=jg.newObject('App::FeaturePython','Base'); JointObject.GroundedJoint(g,l); g.Label='Base - '+l.Label; g.Label2='Fixe sur le trépied'; sol=ref[k]
                elif h=='AD': j=liaison(jg,1,'AD - pivot (-105° à +90°)',sol,ref[k][:1],droite(V(),V(0,0,1))); j.EnableAngleMin=j.EnableAngleMax=True; j.AngleMin,j.AngleMax=-105,90; base=ref[k]
                elif h=='DEC': j=liaison(jg,1,'DEC - pivot (-180° à +180°)',[p for p in base if 'A02' in p.sub],ref[k][:1],droite(V(0,0,70),V(1,0,0))); j.EnableAngleMin=j.EnableAngleMax=True; j.AngleMin,j.AngleMax=-180,180
                else: liaison(jg,0,l.Label,base+[p for q in('ad','ad23','dec') if q in ref and q!=k for p in ref[q]],ref[k])
            t=d.addObject('App::TextDocument','Legende'); t.Label='Lisez-moi - couleurs et axes'; t.Text='\n'.join(m.LISEZ[os.environ['HAUT']])
        avant=NOM; bouge=[(d.getObject(n).Label,round((d.getObject(n).Placement.Base-q.Base).Length,3)) for n,q in NOM.items() if (d.getObject(n).Placement.Base-q.Base).Length>1e-6 or (d.getObject(n).Placement.inverse()*q).Rotation.Angle>1e-6]
        if bouge: print('   déplacés pendant la pose:',bouge)
        for n,q in NOM.items(): d.getObject(n).Placement=q
        d.recompute(); r=asm.solve(); d.recompute()
        mv=max([(avant[n].Base-d.getObject(n).Placement.Base).Length+(avant[n].inverse()*d.getObject(n).Placement).Rotation.Angle*100 for n in avant] or [0])
        err=[(o.Label,o.State) for o in d.Objects if 'Invalid' in o.State or 'Error' in o.State]
        d.save(); print('OK' if r==0 and mv<1e-4 and not err else 'PROBLEME',d.Label,'solve',r,'déplacement max',f'{mv:.1e}','erreurs',err,'liaisons',len(jg.Group),round(os.path.getsize(d.FileName)/1e6,2),'Mo')
        for e in ecarts:
            if e[2]>.02 or os.environ.get('LOGS'): print('   ',e)
    except Exception: traceback.print_exc(file=sys.stdout)
