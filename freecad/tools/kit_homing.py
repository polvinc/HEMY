"""Homing kit: home sensors. Local axes of each pulley: z = 0 on its outer face, x from the axis to the sensor. PIECE=... freecadcmd kit_homing.py"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kitlib import *
NUMBER={n:c for c,n in codes.PIECES.items() if c.startswith('HM-')}      # name of a part of this kit -> its number
CALE=.6; TIGE_RA,TIGE_DEC=16.0,16.4
def drapeau(nom,titre,tube,fente,cote):
    p=Piece(NUMBER[nom],'Black sintered PA12 · placed on the end of the cable tube'); T=p.cote('tube_diameter',tube,'Outer diameter of the cable tube'); al=T+.3; Z=3.1
    p.pad('hub',XY(.8),[rond(18.8),rond(al)],3.3,why='Bore 0.3 mm wider than the tube: the three ribs do the clamping')
    p.chanfrein('edge of the hub',entre(plan('z',4.1),cyl(9.4)),.25,1)
    demi=Contour((rond(25.8)&rect(60,30,(0,15*cote))).f.cut(rond(tube+1).face())); p.pad('half disc of the sensor',XY(Z),demi,1.0,why='1.0 thick: with 0.8 a printing service warned of a risk. Its straight edge, on the axis of the sensor, is the home position: it stays sharp')
    p.chanfrein('round edge of the disc',entre(plan('z',4.1),cyl(12.9)),.2,1,why='Edge broken on the side of the wires, so that it does not wear them')
    r=tube/2; c=lambda a,d:(d*math.cos(math.radians(a)),d*math.sin(math.radians(a)))
    p.pad('tab',XY(CALE),rect(1.4,1.5,c(fente,r-.1),turn=fente),3.4,why='It goes into the notch of the cable tube: only one position is possible')
    p.pad('three clamping ribs',XY(1.4),[rect(.75,1,c(fente+k,r+.225),turn=fente+k) for k in(60,160,300)],2.6,why='0.15 mm of clamping on the radius; none facing the second notch of the DEC tube')
    p.fin()
def drapeau_ad(): drapeau('RA flag','Drapeau AD',TIGE_RA,90,-1)
def drapeau_dec(): drapeau('DEC flag','Drapeau DEC',TIGE_DEC,200,1)
def tourne(point,pivot,deg):
    a=math.radians(deg); x,y=point[0]-pivot[0],point[1]-pivot[1]; return (pivot[0]+x*math.cos(a)-y*math.sin(a),pivot[1]+x*math.sin(a)+y*math.cos(a))
E_AD=(16.33,42.09); E_DEC=tourne((10.88,42.11),(9.58,35.74),-4.07)
def support(nom,titre,a,e,bras):
    p=Piece(NUMBER[nom],'Sintered PA12 · clamped on a brass spacer by the clamp bar'); sx,sy=e; t=math.radians(a); X,Y=(math.cos(t),-math.sin(t),0),(math.sin(t),math.cos(t),0)
    haut=p.cote('height',8,'Top of the bracket, above the pulley'); W=lambda z:PL((0,0,z),(0,0,1),X)                      # drawing axes = axes of the mount
    at=lambda x:PL((X[0]*x,X[1]*x,0),(-X[0],-X[1],0),(-Y[0],-Y[1],0)); S=lambda y:(-(sy+y),4.2)                                 # planes across the clamp screws, seen from the heads
    k='Drawn in the axes of the mount'
    p.pad('arm',W(CALE),poly(bras(sx-7.1,sx-.6,sy-7.9)),haut-CALE,why=k); p.pad('half collar',W(CALE),rect(6.5,13.8,(sx-3.85,sy-1)),haut-CALE,why='The other half of the collar is the clamp bar')
    p.cut('recess for the spacer',W(0),rond(6.4,e),why='A 5.5 mm hexagonal spacer just fits through. A 5 mm one is held too')
    p.cut('clearance between the lips, bottom',W(0),rect(2.4,3.3,(sx,sy-1.65))); p.cut('clearance between the lips, top',W(0),rect(3.4,4.5,(sx,sy+2.25)))
    p.cut('passage for the two M2x10 screws',at(sx),[rond(2.2,S(-4.95)),rond(2.2,S(4.5))]); p.cut('recess for the two heads',at(sx-5),[rond(4.2,S(-4.95)),rond(4.2,S(4.5))],20,up=True)
    p.cut('opening for the upper screw',at(sx),rect(20,2.2,(-(sy+14.5),4.2)),40,both=True,why='No room for a wall: the screw goes in from the side'); p.cut('opening for the upper head',at(sx-5),rect(20,4.2,(-(sy+14.5),4.2)),15,up=True)
    p.pad('plate for the board',XY(CALE),rect(3,24.4,(18.1,-2)),haut-CALE,why='The sensor board is screwed on this face')
    p.cut('space for the board',XY(-1),rect(106.6,104.6,(-36.7,37.7)),31,up=True,why='Nothing sticks out in front of the face of the board')
    p.trous('two M2x5 screws of the board',PL((16.6,0,0),(-1,0,0),(0,-1,0)),[(-8.4,6.2),(4.3,6.2)],d=1.7,h=4,why='The screw cuts its own thread in the plastic')
    p.fin()
def support_ad(): support('RA sensor bracket','RA sensor bracket',90,E_AD,lambda x0,x1,y:[(x0,y+1),(2,21),(2,15),(12.8,15),(12.8,28),(x1,y),(x1,y+1)])
def support_dec(): support('DEC sensor bracket','DEC sensor bracket',70,E_DEC,lambda x0,x1,y:[(x0,y+1),(x0,23.5),(.5,20.5),(.5,15),(13.4,12),(13.4,31),(x1,y),(x1,y+1)])
def contreplaque():
    p=Piece('HM-05','Sintered PA12 · the same for both axes'); f=lambda x:PL((x,0,0),(1,0,0),(0,1,0))
    p.pad('bar',XY(),rect(5.3,13.8,(3.25,-1)),7.4); p.cut('recess for the spacer',XY(),rond(6.4)); p.cut('clearance between the lips, bottom',XY(),rect(2.4,3.3,(0,-1.65))); p.cut('clearance between the lips, top',XY(),rect(3.4,4.5,(0,2.25)))
    p.cut('passage for the two M2x10 screws',f(0),[rond(2.2,(-4.95,3.6)),rond(2.2,(4.5,3.6))]); p.cut('opening for the upper screw',f(0),rect(20,2.2,(14.5,3.6)))
    p.cut('recess for the lower nut',f(3.1),rect(12.5,4.4,(-8.75,3.6)),1.9,up=True,why='The M2 nut slides in from the side; the screw centres it'); p.cut('recess for the upper nut',f(3.1),rect(12.5,4.4,(8.5,3.6)),1.9,up=True,why='The M2 nut slides in from the side; the screw centres it')
    p.cut('clearance for the brake bearing',XY(5.7),poly([(3.1,-9),(9,-9),(9,-5.6),(5.9,-5.6),(3.1,-7.9)]),20,up=True); p.cut('clearance for the brake nut',XY(6.2),rect(3.6,18,(7.2,0)),20,up=True,why='To fit the clamp bar on the RA side')
    p.fin()
def jauge():
    p=Piece('HM-06','3D printed · setting tool, to keep'); a=p.cote('thin_end',.6,'Thin end: height of the brackets above the pulley'); b=p.cote('thick_end',1.6,'Thick end: distance from the sensor to the hub')
    p.pad('thin blade',XY(),rect(45,6,(22.5,3)),a,why='Sets the height of the brackets'); p.pad('thick end',XY(),rect(15,6,(37.5,3)),b,why='Sets the distance from the sensor to the hub'); p.fin()
lance([drapeau_ad,drapeau_dec,support_ad,support_dec,contreplaque,jauge])
