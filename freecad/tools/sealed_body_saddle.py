"""Sealed body: the saddle for the kits, and the parts that close the DEC shaft.
PIECE=selle | pied_ferme | tube_dec   T=100 fc.sh sealed_body_saddle.py     Study: drawn and checked in 3D, never built, never tested.
SB-10 = saddle SD-01 of the Saddle kit, revision C, with the collar of the V-ring of the DEC axis on its flat back, two notches that empty the pocket of the drawer, and without the hole of the safety cord: it came out behind the V-ring, 45.75 from the axis. The cord goes to a screw M5 with an eye in one of the four threads for accessories.
Axes: those of SD-01. z = 0 is the flat back, on the output ring of the reducer; z = -8.5 is the outside face of the DEC plate SB-02; the drawer is at -y.
SB-18 = cable tube SD-03 of the Saddle kit, with one line more: the small dam of the silicone ring that closes the DEC shaft. The files of the kit do not change.
SB_OUT=<folder> writes there instead of the repository, for a trial."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kitlib import *
OUT=os.environ.get('SB_OUT')
PLACE=App.Placement(App.Matrix(0,0,-1,-62.5, 0,1,0,0, 1,0,0,70)) # SB-10, SB-12, SD-02 to SD-06: from their axes to those of the mount, home position
FRAME=-8.5; LIP=2.7; SEAT,BORE=79,64.6                           # outside face of SB-02; lower edge of the collar from that face; seat of the V-ring V-80A; 0.3 clear of the output ring (64.0)

def livre(p,c):
    p.doc.License='GPL-3.0'; p.doc.LicenseURL='https://www.gnu.org/licenses/gpl-3.0.html'; p.doc.Comment='HEMY upgrade: study, drawn and checked in 3D, never built or tested'; p.doc.CreatedBy=''; p.doc.LastModifiedBy=''
    f=(OUT.rstrip('/')+'/'+codes.simple(codes.label(c))+'.step') if OUT else STEPS+codes.publie(c)
    if OUT: p.out=OUT.rstrip('/')+'/'+codes.simple(codes.label(c))+'.FCStd'
    s=p.body.Shape; p.bad+=[f'{len(s.Solids)} solids'] if len(s.Solids)!=1 else []; p.bad+=[] if s.isValid() else ['not valid']; p.grave=True; p.fin()
    os.makedirs(os.path.dirname(f),exist_ok=True); nom=codes.simple(codes.label(c)); o=p.doc.addObject('Part::Feature','x'); o.Label=nom; o.Shape=p.body.Shape.Solids[0]; import Import; Import.export([o],f); p.doc.removeObject(o.Name)
    t=open(f,encoding='utf-8').read(); t=re.sub(r"FILE_NAME\(.*?\);",f"FILE_NAME('{nom}','2000-01-01T00:00:00',('Author'),('Open CASCADE'),'Open CASCADE STEP processor','Open CASCADE','Unknown');",t,count=1,flags=re.S); open(f,'w',encoding='utf-8').write(t)
    b=s.optimalBoundingBox(False,False); print(f'    {b.XLength:.2f} x {b.YLength:.2f} x {b.ZLength:.2f} | {s.Volume/1000:.2f} cm3, {s.Volume/1000*(2.81 if c=="SB-10" else 1.0):.1f} g',flush=True)

def platine_rev_c(p,cord=True):
    """COPY of platine() of freecad/tools/kit_saddle.py, SD-01 rev C as committed in 6fa65ba, unchanged but p.fin() and the switch cord. When SD-01 changes, change it here too"""
    L=p.cote('length',120,'Length along the axis of the tube'); W=p.cote('width',100,'Width between the two edges'); v=p.cote('seat_height',18,'Height of the Vixen seat'); f=p.cote('floor',5,'Height of the floor of the drawer pocket and of the cable channel'); t=p.cote('clamped',12.5,'Metal under the heads of the M3x30 screws, as on v2.0'); E=p.cote('clamps_spacing',72,'Distance between the two clamps')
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
    if cord: p.trous('safety cord',XY(h),[(0,45.75)],d=5,why='A cord to the tube rings, in case both knobs come loose')

def selle():
    p=Piece('SB-10','Aluminium 7075-T6 only, machined · saddle SD-01 rev C with the collar of the V-ring'); platine_rev_c(p,cord=False); v0=p.body.Shape.Volume
    p.pad('collar of the V-ring',XY(FRAME+LIP),rond(SEAT)-rond(BORE),-FRAME-LIP,why='Seat of 79 for the V-ring V-80A (78 to 83 allowed), 0.3 clear of the output ring (64.0). Lower edge 2.7 from the frame: over the highest heads of the M3 screws. The flat back is the shoulder of the V-ring, 8.5 from the frame')
    p.cut('two notches that empty the pocket of the drawer',XY(5),rep(rond(8),[(-21.5,-47.5),(21.5,-47.5)]),why='With the end mill Ø8 of the outline, through the floor of 5. The water falls in the gap of 8.5 in front of the DEC plate, outside the V-ring')
    p.chanfrein('entry of the V-ring',entre(plan('z',FRAME+LIP),cyl(SEAT/2)),.5,1,why='The V-ring slides on without a cut'); print(f'    SD-01 rev C {v0/1000:.2f} cm3, {v0*2.7e-3:.0f} g',flush=True); livre(p,'SB-10')

def pied_ferme():
    """foot of the cable tube SD-03 rev C without the tube and without the opening: closes the DEC shaft of a mount that has no cable through it"""
    p=Piece('SB-12','Printed PA12 or ASA, as the cable tube SD-03 that it replaces · only for a saddle without drawer')
    p.pad('foot in the bore',XY(9.3),rond(44.5),2.7,why='As SD-03, closed: 0.8 mm above the end of the reducer. 1 mm thicker')
    p.pad('rim',XY(9.3),rond(44.5)-rond(39.6),5.7); p.pad('three tabs',XY(12.55),[fente((-27,0),(-21,0),8.4),fente((27,0),(21,0),8.4),fente((0,27),(0,21),8.4)],2.45,why='On the ledge, screwed from above')
    p.cut('three M3 countersunk screws',XY(15),[rond(3.4,(27,0)),rond(3.4,(0,27)),rond(3.4,(-27,0))],3)
    p.cut('opening of the rim: no cup on the closed foot',XY(16),rect(12,14,(0,-20)),4,why='The water leaves toward the drawer pocket')
    p.pad('dam of the silicone ring',XY(9.3),rond(37.4)-rond(35.6),.4,down=True,why='Keeps the silicone away from the shaft, which turns 100 times faster'); p.chanfrein('seats of the three countersunk screws',entre(plan('z',15),cyl(1.7)),1.4,3); livre(p,'SB-12')
def tube_dec():
    """runs cheminee() of kit_saddle.py on another part number, without its last line that saves the file of the kit, then adds the dam"""
    d=os.environ.get('KIT_DONE'); os.environ['KIT_DONE']='1'; import kit_saddle
    if d is None: del os.environ['KIT_DONE']
    kept=[]
    class Copie(Piece):
        def __init__(p,code,ref=''): Piece.__init__(p,'SB-18','Sintered PA12 (SLS) · cable tube SD-03 rev C with the dam of the silicone ring'); kept.append(p)
        def fin(p,*a,**k): return p
    kit_saddle.Piece=Copie; kit_saddle.cheminee(); p=kept[0]; p.fin=lambda:Piece.fin(p)
    p.pad('dam of the silicone ring',XY(9.3),rond(37.4)-rond(35.6),.4,down=True,why='Keeps the silicone away from the shaft, which turns 100 times faster. The only change against SD-03'); livre(p,'SB-18')
lance([selle,pied_ferme,tube_dec])
