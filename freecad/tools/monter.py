"""Builds one sub-assembly (SE=<key of monture.se()>) or one complete mount (HAUT=v20|kits|base). Run with freecadcmd."""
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
            p,q=A[0],B[0]; x=y=(0,0,0,None); vx=lambda P:P.sub+'Vertex1'; ra,rb=[p.comp,[vx(p)]*2],[q.comp,[vx(q)]*2]; JointObject.Joint(j,0); j.Label='Fixed - '+nom; j.Label2='Position taken from the original drawing'
        else:
            n,p,x,q,y=b; JointObject.Joint(j,typ); j.Label=nom if typ else 'Fixed - '+nom; j.Label2=f'{"Common axis" if typ else "Common hole"} with {p.comp.Label}'; ra,rb=[p.comp,[x[3]]*2],[q.comp,[y[3]]*2]
        pa,pb=UtilsAssembly.findPlacement(ra),UtilsAssembly.findPlacement(rb)
        d=(p.pl*pa).inverse()*(q.pl*pb); j.Offset1=d; j.Proxy.setJointConnectors(j,[ra,rb]); remet(); ecarts.append((nom,p.comp.Label,round(d.Base.Length,3))); return j
    def tige(asm,k,lab,L,nom):
        o=asm.newObject('App::Link',nom); src=source(k); o.LinkedObject=src; o.Label=lab; o.Label2=src.Label2
        if len(L)>1: o.ShowElement=False; o.ElementCount=len(L); o.PlacementList=[mat(x) for x in L]
        else: o.Placement=mat(L[0])
        return o,src
    def nouveau(f,lab,note):
        p=m.RACINE+f+'.FCStd'; os.makedirs(os.path.dirname(p),exist_ok=True); d=App.newDocument('Assemblage'); d.saveAs(p); d.Label=lab
        if BASE: d.addObject('App::VarSet','Settings')   # made first: it is then at the top of the tree
        a=d.addObject('Assembly::AssemblyObject','Assemblage'); a.Type='Assembly'; a.Label=lab; a.Label2=note; jg=UtilsAssembly.getJointGroup(a); jg.Label='Joints'; return d,a,jg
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
    S=m.se(); NOM={}; BASE=any(q[3]=='base' for q in m.HAUT[os.environ['HAUT']][1]) if os.environ.get('HAUT') else False      # a file with the Polar Base has the table Settings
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
                    g=asm.newObject('App::Part','G_'+kk); g.Label=lab; o,src=tige(g,kk,lab.split(' (×')[0]+' - series',L,kk); PC.append((g,(src,L,o)))
                else: o,src=tige(asm,kk,lab,L,kk); PC.append((o,(src,L)))
            for kk,pl in s['sub']: l=lien_se(asm,kk,S); d.recompute(); l.Placement=mat(pl); PC.append((l,None))
            vis=None
            if s['vis']:
                vis=asm.newObject('App::Part','Screws'); vis.Label='Screws - '+s['label']; vis.Label2='Screws, nuts, washers and spacers'; vis.Origin.Visibility=False if hasattr(vis,'Origin') else None; VP=[]
                for i,(kk,lab,L) in enumerate(s['vis']):
                    o,src=tige(vis,kk,lab,L,f'V{i+1}_{kk}'); VP.append((o,src,L))
            d.recompute(); PC=[(o,pieces_se(o) if q is None else [Piece(o,'',q[0],mat(q[1][0])) if len(q)<3 else Piece(o,q[2].Name+'.',q[2],P0)]) for o,q in PC]; VP=[Piece(vis,o.Name+'.',q if len(L)<2 else o,mat(L[0]) if len(L)<2 else P0) for o,q,L in (VP if vis else [])]
            nominal(); g=jg.newObject('App::FeaturePython','Base'); JointObject.GroundedJoint(g,PC[0][0]); g.Label='Ground - '+PC[0][0].Label; g.Label2='Reference part of the sub-assembly'; pose=list(PC[0][1])
            for o,q in PC[1:]: liaison(jg,0,o.Label,pose,q); pose+=q
            if vis: liaison(jg,0,vis.Label,pose,VP)
        else:
            haut=os.environ['HAUT']; lab,LI=m.HAUT[haut]; pose=m.pose27(48,0) if BASE else {}; AXES=any(q[3]!='base' for q in LI); Fm=mat(pose['mount']) if pose else P0      # AXES: with a mount on the base
            d,asm,jg=nouveau(lab,lab,'Set at 48° of latitude. X = east, Y = towards the pole, Z = up' if pose else 'Home position: telescope at the pole. Drawn in the axes of the mount: RA = Z, DEC = X at 70 mm'); K={}; BL={}; tete=[]
            for n,ks,note,role in LI:      # one line of the tree = one product and one moving body
                b=asm.newObject('App::Part','Block') if len(ks)>1 else None
                if b: b.Label=n; b.Label2=note
                for k in ks:
                    l=K[k]=lien_se(b or asm,k,S)
                    if b: BL[k]=b
                    else: l.Label=n
                tete.append((b or K[ks[0]],ks,role))
            if pose:
                d.recompute()
                for o,ks,role in tete:
                    if role=='base':
                        for k in ks: K[k].Placement=mat(pose[k])
                    else: o.Placement=Fm
            nominal(); i=Fm.inverse(); ref={k:[Piece(q.comp,q.sub,q.src,i*q.pl) for q in pieces_se(l,BL.get(k))] for k,l in K.items() if k not in pose}   # the parts, in the axes of the mount
            if pose:   # the base is a closed loop (tilt plate, bar, rod, yoke): FreeCAD cannot drag it with the mouse. A table of angles places every sub-assembly
                R=d.getObject('Settings'); R.Label='Settings - '+('latitude, azimuth, motors, RA and DEC' if AXES else 'latitude, azimuth and motors'); R.Label2='Type an angle: everything moves to its place, wheels included'
                for n,ty,v,t in(('Latitude','Angle','48 deg','From 30.5° to 60.5°'),('Azimuth','Angle','0 deg','From -6° to +6° in use, stops at 6.5°; + = towards the east'),('Motors','Bool',True,'true = with the motors and the electronics box, false = without'))+((('RA','Angle','0 deg','From -105° to +90° (limits of the firmware); 0 = home position'),('DEC','Angle','0 deg','From -180° to +180°; 0 = home position')) if AXES else ()): R.addProperty('App::Property'+ty,n,'1 To set',t); setattr(R,n,v)
                for n,ty,e,t in m.CALCUL27+(m.CALCUL27_AXES if AXES else []): R.addProperty('App::Property'+ty,n,'2 Calculated',t); R.setExpression(n,e); R.setEditorMode(n,1)
                d.recompute(); mont=m.EXPR27['q5']+' * '+m.place27(mat(m.inv(pose['q5']))*Fm)
                for l,e in [(K[k],m.EXPR27[k]) for _,ks,_,role in LI if role=='base' for k in ks]+[(o,mont+('' if role=='ground' else m.EXPR27_RA+(m.EXPR27_DEC if role=='DEC' else ''))) for o,_,role in tete if role!='base']:
                    q=App.Placement(l.Placement); l.setExpression('Placement',e); d.recompute(); x=(q.inverse()*l.Placement); assert x.Base.Length<1e-6 and min(x.Rotation.Angle,2*math.pi-x.Rotation.Angle)<1e-8,(l.Label,x)
                for k,e in m.VU27.items():
                    if k in K: K[k].setExpression('Visibility',e)
                for l,_,_ in tete:
                    g=jg.newObject('App::FeaturePython','Ground'); JointObject.GroundedJoint(g,l); g.Label='Placed by Settings - '+l.Label
                nominal()
            else:
                C={}      # moving body -> its parts, for the joints
                for o,ks,role in tete:
                    Q=[p for k in ks for p in ref[k]]
                    if role in C: liaison(jg,0,o.Label,C[role],Q); C[role]=C[role]+Q; continue
                    if role=='ground': g=jg.newObject('App::FeaturePython','Ground'); JointObject.GroundedJoint(g,o); g.Label='Ground - '+o.Label; g.Label2='Fixed on the tripod'
                    elif role=='RA': j=liaison(jg,1,'RA - pivot (-105° to +90°)',C['ground'],Q[:1],droite(V(),V(0,0,1))); j.EnableAngleMin=j.EnableAngleMax=True; j.AngleMin,j.AngleMax=-105,90
                    else: j=liaison(jg,1,'DEC - pivot (-180° to +180°)',[p for p in C['RA'] if 'A02' in p.sub],Q[:1],droite(V(0,0,70),V(1,0,0))); j.EnableAngleMin=j.EnableAngleMax=True; j.AngleMin,j.AngleMax=-180,180
                    C[role]=Q
            t=d.addObject('App::TextDocument','ReadMe'); t.Label='Read me - colours and axes'; t.Text='\n'.join(m.LISEZ[haut])
        avant=NOM; bouge=[(d.getObject(n).Label,round((d.getObject(n).Placement.Base-q.Base).Length,3)) for n,q in NOM.items() if (d.getObject(n).Placement.Base-q.Base).Length>1e-6 or (d.getObject(n).Placement.inverse()*q).Rotation.Angle>1e-6]
        if bouge: print('   moved while placing:',bouge)
        for n,q in NOM.items(): d.getObject(n).Placement=q
        d.recompute(); r=asm.solve(); d.recompute()
        mv=max([(avant[n].Base-d.getObject(n).Placement.Base).Length+(avant[n].inverse()*d.getObject(n).Placement).Rotation.Angle*100 for n in avant] or [0])
        err=[(o.Label,o.State) for o in d.Objects if 'Invalid' in o.State or 'Error' in o.State]
        d.save(); print('OK' if r==0 and mv<1e-4 and not err else 'PROBLEM',d.Label,'solve',r,'max displacement',f'{mv:.1e}','erreurs',err,'liaisons',len(jg.Group),round(os.path.getsize(d.FileName)/1e6,2),'Mo')
        for e in ecarts:
            if e[2]>.02 or os.environ.get('LOGS'): print('   ',e)
    except Exception: traceback.print_exc(file=sys.stdout)
