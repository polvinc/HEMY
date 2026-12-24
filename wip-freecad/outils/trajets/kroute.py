"""first ways found by the router for the wires that exist only in the kits"""
import os
import sys,json; from cab import *; w=sys.argv[1]; s=Scene('kits',sans=('Fils du frein','C17'))
u=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'usb-path-home.json')))['paths']['EI_300_home']
def va(nom,a,b,r,lo,hi,h=.6,marge=.35,mob=3.):
    P=s.chemin(A(*a),A(*b),r,lo,hi,h,marge,mob)
    if P is None: print(nom,'AUCUN CHEMIN',s.t.query(A(a))[0],s.t.query(A(b))[0]); return
    X=s.detend(P,r,marge,mob,300); s.bilan(nom,X,r); json.dump(X.tolist(),open(S+f'k_{nom}.json','w'))
def libre(p,r,R=9):
    g=np.stack(np.meshgrid(*[np.arange(-R,R+.1,.6)]*3,indexing='ij'),-1).reshape(-1,3)+A(*p); d=s.t.query(g)[0]; k=d>r; q=g[k][np.argmin(np.linalg.norm(g[k]-A(*p),axis=1))] if k.any() else None; print('   libre',p,'->',None if q is None else q.round(1).tolist()); return q
if w=='usb': P=ech(u,.5); s.bilan('usb',P,2.35); json.dump(P.tolist(),open(S+'k_usb.json','w')); print(P[0],P[-1])

if w=='platusb': va('platusb',(-76.5,-26,60),(-25,2.6,72.1),2.0,(-84,-44,54),(-24,9,86),mob=0)
if w=='plat12': va('plat12',(-75.5,-30.5,72.7),(-25,-2.4,68),1.9,(-80,-42,54),(-24,9,86),mob=0)
if w=='capdec': va('capdec',libre((-1.5,14,79.3),1.3),(-2.5,-26.4,97),1.0,(-16,-32,60),(48,22,104),mob=2.5)
if w=='frein': va('frein',(19.2,24.6,60.8),(41.8,21.2,64.5),1.35,(12,-2,54),(52,34,80),mob=3)
if w=='xt60a': va('xt60a',libre((-24.5,33.4,-18.5),1.8),libre((-36.1,13.5,-23.4),1.8),1.5,(-52,-24,-28),(4,46,-6),h=.5,marge=.15,mob=0)
if w=='f3a': va('f3a',libre((-46,13.5,-13.6),1.8),(0,0,-10),1.5,(-52,-26,-28),(24,46,-6),h=.5,marge=.15,mob=0)
if w=='xt60b': va('xt60b',libre((-24.5,40.6,-18.5),1.8),(0,0,-10),1.5,(-52,-26,-28),(24,46,-6),h=.5,marge=.15,mob=0)

if w=='u1': va('u1',(-76,-26,62),(-25,2.6,72.1),1.0,(-84,-44,54),(-24,9,86),h=.5,marge=.1,mob=0)
if w=='u2': va('u2',(-76,-15,67),(-25,2.6,72.1),2.1,(-84,-44,54),(-24,9,86),h=.4,marge=.1,mob=0)
if w=='c1': va('c1',(0.3,14,79.3),(-2.5,-26.4,97),.8,(-16,-32,60),(48,22,104),h=.6,marge=.1,mob=1)
if w=='f1': va('f1',(-46,14.1,-13),(0,0,-10),1.0,(-52,-26,-28),(24,46,-6),h=.4,marge=.05,mob=0)
if w=='f2': va('f2',(-30.1,13.5,-23.4),(-24.5,33.4,-18.5),1.0,(-52,-26,-28),(24,46,-6),h=.4,marge=.05,mob=0)
if w=='f4': va('f4',(-30.1,13.5,-23.4),(0,0,-10),1.0,(-52,-26,-28),(24,46,-6),h=.4,marge=.05,mob=0)
if w=='g1': va('g1',(-36.1,13.5,-22.6),(-30,33.7,-18.5),.75,(-52,2,-28),(-20,46,-6),h=.4,marge=.05,mob=0)
if w=='g2': va('g2',(-38,16,-13.5),(-30,33.7,-18.5),1.3,(-52,2,-28),(-20,46,-6),h=.4,marge=.05,mob=0)
if w=='g3': va('g3',(-36.1,13.5,-22.6),(-38,16,-13.5),.6,(-52,2,-28),(-20,46,-6),h=.3,marge=.05,mob=0)

if w=='g4': va('g4',(-36.1,13.5,-22.6),(-30,33.7,-18.5),1.3,(-52,2,-28),(-20,46,-6),h=.35,marge=.0,mob=0)
if w=='usb2': va('usb2',(-28,3.6,70),(-4.5,-8.5,91),2.35,(-32,-24,54),(14,14,96),h=.5,marge=.3,mob=1.0)

if w=='frein2': va('frein2',(45.2,13,66.3),(31.5,-8,94.3),1.3,(26,-16,60),(54,16,99),h=.5,marge=.3,mob=0)
