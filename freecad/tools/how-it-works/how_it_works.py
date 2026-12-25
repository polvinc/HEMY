"""Two short picture documents, for readers who do not know mechanics:
how-it-works.pdf = the mount v2.0 alone, which has been built. upgrades-in-pictures.pdf = its upgrades, which have not. They are never mixed.
python3 how_it_works.py <folder of the pictures> <folder for the results>  ->  the two PDF files, and the pictures for the web pages. See README.md."""
import math, os, random, sys, numpy as np
sys.dont_write_bytecode=True
from layout import *
import layout, monture as m
if len(sys.argv)<3: raise SystemExit(__doc__)
set_folder(sys.argv[1]); OUT=sys.argv[2].rstrip('/')+'/'; os.makedirs(OUT,exist_ok=True); DATE=os.environ.get('HEMY_DATE','2026-12-25')
FOOT,GREEN,BLUE,RA,DEC,RED,AMBER=map(RGB,('#6E7682','#23804F','#2459B0','#D26A0A','#7F3BB0','#C22F22','#8F5A00'))      # colours of the texts, darker than those of the pictures
KIT={'Power':RGB('#B8261F'),'Saddle':RGB('#1F4FA8'),'Quiet':RGB('#1F7A35'),'Homing':RGB('#7A2FA0'),'Counterweight':RGB('#A66F00'),'Base':RGB('#0B6B6B')}
AXIS='[6 2.5 1.5 2.5] 0'; F48=scenes.tilt(48); d=fitz.open()
def band(p,part):
    """strip at the top: which product, and what exists"""
    if part==1: p.rect(0,0,W,8,light(GREEN,.86),r=0); x=MARGIN+p.text(MARGIN,5.5,'THE MOUNT v2.0',10.5,GREEN,'b'); p.text(x+3,5.5,'It has been built.',10.5)
    else: p.rect(0,0,W,9.6,RGB('#FBE3A6'),r=0); x=MARGIN+p.text(MARGIN,6.4,'UPGRADES',11.5,AMBER,'b'); p.text(x+3,6.4,'Designed and calculated. NEVER built, never tested.',11.5,INK,'b')
# ------------------------------------------------------------------ 1 title
def title():
    p=Page(d); f=p.image('v2-telescope',116,12,122,184); p.text(MARGIN,38,'HEMY',52,RA,'b'); p.text(MARGIN,51,'How it works',25,f='b'); y=p.para(MARGIN,60,96,'What moves, what makes it move, and what is inside. The difficult words are explained on page 7.',13.5,GREY)
    y=p.para(MARGIN,y+5,97,'HEMY is a **mount**: the machine that carries a telescope, points it at a star, then turns it very slowly to follow the sky. It is open source: you can build it yourself.',12.5)
    p.box(MARGIN,y+4,99,'Where does the project stand?',['**The mount v2.0 has been built.** This document shows it alone, without any upgrade.','Most numbers in this document are calculated or estimated, not measured.'],RED,11.5)
    labels(p,'v2-telescope',f,[('telescope/dew shield','Telescope','an example: it is not part of HEMY','r'),('>saddle/A09','Saddle','holds the telescope','r',DEC),('frame/A03','Body','a metal box with the motors and the electronics','r',RA),('foot/A11','Foot','does not turn. It goes on a tilted base (page 2)','r',FOOT)],0,241,20,180,10,42,12)
    p.text(177,200,'The tripod and the tilted base go under the foot. They are not drawn.',10.5,GREY,al='c')
# ------------------------------------------------------------------ 2 why
def sky():
    p=Page(d,'The sky turns, the mount turns with it','Seen from the Earth, the whole sky seems to turn around one fixed point: the celestial pole.'); band(p,1)
    x0,y0,lx,ly=MARGIN,34,112,70; p.rect(x0,y0,lx,ly,RGB('#14203A'),r=0); pole=(x0+58,y0+22); rnd=random.Random(11); mount=(x0+22,y0+ly-20); taken=[(pole[0]+1,pole[1]-7,pole[0]+46,pole[1]+6),(x0,mount[1]-11,x0+22,mount[1]-3)]      # no star under the words
    for i in range(27):
        r=5+i*2.4
        for e in range(60):
            g=(i*137.5+rnd.uniform(-1,1)*e*3)%360; P=[(pole[0]+r*math.cos(t),pole[1]-r*math.sin(t)) for t in np.radians(np.linspace(g,g+45,30))]      # 45 degrees = 3 hours
            if all(x0+2<a<x0+lx-2 and y0+2<b<y0+ly-11 and not any(q[0]<a<q[2] and q[1]<b<q[3] for q in taken) for a,b in P): break
        else: continue
        p.line(P,RGB(rnd.choice(('#8FA6D6','#C9D6F2','#F4E6C2'))),rnd.choice((.28,.4,.55))); p.dot(*P[-1],.55,WHITE)
    p.dot(*pole,1.2,RGB('#FFD25A')); p.text(pole[0]+3.5,pole[1]-1.2,'celestial pole',11.5,RGB('#FFD25A'),'b'); p.text(pole[0]+3.5,pole[1]+3.4,'the star Polaris is very near',9.5,RGB('#FFD25A'))
    p.p.draw_rect(fitz.Rect(x0*MM,(y0+ly-9)*MM,(x0+lx)*MM,(y0+ly)*MM),color=None,fill=RGB('#2B3B33')); p.line([mount,pole],RGB('#FF9A3C'),.7,'[5 3] 0')
    for k in(-5,0,5): p.line([mount,(mount[0]+k,y0+ly-9)],RGB('#C9CED6'),.9)
    p.dot(*mount,2.3,RGB('#FF9A3C')); p.text(x0+4,mount[1]-5,'RA axis',11.5,RGB('#FF9A3C'),'b'); p.text(x0+lx/2,y0+ly-3.2,'looking north   ·   each line: one star during 3 hours',9.8,WHITE,al='c')
    x=x0+lx+10; y=39
    for n,(a,b,c) in enumerate((('The sky turns','All the stars make one turn in a little less than 24 hours, because the Earth rotates.',FOOT),('We aim at the pole','The main axis of the mount must point at the celestial pole. This axis is called **RA** (right ascension). A tilted base under the mount, called an **alt/az base**, does this. It is not part of v2.0: you add one.',GREEN),('Then one motor is enough','RA turns at the same speed as the sky, in the same direction. The star stays almost still in the picture. For long photos, a small camera corrects the last errors.',RA))):
        p.number(x+3.6,y-1.6,n+1,c); p.text(x+10,y,a,14,c,'b'); y=p.para(x+10,y+5.6,W-MARGIN-x-10,b,11.6)+3.6
    p.text(MARGIN,114,'The further north you live, the higher the pole is in the sky',15,BLUE,'b'); p.text(MARGIN,120,'The RA axis is tilted by the same angle as your latitude: 0° at the equator, 90° at the North Pole. Dotted: the alt/az base and the tripod, not part of v2.0.',11.5,GREY)
    for k,(lat,l) in enumerate(((20,'20°: Cuba'),(48,'48°: Munich, Vienna'),(65,'65°: Iceland'))):
        n=f'v2-lat{lat}'; s=.115; oy=171.5; f=p.image(n,MARGIN+45+k*90,oy,scale=s); g=project(n,scenes.tilt(lat)); spot=lambda *q:f(*g(q)); A,B=spot(-36,0,-43.5),spot(36,0,-43.5); top=181 if lat>30 else 184; c=(A[0]+B[0])/2+(3 if lat<30 else 0); ground=195
        for u in(-9,1,10): p.line([(c+u*.35,top+2),(c+u,ground)],GREY,.45,'[1.6 1.6] 0')      # a tripod and a tilted base, only to show where they go
        P=[A,B,(max(B[0],c+5),top),(c+6,top),(c+6,top+2),(c-6,top+2),(c-6,top),(min(A[0],c-5) if lat>30 else c-5,top)]; p.p.draw_polyline([(a*MM,b*MM) for a,b in P],color=GREY,fill=light(FOOT,.82),width=.3*MM,dashes='[1.6 1.6] 0',closePath=True)
        a,b=spot(0,0,-10),spot(0,0,330); p.line([a,b],WHITE,1.5); p.arrow([a,b],RA,.65,halo=False,dash=AXIS); R=20; p.line([a,(a[0]+R+7,a[1])],GREY,.3,'[2 2] 0'); p.line([(a[0]+R*math.cos(t),a[1]-R*math.sin(t)) for t in np.radians(np.linspace(0,lat,30))],BLUE,.6)
        t=math.radians(lat/2); q=(a[0]+(R+6)*math.cos(t),a[1]-(R+6)*math.sin(t)); p.p.draw_circle((q[0]*MM,q[1]*MM),4.4*MM,color=None,fill=WHITE,fill_opacity=.85); p.text(q[0],q[1]+1.6,f'{lat}°',12,BLUE,'b','c'); p.text(c,201,l,12,INK,'b','c')
# ------------------------------------------------------------------ 3 three blocks, two movements
def blocks(p,x,y,w,h,words=(1,2,3)):
    """the picture with its axes and arrows, and three numbers or three words"""
    n='v2-blocks'; f=p.image(n,x,y,w,h); g=project(n,F48); pt=lambda *q:f(*g(q))
    def axis(o,a,l0,l1,c): A,B=[f(*g(np.array(o)+np.array(a,float)*l)) for l in(l0,l1)]; p.line([A,B],WHITE,1.3); p.line([A,B],c,.55,AXIS)
    def turn(o,a,r,g0,g1,c): p.arrow([f(*g(q)) for q in arc(o,a,r,g0,g1,72)],c,1.25,True)
    def number(q,c,k):
        a=pt(*q); k=words[k-1]
        if isinstance(k,int): p.dot(*a,4.,WHITE); p.number(*a,k,c,3.4)
        else: p.text(a[0],a[1]+(5 if c==FOOT else -1),k,17,c,'b','c')
    axis((0,0,70),(1,0,0),-356,-222,DEC); turn((-292,0,70),(1,0,0),36,20,325,DEC); number((-376 if isinstance(words[2],int) else -400,0,70),DEC,3)
    axis((0,0,0),(0,0,1),158,300,RA); turn((0,0,245),(0,0,1),36,-40,265,RA); number((0,0,318),RA,2); number((10,0,-72),FOOT,1); return f
def three():
    p=Page(d,'Three blocks, two movements','Each block carries the next one. When a block turns, everything it carries turns with it.'); band(p,1); blocks(p,MARGIN+2,38,118,150); x=142; y=46
    for i,(a,c,b,q,w) in enumerate((('Foot',FOOT,'It is fixed on the tilted base, which stands on the tripod. During the night it does not move.','No motor',''),('Body: it turns in RA',RA,'A metal box with the motors and the electronics. It turns around the line that points at the pole. This movement, **RA** (right ascension), follows the stars.','One motor','it works all the time'),('Saddle and telescope: they turn in DEC',DEC,'The saddle holds the telescope and turns on the side of the body. This movement is called **DEC** (declination). With RA, it lets you point at another star.','One motor','mostly for a new target'))):
        h=39; p.rect(x,y,W-MARGIN-x,h,light(c,.9)); p.rect(x,y,2.4,h,c,r=0); p.number(x+10,y+9,i+1,c,4.2); p.text(x+17,y+10.6,a,15.5,c,'b'); p.para(x+17,y+17.4,72,b,11.4,step=1.25); p.text(x+96,y+17.4,q,11.5,INK,'b')
        if w: p.para(x+96,y+22.4,30,w,10.4,GREY,step=1.2)
        y+=h+4
    p.text(x,y+4,'The telescope is an example. The tilted base under the foot is not drawn.',10.5,GREY)
# ------------------------------------------------------------------ 4 the two axes
def poses(p,kind,x,y,step,scale):
    """three positions side by side; x = middle of the middle picture, y = height of the foot"""
    return [p.image(f'v2-{kind}-{s}',x+(k-1)*step,y,scale=scale) for k,s in enumerate('abc')]
def two_axes():
    p=Page(d,'Two axes, two motors','In colour: what turns. In grey: what stays still.'); band(p,1); caption=('turned one way','in the middle','turned the other way')
    for r,(k,a,L,c) in enumerate((('ra','RA axis: to follow a star',['Everything in orange turns around the line that points at the pole.','To follow a star, it turns by 15° per hour. To go to another target, it turns by up to 2° per second.','Mind the cables: this axis must not make a full turn. The software is meant to stop it before that: tried in a simulator only. There is no metal stop.'],RA),('dec','DEC axis: to choose a star',['Only the saddle and the telescope turn. The body stays still.','With both axes together, the telescope can point at almost the whole sky.','A little after the target has passed its highest point, tracking stops. Ask for the target again: the telescope should then go to the other side of the mount (tried in a simulator only).'],DEC))):
        y=35+r*77; p.text(MARGIN,y+6,a,16,c,'b'); yy=y+13
        for q in L: yy=p.para(MARGIN,yy,82,q,11.1,bullet=c,step=1.26)+1.2
        F=poses(p,k,195,y+42.5 if r==0 else y+41.5,60,.105)
        for i in range(3): p.text(135+i*60,y+(72 if r==0 else 65),caption[i],11,c,'b','c')
        if r==0:
            g=project('v2-ra-c',F48); s=lambda z:F[2](*g((0,0,z))); p.arrow([s(172),s(340)],c,.6,dash=AXIS); q=s(340); p.text(q[0]-3,q[1]-1,'to the pole',10,c,'b','r'); p.line([(MARGIN,y+76.5),(W-MARGIN,y+76.5)],LINE,.3)
    p.rect(MARGIN,190,W-2*MARGIN,11,light(RED,.9)); p.para(MARGIN+4,197,W-2*MARGIN-6,'**Without power,** RA has a brake but DEC has none: the telescope can swing down. Hold it when you switch off, and from switch-on until tracking starts.',11.2)
# ------------------------------------------------------------------ 5 from the motor to the axis
FAST,SLOW=RGB('#C93A28'),RGB('#A87C00')
DRIVE=[('C07','Motor','it moves in small steps: 400 for one turn','r',FAST),('C02','Small pulley','20 teeth','r',FAST),('brake/C15','Brake','on RA only. Without power, it locks the belt','l'),('C04','Belt','it has teeth, so it does not slip','l'),('A12','Main pulley','70 teeth, A12','l',SLOW),('>C06 RA reducer, body','Harmonic reducer','a small, strong gearbox, also used in robots. It divides the speed by 100','l',FOOT),('>C06.*generator','Shaft of the main pulley','it goes through the reducer and turns with the pulley','l',SLOW)]
def drive():
    p=Page(d,'How a small motor turns a big telescope','The motor is fast but not strong. A belt, then a reducer, divide its speed and multiply its force. Both axes work like this.'); band(p,1); f=p.image('v2-drive',MARGIN+50,36,116,101)
    labels(p,'v2-drive',f,DRIVE,MARGIN,MARGIN+170,38,136,46,72,11.5)
    p.box(MARGIN+170,103.5,W-2*MARGIN-170,'And what stays still?','On RA, the output of the reducer (not drawn here) is screwed to the foot. So the body turns around it, with its motor. On DEC, the body stays still: the output turns the saddle.',RA,10.6,4)
    y=161.5; x1=40; xg=118; r1,r2=5.2,18.2; p.rect(MARGIN,140,W-2*MARGIN,53,PALE); a=math.asin((r2-r1)/(xg-x1)); e=.35      # diagram: wheels at their true ratio, the belt goes round them
    p.line([(x1+(r1+e)*math.cos(t),y-(r1+e)*math.sin(t)) for t in np.linspace(math.pi/2+a,3*math.pi/2-a,30)]+[(xg+(r2+e)*math.cos(t),y-(r2+e)*math.sin(t)) for t in np.linspace(-math.pi/2-a,math.pi/2+a,60)],INK,1.1,close=True)
    for x,r,teeth,c in((x1,r1,20,FAST),(xg,r2,70,SLOW)):
        P=[(x+q*math.cos(t),y+q*math.sin(t)) for i in range(teeth*4) for t,q in [(2*math.pi*i/(teeth*4),r+(.3 if i%4 in(1,2) else -.35))]]; p.p.draw_polyline([(u*MM,v*MM) for u,v in P],color=c,fill=light(c,.35),width=.2*MM,closePath=True); p.dot(x,y,1.1,WHITE)
    p.arrow([(xg+r2+4,y),(188,y)],SLOW,1.6,halo=False); p.rect(192,y-16,34,32,light(FOOT,.55),FOOT,.5); p.text(209,y-3,'reducer',12,INK,'b','c'); p.text(209,y+4,'÷ 100',17,INK,'b','c'); p.arrow([(229,y),(239,y)],FOOT,1.6,halo=False)
    p.text(x1,y+26.5,'350 turns of the motor',13,FAST,'b','c'); p.text(xg,y+26.5,'100 turns of the main pulley',13,SLOW,'b','c'); c=W-MARGIN-23; p.text(c,y-.5,'1 turn',21,RA,'b','c'); p.text(c,y+6.5,'of the axis',13,RA,'b','c'); p.text(79,y-1.5,'belt',11,GREY,al='c'); p.text(79,y+3.5,'÷ 3.5',14,INK,'b','c'); p.text(209,y+26.5,'In total: 1:350',13,INK,'b','c')
    p.text(MARGIN,200,'To follow a star, the motor makes one turn in about 4 minutes, and the main pulley one turn in about 14 minutes. The telescope seems not to move.',11.5)
# ------------------------------------------------------------------ 6 exploded view of the mount
V2=[('A01','Main frame A'),('A02','Main frame B'),('A03','Lateral plate A'),('A04','Lateral plate B'),('A05','Top plate'),('A06','Bottom plate'),('A07','Brake support ×2'),('A08','Motor support ×2'),('A09','Saddle'),('A10','Saddle clamp ×2'),('A11','Output flange'),('A12','Main pulley ×2'),('B01','Saddle board cover'),('B02','GPS cover'),('B03','GPS antenna bracket'),
    ('C02','Small pulley ×2'),('C04','Belt'),('C06','Reducer ×2'),('C07','Motor ×2'),('C09','Small corner cube M3 ×2'),('C10','Corner cube M4 ×8'),('C14','Handle'),('C15','Brake'),('C17','GPS antenna'),('C18','Vixen plate'),('C19','Wi-Fi antenna'),('C20','Knob ×2'),('C21','Viewfinder support'),('PCB01','Main board'),('PCB07','Saddle board'),('PCB08','Flange 12 V inlet')]
WHERE={'C06':'C06 (RA|DEC) reducer, body','A12':'ra/A12','A08':'ra/A08','C04':'ra/C04','C02':'ra/C02'}
TONE=lambda n:{'A':RGB('#2F5E9E'),'B':RGB('#9A6B16'),'C':INK}.get(n[0],GREEN) if n[:3]!='PCB' else GREEN
def inside():
    p=Page(d,'Inside the mount','The numbers are those of the order pages.'); band(p,1); f=p.image('v2-exploded',MARGIN+49,33,W-2*MARGIN-98,163)
    x=108+MARGIN
    for n,t in(('A','machined in metal'),('B','3D printed'),('C','bought'),('PCB','electronic boards')): p.text(x,28,n,12.5,TONE(n),'b'); x+=width(n,12.5,'b')+1.5; x+=p.text(x,28,t,12.5,GREY)+6
    print('  exploded view, price of the labels:',round(numbered(p,'v2-exploded',f,[(WHERE.get(n,'/'+n+' '),n,t,TONE(n)) for n,t in V2],MARGIN,W-MARGIN-43,34,195,43),1))
    p.text(MARGIN,201,'Drawn standing up; in use, it is tilted. ×2: two in the mount, but only one has its number here. Screws, spacers and cables are not shown. Optional: C19, C21, PCB07, PCB08.',10.2,GREY)
# ------------------------------------------------------------------ 7 the kits
CARDS=[('Power','flange and fuses','kit-power','The power socket of v2.0 is small, and nothing protects the electronics at the inlet.','A new metal flange, a stronger socket and three fuses. The wires go through a fixed tube.','Alone or with the others'),
 ('Saddle','12 V and USB-C sockets','kit-saddle','There is only one 12 V socket for the camera and the accessories, and some wires rub.','A longer saddle, with three 12 V sockets and one USB-C socket.','Best with the Power kit'),
 ('Quiet','less noise','kit-quiet','The mount whistles when it moves fast from one target to another.','Free settings: the whistle should stop, but the mount is slower (1.25° per second, not 2°). Options: another motor, and a sheet that damps the noise.','Alone or with the others'),
 ('Homing','back to the start','kit-homing','When you switch on, you set the start position by eye.','One small light sensor on each axis: the mount finds this position by itself.','**Needs the Power and Saddle kits**'),
 ('Counterweight','less effort','kit-counterweight','The telescope hangs on one side: the motor and the brake must hold it.','A weight on the other side, like on a seesaw, 5 kg at most. Well set, it cuts the effort on RA by about half.','Check that it does not touch the base')]
def kits():
    p=Page(d,'Five kits, each for one problem','You keep your v2.0 mount and change only a few parts. Take only the kits that you need.',top=22); band(p,2); w,h=(W-2*MARGIN-8)/3,77
    for i in range(6):
        x,y=MARGIN+i%3*(w+4),35+i//3*(h+3.4)
        if i<5:
            k,t,im,a,b,q=CARDS[i]; c=KIT[k]; p.rect(x,y,w,h,WHITE,LINE,.35); p.rect(x,y,w,11,light(c,.86)); u=p.text(x+4,y+7.6,k,14,c,'b'); p.text(x+4+u+3,y+7.6,t,11.5); p.image(im,x+2,y+13,37,53); xx=x+41; l=w-43.5
            p.text(xx,y+17,'The problem',9.8,c,'b'); yy=p.para(xx,y+21.4,l,a,10.3,step=1.2); p.text(xx,yy+2.2,'The solution',9.8,c,'b'); p.para(xx,yy+6.6,l,b,10.3,step=1.2); p.line([(x+4,y+h-9),(x+w-4,y+h-9)],LINE,.3); p.para(x+4,y+h-3.4,w-8,q,10.5,c)
        else:
            p.rect(x,y,w,h,WHITE,LINE,.35); p.rect(x,y,w,11,PALE); p.text(x+4,y+7.6,'All five: in which order?',14,INK,'b'); p.image('all-kits',x+3,y+12.5,w-6,28); yy=y+46
            for n,(t,c) in enumerate(((' **Quiet**: the settings. Free, you can go back',KIT['Quiet']),('**Power** and **Saddle**, on the same day',KIT['Power']),('**Homing**',KIT['Homing']),('**Counterweight**, last',KIT['Counterweight']))): p.number(x+6.4,yy-1.3,n+1,c,2.5); p.para(x+11,yy,w-13,t.strip(),10.5); yy+=6
            p.para(x+4,yy+.2,w-7,'The RA motor of the Quiet kit, if you want it: before the Power kit, or on the same day.',9.4,GREY,step=1.2)
    p.para(MARGIN,200.4,W-2*MARGIN,'**No kit lets you carry a heavier telescope** (limit: page 4), not even the counterweight. All of them are calculated, none has been built or tested.',11.2,RED)
# ------------------------------------------------------------------ 8 the Polar Base: two wheels, two screws
GOLD=RGB('#9A7400')
def base():
    p=Page(d,'The Polar Base: two wheels, two screws','It goes between the tripod and the mount, and aims the RA axis at the pole. One turn of a wheel: 1 mm of screw, about 2/3 of a degree.',top=22); band(p,2)
    p.text(MARGIN,40,'Latitude: like a car jack',15,BLUE,'b'); f=p.image('base-latitude',MARGIN+4,42,84,70)
    labels(p,'base-latitude',f,[('b4/PB-B04','Cradle','it carries the mount','r',BLUE),('b7/PB-H16','Screw','it goes up or down','r',GOLD),('b5/PB-B05','Yoke','it holds the nut','r',BLUE),('b6/PB-P01','Wheel and nut','they turn together','r',GOLD)],0,MARGIN+91,43,110,10,34,10.5)
    x=144; step=47
    F=[p.image(f'base-lat{lat}',x+k*step,45,42,46) for k,lat in enumerate((20,48,65))]      # all the pictures first: their white edges would cover the arrows
    for k,(lat,l) in enumerate(((20,'20°: long screw'),(48,'48°'),(65,'65°: short screw'))):
        n=f'base-lat{lat}'; f=F[k]; g=project(n,m.mul(m.pose24(lat,0)['b4'],m.mul(m.autour((0,0,0),(0,0,1),90),m.M((-46,0,22))))); a,b=f(*g((0,0,0))),f(*g((0,0,62))); p.line([a,b],WHITE,1.4); p.arrow([a,b],RA,.45,halo=False,dash=AXIS); R=8; p.line([a,(a[0]+12,a[1])],GREY,.3,'[2 2] 0'); p.line([(a[0]+R*math.cos(t),a[1]-R*math.sin(t)) for t in np.radians(np.linspace(0,lat,30))],BLUE,.6)
        t=math.radians(lat/2); q=(a[0]+(R+3.6)*math.cos(t),a[1]-(R+3.6)*math.sin(t)) if lat>30 else (a[0]+R+3,a[1]+2.8); p.text(q[0],q[1]+1,f'{lat}°',7.6,BLUE,'b','c'); p.text(x+k*step+21,96,l,11.5,BLUE,'b','c')
    p.text(x+1,41,'RA axis',10,RA,'b'); p.arrow([(x+15,39.8),(x+24,39.8)],RA,.45,halo=False,dash=AXIS)
    p.para(x,102,W-MARGIN-x,'You turn the wheel. The nut, hidden in its centre, turns with it, and the screw goes up or down. It pushes or pulls the **cradle**, which tilts with the whole mount. From 20 to 65°: 67 turns.',11.2)
    p.line([(MARGIN,117.5),(W-MARGIN,117.5)],LINE,.3); p.text(MARGIN,126,'Azimuth: like a vice',15,GREEN,'b'); f=p.image('base-azimuth',MARGIN+4,127.5,84,62)
    labels(p,'base-azimuth',f,[('b3v/PB-P02','Wheel and screw','they turn together','r',GOLD),('b2/PB-P07','Nut','under this cover. The fixed plate holds it','r',FOOT),('b1/PB-B01','Fixed plate','screwed on the tripod','r',FOOT)],0,MARGIN+91,131,189,10,34,10.5)
    for k,(q,l) in enumerate((('left','8° to the left'),('middle','in the middle'),('right','8° to the right'))): p.image(f'base-az-{q}',x+k*step,121.5,42,44.5); p.text(x+k*step+21,171,l,11,GREEN,'b','c')
    p.para(x,177,W-MARGIN-x,'You turn the wheel, and the screw turns with it. The fixed plate holds the nut: so all the rest turns a little, left or right, around the centre. Seen from above, north at the top. Grey: the fixed plate. Green: what turns.',11.2)
    p.text(MARGIN,200.4,'Springs press the parts together all the time: they hold by themselves, also while you turn the wheels. A camera and a program show the error that is left.',10.6,INK,'b')
# ------------------------------------------------------------------ 9 exploded view of the base
PB=[('>b4/PB-B04','PB-B04','Cradle','it tilts and carries the mount','r'),('b7/PB-B07','PB-B07','Cross pin','it joins the latitude screw to the cradle','r'),('bk3/PB-K01','PB-K01','Altitude motor','for the latitude, option','r'),('b5/PB-B05','PB-B05','Yoke','it holds the wheel and its nut','r'),('b6/PB-P01','PB-P01','Altitude wheel','for the latitude: it moves the screw up or down','r'),('bk4/PB-K09 End switch AZ-, ','PB-K09','End switches','with the motors: meant to stop them before the metal stops','r'),('b2/PB-P07','PB-P07','Azimuth cover','the azimuth nut is under it','r'),('b1/PB-B01','PB-B01','Tripod plate','fixed, screwed on the tripod','r'),
    ('bk5/PB-P18','PB-P18','Switch cam with pointer','it shows the latitude','l'),('>b3/PB-B03W','PB-B03W','Cheek west','with the cheek east PB-B03E, it holds the cradle. Both are on the azimuth plate PB-B02, which turns','l'),('b3/PB-P10','PB-P10','Latitude scale','with a paper scale glued on it, for the first setting','l'),('>bk1/PB-K01','PB-K01','Azimuth motor','option','l'),('b3v/PB-P02','PB-P02','Azimuth wheel','it turns the mount a little','l')]
def base_apart():
    p=Page(d,'The Polar Base, taken apart','Dark turquoise: metal parts from a workshop. Light turquoise: 3D printed. Black, grey and bronze: bought parts.',top=22); band(p,2); f=p.image('polar-base-exploded',MARGIN+56,37,160,152)
    for side,top in(('l',88),('r',44)): labels(p,'polar-base-exploded',f,[(q,n+NBSP+' '+t,u,s) for q,n,t,u,s in PB if s==side],MARGIN,W-MARGIN-50,top,193,50,50,10.6)
    p.rect(MARGIN,37,48,46,WHITE,LINE,.35); p.image('polar-base-mount',MARGIN+2,38.5,44,37); p.text(MARGIN+24,80.2,'the base under the mount',9.8,GREY,al='c')
    p.text(MARGIN,200.4,'The base weighs about 3 kg and raises the mount by about 11 cm (calculated). You can build it without motors. The control box of the motors is not shown.',10.5,GREY)
# ------------------------------------------------------------------ last page, one for each document
WEIGHT='**The weight** of the telescope and its accessories%s: **10.7 kg at most at 48° of latitude, 9.8 kg at 43°, 8.2 kg at 30°, 7.5 kg at 20°.** It is a calculation, for a centre of gravity 20 cm from the saddle at most. Keep to it until your own mount has passed the brake test, without a telescope: step 18 of the assembly guide. After that, see the table in "Before you order".%s'
HAND='**A hand on the telescope** when you switch off, and from switch-on until the mount tracks. DEC has no brake, and the RA brake opens for a moment at switch-on.'
FIXED='**The telescope well fixed:** tighten both knobs of the saddle, and put a stop screw at each end of the bar of the telescope.'
TRIPOD='**A wide and heavy tripod.** The telescope hangs on one side: a light tripod can tip over.'
WORDS={'RA':'**RA** (right ascension): the axis that points at the pole and follows the stars.','DEC':'**DEC** (declination): the axis that carries the telescope.','pole':'**Celestial pole**: the point of the sky that does not move.','tracking':'**Tracking**: to turn slowly, to follow a star.',
 'latitude':'**Latitude**: from 0° at the equator to 90° at the poles.','azimuth':'**Azimuth**: the direction on the horizon, to the left or to the right.','altaz':'**Alt/az base**: the support that tilts and turns the whole mount.','flange':'**Flange**: the round part that joins the mount to its base.','saddle':'**Saddle**: the part that holds the bar fixed under the telescope.','reducer':'**Reducer**: it makes the rotation slower and stronger.',
 'cradle':'**Cradle**: the part of the Polar Base that tilts and carries the mount.','home':'**Home position**: the start position: telescope above the mount, pointing at the pole.','kit':'**Kit**: a set of parts that changes or adds something to the mount.','base':'**Polar Base**: an alt/az base made for HEMY.'}
def before(rules,words,part):
    p=Page(d,'Before you start',top=22 if part==2 else 20); band(p,part); w=143; y0=32 if part==2 else 28
    p.box(MARGIN,y0,w,'Never forget',rules,RED,12.6,6); x=MARGIN+w+8; p.text(x,y0+8.8,'Words to know',15,BLUE,'b'); y=y0+17.5
    for k in words: y=p.para(x,y,W-MARGIN-x,WORDS[k],12.4,step=1.24)+2.9
    p.text(MARGIN,200,'To go further: the guides, the order pages, the drawings and the 3D models are at github.com/polvinc/HEMY',11,GREY)
def last_mount(): before([WEIGHT%('',''),HAND,FIXED,TRIPOD,'**12 V only, never 24 V,** plus in the centre of the plug, with a 5 A fuse on the cable. Check plus and minus first: the mount has no protection if they are swapped.'],('RA','DEC','pole','tracking','latitude','altaz','flange','saddle','reducer','home'),1)
def last_upgrades(): before(['**None of this has been built.** Have the 12 V wiring and the parts that carry the load checked by a qualified person, before you make them and before you use them.',WEIGHT%(' (do not count the counterweight)',' **No upgrade raises this limit.**'),HAND,FIXED,'**The counterweight first, then the telescope.** To take them off, the telescope first.',TRIPOD,'**12 V, with the fuses of the guide. With the Power or the Saddle kit: 11 to 15 V only.** The sockets of the saddle give the voltage of your supply.'],('kit','base','RA','DEC','latitude','azimuth','cradle','flange','saddle','home'),2)
# ------------------------------------------------------------------ pictures for the web pages: white background, short labels at most
def few_colours(s):
    """256 colours, mixed point by point: no bands in the shadows. White stays really white, or the picture would show as a grey box on a web page"""
    P=s.quantize(255,Image.Quantize.MEDIANCUT,kmeans=2); c=(P.getpalette()+[0]*768)[:765]+[255]*3; P.putpalette(c); q=s.quantize(palette=P,dither=Image.Dither.FLOYDSTEINBERG)
    a=np.array(q); a[np.asarray(s).min(2)>=254]=255; o=Image.fromarray(a,'P'); o.putpalette(c); return o
def save(im,name,wide=1600,high=1600,most=400_000):
    """without its white edges, at most `wide` x `high` pixels and `most` bytes"""
    im=im.convert('RGB'); a=np.asarray(im.convert('L'))<250; r,c=np.flatnonzero(a.any(1)),np.flatnonzero(a.any(0)); g=int(.015*max(im.size)); B=(c[0],r[0],c[-1]+1,r[-1]+1); E=Image.new('RGB',(B[2]-B[0]+2*g,B[3]-B[1]+2*g),'white'); E.paste(im.crop(B),(g,g)); q=min(1,wide/E.width,high/E.height)
    while True:
        s=E.resize((int(E.width*q),int(E.height*q)),Image.LANCZOS) if q<1 else E; f=OUT+name+'.png'; s.save(f,optimize=True)
        if os.path.getsize(f)>most: few_colours(s).save(f,optimize=True)
        if os.path.getsize(f)<=most: break
        q*=min(.96,math.sqrt(most/os.path.getsize(f)))
    print(f'  {name}.png',s.size,os.path.getsize(f)//1000,'kB')
def drawn(name,size,draw,**k):
    """a picture with lines and labels: drawn on a page of its own"""
    t=fitz.open(); p=Page(t,size=size); draw(p); x=p.p.get_pixmap(dpi=int(1.32*k.get('wide',1600)/size[0]*25.4),alpha=False); save(Image.frombytes('RGB',(x.width,x.height),x.samples),name,**k)
def web():
    for n in('v2-telescope','v2-front','kit-power','kit-saddle','kit-quiet','kit-homing','kit-counterweight','all-kits','polar-base'): save(layout.picture(n)[0],n,high=1500)
    drawn('v2-blocks',(150,170),lambda p:blocks(p,22,8,104,152,('Foot: fixed','Body: RA','Saddle: DEC')),high=1500)
    def three_poses(kind):
        def draw(p):
            F=poses(p,kind,120,48,74,.115)
            if kind=='ra':
                for f,s in((F[0],'a'),(F[2],'c')): g=project('v2-ra-'+s,F48); p.arrow([f(*g((0,0,175))),f(*g((0,0,345)))],RA,.6,dash=AXIS)
        return draw
    drawn('v2-ra',(240,75),three_poses('ra')); drawn('v2-dec',(240,75),three_poses('dec'))
    def parts_of_drive(p): f=p.image('v2-drive',46,4,110,98); labels(p,'v2-drive',f,[(q[0],q[1].replace('Harmonic r','R'),'',*q[3:]) for q in DRIVE if 'Shaft' not in q[1]],2,160,8,96,38,36,14)
    drawn('v2-drive',(200,106),parts_of_drive,wide=1400)
    def parts_of_mount(p): f=p.image('v2-exploded',22,4,186,166); numbered(p,'v2-exploded',f,[(WHERE.get(n,'/'+n+' '),n,'',TONE(n)) for n,t in V2],0,212,6,170,18,14,8.2)
    drawn('v2-exploded',(230,176),parts_of_mount)
DOCS=(('how-it-works','HEMY · How it works','The mount HEMY v2.0: its movements and its parts',((title,'HEMY at a glance'),(sky,'The sky turns'),(three,'Three blocks, two movements'),(two_axes,'Two axes, two motors'),(drive,'From the motor to the telescope'),(inside,'Inside the mount'),(last_mount,'Before you start'))),
      ('upgrades-in-pictures','HEMY · The upgrades, never built','The five kits and the Polar Base: designed and calculated, never built or tested',((kits,'Five kits'),(base,'The Polar Base: two wheels, two screws'),(base_apart,'The Polar Base, taken apart'),(last_upgrades,'Before you start'))))
if __name__=='__main__':
    only=os.environ.get('ONLY','')      # ONLY=web: the web pictures alone. ONLY=how-it-works: one document alone
    for name,foot,subject,pages in DOCS:
        if only and only!=name: continue
        d=fitz.open()
        for page,_ in pages: page()
        for i,g in enumerate(d):
            for k,v in FONT_FILES.items(): g.insert_font(k,fontbuffer=v)
            g.insert_text((MARGIN*MM,(H-3.2)*MM),f'{foot} · {DATE} · licence GPL-3.0',fontsize=8,fontname='n',color=GREY); t=f'{i+1} / {len(d)}'; g.insert_text(((W-MARGIN-width(t,8))*MM,(H-3.2)*MM),t,fontsize=8,fontname='n',color=GREY)
        d.set_toc([[1,t,i+1] for i,(_,t) in enumerate(pages)]); d.set_metadata(dict(title=foot.replace(' ·',' -'),subject=subject,creator='FreeCAD + how_it_works.py',producer='PyMuPDF')); d.subset_fonts(); f=OUT+name+'.pdf'; d.save(f,garbage=4,deflate=True,use_objstms=1); print(f'{len(d)} pages, {os.path.getsize(f)/1e6:.1f} MB: {f}')
    if only in('','web'): web()
