"""Polar Base Light: its parts. PIECE=... freecadcmd base_light.py
The dimensions come from upgrades/polar-base-light/cad/params.py, which stays the source of the order files. Each part has its own axes:
PL-B01 fixed axes of the base: X east, Y toward the pole, Z up, origin on the azimuth axis, on the tripod.   PL-B02 the same, Z = 0 on its under side.
PL-B03 lying flat, origin on the pivot: X toward the pole, Y up.   PL-B04 origin on the pivot: Y = n across the RA axis, Z = u along it.
PL-B05 origin on the axis of its two cone screws, Z along the threaded rod.   PL-B06 origin in the middle of the bar.
Each part is compared with its published STEP file. REF=<folder with b01.brep...> also compares it with the shape of the Python model, before it is laid flat for the order."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kitlib import *
AL='Aluminium 6061-T6, machined'; PRT='3D printed, PETG or ASA'
pol=lambda R,a:(round(R*math.cos(math.radians(a)),6),round(R*math.sin(math.radians(a)),6))
T_=lambda x,y,z:App.Placement(V(x,y,z),App.Rotation())
class sym(Forme):
    """closed outline, the same on both sides of the vertical axis: only the right half is dimensioned, the left half is held by symmetry. pts = right half, x > 0"""
    def __init__(s,pts,r=0): s.h=list(pts); s.r=r; s.q=poly(s.h+[(-x,y) for x,y in s.h[::-1]],r)
    def face(s): return s.q.face()
    def draw(s,k,like=None):
        P,o=s.q.loop(); n=len(o); m=len(s.h); L=[k.geo(Part.LineSegment(o[i][1],o[(i+1)%n][0])) for i in range(n)]; A={}
        for i in range(n):
            if o[i][2]:
                j=k.geo(Part.Arc(o[i][0],o[i][2][1],o[i][1])); st=1 if k.o.getPoint(j,1).distanceToPoint(o[i][0])<1e-6 else 2; A[i]=j
                k.add(C('Tangent',L[i-1],2,j,st)); k.add(C('Tangent',j,3-st,L[i],1))
            else: k.add(C('Coincident',L[i-1],2,L[i],1))
        ref=[]
        for i in range(n):
            if i in A: q=k.geo(Part.Point(P[i]),True); k.add(C('PointOnObject',q,1,L[i-1])); k.add(C('PointOnObject',q,1,L[i])); ref.append((q,1))
            else: ref.append((L[i],1))
        for i in range(m,n): k.add(C('Symmetric',*ref[n-1-i],*ref[i],-2))
        for i in range(m-1):
            d=P[i+1]-P[i]
            if abs(d.y)<EPS: k.add(C('Horizontal',L[i]))
            elif abs(d.x)<EPS: k.add(C('Vertical',L[i]))
        a=[A[i] for i in sorted(A)]
        for j in a[1:]: k.add(C('Equal',a[0],j))
        if a: k.dim('Radius',(a[0],),s.r)
        for i in range(m): k.at(ref[i],s.h[i])
        return L
def bord(z,aire=0):
    """outer outline of the flat face at this height"""
    def f(sh):
        F=[q for q in sh.Faces if plan('z',z,1e-3)(q) and q.Area>aire]; return [f'Edge{i}' for i,e in enumerate(sh.Edges,1) if any(e.isSame(g) for q in F for g in q.OuterWire.Edges)]
    return f
def droites(ax,*xy):
    """straight edges parallel to an axis, through the given points of the plane across it"""
    def f(sh):
        out=[]
        for i,e in enumerate(sh.Edges,1):
            if e.Curve.TypeId=='Part::GeomLine' and abs(abs(getattr(e.Curve.Direction,ax))-1)<1e-6:
                c=e.CenterOfMass; q=tuple(getattr(c,a) for a in 'xyz' if a!=ax)
                if any(math.dist(q,w)<1e-3 for w in xy): out.append(f'Edge{i}')
        return out
    return f
bte=lambda a,b,c,d,r=0:rect(round(b-a,6),round(d-c,6),(round((a+b)/2,6),round((c+d)/2,6)),r)   # rectangle given by its four sides
def ref(p,k,quand,place=None):
    if os.environ.get('REF'): p.compare(os.environ['REF']+f'/{k}.brep',quand+', against the Python model',place)

# ---- machined parts
FIT='0.1 mm wider than the bought part: no tight fit anywhere, no glue'
def b01():
    p=Piece('PL-B01',AL+' · fixed, screwed on the tripod')
    e=p.cote('thickness',10,'Thickness of the plate'); rel=p.cote('relief',.3,'The plate PL-B02 slides only on four raised pads; the rest is this much lower'); zb=p.cote('bearing_height',12.64,'Height of the ledge that carries the ball bearing PL-H23'); zh=p.cote('boss_height',16.4,'Height of the boss: thread length for the tripod screw')
    p.pad('plate with its tongue',XY(),sym([(48.5,37.2),(48.5,14.5),(35,14.5),(35,-11),(48.5,-11),(48.5,-29),(18,-29),(18,-52.8)],5),e,why='Same outline as PL-B02 at the four pads. The tongue carries the azimuth nut')
    p.cut('four raised pads',XY(e),[bte(-60,60,-65,55)]+[bte(*sorted((s*28.5,s*56)),a,b) for a,b in((18,46),(-34,-14)) for s in(1,-1)],rel,why='PTFE sheet PL-H13 between these pads and PL-B02')
    p.pad('ledge of the ball bearing',XY(e-rel),rond(27.4),zb-e+rel,why='The inner ring of PL-H23 sits on it'); p.pad('boss',XY(zb),rond(24.9),zh-zb,why='Goes through the bore of PL-H23, 25 mm. '+FIT)
    p.trous('screw of the tripod, to be tapped 3/8-16 UNC',XY(zh),[(0,0)],d=8,why='Thread of the photo tripods. The shop taps it: 3/8-16 UNC, drill 8.0')
    p.trous('screws of the inner ring',XY(zh),[pol(9.9,a) for a in(30,150,270)],filet='M3',h=8,why='Three PL-H47 with their washers hold the inner ring of PL-H23')
    p.trous('fixing on the tripod, radius 30',XY(e-rel),[pol(30,a) for a in(30,150,270)],filet='M6',why='For a tripod head with three M6 on a circle of 60 mm'); p.trous('hold-down screws',XY(e-rel),[(0,31),(-26,-3),(26,-3)],filet='M6',why='PL-H03 and PL-H19: they press PL-B02 on the pads through disc springs, and stop the azimuth at the ends of its slots')
    f=p.cut('two openings, east side',XY(e),[poly([(10,33),(10,17),(17,17),(31.5,26.6),(31.5,33)],4),poly([(9.5,-24.5),(9.5,-16.5),(17,-10.8),(31,-10.8),(31,-24.5)],4)],why='Weight'); p.miroir('Mirrored - two openings, west side',[f],'YZ_Plane')
    p.cut('hole of the azimuth nut',XY(e),rond(14.1,(0,-43.5)),why='Bush PL-H43, 14 outside. '+FIT+': the slit and its screw close it'); p.cut('slit of the clamp',XY(e),bte(5,30,-44.5,-42.5),why='The screw PL-H28 closes the hole round the bush: no play')
    p.cut('notch for the head of the clamp screw',XY(e),poly([(7,-60),(30,-60),(30,-48.8),(7,-48.8)],[0,0,0,2]),why='Without it, the stop nut of the rod touches this head near 60° of latitude, with the azimuth at its end')
    p.trous('clamp screw, passage',XZ(48.8),[(12.5,4.8)],d=4.5,h=4.3); p.trous('clamp screw',XZ(42.5),[(12.5,4.8)],filet='M4',h=11,why='PL-H28, M4 x 16')
    ref(p,'b01','finished'); p.fin(T_(-48.5,-52.8,0))

def b02():
    p=Piece('PL-B02',AL+' · turns by ±6° on the tripod plate'); e=p.cote('thickness',8,'Thickness of the plate'); q=p.cote('foot_counterbore',4.6,'Depth of the six counterbores for the heads of PL-H06')
    p.pad('plate',XY(),sym([(48.5,37.2),(48.5,-32.8),(31,-32.8),(31,-22.5)],5),e,why='Same outline as PL-B01 where they slide on each other'); D=PL((0,0,0),(0,0,-1),(1,0,0))
    p.cut('opening above the ball bearing',XY(e),rond(29.6),why='The outer ring of PL-H23 lies against this edge'); p.cut('seat of the ball bearing, from below',XY(),rond(32.1),6.5,up=True,why='PL-H23, 32 outside. '+FIT)
    C3=[pol(18.2,a) for a in(90,210,330)]; p.trous('screws of the outer ring',XY(e),C3,filet='M3',why='Three PL-H47 from below, with their washers'); p.cut('recesses for their washers, from below',XY(),rep(rond(7.6),C3),2.6,up=True,why='The washers PL-H42 lie on the bearing')
    H=[]
    for x,y in((0,31),(-26,-3),(26,-3)):
        l=7.6-1+2*math.hypot(x,y)*math.sin(math.radians(6)); a=math.atan2(y,x)+math.pi/2; u=((l-7.6)/2*math.cos(a),(l-7.6)/2*math.sin(a)); H.append(fente((round(x-u[0],6),round(y-u[1],6)),(round(x+u[0],6),round(y+u[1],6)),7.6))
    p.cut('three slots of the hold-down screws',XY(e),H,why='Their ends are the azimuth stops: ±6.5° in metal, for ±6° in use')
    p.trous('feet of the cheeks, screws from below',D,[(s*40.5,-y) for s in(1,-1) for y in(-26,3,18)],d=6.6,lamage=11,prof_lamage=q,why='Low head screws PL-H06, M6 x 12')
    f=p.cut('opening, east side',XY(e),poly([(13,33),(13,21),(23.5,8.8),(31,8.8),(31,33)],4),why='Weight'); p.miroir('Mirrored - opening, west side',[f],'YZ_Plane')
    ref(p,'b02','finished',T_(0,0,-10.14)); p.fin(T_(-48.5,-32.8,0))

def tangente(q,c,r):
    """where the line from q touches the circle"""
    d=math.dist(q,c); a,l=math.atan2(c[1]-q[1],c[0]-q[0])+math.asin(r/d),math.sqrt(d*d-r*r); return q[0]+l*math.cos(a),q[1]+l*math.sin(a)
def b03():
    p=Piece('PL-B03',AL+' · two identical parts, the east one is turned over'); e=p.cote('thickness',10,'Thickness of the cheek'); m=e/2; bas=-28.86
    B,rp,rb=(-82.,-9.),8.5,8.; a=math.atan2(-B[1],-B[0])+math.acos((rp-rb)/math.hypot(*B)); u,v=(rp*math.cos(a),rp*math.sin(a)),(B[0]+rb*math.cos(a),B[1]+rb*math.sin(a)); toe=(-80,-38.1)
    p.pad('cheek',XY(),poly([u,v,B,tangente(toe,B,rb),toe,(-63.1,-38.1),(-63.1,bas),(8.5,bas),(8.5,0),(0,0)])+rond(17)+rond(16,B),e,why='From the pivot (origin) to the axis of the yoke. The leg goes down beside PL-B02')
    p.conge('inside corner between the leg and the foot',droites('z',(-63.1,bas)),2,1,why='Radius of the milling cutter; clear of the edge of PL-B02')
    p.cut('hole of the altitude pivot',XY(e),rond(12.1),why='Bush PL-H46, 12 outside. '+FIT+': the slit and its screw close it')
    p.cut('slit of the clamp, open below',XY(e),poly([(-1.5,0),(-1.5,-40),(20,-40),(20,-14),(1.5,-14),(1.5,0)]),why='Nothing under the finger: a slit with a closed end would not clamp')
    p.trous('clamp screw of the pivot, passage',YZ(8.5),[(-9.1,m)],d=4.5,h=7); p.trous('clamp screw of the pivot',YZ(-1.5),[(-9.1,m)],filet='M4',h=11.5,why='PL-H28, M4 x 16')
    p.trous('cone screw of the yoke',XY(e),[B],filet='M8',why='PL-H07 with its thin nut PL-H08'); p.cut('hole of the azimuth screw',XY(e),rond(10.1,(-70.35,-26.7)),why='Two bushes PL-H24 on the west side. On the east side nothing goes through')
    f=math.radians(72); p.trous('plate of the azimuth motor (motor kit)',PL((-9.57,-20,e),(0,0,1),(math.cos(f),math.sin(f),0)),[(10,32.55),(0,52.55),(-10,32.55)],filet='M4',why='Origin of this sketch = axis of the motor, turned by 72°. Three screws PL-K19 through spacers')
    p.trous('foot, screws from below',XZ(-bas),[(x,m) for x in(-53,-24,-9)],filet='M6',h=13.2,filet_h=10.2,why='Low head screws PL-H06 through PL-B02, 8.6 mm of thread')
    ref(p,'b03','finished',T_(-27,-47,0)); p.fin(T_(-90,-38.1,0))

def b04():
    p=Piece('PL-B04',AL+' · tilts between the two cheeks and carries the mount'); e=p.cote('thickness',14,'Thickness, the pivot axis is in its middle')
    p.pad('plate',XY(),sym([(34.5,-8.5),(34.5,39),(26,48),(26,91),(13.8,91),(13.8,63)],4),e,both=True,why='Origin = altitude pivot. The two ears on top hold the bar PL-B06')
    p.cut('opening on the east side',XY(e/2),poly([(15,27),(28.5,27),(28.5,36.5),(15,50)],4),why='Weight. Only here: the other side has the rim screw of PW-01'); p.trous('passage of the RA axis',XY(e/2),[(0,29)],d=13)
    p.trous('six screws of the mount',XY(e/2),[(x,29+n) for x,n in((0,20),(0,-20),(6.75,11.69),(-6.75,11.69),(6.75,-11.69),(-6.75,-11.69))],d=5.5,why='PL-H05, M5 x 20, from below into the base flange of the mount')
    p.trous('two rim screws, only for the flange PW-01',XY(e/2),[(-26.87,29),(19.5,16)],d=6.6,why='PL-H35: they make the joint twice as stiff to the side. Not used with the flange A11 of v2.0')
    for s,n in((1,'west'),(-1,'east')):
        P=lambda x:PL((s*x,0,0),(s,0,0),(0,s,0)); p.trous(f'pivot, {n}',P(34.5),[(0,0)],filet='M8',h=17,why='Shoulder screw PL-H44, tight'); p.trous(f'cone screw of the bar, {n}',P(26),[(s*83,0)],filet='M8',h=13,why='PL-H07 with its thin nut PL-H08')
    ref(p,'b04','finished'); p.fin(T_(-34.5,-8.5,-7))

def siege(p,x,n,why): p.trous(f'cone seat, {n}',PL((x,0,0),(1 if x>0 else -1,0,0),(0,1 if x>0 else -1,0)),[(0,0)],d=4.5,h=5,fraise=7.2,why=why)
def b05():
    p=Piece('PL-B05',AL+' · pivots between the two cheeks and holds the altitude wheel'); e=p.cote('thickness',18,'Thickness of the bar'); h=p.cote('window',32,'Height of the window: wheel, its two needle bearings, thin nut and springs'); X=34.7; r=9.5
    p.pad('frame',XZ(),[rect(2*X,h+14.5,(0,(h-.5)/2)),rect(50,h,(0,h/2+2),5)],e,both=True,why='Origin = axis of the two cone screws. The window is open on both faces')
    p.chanfrein('four outer edges',droites('y',*[(x,z) for x in(-X,X) for z in(-7.5,39)]),2,4)
    p.trous('passage of the rod, top',XY(39),[(0,0)],d=7,h=6,why='Plain hole of 7, never 6.8: the shop reads 6.8 as a thread M8'); p.trous('passage of the rod, floor',PL((0,0,-7.5),(0,0,-1),(1,0,0)),[(0,0)],d=6.6,h=r+.5)
    siege(p,X,'east','The cone point of PL-H07 sits in it: no play'); siege(p,-X,'west','The cone point of PL-H07 sits in it: no play')
    p.compare(p.step,'without the two threads made at home',App.Placement(V(),App.Rotation(V(1,0,0),-90))*T_(-X,-39,-9)); p.grave=True
    p.trous('two screws of the altitude motor, made at home',XZ(9),[(-10,-2.9),(10,-2.9)],filet='M5',h=12,why='Only for the motor kit, so not in the order file: drill them with the bracket PL-K21 as a template')
    ref(p,'b05','finished'); p.fin()
def b06():
    p=Piece('PL-B06',AL+' · the threaded rod is screwed through it; pivots between the ears of PL-B04'); L=p.cote('length',26,'Length, between the points of the two cone screws'); a=p.cote('side',12,'Side of the square')
    p.pad('bar',XY(),rect(L,a),a,both=True); p.trous('threaded rod',XY(a/2),[(0,0)],filet='M6',why='PL-H14, with a nut under the bar and a self-locking nut on top')
    for x,n in((13,'east'),(-13,'west')): siege(p,x,n,'The cone point of PL-H07 sits in it: no play')
    ref(p,'b06','finished'); p.fin(T_(-13,-6,-6))

# ---- printed parts
def p04():
    p=Piece('PL-P04',PRT+' · on the hub of the altitude wheel PL-H37'); h=p.cote('height',11.2,'Top of the clip; Z = 0 on the toothed part of the wheel'); hh=p.cote('hub',7,'Height of the hub of the wheel. Measure your wheel before you print')
    p.pad('body',XY(.3),rond(28.2),h-.3); p.cut('bore for the hub, from below',XY(.3),rond(20.2),hh-.2,up=True); p.cut('slot for the thin nut',XY(h),bte(-5.1,5.1,-20,5.8),why='Its two flats hold the nut PL-H21: wheel and nut turn together'); p.cut('open on one side, below',XY(.3),bte(-9.494,9.494,-20,0),hh-.2,up=True,why='The clip slides on from the side')
    for a in(45,135): p.cut(f'passage of the screw at {a}°',PL((0,0,3.5),(*pol(1,a),0),(0,0,1)),rond(4.4),20,up=True,why='PL-H48, M4 x 10, in the threads of the hub')
    ref(p,'p04','finished'); p.fin()
def manchon(k,c,l,t):
    p=Piece(c,PRT+t); h=p.cote('length',l,'Length. It sets the stop of the altitude'); p.pad('sleeve',XY(),[rond(13),rond(6.8)],h,why='Between the nut under the bar and the yoke, with one washer PL-H11 on top'); ref(p,k,'finished'); p.fin()
def p05(): manchon('p05','PL-P05',16.3,' · on the rod 111: stops the tilt before the tip of the rod reaches the tripod')
def p16(): manchon('p16','PL-P16',12.2,' · motor kit, on the rod 104: stops the tilt before the altitude motor comes near the telescope')

# ---- controller box of the motor kit, in its own axes: corner of the board E4 = origin, floor at z = 0. Dimensions: upgrades/polar-base-light/cad/controller_box.py
W_,ZT_=2.4,34.; XI,YI=(-22,97.3),(-3,81); PO_=[(x,y) for x in(-18.75,94.05) for y in(-3+3.25,81-3.25)]; ZS=ZT_-2.5-6.5-.2
def goutte(d,c):
    """round hole with a flat 45° roof: it prints without support"""
    r=d/2; k=r*2**.5/2; t=1.12*r; h=r*2**.5-t; return rond(d,c)+poly([(c[0]+x,c[1]+y) for x,y in((-k,k),(-.5*k,0),(.5*k,0),(k,k),(h,t),(-h,t))])
def p13():
    p=Piece('PL-P13',PRT+' · motor kit: board FYSETC E4 and main switch. On a tripod leg, held by two straps'); e=p.cote('wall',W_,'Thickness of the walls and of the floor'); h=p.cote('height',ZT_,'Height of the box, without the lid'); zp=8.4; I=(XI[0],XI[1],YI[0],YI[1])
    p.pad('block',XY(),bte(I[0]-W_,I[1]+W_,I[2]-W_,I[3]+W_,5),h); p.chanfrein('outline of the floor',bord(0),.6,8); p.cut('inside',XY(e),bte(*I,2.6),h-e,up=True)
    p.pad('four posts for the lid',XY(W_),[rect(6.5,6.5,c) for c in PO_],ZT_-W_); T=[(x,y) for x in(3.25,86.75) for y in(3.25,63.75)]; p.pad('four studs for the board',XY(W_),[rond(7,c) for c in T],zp-W_,why='6 mm of air under the board'); p.pad('filler beside the USB socket',XY(W_),bte(87.5,96.3,-2,3),zp-W_)
    p.trous('screws of the lid',XY(ZT_),PO_,d=2.6,h=10,why='Self-tapping screws of 3 mm'); p.trous('screws of the board',XY(zp),T,d=2.6,h=6.8,why='Self-tapping screws of 3 mm')
    K=((13,'azimuth motor'),(29,'altitude motor'),(64,'12 V')); xt=XI[0]+4.7; zt=ZS-2.4
    p.pad('three pillars for the cables',XY(W_),[bte(-23,-12.6,y-4,y+4) for y,_ in K],ZS-W_,why='From the left: azimuth motor, altitude motor, 12 V. Each cable rests on its pillar'); p.cut('three slots in the wall',YZ(-21),[bte(y-3.3,y+3.3,ZS,40) for y,_ in K],5,why='Open at the top: a cable goes in with its plug on')
    p.cut('holes for the cable ties',XZ(-5),bte(xt-2.5,xt+2.5,zt-3,zt),67,why='The tie takes the pull on the cable, not the plug')
    q=.6*2**.5; x0=XI[0]-W_
    for y,n in K: p.cut(f'no sharp edge under the cable, {n}',XZ(3.3-y),poly([(x0-q,ZS),(x0,ZS-q),(x0+q,ZS),(x0,ZS+q)]),6.6)
    p.cut('marks: one dot azimuth, two dots altitude',YZ(x0),[rond(3,(y,ZS-5.5)) for y in(13,26.5,31.5)],.8,up=True); p.cut('main switch',YZ(-21),goutte(6.3,(48,17)),5,why='Roof at 45°: it prints without support')
    p.pad('four ears for the straps',XY(),[f for x in(6.5,78) for f in(bte(x-16.5,x+16.5,-15.9,-4.2,1),rect(26,4,(x,-10.65),1.5),bte(x-16.5,x+16.5,82.2,93.9,1),rect(26,4,(x,88.65),1.5))],4,why='Straps of 25 mm')
    y=13.79; p.cut('opening for the USB plug',YZ(96.3),poly([(y-9,7.5),(y+9,7.5),(y+9,21.7),(y+3.5,27.2),(y-3.5,27.2),(y-9,21.7)]),4.4,up=True)
    f=p.cut('vent in the floor',XY(W_),rect(2.5,26,(9.5,21),1.2),W_,why='Under the two motor drivers'); p.repete('9 vents in the floor',[f],'X_Axis',48,9); f=p.cut('vent in the lower wall',XZ(2.5),rect(2.5,18,(9.5,15)),3.9,up=True); p.repete('9 vents in the lower wall',[f],'X_Axis',48,9); f=p.cut('vent in the upper wall',XZ(-80.5),rect(2.5,18,(28,15)),3.9); p.repete('6 vents in the upper wall',[f],'X_Axis',30,6)
    ref(p,'p13','finished'); p.fin()
LID=App.Placement(V(),App.Rotation(V(1,0,0),180))*App.Placement(V(0,0,-ZT_-W_),App.Rotation())      # its STEP file lies as it is printed
def p14():
    p=Piece('PL-P14',PRT+' · motor kit, lid of the box, with holes for a fan of 40 mm'); z=ZT_; F=(32.6,28.6); e=p.cote('thickness',2.4,'Thickness of the lid'); I=(XI[0],XI[1],YI[0],YI[1]); f=lambda t,r:bte(I[0]+t,I[1]-t,I[2]+t,I[3]-t,r)
    p.pad('plate',XY(z),f(-W_,5),e); p.chanfrein('outline of the top',bord(z+W_),.6,8); p.pad('lip',XY(z),[f(.3,2.3),f(1.9,.6)],2.5,down=True,why='Centres the lid and closes the cable slots: 0.3 mm of clearance')
    p.cut('clearance for the posts',XY(z),[bte(*sorted((x+s*3.65,x-s*9)),*sorted((y+t*3.65,y-t*9))) for x,y in PO_ for s,t in[(1 if x<40 else -1,1 if y<40 else -1)]],3)
    p.trous('screws of the lid',XY(z+W_),PO_,d=3.4,h=W_,why='Self-tapping screws of 3 mm'); p.trous('screws of the fan',XY(z+W_),[(F[0]+i*16,F[1]+j*16) for i in(-1,1) for j in(-1,1)],d=3.4,h=W_,why='Fan 40 x 40 x 10, holes 32 mm apart. Only if the drivers get hot')
    p.cut('grille of the fan',XY(z+W_),[rect(3.4,19,(round(F[0]+i*5.4,4),F[1]+j*10.5))&rond(37,F) for i in range(-3,4) for j in(-1,1)],W_)
    p.compare(p.step,'before engraving',LID); p.grave=True
    p.texte('name',PL((0,0,z+W_),(0,0,1),(0,1,0)),[(q,10.0214,(x,-81.0107)) for q,x in(('H',22.0631),('E',32.28),('M',43.3309),('Y',55.2567))],.6,why='One text for each letter: always 2.4 mm between two letters, no thin fin of plastic'); ref(p,'p14','finished',LID); p.fin()
lance([b01,b02,b03,b04,b05,b06,p04,p05,p16,p13,p14])
