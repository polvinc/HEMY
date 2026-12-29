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
    for p,q,n in ((b['tripod'],(X+170,930),1),(b['azplate'],(X+520,1010),2),(a['cheek'],(130,420),3),(b['tilt'],(X+260,330),4),(a['altwheel'],(1010,420),5),(a['azwheel'],(150,800),6),(a['altmotor'],(1160,640),7),(a['azmotor'],(330,1040),8),(a['box'],(700,1100),9),(b['springs'],(X+830,330),10)): bubble(d,p,q,n,1.3)
    save(o,PB+'overview.jpg',1600)
def motions():
    L=[load(n) for n in ('motions~30','motions~48','motions~60','motions~top')]; X0,Y0,H=210,95,800; W1=630; o=back(W1*3+620,H+20); x=0
    d=ImageDraw.Draw(o)
    for (i,p,w),t in zip(L,('30.5°','48°','60.5°','Azimuth ± 6°')):
        q=W1 if t[0].isdigit() else 620; o.alpha_composite(i.crop((X0-(20 if q==620 else 0),Y0,X0-(20 if q==620 else 0)+q,Y0+H)),(x,20)); tag(d,(x+q/2,50),t,1.25); m=lambda k:(p[k][0]+x-X0+(20 if q==620 else 0),p[k][1]+20-Y0)
        if t[0].isdigit(): c=m('pivot'); T=m('top'); r=math.hypot(T[0]-c[0],T[1]-c[1])*1.25; a=math.degrees(math.atan2(T[1]-c[1],T[0]-c[0])); arc(d,c,r,a-14,a+14,BLUE)
        else: arc(d,m('c'),290,-90-32,-90+32,BLUE)
        x+=q
    save(o,PB+'motions.jpg',1600)
def clearance():
    i,p,w=load('clearance'); o=back(*i.size); o.alpha_composite(i); d=ImageDraw.Draw(o); x=p['face'][0]
    for y in range(40,i.height-60,34): d.line([(x,y),(x,y+20)],fill=RED,width=5)
    tag(d,(x+230,i.height-150),'face of the saddle',1.05,RED); d.line([(x+4,i.height-150),(x+60,i.height-150)],fill=RED,width=4); tag(d,(p['tube'][0],p['tube'][1]+40),'tube of 238 mm',1.05); print(p)
    save(o,PB+'clearance.jpg',1400)
def tripod():
    i,p,w=load('tripod'); o=back(*i.size); o.alpha_composite(i); d=ImageDraw.Draw(o); print(p); n=p['n']; b=p['box']
    tag(d,(n[0]+190,n[1]-250),'North, the pole',1.1,BLUE); arrow(d,(n[0]+60,n[1]-90),(n[0]+165,n[1]-215),BLUE,8,36); name(d,(b[0]+40,b[1]+20),(b[0]+30,b[1]+260),'Electronics box',1.05)
    save(o,PB+'tripod.jpg',1400)
def exploded():
    i,p,w=load('exploded'); o=back(*i.size); o.alpha_composite(i); d=ImageDraw.Draw(o); k=1.2
    for (x,y),(u,v),t in (((790,145),(1010,120),'PL-B06 Altitude bar'),((610,285),(430,235),'PL-B04 Tilt plate'),((520,560),(345,480),'PL-B03 Cheek'),((965,510),(1130,470),'PL-B03 Cheek'),((640,600),(560,420),'PL-B02 Azimuth plate'),((900,575),(1110,528),'PL-B05 Yoke'),((735,775),(470,1010),'PL-B01 Tripod plate'),((655,890),(680,1070),'PL-B07 Motor plate'),((375,790),(330,920),'PL-H41 Azimuth wheel'),((880,460),(1130,385),'PL-H37 Altitude wheel'),((850,740),(960,680),'PL-K01 Azimuth motor'),((1215,670),(1245,578),'PL-K01 Altitude motor'),((1060,790),(1230,860),'PL-P18 Lid'),((1000,930),(1200,975),'PL-P17 Electronics box')): name(d,(x*k,y*k),(u*k,v*k),t,.95)
    o=o.crop((230,60,1690,1330)); save(o,PB+'exploded.jpg',1600)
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
