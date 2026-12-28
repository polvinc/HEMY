"""HEMY v2.1, sealed body: SB-28, support of the counterweight bar, on the four blind M6 of the rear plate SB-04. It takes the place of the plate CW-01 of the Counterweight kit.
T=100 fc.sh sealed_body_counterweight.py     Study: drawn and checked in 3D, calculated, never built, never tested.     SB_OUT=<folder> writes there instead of the repository, for a trial.
Axes of the part: Z = away from the body, 0 on the rear plate; X and Y = Y and Z of the mount; origin on the axis of the bar (z = 60 on the mount, 10 lower than the DEC axis).
From the kit, unchanged: bar of 20 x 230 with its stud M12 x 1.75, weight of 5 kg at most, the two collars DIN 705 A20 (the outer one is the safety stop), label, rules of use.
Why not CW-01, even with new holes: it is 116 x 117. In its four positions it cuts through the push button and the foot of the Wi-Fi antenna, it stands out over the two doors, and its window for the old connectors takes metal away under the head of one of the four M6 (measured in 3D).
Rule of the kit, unchanged: the counterweight does not raise the weight allowed. The RA brake must hold the telescope alone.
bought() and kit(): the four new screws, and the parts of the kit at their place, in the form of achetes() and kits() of sealed_body.py."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
_done=os.environ.get('KIT_DONE'); os.environ['KIT_DONE']='1'
from kitlib import *; from kit_weather import entete
if _done is None: del os.environ['KIT_DONE']
OUT=os.environ.get('SB_OUT')
X1,ZB=67.0,60.0                                                          # on the mount: outside face of SB-04 (x), axis of the bar (z). X1 of sealed_body.py, middle of its CW
AX,AY=36.0,22.5                                                          # the four M6: 72 x 45, as CW of sealed_body.py
W,HT=92.0,54.0                                                           # outline. 54 and not more: the top edge is at z 87 on the mount, the ring of the push button (22 at most, centre y 38, z 98.5) starts at 87.5
T,TS=16.0,9.5                                                            # thickness under the bar; under the heads of the screws: M6x16 then goes 6.5 into the 7 of thread
BAR=32.0                                                                 # height of the thick band: 1.5 from the heads of the screws
REL,RW=1.0,58.0                                                          # hollow in the back, depth and width: SB-04 is only 3 thick behind it (its pocket is 57 wide)
PLACE=App.Placement(App.Matrix(0,0,1,X1, 1,0,0,0, 0,1,0,ZB))              # from the axes of the part to those of the mount
def support():
    p=Piece('SB-28','6061-T6, 3-axis milling from two sides · blasted and anodised like SB-04, its M12 thread plugged'); t=p.cote('thickness',T,'From the rear plate to the face on which the shoulder of the bar rests'); s=p.cote('screw_seat',TS,'Under the heads of the four M6x16: +0.1 / -0.1'); b=p.cote('band',BAR,'Height of the thick band that carries the bar')
    p.pad('plate',XY(),rect(W,HT,(0,0),4),s,why='Same shape turned by half a turn: it cannot be put on the wrong way round. 0.5 under the ring of the push button, inside the doors: nothing has to come off to open them')
    p.pad('band that carries the bar',XY(s),rect(W,b),t-s,why='From one pair of screws to the other: this is what bends when the bar is pushed sideways. The two steps are cut in one pass each, no counterbore')
    p.conge('foot of the band',entre(plan('z',s),mur,lambda m:abs(abs(m.y)-BAR/2)<.01),1,2,why='End mill with a corner radius of 1. 0.5 from the heads of the screws')
    p.cut('hollow in the back',XY(),rect(RW,HT+2),REL,up=True,why='The part rests only on two pads of 17 x 54, over the two thick sides of SB-04, never on the 3 of metal behind the board. Open at both ends: water runs out')
    p.trous('M12 x 1.75 - bar',XY(t),[(0,0)],filet='M12',why='Through: no flat bottom to cut, and a stud of 10 to 15 never reaches SB-04. 13 of full thread')
    p.trous('four screws M6x16',XY(s),[(i*AX,j*AY) for i in(-1,1) for j in(-1,1)],d=6.4,why='6.4 and not 6.6: 1.3 of metal stays beside the hole')
    p.chanfrein('entry of the M12',lambda sh:[f'Edge{i}' for i,q in enumerate(sh.Edges,1) if type(q.Curve).__name__=='Circle' and abs(q.Curve.Radius-5.1)<.15 and abs(q.BoundBox.ZMax-T)<1e-4 and abs(q.BoundBox.ZMin-T)<1e-4],1.4,1,why='As CW-01')
    p.chanfrein('exit of the M12',lambda sh:[f'Edge{i}' for i,q in enumerate(sh.Edges,1) if type(q.Curve).__name__=='Circle' and abs(q.Curve.Radius-5.1)<.15 and abs(q.BoundBox.ZMax-REL)<1e-4 and abs(q.BoundBox.ZMin-REL)<1e-4],.5,1)
    p.chanfrein('edge of the band',entre(plan('z',t),mur,lambda m:max(abs(m.x)-W/2,abs(m.y)-BAR/2)>-.01),.3,4,why='The other outside edges have none: 1.3 of metal beside the holes must stay. Broken by hand, 0.1')
    s0=p.body.Shape.copy()
    p.texte('rules',XY(t),[('MAX',4.5,(-28.5,3)),('5 kg',4.5,(-28.5,-6.5)),('CENTRE',3.5,(28.5,5)),('180 mm MAX',3.5,(28.5,-1.75)),('FROM HERE',3.5,(28.5,-8.5))],.4,why='Middle of the weight at 180 at most from this face = 263 from the RA axis. The other lines are on the label of the kit')
    p.texte('rules, lower and upper step',XY(TS),[('DO NOT LIFT OR LEAN',3.5,(0,20.4)),('OUTER COLLAR ALWAYS',3.5,(0,-23.9))],.4)
    s1=p.body.Shape; nom=codes.simple(codes.label('SB-28')); d=OUT.rstrip('/')+'/' if OUT else None; f=lambda plus='':f'{d}{nom}{plus}.step' if d else STEPS+codes.publie('SB-28',plus)
    if d: p.out=f'{d}{nom}.FCStd'
    p.doc.License='GPL-3.0'; p.doc.LicenseURL='https://www.gnu.org/licenses/gpl-3.0.html'; p.doc.Comment='HEMY v2.1: study, drawn and checked in 3D, never built or tested'; p.doc.CreatedBy=''; p.doc.LastModifiedBy=''
    p.bad+=[] if s1.isValid() and len(s1.Solids)==1 else ['not one valid solid']; p.grave=True; p.fin()
    import Import; os.makedirs(os.path.dirname(f()),exist_ok=True)
    for q,plus in((s1,''),(s0,' without text')): o=p.doc.addObject('Part::Feature','x'); o.Label=nom; o.Shape=q.Solids[0].copy(); Import.export([o],f(plus)); p.doc.removeObject(o.Name); entete(f(plus),nom)
    q=s1.optimalBoundingBox(False,False); print(f'    {q.XLength:.2f} x {q.YLength:.2f} x {q.ZLength:.2f} | {s1.Volume/1000:.2f} cm3, {s1.Volume/1000*2.70:.0f} g | {len(s0.Faces)} faces without the text',flush=True)
def bought():
    """(name, shape in its own axes, note, colour, [(moves with, place on the mount)]), as achetes() of sealed_body.py. Screw: 0 under the head, head toward +Z"""
    s=Part.makeCylinder(3,16,V(0,0,-16)).fuse(Part.makeCylinder(5,6)).removeSplitter().cut(Part.Face(Part.makePolygon([V(5/math.sqrt(3)*math.cos(math.radians(60*i)),5/math.sqrt(3)*math.sin(math.radians(60*i)),3) for i in range(7)])).extrude(V(0,0,4)))
    return [('SB Screw M6x16 socket head',s,'ISO 4762, A2-70. 4 pieces: support SB-28 of the counterweight on SB-04. 4 N.m, medium threadlocker. No washer: 6.5 in the 7 of thread, a longer or a shorter screw does not fit',(.75,.76,.78),[('body',PLACE*App.Placement(V(i*AX,j*AY,TS),App.Rotation())) for i in(1,-1) for j in(1,-1)])]
def kit(centre=180.0,width=40.0):
    """parts of the Counterweight kit: {key of monture.py: [places on the mount]}. centre = middle of the weight from the face of SB-28; width = of the weight drawn in the library"""
    M=lambda *r:App.Placement(App.Matrix(*r,0,0,0,1)); x=X1+T; a,b=x+centre-width/2,x+centre+width/2
    return {'barre':[M(0,0,1,x, 1,0,0,0, 0,1,0,ZB)],'poids':[M(0,0,1,x+centre, -1,0,0,0, 0,-1,0,ZB)],'bague':[M(0,0,1,a-14, 0,-1,0,0, 1,0,0,ZB),M(0,0,1,b, 0,-1,0,0, 1,0,0,ZB)]}
if __name__=='__main__' or not os.environ.get('KIT_DONE'): lance([support])
