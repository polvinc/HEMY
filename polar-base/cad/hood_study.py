#!/usr/bin/env python3
"""STUDY, not part of the base yet: a printed hood over both motors, belts and pulleys. Designed and calculated only.

    python hood_study.py FOLDER        # writes the STEP and the STL there

One piece, frame of the azimuth plate (params.py). It turns with the base in azimuth and does not lean: the altitude motor moves inside it.
It slides on from the south. Three screws: two M3 x 8 in new M3 threads of PL-B07 (WEST), one M4 x 10 in the free third thread of the east cheek.
Outer shape: the volume below a few flat faces, each 3.5 to 4 mm from what the motors sweep from 30.5 to 60.5 deg. Print it roof down."""
import sys
import math, json, build123d as bd, model as m, motors as k, params as p
T=2.0; ZB=-8.0; ZT=75.0; YN=-69.5; YW=-21.0; XB=-52.5; XE=50.4
R2=math.sqrt(2)
EXTRA=dict(e2=((1,-2,1),130.48),w2=((-1,-2,1),130.29),w4=((-2.4,-1.1,1),111.42))
_L=dict(roof=((0,0,1),74.42),slope=((0,-1,1),120.77),lean=((0,-37,18.3),126.65),south=((0,-1,0),132.57),eastf=((1,0,1),70.31),east=((1,0,0),XE),
        westf=((-1,0,1),80.51),west=((-1,0,0),76.5),cse=((1,-1,1),119.86),csw=((-1,-1,1),119.48),pse=((1,-1,0),120.28),psw=((-1,-1,0),123.68),**EXTRA)
PL={k:(tuple(c/math.hypot(*n) for c in n),d) for k,(n,d) in _L.items()}      # each face: 2 mm of wall, then 2 mm to the parts that move, 1.5 to the others
def body(o,lo,y1):
    s=m.box(-90,70,-150,y1,lo,90)
    for n,d in PL.values(): s=bd.split(s,bisect_by=bd.Plane(origin=tuple(c*(d-o) for c in n),z_dir=n),keep=bd.Keep.BOTTOM)
    return s
def yz(pts,x0,x1): return bd.Plane(origin=(x0,0,0),x_dir=(0,1,0),z_dir=(1,0,0)).location*m.prism(pts,0,x1-x0)
WEST=((-62.5,50.5),(-45.0,50.5)); EAST=p.CHEEK_M4[2]
def hood(name=True):
    out,inn=body(0,ZB,YW),body(T,ZB-5,YW+1)
    s=(out-inn)&(m.box(-95,XB-.2,-150,YW,ZB-1,95)+m.box(XB-.2,95,-150,YN,ZB-1,95))
    # two pads on the outer face of PL-B07, for two screws M3 in new threads of PL-B07
    s+=m.box(XB-3.2,XB-.2,-69,-38.5,44.8,70)&out
    for y,z in WEST: s-=m.cyl_x(3.4,-95,-50,y,z)+m.cyl_x(6.8,-95,XB-3.2,y,z)
    s-=m.cyl_x(22,-90,XB-12,p.Y_AZ,p.Z_AZ)                          # socket spanner of 13 on the head of the azimuth screw
    # tongue on the east cheek, below the cone screw, third thread M4 of the cheek
    y,z=EAST
    s+=yz([(-72,ZB),(-72,28),(-66,28),(-26,33),(y-1,33.6),(y+5,31.5),(y+6.5,27),(y+4,21.5),(-54,21.0),(-60,14),(-60,ZB)],XE-2.6,XE)
    s+=m.cyl_x(8.0,p.X_OUT+.1,XE,y,z); s-=m.cyl_x(4.5,40,60,y,z)
    for x in range(-34,38,12): s-=bd.Pos(x,-133,7)*bd.Box(4,20,14)   # air
    # two slots for the tie of the cable of the mount, on the south-east corner
    n,d=PL['pse']; c=bd.Plane(origin=((d-3)*n[0],(d-3)*n[1],14.),x_dir=(1/R2,1/R2,0),z_dir=n)
    for q in (-5.2,5.2): s-=c.location*bd.Pos(q,0,3)*bd.Box(1.8,3.4,12)
    if name:
        n,d=PL['lean']; o=tuple(c*d for c in n); pl=bd.Plane(origin=(-12,-(d-n[2]*37)/-n[1]*1. if 0 else (d-37*n[2])/n[1],37),x_dir=(1,0,0),z_dir=n)
        t=bd.extrude(pl*bd.Text('HEMY',font_size=17,font='Arial',font_style=bd.FontStyle.BOLD),amount=-.8); s-=t
    return s
if __name__=='__main__':
    D=sys.argv[1].rstrip('/')+'/'
    h=hood(); print('solids',[round(q.volume) for q in h.solids()],'valid',h.is_valid,'cm3',round(h.volume/1000,1),'ASA g',round(h.volume*1.07e-3)); print(h.bounding_box())
    bd.export_step(h,D+'hood_study.step'); bd.export_stl(h,D+'hood_study.stl')
