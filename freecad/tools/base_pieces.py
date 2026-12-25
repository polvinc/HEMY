"""Polar Base: the parts. PIECE=... freecadcmd base_pieces.py
Axes: b01, b02, cheeks = the fixed frame at 0 deg of azimuth (X east, Y toward the pole, Z up, Z = 0 on the tripod). b04 = frame of the cradle (pivot = X, u = Z, n = -Y). b05 = frame of the arm.
HEMY_BASE = folder "pour-freecad" of the session that designs the base: the parts are compared with its STEP files."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kitlib import *
SRC='polar-base/step/HEMY Polar Base - '
AL='Aluminium 6061-T6, usinage'; T={'M3':2.5,'M4':3.3,'M5':4.2,'M6':5.0,'M8':6.8,'M10':8.5,'M12':10.2,'3/8-16':8.0}
pol=lambda R,a:(round(R*math.cos(math.radians(a)),6),round(R*math.sin(math.radians(a)),6))
def ZY(x=0): return PL((x,0,0),(1,0,0),(0,1,0))   # sketch (y, z) seen from the east
class arc(Forme):
    """slot along an arc round the point c: middle radius R, from angle a0 to a1, width w"""
    def __init__(s,R,a0,a1,w,c=(0,0)): s.R,s.a,s.b,s.w,s.c=R,a0,a1,w,c
    def curves(s):
        c=V(float(s.c[0]),float(s.c[1]),0); P=lambda r,a:c+V(*pol(r,a)); r=float(s.w)/2; m=(s.a+s.b)/2; R=float(s.R); t=lambda a,q:P(R,a)+V(-math.sin(math.radians(a)),math.cos(math.radians(a)))*q
        return [Part.Arc(P(R+r,s.a),P(R+r,m),P(R+r,s.b)),Part.Arc(P(R+r,s.b),t(s.b,r),P(R-r,s.b)),Part.Arc(P(R-r,s.b),P(R-r,m),P(R-r,s.a)),Part.Arc(P(R-r,s.a),t(s.a,-r),P(R+r,s.a))]
    def face(s): return _face([c.toShape() for c in s.curves()])
    def draw(s,k,like=None):
        c=s.curves(); I=[k.geo(x) for x in c]; ends=[x.EndPoint for x in c]
        def e(i,p): return 1 if k.o.getPoint(I[i],1).distanceToPoint(p)<1e-6 else 2
        for i in range(4): k.add(C('Tangent',I[i],e(i,ends[i]),I[(i+1)%4],e((i+1)%4,ends[i])))
        k.at((I[0],3),s.c); k.add(C('Coincident',I[2],3,I[0],3)); q=k.geo(Part.Circle(V(float(s.c[0]),float(s.c[1]),0),V(0,0,1),float(s.R)),True); k.add(C('Coincident',q,3,I[0],3)); k.dim('Radius',(q,),s.R); k.add(C('PointOnObject',I[1],3,q)); k.add(C('PointOnObject',I[3],3,q))
        k.dim('Radius',(I[1],),s.w/2 if expr(s.w) else float(s.w)/2)
        for i,a in((3,s.a),(1,s.b)):
            l=k.geo(Part.LineSegment(V(float(s.c[0]),float(s.c[1]),0),k.o.getPoint(I[i],3)),True); k.add(C('Coincident',l,1,I[0],3)); k.add(C('Coincident',l,2,I[i],3)); k.add(C('Angle',-1,1,l,1,math.radians(a)))
        return I
from kitlib import _face
def bord(z,aire=0):
    """outer outline of the flat face at this height"""
    def f(sh):
        F=[q for q in sh.Faces if plan('z',z,1e-3)(q) and q.Area>aire]; return [f'Edge{i}' for i,e in enumerate(sh.Edges,1) if any(e.isSame(g) for q in F for g in q.OuterWire.Edges)]
    return f

def b05():
    p=Piece(SRC+'Yoke.step','Traverse','polar-base',AL+' · pivote entre les deux joues et porte le moteur d\'altitude')
    e=p.cote('epaisseur',12,'Épaisseur de la barre'); L=p.cote('longueur',78.6,'Longueur, entre les pointes des vis coniques'); c=10; X=39.3; v0,v1=-25.5,16.5; XM,VM=-13.1076,-4; a,b=round(XM-1.2,4),round(XM+2.4,4)
    p.pad('barre',XY(),poly([(-X+c,v0),(X-c,v0),(X,v0+c),(X,v1),(-X,v1),(-X,v0+c)]),e,both=True,why='Coins coupés au sud : le télescope y passe à 65° de latitude')
    p.cut('passage du moyeu',XY(),rond(12,(25,0)),why='Le moyeu B06 tourne dedans, entre deux butées à aiguilles')
    p.chanfrein('tour, dessus et dessous',union(entre(plan('z',e/2),mur,lambda m:abs(m.x-25)>7 or abs(m.y)>7),entre(plan('z',-e/2),mur,lambda m:abs(m.x-25)>7 or abs(m.y)>7)),.5,12)
    k='Le moteur glisse de 3,6 mm pour tendre la courroie'
    p.cut('glissière du moteur',XY(),fente((a,VM),(b,VM),22.4),why=k)
    p.cut('vis du moteur, M3',XY(),[fente((a-15.5,VM+15.5),(b-15.5,VM+15.5),3.4),fente((a-15.5,VM-15.5),(b-15.5,VM-15.5),3.4)],why=k)
    p.cut('tête de la vis nord',XY(-e/2),fente((a-15.5,VM+15.5),(b-15.5,VM+15.5),6.8),4,up=True,why='Le volant d\'azimut passe à 14 mm sous la barre : cette vis est courte et noyée')
    p.trous('deux M3 du capot P06',PL((0,0,-e/2),(0,0,-1),(1,0,0)),[(XM,-(VM-15.9)),(XM-17,-VM)],filet='M3',h=9)
    for s,n in((1,'est'),(-1,'ouest')): p.tour(f'cône du pivot, côté {n}',XZ(),poly([(s*39.32,0),(s*39.32,4.02),(s*36.6,1.3),(s*36.6,0)]),axe='H_Axis',cut=True,why='La pointe conique de la vis M8 s\'y loge : aucun jeu')
    p.fin()

def enveloppe(*C):
    """convex outline round circles (x, y, radius): tangent lines and arcs. Radius 0 = a sharp corner"""
    C=list(dict.fromkeys(tuple(float(x) for x in c) for c in C)); N=7200
    while True:
        sup=[max(range(len(C)),key=lambda i:C[i][0]*math.cos(t)+C[i][1]*math.sin(t)+C[i][2]) for t in(2*math.pi*k/N for k in range(N))]; seq=[(k,sup[k]) for k in range(N) if sup[k]!=sup[k-1]]; A=[]
        for (k,j),(_,i) in zip(seq,seq[-1:]+seq[:-1]):
            dx,dy=C[j][0]-C[i][0],C[j][1]-C[i][1]; m,h=math.atan2(dy,dx),math.acos((C[i][2]-C[j][2])/math.hypot(dx,dy)); t=2*math.pi*k/N; A.append((min((m+h,m-h),key=lambda v:abs(math.remainder(v-t,2*math.pi))),i,j))
        L=[(A[n][2],A[n][0],A[n][0]+(A[(n+1)%len(A)][0]-A[n][0])%(2*math.pi)) for n in range(len(A))]; court=[i for i,a,b in L if C[i][2]>0 and C[i][2]*(b-a)<.05]
        if not court: break
        C=[q for i,q in enumerate(C) if i!=court[0]]
    P=lambda i,t:V(C[i][0]+C[i][2]*math.cos(t),C[i][1]+C[i][2]*math.sin(t),0); E=[]
    for n,(i,a,b) in enumerate(L):
        if C[i][2]>0: E.append(Part.Arc(P(i,a),P(i,(a+b)/2),P(i,b)).toShape())
        j,c,_=L[(n+1)%len(L)]; E.append(Part.LineSegment(P(i,b),P(j,c)).toShape())
    return Contour(_face(E))
def rentrant(ax,large=False,ou=lambda m:True):
    """inside corners parallel to an axis, which a milling cutter leaves round. large = only the wide ones"""
    def f(sh):
        out=[]; S=sh.Solids[0]
        for i,e in enumerate(sh.Edges,1):
            if e.Curve.TypeId!='Part::GeomLine' or e.Length<.3 or abs(abs(getattr(e.Curve.Direction,ax))-1)>1e-6: continue
            F=sh.ancestorsOfType(e,Part.Face); m=e.valueAt((e.FirstParameter+e.LastParameter)/2)
            if len(F)!=2 or not ou(m): continue
            n=[q.normalAt(*q.Surface.parameter(m)) for q in F]; c=n[0].dot(n[1])
            if c>(.93 if large else .97) or (large and c<.5): continue
            if S.isInside(m+(n[0]-n[1])*.02,1e-6,False) and S.isInside(m+(n[1]-n[0])*.02,1e-6,False): out.append(f'Edge{i}')
        return out
    return f

def _ok(sh,f):
    try: q=f(sh); return q if q.isValid() and len(q.Solids)==1 and q.Volume>0 and abs(q.Volume-sh.Volume)>1e-9 else None
    except Exception: return None
def coins(p,label,ax,r,large=False,why='Rayon de la fraise'):
    """rounds every inside corner parallel to an axis. A corner without room gets a smaller radius. As few features as possible"""
    def lieu(sh,n): c=sh.getElement(n).CenterOfMass; return tuple(round(getattr(c,a),4) for a in 'xyz' if a!=ax)
    s=p.body.Tip.Shape.copy(); L=[]
    for _ in range(40):
        E=rentrant(ax,large)(s)
        if not E: break
        for q in(r,r*.66,r*.33,.5):
            t=_ok(s,lambda sh:sh.makeFillet(q,[sh.getElement(E[0])]))
            if t: break
        if not t: print('   ! coin refusé',label,lieu(s,E[0])); break
        L.append((round(q,4),lieu(s,E[0]))); s=t
    i=n=0
    while i<len(L):
        q=L[i][0]; base=p.body.Tip.Shape; j=i; noms=[]
        while j<len(L) and L[j][0]==q:
            E=[f'Edge{k}' for k,e in enumerate(base.Edges,1) if e.Curve.TypeId=='Part::GeomLine' and abs(abs(getattr(e.Curve.Direction,ax))-1)<1e-6 and all(abs(a-b)<2e-3 for a,b in zip(lieu(base,f'Edge{k}'),L[j][1]))]
            if not E or not _ok(base,lambda sh:sh.makeFillet(q,[sh.getElement(x) for x in noms+E])): break
            noms+=E; j+=1
        if j==i and E:   # several edges on one line (another feature cut it): the first that accepts takes the others along
            noms=next(([x] for x in E if _ok(base,lambda sh:sh.makeFillet(q,[sh.getElement(x)]))),None) or []; j+=bool(noms)
        if j==i: print('   ! coin perdu',label,L[i],E,[(k,lieu(base,f'Edge{k}'),round(e.Length,2)) for k,e in enumerate(base.Edges,1) if e.Curve.TypeId=='Part::GeomLine' and abs(abs(getattr(e.Curve.Direction,ax))-1)<1e-6 and math.dist(lieu(base,f'Edge{k}'),L[i][1])<4],L); i+=1; continue
        n+=1; p.conge(label+(f' ({n})' if n>1 else ''),(lambda sh,N=noms:N),q,why=why); i=j
def tour_(sel,c=.5):
    """the edges of an outline that accept the chamfer, the longest first"""
    def f(sh):
        N=sel(sh)
        if _ok(sh,lambda q:q.makeChamfer(c,[q.getElement(n) for n in N])): return N
        B=[]
        for n in sorted(N,key=lambda n:-sh.getElement(n).Length):
            if _ok(sh,lambda q:q.makeChamfer(c,[q.getElement(x) for x in B+[n]])): B.append(n)
        print('   arêtes laissées vives',len(N)-len(B),'sur',len(N)); return B
    return f

RES,ANG=48,(55,125,235,305)
def b01():
    p=Piece(SRC+'Tripod plate.step','Plaque de trépied','polar-base',AL+' · fixe, vissée sur le trépied')
    e=p.cote('epaisseur',15,'Épaisseur de la plaque'); lp=p.cote('poche_largeur',17,'Largeur des 4 poches du dessous, pour les ressorts et les rondelles de la couronne'); pp=p.cote('poche_profondeur',11.5,'Profondeur de ces 4 poches, depuis le dessous'); lf=p.cote('fente_largeur',8,'Largeur des 4 fentes : leurs bouts sont les butées d\'azimut')
    t30=math.tan(math.radians(30)); p.pad('disque',XY(),rond(132),e); p.pad('langue sud',XY(),poly([(-12.5,-101),(44,-101),(45.5,-47),(-19.5,-57),(-17.5,-66)]),e,why='Porte l\'écrou d\'azimut. À l\'ouest, elle s\'arrête avant le volant d\'azimut')
    p.cut('méplat nord',XY(),rect(160,20,(0,63.5)),why='Rien ne dépasse du plan de la bride à 20° de latitude')
    for s,n in((1,'est'),(-1,'ouest')):
        c,q=math.cos(math.radians(8.29)),-s*math.sin(math.radians(8.29)); r=lambda x,y:(round(x*c-y*q,6),round(x*q+y*c,6)); p.cut(f'coin nord-{n}',XY(),poly([r(-60,56.1),r(60,56.1),r(60,90),r(-60,90)]),why='Même raison, avec l\'azimut en butée à 8,29°')
    coins(p,'coins rentrants','z',6)
    p.cut('fentes de la couronne d\'azimut',XY(),[arc(RES,a-7.1,a+7.1,lf) for a in ANG],why='Quatre vis M6 y glissent. Course : 7,1° plus 1 mm de jeu = ±8,29°')
    p.cut('poches des ressorts, par le dessous',XY(),[arc(RES,a-8.5,a+8.5,lp) for a in ANG],pp,up=True)
    p.cut('gorge du roulement 6804',XY(e),rond(34)-rond(20),4,why='Le roulement se pose autour du centre Ø20 h6')
    w1=11-.3/t30; zf=15-(w1-6)*t30; yn=-74.5-w1; h=2*t30
    p.cut('glissière en V de l\'écrou d\'azimut',XZ(-yn),poly([(2-w1-2,15+h),(2+w1+2,15+h),(8,zf),(-4,zf)]),80,up=True,why='Le cône de l\'écrou B08 s\'y centre et glisse vers le sud quand l\'azimut tourne')
    p.tour('bout de la glissière',PL((2,yn,0),(0,-1,0),(1,0,0)),poly([(0,zf),(6,zf),(w1+2,15+h),(0,15+h)]),cut=True)
    ym=-88.3599; p.cut('fente de la vis de l\'écrou',XY(),fente((2,ym-1.2),(2,ym+1.2),8)); p.cut('poche des ressorts de l\'écrou, par le dessous',XY(),fente((2,ym-.8),(2,ym+.8),19),8.9,up=True)
    p.trous('vis centrale du trépied, à tarauder 3/8-16 UNC',XY(e),[(0,0)],d=8,why='Pas du trépied photo'); p.trous('fixation sur l\'adaptateur, rayon 30',XY(e),[pol(30,a) for a in(30,150,270)],filet='M6'); p.trous('fixation sur l\'adaptateur EQ5-EQ6, rayon 43',XY(e),[pol(43,a) for a in(30,90,150,270)],filet='M6')
    p.chanfrein('tour du dessous',bord(0,3000),.5); p.chanfrein('tour du dessus',bord(e,3000),.5); p.fin()

PE,PO=(-52.5,-32,0,33),(-99.2,-76,-62.9,-11.5,10,33); PX=47.8
def b02():
    p=Piece(SRC+'Azimuth plate.step','Plateau d\'azimut','polar-base',AL+' · tourne de ±8,29° sur la plaque de trépied'); z0=15.5; e=p.cote('epaisseur',12,'Épaisseur du plateau'); z1=z0+12; H=XY(z0)
    p.pad('plateau',H,(rond(132)+rect(110.6,86,(0,-1)))&rect(110.6,106.5,(0,-4.25)),e); p.pad('pied de la joue est',H,poly([(39.3,-40),(39.3,-60.5),(55.3,-60.5),(55.3,-40)]),e,why='S\'arrête avant le volant d\'altitude')
    p.pad('langue de la joue ouest',H,poly([(-40.3,-40),(-40.3,-107),(-55.3,-107),(-55.3,-12)]),e,why='Porte la vis d\'azimut'); p.pad('renfort de la langue',H,poly([(-41.3,-40),(-41.3,-63.5),(-22,-63.5),(-8,-50)]),e,why='Va jusqu\'à 2 mm du volant d\'azimut')
    coins(p,'coins rentrants','z',4); p.cut('trou central',H,rond(32),why='Ajusté sur la bague extérieure du roulement 6804')
    p.cut('rainure de la vis d\'azimut',XY(z0+e),rect(50,8,(-55,-87.5)),z1-20,why='Le coussinet 6x8x10 y est posé ; les deux butées à billes s\'appuient sur les côtés de la langue')
    p.trous('vis de la couronne d\'azimut',XY(z0+e),[pol(RES,a) for a in ANG],filet='M6')
    p.trous('pieds des joues, vis M6x16 par le dessous',PL((0,0,z0),(0,0,-1),(1,0,0)),[(PX,-y) for y in PE]+[(-PX,-y) for y in PO],d=6.6,lamage=11,prof_lamage=7.2); p.trous('collier du câble 12 V',XY(z0+e),[(28,22)],filet='M5')
    p.chanfrein('tour du dessus',tour_(bord(z1,3000)),.5); p.chanfrein('tour du dessous',tour_(bord(z0,3000)),.5); p.fin()

PV,BR=(14,62.5),(-80.6,71.4); RF=35.956223; A0,A1,DA=180-52.31857,180-6.718570,math.degrees(.25/35.956223)
pied=lambda y:(y-.3 if y>0 else y+.3,28.3,.8)
def somme(*L):
    """outline of several shapes joined in one go: adding them one by one leaves slivers where arcs lie on each other"""
    F=[x.face() for x in L]; F=[f.Faces[0] for f in F]; return Contour(F[0].multiFuse(F[1:]).removeSplitter().Faces[0])
def contour_joue(est):
    L=[enveloppe((*PV,20.5),pied(-43.5),pied(41.5),(-43,43,1)),enveloppe((*BR,8.5),(*PV,14),(-24,43.5,2))]
    if not est: return somme(*L,enveloppe(pied(-106.5),(-106,41,1),(*BR,8.5),(-30,52,1),(-30,28,.5)))
    q=lambda a,R=RF:(PV[0]+R*math.cos(math.radians(a)),PV[1]+R*math.sin(math.radians(a)))
    L+=[rond(2*(RF+12.3),PV)&poly([PV,q(A0,150),q((A0+A1)/2,150),q(A1,150)]),enveloppe((*q(A0),12.3),(*q(A1),12.3),(*PV,20.5)),enveloppe((*q(A1),12.3),(-34,48,5),(*PV,14)),enveloppe(pied(-60),pied(-42),(-59.5,61,1),(-42,60,1)),enveloppe((*BR,8.5),(-75.6,74.4,9.5),(14,63.5,17)),poly([(-48,29),(-48,58),(-30,58),(-30,29)])]
    corne=poly([(50.239387,69.496914),(5.268233,90.181334),(-.12882,104.771462),(11.362525,129.755436),(66.32727,104.474478)]); return Contour((somme(*L)-corne).face().Faces[0])   # nothing above the plane of the flange at 65 degrees
def joue(est):
    p=Piece(SRC+f'Cheek {"east" if est else "west"}.step','Joue est' if est else 'Joue ouest','polar-base',AL+(' · porte le frein et les butées de latitude' if est else ' · porte le moteur d\'azimut et l\'échelle de latitude'))
    e=p.cote('epaisseur',15,'Épaisseur de la joue'); s=1 if est else -1; xi,xo=40.3*s,55.3*s; DE,DI=YZ(xo),YZ(xi); pe=dict(up=not est); pi=dict(up=est)   # outside and inside faces; the cuts go into the metal
    p.pad('joue',DI,contour_joue(est),e,down=not est,why='Contour fait de cercles et de leurs tangentes : pivot du berceau, tourillon, pieds')
    coins(p,'coins rentrants','x',5); p.chanfrein('tour, côté extérieur',tour_(bordx(xo,500)),.5); p.chanfrein('tour, côté berceau',tour_(bordx(xi,500)),.5)
    p.cut('logement des ressorts du pivot',DE,rond(36.6,PV),5,**pe); p.cut('alésage du coussinet',DE,rond(18,PV),e+1,**pe)
    if est:
        a=(A0+DA,A1-DA); p.cut('fente du frein',DE,arc(RF,*a,12.5,PV),e+1,why='Ses deux bouts sont les butées de latitude : 19,7° et 65,3°',**pe); p.cut('piste extérieure du frein',DE,arc(RF,*a,26,PV),5,**pe); cr=[(-20,40,66),(-42,-12,78)]; r=lambda y0,y1,z0:rect(y1-y0,120-z0,((y0+y1)/2,(z0+120)/2),3)
        p.cut('corne amincie, côté extérieur',DE,r(*cr[0])+r(*cr[1]),5,why='Pas de crête fine à côté des logements',**pe); p.cut('piste intérieure du frein',DI,arc(RF,*a,26,PV),1.2,**pi); p.cut('corne amincie, côté berceau',DI,r(*cr[0])+r(*cr[1]),1.2,**pi)
    else:
        Y,Z=-38.61,49.8; g=lambda y,z,w:fente((round(Y+y-2.1,4),Z+z),(round(Y+y+1,4),Z+z),w); k='Le moteur glisse de 3,1 mm pour tendre la courroie'
        p.cut('centrage du moteur',DI,g(0,0,22.4),2.5,why=k,**pi); p.cut('passage de la poulie du moteur',DI,g(0,0,19.6),e+1,why=k,**pi)
        p.cut('descente de la petite poulie, bas',DI,fente((Y,Z),(Y+7,Z+16),21),4.5,**pi); p.cut('descente de la petite poulie, haut',DI,fente((Y+7,Z+16),(Y+7,110),21),4.5,why='La poulie du moteur entre par le dessus',**pi)
        p.cut('vis du moteur, M3',DE,[g(-15.5,15.5,3.4),g(15.5,-15.5,3.4)],e+1,why=k,**pe); p.cut('têtes des vis du moteur',DE,[g(-15.5,15.5,6.8),g(15.5,-15.5,6.8)],3,**pe)
    p.cut('logement de la rondelle du pivot, côté berceau',DI,rond(36.6,PV),1.2,**pi); p.cut('fente de serrage du coussinet',DE,rect(41,3,(39.5,62.5)),e+1,**pe)
    x=45.9*s; p.trous('serrage du coussinet, M4x16',XY(62.5),[(x,28)],filet='M4',h=15); p.cut('siège de la vis de serrage',DE,rect(35.7,40.5,(42.15,89.75)),e+1,**pe); p.trous('passage de la vis de serrage',XY(69.5),[(x,28)],d=4.5,h=7)
    k='Enlève le bord mince des logements'; p.cut('mâchoire haute, extérieur',DE,rect(35.7,47.5,(42.15,86.25)),5,why=k,**pe); p.cut('mâchoire haute, côté berceau',DI,rect(35.7,47.5,(42.15,86.25)),1.2,why=k,**pi)
    p.trous('vis conique du bras',DE,[BR],filet='M8',**pe); p.trous('pied, vis M6x16',PL((0,0,27.5),(0,0,-1),(1,0,0)),[(PX*s,-y) for y in(PE if est else PO)],filet='M6',h=17)
    if not est:
        p.cut('dégagement du coussinet de la vis d\'azimut',DE,rect(8.2,28.1,(-87.5,14.05)),e+1,**pe); k='Les butées à billes ne touchent que le plateau d\'azimut'; p.cut('dégagement de la butée, extérieur',DE,rond(16,(-87.5,24)),.5,why=k,**pe); p.cut('dégagement de la butée, intérieur',DI,rond(16,(-87.5,24)),.5,why=k,**pi)
        p.trous('capot P05',DE,[(-56,40.7),(-20,52)],filet='M3',h=8,**pe)
    p.fin()
def bordx(x,aire=0):
    def f(sh): F=[q for q in sh.Faces if plan('x',x,1e-3)(q) and q.Area>aire]; return [f'Edge{i}' for i,e in enumerate(sh.Edges,1) if any(e.isSame(g) for q in F for g in q.OuterWire.Edges)]
    return f
def b03e(): joue(True)
def b03w(): joue(False)

def b04():
    p=Piece(SRC+'Cradle.step','Berceau','polar-base',AL+' · porte la monture ; un seul bloc'); H=22; e=p.cote('semelle',17,'Épaisseur de la semelle sous la bride'); bas=22-17; X,xi=40,25
    p.pad('semelle',XY(H),rect(80,83.5,(0,-31.75)),e,down=True,why='La bride de la monture se visse dessus, à plat')
    demi=rect(300,100,(0,H-50)); est=enveloppe((0,0,18.5),(-77.99,-1.99,0),(-77.99,21.99,0),(9.99,19,0),(-34.2,-11.1,11.5))&demi; ouest=enveloppe((0,0,18.5),(-55.99,3.01,0),(-55.99,21.99,0),(9.99,19,0))&demi
    p.pad('flanc est',YZ(xi),est,15,why='Pivot et vis du frein'); p.pad('flanc ouest',YZ(-X),ouest,15,why='Plus court : place pour les deux moteurs')
    p.pad('fond entre les flancs',XY(bas),rect(50,62,(0,-21)),4,down=True); p.pad('bras de l\'axe',XY(H),rect(28.5,33.5,(25.75,-85.75)),24,down=True,why='Reçoit l\'axe B07, poussé par la vis d\'altitude')
    p.cut('fente de la vis d\'altitude',XY(H),rect(13,23.5,(25.5,-91.75))); p.chanfrein('tour du dessus',tour_(bord(H,1000)),.5); coins(p,'coins de fraisage verticaux','z',6); coins(p,'coins de fraisage horizontaux','x',3,True)
    p.trous('tourillon, Ø14',YZ(X),[(-92.5,8.6)],d=14); p.trous('blocage de l\'axe, M4',XY(H),[(15.25,-92.5),(36,-92.5)],filet='M4',h=H-8.6)
    B=[(0,20),(0,-20),(6.75,11.69),(-6.75,11.69),(6.75,-11.69),(-6.75,-11.69)]; p.trous('six M5 de la bride HEMY',XY(H),[(x,y-46) for x,y in B],d=5.5,why='Mêmes places que la plaque Vixen')
    for s,n in((1,'côté pivot'),(-1,'côté bras')): p.cut(f'poche de trois têtes de vis, {n}',XY(12.5),enveloppe(*[(x,y-46,4.75) for x,y in B if y*s>0]),40,why='9,5 mm de métal restent sous la bride')
    for s,n in((1,'est'),(-1,'ouest')):
        W=dict(up=s<0); p.trous(f'pivot {n}, M12',YZ(X*s),[(0,0)],filet='M12',h=20,**W); p.cut(f'logement de la bague trempée, {n}',YZ(X*s),rond(16.04),1.5,why='La bague IR 12x16x20 y est centrée',**W)
    p.trous('vis du frein, M10',YZ(X),[(-34.2,-11.1)],filet='M10',h=19); p.cut('logement de l\'épaulement du frein',YZ(X),rond(12.04,(-34.2,-11.1)),1.5)
    G=[(-pol(34.15,a)[1],pol(34.15,a)[0]-46) for a in(215,320,375)]; p.trous('goupilles de centrage de la bride',XY(H),G,d=4.05,h=5.7,why='Le disque de la bride se cale entre les trois goupilles 4x8, collées'); p.fin()

# ---- printed parts. PA12 or ASA; the belts are GT2, 2 mm pitch
PRT='Impression 3D'; YA,ZA=-87.5,24; YM,ZM=-38.61,49.8; XM,VM=-13.1076,-4
def hexa(cle): r=cle/math.sqrt(3); return poly([(r*math.cos(math.radians(60*i)),r*math.sin(math.radians(60*i))) for i in range(6)])   # two flats up and down
def dent(r):
    """groove of one GT2 tooth in a pulley of this radius, a little simplified"""
    o=[]
    for a,d in((-.70,0),(-.56,.30),(-.42,.60),(-.18,.75),(.18,.75),(.42,.60),(.56,.30),(.70,0)): q=a/r; o.append(((r-d)*math.cos(q),(r-d)*math.sin(q)))
    return poly([(r+.5,o[0][1])]+o+[(r+.5,o[-1][1])])
def prises(p,plan_,r,h,pts,d,prof,up=False,pts_up=False):
    """finger grooves of a hand wheel, and a dot every 5 grooves"""
    c=math.pi*r/20*.62; R=(c*c+1.8**2)/3.6; f=p.cut('une prise de doigt',plan_,rond(2*R,(r-1.8+R,0)),h,up=up); p.polaire('20 prises de doigt',f,20,why='D\'une prise à la suivante : environ 2 minutes d\'arc')
    p.cut('repères, un toutes les 5 prises',pts,[rond(2*d,pol(prof,18*(i+.5))) for i in(0,5,10,15)],.8,up=pts_up,why='Environ 10 minutes d\'arc')

def p01():
    p=Piece(SRC+'Altitude wheel.step','Volant d\'altitude, 90 dents','polar-base',PRT+' · se tourne à la main, ou par la courroie du kit moteurs'); r=round(90/math.pi-.254,5); A=lambda z:PL((25,0,z),(0,0,1),(1,0,0))
    p.tour('volant',PL((25,0,0),(0,-1,0),(1,0,0)),poly([(8.1,-27),(r,-27),(r,-21),(r-1.8,-19.2),(r-1.8,-17.3),(r,-17.3),(r,-10.5),(13.4,-10.5),(13.4,-14.2),(8.1,-14.2)]),why='Gorge sous les dents : la joue de la petite poulie y passe quand on monte la courroie')
    prises(p,A(-27),r,7.8,A(-27),1.3,r-3.4,up=True,pts_up=True)
    f=p.cut('une dent GT2',A(-10.5),dent(r),6.8); p.polaire('90 dents GT2, pas de 2 mm',f,90)
    f=p.cut('logement d\'un écrou M4',A(-14.2),rect(7.2,3.3,(0,11.25)),12.4,why='La collerette du moyeu y tient l\'écrou'); p.polaire('trois logements d\'écrou M4',f,3)
    for i in(90,210,330): p.cut(f'passage de la vis sans tête M4, à {i}°',PL((25,0,-22.4),(math.cos(math.radians(i)),math.sin(math.radians(i)),0),(0,0,1)),rond(4.4),40,up=True,why='Trois vis centrent le volant sur le moyeu')
    p.fin()

def p02():
    p=Piece(SRC+'Azimuth wheel.step','Volant d\'azimut','polar-base',PRT+' · directement sur la vis d\'azimut'); r=20.5; A=lambda x:PL((x,YA,ZA),(1,0,0),(0,1,0)); w0,xr,w1,n0=-38.3,-28,-25.50509,-30.50509
    p.pad('volant',A(w0),rond(2*r),xr-w0); p.pad('moyeu',A(xr),rond(16.8),w1-xr,why='Passe au-dessus de la langue de la plaque de trépied'); prises(p,A(w0),r,xr-w0,A(xr),1.2,r-3.2,up=True)
    p.cut('passage de la vis M6',A(w1),rond(6.2)); p.cut('logement de la butée et des ressorts',A(w0),rond(15.2),n0-w0,up=True); p.cut('logement de l\'écrou M6',A(w1),hexa(10.1),w1-n0,why='L\'écrou tourne avec le volant'); p.fin()

def p03():
    p=Piece(SRC+'Brake flag.step','Drapeau du frein','polar-base',PRT+' en rouge · serré sur la tête de la vis du frein'); a=math.radians(math.degrees(math.atan2(11.1,34.2))); A=lambda x:PL((x,-34.2,-11.1),(1,0,0),(0,math.cos(a),math.sin(a))); c=math.cos(math.radians(45))
    p.pad('anneau et flèche',A(61),rond(22.8)+poly([(6,-7),(15,-4.2),(15,-7.5),(22,0),(15,7.5),(15,4.2),(6,7)]),6.5,why='Quand la flèche montre le pivot, le frein est serré'); p.pad('bras de butée',A(62),fente((8*c,8*c),(27*c,27*c),6),5.5,why='Il touche la tête de la vis du pivot avant un tour complet : la flèche ne peut pas mentir')
    p.cut('trou de la tête de vis',A(61),rond(18.06)); p.fin()

def p04():
    p=Piece(SRC+'Azimuth pulley (kit).step','Poulie d\'azimut, 48 dents','polar-base',PRT+' · kit moteurs, emmanchée sur la tête de la vis d\'azimut'); r=round(48/math.pi-.254,5); A=lambda x:PL((x,YA,ZA),(1,0,0),(0,1,0)); xh=-61.9
    p.pad('moyeu',A(-66.5),rond(20.8),3); p.pad('couronne',A(-63.5),rond(2*r),7.2,why='Pas de joue : la courroie s\'enfile par l\'ouest'); f=p.cut('une dent GT2',A(-56.3),dent(r),7.2); p.polaire('48 dents GT2, pas de 2 mm',f,48)
    p.cut('logement de la butée',A(-56.3),rond(15.2),5.6); p.cut('logement de la tête de vis M6',A(xh),hexa(10.15),4); p.cut('trou de démontage',A(xh),rond(4),5)
    f=p.cut('passage d\'une vis sans tête M3',PL((xh-3,YA,ZA),(0,0,1),(1,0,0)),rond(3.3),40,up=True); q=p.cut('logement d\'un écrou M3',A(-66.5),rect(5.7,2.5,(0,7.65)),4.9,up=True); p.polaire('trois logements d\'écrou M3',q,3)
    for i in(120,240): p.cut(f'passage de la vis sans tête M3, à {i}°',PL((xh-3,YA,ZA),(0,-math.sin(math.radians(i)),math.cos(math.radians(i))),(1,0,0)),rond(3.3),40,up=True)
    p.fin()

# ---- end switches of the motor kit (Omron D2SW-3L2H). One switch: a along its body, from hole 1 toward the roller; h = the way of its lever
AS=-128; PAS=9.5   # direction of the altitude roller seen from the pivot; pitch of the two holes of a switch
def alt(a,h):
    """(y, z) of a point of the altitude switch"""
    c,n=math.cos(math.radians(AS)),math.sin(math.radians(AS)); R=45+14.5-.7; return (round(PV[0]+R*c+14.5*n-n*a-c*h,6),round(PV[1]+R*n-14.5*c+c*a-n*h,6))
def altrect(a,h,la,lh): return poly([alt(a+i*la/2,h+j*lh/2) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))])
def siege_alt(p,x0,courroie):
    """seat of the altitude switch on the belt cover P05"""
    e=p.cote('siege',3.6,'Épaisseur du siège du fin de course'); k='Le fin de course glisse de 1 mm de chaque côté : c\'est son réglage'
    p.pad('siège du fin de course d\'altitude',YZ(x0),somme(enveloppe(*[(*alt(a,h),1.5) for a,h in((-6.5,6.2),(15.5,6.2),(15.5,-3.6),(-6.5,-3.6))]),enveloppe((*alt(-5.5,6.5),3),(*alt(-5.5,-2),3),(-52,36,5),(-60,28,4),(-46,42,4)),enveloppe(*[(*alt(a,h),2) for a,h in((2.6,-3.6),(11.4,-3.6),(11.4,-12.6),(2.6,-12.6))]))-courroie,e,why='Siège, bras et patte pour le collier. Le passage de la courroie reste libre')
    p.pad('nervure du siège',YZ(x0),enveloppe((*alt(-5.5,-3.5),1.2),(-58,24.5,1.2))-courroie,7.5)
    p.cut('deux fentes des vis M2',YZ(x0),[altrect(a,0,2.4,4.4) for a in(0,PAS)],9,up=True,why=k); p.cut('rainures des écrous M2',YZ(x0+1.9),[altrect(a,0,4.3,6.8) for a in(0,PAS)],7.1,up=True,why='L\'écrou y glisse sans tourner')
    p.cut('deux fentes du collier',YZ(x0),[altrect(a,-11,1.8,3.4) for a in(4.6,9.4)],9,up=True,why='Un collier de 2,5 mm tient les fils')
def p05():
    p=Piece(SRC+'Azimuth belt cover (kit).step','Capot de la courroie d\'azimut','polar-base',PRT+' · kit moteurs, contre la joue ouest'); x0,x1=-67.6,-55.6; rb=48/math.pi-.254+.63+1.2; G=lambda g:enveloppe((YA,ZA,rb+g),(YM-2.1,ZM,10+g),(YM+1,ZM,10+g))
    p.pad('capot',YZ(x0),G(1.6),12); p.pad('oreille nord',YZ(x1),enveloppe((-20,52,4),(YM+6,ZM,6)),3,down=True); p.cut('intérieur',YZ(x1),G(0),10.4,why='Paroi de 1,6 mm ; 1,2 mm de jeu autour de la courroie'); p.pad('entretoise entre les brins',YZ(x0),rond(8,(-56,40.7)),12)
    p.cut('deux vis M3',YZ(x1),[rond(3.4,(-56,40.7)),rond(3.4,(-20,52))]); p.cut('tête de vis, entretoise',YZ(x0),rond(6.2,(-56,40.7)),3.1,up=True)
    p.cut('ouverture autour de la grande poulie',YZ(x1),(rect(121.5,140,(-139.25,20))+rond(35.2,(YA,ZA))),why='Ouvert au sud : la poulie reste dans la zone libre du télescope')
    siege_alt(p,x0,G(.8)); p.avant_gravure(); p.texte('repère ALT',PL((x0,-40.5,47.5),(-1,0,0),(0,-1,0)),[('ALT',5,(0,-2.5))],.6); p.fin()
def p06():
    p=Piece(SRC+'Altitude belt cover (kit).step','Capot de la courroie d\'altitude','polar-base',PRT+' · kit moteurs, sous la traverse'); rb=90/math.pi-.254+.63+1.2; G=lambda g:enveloppe((XM+2.4,VM,10+g),(XM-1.2,VM,10+g),(25,0,rb+g)); z1,zf=-6.1,-19.5; V2=[(XM,VM-15.9),(XM-17,VM)]
    p.pad('capot',XY(zf-1.6),G(1.6),15); p.pad('oreilles des vis',XY(z1),[enveloppe((XM,VM-15.9,3.6),(XM,VM-7.95,3.6)),enveloppe((XM-17,VM,3.6),(XM-8.5,VM,3.6))],3,down=True); p.cut('intérieur',XY(z1),G(0),z1-zf,why='Paroi de 1,6 mm')
    bx=lambda a,b,c,d:rect(round(b-a,4),round(d-c,4),(round((a+b)/2,4),round((c+d)/2,4))); p.cut('pas de paroi au nord',XY(z1),bx(XM-11.2,60,VM-.5,60)+bx(-80,60,VM+3.8,60),z1-zf,why='Le capot se glisse par le sud'); p.cut('fond ouvert sous le volant',XY(z1),bx(-5.5,60,VM-.5,60)+bx(9,90,-60,60)+rond(2*rb,(25,0)))
    p.cut('deux vis M3',XY(z1),[rond(3.4,c) for c in V2]); p.cut('têtes des vis du capot',XY(z1-3),[rond(6,c) for c in V2],20)
    p.cut('évacuation de l\'eau',XY(z1),rond(7,(XM,VM))); p.fin()
def p08():
    p=Piece(SRC+'Tension hook (kit tool).step','Crochet de tension','polar-base',PRT+' · outil : un peson tire dessus pour tendre la courroie')
    p.pad('crochet',XY(),enveloppe((0,0,12.2),(24,0,6)),3.3); p.cut('logement de la joue de la poulie',XY(3.3),rond(18.5),1.3); p.cut('trou du peson',XY(3.3),rond(6.4,(24,0))); p.cut('ouvert à l\'opposé de la traction',XY(3.3),rect(28,40,(-16,0)),1.3); p.cut('méplat',XY(3.3),rect(22,40,(-19,0)),why='Le volant d\'altitude est tout près'); p.fin()
def p10():
    p=Piece(SRC+'Latitude scale.step','Échelle de latitude','polar-base',PRT+' · collée sur la joue ouest, sous le pivot'); p.pad('plaque de l\'échelle',YZ(-55.3),arc(27.5,-121.5,-58.5,11,PV),1.6,down=True,why='Lisse : l\'échelle imprimée sur papier se colle dessus'); p.fin()
def p11():
    p=Piece(SRC+'Latitude pointer.step','Aiguille de latitude','polar-base',PRT+' en rouge · serré sur la tête de la vis du pivot ouest'); a=math.radians(-42.5); A=lambda x:PL((x,0,0),(1,0,0),(0,math.cos(a),math.sin(a))); r=22; xh=-61
    p.pad('anneau',A(-67),rond(22.4),5.7); p.pad('aiguille',A(-63.3),poly([(0,-5),(r-2,-2.2),(r+.8,0),(r-2,2.2),(0,5)]),2); p.pad('pointe',A(-61.5),poly([(16.8,-2.6),(r-2,-2.2),(r+.8,0),(r-2,2.2),(16.8,2.6)]),4.2,why='S\'approche à 0,4 mm de l\'échelle')
    p.cut('trou de la tête de vis',A(-61),rond(18.06)); p.cut('dégagement de la rondelle M12',A(-57),rond(33.2),4.35); p.fin(place=App.Placement(V(),App.Rotation(V(1,0,0),47.5))*App.Placement(V(0,-14,-62.5),App.Rotation()))

# ---- turned parts, their cover and the centring rings
def b06():
    p=Piece(SRC+'Altitude hub (with saw cuts).step','Moyeu d\'altitude','polar-base','Laiton tourné · tourne dans la traverse, entre deux butées à aiguilles, et pousse la vis'); A=PL((25,0,0),(0,-1,0),(1,0,0))
    p.tour('moyeu',A,poly([(0,-26.6),(8,-26.6),(8,-14),(13,-14),(13,-10),(6,-10),(6,18.2),(5,18.2),(5,27.4),(0,27.4)]),why='De bas en haut : portée du volant, collerette, passage dans la traverse, filetage M12x1 de l\'écrou KM1, queue de la bague de serrage')
    p.chanfrein('bouts et collerette',union(entre(plan('z',-26.6),cyl(8)),entre(plan('z',27.4),cyl(5)),entre(plan('z',-14),cyl(13)),entre(plan('z',-10),cyl(13))),.5,4)
    p.trous('vis d\'altitude, 18 mm de filetage',XY(27.4),[(25,0)],filet='M6',h=17.9); p.trous('passage de la vis d\'altitude',PL((25,0,-26.6),(0,0,-1),(1,0,0)),[(0,0)],d=6.6,h=36.1)
    p.cut('premier trait de scie',XY(27.4),rect(18,1,(25,0)),8.6,why='Quatre doigts : la bague de serrage les ferme sur la vis, sans jeu'); p.cut('second trait de scie',XY(27.4),rect(1,18,(25,0)),8.6); p.fin()
def b07():
    p=Piece(SRC+'Cross pin.step','Tourillon','polar-base','Rond d\'acier ou de laiton Ø14 · tourne dans le berceau et reçoit la poussée de la vis d\'altitude')
    p.pad('axe',YZ(12),rond(13.98),27.5); p.chanfrein('deux bouts',lambda sh:[f'Edge{i}' for i,e in enumerate(sh.Edges,1) if e.Curve.TypeId=='Part::GeomCircle'],.5,2); p.trous('vis d\'altitude',XY(20),[(25,0)],filet='M6'); p.cut('appui de la tête de vis',XY(20),rond(12,(25,0)),14.5); p.fin()
NUT=App.Placement(V(-2,87.5,0),App.Rotation())   # the nut group has its own frame: centre of the nut
def b08():
    p=Piece(SRC+'Azimuth cross nut (with slit).step','Écrou d\'azimut','polar-base','Laiton tourné · son cône glisse dans le V de la plaque de trépied'); z0=15.3-4.5*math.tan(math.radians(30))
    p.tour('écrou',XZ(),poly([(0,z0),(6.5,z0),(11,15.3),(11,16.9),(6.5,16.9),(6.5,33),(0,33)]),why='Cône à 30°, collerette, col'); p.trous('vis d\'azimut',YZ(20),[(0,24)],filet='M6',why='L\'azimut avance de 1 mm par tour'); p.trous('vis du dessous',PL((0,0,z0),(0,0,-1),(1,0,0)),[(0,0)],filet='M6',h=19.2-z0,why='Elle tire l\'écrou dans son V, à travers deux rondelles ressort')
    p.cut('fente',YZ(20),rect(1.5,22,(0,29)),40,why='La vis M3 la referme : plus de jeu dans le filet'); p.cut('méplat de la tête de vis M3',XZ(5.5),rect(18,12.6,(0,33)),20,up=True)
    p.trous('passage de la vis de pincement',XZ(5.5),[(0,29.9)],d=3.4,h=5.5); p.trous('vis de pincement',XZ(0),[(0,29.9)],filet='M3',h=10); p.fin(place=NUT)
def p07():
    p=Piece(SRC+'Azimuth cover.step','Cache-poussière de l\'écrou d\'azimut','polar-base',PRT+' · posé sur l\'écrou, contre la poussière'); bx=lambda a,b,c,d:rect(round(b-a,4),round(d-c,4),(round((a+b)/2,4),round((c+d)/2,4)))
    p.pad('capot',XY(17),bx(-8.3,6.5,-12.1,3),17.9); p.cut('intérieur',XY(33.3),bx(-6.7,20,-10.5,20),20,why='Ouvert au nord et à l\'est'); p.pad('pied',XY(17),bx(-13,11.5,-13.5,-10.5),1.2,why='Couvre le bout du V'); p.cut('passage de la vis d\'azimut',XY(27.5),bx(-9.3,-5.7,-3.5,20),20)
    p.pad('languette',XY(31.7),bx(-5.5,5,-.55,.55),1.7,why='Elle entre dans la fente de l\'écrou et tient le capot'); p.fin(place=NUT)
def p12():
    p=Piece(SRC+'Centring rings (set).step','Bagues de centrage, jeu de 11','polar-base',PRT+' · posées à plat pour l\'impression'); p.body.AllowCompound=True
    a=lambda D,d,L:[f for c in L for f in(rond(D,c),rond(d,c))]; p.pad('cinq bagues des rondelles ressort',XY(),a(8.1,6.1,[(12*i,0) for i in range(5)]),1.7); p.pad('deux bagues des rondelles M18',XY(),a(18.8,16.2,[(14+24*i,18) for i in range(2)]),2.8); p.pad('quatre bagues des collerettes de la couronne',XY(),a(7.9,6.1,[(12*i,-12) for i in range(4)]),2); p.fin()
# ---- azimuth end switches, frame of the cheeks. Places given by end_switches.py: the motor stops 0.75 to 1 turn of the hand wheel before the metal
XM_=(51.291305,41.791305); XP_=68.988369; YP_=(-53.5,-63); ZM_,YB_=29.15,-70.8   # holes of the minus switch (x), of the plus switch (x, y), height of the minus switch, south face
bte=lambda a,b,c,d,r=0:rect(round(b-a,6),round(d-c,6),(round((a+b)/2,6),round((c+d)/2,6)),r)   # rectangle given by its four sides
def hexv(cle,c=(0,0)): r=cle/math.sqrt(3); return poly([(c[0]+r*math.cos(math.radians(60*i+30)),c[1]+r*math.sin(math.radians(60*i+30))) for i in range(6)])   # two flats left and right
def hexh(cle,c=(0,0)): r=cle/math.sqrt(3); return poly([(c[0]+r*math.cos(math.radians(60*i)),c[1]+r*math.sin(math.radians(60*i))) for i in range(6)])   # two flats up and down
def p15():
    p=Piece(SRC+'Azimuth switch block (kit).step','Bloc des fins de course d\'azimut','polar-base',PRT+' · kit moteurs, serré sur le bord sud de la joue est, sans perçage'); S=XZ(-YB_)
    p.pad('mur sud',XY(16.5),bte(29,64.5,YB_,-60.7),18.5,why='Deux cales de 1,5 mm sur la plaque de trépied donnent sa hauteur au montage')
    p.pad('lèvre intérieure',XY(28.3),bte(32.2,40.15,YB_,-45),6.1,why='Passe derrière la joue est'); p.pad('lèvre intérieure, bord bas',XY(28.3),bte(29,32.3,YB_,-45),5.1)
    p.pad('lèvre extérieure et âme',XY(10.1),bte(57.5,64.5,YB_,-41.95),27.9,why='Raide : elle reçoit la poussée des deux vis de serrage'); p.pad('tablette du fin de course AZ+',XY(10.1),bte(57.7,round(XP_+4.6,6),YB_,-41.95),3.6)
    k='Le volant d\'altitude passe juste au-dessus'; p.cut('passage du volant d\'altitude',YZ(48),poly([(-71.8,32.6),(-63.9,32.6),(-62.1,34.4),(-60,34.4),(-60,60),(-71.8,60)]),20,why=k); p.cut('passage du volant, bord bas',XY(33.4),bte(28,32.2,-71.8,-60),20,up=True,why=k)
    p.cut('deux fentes des vis M2, AZ+',XY(13.7),[fente((XP_-1.5,y),(XP_+1.5,y),2.4) for y in YP_],3.6,why='Réglage de AZ+ : 1,5 mm de chaque côté')
    p.cut('deux fenêtres des vis M2, AZ-',S,[rect(4,4,(x,ZM_)) for x in XM_],2.7,why='Réglage de AZ- : 1 mm de chaque côté'); p.cut('logement de la barrette P16',XY(24.65),bte(round(XM_[1]-4.6,6),round(XM_[0]+4.6,6),-68.2,-64.7),30,up=True,why='Ouvert en haut : la barrette à écrous y glisse')
    p.trous('vis de butée M2 du levier AZ-',S,[(40.590938,18.608462)],d=1.7,h=7,why='La vis M2 fait son filet. Elle retient le levier quand le galet tombe du bord de la plaque')
    C_=[(-58.25,33),(-47.2,33)]; p.trous('deux vis de serrage M3x12',YZ(64.5),C_,d=3.4,h=7.2); p.cut('logements des écrous M3',YZ(60.1),[hexh(5.7,c) for c in C_],2.8)
    p.cut('deux fentes du collier',XY(13.7),[bte(round(XP_+a-.9,6),round(XP_+a+.9,6),-46.75,-43.35) for a in(-3.6,1.2)],3.6,why='Un collier de 2,5 mm tient les deux câbles')
    p.avant_gravure(); p.texte('repère AZ+',PL((64.5,-57.5,22),(1,0,0),(0,1,0)),[('AZ+',5,(0,-2.5))],.6); p.texte('repère AZ-',PL((60.4,YB_,26.5),(0,-1,0),(0,0,1)),[('AZ-',5,(0,-2.5))],.6); p.fin()
def p16():
    p=Piece(SRC+'Nut bar (kit).step','Barrette à écrous','polar-base',PRT+' · kit moteurs, glisse dans le bloc P15 et tient les deux écrous M2 du fin de course AZ-')
    p.pad('barrette',XZ(68.1),bte(round(XM_[1]-3.4,6),round(XM_[0]+3.4,6),25.85,32.05),2.8,down=True); p.trous('deux vis M2',XZ(68.1),[(x,ZM_) for x in XM_],d=2.4); p.cut('logements des écrous M2',XZ(67),[hexh(4.3,(x,ZM_)) for x in XM_],3,why='Posés par l\'arrière'); p.fin()
def p17():
    p=Piece(SRC+'Pressure pad (kit).step','Patin de pression','polar-base',PRT+' · kit moteurs, libre entre les deux vis de serrage et la joue est'); p.pad('patin',YZ(55.32),bte(-60.2,-42.5,28.5,38),1.98,why='Répartit la poussée des vis : la joue n\'est pas marquée'); p.fin()
def p18():
    """frame of the cradle, like P11: pointer at -42.5 deg from +Y"""
    p=Piece(SRC+'Switch cam with pointer (kit).step','Came des fins de course, avec aiguille','polar-base',PRT+' en rouge · kit moteurs, remplace l\'aiguille P11 ; serrée sur la tête de la vis du pivot ouest')
    a=math.radians(-42.5); u=(0,math.cos(a),math.sin(a)); A=lambda x:PL((x,0,0),(1,0,0),u); H,B=-62.292420,-13.828200; w=math.degrees(2.2/math.tan(math.radians(50))/45); x0,x1,xr=-73,-68.6,-61.3; e=x1-x0
    p.pad('bague',A(x0),rond(25.2),xr-x0); p.pad('aiguille',A(x0),poly([(0,-5),(20,-3),(39,-2.2),(39,2.2),(20,3),(0,5)]),e); p.pad('rayon de la came',A(x0),rect(32,8,pol(24,(H+B)/2-4),turn=(H+B)/2-4),e)
    p.pad('came',A(x0),came(H,B,w),e,why='Deux paliers à R45, un creux à R42,8 : le galet monte sur un palier un tour de volant avant chaque butée'); p.pad('pointe de l\'index',A(x1-.1),poly([(27,-2.4),(31.2,-2.2),(33.8,0),(31.2,2.2),(27,2.4)]),11.3,why='S\'approche à 0,5 mm de l\'échelle')
    p.pad('deux oreilles de serrage',A(x0),bte(-6.5,6.5,-20.5,-8),xr-x0); p.cut('logement de la tête de vis M12',A(xr),rond(18.2),6.8,why='La bague se serre sur la tête de la vis du pivot'); p.cut('passage de la clé',A(xr),rond(14))
    p.cut('fente de serrage',A(xr),bte(-1.2,1.2,-30,0)); n=lambda s,y:PL(tuple(s*y*q for q in u),tuple(s*q for q in u),(1,0,0)); xp=-65.2
    p.trous('vis de serrage M3x12',n(1,6.5),[(xp,15.8)],d=3.4,h=13); p.cut('siège de la tête de vis',n(-1,6.5),rond(6.2,(xp,-15.8)),2.5); p.cut('logement de l\'écrou M3',n(1,6.5),hexv(5.7,(xp,15.8)),2.5)
    p.cut('encoche du trait de peinture',A(-68),bte(-1,1,0,9.6),5,why='On y voit le bord de la tête de vis : un trait de peinture montre si la came a tourné'); p.fin(place=App.Placement(V(),App.Rotation(V(1,0,0),47.5))*App.Placement(V(0,-14,-62.5),App.Rotation()))
class came(Forme):
    """outline of the switch cam round the origin: land, ramp, track, ramp, land, and the inner arc"""
    def __init__(s,h,b,w): s.q=(h,b,w)
    def curves(s):
        h,b,w=s.q; P=lambda r,a:V(*pol(r,a)); L=8; T=[(45,h-L,h),(42.8,h+w,b-w),(45,b,b+L)]; A=[Part.Arc(P(r,i),P(r,(i+j)/2),P(r,j)) for r,i,j in T]+[Part.Arc(P(37,b+L),P(37,(h+b)/2),P(37,h-L))]
        l=lambda i,j:Part.LineSegment(i,j); return [A[0],l(P(45,h),P(42.8,h+w)),A[1],l(P(42.8,b-w),P(45,b)),A[2],l(P(45,b+L),P(37,b+L)),A[3],l(P(37,h-L),P(45,h-L))]
    def face(s): return _face([c.toShape() for c in s.curves()])
    def draw(s,k,like=None): return Contour(s.face()).draw(k)

# ---- controller box of the motor kit, in its own frame: corner of the E4 board = origin, floor at z = 0
W_,ZT_=2.4,36; XI,YI=(-78,97.3),(-3,81); PO_=[(x,y) for x in(-66.25,94.05) for y in(.25,77.75)]
def goutte(d,c):
    """round hole with a flat 45 deg roof: it prints without support"""
    r=d/2; k=r*2**.5/2; t=1.12*r; h=r*2**.5-t; return rond(d,c)+poly([(c[0]+x,c[1]+y) for x,y in((-k,k),(-.5*k,0),(.5*k,0),(k,k),(h,t),(-h,t))])
def p13():
    p=Piece(SRC+'Controller box.step','Boîtier de commande','polar-base',PRT+' (PETG ou ASA) · kit moteurs : carte FYSETC E4, relais, prises. S\'attache à un pied du trépied avec une sangle'); m='Une bague laiton M3 s\'y pose à chaud'
    e=p.cote('paroi',W_,'Épaisseur des parois et du fond'); h=p.cote('hauteur',ZT_,'Hauteur du boîtier, sans le couvercle')
    p.pad('bloc',XY(),bte(XI[0]-W_,XI[1]+W_,YI[0]-W_,YI[1]+W_,5),h); p.chanfrein('tour du fond',bord(0),.6,8); p.cut('intérieur',XY(W_),bte(*XI,*YI,2.6),33.6,up=True)
    p.pad('quatre poteaux du couvercle',XY(W_),[rect(6.5,6.5,c) for c in PO_],33.6); T_=[(x,y) for x in(3.25,86.75) for y in(3.25,63.75)]; p.pad('quatre plots de la carte',XY(W_),[rond(7,c) for c in T_],6,why='6 mm d\'air sous la carte'); p.pad('bouchon à côté de la prise USB',XY(W_),bte(87.5,96.3,-2,3),6)
    p.trous('bagues M3 du couvercle',XY(ZT_),PO_,d=4,h=10,why=m); p.trous('bagues M3 de la carte',XY(8.4),T_,d=4,h=7,why=m)
    p.pad('quatre oreilles de sangle',XY(),[q for x in(-10,78) for q in(bte(x-16.5,x+16.5,-17.4,-4.2,1),rect(26,4,(x,-11.9),1.5),bte(x-16.5,x+16.5,82.2,95.4,1),rect(26,4,(x,89.9),1.5))],4,why='Pour une sangle auto-agrippante de 25 mm')
    p.cut('côté prises : AZ, ALT, interrupteur, presse-étoupe',YZ(-77),[goutte(d,(y,19.5)) for d,y in((12.3,13),(12.3,34),(6.3,51),(12.8,66))],4.4,why='Toits à 45° : imprimables sans support'); p.cut('grand côté : prise END, bouton START',XZ(-80),[goutte(12.3,(x,19.5)) for x in(-54,-36)],4.4,why='END = câble des fins de course ; START = réarme le relais')
    p.pad('relais : butée et deux parois',XY(W_),poly([(-38.9,3.5),(-5.1,3.5),(-5.1,28.5),(-7.5,28.5),(-7.5,5.5),(-36.5,5.5),(-36.5,28.5),(-38.9,28.5)]),14,why='Relais auto 12 V couché, 28,5 mm de large au plus'); p.pad('relais : deux pattes du support',XY(W_),[bte(-41.9,-39.5,35,48),bte(-4.5,-2.1,35,48)],8); p.pad('relais : deux rails',XY(W_),[bte(x-1.5,x+1.5,4.5,49.5) for x in(-31,-13)],2,why='Un collier passe dessous')
    p.cut('relais : passages des deux colliers',XY(W_),[rect(49,5,(-22,y)) for y in(18,41.5)],3,up=True)
    p.cut('ouverture USB',YZ(96.3),poly([(4.79,7.5),(22.79,7.5),(22.79,22.5),(16.29,29),(11.29,29),(4.79,22.5)]),4.4,up=True)
    f=p.cut('ouïe du fond',XY(W_),rect(2.5,26,(9.5,21),1.2),W_,why='Sous les deux pilotes de moteur'); p.repete('9 ouïes du fond',[f],'X_Axis',48,9); f=p.cut('ouïe du côté bas',XZ(2.5),rect(2.5,21,(9.5,16.5)),3.9,up=True); p.repete('9 ouïes du côté bas',[f],'X_Axis',48,9); f=p.cut('ouïe du côté haut',XZ(-80.5),rect(2.5,21,(28,16.5)),3.9); p.repete('6 ouïes du côté haut',[f],'X_Axis',30,6); p.fin()
def p14():
    p=Piece(SRC+'Controller lid.step','Couvercle du boîtier de commande','polar-base',PRT+' (PETG ou ASA) · kit moteurs, porte le ventilateur de 40 mm'); z=ZT_; F=(19.4,29); e=p.cote('epaisseur',2.4,'Épaisseur du couvercle')
    p.pad('plaque',XY(z),bte(XI[0]-W_,XI[1]+W_,YI[0]-W_,YI[1]+W_,5),e); p.chanfrein('tour du dessus',bord(z+2.4),.6,8)
    p.pad('rebord',XY(z),[bte(-77.7,97,-2.7,80.7,2.3),bte(-76.1,95.4,-1.1,79.1,.6)],2.5,down=True,why='Centre le couvercle : 0,3 mm de jeu'); p.cut('dégagement des poteaux',XY(z),[bte(x-3.65,x+3.65+(5 if x>0 else 0),y-3.65-(5 if y<20 else 0),y+3.65+(5 if y>20 else 0)) for x,y in PO_],2.6)
    p.trous('quatre vis M3 du couvercle',XY(z+2.4),PO_,d=3.4,h=2.4); p.trous('quatre vis M3 du ventilateur',XY(z+2.4),[(F[0]+i*16,F[1]+j*16) for i in(-1,1) for j in(-1,1)],d=3.4,h=2.4,why='Ventilateur 40x40x10, trous à 32 mm')
    p.cut('grille du ventilateur',XY(z+2.4),[rect(3.4,20,(round(F[0]+i*5.4,4),F[1]+j*11))&rond(37,F) for i in range(-3,4) for j in(-1,1)],2.4); p.avant_gravure(place=LID_)
    P_=PL((0,0,z+2.4),(0,0,1),(0,1,0)); c=7.5*.716; g=lambda t,x,y,q=7.5:(t,q*.716,(y,-x-q*.358)); p.texte('repères des prises',P_,[g('AZ',-72.5,13),g('ALT',-72.5,34),g('ON',-72.5,51),g('12V',-72.5,66),g('END',-54,71.5),g('START',-36,66.5),g('USB',90.3,13.79)],.6); p.texte('nom et courant maximal',P_,[g('HEMY',58,40,9),g('12 V  3 A',72,40,9)],.6); p.fin(place=LID_)
LID_=App.Placement(V(),App.Rotation(V(1,0,0),180))*App.Placement(V(0,0,-38.4),App.Rotation())   # its STEP file lies on the printer bed
lance([b01,b02,b03e,b03w,b04,b05,b06,b07,b08,p01,p02,p03,p04,p05,p06,p07,p08,p10,p11,p12,p13,p14,p15,p16,p17,p18])
