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
    o,a,b=two('overview~a','overview~b',1150); d=ImageDraw.Draw(o); X=1250
    for p,q,n in (((X+362,641),(X+215,700),1),((X+366,592),(X+225,560),2),((428,470),(240,530),3),((X+470,440),(X+225,425),4),((750,480),(1010,360),5),((462,625),(270,670),6),((980,600),(1160,560),7),((790,725),(1095,890),8),((795,790),(870,985),9),((X+490,628),(X+150,850),10),((X+745,800),(X+905,945),11),((X+950,400),(X+1150,330),12)): bubble(d,p,q,n,1.3)
    save(o,PB+'overview.jpg',1600)
def motions():
    L=[load(n) for n in ('motions~30','motions~48','motions~60','motions~top')]; X0,Y0,H=170,95,800; W1=670; o=back(W1*3+620,H+20); x=0
    d=ImageDraw.Draw(o)
    for (i,p,w),t in zip(L,('30.5°','48°','60.5°','Azimuth ± 6°')):
        q=W1 if t[0].isdigit() else 620; o.alpha_composite(i.crop((X0+(20 if q==620 else 0),Y0,X0+(20 if q==620 else 0)+q,Y0+H)),(x,20)); tag(d,(x+q/2,50),t,1.25); m=lambda k:(p[k][0]+x-X0-(20 if q==620 else 0),p[k][1]+20-Y0)
        if t[0].isdigit(): c=m('pivot'); T=m('top'); r=math.hypot(T[0]-c[0],T[1]-c[1])*1.25; a=math.degrees(math.atan2(T[1]-c[1],T[0]-c[0])); arc(d,c,r,a-14,a+14,BLUE)
        else: arc(d,m('c'),290,-90-32,-90+32,BLUE)
        x+=q
    save(o,PB+'motions.jpg',1600)
def clearance():
    i,p,w=load('clearance'); o=back(*i.size); o.alpha_composite(i); d=ImageDraw.Draw(o); x=p['face'][0]
    for y in range(40,i.height-60,34): d.line([(x,y),(x,y+20)],fill=RED,width=5)
    tag(d,(x+230,i.height-150),'face of the saddle',1.05,RED); d.line([(x+4,i.height-150),(x+60,i.height-150)],fill=RED,width=4); tag(d,(p['tube'][0],p['tube'][1]+40),'tube of 238 mm',1.05); name(d,p['hood'],(p['hood'][0]+520,p['hood'][1]+10),'hood of the motors',1.05)
    save(o,PB+'clearance.jpg',1400)
def tripod():
    i,p,w=load('tripod'); o=back(*i.size); o.alpha_composite(i); d=ImageDraw.Draw(o); n=p['n']; b=(648,p['leg'][1])
    tag(d,(n[0]+215,n[1]-215),'North, the pole',1.1,BLUE); arrow(d,(n[0]+50,n[1]-50),(n[0]+185,n[1]-175),BLUE,8,36); name(d,b,(b[0]-270,b[1]-10),'one leg to the south',1.05)
    save(o,PB+'tripod.jpg',1400)
def exploded():
    i,p,w=load('exploded'); o=back(*i.size); o.alpha_composite(i); d=ImageDraw.Draw(o)
    for p,q,t in (((800,130),(1000,60),'PL-B06 Altitude bar'),((982,221),(1155,222),'PL-P21 Latitude scale'),((224,879),(288,771),'PL-P20 Azimuth crown'),((819,466),(683,360),'PL-P04 Altitude crown'),((590,290),(420,225),'PL-B04 Tilt plate'),((470,610),(300,510),'PL-B03 Cheek'),((1030,575),(1130,615),'PL-B03 Cheek'),((700,635),(480,425),'PL-B02 Azimuth plate'),((955,650),(1062,745),'PL-B05 Yoke'),((945,482),(985,405),'PL-H37 Altitude wheel'),((690,900),(312,1050),'PL-B01 Tripod plate'),((475,745),(270,690),'PL-B07 Motor plate'),((290,900),(290,985),'PL-H41 Azimuth wheel'),((588,1020),(370,1120),'PL-K28 Hexagon spacer'),((600,1245),(390,1300),'PL-B08 Riser plate'),((850,1085),(1060,1005),'PL-P17 Electronics cover'),((1140,1268),(1400,1370),'PL-P18 Electronics drawer'),((1115,1170),(1340,1120),'PL-E01 Board'),((1345,830),(1510,760),'PL-K01 Altitude motor'),((915,880),(1045,925),'PL-K01 Azimuth motor'),((1560,290),(1500,150),'PL-P19 Motor hood')): name(d,p,q,t,.95)
    o=o.crop((110,20,1720,1430)); save(o,PB+'exploded.jpg',1600)
def section():
    """the section of the base with its names: the same shapes and hatching as picture 6 of the design"""
    i=Image.open(SIX+'section_light~.png').convert('RGBA').resize((2400,1700),Image.LANCZOS); p=json.load(open(SIX+'section_light.json'))['points']; o=back(*i.size); o.alpha_composite(i); d=ImageDraw.Draw(o)
    for k,q,t in SECT: name(d,p.get(k,k) if isinstance(k,str) else k,q,t,1.15)
    if GAP: (a,b,c)=GAP; [d.line([a_,(a_[0]+c[0],a_[1]+c[1])],fill=BLUE,width=3) for a_ in (a,b)]; m=((a[0]+b[0])/2+c[0]*.8,(a[1]+b[1])/2+c[1]*.8); arrow(d,m,(a[0]+c[0]*.8,a[1]+c[1]*.8),BLUE,5,22); arrow(d,m,(b[0]+c[0]*.8,b[1]+c[1]*.8),BLUE,5,22); tag(d,(m[0]-70,m[1]-14),'gap',1.15,BLUE)
    save(o,PB+'section.png',1600)
SECT=(((1180,185),(930,95),'altitude bar'),((1165,372),(1440,215),'threaded rod'),((1075,435),(820,452),'yoke'),((1550,440),(1790,330),'tilt plate'),((1786,685),(2110,640),'altitude pivot'),((1215,692),(1445,652),'altitude wheel'),((1255,590),(1400,560),'altitude crown'),((1083,345),(720,352),'latitude scale'),((864,620),(560,470),'belt'),((433,742),(190,640),'motor hood'),((560,960),(170,1010),'altitude motor'),
    ((1520,938),(1345,790),'disc springs'),((1696,994),(1625,765),'ball bearing'),((1845,985),(2140,900),'azimuth plate'),((1856,1088),(2140,1045),'tripod plate'),((1131,1095),(958,1116),'barrel nut'),((1792,1144),(2145,1180),'hexagon spacer'),((1680,1450),(2140,1500),'riser plate'),((884,1290),(420,1440),'electronics drawer'),((1330,1368),(1000,1590),'controller board'))
GAP=((1181,293),(1146,419),(-250,-72)); SIX='HEMY_WORK/six2/out/'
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
