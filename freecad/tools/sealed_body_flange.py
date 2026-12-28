"""Flange of HEMY v2.1, SB-11, 22 thick, and the printed housing SB-13 that hangs under it: 12 V inlet XT60, 4-contact connector of the Polar Base Light (GX12-4) and its 3 A fuse.
PIECE=bride | logement   T=100 fc.sh sealed_body_flange.py     Study: drawn and checked in 3D, never built, never tested.
Axes of both parts: z = 0 is the face against the output ring of the RA reducer, +z goes to the foot. sealed_body.py (PLACE) puts them on the mount: x_mount = -x, y_mount = y, z_mount = -8.5 - z.
The outlines below are written with x as on the mount, then M() turns x over.
Files: the native part and its STEP file, or both in $OUT (a folder) for a trial.
What comes from the flange PW-01 of the Power kit, unchanged: centring, recess, all the screws and threads, the well and the groove of the wires, the tube PW-02 and its six screws.
What is gone since the first sealed flange (26 thick): the fuse F3 and its box (SB-14 to SB-16), and every pocket of the inlet in the metal. The printed housing holds the inlet, the metal is a round flange with one flat."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
_done=os.environ.get('KIT_DONE'); os.environ['KIT_DONE']='1'
import kitlib, kit_weather
from kitlib import *; from kit_weather import entete
if _done is None: del os.environ['KIT_DONE']
OUT=os.environ.get('OUT')
# ---- the flange
E,FLAT,GROW=22.0,24.6,55.5                                             # thickness, as PW-01; flat side of the foot: 2 of metal beside the recess, which is inside the sealed volume; largest radius of the plate: the knobs of the saddle come down beside it from 58 on
REC,CENTRING,SEAT_M3=11.5,45.1,12.8                                     # recess, centring and metal under the heads of the M3x30: as PW-01
COL,SEAT,SHOULDER,LOW,BACK,ROOF=64.6,79.0,87.0,5.8,1.0,5.0              # bore 0.3 clear of the output ring 64.0; seat of the V-ring (78 to 83 allowed); edge 2.7 from the plate SB-01; back of the V-ring 9.5 from it; ROOF: the plate is 4 thick
FIL,PUITS=14.0,12.6                                                     # bottom of the groove for the wires: 2.5 of metal under the recess of the reducer. Well: the soldered MR30 plug (11.9) passes
VIS_GUIDE=[(0,-17.8),(8.9,15.4),(-17.11,4.91),(17.07,5.06),(-12.8,-12.36),(12.91,-12.25)]
PW_M3=[18,36,144,162,198,216,234,252,288,306,324,342]                   # twelve screws of the reducer, on a radius of 27, degrees
PW_M5=[(10,0),(-10,0),(20,0),(-20,0),(11.69,6.75),(-11.69,6.75),(11.69,-6.75),(-11.69,-6.75)]
PW_M6=[(26.87,0),(0,-26.87),(-26.87,0)]; PW_M6_PL=[(13,19.5)]
U_=math.radians(117.0); DIR=(math.cos(U_),math.sin(U_)); LARGE=7.2      # direction of the groove: between an M3 and an M5, as PW-01
TIE=[(36.0,33.0),(31.5,41.2)]                                           # cable tie of 3.6 at most: outside the V-ring (46.25)
VIS=[(-14.5,50.6),(-47.0,23.8)]                                         # two M3x10 of the housing, through threads: they are outside the V-ring, the air is outside there
# ---- the inlet housing
XF,YC,AXE,CADRE=4.0,38.4,11.2,2.5                                       # CADRE: the front of the housing stands so far in front of the inlet, round the plug. XT60: its front plane, its axis (y, z). The metal of the flange is 0.15 above its flange
GX,GY,GZ,GA=-32.5,40.5,13.95,10.0                                        # GX12-4: centre of the outside face of its wall, tilted by 10 deg toward the foot; its wall is 4 thick
FX,FY,FZ=-40.4,3.5,9.7                                                  # fuse holder Keystone 3568 (16.0 x 6.73 x 7.37): middle, front face of the housing, middle
BAS,SOL=21.7,19.4                                                       # underside of the housing, 0.3 above the foot face, and its floor
def M(s):
    """x turned over"""
    if isinstance(s,(list,tuple)): return [M(q) for q in s]
    if isinstance(s,rect): return rect(s.w,s.h,(-s.c[0],s.c[1]),s.r,-s.t)
    if isinstance(s,rond): return rond(s.d,(-s.c[0] if s.c[0] else 0,s.c[1]))
    if isinstance(s,poly): return poly([(-x,y) for x,y in s.p],s.r)
    if isinstance(s,fente): return fente((-s.a[0] if s.a[0] else 0,s.a[1]),(-s.b[0],s.b[1]),s.w)
    return Contour(s.face().mirror(V(),V(1,0,0)))
ici=lambda L:[(-x if x else 0,y) for x,y in L]
def livre(p,c,rho=1.0):
    p.doc.License='GPL-3.0'; p.doc.LicenseURL='https://www.gnu.org/licenses/gpl-3.0.html'; p.doc.Comment='HEMY upgrade: study, drawn and checked in 3D, never built or tested'; p.doc.CreatedBy=''; p.doc.LastModifiedBy=''
    q=p.body.Shape; p.bad+=[] if q.isValid() and len(q.Solids)==1 else ['not one valid solid']; nom=codes.simple(codes.label(c)); p.out=f'{OUT}/{nom}.FCStd' if OUT else p.out; p.grave=True; p.fin()
    f=f'{OUT}/{nom}.step' if OUT else STEPS+codes.publie(c); os.makedirs(os.path.dirname(f),exist_ok=True); o=p.doc.addObject('Part::Feature','x'); o.Label=nom; o.Shape=q.Solids[0].copy(); import Import; Import.export([o],f); p.doc.removeObject(o.Name); entete(f,nom)
    b=q.optimalBoundingBox(False,False); print(f'    {b.XLength:.2f} x {b.YLength:.2f} x {b.ZLength:.2f} | {q.Volume/1000:.2f} cm3, {q.Volume/1000*rho:.0f} g | {len(q.Faces)} faces',flush=True)
def bas_(q): return next(x for x in q.Faces if type(x.Surface).__name__=='Plane' and abs(x.CenterOfMass.z)<1e-7)
def uni(*S):
    """one outline from several shapes, whatever the way each one was drawn"""
    q=[(lambda b:b if b.Volume>0 else b.reversed())(Part.Solid(s.face().Faces[0].extrude(V(0,0,1)))) for s in S]; return Contour(bas_(q[0].fuse(q[1:]).removeSplitter()))
def creux(sh,E_):
    """inside corner of an outline: more than half of a small circle round the edge is in the metal"""
    m=E_.valueAt((E_.FirstParameter+E_.LastParameter)/2); return sum(sh.isInside(m+V(.05*math.cos((a+.3)*math.pi/36),.05*math.sin((a+.3)*math.pi/36),0),1e-7,False) for a in range(72))>38
def coins(forme,r,dedans):
    """the same outline, its inside corners rounded, or its outside ones"""
    q=forme.face().Faces[0].extrude(V(0,0,1)); L=[k for k in q.Edges if abs(k.CenterOfMass.z-.5)<1e-6 and k.Curve.TypeId=='Part::GeomLine' and abs(k.Curve.Direction.z)>.999 and creux(q,k)==dedans and abs(k.Length-1)<1e-6]
    L=[k for k in L if (lambda F:len(F)==2 and abs(abs(F[0].normalAt(*F[0].Surface.parameter(k.CenterOfMass)).dot(F[1].normalAt(*F[1].Surface.parameter(k.CenterOfMass))))-1)>1e-4)(q.ancestorsOfType(k,Part.Face))]
    return Contour(bas_(q.makeFillet(float(r),L)))
adouci=lambda f,r:coins(f,r,True)
RAINURE=fente((0,0),(36*DIR[0],36*DIR[1]),LARGE)
def assiette():
    """outline of the plate: under the V-ring, a quarter of a circle over the housing, an arm for the cable tie"""
    q=rond(2*GROW)&poly([(XF+CADRE,0),(XF+CADRE,60),(-60,60),(-60,-2),(0,-2)]); a=rond(2*GROW)&poly([(20,28),(60,28),(60,60),(26,60),(26,30)])
    return coins(coins(uni(rond(SHOULDER),q,a),4,True),3,False)

def bride():
    p=Piece('SB-11','6061-T6, machined from two sides · round flange with one flat, and a collar for the V-ring. From the base flange PW-01')
    e=p.cote('thickness',E,'From the reducer to the foot'); c=p.cote('centring',CENTRING,'Centring on the reducer, as PW-01'); rec=p.cote('recess',REC,'Depth of the recess, as PW-01: the cable tube PW-02 fits without a change'); s=p.cote('seat',SEAT,'Seat of the V-ring V-80A: 78 to 83 allowed'); b=p.cote('collar_bore',COL,'0.3 clear of the output ring (64.0)')
    # from the reducer side
    p.pad('foot',XY(),rond(64)&poly([(-40,-40),(40,-40),(40,FLAT),(-40,FLAT)]),e,why='10.5 of metal under the recess. One flat side: the inlet and its plug stand there')
    p.pad('disc against the reducer',XY(),rond(64),ROOF,why='Whole face against the output ring')
    p.pad('plate',XY(BACK),M(assiette()),ROOF-BACK,why='Whole on the full turn under the V-ring: its back stands 9.5 from SB-01. It is also the roof of the inlet housing, and carries the cable tie')
    p.pad('collar of the V-ring',XY(BACK+1),rond(s),LOW+BACK+1,down=True,why='Its edge passes 2.7 from the plate SB-01, over the heads of the M3 screws')
    p.cut('bore of the collar',XY(-LOW),rond(b),LOW,up=True,why='Over the output ring. Its bottom is the face that carries the mount')
    p.cut('recess for the reducer',XY(),rond(c),rec,up=True,why='As PW-01: 1 mm between the hollow shaft that turns and the plate of the cable tube')
    p.trous('six M3 of the cable tube',XY(rec),ici(VIS_GUIDE),filet='M3',h=7,filet_h=5,fond='Angled',up=True,why='As PW-01: unequal spacing, only one position')
    # from the foot side
    p.cut('groove for the wires',XY(e),M(RAINURE),e-FIL,why='7.2 wide: 1.25 of metal beside the thread of the nearby M5. One straight slot, open at the flat')
    p.cut('well of the wires',XY(e),rond(PUITS),e-REC,why='THE ONLY HOLE through the sealed part of the flange. The soldered MR30 plug (11.9) passes from below. Closed by the foot of the tube on a film of sealant, and by a plug of silicone round the wires')
    p.trous('eight M5 of the Vixen plate',XY(e),ici(PW_M5),filet='M5',h=8,filet_h=6.5,fond='Angled',why='Same places as PW-01, blind: 1.2 of metal stays, no water toward the reducer. Screws go in 6 at most: M5x12 with a washer of 1, or the M5x20 of the Polar Base Light')
    A=[(round(27*math.cos(math.radians(a)),6),round(27*math.sin(math.radians(a)),6)) for a in PW_M3]
    p.trous('twelve M3x30 screws of the reducer',XY(e),ici(A),d=3.4,lamage=6.5,prof_lamage=e-SEAT_M3,why='The 12 screws of v2.0, at the same places')
    p.trous('three M6 for a head or a wedge',XY(e),ici(PW_M6),filet='M6',h=10.5,filet_h=8.5,fond='Angled',why='As PW-01, on a 38 mm square')
    p.trous('M6 for the Polar Base Light',XY(e),ici(PW_M6_PL),filet='M6',h=7.8,filet_h=6.5,fond='Angled',why='As PW-01: rim screw PL-H35, which goes in 6')
    p.trous('two M3 of the inlet housing',XY(ROOF),ici(VIS),filet='M3',why='Through the plate, 4 of thread: outside the V-ring')
    p.trous('cable tie',XY(ROOF),ici(TIE),d=4.2,why='The tie takes the pull of the cable, not the inlet. Outside the V-ring')
    p.chanfrein('entry of the V-ring',lambda sh:[f'Edge{i}' for i,q in enumerate(sh.Edges,1) if not q.Degenerated and type(q.Curve).__name__=='Circle' and abs(q.Curve.Radius-SEAT/2)<1e-4 and abs(q.Curve.Center.z+LOW)<1e-4],.5,1)
    livre(p,'SB-11',2.70)

def pied(g): return rond(64+2*g)&poly([(-40,-40),(40,-40),(40,FLAT+g),(-40,FLAT+g)])      # foot of the flange, g larger
def dehors():
    """outline of the housing"""
    q=poly([(XF+CADRE,20),(XF+CADRE,54.6),(XF-1,55.2),(-16.6,55.2),(-21.2,50.6),(-21.2,46),(-43,46),(-43,28.4),(-51.6,28.4),(-51.6,19.2),(-50.2,17),(-50.2,FY),(-28,FY),(-20,20)]); return coins(q-pied(.15),1.5,False)
def dedans():
    """inside of the housing, under the metal plate everywhere"""
    q=poly([(XF-7.4,24),(XF-7.4,46.35),(-8.5,46.35),(-9.5,45.9),(-12.5,45.9),(-19.5,42.3),(-19.5,33),(-41.4,33),(-41.4,19.1),(-48.5,19.1),(-48.5,8.2),(-28,8.2),(-20,20)],[0,0,0,0,0,0,0,0,0,2,0,0,0]); return (q&rond(2*(GROW-.6)))-pied(1.5)
def logement():
    p=Piece('SB-13','Printed SLS PA12, one piece, open toward the metal plate that closes it · carries the 12 V inlet XT60, the connector GX12-4 of the Polar Base Light and its 3 A fuse')
    a=math.radians(GA); ca,sa=math.cos(a),math.sin(a); H=BAS-ROOF
    ax=lambda s,x=GX:(-x,GY+s*ca,GZ+s*sa); DEV=lambda s:PL(ax(s),(0,ca,sa),(1,0,0))        # planes across the axis of the GX12, s from the outside face of its wall
    p.pad('block',XY(ROOF),M(dehors()),H,why='Lies under the plate of the flange, against its flat side')
    p.pad('thicker under the nut',XY(BAS+.25),M(poly([(-43,33),(-21.2,33),(-21.2,44),(-43,44)])),1.25,down=True,why='1.25 stays under the slot of the nut. Still 0.05 above the foot face')
    p.cut('inside',XY(ROOF),M(dedans()),SOL-ROOF,up=True,why='Open on the side of the metal: everything is soldered on the bench, then dropped in')
    p.cut('outside face of the connector wall',DEV(0),rect(24.8,40,(1.1,0)),12,up=True,why='10 deg toward the foot: no rain in the socket, and the cable goes away from the knobs of the saddle')
    p.cut('slot of the nut',DEV(-4),rect(17.7,24,(0,-7.55+12)),3.6,why='Wall of 4. The nut (15 across flats at most, 2.5 thick, with its lock washer) drops in from the metal side and lies on the flat bottom: it cannot turn, the socket is turned from outside')
    p.cut('inside face of the connector wall',DEV(-7),rect(17.7,24,(0,-6.6+12)),5.5,why='Behind the nut: room for the wires')
    p.cut('hole of the connector',DEV(0),rond(12.3),11,why='Thread M12x0.75 of the socket')
    # XT60
    p.pad('support under the XT60',XY(SOL+.5),M(poly([(XF-11.3,YC-7.6),(XF-2,YC-7.6),(XF-2,YC+7.6),(XF-11.3,YC+7.6)])),SOL+.5-15.45,down=True,why='The inlet lies on it over 11 mm: a hand on the plug does not bend its ears')
    p.cut('slot for the ears of the XT60',XY(ROOF),M(rect(4.5,27.5,(XF-5.2,YC))),17.45-ROOF,up=True,why='The front wall holds the ears when the plug is pulled')
    p.cut('window for the inlet and its plug',PL((-XF-CADRE,YC,ROOF),(-1,0,0),(0,1,0)),rect(17.6,13.6,(0,-4.8),1.5),CADRE+3.4,why='Round corners: the wall takes the pull of the plug. It looks to the low side of an equatorial mount, the water leaves round the plug')
    p.pad('two stops behind the ears',XY(SOL+.5),M([rect(4,5.4,(XF-9.3,YC-10.95)),rect(4,5.6,(XF-9.3,YC+11.1))]),SOL+.5-ROOF,down=True,why='They take the push of the plug. The connector drops in from the metal side')
    # wires
    p.pad('tongue in the groove',XY(SOL),M(((decale(uni(RAINURE,rond(PUITS)),-.25)&poly([(-40,-10),(40,-10),(40,28),(-40,28)])))),BAS-SOL,why='Closes the groove and the well: 5.4 x 7.2 stay free for the wires. It also locks the housing against the pull of the plugs')
    p.cut('passage of the wires',XY(12),M(poly([(-16.45,24.4),(-8.4,24.4),(-8.05,26.6),(-19.05,26.6)])),SOL-12,up=True,why='Through the wall against the foot, as wide as the groove: the four wires go from the housing to the well')
    p.cut('hole for the silicone',XY(BAS),rond(5),BAS-SOL,why='The nozzle of the silicone enters here, once the wires are in place: the only seal of the well')
    # fuse
    p.pad('higher floor',XY(SOL+.5),M(poly([(-49.5,7),(-32,7),(-29,17.8),(-49.5,17.8)])),SOL+.5-17.3,down=True); p.cut('room for the altitude bar',XY(BAS),M(poly([(-60,0),(-43,0),(-43,15.8),(-60,15.8)])),BAS-19.5,why='The bar of the Polar Base Light and its washer stand up to 1.3 above its tilt plate there')
    p.pad('three supports of the fuse holder',XY(SOL-.4),M([rect(1.8,7.6,(x,11.9)) for x in(FX-7.4,FX,FX+7.2)]),SOL-.4-FZ-3.4,down=True,why='The holder lies on them')
    p.pad('block between the legs of the holder',XY(SOL+.5),M(poly([(-43.2,15.8),(-37.6,15.8),(-37.6,20),(-40,22),(-43.2,22)],[0,0,1,1,0])),SOL+.5-8.4,down=True,why='It takes the push on the fuse, and joins the column of the screw. The wire of the outer leg passes over it')
    p.pad('stop at the end of the holder',XY(SOL+.5),M(rect(6.2,2.6,(FX+9.1,17.1))-pied(1)),SOL+.5-ROOF,down=True,why='Joined to the wall. The wire of the inner leg passes between the two stops')
    p.cut('window for the fuse',XZ(-FY),M(rect(11.6,4.8,(FX,FZ),1)),8.2-FY,why='MINI fuse, 3 A: 4 of it stand out, enough for pliers')
    # screws
    p.trous('two M3x10 screws, from the foot side',XY(BAS),ici(VIS),d=3.4,lamage=6.4,prof_lamage=BAS-ROOF-6,why='Head 6 under the plate: 4 of thread, the tip stops flush')
    p.cut('drains',XY(BAS),M([rond(3,(XF-14.5,YC)),rond(3,(-28,22)),rond(3,(GX,28.0)),rond(3,(FX+3.7,11.5))]),5,why='At the low points, away from the solder joints')
    if os.environ.get('NO_TEXT'): return livre(p,'SB-13')
    p.texte('voltage',PL((-XF-CADRE,YC,BAS),(-1,0,0),(0,1,0)),[('12 V  11-15 V',3,(0,1.6))],.4,why='Under the inlet')
    p.texte('fuse of the base',PL((-FX,FY,18.4),(0,-1,0),(-1,0,0)),[('BASE 3 A',2.8,(0,1))],.4,why='Under the fuse'); livre(p,'SB-13')
def bought():
    """what is bought for the housing, simplified shapes in the axes of the mount, ready for add(*q) of sealed_body.achetes(). Sizes of the GX12 read in two drawings of makers, holder in its data sheet (list of the Power kit). The XT60 and its plug come from the Power kit"""
    cy=lambda r,a,b:Part.makeCylinder(r,b-a,V(0,0,a)); a=math.radians(GA); P=App.Placement(); ax=App.Placement(V(GX,GY,-8.5-GZ),App.Rotation(V(0,0,1),V(0,math.cos(a),-math.sin(a)))); L=[]
    def add(n,s,note,col,pl=None,p=None): L.append((n,s,note,col,[('foot',q) for q in(pl or [p or P])]))
    fil=[Part.makeCylinder(.6,17.1,V(x,y,-14.1)) for x in(-1.6,1.6) for y in(-1.6,1.6)]; hexa=Part.Face(Part.makePolygon([V(15/math.sqrt(3)*math.cos(math.radians(60*i)),15/math.sqrt(3)*math.sin(math.radians(60*i)),-7.2) for i in range(7)])).extrude(V(0,0,2.5)).cut(cy(6,-9,0))
    sock=cy(6.5,1.5,6.5).fuse([cy(7.5,0,1.5),cy(6,-9.1,0)]).cut(cy(4.65,-4,7)).fuse(cy(4.6,-9.1,-6)).removeSplitter()
    add('SB GX12-4 socket',Part.makeCompound([sock,hexa,cy(7.4,-4.7,-4).cut(cy(6.1,-9,0))]+fil),'Male pins, on the housing SB-13, with its nut and lock washer. 1 = +12 V after the 3 A fuse, 2 = ground, 3 = TXD, 4 = RXD',(.7,.71,.73),p=ax)
    add('SB GX12-4 plug',cy(7.75,2,8.5).fuse([cy(5.75,8.5,26),cy(5.9,26,32.5)]).cut(cy(6.5,0,7)).removeSplitter(),'On the cable of the Polar Base Light, 5 thick at most. Screw ring: it cannot fall out',(.7,.71,.73),p=ax)
    z=-8.5-FZ; add('SB Fuse holder MINI',Part.makeBox(16,7.37,6.73,V(FX-8,8.3,z-3.365)).fuse([Part.makeBox(1,2.79,.6,V(FX+x-.5,15.67,z+y-.3)) for x in(-4.95,4.95) for y in(-1.7,1.7)]).removeSplitter(),'Keystone 3568, as on the fuse board. In the housing SB-13',(.16,.16,.17))
    add('SB Fuse MINI 3 A',Part.makeBox(10.9,8.8,3.8,V(FX-5.45,-.5,z-1.9)),'Only for the Polar Base Light. It comes out toward -Y, nothing to open',(.59,.24,.67))
    add('SB Screw M3x10 button head',cy(1.5,0,10).fuse(cy(2.85,-1.65,0)).removeSplitter(),'2 pieces: housing SB-13 under the flange SB-11, 4 of thread',(.7,.71,.73),pl=[App.Placement(V(x,y,-19.5),App.Rotation()) for x,y in VIS]); return L
lance([bride,logement])
