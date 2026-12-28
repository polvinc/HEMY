"""Saddle kit. PIECE=... freecadcmd kit_saddle.py"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kitlib import *

def platine():
    """Everything is milled from the top (telescope side), except the two bores of the clamps and their threads, from the back. The bottom is one flat face, the front and the two ends have nothing."""
    p=Piece('SD-01','Aluminium 7075-T6, machined · replaces the v2.0 saddle')
    L=p.cote('length',120,'Length along the axis of the tube'); W=p.cote('width',100,'Width between the two edges'); v=p.cote('seat_height',18,'Height of the Vixen seat'); f=p.cote('pocket_floor',5,'Height of the floor of the drawer pocket and of the cable channel'); t=p.cote('clamped',12.5,'Metal under the heads of the M3x30 screws, as on v2.0'); E=p.cote('clamps_spacing',72,'Distance between the two clamps')
    l=v+8.5; h=v+14.2; d=W/2; b=L/2; m=E/2
    p.pad('Vixen and Losmandy profile',YZ(),poly([(-d,0),(-d,h),(-34.9,h),(-34.9,31.003),(-37.5,l),(-20.6,l),(-20.6,25.091),(-22.5,v),(25.5,v),(25.5,l),(41.5,l),(41.5,h),(d,h),(d,0)]),L,both=True,why='Seats and jaws at the same places as before. The two sharp edges of the jaws are cut upright, by the same end mill as the seats')
    B,D_=b,d; p.cut('cut corners',XY(h),[rect(L+40,W+40),poly([(-B,-D_+4),(-B+4,-D_),(B-4,-D_),(B,-D_+4),(B,D_-4),(B-4,D_),(-B+4,D_),(-B,D_-4)])],why='They stay in the circle that the knobs already sweep')
    p.cut('round pocket for the screws of the reducer',XY(h),rond(62.5),h-t,why='One pocket instead of 12 counterbores. It also leaves two supports far apart for the bar: no more relief to mill')
    p.cut('bore for the end of the reducer',XY(h),rond(45.1),why='Goes through, same diameter as on v2.0')
    q=[(25.679,8.343),(21.843,15.870),(15.870,21.843),(8.343,25.679),(-8.343,25.679),(-15.870,21.843),(-21.843,15.870),(-25.679,8.343),(-25.679,-8.343),(-21.843,-15.870),(21.843,-15.870),(25.679,-8.343)]
    p.trous('twelve M3x30 screws of the reducer',XY(t),q,d=3.4,why='54 mm circle; 12.5 mm clamped as in v2.0')
    p.cut('channel for the cables',XY(h),rect(26,40,(0,-20)),h-f,why='Open at the top: the cable tube, the cables and the drawer all go in from above')
    p.cut('pocket for the drawer',XY(h),rect(66.8,40,(0,-51.5),4),h-f,why='From the top, end mill Ø8. The front stays closed by the drawer and by its lid')
    p.cut('notch for the front plate of the drawer',XY(h),rect(66.8,20,(0,-57),4),why='Part of the outline')
    K=PL((0,d,0),(0,1,0),(-1,0,0)); two=lambda g:[g(-1),g(1)]
    p.cut('two bores for the moving clamps',K,two(lambda s:rond(23.1,(m*s,v+1.45))),d-25.5,why='Clamps, M6 knobs and springs of v2.0 reused. One flat-bottomed bore, down to the wall of the Vixen seat: no more small corner to finish with an end mill Ø4, no more seat for the spring')
    p.trous('two M6 knobs',PL((0,25.5,0),(0,1,0),(-1,0,0)),two(lambda s:(m*s,13)),filet='M6',h=20,filet_h=17,fond='Angled',why='Ordinary M6 thread, as on v2.0')
    p.cut('slots above the clamps',XY(h),rep(rect(19.9,30,(0,40)),[(-36,0),(36,0)]),h-24,why='The lips end with an upright edge of 1.2 mm: no knife edge, no chamfer to add')
    p.trous('three M3 screws of the cable tube',XY(t),[(27,0),(0,27),(-27,0)],filet='M3',h=8,filet_h=6.5,fond='Angled',why='Between the heads of the M3x30')
    p.trous('two M3 screws of the drawer',XY(f),[(-29.2,-41.5),(29.2,-41.5)],filet='M3',why='Through')
    p.trous('four M5 screws of the stops',XY(v),[(-54,-15),(-54,15),(54,-15),(54,15)],filet='M5',why='Through')
    p.trous('four M5 threads for accessories',XY(h),[(-54,-43),(-42,-43),(42,-43),(54,-43)],filet='M5',h=14,filet_h=12,fond='Angled',why='From above, 12 mm apart. The v2.0 saddle has them on its front')
    p.trous('safety cord',XY(h),[(0,45.75)],d=5,why='A cord to the tube rings, in case both knobs come loose'); p.fin()

def _socle(p):
    """foot of the cable tube: a disc in the bore, and three tabs on the ledge of the round pocket, between the heads of the M3x30"""
    p.pad('foot in the bore',XY(9.3),rond(44.5),1.7,why='Sits in the bore, 0.8 mm above the end of the shaft')
    p.pad('rim',XY(9.3),rond(44.5)-rond(39.6),5.7); p.pad('three tabs',XY(12.55),[fente((-27,0),(-21,0),8.4),fente((27,0),(21,0),8.4),fente((0,27),(0,21),8.4)],2.45,why='On the ledge, screwed from above')
    p.cut('three M3 countersunk screws',XY(15),[rond(3.4,(27,0)),rond(3.4,(0,27)),rond(3.4,(-27,0))],3)
    p.cut('gate for the cables in the rim',XY(16),rect(20,14,(0,-20.2)),5,why='The USB cable (4.7 mm) and the two 12 V wires pass there side by side')
def cheminee():
    p=Piece('SD-03','Sintered PA12 (SLS) · goes in from the top of the saddle, in the hollow DEC shaft')
    L=p.cote('length',66,'Length under the saddle'); d=p.cote('passage',14,'Inner diameter'); pa_=p.cote('wall',1.2,'Thickness of the tube'); k=p.cote('notch_depth',3.4,'Depth of the notches'); w=p.cote('notch_width',1.9,'Width of the notches')
    r=d/2; R=r+pa_; _socle(p); p.pad('tube',XY(10),rond(d+pa_*2),L-1,down=True,why='Ends 4 mm past the pulley, with 1.3 mm of air all around')
    p.tour('bore Ø13 then Ø14',XZ(),poly([(0,12),(6.5,12),(6.5,4),(r,1),(r,-59),(0,-59)]),cut=True,why='Ø13 at the foot, Ø14 in the tube, with a cone between the two')
    p.conge('mouth of the channel',entre(plan('z',11),cyl(6.5)),1.6,1,why='The cable sheaths twist here at each turn of DEC')
    p.pad('U-shaped reinforcement and channel to the drawer',XY(9.35),(((fente((0,0),(0,-30),23.4)&rect(40,40,(0,7)))-rect(13,30,(0,-15)))-rond(13))-poly([(-6.5,-11),(-8.5,-13.5),(8.5,-13.5),(6.5,-11)]),6.15,why='Takes the pull on the cables. The channel widens: no sharp edge')
    mc=lambda q:plan('x',6.5)(q) or plan('x',-6.5)(q) or (type(q.Surface).__name__=='Plane' and abs(q.Surface.Axis.z)<1e-6 and .1<abs(q.Surface.Axis.x)<.99)
    p.conge('cable entry',union(entre(plan('z',15.5),cyl(6.5)),entre(plan('z',15.5),mc)),1.6,why='The cable sheaths twist here at each turn of DEC')
    p.conge('foot of the tube',entre(plan('z',9.3),cyl(8.2)),1.5,1,why='The tube would break there')
    en=lambda q:q.BoundBox.ZMax<-51 and (plan('y',.95)(q) or plan('y',-.95)(q) or plan('z',-51.6)(q)); wd='The DEC flag of the Homing kit fits on it, without opening the saddle again'
    enc=lambda:p.cut('two notches for the flag of the Homing kit',XY(k-L+11),rect(24,w),k+1,why=wd); fd=lambda z:entre(plan('z',-55),cyl(z)); dans=lambda q:not en(q) and not cyl(8.2)(q)
    p.conge('end of the tube, cable side',fd(7),1); enc(); p.conge('notches, cable side',entre(en,dans),.3); p.conge('notches, outside',entre(cyl(8.2),lambda q:True,lambda m:m.z<-50),.19,why='0.19 and not 0.2 mm: FreeCAD refuses a fillet that takes up the whole width of the edge')
    p.chanfrein('seats of the three countersunk screws',entre(plan('z',15),cyl(1.7)),1.6,3); p.fin()

def tiroir():
    p=Piece('SD-05','Printed PETG or PA12 · goes in the saddle from the top, the connectors can be changed without removing the saddle')
    F=XZ(50)
    p.pad('front plate',F,rect(66.4,23.7,(0,13.25),2.8),3,down=True); p.pad('reinforcement behind the USB connector',XZ(47),rect(50.8,6.6,(0,19.5),2),1.4,down=True,why='Thick skin for the USB locking screws')
    p.pad('shelf, wide part',XY(15.8),rect(50.8,15.2,(0,-39.4)),2.6,why='The 12 V board below, the USB board above'); p.pad('shelf, back',XY(15.8),rect(25.4,22,(0,-36.2)),2.6)
    p.pad('two flanks',XY(7),rep(rect(1.3,15.2,(0,-39.4)),[(-24.75,0),(24.75,0)]),14,why='They guide the drawer in its recess')
    p.cut('XT60 inlet',F,rect(17,9.8,(-14,10),1.5),4.4); p.cut('two round connectors, plug',F,rep(rond(11.8),[(3,9.2),(16,9.2)]),1.6); p.cut('two round connectors, body',F,rep(rect(10.6,9.6,(0,9.7)),[(3,0),(16,0)]),4.4)
    p.cut('USB-C slot',F,rect(9.6,4,(0,21.13),1.95),4.4); p.cut('recess for the USB connector',XZ(48.8),rect(10.9,4.9,(0,20.75)),3.2,why='Behind a 1.2 mm skin'); p.trous('USB locking',F,[(-7.5,21.13),(7.5,21.13)],d=2.2,h=4.4,lamage=3.1,prof_lamage=2.8)
    w='Hollow around the soldered legs: some plastic stays between the 12 V and the USB'
    p.cut('hollows for the XT60 pins',XY(17),rep(rect(4.4,4.4,(0,-34.35)),[(-17.6,0),(-10.4,0)]),1.2,why=w); p.cut('hollows for the XT60 lugs',XY(17),rep(rect(2.2,3.2,(0,-40.35)),[(-20.75,0),(-7.25,0)]),1.2,why=w)
    p.cut('hollows for the shields',XY(17.4),rep(rect(2.2,3.8,(0,-43.3)),[(-1.5,0),(7.5,0),(11.5,0),(20.5,0)]),1.6,why=w); p.cut('hollows for the ground contacts',XY(17.4),rep(rect(3.6,2.2,(0,-42.3)),[(3,0),(16,0)]),1.6,why=w); p.cut('hollows for the contacts',XY(17.4),rep(rect(4.4,2.4,(0,-36.3)),[(3,0),(16,0)]),1.6,why=w); p.cut('hollow for the 12 V wires',XY(17.4),rect(9.2,3.5,(2.7,-31.1)),1.6,why=w)
    p.cut('two locating pins of the round connectors',XY(16.4),rep(rond(2.2),[(3,-45.3),(16,-45.3)]),.6); p.cut('hollow for the USB solder joints',XY(18.4),rect(2.6,10,(-10.4,-36)),.5)
    p.trous('two M2 screws of the boards',XY(18.4),[(-4,-33),(10,-33)],d=2.3,why='They hold the two boards and the shelf together'); p.cut('passage for the five USB wires',XY(18.4),rect(5.1,4.8,(-9.15,-30.7),.5),2.6); p.cut('two slots for the cable clamp',XY(18.4),rep(rect(1.8,2.7,(0,-27.55)),[(-4.7,0),(9.2,0)]),2.6,why='A 2.5 mm cable tie clamps the cable sheaths under the shelf')
    p.pad('two columns',XY(5),rep(rect(8.3,10.2,(0,-42.4)),[(-29.05,0),(29.05,0)]),17.5,why='They stand on the floor of the pocket. The two screws of the lid go through them'); p.cut('two M3x25 screws',XY(23),rep(rond(3.4,(0,-41.5)),[(-29.2,0),(29.2,0)]),20)
    p.cut('rounded lower corners',XY(5.1),rect(80,6,(0,-50))-rect(66.4,40,(0,-67.2),3.8),8,why='They follow the end mill Ø8 of the notch')
    p.cut('mark + (bar)',F,rect(2.4,.8,(-24.4,10)),.4); p.cut('mark + (upright)',F,rect(.8,2.4,(-24.4,10)),.4); p.cut('mark -',F,rect(1.5,.8,(-4.2,10)),.4)
    p.avant_gravure(); p.texte('markings',F,[('12 V',3,(-14,16)),('5.5 x 2.1',2.6,(17.7,20.6)),('4 A max',2.6,(17.7,16.4))],.4,police=ARIAL); p.fin()

def plaque_arret():
    p=Piece('SD-02','Aluminium 6061-T6 · one at each end of the Vixen seat, for a Losmandy bar'); h=p.cote('height',8,'Height above the Vixen seat'); w=p.cote('width',12,'Width')
    p.pad('bar',XY(),rect(40,w,(0,0)),h,why='Keeps the tube from sliding if the knobs come loose. A piece of flat bar with two holes: it can be made at home')
    p.trous('two M5x16 countersunk screws',XY(h),[(-15,0),(15,0)],d=5.5,fraise=11,why='From above, in the seat'); p.fin()

def tube_essai():
    p=Piece('SD-04','3D printed · to try the passage of the cables before ordering the cable tube'); _socle(p)
    p.pad('tube',XY(10),rond(16.4),65,down=True); p.cut('bore Ø14',XY(11),rond(14)); p.conge('foot of the tube',entre(plan('z',9.3),cyl(8.2)),1.5,1); p.chanfrein('seats of the three countersunk screws',entre(plan('z',15),cyl(1.7)),1.6,3); p.avant_gravure()
    p.texte('top',XY(11),[('TRIAL',5,(0,10.6))],.6); p.texte('underside',PL((0,0,9.3),(0,0,-1),(1,0,0)),[('TRIAL',5,(0,11.8))],.6); p.fin()
def couvercle_tiroir():
    p=Piece('SD-06','Printed PETG or PA12 · closes the pocket of the drawer and holds the drawer'); H=32.2
    p.pad('front',XY(25.2),rect(66.4,11.8,(0,-44.1)),H-25.2-.1,why='Same outline as the jaws of the saddle, 0.7 mm behind the Losmandy bar')
    p.pad('back',XY(23.6),rect(66.4,17,(0,-40.2),3.8)&rect(80,6.2,(0,-34.9)),2.5,why='0.4 mm below the Losmandy bar'); p.pad('tongue above the cables',XY(23.6),rect(25.6,8,(0,-28.8)),2.5)
    p.pad('two feet',XY(22.6),rep(rect(8,9.4,(0,-42.3)),[(-29.1,0),(29.1,0)]),5,why='On the columns of the drawer'); p.trous('two M3x25 screws',XY(H-.1),[(-29.2,-41.5),(29.2,-41.5)],d=3.4,lamage=6.2,prof_lamage=H-.1-25.5,why='They go through the lid and the drawer, into the saddle')
    p.avant_gravure(); w='Balancing ruler: the position of the tube can be found again from one night to the next'
    p.cut('ruler, short lines',XY(H-.1),rep(rect(.6,3,(0,-48)),[(x,0) for x in(-25,-15,-5,5,15,25)]),.4,why=w); p.cut('ruler, long lines',XY(H-.1),rep(rect(.8,5.5,(0,-46.75)),[(x,0) for x in(-20,-10,0,10,20)]),.4,why=w); p.cut('ruler, zero mark',XY(H-.1),poly([(-1.8,-39.6),(1.8,-39.6),(0,-41.4)]),.4,why=w); p.fin()

lance([platine,cheminee,tiroir,plaque_arret,tube_essai,couvercle_tiroir])
