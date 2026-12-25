"""Polar Base: the five optional machined parts: tripod adapter EQ5/EQ6 with its two bushes, saddle plate and dovetail bar of the Vixen option.
fc.sh base_pieces_options.py. Compared with upgrades/polar-base/step. Sizes from upgrades/polar-base/cad/adapters.py."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kitlib import *
AL='Aluminium 6061-T6, machined · optional part'; MES=' · MEASURE THE TRIPOD BEFORE ORDERING'
pol=lambda R,a:(round(R*math.cos(math.radians(a)),6),round(R*math.sin(math.radians(a)),6))
def bord(z):
    def f(sh): F=[q for q in sh.Faces if plan('z',z,1e-3)(q)]; return [f'Edge{i}' for i,e in enumerate(sh.Edges,1) if any(e.isSame(g) for q in F for g in q.OuterWire.Edges)]
    return f
def b10():
    p=Piece('PB-B10',AL+MES); e=p.cote('thickness',15,'Thickness of the plate')
    p.pad('disc',XY(),rond(120),e,why='Sits on the tripod head'); p.chanfrein('edges of both faces',union(bord(0),bord(15)),.8,2)
    p.trous('passage for the adapter bush',XY(e),[(0,0)],d=29.6); p.cut('recess for the flange',XY(e),rond(48),5.2,why='The flange of the bush is sunk 0.2 deep in it')
    p.trous('screws of the adapter bush',XY(e-5.2),[pol(19.5,a) for a in(90,270)],filet='M3',h=7.5); p.trous('screws of the tripod plate B01',XY(),[pol(43,a) for a in(30,90,150,270)],d=6.6,lamage=11,prof_lamage=6.8,up=True,why='Four M6x20 screws from below')
    p.cut('slot for the peg',XY(e),fente(pol(36,330),pol(80,330),15),e,why='The azimuth peg of the tripod, from R37 to R48'); p.cut('clearance for the jam nut of the peg',XY(),fente(pol(36,330),pol(80,330),22),8,up=True); p.fin()
def douille(nom,filet,pour):
    p=Piece(codes.par_nom('polar-base',f'Adapter bush {filet} ({pour})'),'Turned steel · optional part'+MES)
    p.pad('flange',XY(),rond(47.6),5,down=True); p.pad('body',XY(-5),rond(28.8),27,down=True); p.chanfrein('end of the body',bord(-32),1.5,1)
    p.trous('thread of the central screw of the tripod',XY(),[(0,0)],filet=filet,why='Thread and pitch to be checked on the tripod'); p.trous('two M3 countersunk screws',XY(),[pol(19.5,a) for a in(90,270)],d=3.4,fraise=6.6); p.fin()
def b10a(): douille('Adapter bush M10 (EQ5)','M10','EQ5')
def b10b(): douille('Adapter bush M12 (EQ6)','M12','EQ6')
FL=[(x*6.75,y*11.69) for x in(1,-1) for y in(1,-1)]
def b11():
    p=Piece('PB-B11',AL+' · 10 kg of equipment at most · BUY THE SADDLE AND MEASURE IT FIRST'); e=p.cote('thickness',10,'Thickness of the plate')
    p.pad('disc and ears',XY(),rond(64)+rect(79,44,r=5),e,why='Same outline Ø64 as the flange of the mount: it sits between the three dowel pins of the cradle'); x=math.sqrt(32**2-22**2); p.conge('blend of the ears',pres(*[(i*x,j*22,5) for i in(1,-1) for j in(1,-1)]),4,4)
    p.trous('screws of the cradle',XY(e),[(0,20),(0,-20)]+FL,filet='M5'); p.trous('bought saddle',XY(e),[(19,19),(-19,19),(19,-19),(-19,-19),(17.5,0),(-17.5,0)],filet='M6',why='Positions read on shop pages, not on a drawing: measure first'); p.fin()
def b12():
    p=Piece('PB-B12',AL+' · 10 kg of equipment at most'); w=44; h=p.cote('thickness',15,'Thickness of the bar'); b=22-15*math.tan(math.radians(15))
    p.pad('bar with 15° flanks',YZ(-55),poly([(-22,0),(22,0),(b,15),(-b,15)]),110,why='Vixen profile, wide face at the bottom'); p.chanfrein('long edges of the wide face',pres((0,22,0),(0,-22,0)),.8,2)
    p.trous('four screws of the flange',XY(),FL,d=5.5,lamage=9.5,prof_lamage=5.5,up=True,why='M5x16: 6.5 mm in the flange, never more'); p.trous('fifth screw, flange of the Power kit only',XY(),[(26.87,0)],d=6.6,lamage=11,prof_lamage=6.2,up=True); p.trous('stop screws at both ends',XY(),[(49.5,0),(-49.5,0)],filet='M5',h=10,up=True); p.fin()
lance([b10,b10a,b10b,b11,b12])
