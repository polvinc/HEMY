"""Main pulley of HEMY v2.1, SB-24: 70 teeth GT2, printed in PA12 (SLS), used twice (RA and DEC). It replaces the aluminium pulley A12, which stays as a spare.
T=100 fc.sh sealed_body_pulley.py     Study: drawn and checked in 3D, never built, never tested.
Axes of the part: z = 0 is the wide side, against the cover of the reducer (z_mount = 33.5 on RA, x_mount = -20.5 on DEC, as A12), +z goes to the end of the hollow shaft.
Files: the native part and its STEP file, or both in $OUT (a folder) for a trial.
What comes from A12, unchanged: 70 teeth, same place of the belt, passage of 19 for the cables.
What is different: the three M3 set screws of the hollow shaft no longer press on the plastic. Three M3x4 with a flat point stand out 2 (four turns after flush) and enter three slots, so the pulley cannot turn even if the nylon creeps;
the tooth gaps are 0.05 larger on every side, because sintered nylon comes out a little thick; the wide side stands 0.5 further from the cover of the reducer that turns under it."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
_done=os.environ.get('KIT_DONE'); os.environ['KIT_DONE']='1'
import kitlib, kit_weather
from kitlib import *; from kit_weather import entete
if _done is None: del os.environ['KIT_DONE']
OUT=os.environ.get('OUT')
N,PITCH,PLD=70,2.0,.254                                                  # GT2 belt, 2 mm
RP=N*PITCH/(2*math.pi); RE=RP-PLD                                        # pitch radius 22.282, outside radius 22.028
SLS=.05                                                                  # growth of the sintered surface: taken off the tooth gaps and the outside. To be corrected after a first print
BAS,HAUT,SEAT=.5,9.0,6.0                                                 # wide side, lip side, bottom of the recess = end of the hollow shaft (z 39.5 on the mount)
ARBRE,PAD,FREE=25.0,25.15,25.9                                           # hollow shaft of the reducer; three narrow pads that centre the pulley; relief between them
VIS=3.5                                                                  # height of the three set screws: 2.5 under the end of the shaft, read in the 3D model of the reducer
SLOT,LONG,FOND=2.8,3.4,15.0                                              # width of the slots (the M3 thread, 2.95, bites in it: no play), length along the shaft, radius of their bottom
def dent(d):
    """one tooth gap on the x axis, all its surfaces d larger. Same construction as pulley.py (A12)"""
    r1,r2,r3=.555+d,1.+d,.15; a=.4/RP; G=V(RE-.75+.555,0); dd=r2-r1; Re=RE-d
    u=V(math.cos(a),-math.sin(a)); p=G.dot(u); F=u*(p+math.sqrt(dd*dd-(G.Length**2-p*p))); D_=r2+r3; q=Re-r3
    k=(F.Length**2+q*q-D_*D_)/(2*F.Length*q); w=math.atan2(F.y,F.x)+math.acos(k); T=V(q*math.cos(w),q*math.sin(w))
    A=F+(G-F)*(r2/dd); K=F+(T-F)*(r2/D_); X=T*(Re/q); mir=lambda v:V(v.x,-v.y); up=V(Re+1,X.y); arc=lambda c,s,e,r:Part.Arc(s,c+((s+e)*.5-c).normalize()*r,e).toShape()
    E=[Part.Arc(A,G+V(-r1,0),mir(A)).toShape()]
    for f in(lambda v:v,mir): E+=[arc(f(F),f(A),f(K),r2),arc(f(T),f(K),f(X),r3),Part.LineSegment(f(X),f(up)).toShape()]
    dent.mouth=2*X.y; dent.tip=2*Re*math.sin(math.pi/N)-2*X.y; return Contour(kitlib._face(E+[Part.LineSegment(up,mir(up)).toShape()])),G.x-r1
def secteur(r,a,c):
    """slice of a circle, half angle a, round the direction c (degrees)"""
    P=[(r*math.cos(math.radians(c+x)),r*math.sin(math.radians(c+x))) for x in(-a,0,a)]; o=(0,0); L=[Part.LineSegment(V(*o),V(*P[0])),Part.Arc(*[V(*q) for q in P]),Part.LineSegment(V(*P[2]),V(*o))]; return Contour(kitlib._face([x.toShape() for x in L]))
def poulie():
    p=Piece('SB-24','Sintered PA12 (SLS), not dyed or dyed black, no blasting of the teeth · 2 pieces. Never made: check the run-out and do the brake test'); d=p.cote('outer_diameter',2*(RE-SLS),'44.056 less the growth of the sintered surface'); h=p.cote('height',HAUT-BAS,'0.5 less than A12, on the side of the reducer')
    p.pad('ring',XY(BAS),rond(d),h,why='Outside of the teeth')
    p.cut('passage of the cables',XY(HAUT),rond(19),HAUT-BAS,why='Same bore as the hollow shaft')
    p.cut('recess for the hollow shaft',XY(BAS),rond(FREE),SEAT-BAS,up=True,why='Its bottom rests on the end of the shaft')
    for i,a in enumerate((0,120,240)): p.pad(f'pad {i+1}',XY(SEAT),(secteur(14,20,a)-rond(PAD))&(rond(27)-rond(PAD)),SEAT-BAS,down=True,why='Three pads of 40 deg centre the pulley on the shaft. Too tight after the print: a few strokes of a scraper on them, and nowhere else')
    for i,a in enumerate((0,120,240)):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); p.cut(f'slot {i+1} of the set screw',PL((FOND*c,FOND*s,VIS),(-c,-s,0),(-s,c,0)),fente((0,-(LONG-SLOT)/2),(0,(LONG-SLOT)/2),SLOT),FOND-11,up=True,why='The M3 set screw (M3x4, flat point) comes out of the hollow shaft and stands 2 in it, 2 stay in the steel. The thread bites in the two sides: no play, and no pressure that could creep. The length takes a small error along the shaft')
    for i,a in enumerate((0,120,240)):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); p.cut(f'mark {i+1}',XY(HAUT),rect(6,1.2,(12*c,12*s),0,a),.6,why='Seen from the end of the shaft: turn the pulley until the three marks stand over the three set screws')
    p.chanfrein('entry of the recess',lambda sh:[f'Edge{i}' for i,q in enumerate(sh.Edges,1) if type(q.Curve).__name__=='Circle' and abs(q.Curve.Radius-PAD/2)<1e-4 and abs(q.BoundBox.ZMax-BAS)<1e-4 and abs(q.BoundBox.ZMin-BAS)<1e-4],.25)
    f,root=dent(SLS); g=p.cut('tooth gap',XY(HAUT),f,HAUT-BAS,why='GT2 profile of A12, 0.05 larger on every side'); p.polaire('70 teeth',g,N,why='GT2, pitch 2')
    print(f'    gap {dent.mouth:.3f} wide at the outside, bottom at radius {root:.3f}, tooth tip {dent.tip:.3f} wide',flush=True)
    p.doc.License='GPL-3.0'; p.doc.LicenseURL='https://www.gnu.org/licenses/gpl-3.0.html'; p.doc.Comment='HEMY upgrade: study, drawn and checked in 3D, never built or tested'; p.doc.CreatedBy=''; p.doc.LastModifiedBy=''
    q=p.body.Shape; p.bad+=[] if q.isValid() and len(q.Solids)==1 else ['not one valid solid']; nom=codes.simple(codes.label('SB-24')); p.out=f'{OUT}/{nom}.FCStd' if OUT else p.out; p.grave=True; p.fin()
    t=f'{OUT}/{nom}.step' if OUT else STEPS+codes.publie('SB-24'); os.makedirs(os.path.dirname(t),exist_ok=True); o=p.doc.addObject('Part::Feature','x'); o.Label=nom; o.Shape=q.Solids[0].copy(); import Import; Import.export([o],t); p.doc.removeObject(o.Name); entete(t,nom)
    b=q.optimalBoundingBox(False,False); print(f'    {b.XLength:.2f} x {b.YLength:.2f} x {b.ZLength:.2f} | {q.Volume/1000:.2f} cm3, {q.Volume/1000:.1f} g | {len(q.Faces)} faces',flush=True)
lance([poulie])
