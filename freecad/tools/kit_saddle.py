"""Saddle kit. PIECE=... freecadcmd kit_saddle.py"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kitlib import *

def platine():
    p=Piece('SD-01','Aluminium 7075-T6, machined · replaces the v2.0 saddle')
    L=p.cote('length',120,'Length along the axis of the tube'); W=p.cote('width',100,'Width between the two edges'); v=p.cote('seat_height',18,'Height of the Vixen seat'); pa=p.cote('passage',7,'Height of the cable passage'); E=p.cote('clamps_spacing',72,'Distance between the two clamps')
    l=v+8.5; h=v+14.2; d=W/2; b=L/2; m=E/2
    p.pad('Vixen and Losmandy profile',YZ(),poly([(-d,3),(-d,h),(-35.07,h),(-34.64,h-.75),(-37.5,l),(-20.87,l),(-20.39,l-.63),(-22.5,v),(25.5,v),(25.5,l-.5),(26,l),(41.5,l),(41.5,h-.5),(42,h),(d,h),(d,1),(25,1),(23,3)]),L,both=True,why='Fixed clamps of v2.0, 0.8 mm lower: a 15 mm bar sticks out')
    p.tour('boss for the reducer',XZ(),poly([(0,0),(32,0),(35,3),(35,4),(0,4)]),why='Rests on the output of the DEC reducer, as a full ring')
    B,D_=b,d; p.cut('cut corners',XY(h),[rect(L+40,W+40),poly([(-B,-D_+4),(-B+4,-D_),(B-4,-D_),(B,-D_+4),(B,D_-4),(B-4,D_),(-B+4,D_),(-B,D_-4)])],why='They stay in the circle that the knobs already sweep')
    q=[(25.679,8.343),(21.843,15.870),(15.870,21.843),(8.343,25.679),(-8.343,25.679),(-15.870,21.843),(-21.843,15.870),(-25.679,8.343),(-25.679,-8.343),(-21.843,-15.870),(21.843,-15.870),(25.679,-8.343)]
    p.trous('twelve M3x30 screws of the reducer',XY(v),q,d=3.2,lamage=6.2,prof_lamage=v-12.5,why='54 mm circle; 12.5 mm clamped as in v2.0')
    p.cut('relief in the middle, Losmandy side',XY(h),rect(56,18.5,(0,-29.75),4),h-l+.4,why='The bar rests on two areas far apart and cannot rock')
    p.cut('relief in the middle, Vixen side',XY(l),rect(56,48.25,(0,1.375),3),l-v+.3,why='The bar rests on two areas far apart and cannot rock'); p.cut('relief in the middle, continued towards the clamps',XY(l),rect(30,20,(0,20.5),3),l-v+.3)
    p.cut('hollow for the end of the reducer',XY(9),rond(45.1),10,why='The reducer sticks out by 8.5 mm'); p.cut('recess for the cable tube',XY(11),rond(40.4),3,why='The cable tube keeps the cables away from the shaft, which turns 100 times faster than the axis')
    p.cut('passage for the cables, in the centre',XY(pa+9),fente((0,0),(0,-14),24),pa); p.cut('passage for the cables, tunnel',XZ(d),rect(24,pa+2.5,(0,pa/2+7.75),2.5),d-18,why='From the hollow shaft to the drawer')
    p.cut('recess for the drawer',XZ(d),rect(51.4,18,(0,14),2),18.5,why='The connectors can be changed without removing the saddle'); p.cut('bottom of the recess for the drawer',XZ(d),rect(26,18,(0,14),2),25)
    p.cut('clearance for the USB connector',XZ(d),rect(13,6,(0,21),2),9.5); p.cut('clearance for the round connectors',XZ(d),rect(27,6,(9.5,7.5),2),15.5); p.cut('rebate for the front plate',XZ(d),rect(66.8,40,(0,5.3),3),3)
    tun=lambda q:(plan('x',12)(q) or plan('x',-12)(q) or plan('z',6.5)(q) or plan('z',16)(q) or cyl(2.5,ax='y')(q)) and q.BoundBox.YMax<-15
    p.conge('exit of the cables',entre(plan('y',-25),tun),.5,why='Where the cables enter the recess of the drawer')
    p.conge('sill of the cable passage',entre(lambda q:cyl(22.55)(q) or plan('z',9)(q),lambda q:tun(q) or q.BoundBox.YMax<-15),.5,why='Where the cables come out of the hollow shaft')
    p.trous('two M3 screws of the drawer',XZ(d-3),[(-29,14),(29,14)],filet='M3',h=9,filet_h=7); p.trous('four M2.5 screws of the cable tube',XY(11),[(-16,5),(16,5),(-15,-7.5),(15,-7.5)],filet='M2.5',h=5,filet_h=3.8,up=True)
    K=PL((0,d,0),(0,1,0),(-1,0,0)); two=lambda f:[f(-1),f(1)]
    p.cut('recesses for the two moving clamps',K,two(lambda s:rond(23.1,(m*s,v+1.45))),21,why='Clamps, M6 knobs and springs of v2.0 reused')
    p.cut('front of the clamp recesses',K,two(lambda s:rond(23.1,(36*s,19.45))&rect(140,20,(0,28))),30); p.cut('openings above the clamps',XY(h),rep(rect(19,12,(0,46.5)),[(-36,0),(36,0)]),h-l+.5,why='0.5 mm below the Losmandy seat: leaves no thin blade of metal at the edge of the recesses')
    p.trous('two springs',PL((0,29,0),(0,1,0),(-1,0,0)),[(-36,13),(36,13)],d=8.2,h=3); p.trous('two M6 knobs',PL((0,26,0),(0,1,0),(-1,0,0)),[(-36,13),(36,13)],d=6.3,h=20)
    lev=[]
    for c in(-36,36):
        for g in(-1,1):
            a=math.asin(7.05/11.55); b_=a-2*math.asin(.5/11.55); x,y,z=11.55*math.cos(a),11.55*math.cos(b_),19.45+11.55*math.sin(b_); lev.append(poly([(c+g*x,26.5),(c+g*(x+1),26.5),(c+g*y,z)]))
    p.cut('1 mm chamfer on the lips of the clamps',PL((0,41.5,0),(0,1,0),(-1,0,0)),lev,16,why='Without it, the clamps would press on a knife edge')
    p.trous('eight M5 threads for accessories',XZ(d),[(x*s,z) for s in(-1,1) for x in(49.5,37.5) for z in(9,19)],filet='M5',h=18,filet_h=15,why='Set apart to leave room for the connectors; same pitches of 12 and 10 mm')
    p.trous('right stop plate',YZ(b),[(-15,10),(15,10)],filet='M5',h=13,filet_h=10); p.trous('left stop plate',PL((-b,0,0),(-1,0,0),(0,-1,0)),[(-15,10),(15,10)],filet='M5',h=13,filet_h=10)
    p.trous('safety cord',XY(h),[(0,45.75)],d=5,why='A cord to the tube rings, in case both knobs come loose')
    w='Balancing ruler: the position of the tube can be found again from one night to the next'
    f=p.cut('ruler, short line',XY(h),rect(.5,3,(-45,-47)),.3,why=w); p.repete('Pattern - short lines every 10 mm',[f],'X_Axis',90,10); f=p.cut('ruler, long line',XY(h),rect(.7,5.5,(-50,-45.75)),.3,why=w); p.repete('Pattern - long lines every 10 mm',[f],'X_Axis',100,11)
    p.cut('ruler, zero mark',XY(h),poly([(-1.8,-40.6),(1.8,-40.6),(0,-42.4)]),.3,why=w)
    diag=lambda q:type(q.Surface).__name__=='Plane' and abs(abs(q.Surface.Axis.x)-abs(q.Surface.Axis.y))<1e-6 and abs(q.Surface.Axis.z)<1e-6 and abs(q.CenterOfMass.x)>50
    bout=lambda q:plan('x',60)(q) or plan('x',-60)(q) or plan('y',50)(q) or plan('y',-50)(q) or diag(q)
    if os.environ.get('CASSE')!='0': p.chanfrein('top edges',entre(plan('z',32.2),bout),.5); p.chanfrein('bottom edges',entre(plan('z',1),bout),.6)
    p.fin()

def cheminee():
    p=Piece('SD-03','Sintered PA12 (SLS) · screwed under the saddle, in the hollow DEC shaft')
    L=p.cote('length',66,'Length under the saddle'); d=p.cote('passage',14,'Inner diameter'); pa_=p.cote('wall',1.2,'Thickness of the tube'); k=p.cote('notch_depth',3.4,'Depth of the notches'); w=p.cote('notch_width',1.9,'Width of the notches')
    r=d/2; R=r+pa_
    p.pad('flange',XY(9.3),rond(39.8),1.7,why='Sits in the saddle, 0.8 mm above the end of the shaft'); p.pad('tube',XY(10),rond(d+pa_*2),L-1,down=True,why='Ends 4 mm past the pulley, with 1.3 mm of air all around')
    p.tour('bore Ø13 then Ø14',XZ(),poly([(0,12),(6.5,12),(6.5,4),(r,1),(r,-59),(0,-59)]),cut=True,why='Ø13 at the foot, Ø14 in the tube, with a cone between the two')
    p.conge('mouth of the channel',entre(plan('z',11),cyl(6.5)),1.6,1,why='The cable sheaths twist here at each turn of DEC')
    p.pad('U-shaped reinforcement and channel to the drawer',XY(9.35),(((fente((0,0),(0,-30),23.4)&rect(40,40,(0,7)))-rect(13,30,(0,-15)))-rond(13))-poly([(-6.5,-11),(-8.5,-13.5),(8.5,-13.5),(6.5,-11)]),6.15,why='Takes the pull on the cables, which the thin flange cannot hold. The channel widens: no sharp edge')
    mc=lambda q:plan('x',6.5)(q) or plan('x',-6.5)(q) or (type(q.Surface).__name__=='Plane' and abs(q.Surface.Axis.z)<1e-6 and .1<abs(q.Surface.Axis.x)<.99)
    p.conge('cable entry',union(entre(plan('z',15.5),cyl(6.5)),entre(plan('z',15.5),mc)),1.6,why='The cable sheaths twist here at each turn of DEC')
    p.conge('foot of the tube',entre(plan('z',9.3),cyl(8.2)),1.5,1,why='The tube would break there'); p.conge('edge of the flange',entre(plan('z',11),cyl(19.9)),.8)
    en=lambda q:q.BoundBox.ZMax<-51 and (plan('y',.95)(q) or plan('y',-.95)(q) or plan('z',-51.6)(q)); wd='The DEC flag of the Homing kit fits on it, without opening the saddle again'
    enc=lambda:p.cut('two notches for the flag of the Homing kit',XY(k-L+11),rect(24,w),k+1,why=wd); fd=lambda z:entre(plan('z',-55),cyl(z)); dans=lambda q:not en(q) and not cyl(8.2)(q)
    p.conge('end of the tube, cable side',fd(7),1); enc(); p.conge('notches, cable side',entre(en,dans),.3); p.conge('notches, outside',entre(cyl(8.2),lambda q:True,lambda m:m.z<-50),.19,why='0.19 and not 0.2 mm: FreeCAD refuses a fillet that takes up the whole width of the edge')
    p.trous('four M2.5 countersunk screws',PL((0,0,9.3),(0,0,-1),(1,0,0)),[(-16,-5),(16,-5),(-15,7.5),(15,7.5)],d=2.8,fraise=5.2); p.fin()

def tiroir():
    p=Piece('SD-05','Printed PETG or PA12 · slides in the saddle, the connectors can be changed without removing it')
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
    p.trous('two M3 screws of the front plate',F,[(-29,14),(29,14)],d=3.4,fraise=6.8)
    p.cut('mark + (bar)',F,rect(2.4,.8,(-24.4,10)),.4); p.cut('mark + (upright)',F,rect(.8,2.4,(-24.4,10)),.4); p.cut('mark -',F,rect(1.5,.8,(-4.2,10)),.4)
    p.avant_gravure(); p.texte('markings',F,[('12 V',3,(-14,16)),('5.5 x 2.1',2.6,(17.7,20.6)),('4 A max',2.6,(17.7,16.4))],.4,police=ARIAL); p.fin()

def plaque_arret():
    p=Piece('SD-02','Aluminium 6061-T6 · one at each end of the saddle'); h=p.cote('height_above',8,'Height above the Vixen seat'); e=p.cote('thickness',4,'Thickness')
    p.pad('plate',XY(),rect(42,h+13,(0,(h+3)/2),3),e,why='Keeps the tube from sliding if the knobs come loose'); p.trous('two M5x12 screws',XY(e),[(-15,0),(15,0)],d=5.5); p.chanfrein('front edge',entre(plan('z',4),mur,lambda m:abs(m.x)>17.9 or m.y>14 or m.y<-3.5),.5); p.fin()

def tube_essai():
    p=Piece('SD-04','3D printed · to try the passage of the cables before ordering the cable tube')
    p.pad('flange',XY(9.3),rond(39.8),1.7); p.pad('tube',XY(10),rond(16.4),65,down=True); p.cut('bore Ø14',XY(11),rond(14)); p.conge('foot of the tube',entre(plan('z',9.3),cyl(8.2)),1.5,1); p.avant_gravure()
    p.texte('top',XY(11),[('TRIAL',5,(0,11.8))],.6); p.texte('underside',PL((0,0,9.3),(0,0,-1),(1,0,0)),[('TRIAL',5,(0,11.8))],.6); p.fin()
lance([platine,cheminee,tiroir,plaque_arret,tube_essai])
