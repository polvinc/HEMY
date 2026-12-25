"""Counterweight kit. PIECE=... freecadcmd kit_counterweight.py"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kitlib import *

def plaque():
    p=Piece('CW-01','Aluminium 6061-T6 · screwed over the bottom plate A06')
    e=p.cote('thickness',14,'Thickness, from plate A06 to the front face'); B=p.cote('boss_diameter',40,'Diameter of the boss of the bar'); s=p.cote('boss_height',4,'Height of the boss')
    pr=p.cote('m12_depth',15.2,'Depth of the M12 hole'); L=p.cote('width',116,'Width of the plate'); H=p.cote('height',117,'Height of the plate'); vide=.8
    p.pad('plate',XY(vide),rect(L,H,(0,-6.5),4),e-vide,why='Raised by 0.8 mm: only the four support pads touch plate A06')
    p.pad('four support pads',XY(),[rep(rect(11.5,11,(0,-58.5),2.5),[(-43.75,0),(43.75,0)]),rep(rect(9.5,5.5,(0,45.75),2.5),[(-44.75,0),(44.75,0)])],2,why='Opposite the four threaded blocks of the mount')
    p.conge('foot of the support pads',entre(plan('z',vide),mur,lambda m:abs(m.x)<52 and -64.9<m.y<51),.7,32,why='Avoids a sharp corner that concentrates the stresses')
    p.pad('boss for the bar',XY(e),rond(B),s,why='On the DEC axis; it carries the counterweight bar')
    p.conge('foot of the boss',entre(plan('z',14),cyl(20)),3,1,why='This is where the bar loads the plate the most')
    p.chanfrein('outline of the plate',entre(plan('z',14),mur,lambda m:abs(m.x)>50 or m.y>45 or m.y<-60),.8,8)
    p.chanfrein('edge of the boss',entre(plan('z',18),cyl(20)),.5,1)
    p.trous('M12 bar',XY(e+s),[(0,0)],filet='M12',h=pr,why='Blind hole with a flat bottom: the bar screws in without touching the plate A06')
    p.chanfrein('entry of the M12',entre(plan('z',18),cyl(5.1)),1.4,1)
    p.trous('lower M4 screws',XY(e),[(-44,-59),(44,-59)],d=4.5,lamage=8,prof_lamage=e-6.4,why='Same places as the screws of the plate A06')
    p.trous('upper M3 screws',XY(e),[(-45,46),(45,46)],d=3.4,lamage=6.2,prof_lamage=e-7,why='Same places as the screws of the plate A06')
    p.chanfrein('exit of the four screws',entre(plan('z',0),lambda q:cyl(2.25)(q) or cyl(1.7)(q)),.3,4)
    p.cut('window for the connectors',XY(),rect(66.5,18,(-17.25,33),3),why='Lets all the connectors and the switch through')
    p.cut('clearance for the round connector',XY(),rond(12.6,(-31,36.9)))
    p.chanfrein('edge of the window',entre(plan('z',14),mur,lambda m:-51<m.x<16.5 and 23<m.y<44),.3)
    p.compare(codes.publie('CW-01',', without text'),'before engraving'); p.grave=True
    T=[('MAX 5 kg',6,-31),('CENTRE 180 mm FROM BOSS',3.5,-37.7),('BAR M12 x 1.75, STUD 10-14 mm',3.5,-43.4),('OUTER COLLAR ALWAYS',3.5,-49.1),('DO NOT LIFT OR LEAN',3.5,-54.8),('TELESCOPE LAST ON, FIRST OFF',3.5,-60.5)]
    p.texte('instructions',XY(e),[(t,h,(0,y)) for t,h,y in T],.4,why='In English, for builders in all countries. 180 mm from the boss = 250 mm from the RA axis')
    p.fin()
lance([plaque])
