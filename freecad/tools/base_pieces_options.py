"""Polar Base: the five optional machined parts: tripod adapter EQ5/EQ6 with its two bushes, saddle plate and dovetail bar of the Vixen option.
fc.sh base_pieces_options.py. Compared with polar-base/step. Sizes from polar-base/cad/adapters.py."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kitlib import *
S='polar-base/step/HEMY Polar Base - '; AL='Aluminium 6061-T6, usinage · pièce en option'; MES=' · MESURER LE TRÉPIED AVANT DE COMMANDER'
pol=lambda R,a:(round(R*math.cos(math.radians(a)),6),round(R*math.sin(math.radians(a)),6))
def bord(z):
    def f(sh): F=[q for q in sh.Faces if plan('z',z,1e-3)(q)]; return [f'Edge{i}' for i,e in enumerate(sh.Edges,1) if any(e.isSame(g) for q in F for g in q.OuterWire.Edges)]
    return f
def b10():
    p=Piece(S+'Tripod adapter EQ5-EQ6.step','Adaptateur de trépied EQ5-EQ6','polar-base',AL+MES); e=p.cote('epaisseur',15,'Épaisseur de la plaque')
    p.pad('disque',XY(),rond(120),e,why='Se pose sur la tête du trépied'); p.chanfrein('bords des deux faces',union(bord(0),bord(15)),.8,2)
    p.trous('passage de la douille',XY(e),[(0,0)],d=29.6); p.cut('logement de la collerette',XY(e),rond(48),5.2,why='La collerette de la douille y est noyée de 0,2')
    p.trous('vis de la douille',XY(e-5.2),[pol(19.5,a) for a in(90,270)],filet='M3',h=7.5); p.trous('vis de la plaque de trépied B01',XY(),[pol(43,a) for a in(30,90,150,270)],d=6.6,lamage=11,prof_lamage=6.8,up=True,why='Quatre vis M6x20 par-dessous')
    p.cut('lumière du plot',XY(e),fente(pol(36,330),pol(80,330),15),e,why='Le plot d\'azimut du trépied, de R37 à R48'); p.cut('dégagement du contre-écrou du plot',XY(),fente(pol(36,330),pol(80,330),22),8,up=True); p.fin()
def douille(nom,filet,pour):
    p=Piece(S+f'Adapter bush {filet} ({pour}).step',nom,'polar-base','Acier tourné · pièce en option'+MES)
    p.pad('collerette',XY(),rond(47.6),5,down=True); p.pad('corps',XY(-5),rond(28.8),27,down=True); p.chanfrein('bout du corps',bord(-32),1.5,1)
    p.trous('filet de la vis centrale du trépied',XY(),[(0,0)],filet=filet,why='Filet et pas à vérifier sur le trépied'); p.trous('deux vis M3 fraisées',XY(),[pol(19.5,a) for a in(90,270)],d=3.4,fraise=6.6); p.fin()
def b10a(): douille('Douille M10 (EQ5)','M10','EQ5')
def b10b(): douille('Douille M12 (EQ6)','M12','EQ6')
FL=[(x*6.75,y*11.69) for x in(1,-1) for y in(1,-1)]
def b11():
    p=Piece(S+'Saddle plate (Vixen option).step','Plaque porte-platine, option Vixen','polar-base',AL+' · 10 kg de matériel au plus · ACHETER ET MESURER LA PLATINE DU COMMERCE AVANT'); e=p.cote('epaisseur',10,'Épaisseur de la plaque')
    p.pad('disque et oreilles',XY(),rond(64)+rect(79,44,r=5),e,why='Même tour Ø64 que la bride de la monture : il se place entre les trois goupilles du berceau'); x=math.sqrt(32**2-22**2); p.conge('raccord des oreilles',pres(*[(i*x,j*22,5) for i in(1,-1) for j in(1,-1)]),4,4)
    p.trous('vis du berceau',XY(e),[(0,20),(0,-20)]+FL,filet='M5'); p.trous('platine du commerce',XY(e),[(19,19),(-19,19),(19,-19),(-19,-19),(17.5,0),(-17.5,0)],filet='M6',why='Positions lues dans des magasins, pas sur un plan : mesurer d\'abord'); p.fin()
def b12():
    p=Piece(S+'Dovetail bar (Vixen option).step','Queue d\'aronde, option Vixen','polar-base',AL+' · 10 kg de matériel au plus'); w=44; h=p.cote('epaisseur',15,'Épaisseur de la barre'); b=22-15*math.tan(math.radians(15))
    p.pad('barre à flancs de 15°',YZ(-55),poly([(-22,0),(22,0),(b,15),(-b,15)]),110,why='Profil Vixen, face large dessous'); p.chanfrein('grandes arêtes de la face large',pres((0,22,0),(0,-22,0)),.8,2)
    p.trous('quatre vis de la bride',XY(),FL,d=5.5,lamage=9.5,prof_lamage=5.5,up=True,why='M5x16 : 6,5 mm dans la bride, jamais plus'); p.trous('cinquième vis, bride du kit Alimentation seulement',XY(),[(26.87,0)],d=6.6,lamage=11,prof_lamage=6.2,up=True); p.trous('vis d\'arrêt aux deux bouts',XY(),[(49.5,0),(-49.5,0)],filet='M5',h=10,up=True); p.fin()
lance([b10,b10a,b10b,b11,b12])
