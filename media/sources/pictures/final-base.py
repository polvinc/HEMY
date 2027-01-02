from lab2 import *
import sys, math
W='HEMY_REPO/'; PB=W+'polar-base/pictures/'; RED=(200,30,40)
def arrow(d,p,q,col,w=7,h=26):
    a=math.atan2(q[1]-p[1],q[0]-p[0]); e=(q[0]-h*.7*math.cos(a),q[1]-h*.7*math.sin(a)); d.line([tuple(p),e],fill=col,width=w); d.polygon([tuple(q),(q[0]-h*math.cos(a-.42),q[1]-h*math.sin(a-.42)),(q[0]-h*math.cos(a+.42),q[1]-h*math.sin(a+.42))],fill=col)
def arc(d,c,r,a0,a1,col,w=8,both=True):
    P=[(c[0]+r*math.cos(math.radians(a)),c[1]+r*math.sin(math.radians(a))) for a in np.linspace(a0,a1,60)]; d.line(P[3:-3],fill=col,width=w,joint='curve'); arrow(d,P[-5],P[-1],col,w,34); both and arrow(d,P[4],P[0],col,w,34)
def tag(d,q,t,s=1.,col=INK): f=F(30*s); w=d.textlength(t,font=f); h=46*s; d.rounded_rectangle([q[0]-w/2-16*s,q[1]-h/2,q[0]+w/2+16*s,q[1]+h/2],10*s,fill=col); d.text(tuple(q),t,font=f,fill='white',anchor='mm')
def big():
    save(Image.open(D+'front~.png').convert('RGB'),W+'hemy-v2.1/pictures/hero.jpg',2000)
def hero(): save(Image.open(D+'hero~.png').convert('RGB'),PB+'hero.jpg',1600)
def over():
    """the same numbers as the list under the picture in polar-base/README.md"""
    o,a,b=two('overview~a','overview~b',1150); d=ImageDraw.Draw(o); X=1250
    for p,q,n in (((X+880,785),(X+1060,1000),1),((X+905,690),(X+1160,640),2),(a['cheek'],(190,400),3),((X+695,475),(X+1030,330),4),((720,545),(1010,310),5),((430,690),(190,900),6),((935,690),(1180,760),7),((716,707),(560,1020),8),((X+420,800),(X+250,1010),9),((X+824,660),(X+1110,500),10),((X+870,742),(X+1160,810),11),((1000,790),(1120,960),12)): bubble(d,p,q,n,1.3)
    save(o.crop((0,130,2500,1100)),PB+'overview.jpg',1600)
def motions():
    L=[load(n) for n in ('motions~30','motions~48','motions~60','motions~top')]; Y0,H=60,800; o=back(800*3+640,H); x=0; d=ImageDraw.Draw(o)
    for (i,p,w),t,X0,q in zip(L,('30.5°','48°','60.5°','Azimuth ± 6°'),(95,95,95,182),(800,800,800,640)):
        o.alpha_composite(i.crop((X0,Y0,X0+q,Y0+H)),(x,0)); tag(d,(x+q/2,50 if q==800 else 36),t,1.3); m=lambda k:(p[k][0]+x-X0,p[k][1]-Y0)
        if q==800: c=m('pivot'); T=m('top'); r=math.hypot(T[0]-c[0],T[1]-c[1])*1.25; a=math.degrees(math.atan2(T[1]-c[1],T[0]-c[0])); arc(d,c,r,a-14,a+14,BLUE)
        else: arc(d,m('c'),204,-90-32,-90+32,BLUE)
        x+=q
    save(o,PB+'motions.jpg',1600)
def clearance():
    i,p,w=load('clearance'); o=back(*i.size); o.alpha_composite(i); d=ImageDraw.Draw(o); x=p['face'][0]
    for y in range(40,i.height-30,34): d.line([(x,y),(x,y+20)],fill=RED,width=5)
    tag(d,(x+230,i.height-60),'face of the saddle',1.05,RED); d.line([(x+4,i.height-60),(x+60,i.height-60)],fill=RED,width=4); tag(d,(1262,540),'tube of 238 mm',1.05); name(d,(600,770),(310,830),'hood of the motors',1.05); name(d,(912,770),(1250,1090),'electronics box',1.05)
    save(o,PB+'clearance.jpg',1400)
def tripod():
    i,p,w=load('tripod'); o=back(*i.size); o.alpha_composite(i); d=ImageDraw.Draw(o); n=p['n']; b=(648,p['leg'][1])
    tag(d,(n[0]+215,n[1]-215),'North, the pole',1.1,BLUE); arrow(d,(n[0]+50,n[1]-50),(n[0]+185,n[1]-175),BLUE,8,36); name(d,b,(b[0]-270,b[1]-10),'one leg to the south',1.05)
    save(o,PB+'tripod.jpg',1400)
def exploded():
    """numbers and names of the parts. The home sensors, an option, only with their numbers"""
    i,p,w=load('exploded'); o=back(*i.size); o.alpha_composite(i); d=ImageDraw.Draw(o)
    for p,q,t in (((1030,118),(1270,60),'PL-B06 Altitude bar'),((688,215),(470,150),'PL-P21 Latitude scale'),((1200,320),(1460,290),'PL-B04 Tilt plate'),((325,590),(190,655),'PL-P20 Azimuth crown'),((430,535),(298,435),'PL-H41 Azimuth wheel'),((812,512),(620,365),'PL-P04 Altitude crown'),((795,612),(672,435),'PL-H37 Altitude wheel'),
        ((1118,612),(1340,425),'PL-H12 Disc springs'),((1160,690),(1345,495),'PL-B02 Azimuth plate'),((1278,688),(1290,610),'PL-B03 Cheek (2)'),((800,785),(830,850),'PL-B05 Yoke'),((372,815),(210,850),'PL-B07 Motor plate'),((540,850),(600,765),'PL-K01 Azimuth motor'),((640,1160),(700,1338),'PL-K01 Altitude motor'),((290,1300),(290,1385),'PL-P19 Motor hood'),
        ((1165,955),(1120,1180),'PL-H51 Needle bearing'),((1000,1070),(893,1258),'PL-B01 Tripod plate'),((1268,1090),(1228,1330),'PL-P18 Electronics box'),((1450,1095),(1440,1245),'PL-E01 Board'),((1620,1195),(1600,1345),'PL-P17 Electronics cover'),((1455,645),(1480,560),'PL-P24'),((1580,665),(1680,620),'PL-P25'),((1493,760),(1600,765),'PL-E12'),((1480,835),(1600,850),'PL-P23')): name(d,p,q,t,.92)
    o=o.crop((20,15,1800,1425)); save(o,PB+'exploded.jpg',1600)
def section():
    """the section of the base with its names: the same shapes and hatching as picture 6 of the design"""
    i=Image.open(SIX+'section_light~.png').convert('RGBA').resize((2400,1500),Image.LANCZOS); p=json.load(open(SIX+'section_light.json'))['points']; o=back(*i.size); o.alpha_composite(i); d=ImageDraw.Draw(o)
    for k,q,t in SECT: name(d,p.get(k,k) if isinstance(k,str) else k,q,t,1.15)
    a,b,c=p['gap0'],p['gap1'],OFF; [d.line([a_,(a_[0]+c[0],a_[1]+c[1])],fill=BLUE,width=3) for a_ in (a,b)]; m=((a[0]+b[0])/2+c[0]*.8,(a[1]+b[1])/2+c[1]*.8); arrow(d,m,(a[0]+c[0]*.8,a[1]+c[1]*.8),BLUE,5,22); arrow(d,m,(b[0]+c[0]*.8,b[1]+c[1]*.8),BLUE,5,22); tag(d,(m[0]-70,m[1]-14),'gap',1.15,BLUE)
    save(o,PB+'section.png',1600)
SECT=(((1233,145),(1450,110),'threaded rod'),((1150,300),(880,120),'altitude bar'),((1105,262),(690,215),'latitude scale'),((1220,672),(1440,775),'altitude crown'),((1160,755),(1440,840),'altitude wheel'),((1060,905),(1400,905),'yoke'),((1490,520),(1780,380),'tilt plate'),((1768,765),(2080,720),'altitude pivot'),((800,712),(520,460),'belt'),((392,905),(190,690),'motor hood'),((600,1000),(190,1110),'altitude motor'),
    ((1945,985),(2210,870),'disc springs'),((2075,1070),(2250,1000),'azimuth plate'),((2050,1148),(2250,1130),'needle bearing'),((2075,1262),(2250,1280),'tripod plate'),((1797,1082),(1700,1420),'ball bearing'),((1110,1165),(960,1400),'barrel nut'))
OFF=(-250,-79)        # the two lines of the gap go this far to the left
SIX='HEMY_WORK/six2/out/'
def sizes():
    k=4.5455; A=load('size~side')[0]; B=load('size~front')[0]; W1,W2,H=1080,1000,1225; o=back(W1+W2,H); ox,oy=640,880; d=ImageDraw.Draw(o)
    sx=lambda x:ox+x*k; sz=lambda z:oy-z*k; ty=W1+500; fy=lambda y:ty-(y-7)*k
    clip=lambda i,x0,x1,y1:i.crop((x0,0,x1,y1)); a=clip(A,750-ox+60,750+440,750+150); o.alpha_composite(a,(60,oy-750)); q=clip(B,750-400,750+330,750+150); o.alpha_composite(q,(int(fy(0))-400,oy-750))
    def dim(p,q,t,off):
        v=p[0]==q[0]; e=9
        if v:
            x=p[0]+off
            for y in (p[1],q[1]): d.line([(p[0]+(12 if off>0 else -12),y),(x+(12 if off>0 else -12),y)],fill=BLUE,width=2)
            arrow(d,(x,(p[1]+q[1])/2),(x,p[1]),BLUE,3,18); arrow(d,(x,(p[1]+q[1])/2),(x,q[1]),BLUE,3,18); tag(d,(x,(p[1]+q[1])/2),t,.95,BLUE)
        else:
            y=p[1]+off
            for x in (p[0],q[0]): d.line([(x,p[1]+(12 if off>0 else -12)),(x,y+(12 if off>0 else -12))],fill=BLUE,width=2)
            arrow(d,((p[0]+q[0])/2,y),(p[0],y),BLUE,3,18); arrow(d,((p[0]+q[0])/2,y),(q[0],y),BLUE,3,18); tag(d,((p[0]+q[0])/2,y),t,.95,BLUE)
    dim((sx(-54),sz(-30.5)),(sx(67),sz(-30.5)),'case 121',62); dim((sx(-92.7),sz(-30.5)),(sx(85.7),sz(-30.5)),'178',132)
    dim((sx(85.7),sz(0)),(sx(85.7),sz(129)),'case 129',90); dim((sx(-92.7),sz(-30.5)),(sx(-92.7),sz(161)),'192',-70)
    dim((fy(56),sz(-30.5)),(fy(-56),sz(-30.5)),'case 112',62); dim((fy(71),sz(-30.5)),(fy(-56),sz(-30.5)),'127',132)
    tag(d,(W1/2+60,28),'from the side',.95); tag(d,(ty,28),'saddle side',.95); tag(d,(W1+W2-90,H-34),'mm',.9,BLUE)
    save(o,W+'hemy-v2.1/pictures/sizes.png',1600)
if __name__=='__main__':
    for x in sys.argv[1:]: globals()[x]()
