"""pictures of the mount HEMY v2.1 alone: Q=.5 SPP=32 Blender -b -P rm.py -- overview inside exploded sizes"""
import sys, os
_s=open('HEMY_WORK/scope/hero.py').read(); _s=_s[:_s.index("for a in sys.argv[sys.argv.index('--')+1:]")]; exec(compile(_s,'hero','exec'))
OUT='HEMY_WORK/pic/out/'
z=np.load(os.environ.get('MOUNT','HEMY_WORK/mesh/mount.npz'))
BG=('#F6F8FA','#D5DEE6')
# what the pictures of the mount alone need besides rig.py and hero.py
import json, re, math
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
HIDE='C18|Vixen'; SEALS=lambda n:True; DOOR=lambda s:(lambda n:not (n.startswith(('SB-05 Door, side '+s,'SB O-ring 135')) and s in n or 'door '+s in n)); GOLD=('brass hero',(.86,.62,.14),.75,.32); WHITE=('window',(.86,.86,.82),0.,.45)
_rig=paint
def paint(n,s,c):
    for rx,q in ((r'^SB-(04|28)',REDA),(r'^SB-(01|02|03|10|11) ',GRAYA),(r'^A1[02]',GRAYA),(r'^SB-05',NAT),(r'^SB-09',WHITE),(r'^SB Handle',('handle',(.80,.81,.83),1.,.25)),(r'XT60|XT30|MR30|^C16',GOLD),(r'^(SB|PW|HM|SD)-|^SB GX|^C19|^C20|^CW Counterweight,|^SB Vent',PA),(r'^SB V-ring|O-ring',('rubber',(.03,.03,.035),0.,.7))):
        if re.search(rx,n): return q
    return _rig(n,s,c)
def mount_(r,sel,move=lambda n:None):
    for n,me in parts(z,paint,sel):
        g=move(n); put(me,r,T(*g) if g else None,n)
def cables(r,sel):
    """the wires: every solid whose name has " @" in the file of shapes. sel() gets the start of the name"""
    P,T_,K,N,C=(z[k] for k in 'PTKNC'); k0=np.searchsorted(K,np.arange(len(N)+1))
    for i,n in enumerate(N):
        l=str(n).rsplit('|',2)[0]
        if '@' not in l or not sel(dict(key='supply' if l.startswith('Supply') else 'cable',moves='body')): continue
        t=T_[k0[i]:k0[i+1]]; u,inv=np.unique(t,return_inverse=True); c=tuple(float(x) for x in C[i]) if C[i][0]>=0 else (.85,.83,.76); put(build(l,P[u],inv.reshape(-1,3),[mat('wire %.2f %.2f %.2f'%c,c,0.,.5)]),r,None,l)
def pixel(q): return q      # a point in the axes of the mount: shoot() turns it into a place on the picture
def shoot(name,marks=None):
    sc=bpy.context.scene; bpy.context.view_layer.update(); w,h=sc.render.resolution_x,sc.render.resolution_y; f=lambda q:(lambda v:[v.x*w,(1-v.y)*h])(world_to_camera_view(sc,sc.camera,Vector(q)*U))
    json.dump(dict(points={k:f(v) for k,v in (marks or {}).items()}),open(OUT+name+'.json','w')); sc.render.filepath=OUT+name+'~.png'; bpy.ops.render.render(write_still=True); print('DRAWN',name,flush=True)
def lamps(at,az,p=1.):
    a=math.radians(az); q=lambda da,d,z_:(d*math.cos(a+da),d*math.sin(a+da),z_)
    light('AREA',q(.75,620,620),460,300*p,at=at); light('AREA',q(-1.0,720,300),560,160*p,(.93,.96,1),at=at); light('AREA',q(2.6,600,480),420,150*p,at=at)
def mnt(w,h,drop='',cab=True,move=lambda n:None,sky=.75):
    r=studio(w,h,BG,sky=sky); hid=HIDE+(('|'+drop) if drop else ''); mount_(r,lambda n:SEALS(n) and not re.search(hid,n),move)
    if cab: cables(r,lambda c:c['key']=='supply')
    return r
def overview():
    r=mnt(1300,1250); at=(66,-8,50); az=-60; lamps(at,az); camera(at,az,9,1500,lens=112); ground(-32)
    shoot('mount~a',dict(saddle=pixel((-73,-50,30)),sockets=pixel((-78,-54,84)),handle=pixel((-10,-5,160)),gps=pixel((25,-5,135)),door=pixel((5,-56,60)),rear=pixel((67,-15,60)),wifi=pixel((85,-34,128)),weight=pixel((262,-50,60)),xt=pixel((95,38,-26)),base=pixel((-38,-12,-24)),bar=pixel((180,-10,60)),button=pixel((70,38,98))))
    r=mnt(1300,1250); at=(84,-8,50); az=58; lamps(at,az); camera(at,az,8,1500,lens=112); ground(-32)
    shoot('mount~b',dict(saddle=pixel((-73,48,30)),knob=pixel((-73,62,34)),handle=pixel((-10,5,160)),door=pixel((5,56,60)),button=pixel((70,38,98)),xt=pixel((10,42,-24)),base=pixel((-38,-12,-24)),rear=pixel((67,10,30)),wifi=pixel((85,-34,128)),weight=pixel((262,50,60))))
def inside():
    for nm,s,az in(('py','+Y',75),('my','-Y',-75)):
        r=studio(1300,1250,BG); mount_(r,lambda n:SEALS(n) and DOOR(s)(n) and not re.search(HIDE+'|CW |SB-28|M6x16',n)); cables(r,lambda c:c['moves']!='base' and c['key']!='supply'); at=(0,0,58); lamps(at,az,.9); light('AREA',(0,620 if s=='+Y' else -620,120),260,230,at=at); camera(at,az,8,1400,lens=170)
        shoot('inside~'+nm,dict(link=pixel((44,30,104)),usb=pixel((30,49,80)),brake=pixel((32,45,50)),ramotor=pixel((25,-45,62)),decmotor=pixel((20,46,95)),rapulley=pixel((0,21,38)),decpulley=pixel((-28,10,72)),fuse1=pixel((0,-49,105)),fuse2=pixel((18,-49,105)),wifi=pixel((52,-42,84)),sensor=pixel((3,20,48)),main=pixel((57,-20,60)),gps=pixel((25,0,118)),c=pixel((0,0,60))))
def exploded():
    def mv(n):
        if re.search('SB-05 Door, side \\+Y|O-ring 135 x 2 - door \\+Y',n): return (0,150,0)
        if re.search('countersunk.*door \\+Y',n): return (0,190,0)
        if re.search('SB-05 Door, side -Y|O-ring 135 x 2 - door -Y',n): return (0,-150,0)
        if re.search('countersunk.*door -Y',n): return (0,-190,0)
        if re.search('SB-04|Push button|O-ring 6|C19|Washer 6.4|Vent',n): return (190,0,0)
        if re.search('Boost|MOSFET|FRAM|C16',n): return (145,0,0)
        if re.search('SB ERB|S17 .*ERB|SB-25|SB-29|Wi-Fi',n): return (100,0,0)
        if re.search('SB-28|CW |M6x16',n): return (235,0,0)
        if re.search('SB-03|SB-09|- window|handle|Handle|O-ring 38',n): return (0,0,130)
        if re.search('SB-17|SB Fuse F|Power board|PW Conn|Insulating|fuse board|Thin nut M3 - power|M3x6 - power|cradle',n): return (0,-70,95)
        if re.search('A10|C20|C22|SD-02|stop plates',n): return (-190,0,0)
        if re.search('SB-23|M3x10 - cap',n): return (-250,0,0)
        if re.search('SB-22|SB-21|12 V board|USB-C board|M2x10 - boards|Nut M2 - boards',n): return (-190,-95,0)
        if re.search('SB-10|V-ring V-80A DEC|SB-18|M3x25(?! - flange)|Silicone',n): return (-160,0,0)
        if re.search('SB-19',n): return None
        if re.search('SB-02',n): return (-90,0,0)
        if re.search('DEC reducer|C0[237].*DEC|A08 DEC|DEC pulley|PA12, DEC|DEC motor|DEC sensor|HM.*DEC|HM-02',n): return (-45,0,25)
        if re.search('SB-11|SB-30|V-ring V-80A RA|SB-13|XT60|GX12|Fuse|PW-02|flange ring|M3x25 - flange|M3x10 button|base flange|cable tube|HM-01',n): return (0,0,-150)
        if re.search('SB-01',n): return (0,0,-85)
        return (0,0,-20)
    r=studio(2000,1500,BG); mount_(r,lambda n:SEALS(n) and not re.search(HIDE+'|CW Counterweight, 5|CW Shaft|Wires|wires|Cable of|Lead of|USB cable|USB and base|Ribbon|Supply|SB-19|ring - |covers of',n),mv); at=(20,0,56); az=-52; lamps(at,az,2.2); camera(at,az,20,2600,lens=126)
    shoot('mount~exploded',dict(saddle=pixel((-233,-10,120)),dec=pixel((-148,-40,30)),door=pixel((5,-206,60)),doorr=pixel((5,206,60)),top=pixel((0,-40,240)),ra=pixel((0,-50,-90)),flange=pixel((0,-40,-170)),rear=pixel((257,-40,60)),main=pixel((203,-40,60)),link=pixel((144,-30,110)),weight=pixel((530,-50,60)),drawer=pixel((-270,-148,84)),motor=pixel((25,-45,42)),fuse=pixel((0,-119,200)),cap=pixel((-340,0,60))))
def sizes():
    r=mnt(1500,1000,'CW |SB-28'); lamps((0,0,60),-90); camera((0,0,55),-90.01,0,1500,ortho=330); shoot('size~side',dict(x0=pixel((-87,0,0)),x1=pixel((67,0,0)),z0=pixel((0,0,-32)),z1=pixel((0,0,165)),o=pixel((0,0,0)),u=pixel((100,0,0))))
    r=mnt(1500,1000,'CW |SB-28'); lamps((0,0,60),180); camera((0,0,55),180.01,0,1500,ortho=330); shoot('size~front',dict(o=pixel((0,0,0)),u=pixel((0,100,0))))
if __name__=='__main__':
    for a in sys.argv[sys.argv.index('--')+1:]: globals()[a]()
