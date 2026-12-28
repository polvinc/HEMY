"""Flange of the sealed body, SB-11: the base flange PW-01 of the Power kit, revision F, with all its functions, turned so that its pockets open on the foot side, and with the collar of the V-ring V-80A.
PIECE=bride | capot_xt60 | boite | fond | volet   T=100 fc.sh sealed_body_flange.py     Study: drawn and checked in 3D, never built, never tested.
Axes of every part here: those of SB-11 in sealed_body.py, so that its PLACE puts them on the mount: z = 0 is the face against the output ring of the RA reducer, +z goes to the foot, x is turned over against PW-01.
Files: the native part and its STEP file, or both in $OUT (a folder) for a trial.
Why from below: the V-ring of RA stands where PW-01 has its open wire pocket and its cover PW-03. Here the metal is whole under the V-ring, and the inlet opens without taking the flange off the mount.
The cable tube PW-02 and its six screws do not change. The parts PW-03 to PW-06 become SB-13 to SB-16."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
_done=os.environ.get('KIT_DONE'); os.environ['KIT_DONE']='1'
import kitlib, kit_weather
from kitlib import *; from kit_weather import entete
if _done is None: del os.environ['KIT_DONE']
OUT=os.environ.get('OUT')
# ---- copied from kit_power.py, PW-01 revision F as committed in 6fa65ba: when the flange of the kit changes, change it here too. Written in the axes of PW-01: M() turns x over
FRONT,MUR,LOBE_FIN,LOBE_R=-6,3,54.6,22                                # LOBE_FIN 54 on PW-01: 0.6 more for the longer slot of the ears
VIS_COUVERCLE=[(-20,48),(-26.7,25)]; VIS_BOITE=(-35.2,19.4)      # screw of the fuse box: (-35.2,18.4) on PW-01. Moved by 1: 1.5 of metal all round its hole, 1.25 round its thread
VIS_GUIDE=[(0,-17.8),(8.9,15.4),(-17.11,4.91),(17.07,5.06),(-12.8,-12.36),(12.91,-12.25)]
PW_M3=[18,36,144,162,198,216,234,252,288,306,324,342]                   # twelve screws of the reducer, on a radius of 27, degrees
PW_M5=[(10,0),(-10,0),(20,0),(-20,0),(11.69,6.75),(-11.69,6.75),(11.69,-6.75),(-11.69,-6.75)]
PW_M6=[(26.87,0),(0,-26.87),(-26.87,0)]; PW_M6_PL=[(13,19.5)]
def dessus(): return arrondi(poly([(-31.9,20),(FRONT-.1,20),(FRONT-.1,LOBE_FIN-.1),(-31.9,LOBE_FIN-.1)],[0,0,2.4,LOBE_R-.1])-rond(65.2),1.2)
CONT=[(-28,1.7),(-51.1,1.7),(-51.1,18.5),(-47.2,27),(-42.3,34),(-38.2,38.6),(-28,38.6)]; CONT_R=[0,.8,1.5,3,3,2,0]; B,H,F=-18.6,-2.1,1.7; CAPOT=(-33.4,-8.6)
def empreinte(g): return poly([(-32-g,0),(0,0),(0,LOBE_FIN+g),(-32-g,LOBE_FIN+g)],[0,0,0,LOBE_R+g])+rond(64+2*g)
def tour_(g): return poly(CONT,CONT_R)-empreinte(g)
# ---- end of the copy
E=26.0                                                                  # thickness: 4 more than PW-01. The fuse box stays 2.9 above the foot face: the altitude bar of the Polar Base Light and its washer stand up to 2.3 there. The eight M5 stay blind
REC,CENTRING,SEAT_M3=11.5,45.1,12.8                                     # recess, centring and metal under the heads of the M3x30: as PW-01
COL,SEAT,SHOULDER,LOW,BACK,ROOF=64.6,79.0,87.0,5.8,1.0,5.0              # bore 0.3 clear of the output ring 64.0; seat of the V-ring (78 to 83 allowed); edge 2.7 from the plate SB-01; back of the V-ring 9.5 from it; ROOF = bottom of the pockets: 4 of metal under the V-ring
TOP=23.5                                                                # the housing stops here, the cover SB-13 lies on it and stays 0.2 under the foot face
AXE=11.2                                                                # height of the axis of the XT60: 0.15 clear of the roof
FIL=14.0                                                                # bottom of the groove for the wires: 2.5 of metal under the recess of the reducer, nothing comes in there
BOSS=9.5                                                                # top of the boss of the fuse box
BOSSE=[(-30,13.55),(-32,13.55),(-32,16.65),(-37.95,16.65),(-37.95,22.15),(-32,22.15),(-32,25.25),(-30,25.25)]; BOSSE_R=[0,0,2.8,2,2,2.8,0,0]      # its outline, axes of PW-01: 2.75 from the axis of the screw on three sides, inside the edge of the plate (43.5). The box SB-14 is cut 0.15 round it
TIE=[(34.5,33.2),(34.5,41.8)]                                           # cable tie of 3.6 at most: outside the V-ring (46.25), and within 59 of the axis: the knobs of the saddle pass there
DZ=ROOF-B                                                               # from the heights in the drawings of PW-04 to PW-06 to those of SB-11: their bottom (-18.6) comes against the plate
def M(s,dy=0):
    """x turned over: from the axes of PW-01 to those of SB-11"""
    if isinstance(s,(list,tuple)): return [M(q,dy) for q in s]
    if isinstance(s,rect): return rect(s.w,s.h,(-s.c[0],s.c[1]+dy),s.r,-s.t)
    if isinstance(s,rond): return rond(s.d,(-s.c[0],s.c[1]+dy))
    if isinstance(s,poly): return poly([(-x,y+dy) for x,y in s.p],s.r)
    if isinstance(s,fente): return fente((-s.a[0],s.a[1]+dy),(-s.b[0],s.b[1]+dy),s.w)
    f=s.face().mirror(V(),V(1,0,0)); f.translate(V(0,dy,0)); return Contour(f)
def haut(s,dy): return rect(s.w,s.h,(s.c[0],s.c[1]+dy),s.r,s.t) if isinstance(s,rect) else poly([(x,y+dy) for x,y in s.p],s.r)
ici=lambda L:[(-x if x else 0,y) for x,y in L]
class Tournee(Piece):
    """a printed part written in the axes of PW-04, drawn in the axes of SB-11: x turned over, heights moved by DZ. For a horizontal lid or a wall it is the mirror image"""
    def _t(p,plane,s):
        r,off,_=plane; L=p._shapes(s)
        if r=='XY_Plane': return XY(off+DZ),M(L),False
        if r=='XZ_Plane': return plane,M(L,DZ),False
        return YZ(-off),[haut(q,DZ) for q in L],True
    def pad(p,label,plane,shapes,h,down=False,both=False,why=''): a,s,f=p._t(plane,shapes); return Piece.pad(p,label,a,s,h,down!=f,both,why)
    def cut(p,label,plane,shapes,h=None,both=False,up=False,why=''): a,s,f=p._t(plane,shapes); return Piece.cut(p,label,a,s,h,both,up!=f,why)
def livre(p,c,rho=1.0):
    p.doc.License='GPL-3.0'; p.doc.LicenseURL='https://www.gnu.org/licenses/gpl-3.0.html'; p.doc.Comment='HEMY upgrade: study, drawn and checked in 3D, never built or tested'; p.doc.CreatedBy=''; p.doc.LastModifiedBy=''
    q=p.body.Shape; p.bad+=[] if q.isValid() and len(q.Solids)==1 else ['not one valid solid']; nom=codes.simple(codes.label(c)); p.out=f'{OUT}/{nom}.FCStd' if OUT else p.out; p.grave=True; p.fin()
    f=f'{OUT}/{nom}.step' if OUT else STEPS+codes.publie(c); os.makedirs(os.path.dirname(f),exist_ok=True); o=p.doc.addObject('Part::Feature','x'); o.Label=nom; o.Shape=q.Solids[0].copy(); import Import; Import.export([o],f); p.doc.removeObject(o.Name); entete(f,nom)
    if OUT: m=q.copy(); m.rotate(V(),V(0,1,0),180); os.makedirs(OUT+'/fe',exist_ok=True); m.exportBrep(f'{OUT}/fe/{c}.brep')      # axes of PW-01, for the strength
    b=q.optimalBoundingBox(False,False); print(f'    {b.XLength:.2f} x {b.YLength:.2f} x {b.ZLength:.2f} | {q.Volume/1000:.2f} cm3, {q.Volume/1000*rho:.0f} g | {len(q.Faces)} faces',flush=True)

def bas_(q): return next(x for x in q.Faces if type(x.Surface).__name__=='Plane' and abs(x.CenterOfMass.z)<1e-7)
def uni(*S):
    """one outline from several shapes, whatever the way each one was drawn"""
    q=[(lambda b:b if b.Volume>0 else b.reversed())(Part.Solid(s.face().Faces[0].extrude(V(0,0,1)))) for s in S]; return Contour(bas_(q[0].fuse(q[1:]).removeSplitter()))
def creux(sh,E_):
    """inside corner of an outline: more than half of a small circle round the edge is in the metal"""
    m=E_.valueAt((E_.FirstParameter+E_.LastParameter)/2); return sum(sh.isInside(m+V(.05*math.cos((a+.3)*math.pi/36),.05*math.sin((a+.3)*math.pi/36),0),1e-7,False) for a in range(72))>38
def adouci(forme,r):
    """the same outline, its inside corners rounded"""
    q=forme.face().Faces[0].extrude(V(0,0,1)); L=[k for k in q.Edges if k.Curve.TypeId=='Part::GeomLine' and abs(k.Curve.Direction.z)>.999 and creux(q,k)]; q=q.makeFillet(float(r),L)
    return Contour(bas_(q))
# pockets of the inlet, in the axes of PW-01: the same places as PW-01
OREILLES=rect(6.4,31.8,(FRONT-MUR-3.2,37.1),3.1)      # 21.2 to 53.0, 1.5 from the recess of the reducer. PW-01: 22.0 to 52.6. Longer here: the groove of the wires does not open its inner corner over the whole height
RELIEF=(FRONT-MUR-2.25,53.0-3.1)                                       # PW-01 rev F: (FRONT-MUR-2.25, 49.5) for a slot that ends at 52.6
RELIEF_IN=(-11.2,24.6)                                               # the other end: on PW-01 the groove of the wires opens this corner, not here. Ears up to 29 over both; 1.38 of metal to the recess
CORPS=lambda:arrondi(rect(18.1,16,(-20.55,37))&rond(40.2,(LOBE_R-32,LOBE_FIN-LOBE_R)),3.1); FENETRE=rect(8,16,(FRONT-1.5,37))
RAINURE=fente((0,0),(-11.2,22),7.6); DEPART=fente((-12.4,21),(-17,33),8.6); COUDE=fente((-14.8,25.5),(-23,33.2),8); PUITS=12.6
def bride():
    p=Piece('SB-11','6061-T6, machined from two sides · base flange PW-01 rev F turned over, with a collar for the V-ring'); R=3.1
    e=p.cote('thickness',E,'From the reducer to the foot'); c=p.cote('centring',CENTRING,'Centring on the reducer, as PW-01'); rec=p.cote('recess',REC,'Depth of the recess, as PW-01: the cable tube PW-02 fits without a change'); s=p.cote('seat',SEAT,'Seat of the V-ring V-80A: 78 to 83 allowed'); b=p.cote('collar_bore',COL,'0.3 clear of the output ring (64.0)'); y=p.cote('socket_y',37,'Distance from the inlet to the axis, as PW-01')
    # from the reducer side
    p.pad('foot',XY(),rond(64),e,why='14.5 of metal under the recess')
    p.pad('plate under the V-ring',XY(BACK),adouci(uni(rond(SHOULDER),M(poly([(20,24),(38.9,28),(38.9,42.5),(35.5,47),(20,47)],[0,4,3,3,4]))),4),ROOF-BACK,why='Whole on the full turn: back of the V-ring at 9.5 from SB-01. It is also the roof of the inlet, and carries the cable tie outside the V-ring')
    p.pad('inlet housing',XY(BACK),M(poly([(-32,0),(FRONT,0),(FRONT,LOBE_FIN),(-32,LOBE_FIN)],[0,0,2.5,LOBE_R])),TOP-BACK,why='Same outline as PW-01. Outside Ø64 it stops 2.5 under the foot face: the cover lies on it')
    p.pad('collar of the V-ring',XY(BACK+1),rond(s),LOW+BACK+1,down=True,why='Its edge passes 2.7 from the plate SB-01, over the heads of the M3 screws')
    p.cut('bore of the collar',XY(-LOW),rond(b),LOW,up=True,why='Over the output ring. Its bottom is the face that carries the mount')
    p.cut('recess for the reducer',XY(),rond(c),rec,up=True,why='As PW-01: 1 mm between the hollow shaft that turns and the plate of the cable tube')
    p.trous('six M3 of the cable tube',XY(rec),ici(VIS_GUIDE),filet='M3',h=7,filet_h=5.5,fond='Angled',up=True,why='As PW-01: unequal spacing, only one position')
    # from the foot side
    p.pad('boss of the fuse box',XY(ROOF),M(poly(BOSSE,BOSSE_R)),BOSS-ROOF,why='It gives the depth for a blind thread: no hole under the V-ring. 1.5 of metal round the hole')
    p.cut('bay in front of the inlet',XY(e),M(poly([(FRONT,24.6),(60,24.6),(60,80),(FRONT,80)],[R,0,0,0])),E-ROOF,why='For the fingers. As PW-01, seen from below; 24.6 and not 23.8: 2 of metal stay beside the recess, which is inside the sealed volume')
    k='As PW-01, from below. One tool of 6, corners of 3.1 or more'
    p.cut('slot for the ears of the XT60',XY(e),M(OREILLES),E-ROOF,why='The front wall holds the ears when the plug is pulled, two prongs of the cover hold them from behind')
    p.cut('relief for the two ends of the ears',XY(e),M([rond(6.2,RELIEF),rond(6.2,RELIEF_IN)]),E-ROOF,why='As PW-01 rev F: without it, the round corner of the tool holds the ear of the XT60 away from the front wall. Same tool')
    p.cut('body of the XT60',XY(e),M(CORPS()),E-ROOF,why=k)
    p.cut('window for the inlet',XY(e),M(FENETRE),E-ROOF,why='It looks sideways, and down on an equatorial mount: the lowest point is here, the water leaves round the plug')
    p.cut('notch for the fuse wires',XY(e),M(rect(8,7.5,(-32,33.75))),E-ROOF,why=k)
    p.cut('groove for the wires',XY(e),M(RAINURE),E-FIL,why='7.6 and not 8, to keep metal next to the nearby M5. It stops 2.5 before the recess of the reducer')
    p.cut('start of the wires',XY(e),M(DEPART),E-FIL,why='Less deep than the pocket of the XT60: the metal left behind the inner ear takes the push of the plug'); p.cut('bend of the wires',XY(e),M(COUDE),E-FIL)
    p.cut('well of the wires',XY(e),rond(PUITS),E-REC,why='THE ONLY HOLE through the flange. The soldered MR30 plug (11.9) passes from below. Closed by the foot of the tube on a film of sealant, and by a plug of silicone round the wires')
    p.trous('eight M5 of the Vixen plate',XY(e),ici(PW_M5),filet='M5',h=11,filet_h=9,fond='Angled',why='Same places as PW-01, blind: 2.2 of metal stays, no water toward the reducer. The screws of the kits go in 6 to 7')
    A=[(round(27*math.cos(math.radians(a)),6),round(27*math.sin(math.radians(a)),6)) for a in PW_M3]
    p.trous('twelve M3x30 screws of the reducer',XY(e),ici(A),d=3.4,lamage=6.5,prof_lamage=e-SEAT_M3,why='The 12 screws of v2.0, at the same places')
    p.trous('three M6 for a head or a wedge',XY(e),ici(PW_M6),filet='M6',h=10.5,filet_h=8.5,fond='Angled',why='As PW-01, on a 38 mm square')
    p.trous('M6 for the Polar Base Light',XY(e),ici(PW_M6_PL),filet='M6',h=9,filet_h=7,fond='Angled',why='As PW-01: rim screw PL-H35, which goes in 6')
    p.trous('two M3 of the inlet cover',XY(TOP),ici(VIS_COUVERCLE),filet='M3',h=8,filet_h=6,fond='Angled',why='Same places as PW-01')
    p.trous('M3 of the fuse box',XY(BOSS),ici([VIS_BOITE]),filet='M3',h=6.2,filet_h=5,fond='Angled',why='Blind: 1.6 of metal stays under the V-ring')
    p.trous('cable tie',XY(ROOF),ici(TIE),d=4.2,why='The tie takes the pull of the cable, not the inlet. Outside the V-ring')
    p.chanfrein('entry of the V-ring',lambda sh:[f'Edge{i}' for i,q in enumerate(sh.Edges,1) if not q.Degenerated and type(q.Curve).__name__=='Circle' and abs(q.Curve.Radius-SEAT/2)<1e-4 and abs(q.Curve.Center.z+LOW)<1e-4],.5,1)
    livre(p,'SB-11',2.70)

def capot_xt60():
    p=Piece('SB-13','Printed PA12 or ASA · from PW-03: lies on the housing, on the foot side, holds the XT60 and closes the groove of the wires'); T=2.3; b=FRONT-MUR; u=math.degrees(math.atan2(22,-11.2)); n=(math.sin(math.radians(u)),-math.cos(math.radians(u)))
    p.pad('cover',XY(TOP),M(dessus()),T,why='0.2 under the foot face: nothing touches the Vixen plate, the wedge or the Polar Base Light')
    p.pad('tongue in the groove',XY(TOP),M(decale(uni(RAINURE,rond(PUITS),DEPART,COUDE,OREILLES,CORPS(),rect(5.5,16,(FRONT-2.75,37))),-.2)&rond(70)),T,why='Closes the groove and the well. The plate under the mount keeps it in its place')
    d=lambda t,o:(-11.2/24.687*t+n[0]*o,22/24.687*t+n[1]*o)
    p.pad('two feet of the tongue',XY(TOP),M([rect(5,1,d(11.5,o),0,u) for o in(3.1,-3.1)]),TOP-FIL-.1,down=True,why='The tongue cannot press on the wires: 5.2 x 9.5 stay free between them')
    p.pad('front tab',XY(TOP),M(rect(2.8,15.6,(FRONT-1.5,37))),TOP-AXE-4.3,down=True,why='Closes the window beside the inlet, and carries the voltage')
    p.pad('prong behind the outer ear',XY(TOP),M(rect(1.9,4.2,(b-5.25,48.1),.6)),TOP-ROOF-1,down=True,why='Between the ear of the XT60 and the metal: takes the push of the plug')
    p.pad('prong behind the inner ear',XY(TOP),M(rect(1.9,2.4,(b-5.25,24.7),.6)),TOP-ROOF-1,down=True,why='The same on the other side, against the step under the wires. They pass beside it')
    p.cut('drain in the tab',YZ(-FRONT+.5),rect(5,1.6,(37,TOP-.8)),5,why='At the lowest point when the RA axis is tilted'); p.cut('drain',XY(TOP+T),M(rond(3,(-25.5,38))),T,why='At the lowest point when the RA axis is upright')
    p.trous('two M3 countersunk screws',XY(TOP+T),ici(VIS_COUVERCLE),d=3.4,fraise=6.4,h=T)
    p.texte('voltage',PL((-FRONT+.1,37,AXE+4.3),(-1,0,0),(0,-1,0)),[('12 V',2.6,(0,4.2)),('11-15 V',2.6,(0,.7))],.4,why='Beside the inlet'); livre(p,'SB-13')

def boite():
    p=Tournee('SB-14','Printed ASA or PA12, never PETG (it gets hot) · from PW-04: hangs under the plate of the flange, open toward the foot, with one screw')
    p.pad('body',XY(B),tour_(.1),H-B,why='0.1 mm of clearance against the flange. Its closed side is now on top: a roof for the fuse')
    p.pad('thicker wall in front of the board',XY(B),poly([(-51.1,1.7),(-51.6,2.2),(-51.6,5.6),(-52.4,7.1),(-52.4,14.5),(-51.1,18),(-49.9,18),(-49.9,1.7)]),H-B,why='It takes the pull outwards. 54.4 from the axis: inside the 55 of the cap')
    p.pad('the same, below the altitude nut',XY(B),poly([(-51.1,1.7),(-52.4,3),(-52.4,8),(-49.9,8),(-49.9,1.7)]),H-B-3.6,why='Not higher: the nut of the altitude bar of the Polar Base Light passes there at 60 degrees')
    p.pad('front face',XY(B+F),rect(15,3.4,(-41.9,1.2)),H-.1-B-F,why='Holds the fuse holder when the fuse is pulled')
    p.pad('cheek against the disc',XY(B),poly([(-35,-6.7),(-34.2,-6.25),(-28,-6.25),(-28,1.6),(-35,1.6)])-empreinte(.1),-.5-B,why='Carries the hinge'); p.pad('reinforced upright',YZ(-49.4),poly([(0,-16.9),(-.5,-16.6),(-1,-16.1),(-1,-2.2),(0,-2.2)]),3,why='It would break first when the box is pulled outwards')
    p.pad('solid corner',XY(B),poly([(-35,1.4),(-28,1.4),(-28,2.9),(-35,2.9)])-empreinte(.1),H-B,why='Joins the cheek to the box over the whole height: this corner takes the pull on the fuse')
    p.cut('recess for the board',XY(H),rect(16.4,9.6,(-41.6,7.7)),H-B-F,why='0.45 further out than in PW-04: the wall against the housing is 1.3 thick and not 0.75. 0.4 of play for the board')
    p.pad('step under the fuse holder',XY(B+1),poly([(-50.2,2.5),(-33.3,2.5),(-33.3,9.2),(-50.2,9.2)]),3.7,why='Fills the free room under the holder, 0.5 below it: 4.7 of roof where the front face pulls on it')
    ch=(((decale(tour_(.1),-1.7)&poly([(-20,12),(-60,12),(-60,60),(-20,60)]))-poly([(-34.8,0),(-20,0),(-20,22.8),(-34.8,22.8)]))-poly([(-60,0),(-48.25,0),(-48.25,18.5),(-60,18.5)])); p.cut('wire chamber',XY(H),ch,H-B-2.8,why='Two rims stop the board when the fuse is pushed in. 2.8 of roof: it bends here when the box is pulled off'); p.cut('way of the IN wire',XY(H),rect(3.8,3.1,(-46.35,13.95)),H-B-2,why='The deep hole of the board looks into it')
    p.pad('block between the two wires',XY(B+1),poly([(-44.45,12.5),(-38.4,12.5),(-38.4,14),(-33.5,14),(-33.5,23),(-42.5,23),(-44.45,19.5)]),10.9,why='It stands on the plate round the boss, carries the column of the screw and stops the middle of the board. The IN wire comes from the deep hole of the board and passes between it and the outside wall; the OUT wire comes from the hole near the foot side and passes over it')
    p.pad('spout in the notch of the flange',XY(-18.5),rect(4.6,7.2,(-30.9,33.75)),12.5,why='No wire touches the metal'); p.cut('opening above the spout',XY(H),rect(6.2,7.4,(-31.1,33.75)),3.9); p.cut('passage for the wires in the spout',XY(H),rect(8,4.8,(-31.9,33.45)),10.85,why='The two wires pass one above the other')
    droit=lambda t:(lambda sh:[f'Edge{i}' for i,q in enumerate(sh.Edges,1) if not q.Degenerated and type(q.Curve).__name__ in('Line','LineSegment') and t(q)])
    p.conge('front corner of the recess',droit(lambda q:all(abs(v.Y-2.9)<1e-3 and abs(v.X-49.8)<1e-3 for v in q.Vertexes) and q.Length>5),.4,1,why='No sharp corner: the wall bends here when the box is pulled outwards')
    p.chanfrein('end of the way of the IN wire',droit(lambda q:all(abs(v.Y-15.5)<1e-3 and abs(v.Z-B-DZ-2.8)<1e-3 for v in q.Vertexes) and 1<q.Length<4.5),.7,1,why='The wire rises gently, and no sharp step in the roof')
    p.cut('window for the fuse',XZ(-3),rect(11.6,4.8,(-41.45,-10),1),14,both=True)
    p.pad('column of the screw',XY(B),poly([(-38.1,18.1),(-36.4,16.2),(-32.1,16.2),(-32.1,26),(-35.5,26),(-38.1,22.6)]),H-B,why='The screw goes from the lid to the boss of the flange: it holds the lid, the box and the wires'); p.cut('screw M3x16, from below',XY(H),rond(3.4,VIS_BOITE),30); p.cut('seat for the foot of the lid',XY(H+.1),rect(6.2,7.6,(-35,18.9)),2.5)
    p.cut('room for the boss of the flange',XY(B),decale(poly([(-28,BOSSE[0][1])]+BOSSE[1:-1]+[(-28,BOSSE[-1][1])],BOSSE_R),.15),BOSS-ROOF+.1,up=True,why='The box still leans on the whole plate of the flange')
    p.pad('hinge of the cap',XY(B),rond(4.2,CAPOT)+poly([(-35,-6),(-35.4,-8.6),(-31.5,-8.6),(-32,-6)]),8.9,why='The cap turns towards the disc: open or closed, it stays within the 55 mm radius'); p.cut('hole for the pivot',XY(-9.7),rond(1.7,CAPOT),7)
    p.cut('latch notch of the cap',XY(-5),poly([(-49.5,.3),(-48.7,.3),(-48.2,.7),(-48.2,1.2),(-48.7,1.7),(-49.5,1.7)]),10)
    p.texte('instruction',PL((52.4,3,-10.35+DZ),(1,0,0),(0,0,-1)),[('15 A MAX',2.4,(0,8.3)),('UNPLUG',2.4,(0,4.7)),('FIRST',2.4,(0,1.1))],.3); livre(p,'SB-14')
def fond():
    p=Tournee('SB-15','Printed ASA or PA12 · from PW-05: closes the fuse box from below, held by the screw of the box and by the inlet cover')
    p.pad('lid',XY(H),(poly(CONT,CONT_R)-poly([(-32.15,0),(0,0),(0,LOBE_FIN+.15),(-32.15,LOBE_FIN+.15)],[0,0,0,LOBE_R+.15]))-rond(64.3),1.6,why='2.9 above the foot face'); p.pad('support pad on the board',XY(H),rect(16,8.9,(-41.55,7.55)),1,down=True,why='Keeps the board at the bottom of its recess')
    p.pad('foot on the column',XY(H),rect(5.4,6.2,(-35.2,19.4)),2.3,down=True,why='Clamped by the screw between its head and the box'); p.pad('foot on the IN wire',XY(H),rect(3.1,4,(-46.35,18.3)),11.1,down=True,why='Presses the wire on the roof of the box: a pull does not reach the solder joint'); p.pad('rib that pinches the OUT wire',XY(H),rect(5.6,2,(-41.2,18.4)),2,down=True,why='Over the block of the box. A pull does not reach the solder joint')
    p.pad('filler above the wires',XY(-5.85),rect(1.9,7,(-33.15,33.75)),3.95); p.pad('tab in the notch of the flange',XY(-5.85),rect(3.8,7,(-30.6,33.75)),5.6,why='Under the inlet cover')
    p.cut('three drains',XY(H+1.6),[rond(2.5,(-34.6,4.4)),rond(2.5,(-47.6,4.4)),rond(2.5,(-35.4,28.5))],4,why='At the lowest points, away from the solder joints: two beside the board, one in the wire chamber')
    Piece.trous(p,'screw M3x16, from below',XY(H+1.6+DZ),ici([VIS_BOITE]),d=3.4,lamage=6.2,prof_lamage=2.5); livre(p,'SB-15')
def volet():
    p=Tournee('SB-16','Printed ASA or PA12 · from PW-06: turns on the hinge of the box, opens with the thumb'); h=CAPOT; D1,D2,b=-.5,-18.2,1.5      # D2: 0.4 lower than PW-06, the plate of the flange is just above
    p.pad('front plate',XY(D2),poly([(-51.1,-9.3),(-35.8,-9.3),(-35.8,-7.3),(-51.1,-7.3)],[1.2,0,0,0]),D1-D2); p.pad('cheek on the foot side',XY(D1),poly([(-51.1,-9.3),(-35.3,-9.3),(-35.3,b),(-51.1,b)],[1.2,0,0,.5]),1.5,down=True)
    p.pad('cheek under the plate',XY(D2),poly([(-51.1,-9.3),(-35.8,-9.3),(-35.8,-7.3),(-35.3,-6.8),(-35.3,b),(-51.1,b)],[1.2,0,0,0,0,.5]),1.1); p.pad('flank',XY(D2),poly([(-51.1,-8.5),(-49.6,-8.5),(-49.6,b),(-51.1,b)],[0,0,0,.5]),D1-D2)
    p.cut('two slots of the spring tab',YZ(-49),rect(8.6,.6,(-2.6,-13.6)),3); p.cut('second slot of the spring tab',YZ(-49),rect(8.6,.6,(-2.6,-5.6)),3); p.pad('bump for the latch notch',XY(-13.1),poly([(-50,.3),(-49.6,.3),(-48.45,.8),(-48.45,1),(-49.6,1.5),(-50,1.5)]),7,why='Pushes 0.45 mm on the way past: this is what keeps the cap closed')
    p.pad('lip for the thumb',XY(D2),poly([(-49.9,-9.3),(-51.2,-10.6),(-53.1,-10.6),(-53.6,-10.1),(-53.6,-8),(-52.4,-8),(-51.1,-6.7),(-50.3,-6.7),(-50.3,-9)]),D1-D2,why='Opens even with gloves on')
    p.pad('hub of the hinge',XY(-9.5),rond(4.2,h)+poly([(-37,-9.3),(-33.4,-10.4),(-33.4,-6.8),(-37,-7.3)]),6.8); p.cut('hole for the hinge pin',XY(-2.7),rond(2.2,h),7); p.cut('water drain',XY(D1),rond(2.5,(-37.6,-4.4)),5,both=True,why='At the lowest point in use')
    p.texte('instruction',PL((36.8,-9.3,-9.55+DZ),(0,-1,0),(0,0,-1)),[('FIRST',3,(0,.2)),('UNPLUG',3,(0,4.4)),('15 A MAX',3,(0,8.6))],.4); livre(p,'SB-16')
lance([bride,capot_xt60,boite,fond,volet])
