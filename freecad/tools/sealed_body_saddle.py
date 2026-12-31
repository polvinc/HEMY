"""HEMY v2.1, sealed body: the saddle, its cable tube, its drawer and its cap.
PIECE=selle | tube_dec | tiroir | couvercle | capot   T=100 fc.sh sealed_body_saddle.py     Study: drawn and checked in 3D, never built, never tested.
Axes of all these parts: z = 0 is the flat back of the saddle, on the output ring of the DEC reducer; +z goes to the telescope; x is the axis of the tube; the drawer is at -y. z = -8.5 is the outside face of the DEC plate SB-02.
SB-10 saddle, SB-18 cable tube, SB-21 drawer, SB-22 lid of the drawer, SB-23 cap. They come from the parts SD-01, SD-03, SD-05 and SD-06 of the Saddle kit for the mount v2.0, but they are drawings of their own: the kit does not change, and no part of one fits the other.
Taken as they are from the kit and from the mount v2.0: stop plates SD-02, 12 V board, USB board, clamps A10, knobs C20, springs C22.
What changed against SD-01 rev C: seat at 16 instead of 18; M3x25 instead of M3x30; the front of the metal is at y = -47 and the drawer covers it, so there is no notch in the outline and no drain to mill; one pocket for the drawer and the cables; no thread for accessories; one plain hole for the safety cord, made with the drill of the M5 threads.
Second state, 28 December, evening: the seat goes on 3.5 inside the two bores of the clamps, as on v2.0; the front plate of the drawer has small corners and hides the columns and the ways out of the water; the lid covers the edge of the cap, which is a flat disc.
SB_OUT=<folder> writes there instead of the repository, for a trial."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kitlib import *
OUT=os.environ.get('SB_OUT')
PLACE=App.Placement(App.Matrix(0,0,-1,-62.5, 0,1,0,0, 1,0,0,70)) # from the axes of these parts, and of SD-02, to those of the mount, home position
DROP=App.Placement(V(0,0,-2),App.Rotation())                     # boards, screws and stops of the Saddle kit, in the axes of the saddle: 2 lower than in SD-01
FRAME=-8.5; LIP=2.7; SEAT,BORE=79,64.6                           # outside face of SB-02; lower edge of the collar from that face; seat of the V-ring V-80A; 0.3 clear of the output ring (64.0)
S,TOP,CLAMPED,FLOOR=16.0,30.2,7.5,3.0                            # seat of the Vixen bar; top of the jaws; metal under the heads of the M3x25; floor of the drawer pocket
CLAMP=23.1                                                       # bores of the clamps A10 (23.0), finished size, after blasting and anodising. By calculation 23.2 would load the lips near the clamps 35 % more
FRONT=47.0                                                       # front face of the metal, at -y. The drawer stands 3 in front of it: 50 in all, as before
FOOT,WEB=9.3,1.2                                                 # underside of the foot of the tube, 0.8 over the end of the reducer (8.5); its thickness
CAP,CT,CR=14.4,1.2,30.8                                          # underside of the cap, its thickness (it ends 0.4 under the seat), its radius
TAB,HEAD=12.0,13.9                                               # top of the tabs of the tube, under the posts of the cap; under the button heads of the three M3x10, which end flush with the cap
EDGE=-24.9                                                       # straight edge of the cap, toward the drawer: the lid covers it, like a roof tile
WALL=-23.2                                                       # face of the wall of the lid, between the seat and the drawer, 0.7 from the foot of a Vixen bar
FLAT=29.5                                                        # bottom of the bores of the clamps A10. The seat goes on under the clamps up to there: level up to 29.0, as on the saddle A09 of v2.0, then a chamfer of 0.5 (25.5 in the first state)
WATER=6.5                                                        # top of the two ways out for the water, behind the front plate of the drawer
Q12=[(25.679,8.343),(21.843,15.870),(15.870,21.843),(8.343,25.679),(-8.343,25.679),(-15.870,21.843),(-21.843,15.870),(-25.679,8.343),(-25.679,-8.343),(-21.843,-15.870),(21.843,-15.870),(25.679,-8.343)]
TABS=[(27,0),(0,27),(-27,0)]; DENS={'SB-10':2.81}

def livre(p,c):
    p.doc.License='GPL-3.0'; p.doc.LicenseURL='https://www.gnu.org/licenses/gpl-3.0.html'; p.doc.Comment='HEMY v2.1: study, drawn and checked in 3D, never built or tested'; p.doc.CreatedBy=''; p.doc.LastModifiedBy=''
    f=(OUT.rstrip('/')+'/'+codes.simple(codes.label(c))+'.step') if OUT else STEPS+codes.publie(c)
    if OUT: p.out=OUT.rstrip('/')+'/'+codes.simple(codes.label(c))+'.FCStd'
    s=p.body.Shape; p.bad+=[f'{len(s.Solids)} solids'] if len(s.Solids)!=1 else []; p.bad+=[] if s.isValid() else ['not valid']; p.grave=True; p.fin()
    os.makedirs(os.path.dirname(f),exist_ok=True); nom=codes.simple(codes.label(c)); o=p.doc.addObject('Part::Feature','x'); o.Label=nom; o.Shape=p.body.Shape.Solids[0]; import Import; Import.export([o],f); p.doc.removeObject(o.Name)
    t=open(f,encoding='utf-8').read(); t=re.sub(r"FILE_NAME\(.*?\);",f"FILE_NAME('{nom}','2000-01-01T00:00:00',('Author'),('Open CASCADE'),'Open CASCADE STEP processor','Open CASCADE','Unknown');",t,count=1,flags=re.S); open(f,'w',encoding='utf-8').write(t)
    b=s.optimalBoundingBox(False,False); print(f'    {b.XLength:.2f} x {b.YLength:.2f} x {b.ZLength:.2f} | {s.Volume/1000:.2f} cm3, {s.Volume/1000*DENS.get(c,1.0):.1f} g | {len(s.Faces)} faces',flush=True)

def selle():
    """Three sides: from the telescope side nearly everything, from the +y side the two bores of the clamps, their ends and their threads, from the back the flat face and the collar. The front and the two ends have nothing."""
    p=Piece('SB-10','Aluminium 7075-T6 only, machined')
    L=p.cote('length',120,'Length along the axis of the tube'); v=p.cote('seat_height',S,'Height of the Vixen seat over the flat back'); f=p.cote('pocket_floor',FLOOR,'Floor of the pocket of the drawer and of the cables'); t=p.cote('clamped',CLAMPED,'Metal under the heads of the M3x25 screws'); E=p.cote('clamps_spacing',72,'Distance between the two clamps'); CL=p.cote('clamps_bore',CLAMP,'Bores of the two moving clamps')
    l=v+8.5; h=v+14.2; b=L/2; d=50; m=E/2; F=FRONT
    p.pad('Vixen and Losmandy profile',YZ(),poly([(-F,0),(-F,h),(-34.9,h),(-34.9,v+13.003),(-37.5,l),(-20.6,l),(-20.6,v+7.091),(-22.5,v),(25.5,v),(25.5,l),(41.5,l),(41.5,h),(d,h),(d,0)]),L,both=True,why='Seats and jaws of SD-01, 2 nearer to the mount. The front is at 47 from the axis: the drawer covers it')
    p.cut('cut corners',XY(h),[rect(L+40,140),poly([(-b,-F+4),(-b+4,-F),(b-4,-F),(b,-F+4),(b,d-4),(b-4,d),(-b+4,d),(-b,d-4)])],why='Part of the outline. For the hands')
    p.cut('round pocket for the screws of the reducer',XY(h),rond(62.5),h-t,why='One pocket for the 12 screws, the foot of the cable tube and the cap')
    p.cut('bore for the end of the reducer',XY(h),rond(45.1),why='Goes through, same diameter as on v2.0')
    p.cut('pocket for the drawer and the cables',XY(h),rect(66.8,40,(0,-51.5),5)+rect(26,40,(0,-20)),h-f,why='One pocket at one depth, 27.2 deep. Corners of 5 and not 4: an end mill of 8 mm turns in them and does not stop there, open at the front: the drawer closes it. The water leaves over the front edge')
    p.trous('twelve M3x25 screws of the reducer',XY(t),Q12,d=3.4,why='54 mm circle. 6.0 of thread in the reducer, as with the M3x30 on 12.5 of metal')
    p.trous('three M3 screws of the cable tube and of the cap',XY(t),TABS,filet='M3',h=5.5,filet_h=4,fond='Angled',why='Blind: 1.3 of metal left under the tip of the drill. M3x10 button head: 3.6 of thread')
    p.trous('two M3 screws of the drawer',XY(f),[(-29.2,-41.5),(29.2,-41.5)],filet='M3',why='Through. They come out 50.7 from the axis, outside the V-ring')
    p.trous('four M5 screws of the stops',XY(v),[(-54,-15),(-54,15),(54,-15),(54,15)],filet='M5',why='Through')
    p.trous('safety cord',XY(h),[(54,-41)],d=4.2,why='Plain hole, with the drill of the M5 threads. Cord of 3 mm: through the hole and round the corner, to a ring of the telescope, in case both knobs come loose. 67.8 from the axis: outside the V-ring and its cover')
    p.cut('slots above the clamps',XY(h),rep(rect(19.9,30,(0,40)),[(-36,0),(36,0)]),h-(v+6),why='The lips end with an upright edge of 1.2 mm: no knife edge, no chamfer to add')
    K=PL((0,d,0),(0,1,0),(-1,0,0)); two=lambda g:[g(-1),g(1)]
    p.cut('two bores for the moving clamps',K,two(lambda s:rond(CL,(m*s,v+1.45))),d-FLAT,why='Clamps A10 (23.0), 0.1 more than on SD-01 for the anodising. Flat bottom')
    a=v+1.45; q=3.0; o=CL/2-q      # axis of the bore; corners of radius 3, end mill 6 mm, centres on the height of this axis
    p.cut('end of the two bores, over the seat',PL((0,FLAT,0),(0,1,0),(-1,0,0)),two(lambda s:(rond(CL,(m*s,a))&rect(30,20,(m*s,a+10)))+rect(2*o,1.45,(m*s,a-.725))+rond(2*q,(m*s-o,a))+rond(2*q,(m*s+o,a))+fente((m*s,v-5),(m*s,a),8.4)),FLAT-25.5,why='Down to the wall of the Vixen seat, end mill 6 mm. Under the clamp two flats stay, level with the seat: the seat is 3.5 longer there, as on v2.0, and keeps the clamp from turning. The slot in the middle is for the spring; the two corners go 1.5 under the seat, so that the round edges of the clamp never touch')
    p.chanfrein('front edge of the flats',entre(plan('y',FLAT),plan('z',S)),.5,4,why='The clamp comes back on its flat by itself after it was pulled out')
    p.trous('two M6 knobs',PL((0,25.5,0),(0,1,0),(-1,0,0)),two(lambda s:(m*s,v-5)),filet='M6',h=20,filet_h=17,fond='Angled',why='Ordinary M6 thread, as on v2.0')
    p.pad('collar of the V-ring',XY(FRAME+LIP),rond(SEAT)-rond(BORE),-FRAME-LIP,why='Seat of 79 for the V-ring V-80A (78 to 83 allowed), 0.3 clear of the output ring (64.0). Lower edge 2.7 from the frame: over the highest heads of the M3 screws. The heel of the V-ring is nearer: 0.38 from the button heads of the reducer (measured in 3D). The flat back is the shoulder of the V-ring, 8.5 from the frame')
    p.chanfrein('entry of the V-ring',entre(plan('z',FRAME+LIP),cyl(SEAT/2)),.5,1,why='The V-ring slides on without a cut'); livre(p,'SB-10')

def tube_dec():
    """tube of SD-03 rev C, same bore, same length, same notches at its end. Its foot is new: one full disc from 9.3 to 14.4 with one channel for the cables. No rim, no U, no hollow that keeps water"""
    p=Piece('SB-18','Sintered PA12 (SLS) · goes in from the top of the saddle, in the hollow DEC shaft'); f=FOOT; u=f+WEB
    L=p.cote('length',66,'Length under the saddle'); d=p.cote('passage',14,'Inner diameter'); pa_=p.cote('wall',1.2,'Thickness of the tube'); k=p.cote('notch_depth',3.4,'Depth of the notches'); w=p.cote('notch_width',1.9,'Width of the notches'); r=d/2
    p.pad('floor of the foot',XY(f),rond(44.5),WEB,why='Sits in the bore, 0.8 mm above the end of the reducer')
    arm=lambda:[fente((-27,0),(-21,0),8.4)&rond(61.8),fente((27,0),(21,0),8.4)&rond(61.8),fente((0,27),(0,21),8.4)&rond(61.8)]
    p.pad('tube',XY(10),rond(d+pa_*2),L-1,down=True,why='Ends 4 mm past the pulley, with 1.3 mm of air all around')
    p.tour('bore 13 then 14 mm',XZ(),poly([(0,12),(6.5,12),(6.5,4),(r,1),(r,-59),(0,-59)]),cut=True,why='13 at the foot, 14 in the tube, with a cone between the two')
    p.conge('mouth of the channel',entre(plan('z',u),cyl(6.5)),1.6,1,why='The cable sheaths twist here at each turn of DEC')
    way=poly([(-6.5,0),(-6.5,-11),(-10,-17),(-10,-24),(10,-24),(10,-17),(6.5,-11),(6.5,0)],[0,3,3,0,0,3,3,0])
    p.pad('body of the foot, with the channel for the cables',XY(f+.05),rond(44.5)-way-rond(13),CAP-f-.05,why='The cap rests on it. Channel 3.9 high under the cap: the USB cable (3.5 mm at most) and the two 12 V wires (3.0) lie side by side')
    p.pad('three tabs',XY(CLAMPED+.05),[a-rond(45.8) for a in arm()],TAB-CLAMPED-.05,why='On the ledge of the round pocket, between the heads of the M3x25'); p.pad('roots of the three tabs',XY(f),[a-rond(43) for a in arm()],TAB-f); p.chanfrein('lower edge of the tabs',entre(plan('z',CLAMPED+.05),cyl(30.9)),.6,4,why='Clear of the corner that the end mill leaves at the bottom of the round pocket')
    p.conge('foot of the tube',entre(plan('z',f),cyl(8.2)),1.5,1,why='The tube would break there')
    p.trous('three screws M3x10: they hold the cap too',XY(TAB),TABS,d=3.4,why='The heads are in the cap')
    en=lambda q:q.BoundBox.ZMax<-51 and (plan('y',.95)(q) or plan('y',-.95)(q) or plan('z',-51.6)(q)); wd='The DEC flag HM-02 fits on it, without opening the saddle again'
    fd=lambda z:entre(plan('z',-55),cyl(z)); dans=lambda q:not en(q) and not cyl(8.2)(q)
    p.conge('end of the tube, cable side',fd(7),1); p.cut('two notches for the DEC flag',XY(k-L+11),rect(24,w),k+1,why=wd); p.conge('notches, cable side',entre(en,dans),.3); p.conge('notches, outside',entre(cyl(8.2),lambda q:True,lambda m:m.z<-50),.19,why='0.19 and not 0.2 mm: FreeCAD refuses a fillet that takes up the whole width of the edge')
    p.pad('dam of the silicone ring',XY(f),rond(37.4)-rond(35.6),.4,down=True,why='Keeps the silicone away from the shaft, which turns 100 times faster'); livre(p,'SB-18')

def capot():
    """flat disc: closes the central hole, the foot of the tube, the cables and the twelve screws, 0.4 under the seat. The lid of the drawer covers its straight edge"""
    p=Piece('SB-23','Sintered PA12 (SLS), with the cable tube, or printed ASA'); top=CAP+CT
    p.pad('disc',XY(CAP),rond(2*CR)&rect(80,60,(0,EDGE+30)),CT,why='0.45 clear of the pocket all round, so that water goes under it and leaves by the drawer pocket')
    p.pad('three posts',XY(TAB),[rect(14,9.8,(29.5,0))&rond(2*CR),rect(14,9.8,(-29.5,0))&rond(2*CR),rect(9.8,14,(0,29.5))&rond(2*CR)],CAP-TAB,why='On the tabs of the cable tube')
    p.cut('open slots over the three screw heads',XY(top),[rect(14,7.4,(30.6,0)),rect(14,7.4,(-30.6,0)),rect(7.4,14,(0,30.6))],top-HEAD,why='Open at the edge: no cup. 1.9 of plastic under the heads')
    p.trous('three screws M3x10, button head',XY(HEAD),TABS,d=3.4,why='They hold the cap and the cable tube together on the saddle, hex key 2'); livre(p,'SB-23')

def tiroir():
    p=Piece('SB-21','Printed PETG, ASA or PA12 · goes in the saddle from the top, the connectors can be changed without removing the saddle'); F=XZ(50); g=2.9; W=72.4; H=23.1; c=3.0
    p.pad('front plate',F,poly([(-W/2+c,.3),(W/2-c,.3),(W/2,.3+c),(W/2,H),(-W/2,H),(-W/2,.3+c)]),g,down=True,why='In front of the metal, 2.8 wider than the pocket on both sides: it takes the push of the plugs and hides the two columns. Four small corners of 3 with the lid')
    p.pad('reinforcement behind the USB connector',XZ(47.2),rect(50.8,6.6,(0,17.5),2),1.6,down=True,why='Thick skin for the USB locking screws')
    p.pad('shelf, wide part',XY(13.8),rect(50.8,15.4,(0,-39.5)),2.6,why='The 12 V board below, the USB board above'); p.pad('shelf, back',XY(13.8),rect(25.4,22,(0,-36.2)),2.6)
    p.pad('two flanks',XY(5),rep(rect(1.3,15.4,(0,-39.5)),[(-24.75,0),(24.75,0)]),14,why='They guide the drawer in its recess')
    p.cut('XT60 inlet',F,rect(17,9.8,(-14,8),1.5),4.6); p.cut('two round connectors, plug',F,rep(rond(11.8),[(3,7.2),(16,7.2)]),1.6); p.cut('two round connectors, body',F,rep(rect(10.6,9.6,(0,7.7)),[(3,0),(16,0)]),4.6)
    p.cut('USB-C slot',F,rect(9.6,4,(0,19.13),1.95),4.6); p.cut('recess for the USB connector',XZ(48.8),rect(10.9,4.9,(0,18.75)),3.4,why='Behind a 1.2 mm skin'); p.trous('USB locking',F,[(-7.5,19.13),(7.5,19.13)],d=2.2,h=4.6,lamage=3.1,prof_lamage=2.8)
    w='Hollow around the soldered legs: some plastic stays between the 12 V and the USB'
    p.cut('hollows for the XT60 pins',XY(15),[rect(4.4,5.4,(-17.6,-33.85)),rect(4.4,4.4,(-10.4,-34.35))],1.2,why=w); p.cut('hollows for the XT60 lugs',XY(15),rep(rect(2.2,3.2,(0,-40.35)),[(-20.75,0),(-7.25,0)]),1.2,why=w)
    p.cut('hollows for the shields',XY(15.4),rep(rect(2.2,3.8,(0,-43.3)),[(-1.5,0),(7.5,0),(11.5,0),(20.5,0)]),1.6,why=w); p.cut('hollows for the ground contacts',XY(15.4),rep(rect(3.6,2.2,(0,-42.3)),[(3,0),(16,0)]),1.6,why=w); p.cut('hollows for the contacts',XY(15.4),rep(rect(4.4,2.4,(0,-36.3)),[(3,0),(16,0)]),1.6,why=w); p.cut('hollow for the 12 V wires',XY(15.4),rect(9.2,3.5,(2.7,-31.1)),1.6,why=w)
    p.cut('two locating pins of the round connectors',XY(14.4),rep(rond(2.2),[(3,-45.3),(16,-45.3)]),.6); p.cut('hollow for the USB solder joints',XY(16.4),rect(2.6,10,(-10.4,-36)),.5)
    p.trous('two M2 screws of the boards',XY(16.4),[(-4,-33),(10,-33)],d=2.3,why='They hold the two boards and the shelf together'); p.cut('passage for the five USB wires',XY(16.4),rect(5.1,4.8,(-9.15,-30.7),.5),2.6); p.cut('two slots for the cable clamp',XY(16.4),rep(rect(1.8,2.7,(0,-27.55)),[(-4.7,0),(9.2,0)]),2.6,why='A 2.5 mm cable tie clamps the USB cable under the shelf'); p.cut('bed of the USB cable',XY(14.3),rect(13.6,4.8,(.95,-27.2)),.5,why='The cable comes straight out of the foot of the tube')
    p.pad('two columns',XY(FLOOR),rep(rect(8.3,10.2,(0,-42.4)),[(-29.05,0),(29.05,0)]),17.5,why='They stand on the floor of the pocket. The two screws of the lid go through them'); p.cut('two M3x25 screws',XY(21),rep(rond(3.4,(0,-41.5)),[(-29.2,0),(29.2,0)]),20)
    p.cut('two channels for the water in the back of the front plate',XZ(48.7),[rect(7.4,WATER+1,(s*28.3,(WATER-1)/2))+rect(2.4,13,(s*26.4,11.5)) for s in(-1,1)],1.65,why='The water of the pocket goes down behind the plate and leaves under its lower edge. Not seen from the front nor from the sides. The narrow part comes from the room of the USB board')
    p.cut('two openings beside the USB board',XZ(48.7),rep(rect(4.0,5.0,(0,18.9)),[(-25.6,0),(25.6,0)]),3.3,why='Drawer down, the room of the USB board empties into the two channels')
    way=lambda s:rect(9.5,1.8,(s*28.65,-46.25))+rect(1.3,10.4,(s*32.75,-41.9))
    p.cut('two ways to the channels, in front of the columns and beside them',XY(WATER),[way(-1),way(1)],WATER,why='From the back of the pocket to the channels. No lower edge of the columns rubs on the metal')
    p.cut('mark + (bar)',F,rect(2.4,.8,(-24.4,8)),.4); p.cut('mark + (upright)',F,rect(.8,2.4,(-24.4,8)),.4); p.cut('mark -',F,rect(1.5,.8,(-4.2,8)),.4)
    p.texte('markings',F,[('12 V',3,(-14,14)),('5.5 x 2.1',2.6,(17.7,18.6)),('4 A max',2.6,(17.7,14.4))],.4,police=ARIAL); livre(p,'SB-21')

def couvercle():
    p=Piece('SB-22','Printed PETG, ASA or PA12, as the drawer · closes the pocket of the drawer and holds the drawer'); H=TOP-.1; W=72.4; seat=25.2
    p.pad('front, in the pocket',XY(23.2),rect(66.4,11.8,(0,-44.1)),H-23.2,why='Same height as the jaws, 0.7 mm behind the Losmandy bar')
    p.pad('front plate',XZ(50),poly([(-W/2,23.2),(W/2,23.2),(W/2,H-3),(W/2-3,H),(-W/2+3,H),(-W/2,H-3)]),2.9,down=True,why='Goes on with the front plate of the drawer')
    p.pad('back',XY(21.6),rect(66.4,17,(0,-40.2),5.5)&rect(80,6.2,(0,-34.9)),2.5,why='0.4 mm below the Losmandy bar')
    p.pad('tongue above the cables',XY(21.6),rect(25.6,32.8+WALL,(0,(-32.8+WALL)/2))+(rond(2*CR)&rect(37.4,5,(0,WALL-2.5))),2.5,why='0.4 under a Losmandy bar')
    p.pad('wall between the seat and the drawer',XY(16.65),rond(2*CR)&rect(37.4,2.8,(0,WALL-1.4)),21.65-16.65,why='Ends 0.25 over the shelf of the drawer. 0.7 from the foot of a Vixen bar')
    p.pad('foot of the wall, over the edge of the cap',XY(CAP+CT+.25),rond(2*CR)&rect(37.4,WALL-EDGE,(0,(WALL+EDGE)/2)),16.7-CAP-CT-.25,why='Covers the edge of the cap like a roof tile: the lid comes off alone, and the cap after it')
    p.pad('slope under the tongue',YZ(),poly([(-25.9,17.5),(-25.9,22),(-30.4,22)]),25.2,both=True,why='45 degrees: the lid can be printed on its front plate without support. Clear of the cable tie and of the nuts')
    p.pad('two feet',XY(20.6),rep(rect(8,9.0,(0,-42.5)),[(-29.1,0),(29.1,0)]),5,why='On the columns of the drawer'); p.trous('two M3x25 screws',XY(H),[(-29.2,-41.5),(29.2,-41.5)],d=3.4,lamage=5.9,prof_lamage=H-seat,why='They go through the lid and the drawer, into the saddle. The tip stops 0.2 before the back')
    p.cut('open slots behind the two screw heads',XY(H),rep(rect(5.9,5,(0,-39)),[(-29.2,0),(29.2,0)]),H-seat,why='Open at the back: no cup')
    p.cut('two hollows over the tips of the M2x10 screws',XY(21.6),rep(rond(5),[(-4,-33),(10,-33)]),1.3,up=True,why='The two boards are held by the M2x10 of the brake: their tips stand 0.6 higher than the underside of the lid. 1.2 of plastic is left')
    w='Balancing ruler: the position of the tube can be found again from one night to the next'
    p.cut('ruler, short lines',XY(H),rep(rect(.6,3,(0,-48)),[(x,0) for x in(-25,-15,-5,5,15,25)]),.4,why=w); p.cut('ruler, long lines',XY(H),rep(rect(.8,5.5,(0,-46.75)),[(x,0) for x in(-20,-10,0,10,20)]),.4,why=w); p.cut('ruler, zero mark',XY(H),poly([(-1.8,-39.6),(1.8,-39.6),(0,-41.4)]),.4,why=w); livre(p,'SB-22')

lance([selle,tube_dec,tiroir,couvercle,capot])
