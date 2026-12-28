"""HEMY v2.1, sealed body: SB-25, printed bracket of the Wi-Fi module LilyGO T-01 C3 inside the rear plate SB-04, behind the RA motor.
T=100 fc.sh sealed_body_wifi.py     Study: drawn and checked in 3D, never built, never tested.     SB_OUT=<folder> writes there instead of the repository, for a trial.
Axes: those of the mount. The flat back is on the inside face of SB-04 (x = 55). The module slides in from below, on the bench, before the bracket is screwed: its header goes along the slot, a hook closes the way out. The left edge is held by a lip, the right one by its two corners.
The module stands as on the main board: parts toward the motor (-x), pins toward the rear plate, in its pocket. Six wires are soldered to the pins; they end in a 2 x 4 header that goes into H2, pin 1 to pin 1.
Sizes of the module: 3D model of the mount v2.0 (24.75 x 14.8, board 1.2); a shop gives 24.5 x 14.5. To be measured on the real one."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kitlib import *
OUT=os.environ.get('SB_OUT'); XI=55.0                                                       # inside face of SB-04
YC,ZC=-33.8,94.0                                                                            # middle of the 2 x 4 header: it dips 1 into the pocket of SB-04, 0.3 from its rounded corner
ML,MW,MT,ME=24.75,14.8,1.2,2.79                                                             # module: length, width, thickness of its board, from its end to the middle of the header
FL,GAP,LIP,W=1.6,1.5,1.2,1.4                                                                # floor, groove, lips, walls
Y0,Y1=YC-MW/2-.2,YC+MW/2+.2; ZT=ZC+ME+.1; ZB=67.4; ZH=ZT-ML-.4                             # sides of the groove, its top, its bottom, top of the hook
SCREWS=[(-46.5,64.5),(-46.5,96.5)]                                                          # WB of sealed_body.py
b=lambda y0,y1,z0,z1:poly([(y0,z0),(y1,z0),(y1,z1),(y0,z1)])
def bracket():
    p=Piece('SB-25','Printed PA12 or ASA, 0.2 mm layers, flat back down, no support'); x1=XI-FL; x2=x1-GAP
    p.pad('floor',YZ(XI),poly([(-50,60.5),(Y0-W,60.5),(Y0-W,ZB),(Y1+W,ZB),(Y1+W,89.9),(Y1-.2,89.9),(Y1-.2,ZT+4.2),(-50,ZT+4.2)],[2,1,0,1,0,0,1,2]),FL,down=True,why='On the inside face of the rear plate')
    p.pad('strip of the two screws',YZ(x1),poly([(-50,60.5),(Y0-W,60.5),(Y0-W,ZT+4.2),(-50,ZT+4.2)],[2,1,0,2]),.8,down=True,why='2.4 in all under the heads: M3x6 goes 3.6 into the 4.5 of thread')
    p.pad('stop above the module',YZ(x1),b(Y0-W,Y1-.2,ZT,ZT+4.2),1.2,down=True,why='The end of the module board rests on it. 1.3 behind the connectors J8 and J9 of the link board')
    p.pad('two walls',YZ(x1),[b(Y0-W,Y0,ZB,ZT),b(Y1,Y1+W,ZB,89.9)],GAP+LIP,down=True,why='The right one stops 0.8 under the driver of the RA motor')
    p.pad('left lip',YZ(x2),b(Y0,Y0+1.1,ZB,92.4),LIP,down=True,why='It holds 0.9 of the left edge of the module. None on the right: in the 3D model a part 3.8 x 5.2 stands 0.4 from that edge, it would not pass along a lip')
    p.pad('foot of the right corner, top',YZ(x1),b(Y1-2.2,Y1-.2,ZT,ZT+4.2),GAP,down=True)
    p.pad('right corner, top',YZ(x2),b(Y1-2.2,Y1-.2,ZT-1.1,ZT+4.2),LIP,down=True,why='Holds the upper right corner of the module, above that part')
    p.cut('slot for the header of the module',YZ(XI),b(YC-5.4,YC+5.4,ZB-1,ZT),FL+1,up=False,why='Open at the bottom: the header, 10.2 x 5.1, goes along it')
    p.pad('right corner, bottom',YZ(x2),poly([(Y1,ZH+1.3),(Y1-1,ZH+1.3),(Y1-1,ZH-.6),(Y1,ZH-1.8)]),LIP,down=True,why='On the hook: holds the lower right corner once the leg has come back')
    p.pad('hook',YZ(x1),poly([(Y1,ZH),(Y1-1,ZH),(Y1-1,ZH-.6),(Y1,ZH-1.8)]),GAP,down=True,why='The right leg bends by 0.8 on the bench and comes back behind the module. Once the bracket is screwed, it no longer has the room to open by itself')
    p.trous('two screws M3x6',YZ(XI),SCREWS,d=3.4,why='Button head. Into the blind threads of SB-04')
    s=p.body.Shape; nom=codes.simple(codes.label('SB-25')); f=f'{OUT.rstrip("/")}/{nom}.step' if OUT else STEPS+codes.publie('SB-25')
    if OUT: p.out=f'{OUT.rstrip("/")}/{nom}.FCStd'
    p.doc.License='GPL-3.0'; p.doc.LicenseURL='https://www.gnu.org/licenses/gpl-3.0.html'; p.doc.Comment='HEMY v2.1: study, drawn and checked in 3D, never built or tested'; p.doc.CreatedBy=''; p.doc.LastModifiedBy=''
    p.bad+=[] if s.isValid() and len(s.Solids)==1 else ['not one valid solid']; p.grave=True; p.fin(); os.makedirs(os.path.dirname(f),exist_ok=True)
    o=p.doc.addObject('Part::Feature','x'); o.Label=nom; o.Shape=s.Solids[0]; import Import; Import.export([o],f); p.doc.removeObject(o.Name)
    t=open(f,encoding='utf-8').read(); t=re.sub(r"FILE_NAME\(.*?\);",f"FILE_NAME('{nom}','2000-01-01T00:00:00',('Author'),('Open CASCADE'),'Open CASCADE STEP processor','Open CASCADE','Unknown');",t,count=1,flags=re.S); open(f,'w',encoding='utf-8').write(t)
    q=s.optimalBoundingBox(False,False); print(f'    {q.XLength:.2f} x {q.YLength:.2f} x {q.ZLength:.2f} | {s.Volume/1000:.2f} cm3 | {len(s.Faces)} faces',flush=True)
def module():
    """the module and its wires, for the checks and the pictures: boxes from the 3D model of the mount v2.0"""
    B=lambda x0,x1,y0,y1,z0,z1:Part.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0)); xp=XI-FL; xf=xp-MT; z1=ZC+ME; O=[('board',B(xf,xp,YC-MW/2,YC+MW/2,z1-ML,z1)),('plastic of the header',B(xp,xp+2.58,YC-5.1,YC+5.1,ZC-2.54,ZC+2.54)),('parts',B(xf-1.65,xf,YC-3.5,YC+4.5,ZC-14.2,ZC-5.5))]
    for i in range(4):
        for j in(0,1): y,z=YC-3.81+2.54*i,ZC-1.27+2.54*j; O.append((f'pin {i}{j}',B(xf-.9,xp+8.4,y-.32,y+.32,z-.32,z+.32))); O.append((f'sleeve {i}{j}',Part.makeCylinder(.95,5.6,V(xp+2.6,y,z),V(1,0,0))))
    return O
if __name__=='__main__' or not os.environ.get('KIT_DONE'): lance([bracket])
