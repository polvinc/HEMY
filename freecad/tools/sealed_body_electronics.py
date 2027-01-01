"""HEMY v2.1, sealed body: the electronics in the pocket of the rear plate SB-04. Board FYSETC ERB V2.0 on three posts, three small modules on foam tape beside it, and their plugs. Drawn and checked in 3D, never built, never tested.
Used by sealed_body.py (posts, bought parts) and by sealed_body_assembly.py (screws). It writes nothing.
Every wire that crosses from the body to this plate has a plug that can be reached through a door: the plate goes on last, with its own wires already in place. See the notes of the cables in json/cables-v2.1.json.
The board is the one of the Polar Base: its sizes come from polar-base/cad/electronics_box.py (maker's files; nobody has measured a real board), its shape from polar_base_box.py.
Axes of the mount: parts of the board toward the motors (-x), USB end down, motor sockets on the side +Y in front of the DEC motor, rows of GPIO pins on the side -Y. place(): x along the board, 0 at its USB end; y across it, 0 at the edge of the pin rows; z = 0 on the side of the parts, + toward the motors.
Why the USB end is down: the other way up, the wires of the GEAR motor plug go 3 mm into the support of the RA motor. This way up, the 4-way strip on J8 passes 0.6 above that support."""
import os, sys; sys.path.insert(0,os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)))
import FreeCAD as App, Part, polar_base_box as pb
V=App.Vector; b=pb.b
XF=64.0                                        # floor of the pocket of SB-04
POST=5.0                                       # height of the three posts: air behind the board, for the solder joints and for the two wires of the 12 V
XB=XF-POST; X=XB-b.PCB_T                       # back of the board, side of its parts: 59 and 57.2
Y0,Z0=-10.05,23.6                              # edge of the pin rows, USB end. The other long edge is 0.85 from the wall of the pocket, the upper end 0.6
POSTS=[(round(Y0+y,2),round(Z0+x,2)) for x,y in b.HOLES]      # (y, z): 22.16 36.94, -4.51 73.13, -4.51 110.6
J8=(10.25,3.34); GPIO=(82.26,(3.15,5.69,8.23)); STRIP=8.5; P=2.54      # middle of the first pin of J8; GPIO rows: pin 1 (upper end) along the board, then the three rows across it, the signals at 8.23; height of a female strip
_m=lambda *r:App.Placement(App.Matrix(*r,0,0,0,1))
place=_m(0,0,-1,X, 0,1,0,Y0, 1,0,0,Z0)
SCREWS=[_m(0,0,-1,X-1.65, 0,1,0,y, 1,0,0,z) for y,z in POSTS]      # S17, M3x6 button head: 0 on top of the head, tip toward -Z. 4.2 of thread in the post
TAPE=1.0                                       # double-sided foam tape
MODULES=[('SB Boost converter MT3608',(36.0,17.0,14.0),(-18.875,14.5),(.10,.22,.50),'12 V to the 24 V of the brake. Input end down'),
         ('SB MOSFET module D4184',(34.0,17.0,12.0),(-18.875,60.3),(.10,.35,.20),'Switches the brake. Its four power terminals down, 9.8 above the boost converter: the wires go in there. Trigger end up'),
         ('SB FRAM memory board',(20.0,15.5,5.0),(-19.0,95.5),(.35,.12,.40),'Keeps the position without the 12 V. Its row of eight holes on the side of the ERB board')]      # name, length along z, width along y, height, (middle in y, lower end in z), colour, what for
GREEN=(8.2,(30.2,26.7,23.2,19.7))              # contacts 1 to 4 of the green socket, on the underside of the board: along it and across it. Read on the picture of the maker, about 0.3 mm
SOCK3={'ENCODER':12.23,'SERVO':19.03,'ENDSTOP':25.83,'SENSOR':32.63}; SX3=(43.95,46.45,48.95)      # the four 3-way sockets: middle of the row of pins across the board; S, ground, + along it, S on the side of the USB end. Read on the same picture
DARK,GOLD,WHITE=(.12,.12,.13),(.80,.66,.32),(.93,.91,.84)
box=lambda x0,x1,y0,y1,z0,z1:Part.makeBox(x1-x0,y1-y0,z1-z0,V(x0,y0,z0))
def pins(L,z0=2.5,z1=8.5): return [(box(x-.32,x+.32,y-.32,y+.32,z0,z1),GOLD) for x,y in L]
def strip(L):
    """female strip pushed on the pins L, on their plastic of 2.5"""
    x=[q[0] for q in L]; y=[q[1] for q in L]; h=P/2; return box(min(x)-h,max(x)+h,min(y)-h,max(y)+h,2.5,2.5+STRIP).cut(Part.makeCompound([box(a-.4,a+.4,c-.4,c+.4,2,9) for a,c in L])).Solids[0]
PJ8=[(J8[0],J8[1]+P*i) for i in range(4)]; ROWS=[[(GPIO[0]-P*i,y) for i in range(12)] for y in GPIO[1]]
def xh(n,row=0.,mid=0.):
    """white socket JST BnB-XH-A as in polar_base_box.py, n contacts along x, middle at mid"""
    a=1.25*(n-1); s=box(-a-2.45,a+2.45,-2.4,3.35,0,b.H_XH).cut(box(-a-1.6,a+1.6,-1.55,2.7,.8,9)).cut(box(-a-.65,-a+.65,-3,0,2.5,9)).cut(box(a-.65,a+.65,-3,0,2.5,9))
    s=s.fuse([box(2.5*i-a-.32,2.5*i-a+.32,-.32,.32,.7,5.6) for i in range(n)]).removeSplitter().Solids[0]; s.translate(V(mid,row,0)); return s
def board():
    """[(solid, colour)]: board, green socket, sockets of the motors; real pins in place of the blocks of polar_base_box.py, so that a strip can go on them"""
    L={k:(S,[pb.PLACE.inverse()*q for q in Q['qm3']]) for k,_,S,_,Q,_ in pb.bought() if 'qm3' in Q}; low=lambda s:s.translated(V(0,0,-b.Z_TOP)); O=[]
    for s,c in L['erb_board'][0]:
        s=low(s); q=s.BoundBox
        if abs(q.ZMin-2.5)<.01: O+=pins([p for r in ROWS for p in r]); continue                              # the block of GPIO pins
        if abs(q.XMin-9.3)<.01 and q.YMax<12.5: O.append((box(q.XMin,q.XMax,q.YMin,q.YMax,0,2.5),DARK)); O+=pins(PJ8); continue
        if abs(q.XMin-41.5)<.01: O+=[(xh(3,y,SX3[1]),WHITE) for y in SOCK3.values()]; continue                   # the block of the four 3-way sockets
        if abs(q.XMin-31.5)<.01: t=xh(3); t.rotate(V(),V(0,0,1),90); t.translate(V(q.XMin+3.35,(q.YMin+q.YMax)/2,0)); O.append((t,WHITE)); continue      # RGB, not used
        O.append((s,c))
    O+=[(Part.makeCylinder(.5,1.8,V(GREEN[0],y,-b.PCB_T-1.8)),GOLD) for y in GREEN[1]]                      # tails of the green socket under the board
    for p in L['erb_motor_socket'][1]:
        for s,c in L['erb_motor_socket'][0]: q=low(s); O.append((q.translated(p.Base),c))
    return O
T_=1.6; PAD=(.80,.79,.76)                      # small modules: thickness of their boards. x along the module from its lower end, y across it (+ toward the ERB board), z above the floor of the pocket
def module(name,l,w,h,c):
    """simple shapes that leave the solder pads and the terminals free. The places of the contacts are those of the usual boards: look at the marks on the real ones"""
    z=TAPE+T_; O=[(box(0,l,-w/2,w/2,TAPE,z),c),(box(3,l-3,-w/2+2,w/2-2,0,TAPE),WHITE)]; pad=lambda x,y,d=2.6: (box(x-d/2,x+d/2,y-d/2,y+d/2,z,z+.1),GOLD)
    if 'MT3608' in name: O+=[(box(7,16,-6,6,z,z+4.2),DARK),(box(18,28.5,-7.5,2.5,z,TAPE+h),(.12,.25,.60)),(box(18,24,4,7.5,z,z+2),DARK)]+[pad(x,y) for x in(2.4,l-2.4) for y in(-6.3,6.3)]
    elif 'D4184' in name: O+=[(box(0,8,-7.6,7.6,z,TAPE+h).cut(Part.makeCompound([Part.makeCylinder(1.25,6,V(-.5,y,TERM_Z),V(1,0,0)) for y in TERM_Y])).Solids[0],(.10,.45,.25))]+[(box(11.5,21.5,y-3.2,y+3.2,z,z+2.4),DARK) for y in(-4,4)]+[(box(24,28,-3,3,z,z+1.6),DARK)]+[pad(l-2.2,y,2.4) for y in(-2.54,2.54)]
    else: O+=[(box(4,15,-5,2.5,z,TAPE+h),DARK)]+[pad(1.11+2.54*i,w/2-1.5,1.7) for i in range(8)]
    return O
TERM_Y=(5.25,1.75,-1.75,-5.25); TERM_Z=7.6       # screw terminals of the D4184: OUT+, OUT-, supply -, supply +, from the side of the ERB board (assumed), 3.5 apart; height of the holes above the floor
_mod=lambda i:_m(0,0,-1,XF, 0,1,0,MODULES[i][2][0], 1,0,0,MODULES[i][2][1])
def at(i,x,y,z): return tuple(_mod(i).multVec(V(x,y,z)))      # a point of module i (0 boost, 1 MOSFET, 2 memory), in the axes of the mount
def on(x,y,z): return tuple(place.multVec(V(x,y,z)))          # a point of the ERB board
def solids(name):
    """the solids of a part of bought(), with their colours"""
    import sealed_body_connectors as k
    if name=='SB ERB V2.0 board': return board()
    if name=='SB ERB strip on J8': return [(strip(PJ8),DARK)]
    if name=='SB ERB strips on the GPIO pins': return [(strip(ROWS[2]),DARK),(strip(ROWS[1][:5]),DARK),(strip(ROWS[0][:5]),DARK)]
    _,(l,w,h),_,c,_=next(q for q in MODULES if q[0]==name); return module(name,l,w,h,c)
def bought():
    """{name: (name, shape in its own axes, note, colour, [(moves with, place on the mount)])}, as achetes() of sealed_body.py"""
    O={}
    def add(n,note,L): S=solids(n); assert all(len(s.Solids)==1 and s.isValid() for s,_ in S),n; O[n]=(n,Part.makeCompound([s for s,_ in S]),note,S[0][1],[('body',p) for p in L])
    add('SB ERB V2.0 board','FYSETC ERB V2.0, RP2040 and two TMC2209, the same board as in the Polar Base. Simple shape, sizes of the maker; nobody has measured a real board. Three screws S17. Its green socket and its USB-C socket are not used: the 12 V and the ground are soldered under the board, on contacts 1 and 2 of the green socket; the USB of the saddle goes to J8. Never plug a motor in or out with the 12 V on',[place])
    for n,(l,w,h),(y,z),c,note in MODULES: add(n,f'{note}. {l:g} x {w:g} x {h:g}: size of the seller, not measured. On foam tape of {TAPE:g}, on the floor of the pocket',[_m(0,0,-1,XF, 0,1,0,y, 1,0,0,z)])
    add('SB ERB strip on J8','Female strip 1 x 4 of 2.54, 8.5 high. Contacts in the schematic of the maker: 1 ground, 2 D+, 3 D-, 4 5 V. Contact 1 drawn next to the edge of the board (assumed: look on the real board). Three wires soldered, contact 4 stays empty',[place])
    add('SB ERB strips on the GPIO pins','Three female strips of 2.54, 8.5 high, glued side by side into one block: 1 x 12 on the signals, 1 x 5 on the ground, 1 x 5 on the 3.3 V, the row at the edge of the board. The two short ones on the five upper pins only: lower, the RA motor is too near. Signals from the USB end up: 12, 18, 2, 3, 4, 5, 6, 7, 26, 27, 28, 29. Mark the upper end: the block must go back the same way',[place])
    return O
def colours(name): return [[len(s.Faces),list(c)] for s,c in solids(name)]
