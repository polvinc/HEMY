"""Sealed body, third issue: a ring of four plates and two identical doors, in place of the six plates and the ten corner cubes of the mount v2.0.
PIECE=... fc.sh sealed_body.py. Study: drawn and checked in 3D, never built, never tested.
Axes: SB-01 to SB-05 are drawn in the axes of the mount (RA = Z, foot at -Z; DEC = X at z = 70, saddle at -X; home position), SB-05 as the door of the +Y side.
SB-09: Z = outward, 0 on the top plate. PLACE puts the parts on the mount.
SB-17, printed cradle of the fuse board F1 / F2: in the axes of the mount too.
The other parts have their own scripts: sealed_body_saddle.py (SB-10, SB-12, SB-18) and sealed_body_flange.py (SB-11, SB-13 to SB-16). They are the saddle SD-01 rev C and the flange PW-01 rev F of the kits, with a collar for the V-ring. The first shapes, made from A09 and A11, are gone.
The Power kit and the Saddle kit are part of the sealed body: kits() lists what stays as it is in the kits, and where.
SB-06 (electronics panel), SB-07 (seal carrier) and SB-08 (shaft plug) of the first issue are gone."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
_done=os.environ.get('KIT_DONE'); os.environ['KIT_DONE']='1'
from kit_weather import *
if _done is None: del os.environ['KIT_DONE']
X0,X1=-54.0,76.0; YR,YD=52.0,56.0; H=129.0; T=10.0; TR=12.0; R=5.0      # outside of the body in X; half width of the ring, of the doors; height; thickness of the ring plates, of the rear plate; metal left behind the rebates, 5 at both ends
XA,XB=X0+R,X1-R                                                         # ends of the RA plate and of the top plate: -49 and 71. The front joint is at 49 from the RA axis, outside the track of the V-ring (48.5). At 5 from the outside the corner of each joint is also outside the groove of the doors
DEC=70.0                                                                # height of the DEC axis
E=3.4                                                                   # axis of the door screws, from the edge
CH=0.8                                                                  # chamfer of the four long edges of the body
G0,G1,GD,GR=5.8,8.5,1.5,5.0                                             # groove of the doors: from 5.8 to 8.5 from the edge, depth, radius of its centre line. O-ring section 2.0: squeeze 25 %, filled at 78 %
RING_Y=(-44,0,44); RING_LOW=(-44,-25,25,44); RING_Z=6.0                    # ring screws; RING_Z = their axis from the two outside faces of the body: 2.0 of metal beside the recesses of the heads, 1.2 left beside the chamfer CH; at the front of the RA plate the seat of the reducer leaves no room in the middle
DZ=(22.5,50.5,78.5,106.5); DX=(-29,-2.5,24.5,51)                        # door screws
F=3.0; XF=X1-F                                                          # floor of the pocket of the rear plate, 73
CW=[(s*36,z) for s in(1,-1) for z in(47.5,92.5)]                        # counterweight interface, 72 x 45 round the DEC axis: on both sides of the board
BX,BY,BZ=-43.5,23.0,101.73                                              # place of the main board PCB01: y = by + BY, z = BZ - bx, x = bz + BX (bx, by, bz: axes of the mount v2.0)
XP=111+BX                                                               # back face of the board, on its three posts: 67.5
POSTS=[(BY,BZ+3.5),(BY-46,BZ+3.5),(BY-21.5,BZ-22.5)]
USB,SW,SMA=(-20,25),(26,26),(-34,108)                         # rear plate (y, z): USB-C under the socket of the board, power switch, Wi-Fi. No 12 V here: it comes in by the XT60 of the flange SB-11, behind its fuse
VENT=(56,20); DRAIN=[(60.5,37),(60.5,-37)]                              # in the RA plate (x, y): the one face that never looks at the sky
CRADLE=[(-10,-44.5),(44,-46.5)]; FB=(-4.0,-49.5,98.0)                     # two screws of the cradle of the fuse board, in the top plate; corner of the board (x, y) and underside of the cradle
GPS=(36.0,-22.5); GPS_S,GPS_D=46.0,17.6; GPS_DZ=2.0; WT=4.0             # window: centre, side, place of its screws, WT its thickness; how much higher the antenna stands than in the mount v2.0
_h=math.sqrt(48**2-35**2); HANDLES=[(-4-_h,-35),(-4+_h,35)]             # 96 between holes, in the diagonal: it passes 7 from the centre of mass
SHELF_DEC,SHELF_RA=8.5,9.5                                              # width of the V-ring once fitted (9.0 +/-1.2 allowed). Wider on RA: less friction
M3=[(37,0),(32.043,18.5),(18.5,32.043),(0,37),(-18.5,32.043),(-32.043,18.5),(-32.043,-18.5),(-18.5,-32.043),(18.5,-32.043),(32.043,-18.5)]       # ten screws of a reducer, on Ø74
M3D=[(0,107),(18.5,102.043),(32.043,88.5),(32.043,51.5),(18.5,37.957),(-18.5,37.957),(-32.043,51.5),(-37,70),(-32.043,88.5),(-18.5,102.043)]
ALU='6061-T6, 3-axis milling'
_ra=App.Placement(V(),App.Rotation(V(1,0,0),180)); _door2=App.Placement(V(X0+X1,0,0),App.Rotation(V(0,0,1),180))
_sad=App.Placement(App.Matrix(0,0,-1,-62.5, 0,1,0,0, 1,0,0,70)); _foot=App.Placement(V(0,0,-8.5),App.Rotation(V(0,1,0),180))       # from the axes of the saddle and of the flange to those of the mount
PLACE={'SB-05':[('+Y','body',App.Placement()),('-Y','body',_door2)],'SB-09':[('','body',App.Placement(V(GPS[0],GPS[1],H),App.Rotation()))],
       **{c:[('','saddle',_sad)] for c in('SB-10','SB-18')},**{c:[('','foot',_foot)] for c in('SB-11','SB-13','SB-14','SB-15','SB-16')}}      # SB-12 is not on the mount: it replaces SB-18 on a saddle without drawer

def livre(p,c):
    """save the part, then its STEP file"""
    p.doc.License='GPL-3.0'; p.doc.LicenseURL='https://www.gnu.org/licenses/gpl-3.0.html'; p.doc.Comment='HEMY upgrade: study, drawn and checked in 3D, never built or tested'; p.doc.CreatedBy=''; p.doc.LastModifiedBy=''
    s=p.body.Shape; n=len(s.Solids); p.bad+=[f'{n} solids'] if n!=1 else []; p.bad+=[] if s.isValid() else ['not valid']; p.fin(); step(p.doc,p.body.Shape.copy(),c); b=s.optimalBoundingBox(False,False)
    print(f'    {b.XLength:.2f} x {b.YLength:.2f} x {b.ZLength:.2f} | {s.Volume/1000:.2f} cm3, {s.Volume/1000*{"SB-09":1.20,"SB-17":1.07}.get(c,2.70):.0f} g',flush=True)
def step(doc,s,c):
    nom=codes.simple(codes.label(c)); f=STEPS+codes.publie(c); os.makedirs(os.path.dirname(f),exist_ok=True)
    o=doc.addObject('Part::Feature','x'); o.Label=nom; o.Shape=s.Solids[0] if len(s.Solids)==1 else s; import Import; Import.export([o],f); doc.removeObject(o.Name); entete(f,nom)
def rainure(x0,x1,z0,z1,g0,g1,r): return bte(x0+g0,x1-g0,z0+g0,z1-g0,round(r+(g1-g0)/2,4))-bte(x0+g1,x1-g1,z0+g1,z1-g1,round(r-(g1-g0)/2,4))
def portes(p,pts):
    """blind threads for the door screws, on the two edges of a ring plate"""
    for n,d,up in(('-Y',YR,False),('+Y',-YR,True)): p.trous(f'door screws, side {n}',XZ(d),pts,filet='M3',h=9,filet_h=7,up=up,why='Blind, 2 of run-out for the tap. Screw M3x10: 6 of thread')
def bouts(p,z):
    """blind threads for the ring screws, in the two ends of the RA plate and of the top plate; small chamfer where these ends meet the inside corner of a rebate"""
    W='Blind, 2 of run-out for the tap. One screw for the whole ring, M4x12: 9.4 of thread. 6 from the outside face, 4 from the inside one'
    p.trous('ring screws, side of the DEC plate',YZ(XA),[(y,z) for y in(RING_LOW if z<DEC else RING_Y)],filet='M4',h=12,filet_h=10,up=True,why=W+('. None in the middle: the seat of the reducer is 8.7 from this end' if z<DEC else ''))
    p.trous('ring screws, side of the rear plate',YZ(XB),[(y,z) for y in RING_Y],filet='M4',h=12,filet_h=10,why=W)
def rebords(p,zi): p.chanfrein('two inside edges of the ends',droites('y',(XA,zi),(XB,zi)),.3,2,why='The tool leaves a small radius in the corner of the rebates: without this the plate would not touch its seat. Filled with sealant')

# ---- the ring
def plaque_ra():
    p=Piece('SB-01',ALU); t=p.cote('thickness',T,'The width 104 is common to the four plates of the ring: +-0.05')
    p.pad('plate',XY(),bte(XA,XB,-YR,YR),t,why='Same outline as the top plate SB-03. Its two ends enter the rebates of SB-02 and SB-04')
    rebords(p,T); p.cut('bore of the reducer',XY(),rond(65),why='As the main frame A01'); p.cut('seat of the reducer',XY(t),rond(80.5),T-4,why='As A01: seat at z = 4')
    p.trous('screws of the reducer',XY(t),[q for i,q in enumerate(M3) if i not in(0,1,2)],d=3,why='As A01. All of them inside the V-ring')
    p.trous('three long screws of the reducer and of the brake',XY(4),[M3[i] for i in(0,1,2)],filet='M3',why='M3x35 cut to 32, put in from inside: washer and head inside, tip in this thread, 3.5 held. No nut. The tip stops 0.5 under the outside face: sealant on it')
    bouts(p,RING_Z); portes(p,[(x,E) for x in DX])
    f=p.trous('M12 x 1.5 - vent',XY(t),[VENT],d=10.5,why='Through, tapped in the plate: no nut. Under the box, never toward the sky. Not needed if the two drains stay open'); f.ThreadType='ISOMetricFineProfile'; f.Threaded=True; f.ThreadSize='M12x1.5'; p.doc.recompute(); print('    vent',f.ThreadSize,f.Diameter.Value,f.State)
    p.trous('two drains',XY(t),DRAIN,filet='M6',why='Through, at the low corners of the box. Open with a short tube and a mesh, or closed by a screw M6 with a sealing washer')
    p.chanfrein('entry of the seat',entre(plan('z',t),cyl(40.25)),.5,1); livre(p,'SB-01')
def plaque_dec():
    p=Piece('SB-02',ALU); t=p.cote('thickness',T,'As the RA plate'); xi=X0+T
    p.pad('plate',YZ(X0),bte(-YR,YR,0,H),t,why='Same outline as the rear plate SB-04')
    p.cut('two rebates',YZ(xi),[bte(-YR,YR,0,T),bte(-YR,YR,H-T,H)],T-R,why='They locate the RA plate and the top plate, square them and carry the load: the screws only hold. 10 + 5 of land')
    p.chanfrein('two long outside edges',droites('y',(X0,0),(X0,H)),CH,2,why='No sharp edge in the hand. Flat faces for the jaws of the caliper on the diagonals')
    p.cut('bore of the reducer',YZ(xi),rond(65,(0,DEC)),why='As the main frame A02'); p.cut('seat of the reducer',YZ(xi),rond(80.5,(0,DEC)),T-4,why='As A02: seat at x = -50')
    p.trous('screws of the reducer',YZ(xi),M3D[1:],d=3,why='As A02. All of them inside the V-ring'); p.trous('long screw of the reducer',YZ(X0+4),M3D[:1],filet='M3',why='M3x35 cut to 32, put in from inside, as in the RA plate')
    p.trous('ring screws',YZ(X0),[(y,RING_Z) for y in RING_LOW]+[(y,H-RING_Z) for y in RING_Y],d=4.3,h=t,lamage=8,prof_lamage=2.4,up=True,why='M4x12 button head, flush: the knobs of the saddle pass 3.5 in front. 2.6 of metal under the head')
    portes(p,[(X0+E,z) for z in DZ]); p.chanfrein('entry of the seat',entre(plan('x',xi),cyl(40.25,ax='x')),.5,1); livre(p,'SB-02')
def arriere():
    p=Piece('SB-04',ALU); t=p.cote('thickness',TR,'2 more than the other plates: a blind M6 needs it, and the floor behind the board is then where the panel of the first issue was'); xi=X1-TR
    p.pad('plate',YZ(xi),bte(-YR,YR,0,H),t,why='Same outline as the DEC plate SB-02')
    p.cut('two rebates',YZ(xi),[bte(-YR,YR,0,T),bte(-YR,YR,H-T,H)],TR-R,up=True,why='As the DEC plate, 7 deep: the same 5 of metal stays, the two ends of the RA plate and of the top plate are alike')
    p.chanfrein('two long outside edges',droites('y',(X1,0),(X1,H)),CH,2,why='As the DEC plate')
    p.cut('pocket of the electronics',YZ(xi),poly([(-40,13.5),(40,13.5),(40,37),(28.5,47),(28.5,93),(40,103),(40,116),(-40,116),(-40,103),(-28.5,93),(-28.5,47),(-40,37)],8),TR-F,up=True,why='3 of metal stays, for the nuts of the connectors. The two sides keep the full thickness: they carry the counterweight straight into the edges of the ring')
    p.pad('three posts of the board PCB01',YZ(XP),[rond(6.4,q) for q in POSTS],XF-XP,why='In place of the three spacers C13. 5.5 behind the board: 1.4 clear of its tallest part on the solder side')
    p.trous('screws of the board',YZ(XP),POSTS,filet='M3',h=6.5,filet_h=4.5,up=True,why='Blind, 2 of run-out. Screw M3x5: 3.4 of thread')
    p.trous('ring screws',YZ(X1),[(y,z) for z in(RING_Z,H-RING_Z) for y in RING_Y],d=4.3,h=t,lamage=8,prof_lamage=2.4,why='M4x12 button head, flush')
    portes(p,[(X1-E,z) for z in DZ])
    for n,c,d in(('USB-C',USB,16),('power switch, sealed push button 16',SW,16.2)): p.trous(n,YZ(X1),[c],d=d,h=t,why='To be set on the real connector before the order')
    p.trous('Wi-Fi antenna SMA',YZ(X1),[SMA],d=6.5,h=t,fraise=9.1,why='O-ring 6 x 1 in the cone of 90 deg, under a flat washer and the nut')
    p.trous('counterweight interface',YZ(X1),CW,filet='M6',h=9,filet_h=7,why='Blind, 72 x 45 round the DEC axis, in the full thickness: 1.5 of metal stays under the point of the drill, 2 of run-out for the tap'); livre(p,'SB-04')
def dessus():
    p=Piece('SB-03',ALU); t=p.cote('thickness',T,'As the RA plate'); z=H-T; x,y=GPS; g=GPS_S/2; r=lambda s,o:(HANDLES[0][0]+s*(HANDLES[1][0]-HANDLES[0][0])/96-o*(HANDLES[1][1]-HANDLES[0][1])/96,HANDLES[0][1]+s*(HANDLES[1][1]-HANDLES[0][1])/96+o*(HANDLES[1][0]-HANDLES[0][0])/96)      # point at s along the line of the handle, o beside it
    p.pad('plate',XY(z),bte(XA,XB,-YR,YR),t,why='Same outline as the RA plate SB-01'); rebords(p,z)
    cote=lambda o,ax,v:next(q for q in[r(s/1000,o) for s in range(0,96001,5)] if q[ax]>=v)      # where the side of the rib meets a line
    A=[(-33,39),(-33,cote(2.5,0,-33)[1]),r(76,2.5),(r(76,2.5)[0],39)]; B=[(-20,-39),(x-g-2,-39),(x-g-2,y+g+2),(53,y+g+2),(53,25),(cote(-2.5,1,25)[0],25),(-20,cote(-2.5,0,-20)[1])]
    p.cut('two pockets',XY(z),[poly(A,8),poly(B,8)],4,up=True,why='4 deep and not 7: read at JLCCNC in December 2026, 27.68 EUR instead of 41.06, for 40 g more. 6 of metal stays. Full thickness round the window and under the feet of the handle, with a rib of 5 from one foot to the other, and 2 beside the seat of the GPS bracket')
    bouts(p,H-RING_Z); portes(p,[(q,H-E) for q in DX])
    p.trous('handle, 96 between holes',XY(z),HANDLES,d=4.5,h=t,lamage=11,prof_lamage=4,up=True,why='M4x12 from inside with a sealing washer under the head: 5 of thread in the handle')
    p.cut('groove for an O-ring 38 x 2',XY(H),rond(42.7,GPS)-rond(37.3,GPS),1.5,why='Squeeze 25 %. The window stays a plain flat plate')
    p.cut('opening of the GPS antenna',XY(H),bte(x-13.5,x+13.5,y-13.5,y+13.5,3),why='The patch C17, 25.5 x 25, stands 1.6 under the outside')
    p.trous('GPS window',XY(H),[(x+i*GPS_D,y+j*GPS_D) for i in(1,-1) for j in(1,-1)],filet='M3',h=7.5,filet_h=5.5,why='Blind, 2 of run-out. Screw M3x8 with a washer of 0.5: 3.5 of thread')
    p.cut('seat of the GPS bracket B03',XY(z),bte(x-23,x+23,y-6.5,y+6.5,3),GPS_DZ,up=True,why='It lifts the antenna by 2')
    p.trous('GPS bracket B03',XY(z+GPS_DZ),[(x+17.6,y-.2),(x-17.9,y-.2)],filet='M3',h=4.4,filet_h=3.2,up=True,why='Blind, from inside: M3x10 with a washer through the printed bracket B03. Only 1.2 of run-out: the groove of the window is above')
    p.trous('cradle of the fuse board',XY(z),CRADLE,filet='M3',h=7,filet_h=5,up=True,why='Blind, from inside: two M3x10 with a washer hold the printed cradle SB-17 above the RA motor, fuses F1 and F2 toward the door -Y')
    livre(p,'SB-03')
# ---- what opens
def porte():
    p=Piece('SB-05',ALU+' · make two, the same file twice'); t=p.cote('thickness',YD-YR,'Thickness'); c=CH
    p.pad('plate',XZ(-YR),poly([(X0+c,0),(X1-c,0),(X1,c),(X1,H-c),(X1-c,H),(X0+c,H),(X0,H-c),(X0,c)]),t,down=True,why='The other door is the same one turned by half a turn. Corners cut like the long edges of SB-02 and SB-04')
    p.cut('groove for an O-ring 140 x 2',XZ(-YR),rainure(X0,X1,0,H,G0,G1,GR),GD,why='Static face seal: squeeze 25 %. Metal on metal outside the groove. It crosses the four joints of the ring')
    p.cut('pocket',XZ(-YR),bte(X0+12,X1-12,12,H-12,6),GD,why='Same depth, same side as the groove: 2.5 of metal stays')
    p.trous('door screws',XZ(-YR),[(x,z) for x in(X0+E,X1-E) for z in DZ]+[(x,z) for x in DX for z in(E,H-E)],d=3.2,h=t,why='Sixteen M3x10 button heads, outside the groove'); livre(p,'SB-05')
def fenetre():
    p=Piece('SB-09','Polycarbonate with UV protection, or black POM: sheet of 4, cut and drilled'); t=p.cote('thickness',WT,'4 and not 3: the O-ring pushes the middle of the sides up, 4 bends about half as much'); g=GPS_S/2
    p.pad('plate',XY(),bte(-g,g,-g,g,6),t,why='Plain flat plate: the groove of the O-ring is in the top plate SB-03'); p.trous('four screws M3x8',XY(t),[(i*GPS_D,j*GPS_D) for i in(1,-1) for j in(1,-1)],d=3.4,h=t); livre(p,'SB-09')
# ---- printed cradle of the fuse board
def berceau():
    """above the RA motor, under the top plate, fuses toward the door -Y. The tray is the one of PW-07: same two square nuts"""
    p=Piece('SB-17','Printed ASA, never PETG (it gets hot) · flat side down, no support but under the two ears · 4 perimeters'); U,Q,Z=FB; zb=Z+3.2; bx=lambda x0,x1,y0,y1:bte(x0,x1,y0,y1); h=zb-Z; W=(U-1.6,U+43.6,Q-1.6,Q+40.6)
    p.pad('floor',XY(Z),bx(*W),.8,why='Insulates the solder side of the board from the RA motor, 6 below')
    p.pad('rim that carries the board',XY(Z),bx(*W)-bx(U+1.2,U+40.8,Q+1.2,Q+39.2),h,why='Leaves 2.4 for the solder tails: cut them to 2.1 at most')
    p.pad('two screw posts',XY(Z),[bx(U+a-3.9,U+a+3.9,Q+b-3.9,Q+b+3.9) for a,b in POSTS_FB],h,why='As PW-07')
    p.pad('low walls',XY(Z),bx(*W)-bx(U-.2,U+42.2,Q-3,Q+39.2),h+1.6,why='Flush with the board: the wires leave over the wall on the -X side')
    p.pad('front wall',XY(Z),bx(U-1.6,U+43,Q-1.6,Q-.2),h+1.6,why='The whole front edge of the board pushes on it when a fuse is pulled. It stops 1 under the fuses')
    p.pad('heel of the three lips',XY(Z),[bx(U+a,U+b,Q-1.6,Q-.2) for a,b in LIPS],h+2.65); p.pad('three lips',XY(zb+1.85),[bx(U+a,U+b,Q-1.6,Q+1) for a,b in LIPS],.8,why='Between the fuses. The board goes in under the lips, then two screws hold it at the other end')
    p.pad('right wall',XY(Z),bx(U+42.2,U+44.4,Q-1.6,-38),H-T-Z,why='Carries the right ear'); p.pad('left pillar',XY(Z),bx(-17,-4.6,Q-1.6,-46.6),H-T-Z,why='Carries the left ear, clear of the six wires')
    g=poly([(-51,H-T-15),(-44.2,H-T-15),(-44.2,H-T-11.5),(-38.5,H-T-4),(-38.5,H-T-1),(-51,H-T-1)],[0,0,6,0,0,0]); w_='The pillar is hollowed for the screwdriver. Radius of 6 under the ear, above the wires: a sharp corner there opens the layers when a fuse is pulled'
    p.pad('two ribs of the left pillar',XY(Z),[bx(-17,-13.4,-47,-44.2),bx(-6.6,-4.6,-47,-44.2)],H-T-Z,why='Before the first wire')
    p.pad('gusset of the outer rib',YZ(-17),g,3.6,why=w_); p.pad('gusset of the inner rib',YZ(-6.6),g,2,why=w_)
    p.pad('two ears',XY(H-T),[bx(-17,-4.6,Q-1.6,-38.5),bx(U+42.2,49,Q-1.6,-40.5)],5,down=True,why='Against the inside face of the top plate. Screw M3x10 and washer: 4.5 of thread')
    g=poly([(U+43,H-T-15),(U+44.4,H-T-15),(49,H-T-5),(49,H-T-4),(U+43,H-T-4)],[0,4,0,0,0])
    p.pad('front rib under the right ear',XZ(-Q+1.6),g,1.2,down=True,why='The wall is only 2.2 thick'); p.pad('back rib under the right ear',XZ(40.5),g,2.6,why='Behind the head of the screw')
    p.pad('front profile',XZ(-Q+1.6),poly([(U+a,Z+b) for a,b in((-1,4),(43,4),(43,12.5),(38.6,5.65),(35.6,4.8),(28.8,4.8),(25.8,5.65),(20.4,5.65),(17.4,4.8),(10.6,4.8),(7.6,5.65),(-1,13))],[0,0,0,3,3,3,3,3,3,3,3,0]),1.4,down=True,why='Ties the front wall and the lips to the pillar and to the right wall, without a notch beside the lips')
    p.pad('two webs beside the fuses',XZ(-Q+1.6),[poly([(U-1,Z+5.05),(U+7.5,Z+5.05),(U+7.5,Z+5.6),(U-1,Z+13)]),poly([(U+43,Z+5.05),(U+38.7,Z+5.05),(U+38.7,Z+5.6),(U+43,Z+12.4)])],2.6,down=True,why='Above the board only')
    p.pad('third support',XY(Z),poly([(U-1.6,Q+31),(U-.2,Q+31),(U-.2,Q+39.2),(U+3,Q+39.2),(U+3,Q+40.6),(U-1.6,Q+40.6)]),H-T+4-.1-Z,why='Stops 0.1 under the floor of the pocket of the top plate: it takes the push when a fuse goes in')
    p.cut('room for the head and the screwdriver',XY(H-T-5),rond(6.8,CRADLE[0]),H-T-5-Z,why='The screw goes in straight from below: the pillar is hollowed 1.3 there'); p.cut('two screws M3x10',XY(H-T),rep(rond(3.4),CRADLE),5)
    p.cut('four drains',XY(Z),rep(rond(4),[(4,-46.2),(33.5,-46.2),(13,-12.6),(27,-12.6)]),.8,up=True,why='One near each corner of the floor, 2.8 or more from the solder joints. Without them up to 3.4 mL would stand under the 12 V')
    p.cut('seats of the M3 square nuts',XY(Z),rep(rect(5.7,5.7),[(U+a,Q+b) for a,b in POSTS_FB]),2.4,up=True,why='DIN 562 nuts, fitted from below; the web stays between the nut and the board'); p.cut('two M3x4 screws of the board',XY(zb),rep(rond(3.4),[(U+a,Q+b) for a,b in POSTS_FB]),h)
    p.texte('names of the fuses',PL((0,Q-1.6,Z),(0,-1,0),(1,0,0)),[('F1 10 A',2.2,(U+14,.5)),('F2 5 A',2.2,(U+32,.5))],.3,why='Seen by the door -Y. F1 = saddle, F2 = mount'); livre(p,'SB-17')
POSTS_FB=[(4.2,34.4),(38,33.4)]; LIPS=[(1.5,7.6),(20.4,25.8),(38.6,42.2)]                                   # in the plane of the board, from its corner FB
# ---- bought parts: simple shapes for the assembly, not drawings of the makers
def achetes():
    """(name, shape in its own axes, note, colour, [(moves with, place on the mount)]). Screws: 0 under the head, head toward +Z"""
    P=App.Placement; RR=App.Rotation; Z=V(0,0,1); cy=lambda r,h,z=0:Part.makeCylinder(r,h,V(0,0,z)); an=lambda r0,r1,h,z=0:cy(r1,h,z).cut(cy(r0,h,z))
    tour=lambda pts:Part.Face(Part.makePolygon([V(r,0,z) for r,z in pts+pts[:1]])).revolve(V(),Z,360)
    hexa=lambda s,h,z=0:Part.Face(Part.makePolygon([V(s/math.sqrt(3)*math.cos(math.radians(60*i+30)),s/math.sqrt(3)*math.sin(math.radians(60*i+30)),z) for i in range(7)])).extrude(V(0,0,h))
    ax=lambda b,p,d:(b,P(V(*p),RR(Z,V(*d)))); vis=lambda d,l,dk,k:cy(d/2,l,-l).fuse(cy(dk/2,k)).removeSplitter()
    noir=(.12,.12,.13); inox=(.75,.76,.78); O=[]; add=lambda *a:O.append(a); X=(1,0,0); cadre_=lambda f,h:f.face().extrude(V(0,0,h)); dec=App.Placement(App.Matrix(0,0,-1,-54, 0,1,0,0, 1,0,0,70)); zh=H-T+4
    add('SB Screw M4x12',vis(4,12,7.6,2.2),'A2-70, button head. 15 pieces: 13 for the ring, 2 for the handle',inox,[ax('body',(X0+2.4,y,RING_Z),(-1,0,0)) for y in RING_LOW]+[ax('body',(X0+2.4,y,H-RING_Z),(-1,0,0)) for y in RING_Y]+[ax('body',(X1-2.4,y,z),X) for y in RING_Y for z in(RING_Z,H-RING_Z)]+[ax('body',(x,y,zh-1),(0,0,-1)) for x,y in HANDLES])
    add('SB Screw M3x10',vis(3,10,5.7,1.65),'A2-70, button head. 36 pieces: 16 for each door, 2 for the GPS bracket B03, 2 for the cradle SB-17',inox,[ax('body',(x,s*YD,z),(0,s,0)) for s in(1,-1) for x,z in [(x,z) for x in(X0+E,X1-E) for z in DZ]+[(x,z) for x in DX for z in(E,H-E)]]+[ax('body',(GPS[0]+a,GPS[1]-.2,112.4+GPS_DZ-.5),(0,0,-1)) for a in(17.6,-17.9)]+[ax('body',(x,y,H-T-5.5),(0,0,-1)) for x,y in CRADLE])
    add('SB Screw M3x8',vis(3,8,5.7,1.65),'A2, button head. GPS window',inox,[ax('body',(GPS[0]+i*GPS_D,GPS[1]+j*GPS_D,H+WT+.5),(0,0,1)) for i in(1,-1) for j in(1,-1)])
    add('SB Washer M3',an(1.6,3,.5),'A2, 3.2 x 6 x 0.5, as S02. Under the screws of the GPS window: they press on plastic',inox,[ax('body',(GPS[0]+i*GPS_D,GPS[1]+j*GPS_D,H+WT),(0,0,1)) for i in(1,-1) for j in(1,-1)])
    add('SB Screw M3x35 cut to 32',vis(3,32,5.7,1.65),'S15 of the mount v2.0, cut by 3 (31.5 to 32.5 long), button head. Four pieces, put in from INSIDE on the washers S02: the slot of each motor support, and the brake support. Tip in the M3 thread of SB-01 or SB-02, no nut',inox,[ax('body',(x,y,32.5),(0,0,1)) for x,y in M3[:3]]+[ax('body',(X0+32.5,y,z),X) for y,z in M3D[:1]])
    add('SB Screw M3x5',vis(3,5,5.7,1.65),'A2, button head, S16 of the mount v2.0. Board PCB01 on its posts. Two pieces: the spacer C23 of the USB adapter PCB09 is on the third post, the one near the door +Y, as on the mount',inox,[ax('body',(XP-1.6,y,z),(-1,0,0)) for y,z in POSTS[1:]])
    add('SB Sealing washer M4',an(2.2,5.0,1.0),'Steel and rubber, 10 outside at most. Under the two inside screws of the handle',noir,[ax('body',(x,y,zh-1),(0,0,1)) for x,y in HANDLES])
    b=48.0; barre=cy(5,27).cut(cy(1.65,12)); q=barre.copy(); q.translate(V(2*b,0,0)); m=Part.makeCylinder(5,2*b,V(0,0,27),V(1,0,0)); bar=barre.fuse([q,m,Part.makeSphere(5,V(0,0,27)),Part.makeSphere(5,V(2*b,0,27))]).removeSplitter()
    add('SB Handle 96',bar,'Furniture handle, 96 between holes, M4, solid stainless 304, about 32 high. Simple shape: bar of 10 to 12',inox,[('body',P(V(*HANDLES[0],H),RR(Z,math.degrees(math.atan2(HANDLES[1][1]-HANDLES[0][1],HANDLES[1][0]-HANDLES[0][0])))))])
    m=(G0+G1)/2; add('SB O-ring 140 x 2',cadre_(rainure(X0,X1,0,H,m-1.045,m+1.045,GR),1.5),'EPDM, one for each door. Drawn squeezed in its groove',noir,[('body',P(V(0,YR,0),RR(V(1,0,0),90))*P(V(0,0,-1.5),RR())),('body',_door2*P(V(0,YR,0),RR(V(1,0,0),90))*P(V(0,0,-1.5),RR()))])
    add('SB O-ring 38 x 2',an(18.95,21.05,1.5),'EPDM, GPS window. Drawn squeezed',noir,[ax('body',(GPS[0],GPS[1],H-1.5),(0,0,1))])
    add('SB O-ring 6 x 1',tour([(3.25,0),(4.45,0),(3.25,-1.2)]),'EPDM, under the nut of the Wi-Fi socket. Drawn squeezed in its cone',noir,[ax('body',(X1,SMA[0],SMA[1]),X)])
    add('SB Washer 6.4 x 12',an(3.25,6,1.0),'A2, on the O-ring of the Wi-Fi socket',inox,[ax('body',(X1,SMA[0],SMA[1]),X)])
    for n,w,pl,b_ in(('RA',SHELF_RA,_ra,'foot'),('DEC',SHELF_DEC,dec,'saddle')):
        add(f'SB V-ring V-80A {n}',tour([(39.5,w),(45.5,w),(45.5,w-3.9),(41.5,w-4.75),(41.1,2.9),(41.05,2.45),(41.4,2.1),(46.25,.45),(45.9,0),(39.5,1.25)]),f'NBR or FKM, drawn fitted on 79 with a width of {w:g} (9.0 +/-1.2 allowed). See WX Bought parts for the source',noir,[(b_,pl)])
    caout=(.85,.85,.80)
    add('SB Silicone ring',an(18.75,21.3,.8,8.5),'Neutral silicone, a bead of 2 laid at r 20 on the end of the DEC reducer, 0.8 high under the foot of the tube SB-18. Both turn together. Moulded in place: thin grease on the foot of the tube, so that it comes out again',caout,[('saddle',_sad)])
    add('SB Silicone cork DEC',cy(6.5,17,-6),'Foot of the tube SB-18, round the three cables: 10 of closed-cell foam rod pushed in, then 7 of neutral silicone. The cables twist on the inside of it',caout,[('saddle',_sad)])
    add('SB Silicone cork RA',cy(6.2,2.4,11.6),'In the well of the flange SB-11, round the wires. More of it in the foot of the tube PW-02, with foam rod. A film of sealant under the foot of the tube. Nothing may reach the hollow shaft: it turns round the tube',caout,[('foot',_foot)])
    add('SB Screw M3x16',vis(3,16,5.7,1.65),'A2, button head, S13 of the mount, on a washer S02 (4.4 of thread). Inlet fuse box SB-14 and its lid SB-15, from the foot side',inox,[('foot',_foot*P(V(35.2,19.4,21.1),RR()))])
    add('SB Washer M3 fuse box',an(1.6,3,.5),'A2, 3.2 x 6 x 0.5, as S02. Under the head of the M3x16: without it the tip has only 0.1 left in its thread',inox,[('foot',_foot*P(V(35.2,19.4,20.6),RR()))])
    add('SB Washer M3 cradle',an(1.6,3,.5),'A2, 3.2 x 6 x 0.5, as S02. Under the two screws of the cradle SB-17: without it the tip would touch the end of the thread',inox,[ax('body',(x,y,H-T-5),(0,0,-1)) for x,y in CRADLE])
    add('SB Insulating sheet',Part.makeBox(42,38.5,.25),'Polyester 0.25, cut to 42 x 38.5, as PW-12. Over the fuse board, taped under the GPS bracket B03: a lost screw must not touch the 12 V',caout,[('body',P(V(FB[0],FB[1],111.8),RR()))])
    add('SB MOUNT plug',Part.makeBox(10,10,22),'Molex Micro-Fit 3.0, 2 ways, wire to wire, with a lock. Room for the closed pair, ESTIMATED. Tied beside the brake, reached by the door +Y',noir,[('body',P(V(47,35,62),RR()))])
    add('SB USB-C connector',cy(10.5,3).fuse([cy(9.5,11),cy(7.8,26,-26),cy(11,3,-6)]).removeSplitter(),'Sealed lead with cap, hole 16, 0.2 m or less, that leaves sideways or has a flat cable. Simple shape, depth ESTIMATED: measure it before SB-04 is ordered. 26.3 free behind the floor',noir,[ax('body',(X1,USB[0],USB[1]),X)])
    add('SB Power switch 16',cy(9.5,2).fuse([cy(5.6,3.2),cy(7.9,25,-25),cy(11,2.5,-5.5)]).removeSplitter(),'Sealed push button that stays pressed, stainless, hole 16, with a 12 V lamp. In series on the + of the mount only, 3 A, between the plug MOUNT of the fuse board (F2) and the bent plug: never in the line of the saddle. SHORT body: 22 at most behind the 3 mm of the plate, 28.1 free. Simple shape',inox,[ax('body',(X1,SW[0],SW[1]),X)])
    add('SB Vent M12x1.5',hexa(16,6).fuse(cy(6,9,-9)).removeSplitter(),'Membrane vent with its O-ring, under the box. Simple shape, length of the thread ESTIMATED',noir,[ax('body',(VENT[0],VENT[1],0),(0,0,-1))])
    add('SB Drain M6',cy(3,13).cut(cy(2,13)).removeSplitter(),'Short tube screwed or bonded in the M6 thread, 5 outside, its outside end cut at 45 deg, mesh of 1 mm or coarser: a fine one holds the water back. Or a screw M6x8 with a sealing washer',inox,[ax('body',(x,y,8),(0,0,-1)) for x,y in DRAIN])
    bx=lambda x0,x1,y0,y1,z0,z1:Part.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0)); I=P()
    add('SB Bent plug 5.5 x 2.1',bx(54.5,66.5,6.5,18.5,35.5,49.2),'Room for the bent plug of the 12 V jack, ESTIMATED. In the axes of the mount',noir,[('body',I)]); add('SB Bent plug USB-C',bx(60.5,68,-26,-14,41.5,51.6),'Room for the bent USB-C plug, ESTIMATED. In the axes of the mount',noir,[('body',I)])
    return O
def commerce():
    d=App.newDocument('lib'); d.Label='SB Bought parts'; x=0
    for n,s,note,c,pl in achetes():
        o=d.addObject('Part::Feature','x'); o.Label=n; o.Label2=f'{note} · {len(pl)} on the mount'; o.Shape=s; bb=s.BoundBox; o.Placement=App.Placement(V(x-bb.XMin,-bb.YMin,-bb.ZMin),App.Rotation()); x+=bb.XLength+8; print('   ',n,'valid' if s.isValid() else 'NOT VALID',len(s.Solids),f'{s.Volume/1000:.2f} cm3 x{len(pl)}')
    d.License='GPL-3.0'; d.LicenseURL='https://www.gnu.org/licenses/gpl-3.0.html'; d.Comment='HEMY upgrade: study, drawn and checked in 3D, never built or tested'; d.CreatedBy=''; d.LastModifiedBy=''
    d.recompute(); f=RACINE+codes.commerce('SB')+'.FCStd'; os.makedirs(os.path.dirname(f),exist_ok=True); d.saveAs(f); print('OK  SB Bought parts')
# ---- parts of the mount v2.0 that move to another place
BOARD=App.Placement(V(BX,BY,BZ),App.Rotation(V(0,1,0),90))                                       # PCB01, from its place under the top plate A05
GPS_MOVE=App.Placement(V(GPS[0],GPS[1],GPS_DZ),App.Rotation(V(0,0,1),90))*App.Placement(V(28.15,24.5,0),App.Rotation())     # antenna C17 and its bracket B03, turned by 90 deg
WIFI=App.Placement(V(X1-3,SMA[0],SMA[1]),App.Rotation(V(1,0,0),-90)*App.Rotation(V(0,1,0),90))*App.Placement(V(39,-30,-119),App.Rotation())    # C16, the socket
WIFI2=App.Placement(V(1,0,0),App.Rotation())*WIFI                                              # C19, the stick upward: 1 further, on its washer
# ---- the Power kit and the Saddle kit in the sealed body: parts that do not change. Files and first places: monture.py
_about=lambda axe,p:App.Placement(V(*p),App.Rotation(V(*axe),180))*App.Placement(V(*p)*-1,App.Rotation())          # half a turn round a line
_m4=lambda *r:App.Placement(App.Matrix(*r,0,0,0,1))
TURN_XT60=_about((1,0,0),(0,37,-19.5)); TURN_F3=_about((0,1,0),(-41.325,0,-19.5))                 # the inlet of SB-11 is the one of PW-01 turned over: plug and socket round their own axis; board and fuse F3 round the Y direction, the fuse still comes out toward -Y
TURN_COVER=[_about((0,1,0),(x,0,-20.15)) for x in(-20,-26.7)]; TURN_HINGE=_about((0,1,0),(-33.4,0,-19.5))      # two screws M3x8 of the cover SB-13, screw M2x12 of the cap SB-16
FUSES=_m4(0,1,0,FB[0]-5, 0,0,1,FB[1]-72.5, 1,0,0,FB[2]+3.2-41.9)                                # fuse board F1 / F2: from behind the bottom plate to the cradle SB-17
INPUT=_m4(0,0,-1,44.2, 0,1,0,-38.75, 1,0,0,46.0); SADDLE=_m4(0,0,-1,44.7, 0,1,0,-39.0, 1,0,0,44.0)      # the two plugs, on end against the RA motor, behind the door -Y
LOWER=App.Placement(V(0,0,-4),App.Rotation())                                                   # the flange is 4 thicker than PW-01
KITS={'pw_flange':('foot',{'passe':None,'xt60':TURN_XT60,'fiche':TURN_XT60,'cf3':TURN_F3,'f3':TURN_F3,'m3x6f':None,'m3x8f':TURN_COVER,'m2x12':TURN_HINGE}),'foot_k':('foot',{'red_sortie':None,'s06':None}),'vixen':('foot',{'vixen':LOWER,'m5x12':LOWER}),
      'pw_fuses':('body',{'cfus':FUSES,'f1':FUSES,'f2':FUSES,'m3x4':FUSES,'ec3':FUSES,'mr30':INPUT,'xt30':SADDLE}),
      'sd_saddle':('saddle',{k:None for k in('tiroir','tiroir_c','c12v','cusb','arret','m3x8f2','m3x25','m2x8','em2','m5x16f')}),'saddle_k':('saddle',{k:None for k in('red_sortie','A10','molette','c22','s06')})}
def kits():
    """(group of monture.py, key, label, moves with, [places on the mount]). Gone: PW-01, PW-03 to PW-11, SD-01, and SD-03, replaced by SB-18"""
    import monture; S=monture.se(); O=[]
    for g,(b,K) in KITS.items():
        L={k:(lab,R) for k,lab,R in S[g]['parts']+S[g]['vis']}
        for k,mv in K.items(): lab,R=L[k]; q=[_m4(*[x for l in r for x in l]) for r in R]; O.append((g,k,lab,b,[(mv[i] if isinstance(mv,list) else mv)*x if mv else x for i,x in enumerate(q)]))
    return O
lance([plaque_ra,plaque_dec,dessus,arriere,porte,fenetre,berceau,commerce])
