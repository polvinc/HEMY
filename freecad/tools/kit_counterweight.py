"""Counterweight kit. PIECE=... freecadcmd kit_counterweight.py"""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kitlib import *

def plaque():
    p=Piece('kits/counterweight/step/HEMY Counterweight - Counterweight plate.step','Plaque contrepoids','counterweight','Aluminium 6061-T6 · se visse par-dessus la plaque inférieure A06')
    e=p.cote('epaisseur',14,'Épaisseur, de la plaque A06 à la face avant'); B=p.cote('bossage_diametre',40,'Diamètre du bossage de la barre'); s=p.cote('bossage_saillie',4,'Saillie du bossage')
    pr=p.cote('m12_profondeur',15.2,'Profondeur du trou M12'); L=p.cote('largeur',116,'Largeur de la plaque'); H=p.cote('hauteur',117,'Hauteur de la plaque'); vide=.8
    p.pad('plaque',XY(vide),rect(L,H,(0,-6.5),4),e-vide,why='Décollée de 0,8 mm : seuls les quatre appuis touchent la plaque A06')
    p.pad('quatre appuis',XY(),[rep(rect(11.5,11,(0,-58.5),2.5),[(-43.75,0),(43.75,0)]),rep(rect(9.5,5.5,(0,45.75),2.5),[(-44.75,0),(44.75,0)])],2,why='En face des quatre blocs taraudés de la monture')
    p.conge('pied des appuis',entre(plan('z',vide),mur,lambda m:abs(m.x)<52 and -64.9<m.y<51),.7,32,why='Évite un angle vif qui concentre les contraintes')
    p.pad('bossage de la barre',XY(e),rond(B),s,why='Sur l\'axe DEC ; il porte la barre du contrepoids')
    p.conge('pied du bossage',entre(plan('z',14),cyl(20)),3,1,why='C\'est là que la barre fait le plus travailler la plaque')
    p.chanfrein('tour de la plaque',entre(plan('z',14),mur,lambda m:abs(m.x)>50 or m.y>45 or m.y<-60),.8,8)
    p.chanfrein('bord du bossage',entre(plan('z',18),cyl(20)),.5,1)
    p.trous('barre M12',XY(e+s),[(0,0)],filet='M12',h=pr,why='Trou borgne à fond plat : la barre se visse sans toucher la plaque A06')
    p.chanfrein('entrée du M12',entre(plan('z',18),cyl(5.1)),1.4,1)
    p.trous('vis M4 du bas',XY(e),[(-44,-59),(44,-59)],d=4.5,lamage=8,prof_lamage=e-6.4,why='Mêmes places que les vis de la plaque A06')
    p.trous('vis M3 du haut',XY(e),[(-45,46),(45,46)],d=3.4,lamage=6.2,prof_lamage=e-7,why='Mêmes places que les vis de la plaque A06')
    p.chanfrein('sortie des quatre vis',entre(plan('z',0),lambda q:cyl(2.25)(q) or cyl(1.7)(q)),.3,4)
    p.cut('fenêtre des prises',XY(),rect(66.5,18,(-17.25,33),3),why='Laisse passer toutes les prises et l\'interrupteur')
    p.cut('dégagement de la prise ronde',XY(),rond(12.6,(-31,36.9)))
    p.chanfrein('bord de la fenêtre',entre(plan('z',14),mur,lambda m:-51<m.x<16.5 and 23<m.y<44),.3)
    p.compare('kits/counterweight/step/HEMY Counterweight - Counterweight plate without text.step','avant gravure'); p.grave=True
    T=[('MAX 5 kg',6,-31),('CENTRE 180 mm FROM BOSS',3.5,-37.7),('BAR M12 x 1.75, STUD 10-14 mm',3.5,-43.4),('OUTER COLLAR ALWAYS',3.5,-49.1),('DO NOT LIFT OR LEAN',3.5,-54.8),('TELESCOPE LAST ON, FIRST OFF',3.5,-60.5)]
    p.texte('consignes',XY(e),[(t,h,(0,y)) for t,h,y in T],.4,why='En anglais, pour les constructeurs de tous les pays. 180 mm depuis le bossage = 250 mm depuis l\'axe AD')
    p.fin()
lance([plaque])
