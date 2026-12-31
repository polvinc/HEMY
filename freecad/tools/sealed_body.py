"""Sealed body of HEMY v2.1: a ring of four plates and two identical doors, in place of the six plates and the ten corner cubes of the mount v2.0. 9 shorter than the third issue, main board 4 higher.
PIECE=... fc.sh sealed_body.py. Study: drawn and checked in 3D, never built, never tested. SB_OUT=<folder> writes the parts there instead of the repository, for a trial.
Axes: SB-01 to SB-05 are drawn in the axes of the mount (RA = Z, foot at -Z; DEC = X at z = 70, saddle at -X; home position), SB-05 as the door of the +Y side.
SB-09: Z = outward, 0 on the top plate. PLACE puts the parts on the mount.
SB-17, printed cradle of the fuse board F1 / F2: in the axes of the mount too.
SB-19, printed cover round a V-ring, the same part twice (DEC and RA), four screws each: Z = away from the body, 0 on the face of SB-01 or SB-02.
The other parts have their own scripts: sealed_body_saddle.py (SB-10, SB-18, SB-21 to SB-23), sealed_body_flange.py (SB-11, SB-13, SB-30), sealed_body_wifi.py (SB-25, SB-29) and sealed_body_counterweight.py (SB-28). They come from the saddle SD-01 and the flange PW-01 of the kits, with a collar for the V-ring.
The Power kit and the Saddle kit are part of the sealed body: kits() lists what stays as it is in the kits, and where.
SB-06 (electronics panel), SB-07 (seal carrier) and SB-08 (shaft plug) of the first issue are gone."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
_done=os.environ.get('KIT_DONE'); os.environ['KIT_DONE']='1'
from kitlib import *
import struct, MeshPart
if _done is None: del os.environ['KIT_DONE']
OUT=os.environ.get('SB_OUT')
X0,X1=-54.0,67.0; YR,YD=52.0,56.0; H=129.0; T=10.0; TR=12.0; R=5.0      # outside of the body in X; half width of the ring, of the doors; height; thickness of the ring plates, of the rear plate; metal left behind the rebates, 5 at both ends
XA,XB=X0+R,X1-R                                                         # ends of the RA plate and of the top plate: -49 and 62. The front joint is at 49 from the RA axis, outside the track of the V-ring (48.5). At 5 from the outside the corner of each joint is also outside the groove of the doors
DEC=70.0                                                                # height of the DEC axis
E=3.65                                                                  # axis of the door screws, from the edge: 0.85 left outside the countersinks, 0.8 beside the groove
CH=2.9; CHZ=round(CH*math.tan(math.radians(30)),3)                      # bevel of the four long edges of the body: 2.9 on the top or bottom face, 1.67 on the front or rear face. 30 deg: an ordinary chamfer mill of 60 deg cuts it from the side where the recesses of the heads are
G0,G1,GD,GR=6.1,8.8,1.5,5.0                                             # groove of the doors: from 6.1 to 8.8 from the edge, depth, radius of its centre line. O-ring section 2.0: squeeze 25 %, filled at 78 %
RING_Y=(-44,0,44); RING_LOW=(-44,-25,25,44); RING_Z=6.8                    # ring screws; RING_Z = their axis from the two outside faces of the body: 1.23 of metal between the recesses of the heads and the bevel, 1.2 between the thread and the inside face; at the front of the RA plate the seat of the reducer leaves no room in the middle
RH,RD=7.4,2.9                                                           # recess of a low head M4 (DIN 7984 or ISO 14580: 7 x 2.8): the head is 0.1 under the surface
DZ=(17,48.5,80.5,112); DX=(-26,-4,17,39)                                # door screws. 112 and 80.5: they leave room for the nut of the push button. Both sets are symmetrical round the middle of the door
DF=1.0                                                                  # the frame of the doors is 1 lower than their middle
F=3.0; XF=X1-F                                                          # floor of the pocket of the rear plate, 64
CW=[(s*36,z) for s in(1,-1) for z in(37.5,82.5)]                        # counterweight interface, 72 x 45 as before, but 10 lower than the DEC axis: the push button needs the place above
BX,BY,BZ=-52.5,23.0,105.73                                              # place of the main board PCB01: y = by + BY, z = BZ - bx, x = bz + BX (bx, by, bz: axes of the mount v2.0)
XP=111+BX                                                               # back face of the board, on its three posts: 58.5
POSTS=[(BY,BZ+3.5),(BY-46,BZ+3.5),(BY-21.5,BZ-22.5)]
SW,SMA=(38,98.5),(-34,108); SWN=23.0                                    # rear plate (y, z): push button, Wi-Fi; SWN = round room for the nut of the button. No USB here: the only one is on the saddle. No 12 V here: it comes in by the XT60 of the flange SB-11
WB=[(-46.5,64.5),(-46.5,96.5)]                                          # two blind M3 inside the rear plate (y, z): bracket SB-25 of the Wi-Fi module, away from the main board
VENT=(36.0,21.0)                                                        # in the rear plate (y, z), in the full thickness under the counterweight support SB-28 and in line with its screws. This face looks 90 deg minus the latitude under the horizon at home, and at the horizon with the DEC axis level; it looks at the sky only with RA more than 90 deg from home
COVER=[(s*38.184,q*38.184) for s,q in((1,1),(-1,1),(-1,-1),(1,-1))]     # four blind M3 of a cover SB-19, at 54 from the axis: (x, y) in the RA plate
COVERD=[(y,DEC+x) for x,y in COVER]                                      # the same in the DEC plate (y, z)
FB=(-14.0,-49.5,98.0); CRADLE=[(FB[0]-6,-44.5),(FB[0]+48,-46.5)]         # corner of the fuse board (x, y) and underside of its cradle; two screws of the cradle, in the top plate. 10 further forward than before: the heat sink of the RA driver now stands at x 40.6 to 52.7, y -21.4 to -12.4, z 93.9 to 102.9
GPS=(20.0,-22.5); GPS_S,GPS_D=46.0,17.6; GPS_DZ=2.0; WT=4.0; GPS_O=41.0             # window: centre, side, place of its screws, WT its thickness; how much higher the antenna stands than in the mount v2.0, GPS_O the middle diameter of its O-ring groove
_h=math.sqrt(48**2-35**2); HANDLES=[(-8-_h,-35),(-8+_h,35)]             # 96 between holes, in the diagonal: it passes 6 from the centre of mass (calculated, without cables). 4 further forward than before: the body is shorter at the back
SEAT=80.2                                                               # seat of the two reducers, whose body is 80.0: 0.1 to 0.15 of play all round once finished (+0.1/0), it centres them by itself. 80.5 on the mount v2.0 and here until 30 December 2026: they had to be centred with a strip of paper
SHELF_DEC,SHELF_RA=8.5,8.5                                              # width of the V-ring once fitted (9.0 +/-1.2 allowed), the same on both axes. The heel of the ring then passes 0.38 from the button heads of the reducer screws, on RA and on DEC (measured in 3D)
M3=[(37,0),(32.043,18.5),(18.5,32.043),(0,37),(-18.5,32.043),(-32.043,18.5),(-32.043,-18.5),(-18.5,-32.043),(18.5,-32.043),(32.043,-18.5)]       # ten screws of a reducer, on Ø74
M3D=[(0,107),(18.5,102.043),(32.043,88.5),(32.043,51.5),(18.5,37.957),(-18.5,37.957),(-32.043,51.5),(-37,70),(-32.043,88.5),(-18.5,102.043)]
ALU='6061-T6, 3-axis milling'
_ra=App.Placement(V(),App.Rotation(V(1,0,0),180)); _door2=App.Placement(V(X0+X1,0,0),App.Rotation(V(0,0,1),180))
_sad=App.Placement(App.Matrix(0,0,-1,-62.5, 0,1,0,0, 1,0,0,70)); _foot=App.Placement(V(0,0,-8.5),App.Rotation(V(0,1,0),180))       # from the axes of the saddle and of the flange to those of the mount
PLACE={'SB-05':[('+Y','body',App.Placement()),('-Y','body',_door2)],'SB-09':[('','body',App.Placement(V(GPS[0],GPS[1],H),App.Rotation()))],
       **{c:[('','saddle',_sad)] for c in('SB-10','SB-18','SB-21','SB-22','SB-23')},**{c:[('','foot',_foot)] for c in('SB-11','SB-13','SB-30')},
       **{c:[('','body',App.Placement())] for c in('SB-25','SB-29')},'SB-28':[('','body',App.Placement(App.Matrix(0,0,1,X1, 1,0,0,0, 0,1,0,60)))],'SB-19':[('DEC','body',App.Placement(App.Matrix(0,0,-1,-54, 0,1,0,0, 1,0,0,70))),('RA','body',_ra*App.Placement(V(),App.Rotation(V(0,0,1),180)))]}      # SB-19 is used twice; on RA turned by half a turn: its drains toward the rear plate, the low side at home

def livre(p,c):
    """save the part, then its STEP file"""
    p.doc.License='GPL-3.0'; p.doc.LicenseURL='https://www.gnu.org/licenses/gpl-3.0.html'; p.doc.Comment='HEMY upgrade: study, drawn and checked in 3D, never built or tested'; p.doc.CreatedBy=''; p.doc.LastModifiedBy=''
    if OUT: p.out=f'{OUT.rstrip("/")}/{codes.simple(codes.label(c))}.FCStd'
    s=p.body.Shape; n=len(s.Solids); p.bad+=[f'{n} solids'] if n!=1 else []; p.bad+=[] if s.isValid() else ['not valid']; p.fin(); step(p.doc,p.body.Shape.copy(),c); b=s.optimalBoundingBox(False,False)
    print(f'    {b.XLength:.2f} x {b.YLength:.2f} x {b.ZLength:.2f} | {s.Volume/1000:.2f} cm3, {s.Volume/1000*{"SB-09":1.20,"SB-17":1.07,"SB-19":1.07}.get(c,2.70):.0f} g',flush=True)
def step(doc,s,c):
    nom=codes.simple(codes.label(c)); f=f'{OUT.rstrip("/")}/{nom}.step' if OUT else STEPS+codes.publie(c); os.makedirs(os.path.dirname(f),exist_ok=True)
    o=doc.addObject('Part::Feature','x'); o.Label=nom; o.Shape=s.Solids[0] if len(s.Solids)==1 else s; import Import; Import.export([o],f); doc.removeObject(o.Name); entete(f,nom)
def rainure(x0,x1,z0,z1,g0,g1,r): return bte(x0+g0,x1-g0,z0+g0,z1-g0,round(r+(g1-g0)/2,4))-bte(x0+g1,x1-g1,z0+g1,z1-g1,round(r-(g1-g0)/2,4))
def portes(p,pts,h=8,use=6,w='Blind, 2 of run-out for the tap. Countersunk screw M3x8: 5 of thread'):
    """blind threads for the door screws, on the two edges of a ring plate"""
    for n,d,up in(('-Y',YR,False),('+Y',-YR,True)): p.trous(f'door screws, side {n}',XZ(d),pts,filet='M3',h=h,filet_h=use,up=up,why=w)
def bouts(p,z):
    """blind threads for the ring screws, in the two ends of the RA plate and of the top plate; small chamfer where these ends meet the inside corner of a rebate"""
    W='Blind, 2 of run-out for the tap. One screw for the whole ring, M4x10 with a low head: 7.9 of thread, twice its diameter; the tip stops 2.1 before the end of the full thread, so the head always clamps the joint. 6.8 from the outside face, 3.2 from the inside one'
    p.trous('ring screws, side of the DEC plate',YZ(XA),[(y,z) for y in(RING_LOW if z<DEC else RING_Y)],filet='M4',h=12,filet_h=10,up=True,why=W+('. None in the middle: the seat of the reducer is 8.7 from this end' if z<DEC else ''))
    p.trous('ring screws, side of the rear plate',YZ(XB),[(y,z) for y in RING_Y],filet='M4',h=12,filet_h=10,why=W)
def rebords(p,zi): p.chanfrein('two inside edges of the ends',droites('y',(XA,zi),(XB,zi)),.4,2,why='The tool leaves a small radius in the corner of the rebates of SB-02 and SB-04: 0.65 at most passes here, 0.5 is asked. Without this chamfer the plate would not touch its two seats. Filled with sealant')

def biseaux(p,x,s):
    """bevels of the two long outside edges: s = direction from the outside face x to the inside"""
    p.cut('bevels of the two long outside edges',XZ(0),[poly([(x,0),(x+s*CH,0),(x,CHZ)]),poly([(x,H),(x+s*CH,H),(x,H-CHZ)])],why='2.9 on the top or bottom face, 1.67 on this one: chamfer mill of 60 deg. No sharp edge in the hand; flat faces for the jaws of the caliper on the diagonals')

# ---- the ring
def plaque_ra():
    p=Piece('SB-01',ALU); t=p.cote('thickness',T,'The width 104 is common to the four plates of the ring: +-0.05')
    p.pad('plate',XY(),bte(XA,XB,-YR,YR),t,why='Same outline as the top plate SB-03. Its two ends enter the rebates of SB-02 and SB-04')
    rebords(p,T); p.cut('bore of the reducer',XY(),rond(65),why='As the main frame A01'); p.cut('seat of the reducer',XY(t),rond(SEAT),T-4,why='Seat at z = 4, as A01. Diameter 80.2 and not 80.5: the reducer centres itself')
    p.trous('screws of the reducer',XY(t),[q for i,q in enumerate(M3) if i not in(0,1,2)],d=3.2,why='3.0 on A01: an anodised hole of 3.0 stops an M3. They centre nothing: the seat does. All of them inside the V-ring')
    p.trous('three long screws of the reducer and of the brake',XY(4),[M3[i] for i in(0,1,2)],filet='M3',why='M3x35 put in from inside, not cut: two washers and the head inside, tip in this thread over its full 4. No nut. The tip stands 2.0 out, inside the V-ring, 0.7 from the collar that turns: sealant round it')
    bouts(p,RING_Z); portes(p,[(x,E) for x in DX])
    p.trous('cover SB-19 of the V-ring',XY(0),COVER,filet='M3',h=8,filet_h=6.5,up=True,why='Blind, from the outside face, at 54 from the axis, one at each corner. Countersunk M3x8, as the doors: 6 of thread, 2 of metal left')
    p.chanfrein('entry of the seat',entre(plan('z',t),cyl(SEAT/2)),.5,1); livre(p,'SB-01')
def plaque_dec():
    p=Piece('SB-02',ALU); t=p.cote('thickness',T,'As the RA plate'); xi=X0+T
    p.pad('plate',YZ(X0),bte(-YR,YR,0,H),t,why='Same outline as the rear plate SB-04')
    p.cut('two rebates',YZ(xi),[bte(-YR,YR,0,T),bte(-YR,YR,H-T,H)],T-R,why='They locate the RA plate and the top plate, square them and carry the load: the screws only hold. 10 + 5 of land')
    biseaux(p,X0,1)
    p.cut('bore of the reducer',YZ(xi),rond(65,(0,DEC)),why='As the main frame A02'); p.cut('seat of the reducer',YZ(xi),rond(SEAT,(0,DEC)),T-4,why='Seat at x = -50, as A02. Diameter 80.2 and not 80.5: the reducer centres itself')
    p.trous('screws of the reducer',YZ(xi),M3D[1:],d=3.2,why='3.0 on A02, 3.2 here as in the RA plate. They centre nothing: the seat does. All of them inside the V-ring'); p.trous('long screw of the reducer',YZ(X0+4),M3D[:1],filet='M3',why='M3x35 put in from inside with two washers, as in the RA plate')
    p.trous('ring screws',YZ(X0),[(y,RING_Z) for y in RING_LOW]+[(y,H-RING_Z) for y in RING_Y],d=4.3,h=t,lamage=RH,prof_lamage=RD,up=True,why='M4x10 low head, flush: the knobs of the saddle pass 3.5 in front. 2.1 of metal under the head')
    p.trous('cover SB-19 of the V-ring',YZ(X0),COVERD,filet='M3',h=8,filet_h=6.5,up=True,why='Blind, at 54 from the axis, as in the RA plate')
    portes(p,[(X0+E,z) for z in DZ]); p.chanfrein('entry of the seat',entre(plan('x',xi),cyl(SEAT/2,ax='x')),.5,1); livre(p,'SB-02')
def arriere():
    p=Piece('SB-04',ALU); t=p.cote('thickness',TR,'2 more than the other plates: a blind M6 needs it, and the floor behind the board is then where the panel of the first issue was'); xi=X1-TR
    p.pad('plate',YZ(xi),bte(-YR,YR,0,H),t,why='Same outline as the DEC plate SB-02')
    p.cut('two rebates',YZ(xi),[bte(-YR,YR,0,T),bte(-YR,YR,H-T,H)],TR-R,up=True,why='As the DEC plate, 7 deep: the same 5 of metal stays, the two ends of the RA plate and of the top plate are alike')
    biseaux(p,X1,-1); zs=SW[1]-SWN/2
    p.cut('pocket of the electronics',YZ(xi),poly([(-28.5,13.5),(28.5,13.5),(28.5,zs),(SW[0],zs),(SW[0],116),(-40,116),(-40,zs),(-28.5,zs)],[8,8,4,0,8,8,7,4])+rond(SWN,SW),TR-F,up=True,why='3 of metal stays, for the nuts of the push button and of the Wi-Fi socket. The two sides keep the full thickness: they carry the counterweight straight into the edges of the ring')
    p.pad('three posts of the board PCB01',YZ(XP),[rond(6.4,q) for q in POSTS],XF-XP,why='In place of the three spacers C13. 5.5 behind the board: 1.4 clear of its tallest part on the solder side')
    w=lambda s,k:[(k-s*(3.2+6),116),(k-s*3.2,116),(k-s*3.2,POSTS[0][1])]      # one side of a web: along the wall, then down to the post
    p.pad('webs from the two upper posts to the wall',YZ(XP+1),[poly([*w(1,-23),*w(-1,-23)[::-1],(-23+9.2,117),(-23-9.2,117)],[0,5.5,0,0,5.5,0,0,0]),poly([*w(1,23),(26.2,POSTS[0][1]),(26.2,109.85),(35.44,109.85),(35.44,117),(23-9.2,117)],[0,5.5,0,0,0,0,0,0])-rond(11,(31.7,109.85))],XF-XP-1,why='They fill the 3.6 between these posts and the wall, 9 deep: only an end mill of 3 went in. Corners R5.5: an end mill of 10 goes round. 1 lower than the posts: nothing touches the back of the board, it has two vias there')
    p.trous('screws of the board',YZ(XP),POSTS,filet='M3',h=6.5,filet_h=5,up=True,why='Blind, 1.5 of run-out. The studs of the two spacers C23 go 4.4 in: 0.6 stays before the end of the thread. Screw M3x5: 3.4 of thread')
    p.trous('ring screws',YZ(X1),[(y,z) for z in(RING_Z,H-RING_Z) for y in RING_Y],d=4.3,h=t,lamage=RH,prof_lamage=RD,why='M4x10 low head, flush')
    portes(p,[(X1-E,z) for z in DZ])
    p.trous('power switch, sealed push button 16',YZ(X1),[SW],d=16.2,h=t,why='Sealed button E-Switch PVA6L, M16 with a flat on its neck: a round hole is enough, the nut holds it. 21.1 behind the 3 of metal, 26 are free. Measure the real button before the order')
    p.trous('bracket of the Wi-Fi module',YZ(xi),WB,filet='M3',h=6.5,filet_h=4.5,up=True,why='Blind, from inside: printed bracket SB-25')
    p.trous('Wi-Fi antenna SMA',YZ(X1),[SMA],d=6.5,h=t,fraise=9.1,why='O-ring 6 x 1 in the cone of 90 deg, under a flat washer and the nut')
    p.trous('counterweight interface',YZ(X1),CW,filet='M6',h=9,filet_h=7,why='Blind, 72 x 45, centre at z = 60, 10 under the DEC axis, in the full thickness: 1.5 of metal stays under the point of the drill, 2 of run-out for the tap')
    f=p.trous('M12 x 1.5 - vent',YZ(X1),[VENT],d=10.5,why='Through the full thickness, tapped in the plate: no nut. 1.5 of metal beside the pocket, 1.5 or more under the support SB-28. It looks down at home. Not needed if the two drains stay open'); f.ThreadType='ISOMetricFineProfile'; f.Threaded=True; f.ThreadSize='M12x1.5'; p.doc.recompute(); print('    vent',f.ThreadSize,f.Diameter.Value,f.State); livre(p,'SB-04')
def dessus():
    p=Piece('SB-03',ALU); t=p.cote('thickness',T,'As the RA plate'); z=H-T; x,y=GPS; g=GPS_S/2; r=lambda s,o:(HANDLES[0][0]+s*(HANDLES[1][0]-HANDLES[0][0])/96-o*(HANDLES[1][1]-HANDLES[0][1])/96,HANDLES[0][1]+s*(HANDLES[1][1]-HANDLES[0][1])/96+o*(HANDLES[1][0]-HANDLES[0][0])/96)      # point at s along the line of the handle, o beside it
    p.pad('plate',XY(z),bte(XA,XB,-YR,YR),t,why='Same outline as the RA plate SB-01'); rebords(p,z)
    cote=lambda o,ax,v:next(q for q in[r(s/1000,o) for s in range(0,96001,5)] if q[ax]>=v)      # where the side of the rib meets a line
    A=[(-33,39),(-33,cote(2.5,0,-33)[1]),r(76,2.5),(r(76,2.5)[0],39)]; B=[(-20,-39),(x-g-2,-39),(x-g-2,cote(-2.5,0,x-g-2)[1]),(-20,cote(-2.5,0,-20)[1])]; C_=[(cote(-2.5,1,y+g+2)[0],y+g+2),(44,y+g+2),(44,25),(cote(-2.5,1,25)[0],25)]
    p.cut('three pockets',XY(z),[poly(A,8),poly(B,[7,7,5.5,8]),poly(C_,[5.5,8,8,8])],4,up=True,why='4 deep and not 7: read at JLCCNC in December 2026, 27.68 EUR instead of 41.06, for 40 g more. 6 of metal stays. Full thickness round the window and under the feet of the handle, with a rib of 5 from one foot to the other, and 2 beside the seat of the GPS bracket. Three pockets and not two since 30 December 2026: the second one was only 1.3 wide where it went round the window, no ordinary end mill passes there. Now an end mill of 10 does all three')
    bouts(p,H-RING_Z); portes(p,[(q,H-E) for q in DX],7,5.5,'Blind, 7 deep and not 8 as in the other plates: one of them ends beside the groove of the GPS window. 1.5 of run-out. Countersunk screw M3x8: 5 of thread')
    p.trous('handle, 96 between holes',XY(z),HANDLES,d=4.5,h=t,lamage=11,prof_lamage=5.5,up=True,why='M4x10 from inside, the screw of the ring, with a sealing washer under the head: 4.5 of thread in the handle. 4.5 of metal under the washer')
    p.cut('groove for an O-ring 38 x 2',XY(H),rond(GPS_O+2.7,GPS)-rond(GPS_O-2.7,GPS),1.5,why='Squeeze 25 %, the ring is stretched by 2.5 % to leave room for the corners of the antenna. The window stays a plain flat plate')
    p.cut('opening of the GPS antenna',XY(H),bte(x-13.5,x+13.5,y-13.5,y+13.5,2),why='The patch C17, 25.5 x 25 with sharp corners, stands 1.6 under the outside. Corners of 2 and not 3: 0.4 beside its corners, 0.85 of metal to the groove, end mill of 4')
    p.trous('GPS window',XY(H),[(x+i*GPS_D,y+j*GPS_D) for i in(1,-1) for j in(1,-1)],filet='M3',h=8,filet_h=6.5,why='Blind, 1.5 of run-out, 1.25 of metal behind the drill point, as for the covers of the V-rings. Screw M3x10 with a washer of 0.5: 5.5 of thread. The window is 16 further forward than before: clear of the ring screws of the rear plate, and the screws of the bracket B03 pass in front of the link board')
    p.cut('seat of the GPS bracket B03',XY(z),bte(x-23,x+23,y-6.5,y+6.5,3),GPS_DZ,up=True,why='It lifts the antenna by 2')
    p.trous('GPS bracket B03',XY(z+GPS_DZ),[(x+17.6,y-.2),(x-17.9,y-.2)],filet='M3',h=4.4,filet_h=3.2,up=True,why='Blind, from inside: M3x6 button head (S17), without a washer, through the printed bracket B03: 3.0 of thread, the tip stops 1.4 before the bottom. Only 1.2 of run-out: the groove of the window is above')
    p.trous('cradle of the fuse board',XY(z),CRADLE,filet='M3',h=7,filet_h=5,up=True,why='Blind, from inside: two M3x10 with a washer hold the printed cradle SB-17 above the RA motor, fuses F1 and F2 toward the door -Y')
    livre(p,'SB-03')
# ---- what opens
def porte():
    p=Piece('SB-05',ALU+' · make two, the same file twice'); t=p.cote('thickness',YD-YR,'Thickness'); q=lambda a,b,g,cx,cz:poly([(X0+g+cx,g),(X1-g-cx,g),(X1-g,g+cz),(X1-g,H-g-cz),(X1-g-cx,H-g),(X0+g+cx,H-g),(X0+g,H-g-cz),(X0+g,g+cz)]); P0,P1=q(0,0,0,CH,CHZ),q(0,0,10,4,4)
    p.pad('plate',XZ(-YR),P0,t,down=True,why='The other door is the same one turned by half a turn. Corners cut like the bevels of SB-02 and SB-04')
    p.cut('frame, 1 lower than the middle',XZ(-YD),P0-P1,DF,up=True,why='The heads of the screws sit in it, flush. 3 of metal stays')
    p.chanfrein('edge of the middle',contour('y',YD),.8,8,why='45 deg, the same tool as the outside edge'); p.chanfrein('outside edge',contour('y',YD-DF,lambda m:min(m.x-X0,X1-m.x,m.z,H-m.z)<3),.3,8,why='No sharp edge in the hand. Small: the countersinks are 0.85 from the edge')
    m=(X0+X1)/2; u=.5**.5; bar=lambda o:poly([(m+u*(o+a)-u*b,H/2+u*(o+a)+u*b) for a,b in((-1.5,-100),(1.5,-100),(1.5,100),(-1.5,100))])
    p.cut('two lines',XZ(-YD),[bar(-7),bar(7)],.8,up=True,why='Look only: end mill of 3, one pass. 1.7 of metal stays over the pocket')
    p.cut('groove for an O-ring 135 x 2',XZ(-YR),rainure(X0,X1,0,H,G0,G1,GR),GD,why='Static face seal: squeeze 25 %. Metal on metal outside the groove. It crosses the four joints of the ring')
    p.cut('pocket',XZ(-YR),bte(X0+12,X1-12,12,H-12,6),GD,why='Same depth, same side as the groove: 2.5 of metal stays')
    p.trous('door screws',XZ(-(YD-DF)),[(x,z) for x in(X0+E,X1-E) for z in DZ]+[(x,z) for x in DX for z in(E,H-E)],d=3.2,h=t,fraise=5.6,up=True,why='Sixteen countersunk M3x8, flush, outside the groove'); livre(p,'SB-05')
def fenetre():
    p=Piece('SB-09','Polycarbonate with UV protection, or black POM: sheet of 4, cut and drilled'); t=p.cote('thickness',WT,'4 and not 3: the O-ring pushes the middle of the sides up, 4 bends about half as much'); g=GPS_S/2
    p.pad('plate',XY(),bte(-g,g,-g,g,6),t,why='Plain flat plate: the groove of the O-ring is in the top plate SB-03'); p.trous('four screws M3x10',XY(t),[(i*GPS_D,j*GPS_D) for i in(1,-1) for j in(1,-1)],d=3.4,h=t); livre(p,'SB-09')
# ---- printed cradle of the fuse board
def berceau():
    """above the RA motor, under the top plate, fuses toward the door -Y. The tray is the one of PW-07, with two thin nuts M3 of the reducers in place of its square nuts"""
    p=Piece('SB-17','Printed ASA, never PETG (it gets hot) · flat side down, no support but under the two ears · 4 perimeters'); U,Q,Z=FB; zb=Z+3.2; bx=lambda x0,x1,y0,y1:bte(x0,x1,y0,y1); h=zb-Z; W=(U-1.6,U+43.6,Q-1.6,Q+40.6)
    p.pad('floor',XY(Z),bx(*W),1.2,why='Insulates the solder side of the board from the RA motor, 6 below. 1.2 thick: with 0.8 on such a wide face a printing service warned of a risk')
    p.pad('rim that carries the board',XY(Z),bx(*W)-bx(U+1.2,U+40.8,Q+1.2,Q+39.2),h,why='Leaves 2.0 for the solder tails: cut them to 1.7 at most')
    p.pad('two screw posts',XY(Z),[bx(U+a-3.9-(.4 if a>20 else 0),U+a+3.9+(0 if a>20 else .4),Q+b-3.9,Q+b+3.9) for a,b in POSTS_FB],h,why='As PW-07, 0.4 wider toward the middle: 1.0 of plastic round the corners of the nuts')
    p.pad('low walls',XY(Z),bx(*W)-bx(U-.2,U+42.2,Q-3,Q+39.2),h+1.6,why='Flush with the board: the wires leave over the wall on the -X side')
    p.pad('front wall',XY(Z),bx(U-1.6,U+43,Q-1.6,Q-.2),h+1.6,why='The whole front edge of the board pushes on it when a fuse is pulled. It stops 1 under the fuses')
    p.pad('heel of the three lips',XY(Z),[bx(U+a,U+b,Q-1.6,Q-.2) for a,b in LIPS],h+2.65); p.pad('three lips',XY(zb+1.85),[bx(U+a,U+b,Q-1.6,Q+1) for a,b in LIPS],.8,why='Between the fuses. The board goes in under the lips, then two screws hold it at the other end')
    p.pad('right wall',XY(Z),bx(U+42.2,U+44.4,Q-1.6,-38),H-T-Z,why='Carries the right ear'); p.pad('left pillar',XY(Z),bx(U-13,U-.6,Q-1.6,-46.6),H-T-Z,why='Carries the left ear, clear of the six wires')
    g=poly([(-51,H-T-15),(-44.2,H-T-15),(-44.2,H-T-11.5),(-38.5,H-T-4),(-38.5,H-T-1),(-51,H-T-1)],[0,0,6,0,0,0]); w_='The pillar is hollowed for the screwdriver. Radius of 6 under the ear, above the wires: a sharp corner there opens the layers when a fuse is pulled'
    p.pad('two ribs of the left pillar',XY(Z),[bx(U-13,U-9.4,-47,-44.2),bx(U-2.6,U-.6,-47,-44.2)],H-T-Z,why='Before the first wire')
    p.pad('gusset of the outer rib',YZ(U-13),g,3.6,why=w_); p.pad('gusset of the inner rib',YZ(U-2.6),g,2,why=w_)
    p.pad('two ears',XY(H-T),[bx(U-13,U-.6,Q-1.6,-38.5),bx(U+42.2,U+53,Q-1.6,-40.5)],5,down=True,why='Against the inside face of the top plate. Screw M3x10 and washer: 4.5 of thread')
    g=poly([(U+43,H-T-15),(U+44.4,H-T-15),(U+53,H-T-5),(U+53,H-T-4),(U+43,H-T-4)],[0,4,0,0,0])
    p.pad('front rib under the right ear',XZ(-Q+1.6),g,1.2,down=True,why='The wall is only 2.2 thick'); p.pad('back rib under the right ear',XZ(40.5),g,2.6,why='Behind the head of the screw')
    p.pad('front profile',XZ(-Q+1.6),poly([(U+a,Z+b) for a,b in((-1,4),(43,4),(43,12.5),(38.6,5.65),(35.6,4.8),(28.8,4.8),(25.8,5.65),(20.4,5.65),(17.4,4.8),(10.6,4.8),(7.6,5.65),(-1,13))],[0,0,0,3,3,3,3,3,3,3,3,0]),1.4,down=True,why='Ties the front wall and the lips to the pillar and to the right wall, without a notch beside the lips')
    p.pad('two webs beside the fuses',XZ(-Q+1.6),[poly([(U-1,Z+5.05),(U+7.5,Z+5.05),(U+7.5,Z+5.6),(U-1,Z+13)]),poly([(U+43,Z+5.05),(U+38.7,Z+5.05),(U+38.7,Z+5.6),(U+43,Z+12.4)])],2.6,down=True,why='Above the board only')
    p.pad('third support',XY(Z),poly([(U-1.6,Q+31),(U-.2,Q+31),(U-.2,Q+39.2),(U+3,Q+39.2),(U+3,Q+40.6),(U-1.6,Q+40.6)]),H-T-.1-Z,why='Stops 0.1 under the rib of the top plate, between its two pockets')
    p.pad('end of the third support',XY(Z),bx(U-1.6,U-.2,Q+31,Q+37),H-T+4-.1-Z,why='Stops 0.1 under the floor of the pocket of the top plate, 0.7 beside its rib: it takes the push when a fuse goes in')
    p.cut('room for the head, its washer and the screwdriver',XY(H-T-5),rep(rond(7.6),CRADLE),H-T-5-Z,why='The screws go in straight from below: the pillar is hollowed 1.7 there, the wall and the rib of the right ear 0.4 at most'); p.cut('two screws M3x10',XY(H-T),rep(rond(3.4),CRADLE),5)
    p.cut('four drains',XY(Z),rep(rond(4),[(U+8,-46.2),(U+37.5,-46.2),(U+17,-12.6),(U+31,-12.6)]),1.2,up=True,why='One near each corner of the floor, 2.8 or more from the solder joints. Without them up to 3.4 mL would stand under the 12 V')
    p.cut('seats of the two thin nuts M3',XY(Z),[poly([(U+a+5.7/math.sqrt(3)*math.cos(math.radians(60*i)),Q+b+5.7/math.sqrt(3)*math.sin(math.radians(60*i))) for i in range(6)]) for a,b in POSTS_FB],2.4,up=True,why='DIN 439 nuts, 5.5 across flats, those of the reducers, fitted from below; the web of 0.8 stays between the nut and the board. The tip of the screw stands 1.2 under the floor, 4.8 above the RA motor'); p.cut('two M3x6 screws of the board',XY(zb),rep(rond(3.4),[(U+a,Q+b) for a,b in POSTS_FB]),h)
    p.texte('names of the fuses',PL((0,Q-1.6,Z),(0,-1,0),(1,0,0)),[('F1 10 A',2.2,(U+14,.5)),('F2 5 A',2.2,(U+32,.5))],.3,why='Seen by the door -Y. F1 = saddle, F2 = mount'); livre(p,'SB-17')
T3=[(1,0),(-.5,3**.5/2),(-.5,-3**.5/2)]                                                             # the three set screws of a hollow shaft
POSTS_FB=[(4.2,34.4),(38,33.4)]; LIPS=[(1.5,7.6),(20.4,25.8),(38.6,42.2)]                                   # in the plane of the board, from its corner FB
# ---- printed cover against dust round a V-ring
CV=dict(ro=51.0,rw=49.0,ri=46.8,h=7.5,cone=(2.2,6.4),land=48.6,fall=.6)                              # section of the cover: outside, inside of the wall, inside of the return, height, start and end of the slope under the return, end of the flat top, how much the top falls outside it
def cache():
    """one part, used twice: on SB-02 round the V-ring of DEC, on SB-01 round the V-ring of RA. It is fixed on the body; the V-ring turns inside it with the saddle or the flange, and touches nothing.
    Maker of the V-ring V-80A (Trelleborg, 2007) on a seat of 79: width 9.0 +/-1.2, body 91 outside, at least 97 free round the lip on its running face. Here 98 at the lip, 93.6 round the body: 1.3 all round"""
    p=Piece('SB-19','Printed SLS PA12, black; or ASA, flat side down, no support: the return leans 28 deg · print two'); h=p.cote('height',CV['h'],'1.0 from the back of the saddle and from the rim of the flange'); r=54; A=[(r*math.cos(math.radians(a)),r*math.sin(math.radians(a))) for a in(45,135,225,315)]; f=rond(102); q=CV; z0,z1=q['cone']
    for x,y in A: f=f+fente((x*.9,y*.9),(x,y),8.4)
    p.pad('foot with four ears',XY(),f-rond(98),2,why='The knobs of the saddle pass 3.5 in front of SB-02, outside a radius of 53.9: 1.5 left above the ears')
    p.tour('wall and return',XZ(),poly([(q['rw'],0),(q['ro'],0),(q['ro'],h-q['fall']),(q['land'],h),(q['ri'],h),(q['ri'],z1),(q['rw'],z0)]),why='The return is parallel to the ears and covers the edge of the V-ring. Under it a slope, no gutter: the water falls out on RA from 30 deg of latitude up, and goes to the drains on DEC. The top falls 0.6 outside: a thin film of water between two flat faces would freeze')
    p.cut('five drains',XY(),[rect(8,5,(50*math.cos(math.radians(a)),50*math.sin(math.radians(a))),0,a) for a in(120,150,180,210,240)],2,up=True,why='Against the plate, on the low side of the cover of DEC, for latitudes from 30 deg up with RA turned by a quarter of a turn either way. On RA the open side looks down, the water falls out by itself; the drains go toward the rear plate')
    p.trous('four countersunk screws M3x8',XY(2),A,d=3.2,h=2,fraise=5.6,why='Blind threads in SB-01 and SB-02, at the four corners'); livre(p,'SB-19')
# ---- bought parts: simple shapes for the assembly, not drawings of the makers
def achetes():
    """(name, shape in its own axes, note, colour, [(moves with, place on the mount)]). Screws: 0 under the head, head toward +Z"""
    P=App.Placement; RR=App.Rotation; Z=V(0,0,1); cy=lambda r,h,z=0:Part.makeCylinder(r,h,V(0,0,z)); an=lambda r0,r1,h,z=0:cy(r1,h,z).cut(cy(r0,h,z))
    tour=lambda pts:Part.Face(Part.makePolygon([V(r,0,z) for r,z in pts+pts[:1]])).revolve(V(),Z,360)
    hexa=lambda s,h,z=0,a=30:Part.Face(Part.makePolygon([V(s/math.sqrt(3)*math.cos(math.radians(60*i+a)),s/math.sqrt(3)*math.sin(math.radians(60*i+a)),z) for i in range(7)])).extrude(V(0,0,h))
    ax=lambda b,p,d:(b,P(V(*p),RR(Z,V(*d)))); vis=lambda d,l,dk,k:cy(d/2,l,-l).fuse(cy(dk/2,k)).removeSplitter()
    noir=(.12,.12,.13); inox=(.75,.76,.78); O=[]; add=lambda *a:O.append(a); X=(1,0,0); cadre_=lambda f,h:f.face().extrude(V(0,0,h)); dec=App.Placement(App.Matrix(0,0,-1,-54, 0,1,0,0, 1,0,0,70)); zh=H-T+4
    add('SB Screw M4x10',vis(4,10,7,2.8),'A2-70, low head 7 x 2.8, DIN 7984 (hex key) or ISO 14580 (Torx). 13 pieces for the ring: 7.9 of thread. 2 for the handle, from inside',inox,[ax('body',(x,y,zh+.5),(0,0,-1)) for x,y in HANDLES]+[ax('body',(X0+RD,y,RING_Z),(-1,0,0)) for y in RING_LOW]+[ax('body',(X0+RD,y,H-RING_Z),(-1,0,0)) for y in RING_Y]+[ax('body',(X1-RD,y,z),X) for y in RING_Y for z in(RING_Z,H-RING_Z)])
    csk=lambda l:cy(1.5,l,-l).fuse(Part.makeCone(1.5,2.75,1.25,V(0,0,-1.25))).removeSplitter(); s_=YD-DF-.05
    add('SB Screw M3x8 countersunk',csk(8),'A2-70, ISO 14581 (Torx) or DIN 965, head 5.5 at most. Not ISO 10642: its head can be 6 or more and would stand out. 16 for each door, flush. 4 for each cover SB-19',inox,[ax('body',(x,y,-1.95),(0,0,-1)) for x,y in COVER]+[ax('body',(X0-1.95,y,z),(-1,0,0)) for y,z in COVERD]+[ax('body',(x,s*s_,z),(0,s,0)) for s in(1,-1) for x,z in [(x,z) for x in(X0+E,X1-E) for z in DZ]+[(x,z) for x in DX for z in(E,H-E)]])
    add('SB Screw M3x10',vis(3,10,5.7,1.65),'A2-70, button head. 2 for the cradle SB-17, 4 for the GPS window',inox,[ax('body',(x,y,H-T-5.5),(0,0,-1)) for x,y in CRADLE]+[ax('body',(GPS[0]+i*GPS_D,GPS[1]+j*GPS_D,H+WT+.5),(0,0,1)) for i in(1,-1) for j in(1,-1)])
    add('SB Washer M3',an(1.6,3.5,.5),'A2, 3.2 x 7 x 0.5, DIN 125 A: the only washer M3 of the mount. 2 under each M3x35, 4 for the GPS window',inox,[ax('body',(x,y,z),(0,0,1)) for x,y in M3[:3] for z in(32.0,32.5)]+[ax('body',(X0+z,y,q),X) for y,q in M3D[:1] for z in(32.0,32.5)]+[ax('body',(GPS[0]+i*GPS_D,GPS[1]+j*GPS_D,H+WT),(0,0,1)) for i in(1,-1) for j in(1,-1)])
    add('SB Screw M3x35',vis(3,35,5.7,1.65),'S15 of the mount v2.0, not cut, button head. Four pieces, put in from INSIDE on two washers M3 each: the slot of each motor support, and the brake support. Tip in the M3 thread of SB-01 or SB-02 over its full 4, 2.0 out of the outside face, no nut',inox,[ax('body',(x,y,33.0),(0,0,1)) for x,y in M3[:3]]+[ax('body',(X0+33.0,y,z),X) for y,z in M3D[:1]])
    add('SB Screw M3x5',vis(3,5,5.7,1.65),'A2, button head, S16 of the mount v2.0. Main board PCB01 on its lower post. One piece: a spacer C23 is on each of the two upper posts, they carry the link board',inox,[ax('body',(XP-1.6,*POSTS[2]),(-1,0,0))])
    MOT=[(6.7375,-37.2837),(37.3902,-41.9113),(42.0178,-11.2586)]; MOTD=[(11.3177,112.0017),(41.9259,107.0889),(37.0131,76.4807)]; BR=[(42.0858,16.3284),(16.3284,42.0858),(42.0858,42.0858)]; BR2=[(40.5394,27.0672),(27.0672,40.5394),(22.1360,22.1360)]      # screws of the motors and of the brake: places of the mount v2.0, read in its 3D model
    add('SB Screw M3x10 - drives',vis(3,10,5.7,1.65),'A2, button head, in place of the M3x12 (S12) and of the socket head M3x10 (S05) of the mount v2.0. 6 for the two motors: 7 of thread in the spacers C11. 6 for the brake supports: 5 of thread in the spacers C12',inox,[ax('body',(x,y,29.0),(0,0,-1)) for x,y in MOT]+[ax('body',(-25.0,y,z),(-1,0,0)) for y,z in MOTD]+[ax('body',(x,y,27.0),(0,0,-1)) for x,y in BR]+[ax('body',(x,y,56.0),(0,0,1)) for x,y in BR])
    add('SB Nut M2 - brake',hexa(4,1.6).cut(cy(1,3,-1)),'DIN 934. 3 pieces, on the screws M2x10 of the brake: no washer, 1 of screw stands out',inox,[ax('body',(x,y,49.4),(0,0,1)) for x,y in BR2])
    add('SB Washer 9 x 1 - brake shaft',an(2.65,4.5,1),'A2, 5.3 x 9 x 1, DIN 433. 2 pieces, one on each side of the brake pulley',inox,[ax('body',(29.9142,29.9142,z),(0,0,1)) for z in(33.5,48.5)])
    add('SB Screw M2x10 - boards',cy(1,10,-10).fuse(cy(1.9,2)).removeSplitter(),'DIN 912, A2. 2 pieces: 12 V board, shelf of the drawer SB-21, USB board. Their tips enter two hollows of the lid SB-22',inox,[ax('saddle',(-74.7,-33,z),X) for z in(66,80)])
    add('SB Screw M3x25 - flange',cy(1.5,25,-25).fuse(cy(2.75,3)).removeSplitter(),'Socket head, class 12.9, the same screw as for the saddle. 12 pieces: flange SB-11 on the RA reducer',noir,[ax('foot',(27*math.cos(math.radians(q)),27*math.sin(math.radians(q)),-16.3),(0,0,-1)) for q in(18,36,144,162,198,216,234,252,288,306,324,342)])
    fb=[(FB[0]+a,FB[1]+b) for a,b in POSTS_FB]
    add('SB Screw M3x6 - fuse board',vis(3,6,5.7,1.65),'A2, button head. 2 pieces: fuse board on the cradle SB-17',inox,[ax('body',(x,y,FB[2]+4.8),(0,0,1)) for x,y in fb])
    add('SB Thin nut M3 - fuse board',hexa(5.5,1.8,0,0).cut(cy(1.5,3,-1)),'DIN 439, that of the reducers. 2 pieces, in the seats of the cradle SB-17',inox,[ax('body',(x,y,FB[2]+.6),(0,0,1)) for x,y in fb])
    add('SB Screw M3x8 countersunk - cable tube',csk(8),'A2-70, Torx T10, the screw of the doors. 6 pieces: tube PW-02 on the flange SB-11, 5.6 of thread',inox,[ax('foot',(x,y,-17.6),(0,0,1)) for x,y in((0,-17.8),(8.9,15.4),(-17.11,4.91),(17.07,5.06),(-12.8,-12.36),(12.91,-12.25))])
    add('SB Sealing washer M4',an(2.2,5.0,1.0),'Steel and rubber, 10 outside at most. Under the two inside screws of the handle',noir,[ax('body',(x,y,zh+.5),(0,0,1)) for x,y in HANDLES])
    b=48.0; barre=cy(4,26).cut(cy(1.65,12)); q=barre.copy(); q.translate(V(2*b,0,0)); m=Part.makeCylinder(4,2*b,V(0,0,26),V(1,0,0)); bar=barre.fuse([q,m,Part.makeSphere(4,V(0,0,26)),Part.makeSphere(4,V(2*b,0,26))]).removeSplitter()
    add('SB Handle 96',bar,'Handle 8 x 96 x 30, M4, solid stainless 304, 96 between holes. Simple shape: a real one is bent, not sharp',inox,[('body',P(V(*HANDLES[0],H),RR(Z,math.degrees(math.atan2(HANDLES[1][1]-HANDLES[0][1],HANDLES[1][0]-HANDLES[0][0])))))])
    m=(G0+G1)/2; add('SB O-ring 135 x 2',cadre_(rainure(X0,X1,0,H,m-1.045,m+1.045,GR),1.5),'EPDM, one for each door. Drawn squeezed in its groove',noir,[('body',P(V(0,YR,0),RR(V(1,0,0),90))*P(V(0,0,-1.5),RR())),('body',_door2*P(V(0,YR,0),RR(V(1,0,0),90))*P(V(0,0,-1.5),RR()))])
    add('SB O-ring 38 x 2',an(GPS_O/2-1.05,GPS_O/2+1.05,1.5),'EPDM, GPS window. Drawn squeezed, stretched by 2.5 %',noir,[ax('body',(GPS[0],GPS[1],H-1.5),(0,0,1))])
    add('SB O-ring 6 x 1',tour([(3.25,0),(4.45,0),(3.25,-1.2)]),'EPDM, under the nut of the Wi-Fi socket. Drawn squeezed in its cone',noir,[ax('body',(X1,SMA[0],SMA[1]),X)])
    add('SB Washer 6.4 x 12',an(3.25,6,1.0),'A2, on the O-ring of the Wi-Fi socket',inox,[ax('body',(X1,SMA[0],SMA[1]),X)])
    for n,w,pl,b_ in(('RA',SHELF_RA,_ra,'foot'),('DEC',SHELF_DEC,dec,'saddle')):
        add(f'SB V-ring V-80A {n}',tour([(39.5,w),(45.5,w),(45.5,w-3.9),(41.5,w-4.75),(41.1,2.9),(41.05,2.45),(41.4,2.1),(46.25,.45),(45.9,0),(39.5,1.25)]),f'NBR or FKM, drawn fitted on 79 with a width of {w:g} (9.0 +/-1.2 allowed). Its heel passes 0.38 from the button heads of the reducer screws (measured in 3D). See WX Bought parts for the source',noir,[(b_,pl)])
    SAD12=[(25.679,8.343),(21.843,15.870),(15.870,21.843),(8.343,25.679),(-8.343,25.679),(-15.870,21.843),(-21.843,15.870),(-25.679,8.343),(-25.679,-8.343),(-21.843,-15.870),(21.843,-15.870),(25.679,-8.343)]
    add('SB Screw M3x25',cy(1.5,25,-25).fuse(cy(2.75,3)).removeSplitter(),'Socket head, class 12.9. 14 pieces: 12 for the saddle SB-10 on the DEC reducer, 2 for the drawer SB-21 and its lid SB-22',noir,[ax('saddle',(-70,y,DEC+x),(-1,0,0)) for x,y in SAD12]+[ax('saddle',(-87.7,-41.5,DEC+x),(-1,0,0)) for x in(-29.2,29.2)])
    add('SB Screw M3x10 - cap',vis(3,10,5.7,1.65),'A2, button head. 3 pieces: they hold the cap SB-23 and the tube SB-18 on the saddle',inox,[ax('saddle',(-62.5-13.9,y,DEC+x),(-1,0,0)) for x,y in((27,0),(0,27),(-27,0))])
    caout=(.85,.85,.80)
    add('SB Silicone ring',an(18.75,21.3,.8,8.5),'Neutral silicone, a bead of 2 laid at r 20 on the end of the DEC reducer, 0.8 high under the foot of the tube SB-18. Both turn together. Moulded in place: thin grease on the foot of the tube, so that it comes out again',caout,[('saddle',_sad)])
    add('SB Silicone cork DEC',cy(6.5,14,-6),'Foot of the tube SB-18, round the cables: 7 of closed-cell foam rod pushed in, then 7 of neutral silicone, below the mouth of the tube. The cables twist on the inside of it',caout,[('saddle',_sad)])
    add('SB Silicone cork RA',cy(6.2,2.4,11.6),'In the well of the flange SB-11, round the wires. More of it in the foot of the tube PW-02, with foam rod. A film of sealant under the foot of the tube. Nothing may reach the hollow shaft: it turns round the tube',caout,[('foot',_foot)])
    add('SB Washer M3 cradle',an(1.6,3.5,.5),'A2, 3.2 x 7 x 0.5, DIN 125 A. Under the two screws of the cradle SB-17: without it the tip would touch the end of the thread',inox,[ax('body',(x,y,H-T-5),(0,0,-1)) for x,y in CRADLE])
    add('SB Insulating sheet',Part.makeBox(42,38.5,.25),'Polyester 0.25, cut to 42 x 38.5, as PW-12. Over the fuse board, taped under the GPS bracket B03: a lost screw must not touch the 12 V',caout,[('body',P(V(FB[0],FB[1],111.8),RR()))])
    import sealed_body_connectors                                                                 # push button and Wi-Fi module, shapes from the data sheet and from the picture of the maker
    for q in sealed_body_connectors.bought(): add(*q)
    add('SB Vent M12x1.5',hexa(16,6).fuse(cy(6,8,-8)).removeSplitter(),'Membrane vent with its O-ring, in the rear plate, under the counterweight support. Delock 60480: thread 8 long, IP67 / 68 (page of the maker). Head ESTIMATED: hexagon 16, 6 high; 21 across at most',noir,[ax('body',(X1,VENT[0],VENT[1]),X)])
    import sealed_body_flange                                                                     # what is bought for the housing SB-13 and the ring SB-30: GX12-4, fuse holder, fuse 3 A, two M3x10, three M3x5 and their washers
    for q in sealed_body_flange.bought(): add(*q)
    import sealed_body_counterweight                                                              # the four M6x16 of the support SB-28
    for q in sealed_body_counterweight.bought(): add(*q)
    add('SB Washer 9 x 1',an(2.65,4.5,1),'A2, 5.3 x 9 x 1, ISO 7092: the counterbore of the Vixen plate is 10. Under the four M5x12: without it the screw touches the end of the thread',inox,[ax('foot',(x,0,-36.5),(0,0,1)) for x in(20,10,-10,-20)])
    add('SB Screw M3x8 button head - Wi-Fi',vis(3,8,5.7,1.65),'A2, button head. 2 pieces: bracket SB-25 of the Wi-Fi module, the lower one through the clamp SB-29. 4 of thread',inox,[ax('body',(51.0,y,z),(-1,0,0)) for y,z in WB])
    s=Part.Shape(); s.read(STEPS+'hemy-v2.1/boards/linkboard/linkboard-in-mount.step'); add('SB Link board',s,'Its own board, soldered by hand: hemy-v2.1/boards/linkboard. With the socket on H1 of the main board and the small header between the two sockets',(.10,.35,.20),[('body',P())])
    m,q,m0=main_board(); add('SB Main board PCB01 without the Wi-Fi module',m,'PCB01 of the mount v2.0, moved to the rear plate. The Wi-Fi module LilyGO T-01 C3 is no longer in H2: it is on the bracket SB-25',(.10,.42,.24),[('body',BOARD*m0)])
    return O
def commerce():
    d=App.newDocument('lib'); d.Label='SB Bought parts'; x=0
    for n,s,note,c,pl in achetes():
        o=d.addObject('Part::Feature','x'); o.Label=n; o.Label2=f'{note} · {len(pl)} on the mount'; o.Shape=s; bb=s.BoundBox; o.Placement=App.Placement(V(x-bb.XMin,-bb.YMin,-bb.ZMin),App.Rotation()); x+=bb.XLength+8; print('   ',n,'valid' if s.isValid() else 'NOT VALID',len(s.Solids),f'{s.Volume/1000:.2f} cm3 x{len(pl)}')
    d.License='GPL-3.0'; d.LicenseURL='https://www.gnu.org/licenses/gpl-3.0.html'; d.Comment='HEMY upgrade: study, drawn and checked in 3D, never built or tested'; d.CreatedBy=''; d.LastModifiedBy=''
    d.recompute(); f=RACINE+codes.commerce('SB')+'.FCStd'; os.makedirs(os.path.dirname(f),exist_ok=True); d.saveAs(f); print('OK  SB Bought parts')
# ---- parts of the mount v2.0 that move to another place
BOARD=App.Placement(V(BX,BY,BZ),App.Rotation(V(0,1,0),90))                                       # PCB01, from its place under the top plate A05
SPACERS=[BOARD,App.Placement(V(0,-46,0),App.Rotation())*BOARD]                                   # spacers C23 of 11 on the two upper posts: they carry the link board
WIFI_MODULE=App.Placement(V(8.09,-33.8,94.0),App.Rotation(V(1,0,0),90))*App.Placement(V(0,-4.02,-63.23),App.Rotation())*BOARD      # Wi-Fi module, from H2 of the main board to the bracket SB-25 (header at y -33.8, z 94: sealed_body_wifi.py)
def main_board():
    """(main board without its Wi-Fi module, this module, their place on the mount v2.0), from the library of the mount v2.0"""
    import zipfile,tempfile,monture; M0=_m4(*[x for l in monture.un('pcb01')[0] for x in l]); K=(BOARD*M0).Matrix
    with zipfile.ZipFile(RACINE+'parts/bought/Electronics.FCStd') as z,tempfile.TemporaryDirectory() as D: z.extract('pcb01.Shape.brp',D); s=Part.Shape(); s.importBrep(D+'/pcb01.Shape.brp')
    s.Placement=App.Placement(); L=[q.copy() for q in s.Solids]; w=[(lambda b:b.XMin<45.5 and b.ZMax<71)(q.BoundBox.transformed(K)) for q in L]
    return Part.makeCompound([q for q,k in zip(L,w) if not k]),Part.makeCompound([q for q,k in zip(L,w) if k]),M0
GPS_MOVE=App.Placement(V(GPS[0],GPS[1],GPS_DZ),App.Rotation(V(0,0,1),90))*App.Placement(V(28.15,24.5,0),App.Rotation())     # antenna C17 and its bracket B03, turned by 90 deg
GPS_SCREWS=[App.Placement(V(GPS[0]+a,GPS[1]-.2,116+GPS_DZ-1.65),App.Rotation(V(1,0,0),180)) for a in(17.6,-17.9)]                        # the two S17 (M3x6, button head) of this bracket: head 1.65 high against its underside, no washer
WIFI=App.Placement(V(X1-3,SMA[0],SMA[1]),App.Rotation(V(1,0,0),-90)*App.Rotation(V(0,1,0),90))*App.Placement(V(39,-30,-119),App.Rotation())    # C16, the socket
WIFI2=App.Placement(V(1,0,0),App.Rotation())*WIFI                                              # C19, the stick upward: 1 further, on its washer
# ---- the Power, Saddle and Homing kits in the sealed body: parts that do not change. Files and first places: monture.py
_about=lambda axe,p:App.Placement(V(*p),App.Rotation(V(*axe),180))*App.Placement(V(*p)*-1,App.Rotation())          # half a turn round a line
_m4=lambda *r:App.Placement(App.Matrix(*r,0,0,0,1))
TURN_XT60=App.Placement(V(10,1.4,0),App.Rotation())*_about((1,0,0),(0,37,-19.5))                # the XT60 of PW-01 turned over, then moved to its place in the housing SB-13 (sealed_body_flange.py: XF, YC)
FUSES=_m4(0,1,0,FB[0]-5, 0,0,1,FB[1]-72.5, 1,0,0,FB[2]+3.2-41.9)                                # fuse board F1 / F2: from behind the bottom plate to the cradle SB-17
INPUT=_m4(0,0,-1,44.2, 0,1,0,-38.75, 1,0,0,46.0); SADDLE=_m4(0,0,-1,44.7, 0,1,0,-39.0, 1,0,0,44.0)      # the two plugs, on end against the RA motor, behind the door -Y
NEAR=App.Placement(V(2,0,0),App.Rotation())                                                      # the seat of the saddle is 2 lower than on SD-01: boards, clamps, knobs and stops go 2 nearer to the body
LOWER=App.Placement(); LOW1=App.Placement(V(0,0,-1),App.Rotation())                               # the flange is 22 thick, as PW-01; the M5x12 of the Vixen plate go 1 lower, on a washer
KITS={'pw_flange':('foot',{'passe':None,'xt60':TURN_XT60,'fiche':TURN_XT60}),'foot_k':('foot',{'red_sortie':None}),'vixen':('foot',{'vixen':LOWER,'m5x12':LOW1}),
      'pw_fuses':('body',{'cfus':FUSES,'f1':FUSES,'f2':FUSES,'mr30':INPUT,'xt30':SADDLE}),
      'sd_saddle':('saddle',{k:NEAR for k in('c12v','cusb','arret','em2','m5x16f')}),'saddle_k':('saddle',{'red_sortie':None,**{k:NEAR for k in('A10','molette','c22')}}),
      'hm_flag_ra':('foot',{'drap_ad':None}),'hm_flag_dec':('saddle',{'drap_dec':None}),'hm_ra':('body',{k:None for k in('sup_ad','contre','capt','tcpt','jst','m2x10a','m2x5')}),'hm_dec':('body',{k:None for k in('sup_dec','contre','capt','tcpt','jst','m2x10d','m2x5')})}      # Homing kit: nothing moves, only the pads of its two cables change (link board)
def kits():
    """(group of monture.py, key, label, moves with, [places on the mount]). Gone: PW-01, PW-03 to PW-11 with the board and the fuse F3, SD-01, SD-03 to SD-06"""
    import monture; S=monture.se(); O=[]
    for g,(b,K) in KITS.items():
        L={k:(lab,R) for k,lab,R in S[g]['parts']+S[g]['vis']}
        for k,mv in K.items(): lab,R=L[k]; q=[_m4(*[x for l in r for x in l]) for r in R]; O.append((g,k,lab,b,[(mv[i] if isinstance(mv,list) else mv)*x if mv else x for i,x in enumerate(q)]))
    return O
lance([plaque_ra,plaque_dec,dessus,arriere,porte,fenetre,berceau,cache,commerce])
