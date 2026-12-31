"""HEMY v2.1, sealed body: SB-25 and SB-29, the two printed parts that hold the Wi-Fi module LilyGO T-01 C3 on the inside face of the rear plate SB-04, behind the RA motor.
T=100 fc.sh sealed_body_wifi.py     Study: drawn and checked in 3D, never built, never tested.     SB_OUT=<folder> writes there instead of the repository, for a trial.
How it holds: the header end of the module goes under two fixed corners of the bracket SB-25, and the clamp SB-29, under one of the two M3 screws, presses the other end. Two ridges take up the play. Nothing clips.
To change the module: one screw out, clamp off, slide the module down by 2, lift it off. The bracket stays.
Axes: those of the mount. The flat back of SB-25 is on the inside face of SB-04 (x = 55). The module stands as on the main board: parts toward the motor (-x), pins toward the rear plate, in its pocket, header at the top.
Six wires are soldered to the pins; they end in a 2 x 4 header that goes into H2, pin 1 to pin 1.
Sizes of the module read on the picture of the maker (github.com/Xinyuan-LilyGO/T-01C3, about 0.2 mm): 14.5 x 24.5, parts up to 0.2 mm from its long edges, none on the 5.4 mm of its printed antenna, 0.9 free at the header end.
So nothing may hold it by its long edges. Its thickness, 1.2, comes from the 3D model of the mount v2.0. To be measured on the real one."""
import sys, os; sys.path.insert(0,os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)))
from kitlib import *
OUT=os.environ.get('SB_OUT'); XI=55.0                                                       # inside face of SB-04
YC,ZC=-33.8,94.0                                                                            # middle of the 2 x 4 header: it dips 1 into the pocket of SB-04, 0.3 from its rounded corner
ML,MW,MT,ME=24.5,14.5,1.2,2.79                                                              # module: length, width, thickness of its board, from its end to the middle of the header
FL,GAP,LIP,ARM,XF,FOOT=1.6,1.3,1.4,2.1,50.0,2.4                                                      # floor, height for the board of the module (0.1 more than it), lips, arm of the clamp, front face of the clamp, plastic under the screw heads without the floor
X1=XI-FL; X2=X1-GAP; ZT=ZC+ME+.11; ZA=ZT-.11-ML                                             # floor, under the lips, stop above the module, lower end of the module
YL,YR=YC-MW/2-.35,YC+MW/2+.15; Y0,Y2=-50.0,-43.0; ZB,ZH=60.5,ZT+4.0; ZS=ZA-3.0              # left wall, right edge, strip of the screws, bottom, top, lower edge of the arm
SCREWS=[(-46.5,64.5),(-46.5,96.5)]                                                          # WB of sealed_body.py, before MOVE
MOVE=-1.5                                                                                   # since 31 December 2026 the bracket, its clamp, the module and the two threads stand 1.5 nearer to the door -Y than drawn here: room for the module D4184 beside the board ERB. The two printed parts do not change
b=lambda y0,y1,z0,z1:poly([(y0,z0),(y1,z0),(y1,z1),(y0,z1)])
def end(p,code):
    s=p.body.Shape; nom=codes.simple(codes.label(code)); f=f'{OUT.rstrip("/")}/{nom}.step' if OUT else STEPS+codes.publie(code)
    if OUT: p.out=f'{OUT.rstrip("/")}/{nom}.FCStd'
    p.doc.License='GPL-3.0'; p.doc.LicenseURL='https://www.gnu.org/licenses/gpl-3.0.html'; p.doc.Comment='HEMY v2.1: study, drawn and checked in 3D, never built or tested'; p.doc.CreatedBy=''; p.doc.LastModifiedBy=''
    p.bad+=[] if s.isValid() and len(s.Solids)==1 else ['not one valid solid']; p.grave=True; p.fin(); os.makedirs(os.path.dirname(f),exist_ok=True)
    o=p.doc.addObject('Part::Feature','x'); o.Label=nom; o.Shape=s.Solids[0]; import Import; Import.export([o],f); p.doc.removeObject(o.Name)
    t=open(f,encoding='utf-8').read(); t=re.sub(r"FILE_NAME\(.*?\);",f"FILE_NAME('{nom}','2000-01-01T00:00:00',('Author'),('Open CASCADE'),'Open CASCADE STEP processor','Open CASCADE','Unknown');",t,count=1,flags=re.S); open(f,'w',encoding='utf-8').write(t)
    q=s.optimalBoundingBox(False,False); print(f'    {q.XLength:.2f} x {q.YLength:.2f} x {q.ZLength:.2f} | {s.Volume/1000:.2f} cm3 | {len(s.Faces)} faces',flush=True)
def bracket():
    p=Piece('SB-25','Printed PA12 or ASA, 0.2 mm layers, flat back down, no support')
    p.pad('floor',YZ(XI),poly([(Y0,ZB),(Y2,ZB),(Y2,ZS-1.8),(YR+.2,ZS-1.8),(YR+.2,89.9),(YR,89.9),(YR,ZH),(Y0,ZH)],[2,1,1,1,0,0,1,2]),FL,down=True,why='On the inside face of the rear plate. The clamp SB-29 lies on its lower part')
    p.pad('stop above the module',YZ(X1),b(Y2+.2,YR,ZT,ZH),GAP+LIP,down=True,why='The end of the module board rests on it. 1.1 behind the connector J8 of the link board')
    p.pad('boss of the upper screw',YZ(X1),poly([(Y0,92.4),(Y2+.2,92.4),(Y2+.2,ZH),(Y0,ZH)],[1,0,0,2]),FOOT,down=True,why='4 of plastic under the head, floor included: 4 of the M3x8 in the 4.5 of thread')
    p.pad('ledge under the clamp',YZ(X1),b(Y2+.2,YR+.2,ZS-1.8,ZS-.2),2,down=True,why='With the end of the left wall: the clamp cannot turn round its screw')
    p.pad('left wall',YZ(X1),b(Y2+.2,YL,ZA+5.1,ZT),GAP-.1,down=True,why='Guide for the module, no lip: it has parts up to its edge')
    p.pad('left corner',YZ(X2),b(Y2+.2,YL+2.2,ZT-.8,ZT),LIP,down=True,why='Over 0.7 of the end of the module board, beside the first solder joint and above the LED')
    p.pad('right corner',YZ(X2),b(YR-2.2,YR,ZT-2,ZT),LIP,down=True,why='Over 1.9 of the end of the module board: no part in this corner')
    p.cut('window for the header of the module',YZ(XI),b(YC-5.3,YC+5.3,ZC-2.54-2.25,ZC+2.54+.2),FL+1,up=False,why='The plastic of the header, 10.2 x 5.1, holds the module sideways. 2 longer downward: the module goes in there, then slides up under the two corners')
    p.trous('two screws M3x8',YZ(XI),SCREWS,d=3.4,why='Into the blind threads of SB-04, the lower one through the clamp'); end(p,'SB-25')
def clamp():
    p=Piece('SB-29','Printed PA12 or ASA, 0.2 mm layers, flat front down, no support')
    p.pad('foot',YZ(X1),poly([(Y0,ZB),(Y2,ZB),(Y2,68.2),(Y0,68.2)],[2,1,0,0]),FOOT,down=True,why='Under the lower screw: 4 of plastic under the head, floor of the bracket included, and 4 of the M3x8 in the 4.5 of thread')
    p.pad('shoulder',YZ(X1),poly([(Y0,68.2),(Y2,68.2),(Y2,ZS),(YR+.2,ZS),(YR+.2,ZA-.15),(Y2,ZA-.15),(Y2,ZA+4.8),(Y0,ZA+4.8)],[0,0,0,1,0,0,0,2]),X1-XF,down=True,why='Lies on the floor of the bracket, just under the module: the module cannot slide down')
    p.pad('arm',YZ(XF+ARM),b(Y2-1,YR+.2,ZA-1,ZA+4.8),ARM,down=True,why='Over the 4.8 mm of the printed antenna: no part there. The module uses the antenna outside, through its U.FL socket')
    for y in(YC-5.2,YC+5.3): p.pad('ridge that presses the module',YZ(XF+ARM+.3),b(y-.5,y+.5,ZA+.6,ZA+4.4),.3,down=True,why='0.2 more than the space left by a module of 1.2: the arm bends by 0.2 and presses with about 1 N (calculated). It takes up the play of the print')
    p.trous('screw M3x8',YZ(X1),SCREWS[:1],d=3.4,why='Button head'); end(p,'SB-29')
if os.path.basename(sys.argv[-1])=='sealed_body_wifi.py' and not os.environ.get('KIT_DONE'): lance([bracket,clamp])      # also imported, for its sizes, by sealed_body_connectors.py
