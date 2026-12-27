"""Power kit: base flange, inlet fuse, fuse board. PIECE=... freecadcmd kit_power.py
The flange, its fuse box, the roof, the cap and the cover share the axes of the flange: z = 0 is the face against the reducer."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kitlib import *
FRONT,MUR,CONN,BAIE,LOBE_FIN,LOBE_R=-6,3,-10,-15,53.3,22
VIS_COUVERCLE=[(-16.4,47.1),(-26.7,25)]; VIS_GUIDE=[(0,-17.8),(8.9,15.4),(-17.11,4.91),(17.07,5.06),(-12.8,-12.36),(12.91,-12.25)]; VIS_BOITE=[(18.4,-10.6),(-3.3,-8)]; ENC_Y=(30,37.5)
def feuillure(): return arrondi(poly([(-30.4,20),(FRONT-1.6,20),(FRONT-1.6,LOBE_FIN-1.6),(-30.4,LOBE_FIN-1.6)],[0,0,0,LOBE_R-1.6])-rond(65.2),1.5)

def bride():
    p=Piece('PW-01','Aluminium 6061-T6 or 7075-T6, machined and engraved · replaces the RA output flange of v2.0')
    e=p.cote('thickness',22,'Thickness of the disc'); c=p.cote('centring',45.1,'Centring on the reducer'); y=p.cote('socket_y',37,'Distance from the inlet to the axis'); t5=p.cote('m5_depth',8.8,'Depth of the M5 threads, flat bottom'); m3=p.cote('clearance_m3',3.4,'Passage for the M3 screws of the reducer'); rec=11.5
    p.pad('disc',XY(),rond(64),e,down=True,why='22 mm instead of 19, to keep 10 mm of material under the recess for the reducer')
    p.pad('inlet housing',XY(-.5),poly([(-32,0),(FRONT,0),(FRONT,LOBE_FIN),(-32,LOBE_FIN)],[0,0,2.5,LOBE_R]),18.1,down=True,why='Top 0.5 mm below the contact face: only the ring of the disc rests on the reducer')
    p.cut('bay in front of the inlet',XY(),poly([(FRONT,23.8),(60,23.8),(60,80),(FRONT,80)],[1.5,0,0,0]),-BAIE,why='For the fingers')
    p.conge('between the box and the disc',entre(plan('x',FRONT),cyl(32),lambda m:m.z<BAIE),1.5,1,why='Otherwise the milling cutter cannot finish the corner')
    p.pad('arm for the cable',XY(BAIE),poly([(12,15),(28.75,11),(26.5,y+10),(17.8,y+10)],[0,0,4.2,4.2]),5,down=True,why='A cable tie holds the cable on it: the inlet no longer takes the load')
    p.conge('foot of the arm',entre(cyl(32),lambda q:type(q.Surface).__name__=='Plane' and abs(q.Surface.Axis.z)<1e-6,lambda m:-20<m.z<-15 and m.x>5 and m.y>5),2,2)
    p.cut('recess for the reducer',XY(),rond(c),rec,why='It centres the flange. 3 mm of margin under the wave generator for the plate of the cable tube')
    k='Recess of the XT60 inlet, milled from the top in the same setup'
    p.cut('XT60 inlet, ears',XY(),rect(5,27.5,(FRONT-MUR-2.5,y),1.5),16.3,why=k); p.cut('XT60 inlet, tool clearances',XY(),[rond(3,(FRONT-MUR-1,y-12.6)),rond(3,(FRONT-MUR-1,y+12.6))],16.3,why=k)
    p.cut('XT60 inlet, body',XY(),arrondi(rect(18.1,16,(-20.55,37))&rond(40.2,(LOBE_R-32,LOBE_FIN-LOBE_R)),3),16.3,why=k)
    p.cut('XT60 inlet, start of the wires',XY(),fente((-11.2,22),(-17,y-4),8),16.3); p.cut('XT60 inlet, bend of the wires',XY(),fente((-14.8,25.5),(-23,33.2),8),16.3,why='Without this widening, only 1.7 mm is left between the corner and the inlet, for 3 mm wires')
    p.cut('groove for the wires',XY(),fente((0,0),(-11.2,22),7.6),17.4,why='7.6 mm and not 8, to keep metal next to the nearby M5 thread'); p.cut('central well',XY(),rond(12),17.4)
    p.cut('notch for the inlet, front',XY(),rect(3.6,16,(FRONT-1.4,y)),14.5,why='Milled from above together with the recess; the cover closes it')
    p.cut('notch for the fuse wires, rear',XY(),rect(6,7.5,(-30.5,33.75)),14,why='The inlet, its soldered wires and the inlet fuse board go down in one piece')
    p.trous('two M2.5 screws of the inlet',YZ(FRONT),[(y-10.25,CONN),(y+10.25,CONN)],d=3,h=3.2,fraise=5.5,why='Ø3, because the stated hole spacing is 20.0 or 20.5 mm depending on the source'); p.cut('clearance for the screw head',YZ(FRONT+2),rond(5.8,(y-10.25,CONN)),2)
    p.cut('water drain',XY(),rond(3,(-25,y+1)),why='Condensation water'); p.cut('rebate for the cover',XY(),feuillure(),2.6,why='Outside the contact face of the reducer'); p.trous('two M3 screws of the cover',XY(-2.6),VIS_COUVERCLE,filet='M3',h=6)
    A=[18,36,144,162,198,216,234,252,288,306,324,342]; bas=PL((0,0,-22),(0,0,-1),(1,0,0))
    p.trous('twelve M3x30 screws of the reducer',bas,[(round(27*math.cos(math.radians(a)),6),round(-27*math.sin(math.radians(a)),6)) for a in A],d=m3,lamage=6.2,prof_lamage=e-12.8,why='The 12 screws of v2.0, at the same places')
    p.trous('eight M5 of the Vixen plate',bas,[(10,0),(-10,0),(20,0),(-20,0),(11.69,6.75),(-11.69,6.75),(11.69,-6.75),(-11.69,-6.75)],filet='M5',h=t5,why='Blind, with a flat bottom, so that a screw that is too long does not touch the wave generator')
    p.trous('three M6 for a head or a wedge',bas,[(26.87,0),(0,26.87),(-26.87,0)],filet='M6',h=10,why='On a 38 mm square. No fourth one: only 7 mm of metal is left under the bay')
    p.trous('M6 for the Polar Base Light',bas,[(13,-19.5)],filet='M6',h=8,why='Second rim screw PL-H35, which goes in 6 mm. 8 mm deep and not 10, to keep metal next to the recess for the reducer')
    p.trous('six M3 of the cable tube',XY(-rec),VIS_GUIDE,filet='M3',h=6,why='Unequal spacing: only one position is possible, so the notch of the tube falls on the correct side')
    p.trous('two M3 of the fuse box',PL((-32,0,0),(-1,0,0),(0,-1,0)),[(-a,b) for a,b in VIS_BOITE],filet='M3',h=7); p.trous('cable tie',XY(BAIE),[(22,y-5.8),(22,y+5.8)],d=4.5)
    p.chanfrein('edge of the underside',entre(plan('z',-22),cyl(32)),.8)
    p.avant_gravure(); p.texte('voltage, near the inlet',XY(BAIE),[('12 V',2.6,(8.5,25.2))],.3)
    p.gravure_ronde('outline of the disc',32,.4,[('voltage, along the outline',-42,-11,[('12 V',6,(0,.8)),('11-15 V',3.6,(0,-5.6))]),('side to turn down',0,-9,[('DOWN',5,(0,-2.5))])],why='The engraving follows the outline of the disc'); p.fin()

def passe_cable():
    p=Piece('PW-02','Sintered PA12 (SLS), never PLA or PETG · fixed to the flange, in the middle of the hollow RA shaft that turns')
    d=p.cote('tube_diameter',16,'Outer diameter of the tube'); b=p.cote('bore',13.2,'Passage for the wires and the MR30 plug'); L=p.cote('length',66.5,'Total length')
    p.pad('plate',XY(),rond(44.4),2,why='Keeps the wires in their groove'); p.tour('tube and its foot',XZ(),poly([(12,0),(12,2),(8.5,2),(d/2,20),(d/2,L),(4,L),(4,0)],[0,0,1,0,0,0,0]),why='Fillet of 1 mm and foot of 17 mm: this is where the tube would break')
    p.cut('bore',XY(L),rond(b),why='The MR30 plug (11.90 mm) goes through already soldered'); p.trous('six M3 countersunk screws',XY(2),VIS_GUIDE,d=3.4,fraise=6)
    p.cut('notch for the flag of the Homing kit',PL((-12,0,66.5),(-1,0,0),(0,-1,0)),rect(1.9,6.8),12,why='The RA flag of the Homing kit fits on it, without opening the flange again')
    p.conge('edges of the bore',union(entre(plan('z',66.5),cyl(6.6)),entre(plan('z',0),cyl(6.6))),.6,why='The wires slide on it')
    en=lambda q:q.BoundBox.ZMin>60 and (plan('y',.95)(q) or plan('y',-.95)(q) or plan('z',63.1)(q)); p.conge('edges of the notch',entre(en,lambda q:not en(q)),.4,why='No sharp edge on the side of the wires'); p.fin()

def couvercle():
    p=Piece('PW-03','Printed ASA or PA12 · also closes the inlet fuse box')
    p.pad('cover',XY(),decale(feuillure(),-.2),2,why='0.2 mm of clearance all around in the rebate'); p.pad('tab for the inlet',XY(2),rect(2.6,15.6,(FRONT-1.4,37)),5.3,down=True,why='Closes the notch above the inlet')
    p.pad('rear tab',XY(),poly([(-28,30.2),(-31.8,30.2),(-31.8,33),(-31.1,37.3),(-28,37.3)]),2,why='Closes the rear notch and holds the roof of the box'); p.trous('two M3 countersunk screws',XY(2),VIS_COUVERCLE,d=3.3,fraise=6); p.fin()

CONT=[(-28,1.7),(-51.1,1.7),(-51.1,18.5),(-47.2,27),(-42.3,34),(-38.2,38.6),(-28,38.6)]; CONT_R=[0,.8,1.5,3,3,2,0]; B,H,F=-18.6,-2.1,1.7; CAPOT=(-33.4,-8.6)
def empreinte(g): return poly([(-32-g,0),(0,0),(0,53.3+g),(-32-g,53.3+g)],[0,0,0,22+g])+rond(64+2*g)
def tour_(g): return poly(CONT,CONT_R)-empreinte(g)
def boitier_fusible():
    p=Piece('PW-04','Printed ASA or PA12, never PETG (it gets hot) · against the inlet housing of the flange'); X=lambda x:PL((x,0,0),(-1,0,0),(0,-1,0))
    p.pad('body',XY(B),tour_(.1),H-B,why='0.1 mm of clearance against the flange')
    p.pad('front face',XY(B+F),rect(15,3.4,(-41.9,1.2)),H-.1-B-F,why='Holds the fuse holder when the fuse is pulled')
    p.pad('cheek against the disc',XY(B),poly([(-35,-6.7),(-34.2,-6.25),(-28,-6.25),(-28,1.6),(-35,1.6)])-empreinte(.1),-.5-B,why='Carries the front screw and the hinge'); p.pad('reinforced upright',YZ(-49.4),poly([(0,-16.9),(-.5,-16.6),(-1,-16.1),(-1,-2.2),(0,-2.2)]),2.6,why='It would break first when the box is pulled outwards')
    p.cut('recess for the board',XY(H),rect(16.5,9.6,(-41.1,7.7)),H-B-F)
    ch=(((decale(tour_(.1),-1.7)&poly([(-20,12),(-60,12),(-60,60),(-20,60)]))-poly([(-34.3,0),(-20,0),(-20,22.8),(-34.3,22.8)]))-poly([(-60,0),(-47.8,0),(-47.8,15),(-60,15)])); p.cut('wire chamber',XY(H),ch,H-B-F,why='Two rims stop the board when the fuse is pushed in')
    p.pad('block for the rear screw',XY(B+1),poly([(-42.6,14.3),(-49.8,14.3),(-49.8,23.1),(-42.6,23.1)])&tour_(.1),11.2,why='The OUT wire passes over it, the IN wire between it and the flange'); p.pad('rib that pinches the IN wire',XY(B+1),rect(4.6,2,(-36.2,18.4)),1.8,why='A pull does not reach the solder joint')
    p.pad('spout in the notch of the flange',XY(-13.85),rect(4.6,7.2,(-30.9,33.75)),7.85,why='No wire touches the metal'); p.cut('opening above the spout',XY(H),rect(6.2,7.4,(-31.1,33.75)),3.9); p.cut('passage for the wires in the spout',XY(H),rect(8,5.4,(-31.9,33.75)),10.85)
    p.cut('window for the fuse',XZ(-3),rect(11.6,4.8,(-41,-10),1),14,both=True); p.trous('rear screw M3x20',X(-51.1),[(-18.4,-10.6)],d=3.4,lamage=6.2,prof_lamage=3.6,why='Head at the bottom of a well, out of reach of the wires'); p.trous('front screw M3x8',X(-35),[(3.3,-8)],d=3.4,fraise=6,why='Under the cap')
    p.cut('passage for the head and the screwdriver',X(-45),rond(7,(3.3,-8)),10); p.cut('access for the screwdriver',X(-45),rond(6,(3.3,-8)),10,up=True); p.trous('flared hole against the flange',YZ(-31.9),[(-3.3,-8)],d=3.4,fraise=5.4,why='A sharp rim would tear first')
    p.pad('hinge of the cap',XY(B),rond(4.2,CAPOT)+poly([(-35,-6),(-35.4,-8.6),(-31.5,-8.6),(-32,-6)]),8.9,why='The cap turns towards the disc: open or closed, it stays within the 55 mm radius'); p.cut('hole for the pivot',XY(-9.7),rond(1.7,CAPOT),7)
    p.cut('latch notch of the cap',XY(-5),poly([(-49.5,.3),(-48.7,.3),(-48.2,.7),(-48.2,1.2),(-48.7,1.7),(-49.5,1.7)]),10); p.cut('three holes for water and air',XY(B),[rond(2.5,(-34.6,4.4)),rond(2.5,(-47.6,4.4)),rond(2.5,(-35.4,25))],6,both=True,why='Facing down and far from the solder joints')
    p.avant_gravure(); p.texte('instruction',PL((-51.1,2.2,-10.35),(-1,0,0),(0,0,1)),[('15 A MAX',2.4,(0,8.4)),('UNPLUG',2.7,(0,4.4)),('FIRST',2.7,(0,.6))],.4); p.fin()

def toit():
    p=Piece('PW-05','Printed ASA or PA12 · goes in from the top, held by the rear screw and the connector cover')
    p.pad('roof',XY(H),(poly(CONT,CONT_R)-poly([(-32.15,0),(0,0),(0,53.45),(-32.15,53.45)],[0,0,0,22.15]))-rond(64.3),1.6); p.pad('support pad on the board',XY(H),rect(16,8.9,(-41.1,7.55)),1,down=True,why='Keeps the board at the bottom of its recess')
    p.pad('pillar for the rear screw',XY(H),rect(8,8.6,(-38.5,18.4)),11.1,down=True,why='Between the two wires'); p.pad('rib that pinches the OUT wire',XY(H),rect(6.3,2,(-45.15,18.4)),1.7,down=True,why='A pull does not reach the solder joint')
    p.pad('filler above the wires',XY(-5.85),rect(1.9,7,(-33.15,33.75)),3.95); p.pad('tab in the notch of the flange',XY(-5.85),rect(3.8,7,(-30.6,33.75)),3.05); p.trous('rear screw M3x20',PL((-42.5,0,0),(-1,0,0),(0,-1,0)),[(-18.4,-10.6)],d=3.4); p.fin()

def capot():
    p=Piece('PW-06','Printed ASA or PA12 · turns on the hinge of the box, opens with the thumb'); h=CAPOT; D1,D2,b=-.5,-18.6,1.5
    p.pad('front plate',XY(D2),poly([(-51.1,-9.3),(-35.8,-9.3),(-35.8,-7.3),(-51.1,-7.3)],[1.2,0,0,0]),D1-D2); p.pad('upper cheek',XY(D1),poly([(-51.1,-9.3),(-35.3,-9.3),(-35.3,b),(-51.1,b)],[1.2,0,0,.5]),1.5,down=True)
    p.pad('lower cheek',XY(D2),poly([(-51.1,-9.3),(-35.8,-9.3),(-35.8,-7.3),(-35.3,-6.8),(-35.3,b),(-51.1,b)],[1.2,0,0,0,0,.5]),1.5); p.pad('flank',XY(D2),poly([(-51.1,-8.5),(-49.6,-8.5),(-49.6,b),(-51.1,b)],[0,0,0,.5]),D1-D2)
    p.cut('two slots of the spring tab',YZ(-49),rep(rect(8.6,.6,(-2.6,0)),[(0,-13.6),(0,-5.6)]),3); p.pad('bump for the latch notch',XY(-13.1),poly([(-50,.3),(-49.6,.3),(-48.45,.8),(-48.45,1),(-49.6,1.5),(-50,1.5)]),7,why='Pushes 0.45 mm on the way past: this is what keeps the cap closed')
    p.pad('lip for the thumb',XY(D2),poly([(-49.9,-9.3),(-51.2,-10.6),(-53.1,-10.6),(-53.6,-10.1),(-53.6,-8),(-52.4,-8),(-51.1,-6.7),(-50.3,-6.7),(-50.3,-9)]),D1-D2,why='Opens even with gloves on; 45° foot, printable without support')
    p.pad('hub of the hinge',XY(-9.5),rond(4.2,h)+poly([(-37,-9.3),(-33.4,-10.4),(-33.4,-6.8),(-37,-7.3)]),6.8); p.cut('hole for the hinge pin',XY(-2.7),rond(2.2,h),7); p.cut('water drain',XY(D2),rond(2.5,(-37.6,-4.4)),5,both=True,why='At the lowest point in use')
    p.avant_gravure(); p.texte('instruction',PL((-36.8,-9.3,-9.55),(0,-1,0),(0,0,1)),[('FIRST',3,(0,.2)),('UNPLUG',3,(0,4.4)),('15 A MAX',3,(0,8.6))],.4); p.fin()

def isolant():
    p=Piece('PW-12','Polyester 0.25 mm, to be cut out · glued in the bottom plate, facing the fuses'); e=p.cote('thickness',.25,'Thickness of the sheet'); p.pad('sheet',XY(),rect(45,40.5,(21,19.5),2),e); p.fin()

TROUS=[(4.2,34.4),(38,33.4)]; ENT=(11.33,37.09)
def berceau(mince=False):
    n='HEMY Power - Fuse board cradle'+(' 11 mm' if mince else ''); p=Piece('PW-08' if mince else 'PW-07','Printed ASA · holds the board behind the bottom plate, without any screw or hole in the mount')
    fond,ap,ht,voile=(1.5,3.3,10.9,.5) if mince else (.8,3.2,11,.8); haut=p.cote('height',ht,'Total thickness, from the DEC motor to the bottom plate'); des=ap+1.6; face=des+.25; som,pied,bas=40.2,1.6,-39.9; u=42
    p.pad('insulating bottom',XY(),rect(45.2,41.8,(21,19.3)),fond,why='Insulates the board from the DEC motor')
    if mince:
        P=[poly([(1.2,5.8),(5.6,5.8),(5.6,28.4),(1.2,28.4)],.8)]+rep(rect(12.2,4.4,(0,8.9),.8),[(14,0),(32.1,0)])+rep(rect(11.6,3.8,(0,19.1),.8),[(14,0),(32.1,0)])+rep(rect(4.2,9.2,(0,32),.8),[(10.8,0),(24.2,0)])
        p.pad('rim that carries the board',XY(),[rect(45.2,41.8,(21,19.3))]+P,ap,why='A pocket behind each group of solder joints: wires, fuse holders, module U1')
    else: p.pad('rim that carries the board',XY(),poly([(-1.6,-1.6),(43.6,-1.6),(43.6,som),(40.8,som),(40.8,1.2),(1.2,1.2),(1.2,som),(-1.6,som)]),ap,why='Leaves 2.4 mm for the solder joints')
    p.pad('base under the fuses',XY(),rect(u,6,(21,3)),ap,why='Stiffens the root of the legs; no solder joint under the board in this strip')
    p.pad('low wall at the bottom',XY(),rect(45.2,1.4,(21,-.9)),des); p.pad('low wall on the left',XY(),rect(1.4,41.8,(-.9,19.3)),des,why='Flush with the board: the wires pass over it')
    p.pad('high walls',XY(),[rect(1.4,41.8,(42.9,19.3)),rect(1.4,11.7,(-.9,34.35))],haut); p.cut('relieved corner',XY(),poly([(-3,33.9),(-1.6,33.9),(-1,34.5),(-1,som+1),(-3,som+1)]),30,both=True,why='The main board is only 0.41 mm from the wall')
    p.pad('heel of the two lips',XY(),[rect(2.6,1.4,(6.5,-.9)),rect(5.4,1.4,(23,-.9))],face+.8); p.pad('two lower lips',XY(face),[rect(2.6,2.6,(6.5,-.3)),rect(5.4,2.6,(23,-.3))],.8,why='The board goes in from the front, then two screws hold it at the top')
    z=6.8; w='In front of the brake support, which ends at x = 44.9 in the mount'
    p.pad('right leg',XY(z),poly([(38.6,-.3),(42.2,-.3),(42.2,10),(43.6,10),(43.6,-20),(41.9,-22.5),(41.9,bas),(32.3,bas),(32.3,-22.5),(38.6,-14)]),haut-z,why=w); p.pad('crossbar between the legs',XY(z),poly([(14,-20),(43,-20),(43,-11.5),(21,-11.5)]),haut-z,why='The two legs work together'); p.pad('centre leg',XY(z),poly([(20.3,-.2),(25.7,-.2),(25.7,-9),(16.1,-22),(16.1,bas),(6.5,bas),(6.5,-25),(20.3,-9)]),haut-z,why=w)
    g=(-13.9,4.9) if mince else (-13.8,4.8); p.pad('centre gusset',YZ(20.3),poly([(-.2,0),(-.2,haut),(-20,haut),(-20,6.8),(-15.8,6.8),g,(-1.6,g[1]),(-1.6,0)]),5.4); p.pad('right gusset',YZ(38.6),poly([(-.3,0),(-.3,haut),(-15,haut),(-15,6.8),(-10.5,6.8),(-9,5.3),(-9,0)]),5)
    p.pad('counter-leg, base',XY(),rect(5.8,12,(11.1,-7)),4.2,why='Behind F1, between the brake and the wires'); p.pad('counter-leg, upright',XY(),rect(5.8,3.6,(11.1,-11.2)),haut); p.pad('counter-leg, link',XY(4.9),rect(13.8,3.6,(15.1,-11.2)),haut-4.9)
    p.pad('cheeks of the left fork',YZ(6.5),poly([(bas,-.9),(-37.2,-.9),(-29.5,6.8),(-29.5,8),(bas,8)]),9.6); p.pad('cheeks of the right fork',YZ(32.3),poly([(bas,-.9),(-30.2,-.9),(-22.5,6.8),(-22.5,8),(bas,8)]),9.6)
    p.cut('grooves for the spacers',XY(6.35),rep(rect(5.95,30,(0,-33)),[(ENT[0],0),(ENT[1],0)]),5.95,why='The forks straddle the brass spacers of the mount'); p.cut('narrower entries of the forks',XY(6.35),rep(rect(5.5,30,(0,-33)),[(ENT[0],0),(ENT[1],0)]),10,why='The fork clips lightly behind the spacer')
    if not mince: p.pad('two screw posts',XY(),rep(rect(7.8,7.8,r=1.05),TROUS),ap)
    p.cut('seats of the M3 square nuts',XY(ap-voile),rep(rect(5.7,5.7),TROUS),ap-voile,why='DIN 562 nuts, fitted from the back; the web stays between the nut and the board'); p.trous('two M3 screws of the board',PL((0,0,0),(0,0,-1),(1,0,0)),[(a,-b) for a,b in TROUS],d=3.4)
    p.pad('lug for the wire guard',XY(),rect(8.6,12.2,(4.7,-7.1)),2.4)
    if mince: p.cut('hollow for the 40 mm motor',XY(.95),poly([(-9,-.35),(15,-.35),(17,-2.6),(36.4,-2.6),(38.4,-.35),(51,-.35),(51,60),(-9,60)]),2,why='With the 166 mm belt, the motor is turned by 3.97° and its corner goes lower')
    p.cut('two M3 screws of the wire guard',XY(2.4),rep(rond(3.4),[(3.4,-4.5),(3.4,-10.4)]),2.4); p.cut('cut corner for the brake wires',XZ(13.2),poly([(11,-.1),(14.1,-.1),(14.1,3.1),(14,3),(11,0)]),11.6,why='The two yellow wires of the brake pass here')
    T=PL((43.6,20,0),(1,0,0),(0,1,0)); w='Flush with the edge of the lateral plate when the cradle is pulled out by 10 mm'; p.cut('mounting line',T,rect(34,.5,(0,3.3)),.4,why=w); p.avant_gravure(); p.texte('mark of the line',T,[('10 mm',4,(0,5.2))],.4); p.texte('number of the cradle',XY(haut),[('11' if mince else '12',5.6,(32,-18.5))],.4,why='There are two cradles, depending on the length of the DEC motor'); p.fin()
def berceau_12(): berceau()
def berceau_11(): berceau(True)

def garde_fils():
    p=Piece('PW-09','ASA printed upright, without support · keeps the wires away from the brake'); L=p.cote('reach',31,'Length of the guard')
    p.pad('base',XY(-.1),rect(8,15.7,(4.4,-8.25)),2.4,down=True); p.pad('guard',XY(-.1),rect(2,15.7,(7.4,-8.25)),L,down=True,why='Closes the passage between the brake support and the DEC motor'); p.cut('two M3 screws',XY(-.1),rep(rond(3.4),[(3.4,-4.5),(3.4,-10.4)]))
    p.cut('four rows of slots for cable ties',YZ(8.4),rep(rect(1.8,3.2),[(-2.6,-27),(-11.9,-27),(-2.6,-21),(-11.9,-21),(-2.6,-15),(-11.9,-15),(-7.2,-9),(-11.9,-9)]),2,why='2.5 mm cable ties; the last row holds the connectors'); p.cut('hollow for the head of the brake screw',XY(-.1),rect(.4,3.6,(8.2,-14.3)),why='Without it, only 0.18 mm would be left')
    A=union(pres((6.4,-.4,-15),(6.4,-16.1,-15)),entre(plan('z',-31.1),tout)); Q=pres((.4,-8,-2.5),(.4,-.4,-1.3),(.4,-16.1,-1.3),(3,-.4,-2.5),(3,-16.1,-2.5))
    p.chanfrein('edges of the base',Q,.5); p.chanfrein('edges where the wires slide',A,.5)
    p.chanfrein('mouths of the slots',entre(plan('x',6.4),lambda q:q.BoundBox.XLength>.3 and q.BoundBox.YLength<3.3 and q.BoundBox.ZLength<3.3 and not plan('z',-31.1)(q)),.5)
    p.avant_gravure(); p.texte('numbers of the slots',PL((6.4,0,0),(-1,0,0),(0,0,1)),[('1',3.6,(-27,-9.05)),('2',3.6,(-21,-9.05)),('3',3.6,(-15,-9.05)),('4',3.2,(-9,-4.95))],.3,why='A cable tie in the wrong place leaves a wire 0.3 mm from the DEC pulley'); p.fin()

def cale_basse():
    p=Piece('PW-11','3D printed · assembly tool, placed under the two forks of the cradle'); e=p.cote('thickness',2.85,'Thickness of the bar'); d=44.95
    p.pad('bar',XY(32.6),poly([(d,2),(d+17,2),(d+17,4.8),(d+e,4.8),(d+e,43),(d+e-1,44),(d,44)]),7.4); p.cut('hole for the cord',XZ(-2),rond(3,(58.25,36.3)),4,why='Ties the two spacers together'); p.fin()
def cale_haute():
    p=Piece('PW-10','3D printed · assembly tool, between the DEC motor and the cradle'); s=p.cote('output',10,'Travel of the cradle'); e=s+.7; h=40.2; f=11.3
    p.pad('profile',YZ(3),poly([(h-3.3,-e),(h+2.4,-e),(h+2.4,28),(h+.2,28),(h+.2,f+2.4),(h-4.5,f+2.4),(h-4.5,f),(h+.2,f),(h+.2,0),(h-3.3,0)]),28,why='0.7 mm already separate the motor and the cradle: a thickness of 10.7 mm pulls the cradle out by 10.0 mm')
    p.cut('hole for the cord',PL((0,42.6,0),(0,1,0),(1,0,0)),rond(3,(26.5,-23.5)),4,why='Without it, a spacer that has fallen to the bottom of the mount may stay there'); p.avant_gravure(); p.texte('output',PL((0,42.6,0),(0,1,0),(-1,0,0)),[('10 mm',5,(-17,6))],.4); p.fin()
lance([bride,passe_cable,couvercle,boitier_fusible,toit,capot,isolant,berceau_12,berceau_11,garde_fils,cale_basse,cale_haute])
