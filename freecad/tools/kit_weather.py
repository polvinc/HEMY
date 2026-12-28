"""Weather kit: hood, V-ring carrier, RA collar and umbrella, plugs, drip strip, tail grid, gauge, foot plug. PIECE=... fc.sh kit_weather.py
Designed and calculated, never built, never tested.
Axes: WX-01, 03, 04, 05, 07, 08 and 10 are drawn in the axes of the mount (RA = Z, foot at -Z; DEC = X at z = 70, saddle at -X; home position).
WX-02 and WX-09: Z = distance outward from frame B, X = up. WX-06: Z = axis of the DEC shaft, 0 on its outer face, + toward the box. PLACE puts them on the mount.
Each part is saved in parts/weather, then its STEP and its STL (laid on the bed) in upgrades/weather."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kitlib import *
import struct, MeshPart

# ==== what changes from mount to mount: measure, change here, run again =========================================================
HANDLE=33.0       # top of the bar of the handle C14 above the top plate A05
BAR=8.0           # diameter of that bar
RING=64.0         # diameter of the output ring of the DEC reducer
FOOT=64.0         # diameter of the foot A11, for the umbrella
KNOB=25.0         # largest diameter of the two knobs of the saddle. 25 at most: see front_gap()
SHRINK=.005       # ASA after printing. Every fit below works with this shrink AND without it: no scale in the slicer is needed
# ================================================================================================================================
XO,XI,XB,XBO=-59.2,-57.2,80.0,82.4            # hood: outside and inside of the front wall, inside and outside of the back wall
YI,YO=55.7,58.1; Z0=-6.0; ARC=98.0            # inside and outside of the side walls, lower edge, width of the arch and of the slot
TOP=122.0; BAS=123.8                          # top plate A05; lower edge of the ribs that rest on it. Foam of 3 between: 1.8 while the rod passes, 2.3 once the hood has risen by 0.5 and the bar rests on the rod
NUT=4.7; ROD=147.0                            # M5 nut (4.7 at most, 8 across flats); length of the threaded rod, +0 / -1.5: at 148 it could push on the front wall, at 145.5 the nut still holds 3.6 of thread
USB_PLUG=17.0                                 # how far a USB-C plug may stand out of the bottom plate A06, cable included: the corner boss of the hood passes 17.2 behind this socket. The other sockets have 28
def front_gap(knob=KNOB): return 19.5-knob/2-(-54-XO)     # knob axis 19.5 in front of frame B
if front_gap()<1.5: print(f'! knobs of {KNOB:g}: only {front_gap():.1f} mm in front of the hood')
ASA='3D printed, white ASA'
_dec=App.Placement(App.Matrix(0,0,-1,-54, 0,1,0,0, 1,0,0,70)); _shaft=App.Placement(App.Matrix(0,0,1,-71, 0,1,0,0, -1,0,0,70)); _id=App.Placement()
PLACE={'WX-02':[_dec],'WX-06':[_shaft],'WX-03':[_id,App.Placement(V(),App.Rotation(V(0,0,1),180))],
       'WX-09':[_dec*App.Placement(V(),App.Rotation(V(0,0,1),a)) for a in(-15,105,225)]}
BED={'WX-01':(0,0,1),'WX-02':(0,0,-1),'WX-03':(0,0,-1),'WX-04a':(0,0,1),'WX-04b':(0,0,1),'WX-05':(1,0,0),'WX-06':(0,0,1),'WX-07':(1,0,1),'WX-08':(0,0,-1),'WX-09':(0,0,-1),'WX-10':(0,0,-1)}   # side that goes on the bed

# ---- helpers
bte=lambda a,b,c,d,r=0:rect(round(b-a,6),round(d-c,6),(round((a+b)/2,6),round((c+d)/2,6)),r)      # rectangle given by its four sides
def droites(ax,*xy):
    """straight edges parallel to an axis, through the given points of the plane across it"""
    def f(sh):
        out=[]
        for i,e in enumerate(sh.Edges,1):
            if e.Curve.TypeId=='Part::GeomLine' and abs(abs(getattr(e.Curve.Direction,ax))-1)<1e-6:
                c=e.CenterOfMass; q=tuple(getattr(c,a) for a in 'xyz' if a!=ax)
                if any(math.dist(q,w)<2e-3 for w in xy): out.append(f'Edge{i}')
        return out
    return f
def contour(ax,val,where=lambda m:True):
    """edges that lie in the plane ax = val"""
    def f(sh):
        out=[]
        for i,e in enumerate(sh.Edges,1):
            if all(abs(getattr(q,ax)-float(val))<1e-4 for q in e.discretize(5)) and where(e.valueAt((e.FirstParameter+e.LastParameter)/2)): out.append(f'Edge{i}')
        return out
    return f
def entete(f,nom):
    """neutral header: no date, no name of a person or of a folder"""
    t=open(f,encoding='utf-8').read(); t=re.sub(r"FILE_NAME\(.*?\);",f"FILE_NAME('{nom}.step','2000-01-01T00:00:00',('Author'),(\n    'Open CASCADE'),'Open CASCADE STEP processor','Open CASCADE','Unknown');",t,count=1,flags=re.S); open(f,'w',encoding='utf-8').write(t)
def livre(p,c,appui=None):
    """save the part, then its STEP and STL files. appui = support to break off, only in the STL file"""
    p.doc.License='GPL-3.0'; p.doc.LicenseURL='https://www.gnu.org/licenses/gpl-3.0.html'; p.doc.Comment='HEMY upgrade: designed and calculated, never built or tested'; p.doc.CreatedBy=''; p.doc.LastModifiedBy=''
    n=len(p.body.Shape.Solids); p.bad+=[f'{n} solids'] if n!=1 else []; p.fin(); nom=codes.simple(codes.label(c)); f=STEPS+codes.publie(c); os.makedirs(os.path.dirname(f),exist_ok=True); s=p.body.Shape.copy()
    o=p.doc.addObject('Part::Feature','x'); o.Label=nom; o.Shape=s; import Import; Import.export([o],f); p.doc.removeObject(o.Name); entete(f,nom)
    s=Part.makeCompound([s,appui]) if appui else s; s.Placement=App.Placement(V(),App.Rotation(V(*BED[c]),V(0,0,-1)))*s.Placement; m=MeshPart.meshFromShape(Shape=s,LinearDeflection=.02,AngularDeflection=.2,Relative=False); b=m.BoundBox; m.translate(-b.Center.x,-b.Center.y,-b.ZMin); b=m.BoundBox
    T=sorted(tuple(round(q,4) for r in t.Points for q in r) for t in m.Facets); f=STEPS+'upgrades/weather/stl/'+nom+'.stl'; os.makedirs(os.path.dirname(f),exist_ok=True)
    with open(f,'wb') as w:
        w.write(('HEMY '+nom).encode().ljust(80,b' ')+struct.pack('<I',len(T)))
        for t in T: a,bb,cc=V(*t[:3]),V(*t[3:6]),V(*t[6:]); n=(bb-a).cross(cc-a); n=n.normalize() if n.Length>1e-12 else V(); w.write(struct.pack('<12fH',n.x,n.y,n.z,*t,0))
    low=lambda t:max(q[2] for q in t.Points)<.01; pied=sum(t.Area for t in m.Facets if t.Normal.z<-.999 and low(t)); sus=sum(t.Area for t in m.Facets if t.Normal.z<-.72 and not low(t))
    bon=m.isSolid() and not m.hasNonManifolds() and abs(m.Volume/s.Volume-1)<.004
    print(f'    {"OK " if bon else "KO "} STL {b.XLength:.1f} x {b.YLength:.1f} x {b.ZLength:.1f} | on the bed {pied:.0f} mm2 | faces that look down beyond 46 deg {sus:.0f} mm2 | {s.Volume/1000:.2f} cm3, {s.Volume/1000*1.07:.1f} g solid'+(', support included' if appui else ''),flush=True)

# ---- WX-01
def capot():
    p=Piece('WX-01',ASA+' · roof on the bed, no support · 4 walls'); K='Drawn in the axes of the mount'
    h=p.cote('handle_height',HANDLE,'Top of the bar of the handle C14, above the top plate. Measure it'); d=p.cote('handle_bar',BAR,'Diameter of the bar of the handle')
    ri=p.cote('top_plate',TOP,'Top face of the top plate A05')+h+5; ro=ri+2.4; zr=D(TOP,'Dimensions.top_plate')+h-d-3.0        # roof inside, roof outside, axis of the rod: 0.5 under the bar
    p.pad('outside',XY(Z0),bte(XO,XBO,-YO,YO,5),ro-Z0,why='Bell, open only toward the foot: the one side that never looks up. White only: a black one would reach about 83 C in the sun (calculated)'); p.chanfrein('edge of the roof, on the bed',contour('z',float(ro)),1.5,why='Against warping, and the rain leaves the edge')
    p.cut('inside',XY(ri),bte(XI,XB,-YI,YI,2.6),ri-Z0,why='Front wall 2.0, the others and the roof 2.4. 28 mm behind the bottom plate A06 for the plugs')
    p.cut('arch and slot for the DEC joint',YZ(XI+1),rond(ARC,(0,70))+bte(-ARC/2,ARC/2,Z0-1,70),6,why='Open down to the foot: the hood lifts off with the saddle in place')
    p.pad('brow over the arch',YZ(XO),(rond(ARC+3.2,(0,70))-rond(ARC,(0,70)))&bte(-60,60,70,130),.8,down=True,why='Leads the water of the front wall round the arch. 2.5 mm from the saddle')
    p.chanfrein('brow, so that it prints without support',contour('x',XO-.8,lambda m:abs(math.hypot(m.y,m.z-70)-(ARC/2+1.6))<.01),.5,1)
    p.pad('front rib',XY(ri),bte(-50.2,-47.8,-YI-1,YI+1),ri-BAS,down=True,why='Over the front edge of the top plate, on a strip of foam: stops the spray that comes through the arch')
    p.pad('two rear ribs',XY(ri),[bte(30,32.4,32,YI+1),bte(30,32.4,-YI-1,-32)],ri-BAS,down=True,why='On foam: the hood cannot rock toward the plugs and push its lower edge against the knobs')
    p.pad('two rests on the handle',XY(ri),[bte(-20.5,-4.5,11,25,1),bte(-20.5,-4.5,-25,-11,1)],10.5,down=True,why='They set the hood in length: front wall 1.0 from the screw heads, 1.8 from the knobs')
    p.cut('groove for the bar',XY(ri-3.3),[rect(d+.8,16,(-12.5,18)),rect(d+.8,16,(-12.5,-18))],7.2,why='Foam of 3 between the bar and the bottom of the groove: 1.7 while the rod passes, 2.2 once the bar rests on the rod. It always presses')
    U=lambda x,w,inv=False,l=0:poly([(-w,zr),(w,zr),(w,ri+1),(-w,ri+1)])
    p.pad('front boss, up to the roof',YZ(XI-.5),U(0,6.5),11.7,why='Holds a plain M5 nut. Joined to the roof: prints without support'); p.pad('front boss, round end',YZ(XI-.5),rond(13,(0,zr)),11.7)
    p.pad('back boss, up to the roof',YZ(XB+.5),U(0,6),36.5,down=True,why='36 long inside: it guides the rod, whose tip cannot miss the funnel in front'); p.pad('back boss, round end',YZ(XB+.5),rond(12,(0,zr)),36.5,down=True)
    p.cut('blind hole for the end of the rod',YZ(-46),rond(5.6,(0,zr)),10.3,why='2.9 mm of plastic stays in front: no hole through the front wall')
    p.cut('slot for the nut M5',XY(zr+4.9),bte(-54.5,-49.5,-4.2,4.2),27,why='Plain M5 nut, slipped in from below, past the front rib: no soldering iron in a hood 150 deep. 0.2 of play on each side, and it still cannot turn: 8.8 or more over its corners. 3.5 of plastic behind it takes the pull of the rod. A drop of sealant holds it. Open upward on the printer: no support')
    p.cut('hole for the rod, back wall only',YZ(XBO+1),rond(5.6,(0,zr)),42,why='The only hole of the hood. It is in a wall, not in the roof, and closed by a washer with EPDM')
    p.cut('roof at 45 deg of the long hole, back boss',YZ(XB),poly([(-1.97,zr-1.97),(-.56,zr-3.38),(.56,zr-3.38),(1.97,zr-1.97)]),36.5,why='On the printer this hole lies flat, 36 long, and its top would sag on the rod. Round in the back wall, for the washer')
    p.chanfrein('funnel, the rod finds its thread',entre(plan('x',-46),cyl(2.8,ax='x')),2.0,1,why='It catches a tip 2.3 off the axis, more with a cone filed on the tip of the rod. The tip wanders by 2.1 at most (calculated)')
    # corner bosses of the tail grid: cone at 45 deg so that they grow out of the corner
    for s in(-1,1):
        n='right' if s<0 else 'left'
        u=(1/math.sqrt(2),s/math.sqrt(2),0)
        p.pad(f'boss of the tail grid, {n}',PL((XB,s*YI,0),(u[1],-u[0],0),u),poly([(-12.2,Z0+3.2),(-2.0,Z0+3.2),(-2.0,19.2),(-12.2,9.0)]),10,both=True,why='Insert M3, from below. It grows out of the corner at 45 deg: no support')
    p.trous('two inserts M3',XY(Z0+3.2),[(75.2,50.6),(75.2,-50.6)],d=4.0,h=7,up=True,why='Insert M3 x 5.7')
    prof=[(YI+.5,16),(YI+.5,47),(YI,47),(YI-1.3,45.7),(YI-1.3,18),(YI,16)]
    p.pad('two pads low on the side walls',YZ(-14),[poly([(s*y,z) for y,z in prof]) for s in(1,-1)],26,why='Between the two slots of A03, whose foam strips they must not rub when the hood is lifted. With foam of 3 on them they hold the hood 1.5 clear of the screw heads, on both sides')
    v=[(x,s*YI) for x in(-50.2,-47.8,30,32.4) for s in(1,-1)]; p.conge('ribs into the side walls',droites('z',*v),1.5,8)
    p.conge('bosses into the walls',droites('z',(XI,6.5),(XI,-6.5),(XB,6),(XB,-6)),1.2,4)
    p.conge('ribs, rests and bosses into the roof',contour('z',float(ri),lambda m:abs(m.y)<YI-.01 and XI+.01<m.x<XB-.01),1.0,why='Radius where a wall meets the roof')
    p.chanfrein('inner lower edge',contour('z',Z0,lambda m:(abs(abs(m.y)-YI)<.7 or abs(m.x-XB)<.7)),1.0,why='The drops gather at the outer edge, and the tail grid slips in')
    p.cut('window under the back boss',XY(144),bte(66,80,-6.5,6.5),8,why='If the washer of the rod leaks, the water drops here, behind the box, on the tail grid, and not on the top plate')
    livre(p,'WX-01')

# ---- WX-02
def porte_joint():
    p=Piece('WX-02',ASA+' · bonded on the output ring of the DEC reducer · frame side on the bed'); R=p.cote('ring',RING,'Diameter of the output ring of the DEC reducer. Measure it'); q=p.cote('seat',79,'Seat of the V-ring V-80A: 78 to 83 allowed')
    b=R*(1+SHRINK)+.3; LOW=7.9; LEDGE=8.45       # 6.25 above the bed: with layers of 0.2 the ledge starts at 6.2, one layer above the support to break off
    p.tour('profile',XZ(),poly([(b/2,2.2),(q/2-.2,2.2),(q/2,2.4),(q/2,LEDGE),(q/2+1.0,LEDGE),(q/2+2.3,9.8),(q/2+2.3,10.0),(q/2+1.8,10.5),(36.0,10.5),(36.0,LOW),(b/2+.4,LOW),(b/2,LOW-.4)]),why='a = distance from frame B. 2.2: 0.55 over the ten M3 heads. 7.9 inside r 36: 0.6 under the saddle, which must sit on the ring and nowhere else. The channel r 33 to 36 behind the shoulder is filled with sealant')
    a=lambda t,r:(r*math.cos(math.radians(t)),r*math.sin(math.radians(t)))
    p.cut('shoulder open in front of the saddle plug',XY(12),poly([(0,0),a(-130,60),a(-110,64),a(-90,66),a(-70,64),a(-50,60)]),12-LOW,why='Over 80 deg, the back of the saddle stands at 8.5')
    p.texte('USB SIDE and two arrows',XY(LOW),[('USB SIDE',3.2,(0,-37.4))],.4,why='The ring has 20 positions, the carrier only one: bonded elsewhere it would hold the saddle off the ring. This mark goes to the side of the USB socket of the saddle, -Y at home')
    p.cut('arrows',XY(LOW),[poly([(s*12-1.3,-34.2),(s*12+1.3,-34.2),(s*12,-37.0)]) for s in(1,-1)],.4,why='They point to the USB side')
    s=Part.makeCylinder(float(q)/2+1.0,6.05,V(0,0,2.2)).cut(Part.makeCylinder(float(q)/2+.5,9)).cut(Part.Face(Part.makePolygon([V(*a(z,x),0) for z,x in((0,0),(-131.5,70),(-110,80),(-90,80),(-70,80),(-48.5,70),(0,0))])).extrude(V(0,0,12)))
    p.body.Label2+=' · the ledge behind the V-ring is printed over air: the STL file has a thin wall under it, 0.5 thick, to break off. With another file: supports on, for this part only'
    livre(p,'WX-02',s)

# ---- WX-03
def collier():
    p=Piece('WX-03',ASA+' · print it twice: the two halves are the same · foot side on the bed'); e=p.cote('height',5.8,'Height. It does not go in straight from the side: the M4 heads of frame A stand 3.0 out with their washers, 8.5 are free. Way in, on a slope: see ASSEMBLY, step 10')
    A=15.0; r=lambda x,y:(x*math.cos(math.radians(A))-y*math.sin(math.radians(A)),x*math.sin(math.radians(A))+y*math.cos(math.radians(A)))
    J=.15; T=5.0; RR=41.8       # joint 0.3 in all, lap of 5, radius of the lap
    un=lambda f:Contour(f.face().Faces[0])
    moitie=un(rond(89)&poly([r(-60,J),r(60,J),r(60,60),r(-60,60)])); langue=un((rond(89)-rond(2*RR+.3))&poly([r(30,-T),r(60,-T),r(60,2),r(30,2)])); creux=un((rond(100)-rond(2*RR-.7))&poly([r(-60,-1),r(-30,-1),r(-30,T+.4),r(-60,T+.4)]))
    p.pad('half ring',XY(),un(un(moitie+langue)-creux),e,down=True,why='The lap is upright, inside the outer rim: no drop has a straight way in, and it prints without support')
    p.tour('bore, wider toward the foot',XZ(),poly([(0,1),(34,1),(34,0),(36,-6),(36,-7),(0,-7)]),cut=True,why='Water falls out of it. 2.0 clear of the turning ring')
    p.cut('pockets for the M3 heads',XY(),[rond(7.6,(37*math.cos(math.radians(t)),37*math.sin(math.radians(t)))) for t in(30,60,90,120,150,180)],2.5,why='7.6: two of the screws have a washer of 7. In sealant')
    p.cut('mouths of the pockets',XY(),[rect(4.4,6,(34.8*math.cos(math.radians(t)),34.8*math.sin(math.radians(t))),turn=t) for t in(30,60,90,120,150,180)],2.5,why='Takes away the thin points of plastic between a pocket and the bore')
    p.tour('drip groove',XZ(),bte(38.6,40.6,-7,-4.6),cut=True,why='Water that clings underneath stops here')
    livre(p,'WX-03')

# ---- WX-04
G4=.35           # play round the foot, for sealant
def ombrelle(c):
    jack=c=='WX-04a'; s=1 if jack else -1
    p=Piece(c,ASA+' · disc on the bed · '+('side of the 12 V inlet PCB08 of the foot A11' if jack else 'other side')); lo=p.cote('sleeve',14,'Height of the sleeve on the foot, 12 at least'); J=.6
    p.pad('disc',XY(-10),rond(100),2.4,down=True,why='Umbrella under the RA joint: rain from the foot side cannot reach the gap. Strong side wind still brings a little to the mouth of the collar')
    p.pad('sleeve',XY(-10),(rond(73)+(rond(80)&bte(-17,17,0,60))) if jack else rond(73),lo,down=True,why='On the foot, in sealant. It covers the 12 V inlet PCB08, which cannot be used with this kit' if jack else 'On the foot, in sealant')
    p.pad('rim',XY(-10),[rond(100),rond(96.8)],4.0,down=True,why='Drip edge')
    p.cut('other half',XY(0),bte(-60,60,-60,J) if jack else bte(-60,60,-J,60),40,why='1.2 between the two halves: the screws press them on the foot before they touch each other')
    y0,y1=sorted((s*J,s*8.3))
    p.pad('two ears',XY(-10),[bte(34.5,47,y0,y1),bte(-47,-34.5,y0,y1)],lo-.5,down=True,why='Two screws M3x16')
    bore=rond(FOOT+2*G4)
    if jack: bore=(bore-bte(-30,-12.3,22.45,40))+poly([(-11.0,20),(-11.0,34.3),(-10.3,35.0),(2.7,35.0),(7.6,34.5),(14.0,31.6),(19.5,27.2),(24.4,22.2),(20,18)])
    p.cut('bore'+(', shape of the foot A11' if jack else ''),XY(0),bore,40)
    if jack: rid=poly([(J+.5,-13.0),(J-.6,-13.0),(J-1.8,-14.2),(J-.6,-15.4),(J+.5,-15.4)]); p.pad('ridge, side +X',YZ(33.5),rid,13.5,why='It enters the groove of the other half: no straight way down through the joint'); p.pad('ridge, side -X',YZ(-33.5),rid,13.5,down=True)
    else: rid=poly([(-J+.5,-12.7),(-J-.4,-12.7),(-J-1.9,-14.2),(-J-.4,-15.7),(-J+.5,-15.7)]); p.cut('two grooves',YZ(60),rid,120,why='For the ridges of the other half'); p.cut('notch for the key',XY(0),bte(-4.7,4.7,-60,-45.2),40,why='Two M4 heads of frame A stand at r 49.9, just above the rim. Turn RA until one is over the notch: the bit of the torque screwdriver, 8 at most, reaches it for the yearly check')
    p.trous('two screws M3x16',PL((0,s*8.3,-18),(0,s,0),(1,0,0)),[(41.8,0),(-41.8,0)],d=3.4,h=9)
    if jack:
        hx=lambda x:poly([(x+3.35*math.cos(math.radians(60*i+90)),3.35*math.sin(math.radians(60*i+90))) for i in range(6)])
        p.cut('pockets for the M3 nuts',PL((0,8.3,-18),(0,1,0),(1,0,0)),[hx(41.8),hx(-41.8)],3.0,why='5.8 across flats')
    p.conge('ears into the sleeve',droites('z',*[(sg*math.sqrt(36.5**2-8.3**2),s*8.3) for sg in(1,-1)]),1.2)
    p.conge('sleeve into the disc',contour('z',-12.4,lambda m:abs(math.hypot(m.x,m.y)-36.5)<.05 or abs(math.hypot(m.x,m.y)-40)<.05),1.2)
    livre(p,c)
def ombrelle_a(): ombrelle('WX-04a')
def ombrelle_b(): ombrelle('WX-04b')

# ---- WX-05
def bouchon_platine():
    p=Piece('WX-05',ASA+' · in place of the board PCB07 and its cover B01 · frame side on the bed'); F=-63.0
    p.pad('plate',YZ(F),bte(-49.7,-17,58.3,82.7,.8),4.2,down=True,why='0.5 behind the back of the saddle: even on a thick film of sealant it does not hold the saddle off the ring')
    p.pad('block of the USB and 12 V opening',YZ(F),poly([(-49.7,58.3),(-33.3,58.3),(-33.3,67.7),(-49.7,67.7)],[.8,2,2,.8]),15.7,down=True); p.pad('block of the upper opening',YZ(F),poly([(-49.7,72.6),(-39.4,72.6),(-39.4,81.3),(-49.7,81.3)],[.8,.8,2,.8]),7.6,down=True)
    p.cut('hub of the reducer',YZ(F+1.3),rond(45.8,(0,70)),10); p.trous('two M3 screws of the cover B01',YZ(F),[(-29.5,63),(-29.5,78)],d=3.4,lamage=6.3,prof_lamage=2.0,why='The same two M3x10 button heads, in the same two threads of the saddle. No socket head: 3.0 high, it would touch the output ring')
    p.pad('one closed layer over each counterbore',YZ(F-2.0),[rond(4.4,(-29.5,63)),rond(4.4,(-29.5,78))],.2,down=True,why='The printer bridges it, then the screw pierces it. Without it the seat of the head would be printed over air')
    p.pad('block of the cable channel',YZ(-67),poly([(-44.7,65.8),(-23.3,65.8),(-23.3,75.2),(-44.7,75.2)],[.8,.8,.8,2]),7.9,down=True,why='Fills the empty channel of the cable of PCB07: 1.4 mL less for water. No drain and no vent: with the side -Y up, a slot here would take the water of the roof')
    p.chanfrein('edge on the bed',contour('x',F,lambda m:m.y<-23.5 and not(abs(m.y+29.5)<4) and not(67.5<m.z<72.5)),.4)
    livre(p,'WX-05')

# ---- WX-06
def bouchon_arbre():
    p=Piece('WX-06',ASA+' · in the hollow DEC shaft, with an O-ring 15 x 2 · turns with the shaft'); d=p.cote('diameter',18.6,'The shaft is bored 19.0')
    r=d/2; g=7.7; p.tour('profile',XZ(),poly([(0,1),(r-.6,1),(r,1.6),(r,3.6),(g,3.6+1.6),(g,7.4),(r,7.4),(r,10.2),(r-.8,11),(0,11)]),why='1 mm inside the end of the shaft: the saddle is only 0.5 mm away. The groove has one side at 45 deg: no support. 10 % of squeeze on the O-ring')
    p.trous('blind hole to pull it out',PL((0,0,1),(0,0,-1),(1,0,0)),[(0,0)],d=2.5,h=7,why='An M3 screw cuts its thread. Blind: no way for water')
    livre(p,'WX-06')

# ---- WX-07
def larmier():
    p=Piece('WX-07',ASA+' · bonded on the 45 deg chamfer of frame B, over the whole width of the mount · the bonded face on the bed, no support')
    p.pad('profile',XZ(-46.4),poly([(-54,5.8),(-53.22,5.8),(-48.4,.98),(-48.4,.6),(-53.9,0),(-55.8,-7.5),(-57.3,-7.5)]),92.8,why='A lip that leans outward and hangs 7.5 below frame A: water that runs down frame B drops here, past the umbrella even with the RA axis at 30 deg, and does not cling under the mount toward the RA joint')
    bout=poly([(-55.6,5.8),(-53.22,5.8),(-48.4,.98),(-48.4,.6),(-53.4,-.3),(-54.1,-7.5),(-55.6,-7.5)])
    p.pad('end, side -Y',XZ(46),bout,6.6,why='To the outside of the plate A03, and 0.6 more: no water goes round the end. Set back to stay 1.6 inside the hood'); p.pad('end, side +Y',XZ(-46),bout,6.6,down=True,why='Same, plate A04')
    f=PL((-57.3,0,-7.5),(-13.3,0,3.3),(0,-1,0))
    p.texte('DOWN',f,[('DOWN',4.5,(0,1.6))],.3,why='Turned over, the strip lies on the chamfer as well, and its lip then touches the knobs'); p.cut('two arrows to the lip',f,[poly([(s*16-2.2,6.1),(s*16+2.2,6.1),(s*16,1.6)]) for s in(1,-1)],.3)
    livre(p,'WX-07')

# ---- WX-08
def grille():
    p=Piece('WX-08',ASA+' · flat side on the bed'); X0=54.8
    p.pad('plate',XY(Z0),poly([(X0,-55),(79.3,-55),(79.3,55),(X0,55)],[0,3.2,3.2,0]),3,why='Closes the pocket of the plugs. It is screwed under the hood and stays on the cables when the hood is lifted')
    p.pad('lip against the mount',XY(Z0),bte(X0,X0+2.4,-55,55),10,why='Carries a strip of foam of 3 against frame A'); fil=((-15,6.4),(0,11.4),(15,6.4)); LX=X0+.6
    for n,(y,w) in zip(('USB','12 V','spare'),fil):
        xc=61.0
        p.pad(f'tongue for a cable tie, {n}',YZ(xc+w/2+1.4),poly([(y-4,-3.5),(y+4,-3.5),(y+4,2),(y+3,3),(y+3,6.5),(y+4,7.5),(y+4,11),(y-4,11),(y-4,7.5),(y-3,6.5),(y-3,3),(y-4,2)]),3,why='The cable is tied to it: no pull on the plugs')
        if n=='spare': p.cut(f'cable slot, {n}, closed by a skin',XY(20),bte(LX,xc,y-w/2,y+w/2)+rond(w,(xc,y)),20-Z0-.6,why='A skin of 0.6 below and in front: cut it out with a knife when a third cable is needed'); p.trous('start of the cut and drain',XY(0),[(xc,y)],d=1.5)
        else: p.cut(f'cable slot, {n}',XY(20),fente((50,y),(xc,y),w),30,why='Open at the edge: the plug need not pass. 61 mm from the RA axis. Foam round the cable')
    f=p.cut('air and drain slot, left',XY(0),fente((60.5,24.5),(75.5,24.5),1.5),8,why='1.5 wide: no wasp'); p.repete('Pattern - slots, left',[f],'Y_Axis',17.5,6)
    f=p.cut('air and drain slot, right',XY(0),fente((60.5,-42),(75.5,-42),1.5),8,why='1.5 wide: no wasp'); p.repete('Pattern - slots, right',[f],'Y_Axis',17.5,6)
    p.cut('three notches along the back wall',XY(0),[bte(78,81,y-10,y+10) for y in(-32,0,32)],8,why='2.0 to the back wall instead of 0.7: the water of the pocket leaves here when the mount is tilted')
    p.trous('two screws M3x8',XY(Z0+3),[(75.2,50.6),(75.2,-50.6)],d=3.6)
    p.chanfrein('edge on the bed',contour('z',Z0,lambda m:m.x>57.3 and (abs(m.y)>54 or m.x>78.5)),.4)
    livre(p,'WX-08')

# ---- WX-09
def jauge():
    p=Piece('WX-09',ASA+' or any plastic · print three · tool, to keep'); e=p.cote('thickness',2.2,'Height of the carrier WX-02 above frame B')
    p.pad('tab',XY(),poly([(33.2,-4),(41,-5),(56,-7),(56,7),(41,5),(33.2,4)]),e,why='Goes between two M3 heads, under the carrier, while the sealant cures. Pull it out before the V-ring goes on. Places: -15, 105 and 225 deg from the top; never at 45 to a corner, an M4 head would lock it in'); p.trous('hole for a string',XY(e),[(50.5,0)],d=5); livre(p,'WX-09')
# ---- WX-10
def bouchon_pied():
    p=Piece('WX-10',ASA+' · in the slot of the foot A11, in place of the board PCB08 · foot side on the bed')
    p.pad('block',XY(-8.65),bte(-10.5,6.35,23.65,32.85),12.2,down=True,why='The slot of PCB08 is open above the umbrella: with the axis tilted at less than 45 deg, water would run through it into the foot. The plug fills the whole slot, 0.15 of play for sealant'); p.conge('corner of the slot',droites('z',(6.35,32.85)),2.6,1)
    p.trous('blind hole to pull it out',PL((-10.5,28,-14.5),(-1,0,0),(0,1,0)),[(0,0)],d=2.5,h=8,why='An M3 screw cuts its thread. Blind: no way for water')
    livre(p,'WX-10')
# ---- what no print does: sealant by hand. For the guide and its sketch. (number, where, points on the mount at home, what, when, look at it every year)
_y=lambda *p:[(x,s*y,z) for x,y,z in p for s in(1,-1)]
SEALING=[
 (1,'Between the carrier WX-02 and the saddle, r 34 to 36, against the shoulder; on the USB side, where there is no shoulder, on the flat top of the carrier, r 34.5 to 37',[(-64.5,0,104.5),(-61.9,-35.7,70)],'MS polymer, about 1.5 mL. Along the shoulder: a bead as high as the shoulder, topped up through the slit of 1.0 once the nine screws are tight. USB side: a bead 1.5 high, which the plug WX-05 presses to 1.1. Nothing inside r 34','HOLD POINT, just before the saddle goes on: nobody can see it afterwards. Look first that the face of the ring is bare',False),
 (2,'Carrier WX-02 on the output ring, r 32',[(-61.9,28,86)],'MS polymer, 24 h with the three gauges. Wipe the face of the ring bare while the sealant is wet: it carries the telescope','First, after a dry trial of the saddle, plug WX-05 out: through its pocket, a feeler of 0.05 must not enter between saddle and ring',False),
 (3,'Saddle plug WX-05, 0.3 all round',[(-63,-49.7,82.8)],'MS polymer, no opening left. A drop on the threads of its two M3x10 screws. Beads first, grease last: a thin layer on the end of the DEC shaft and on the floor of the recess of the saddle, only inside r 20, none on the face of the ring','With the saddle',True),
 (4,'Holes of the saddle: holes S06 that have no screw (eleven holes on D54, nine screws in the assembly guide), the centre hole, and the two M3 holes in the front rail, which go through to the plug WX-05',[(-78.5,0,97),(-78.5,4,70),(-87,-29.5,63),(-87,-29.5,78)],'MS polymer, from the front; in the centre hole an M3x5 set screw in sealant: out once a year, a strip of paper in, to see if the space behind is dry. Wax over the nine screw heads','With the saddle',True),
 (5,'Two side seams of frame B, A02 / A03 and A02 / A04: a dam from the drip strip up to the top plate, y 48.6 to 52, z 5.8 to 119',_y((-54,50,61)),'MS polymer, 3.4 wide and 2 high, as high as the screw heads beside it, with masking tape. Not higher: the hood passes at 3.2','After the drip strip, before the hood, DEC at 90 or 270: the saddle then hides nothing',True),
 (6,'Four low screws of frame B',_y((-56.2,44,11),(-56.2,27,11)),'A ring of MS polymer round the edge of the head, wax in the socket. No sealant in the socket: the torque is checked every year','Before the hood',True),
 (7,'Drip strip WX-07 on the chamfer of frame B and of the two side plates; it closes the seam A02 / A01',[(-54,0,5.8)],'MS polymer, 0.3. The word DOWN on the side of the lip','Before the dams 5. Turn DEC through a full turn before the sealant sets: the knobs pass 3.7 from the strip',True),
 (8,'Six screws under frame A',_y((44,44,-3),(-42,27,-3),(-42,44,-3)),'A ring of MS polymer round the edge of the head and its washer, wax in the socket. No sealant in the socket: the torque is checked every year','After the collar, which stands 0.9 from these heads, and before the umbrella',True),
 (9,'Collar WX-03 on frame A, its twelve pockets full',[(0,44,-1)],'MS polymer','Before the umbrella',True),
 (10,'Joint between the output ring of RA and the foot A11, z = -8.5',[(-22.8,-22.8,-8.5)],'Bead all round: the seal of the reducer lies behind it, and up to 35 mL/h run over it when the axis is tilted (calculated, 10 mm/h of rain). Also across the top of the plug WX-10','HOLD POINT, before the umbrella goes on: look at it all round, the umbrella hides it afterwards',False),
 (11,'Umbrella WX-04 on the foot A11, and its two joints',[(26,-25,-12)],'MS polymer, 0.35','After 8, 9 and 10',True),
 (12,'Edge of the GPS cover B02',[(-28.3,-3.2,122.2)],'Bead all round, against dew','Before the hood',True),
 (13,'Hole of the Wi-Fi antenna, two feet of the handle, three screws of the top plate',[(-39,30,122.3),(-12.5,44,122.3),(-12.5,-44,122.3),(22.5,-21.5,123.7),(-3.5,0,123.7),(-3.5,-46,123.7)],'A dab, against dew','Before the hood',True),
 (14,'Four holes of the plate A03, viewfinder support off',[(-11,-52,77),(-1,-52,87),(-1,-52,67),(9,-52,77)],'Screws and inner nuts out, one piece of tape 0.3 thick at most over x -16 to 14, z 62 to 92. No screw and no foam here: the low pad of the hood passes 2.4 from the plate','Before the hood',True),
 (15,'Foot plug WX-10 in the slot of the foot A11',[(-10.5,28,-14.5)],'MS polymer all round, 0.15','Before the bead 10. The umbrella hides it afterwards',False)]
KEEP_OPEN=['The three low seams under the box, A01 with A03, A04 and A06: the only way out for water that got in','Slots of the tail grid WX-08 and its three notches']
RULES=['White ASA only. No PLA trial hood left in the sun','Clock cell ML1220 left out: it is limited to 60 C, and the firmware takes date and time from the GPS',f'USB-C plug bent, at most {USB_PLUG:g} mm out of A06, cable included; 28 for the other sockets','No DEC move with the hood on and the tail grid off: the hood could swing toward the knobs','Grease of the RA collar: look twice in the first year, then every year',
 'Satellites: fit the antennas so that they are level when the USB side of the saddle looks down, not up','The switch of A06 cannot be reached with the hood on: leave it ON, switch off at the supply','No move in freezing rain','Torque of the 28 screws of the frame: after the first night, then every year. Hood off; the two screws hidden by the umbrella through its notch, turn RA with the buttons until the screw stands in the middle of the notch, then switch off',
 'The 12 V inlet PCB08 of the foot cannot be used with this kit: feed the mount by the jack of A06','To open the housing later: cut the dam and the end of the strip with a thin blade, and lay them again',
 'Hood on or off with the knobs looking down (DEC 270): 11 to the knobs instead of 1. A ring of grease under the washer of the rod each time']
ASSEMBLY=['Telescope, saddle, viewfinder support, board PCB07 with its cover and the knobs off. PCB08, if fitted, comes out: foot off, one screw M3x6',
 'Open the housing: plate A03 first, then the tie of the motor cables, then the top plate (step 16 of the guide of the mount). Unplug the cables of PCB07 and draw them out through the DEC shaft: left plugged in, they switch the USB socket of A06 off. Take out the clock cell and the inner nuts of the viewfinder support. Coating and repairs of the boards now. Close it, turn both axes, tighten the ten M3 of the DEC reducer (the carrier hides them), check the 28 screws of the frame, test the USB socket of A06',
 'Dry trial: carrier WX-02 on the ring, USB SIDE toward the USB socket of the saddle, saddle on without WX-05, feeler of 0.05 through its pocket. Mark ring and saddle',
 'Break off the thin wall under the ledge of the carrier. Three gauges WX-09, carrier in sealant (2), face of the ring wiped bare, 24 h. Pull the gauges out straight along their radius',
 'V-ring over the shoulder, lip toward the frame, pushed against the ledge',
 'WX-06 with its O-ring in the shaft. WX-05 on the saddle with two M3x10 button heads, in bead 3: a steel rule across the back of the saddle must touch metal on both sides and show light over the plug. Bead 1, grease, saddle on, nine screws at the torque of the guide, bead 1 topped up through the slit, holes 4. Fit the two knobs of 25 at most, with their washers and springs',
 'Drip strip WX-07, DOWN on the side of the lip (7). Full turn of DEC: the knobs pass 3.7 from the strip. Then, DEC at 90 or 270, the dams 5 and the rings 6',
 'Top plate and plate A03: 12, 13, tape 14, foam over the two slots of A03',
 'Umbrella off. Foot plug WX-10 from the mouth of the slot (15). Then turn RA until the bulge of the foot, the side of the 12 V inlet, looks at a side plate, never at the saddle or at the bottom plate. Power is needed: without it the RA brake is closed',
 'Collar WX-03, each half from its own side, first the half away from the bulge: hold it 5 under the frame, push it in until it is 2 from its place, then push and lift together up to the frame. Straight in at the height of the frame it hits the M4 heads. Then the other half, 0.4 to the foot at the least, or turn RA by half a turn for it: 1.9 free',
 'Rings 8, bead 10, look at it all round. Umbrella WX-04 along Y, two M3x16 from -Y, sealant 11. Grease in the collar, flush with its lower face, about 4 mL',
 'Hood standing on its roof: M5 nut in its slot, a drop of sealant beside it. Grease on the thread of the rod and under its washer',
 f'Plugs in, switch ON, knobs looking down, hood on from above, press on the roof, rod from the back. Tighten the cap nut by hand until the EPDM is just flat. Rod: {ROD:g} mm at most, 145.5 at least',
 'Tail grid WX-08: tie the cables to its tongues, then two M3x8 from below']
# ---- bought parts: simple shapes for the assembly and the pictures, not drawings of the makers
def achetes():
    """name -> (shape in its own axes, note, colour, places on the mount). The V-ring follows the table and figure 59 of the Trelleborg V-Ring catalogue, April 2007, pages 150 to 152: V-80A, for 78 to 83, d 72, c 6, A 6.8, B 11.0, fitted 9.0 +/-1.2"""
    P=App.Placement; R=App.Rotation; X,Y,Z=V(1,0,0),V(0,1,0),V(0,0,1); cy=lambda r,h,z=0:Part.makeCylinder(r,h,V(0,0,z)); zr=TOP+HANDLE-BAR-3
    tour=lambda pts:Part.Face(Part.makePolygon([V(r,0,z) for r,z in pts+pts[:1]])).revolve(V(),Z,360)
    hexa=lambda s,h,z=0:Part.Face(Part.makePolygon([V(s/math.sqrt(3)*math.cos(math.radians(60*i+30)),s/math.sqrt(3)*math.sin(math.radians(60*i+30)),z) for i in range(7)])).extrude(V(0,0,h))
    ax=lambda p,d:P(V(*p),R(Z,V(*d)))
    vis=lambda d,l,dk,k:cy(d/2,l+.2,-l).fuse(cy(dk/2,k)).removeSplitter()                     # 0 under the head, head toward +Z
    grip=cy(12.5,12,8)
    for i in range(5): a=math.radians(72*i+36); grip=grip.cut(cy(4.5,14,7).translated(V(14.5*math.cos(a),14.5*math.sin(a),0)))
    grip=grip.common(cy(KNOB/2,30,-1)).fuse([cy(7,8.1),cy(3,40,-40)]).removeSplitter()
    b=lambda x0,x1,y0,y1,z0,z1:Part.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0)); ri=TOP+HANDLE+5
    mousse=Part.makeCompound([b(-16.5,-8.5,11,25,ri-5,ri-3.3),b(-16.5,-8.5,-25,-11,ri-5,ri-3.3),b(-54,-46,-50,50,TOP,BAS),b(28,34,32,50,TOP,BAS),b(28,34,-50,-32,TOP,BAS),b(-14,12,52,YI-1.3,19,45),b(-14,12,1.3-YI,-52,19,45),b(-25.5,-16,-55,-52,54,100),b(14,23.5,-55,-52,54,100),b(-45,-22,-54,54,ri-3,ri),b(-3,29,-54,54,ri-3,ri),b(34,42,-54,54,ri-3,ri),b(43,78,-54,-8,ri-3,ri),b(43,78,8,54,ri-3,ri),b(52,54.8,-50,50,-4,4).cut(b(50,56,-50,50,-7,1)).fuse(b(52,54.8,-50,50,1,4)).removeSplitter()])
    noir=(.12,.12,.13); inox=(.75,.76,.78); lait=(.80,.65,.30); O=[]
    O.append(('WX V-ring V-80A',tour([(39.5,8.45),(45.5,8.45),(45.5,4.55),(41.5,3.7),(41.1,3.35),(41.05,2.85),(41.4,2.45),(46.25,.5),(45.9,0),(39.5,1.7)]),'FKM, drawn fitted on 79 with a width of 8.45. Lip read on the figure of the maker: about 0.3 mm',noir,[_dec]))
    O.append(('WX Threaded rod M5',cy(2.5,ROD),f'A2, cut to {ROD:g} mm, +0 / -1.5, a cone filed on the tip. Retains the hood: it passes under the bar of the handle',inox,[ax((XBO+2.5+7.5-ROD,0,zr),(1,0,0))]))
    O.append(('WX Cap nut M5',hexa(8,4).fuse(Part.makeSphere(4,V(0,0,4)).common(cy(4,6,4))).cut(cy(2.5,7.5)).removeSplitter(),'A2, DIN 1587, threadlocker on the rod',inox,[ax((XBO+2.5,0,zr),(1,0,0))]))
    O.append(('WX Washer with EPDM 5.5 x 16',cy(8,2.5).cut(cy(2.75,2.5)),'A2 and EPDM bonded together',(.35,.35,.37),[ax((XBO,0,zr),(1,0,0))]))
    O.append(('WX Nut M5',hexa(8,NUT).cut(cy(2.5,NUT)),'A2, plain, in the slot of the front boss, with a drop of sealant',inox,[P(V(-49.5-NUT,0,zr),R(Z,V(1,0,0))*R(Z,90))]))
    O.append(('WX Insert M3',cy(2.3,5.7).cut(cy(1.5,5.7)),'Brass, for plastic, about 4.6 x 5.7',lait,[ax((75.2,y,Z0+3.2),(0,0,1)) for y in(50.6,-50.6)]))
    O.append(('WX Screw M3x8',vis(3,8,5.5,3),'A2, tail grid',inox,[ax((75.2,y,Z0),(0,0,-1)) for y in(50.6,-50.6)]))
    O.append(('WX Screw M3x16',vis(3,16,5.5,3),'A2, umbrella',inox,[ax((x,-8.3,-18),(0,-1,0)) for x in(41.8,-41.8)]))
    O.append(('WX Nut M3',hexa(5.5,2.4).cut(cy(1.5,2.4)),'A2, umbrella',inox,[P(V(x,5.3,-18),R(Y,V(0,0,1),V(0,1,0),'ZXY')) for x in(41.8,-41.8)]))
    O.append(('WX O-ring 15 x 2',Part.makeTorus(8.6,1).common(cy(9.5,2,-1)),'EPDM or FKM, drawn squeezed in the bore of 19',noir,[ax((-71+6.35,0,70),(1,0,0))]))
    O.append((f'WX Knob {KNOB:g} mm M6x40',grip,'Star grip of 25 at most, or an M6x40 screw with a washer',noir,[ax((-73.5,51,z),(0,1,0)) for z in(40,100)]))
    O.append(('WX EPDM foam, fitted',mousse,'Adhesive foam 3 mm: bar, ribs, side pads and tail, drawn squeezed; over the two slots of A03, against insects; and as a lining of the roof, against dew. In the axes of the mount',(.25,.25,.27),[_id]))
    return O
def commerce():
    d=App.newDocument('lib'); d.Label='WX Bought parts'; x=0; col={}
    for n,s,note,c,pl in achetes():
        o=d.addObject('Part::Feature','x'); o.Label=n; o.Label2=note; o.Shape=s; bb=s.BoundBox; o.Placement=App.Placement(V(x-bb.XMin,-bb.YMin,-bb.ZMin),App.Rotation()); x+=bb.XLength+8; print('   ',n,'valid' if s.isValid() else 'NOT VALID',len(s.Solids),f'{s.Volume/1000:.2f} cm3')
    d.License='GPL-3.0'; d.LicenseURL='https://www.gnu.org/licenses/gpl-3.0.html'; d.Comment='HEMY upgrade: designed and calculated, never built or tested'; d.CreatedBy=''; d.LastModifiedBy=''
    d.recompute(); f=RACINE+codes.commerce('WX')+'.FCStd'; os.makedirs(os.path.dirname(f),exist_ok=True); d.saveAs(f); print('OK  WX Bought parts')
lance([capot,porte_joint,collier,ombrelle_a,ombrelle_b,bouchon_platine,bouchon_arbre,larmier,grille,jauge,bouchon_pied,commerce])
