"""Polar Base: its parts. PIECE=... freecadcmd polar_base.py
The dimensions come from polar-base/cad/params.py, which stays the source of the order files. Each part has its own axes:
PL-B01 fixed axes of the base: X east, Y toward the pole, Z up, origin on the azimuth axis, on the tripod.   PL-B02 the same, Z = 0 on its under side.
PL-B03 lying flat, origin on the pivot: X toward the pole, Y up.   PL-B04 origin on the pivot: Y = n across the RA axis, Z = u along it.
PL-B05 origin on the axis of its two cone screws, Z along the threaded rod.   PL-B06 origin in the middle of the bar.
PL-B07 the same axes as PL-B03, Z = 0 on its outer face, away from the cheek.   PL-B08 the axes of PL-B01, Z = 0 on its under side, on the tripod.
The electronics cover PL-P17 and its drawer PL-P18 come from their STEP files: polar_base_box.py.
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
    p.trous('columns, in the four pads',XY(e),[(x,y) for x in(40,-40) for y in(27,-20.5)],filet='M6',why='Studs of the hexagon spacers PL-K28, 10 long, with a washer PL-H11 below the plate: 8.8 mm of thread, the tip stays below the pad. Only used with the motors')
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
M4_=[(-37.4368,-.4305),(-59.5479,-3.7611),(-43.6171,-19.4516)]      # three threads M4 of the cheek, for the motor plate PL-B07
def b03():
    p=Piece('PL-B03',AL+' · two identical parts, the east one is turned over'); e=p.cote('thickness',10,'Thickness of the cheek'); m=e/2; bas=-28.86
    B,rp,rb=(-82.,-9.),8.5,8.; a=math.atan2(-B[1],-B[0])+math.acos((rp-rb)/math.hypot(*B)); u,v=(rp*math.cos(a),rp*math.sin(a)),(B[0]+rb*math.cos(a),B[1]+rb*math.sin(a)); toe=(-80,-38.1)
    p.pad('cheek',XY(),poly([u,v,B,tangente(toe,B,rb),toe,(-63.1,-38.1),(-63.1,bas),(8.5,bas),(8.5,0),(0,0)])+rond(17)+rond(16,B),e,why='From the pivot (origin) to the axis of the yoke. The leg goes down beside PL-B02')
    p.conge('inside corner between the leg and the foot',droites('z',(-63.1,bas)),2,1,why='Radius of the milling cutter; clear of the edge of PL-B02')
    p.cut('hole of the altitude pivot',XY(e),rond(12.1),why='Bush PL-H46, 12 outside. '+FIT+': the slit and its screw close it')
    p.cut('slit of the clamp, open below',XY(e),poly([(-1.5,0),(-1.5,-40),(20,-40),(20,-14),(1.5,-14),(1.5,0)]),why='Nothing under the finger: a slit with a closed end would not clamp')
    p.trous('clamp screw of the pivot, passage',YZ(8.5),[(-9.1,m)],d=4.5,h=7); p.trous('clamp screw of the pivot',YZ(-1.5),[(-9.1,m)],filet='M4',h=11.5,why='PL-H28, M4 x 16')
    p.trous('cone screw of the yoke',XY(e),[B],filet='M8',why='PL-H07 with its thin nut PL-H08'); p.cut('hole of the azimuth screw',XY(e),rond(10.1,(-70.35,-26.7)),why='One bush PL-H24 on the west side. On the east side nothing goes through')
    p.trous('motor plate PL-B07',XY(e),M4_,filet='M4',why='West cheek: three screws PL-K19 through the plate and the spacers PL-K18, 9 mm in. East cheek: they stay free')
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
    p.trous('two screws of the altitude motor, made at home',XZ(9),[(8.3,-2.9),(28.3,-2.9)],filet='M5',h=6.5,why='Not in the order file: drill them with the bracket PL-K21 as a template, 6.5 deep, never more than 7. The rod and the cone seat are behind them')
    ref(p,'b05','finished'); p.fin()
def b06():
    p=Piece('PL-B06',AL+' · the threaded rod is screwed through it; pivots between the ears of PL-B04'); L=p.cote('length',26,'Length, between the points of the two cone screws'); a=p.cote('side',12,'Side of the square')
    p.pad('bar',XY(),rect(L,a),a,both=True); p.trous('threaded rod',XY(a/2),[(0,0)],filet='M6',why='PL-H14, with a nut under the bar and a self-locking nut on top'); p.trous('latitude scale',XZ(6),[(-5.3,0),(5.3,0)],filet='M3',h=4.5,filet_h=3.3,why='PL-P21, two screws PL-H47. Blind: deeper, the holes in the two ends would open into them')
    for x,n in((13,'east'),(-13,'west')): siege(p,x,n,'The cone point of PL-H07 sits in it: no play')
    ref(p,'b06','finished'); p.fin(T_(-13,-6,-6))

def b07():
    p=Piece('PL-B07',AL+' · on three spacers of 3 mm, on the outer face of the west cheek. Carries the azimuth motor'); e=p.cote('thickness',4,'Thickness of the plate'); y,z=MOT_; f=math.radians(-10); u,v=(math.cos(f),-math.sin(f)),(math.sin(f),math.cos(f))
    p.pad('plate',XY(),poly([(-31.5,6),(-89,9.5),(-111,0),(-136,-6.5),(-141.1,-11.7),(-144,-17.6),(-140.5,-51.5),(-98,-51.5),(-92,-45.5),(-92,-13),(-53,-13),(-50.5,-25.5),(-36.5,-25.5)],[5,6,8,5,4,8,6,6,5,1,3,5,5]),e,why='Leaves the room to the needle bearing of the azimuth screw and to the wheel')
    p.cut('clearance for the cone screw of the yoke',XY(e),rond(18,(-82,-9)),why='End of PL-H07 and its thin nut PL-H08')
    l=lambda q,d:fente((round(q[0]-2,6),q[1]),(round(q[0]+2,6),q[1]),d); p.cut('centre of the azimuth motor',XY(e),l((y,z),23),why='Collar of 22 of the motor. 2 mm to each side: the slots set the tension of the belt')
    p.cut('four slots of the motor screws',XY(e),[l((round(y+15.5*(i*u[0]+j*v[0]),6),round(z+15.5*(i*u[1]+j*v[1]),6)),3.4) for i,j in((1,1),(1,-1),(-1,-1),(-1,1))],why='PL-K07, M3 x 8. The motor is turned by 10°: most room to the yoke and to the rod')
    p.trous('screws on the cheek',XY(e),M4_,d=4.5,why='PL-K19, M4 x 16, through the spacers PL-K18')
    p.trous('hood',XY(e),[(-89.5,3.5),(-72,3.5)],filet='M3',why='PL-K29, M3 x 8, hold the printed hood PL-P19. 3.4 mm of metal or more round the threads')
    ref(p,'b07','finished',T_(-27,-47,0)*B07_); p.fin(App.Placement(V(-143.80617,9.424108,0),App.Rotation(V(0,0,1),-90)))
def b08():
    p=Piece('PL-B08',AL+' · on the tripod, under the four columns. Only with the motors'); e=p.cote('thickness',10,'Thickness of the plate'); q=p.cote('head_counterbore',4.6,'Depth of the counterbores for the heads of PL-H06')
    p.pad('plate',XY(),sym([(48.5,37.2),(48.5,-32.8)],5),e,why='Same outline as PL-B02'); D=PL((0,0,0),(0,0,-1),(1,0,0))
    p.trous('screw of the tripod, to be tapped 3/8-16 UNC',XY(e),[(0,0)],d=8,why='Thread of the photo tripods. The shop taps it: 3/8-16 UNC, drill 8.0'); p.trous('fixing on the tripod, radius 30',XY(e),[pol(30,a) for a in(90,210,330)],filet='M6',why='For a tripod head with three M6 on a circle of 60 mm. None on the south side: the edge is too near')
    p.trous('screws of the columns, from below',D,[(x,-y) for x in(40,-40) for y in(27,-20.5)],d=6.6,lamage=11,prof_lamage=q,why='PL-H06, M6 x 12, up into the foot of the spacers PL-K28'); p.trous('screws of the electronics cover',XY(e),[(40,3),(-40,3)],filet='M3',why='PL-E08, M3 x 8, through the feet of PL-P17')
    ref(p,'b08','finished',T_(0,0,41.2)); p.fin(App.Placement(V(-48.5,37.2,10),App.Rotation(V(1,0,0),180)))
MOT_=(-117.469224,-26.7)      # axis of the azimuth motor in the axes of PL-B07, belt at its middle tension: Y_AZM of motors.py, minus 27
B07_=App.Placement(App.Matrix(0,1,0,0, 0,0,1,0, 1,0,0,52.5))      # from the axes of the base, where the Python model draws it

# ---- printed parts
def grips(k,d,r): return rep(rond(d),[pol(r,360*(i+.5)/k-90) for i in range(k)])
def p04():
    p=Piece('PL-P04',PRT+' · on the hub of the altitude wheel PL-H37. A finger turns it through the notch in the roof of the hood'); h=p.cote('height',11.2,'Top of the pocket of the thin nut; Z = 0 on the toothed part of the wheel'); hh=p.cote('hub',7,'Height of the hub of the wheel. Measure your wheel before you print')
    p.pad('body',XY(.3),rond(28.2),h-.3); p.pad('rim',XY(7.7),rond(44),5.8,why='The key of the two screws PL-H48 passes below it'); p.cut('grips for the finger',XY(7),grips(14,6,22.6),10,up=True)
    p.cut('bore for the hub, from below',XY(.3),rond(20.2),hh-.2,up=True); p.cut('slot for the thin nut',XY(14),bte(-5.1,5.1,-30,5.8),14,why='Its two flats hold the nut PL-H21: wheel and nut turn together'); p.cut('open on one side, below',XY(.3),bte(-9.494,9.494,-30,0),hh-.2,up=True,why='The crown slides on from the side')
    p.cut('room for the disc springs',XY(h),rond(13.6),10,up=True); p.cut('the same, open on one side',XY(h),bte(-6.8,6.8,-30,0),10,up=True)
    for a in(45,135): p.cut(f'passage of the screw at {a}°',PL((0,0,3.5),(*pol(1,a),0),(0,0,1)),rond(4.4),20,up=True,why='PL-H48, M4 x 10, in the threads of the hub')
    ref(p,'p04','finished'); p.fin()
def manchon(code,l,why,r):
    p=Piece(code,PRT+' · '+why); h=p.cote('length',l,'Length. It sets the stop of the altitude'); p.pad('sleeve',XY(),[rond(13),rond(6.8)],h,why='Between the nut under the bar and the yoke, with one washer PL-H11 on top'); ref(p,r,'finished'); p.fin()
def p05(): manchon('PL-P05',16.3,'on the rod 111: stops the tilt before the tip of the rod reaches the tripod','p05')
def p16(): manchon('PL-P16',9.8,'on the rod 104: stops the tilt before the tip of the rod reaches the tripod','p16')
def p20():
    p=Piece('PL-P20',PRT+' · on the head of the azimuth screw PL-H18, with the motors. A finger turns it through the notch in the west side of the hood'); af=p.cote('head',13.3,'Hexagon for the head of the screw M8, 13 across flats')
    p.pad('body',XY(.2),rond(44),6,why='Z = 0 on the outer side of the azimuth wheel, outward'); p.chanfrein('as the hood above it',contour('z',6.2),4.6,1); p.cut('grips for the finger',XY(-1),grips(12,7,21.6),10,up=True)
    c=float(af)/math.sqrt(3); p.cut('head of the azimuth screw',XY(-1),poly([(round(c*math.cos(math.radians(60*i)),9),round(c*math.sin(math.radians(60*i)),9)) for i in range(6)]),10,up=True)
    p.cut('screw M3',PL((0,0,3.2),(0,1,0),(1,0,0)),rond(3.3),30,up=True,why='PL-K29, M3 x 8: its tip presses on a flat of the head, the crown cannot slide off'); p.cut('head of this screw',XY(-1),bte(-3.1,3.1,14.45,30),10,up=True); p.cut('nut of this screw',XY(.3),bte(-3.4,3.4,8.85,11.55),10,up=True,why='PL-K32, nut M3')
    ref(p,'p20','finished'); p.fin()
def p21():
    p=Piece('PL-P21',PRT+' · on the altitude bar PL-B06, in front of the yoke PL-B05. Read it where the top edge of the yoke crosses it: degrees on the west tongue, gap in mm on the east one')
    p.pad('plate',XZ(6.1),bte(-12.9,12.9,-10.8,6),5.2,why='Screwed on the south face of the bar. Flat in front: it is printed face down, without support. Axes: X east, Y to the north, Z up along the rod, origin in the middle of the bar'); p.pad('arm',XZ(9.5),bte(-30.2,30.2,-10.8,-6.2),1.8)
    p.trous('two screws PL-H47',XZ(11.3),[(-5.3,0),(5.3,0)],d=3.4,lamage=6.4,prof_lamage=2.2,why='M3 x 6 in the two threads of the bar, 3 mm of plastic under the heads')
    for n,s,l in(('west: latitude',-1,-52.5),('east: gap',1,-47.4)): p.pad(f'tongue, {n}',XY(l),poly([(s*22.5,-9.5),(s*30.2,-9.5),(s*30.2,-11.3),(s*25.3,-11.3),(s*22.5,-10.3)]),-10.3-l,why='0.5 mm in front of the yoke. The edge where the marks are is thin: read it straight from the front')
    p.avant_gravure(); a=math.atan2(1,2.8); u,w=math.cos(a),math.sin(a); L=lambda q:(lambda y,z:math.hypot(y,z)-22)(82-83*math.sin(math.radians(q)),9+83*math.cos(math.radians(q)))          # nut under the bar + ... = distance to the top edge of the yoke, minus 17
    zl={q:-(math.hypot(82-83*math.sin(math.radians(q)),9+83*math.cos(math.radians(q)))-39) for q in range(31,61)}      # height of the mark of a latitude: the top of the yoke is 39 above its axis
    p.cut('marks of the latitude, 31 to 60',PL((-22.5,-10.3,0),(w,-u,0),(u,w,0)),[rect(2.1 if q%5==0 else 1.4,.45,(-.6-(2.1 if q%5==0 else 1.4)/2,round(z,6))) for q,z in zl.items()],.4,why='One mark = 1 degree. Rub a white pencil or paint in the marks')
    p.cut('marks of the gap, 0 to 36 mm',PL((22.5,-10.3,0),(-w,-u,0),(u,-w,0)),[rect(2.1 if g%5==0 else 1.4,.45,(.6+(2.1 if g%5==0 else 1.4)/2,-11-g)) for g in range(37)],.4,why='From the nut under the bar to the top of the yoke: the figure that the board asks')
    F=PL((0,-11.3,0),(0,-1,0),(1,0,0)); p.texte('numbers of the latitude',F,[(str(q),2.51,(-27.6,round(zl[q]-1.255,6))) for q in range(35,61,5)],.4); p.texte('numbers of the gap',F,[(str(g),2.51,(27.6,-11-g-1.255-(.6 if g==0 else 0))) for g in(0,10,20,30)],.4); p.texte('titles',F,[('LAT',3.01,(-20.5,-10.005)),('mm',2.26,(20.5,-9.6))],.4)
    ref(p,'p21','finished'); p.fin()
def p22():
    p=Piece('PL-P22',PRT+' · slides over the counter nut PL-H08 of the azimuth screw. Two set screws stand on the tripod plate, so that the nut cannot turn; a third one blocks the nut in it. Axes: X along the azimuth screw, toward the east, origin on the axis of the barrel nut PL-H26. Print it open side down')
    d=p.cote('outside',17.6,'Outside, round the nut'); w=p.cote('back_wall',1.4,'Wall behind the nut'); b=p.cote('bore',9.2,'Passage of the azimuth screw, thread M8'); x0,x1=-13.138403,-9.438403; xk,zk=round(x0-.3,6),-4.6      # west side of the nut; open side, 0.3 mm before the washer PL-H50; plane behind the nut; top of the ears
    p.pad('ring round the nut',YZ(x0-w),rond(d),round(x1-x0,6)+w); p.cut('room for the key, both sides',YZ(xk),[bte(4.9,20,zk,20),bte(-20,-4.9,zk,20)],5,why='The two set screws in the ears are turned from above, hexagon key of 1.5')
    B=rect(4.4,6,(round(-9.2*math.cos(math.radians(15)),6),round(-9.2*math.sin(math.radians(15)),6)),0,15); p.pad('boss for the third set screw',YZ(xk),B,round(x1-xk,6),why='On the south side, 15° below the horizontal: halfway between two flats of the nut, in both ways it can lie in the 12 corners'); p.pad('the same boss, behind the nut',YZ(x0-w),B-bte(-8.4,0,zk,20),w-.3,why='Leaves the room to the key of the set screw beside it')
    p.pad('two ears',YZ(xk),[bte(4.4,9,-8.2,zk),bte(-9,-4.4,-8.2,zk)],round(x1-xk,6)); p.pad('ends of the ears, behind the nut',YZ(round(x0-3.95,6)),[bte(4.4,9,-8.2,zk)-rond(16),bte(-9,-4.4,-8.2,zk)-rond(16)],3.65,why='Outside the circle of the lock nut of the azimuth screw')
    H=[(round(6.6/math.cos(math.radians(15))*math.cos(math.radians(15*i)),9),round(6.6/math.cos(math.radians(15))*math.sin(math.radians(15*i)),9)) for i in range(1,24,2)]; T=[(round(13.2/math.sqrt(3)*math.cos(math.radians(30*i)),9),round(13.2/math.sqrt(3)*math.sin(math.radians(30*i)),9)) for i in range(12)]
    p.cut('pocket of the nut, 12 corners',YZ(x1),poly([q for t,h in zip(T,H) for q in(t,h)]),round(x1-x0,6),why='Nut M8, 13 across flats. It goes in every 30°'); p.cut('passage of the azimuth screw',YZ(x0),rond(b))
    p.trous('two set screws on the tripod plate',XY(zk),[(round(x0-1.95,6),y) for y in(-6.7,6.7)],filet='M3',why='PL-H49, M3 x 5, flat point'); a=math.radians(15); p.trous('set screw that blocks the nut',PL((0,-11.4*math.cos(a),-11.4*math.sin(a)),(0,-math.cos(a),-math.sin(a)),(1,0,0)),[(round(x0+1.25,6),0)],filet='M3',h=6.4,why='PL-H49, M3 x 5: its tip touches a flat of the nut. Without it the nut could turn by 2 to 4° in its pocket')
    ref(p,'p22','finished'); p.fin()
def p19():
    p=Piece('PL-P19',PRT+' · over both motors, their belts and their pulleys. Turns in azimuth, does not lean. Print it roof down'); t=p.cote('wall',2,'Thickness of the walls'); un=lambda n:V(*n).normalize()
    p.pad('block',XY(-8),poly([(50.4,-21),(50.4,-119.701607),(37.531607,-132.57),(-42.339933,-132.57),(-76.5,-98.409933),(-76.5,-21)]),82.42,why='Axes of the azimuth plate PL-B02: X east, Y toward the pole, origin on the azimuth axis, Z = 0 under the tripod plate')
    for nom,n,d in(('south slope',(0,-1,1),120.77),('south face, leaning',(0,-37,18.3),126.65),('east',(1,0,1),70.31),('west',(-1,0,1),80.51),('south-east corner',(1,-1,1),119.86),('south-west corner',(-1,-1,1),119.48),('small face, south-east',(1,-2,1),130.48),('small face, south-west',(-1,-2,1),131.97),('west, above the azimuth motor',(-2.4,-1.1,1),111.42)):
        u=un(n); p.cut(nom,PL(tuple(u*d),tuple(u),(-u.y,u.x,0)),rect(320,320),70,up=True,why='3.5 to 4 mm from what the motors sweep from 30.5 to 60.5°: 2 mm of wall, the rest is air')
    p.coque('open below and to the north',[plan('z',-8),plan('y',-21)],t,why='The altitude motor leans inside it')
    p.cut('north edge, over the motors',XY(-8),poly([(-52.7,-69.5),(60,-69.5),(60,-10),(-52.7,-10)]),120,up=True,why='Only the bay of the azimuth belt goes further north, west of PL-B07')
    p.pad('pad on PL-B07',XZ(38.5),poly([(-52.7,44.8),(-52.7,60),(-55.7,57),(-55.7,44.8)]),30.5,why='Stands on the outer face of the motor plate, 0.2 mm away'); G=[(-62.5,50.5),(-45,50.5)]
    p.cut('way of the two screws M3',YZ(-55.7),rep(rond(6.8),G),40,why='For the heads of PL-K29 and the key of 2'); p.cut('two screws M3',YZ(-52),rep(rond(3.4),G),5,why='PL-K29, M3 x 8, in the threads of PL-B07')
    p.cut('notch in the roof',XY(60),poly([(-34,-90),(20,-90),(20,-60),(-34,-60)],[8,8,0,0]),30,up=True,why='For the finger that turns the crown PL-P04 of the altitude'); p.cut('notch in the west side',YZ(-66),poly([(-36,2),(-10,2),(-10,40),(-36,40)],[8,0,0,8]),24,why='For the finger that turns the crown PL-P20 of the azimuth')
    p.pad('tongue',YZ(47.8),poly([(-72,-8),(-72,28),(-66,28),(-26,33),(-17.6,33.6),(-11.6,31.5),(-10.1,27),(-12.6,21.5),(-54,21),(-60,14),(-60,-8)]),2.6,why='Beside the east cheek, below the cone screw of the yoke. Push its end out by a few mm to pass the thin nut PL-H08')
    p.pad('boss of the tongue',YZ(45.6),rond(8,(-16.6171,27.5484)),4.8,why='Stands on the cheek, 0.1 mm away'); p.cut('screw M4',YZ(55),rond(4.5,(-16.6171,27.5484)),14.5,why='PL-K30, M4 x 10, in the third thread M4 of the east cheek')
    p.cut('six slots for the air',XZ(137.57),[rect(4,14,(x,7)) for x in(-34,-22,-10,2,14,26)],13)
    p.cut('two slots for a cable tie',YZ(56.4),[rect(1.8,3.4,(y,25.6)) for y in(-55.4,-44.6)],12,why='Tie of the cable of the mount, which comes down here at 45°')
    p.avant_gravure(); n=un((0,-37,18.3)); p.texte('HEMY',PL((-12,(126.65-37*n.z)/n.y,37),tuple(n),(1,0,0)),[('HEMY',12.2,(0,-6.1))],.8)
    fl=lambda x,y,dx,dy,s:poly([(x+dx*s,y+dy*s),(x-dy*s*.8,y+dx*s*.8),(x+dy*s*.8,y-dx*s*.8)]); R,Q=PL((-7,-94,74.42),(0,0,1),(1,0,0)),PL((-76.5,-47,19),(-1,0,0),(0,-1,0))
    p.cut('arrows on the roof',R,[fl(-21.5,0,-1,0,2.6),fl(19.5,0,1,0,2.6)],.8,why='Which way to push the crown PL-P04'); p.texte('LAT - and +',R,[('LAT –',3.3,(-11,-1.65)),('LAT +',3.3,(9,-1.65))],.8)
    p.cut('arrows on the west side',Q,[fl(-5,7,0,1,4),fl(-5,-7,0,-1,4)],.8,why='Which way to push the crown PL-P20: up, the RA axis goes to the west'); p.texte('W and E',Q,[('W',6.45,(4,5.375)),('E',6.45,(4,-11.825))],.8); ref(p,'p19','finished'); p.fin()
lance([b01,b02,b03,b04,b05,b06,b07,b08,p04,p05,p16,p19,p20,p21,p22])
