"""Angle at which each end switch of the Polar Base trips: its roller, held at the click, starts to touch the cam P18 or the plate B01. Run with freecadcmd."""
import sys,math,os; sys.stdout.reconfigure(encoding='utf-8'); sys.dont_write_bytecode=True; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import FreeCAD as App, Part, monture as m; V=App.Vector
def mat(r): return App.Placement(App.Matrix(*[x for l in r for x in l],0,0,0,1))
def corps(n): d=App.openDocument(m.RACINE+'parts/polar-base/HEMY Polar Base - '+n+'.FCStd',True); s=next(o for o in d.Objects if o.TypeId=='PartDesign::Body').Shape.copy(); s.Placement=App.Placement(); return s
cam,b01=corps('Switch cam with pointer (kit)'),corps('Tripod plate'); H=(-3.3,5.95); ARM=math.hypot(14.5-H[0],14.5-2.4-H[1])
def centre(d):   # centre of the roller (a, h) when it is pressed d past the click
    t=math.asin((14.5-2.4-H[1]-d)/ARM); return H[0]+ARM*math.cos(t),H[1]+ARM*math.sin(t)
AS=math.radians(-128); R=45+14.5-.7; c,n=math.cos(AS),math.sin(AS); alt=lambda a,h:(14+R*c+14.5*n-n*a-c*h,62.5+R*n-14.5*c+c*a-n*h)
def gal(axe,p,L,r=2.4): return Part.makeCylinder(r,L,p,axe)
def jeu_alt(lat,d):
    y,z=alt(*centre(d)); g=gal(V(1,0,0),V(-72.4,y,z),3.2); s=cam.copy(); s.Placement=mat(m.pose24(lat,0)['b4']); return g.distToShape(s)[0],g.common(s).Volume
XP,YP=68.988369,-53.5; XM,ZM=51.291305,29.15
def jeu_az(az,d,plus):
    a,h=centre(d); g=gal(V(0,0,1),V(XP-h,YP-a,6.9-1.6),3.2) if plus else gal(V(0,1,0),V(XM-a,-75.6,ZM-h),3.2); s=b01.copy(); s.Placement=App.Placement(V(),App.Rotation(V(0,0,1),-az)); return g.distToShape(s)[0],g.common(s).Volume
def seuil(f,a,b):   # angle where the roller, held at the click, starts to touch
    s=f(a)[1]>1e-6
    for _ in range(24):
        c=(a+b)/2
        if (f(c)[1]>1e-6)==s: a=c
        else: b=c
    return (a+b)/2
print('SEUIL altitude basse',round(seuil(lambda q:jeu_alt(q,0),24,19.7),3),'(prévu 20,446)'); print('SEUIL altitude haute',round(seuil(lambda q:jeu_alt(q,0),60,65.3),3),'(prévu 64,675)')
print('SEUIL AZ+',round(seuil(lambda q:jeu_az(q,0,True),-6,-8.29),3),'(prévu -7,810)'); print('SEUIL AZ-',round(seuil(lambda q:jeu_az(q,-.5,False),5.5,8.29),3),'(prévu 7,646)')
