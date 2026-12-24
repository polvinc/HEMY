"""comp.py draft|final out.mp4 : 3D frames + texts + sound"""
import sys,json,os,subprocess,math,functools,time
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from multiprocessing import Pool
S='/Users/paulvincent/PyProg/HEMY/wip-video/sources/'; W,H,FPS=1280,720,30
AN='/System/Library/Fonts/Avenir Next.ttc'; AC='/System/Library/Fonts/Avenir Next Condensed.ttc'
def idx(path,style):
    for i in range(20):
        try: n=ImageFont.truetype(path,20,index=i).getname()
        except Exception: break
        if n[1]==style: return i
    raise SystemExit(f'pas de police {style}')
ST={k:(AN,idx(AN,s)) for k,s in dict(h='Heavy',hi='Heavy Italic',b='Bold',d='Demi Bold',m='Medium',r='Regular').items()}
@functools.lru_cache(None)
def font(k,s): return ImageFont.truetype(ST[k][0],s,index=ST[k][1])
RED=(240,20,44); WHITE=(244,247,252); SOFT=(176,190,214); DIM=(150,166,196); NAVY=(5,10,24)
KC={'v2.1':(238,64,62),'v2.2':(72,132,255),'v2.3':(52,200,112),'v2.4':(40,196,204),'v2.5':(172,112,244),'v2.6':(255,186,40)}
@functools.lru_cache(None)
def spr(runs,track=0,shadow=True):
    """runs: ((text,font key,size,colour),...) on one base line -> RGBA array, base line offset"""
    w=0; asc=max(font(k,s).getmetrics()[0] for _,k,s,_ in runs); desc=max(font(k,s).getmetrics()[1] for _,k,s,_ in runs)
    for t,k,s,c in runs: w+=font(k,s).getlength(t)+track*len(t)
    P=14; im=Image.new('RGBA',(int(w)+2*P+4,asc+desc+2*P),(0,0,0,0)); d=ImageDraw.Draw(im); x=P
    for t,k,s,c in runs:
        f=font(k,s)
        if track:
            for ch in t: d.text((x,P+asc),ch,font=f,fill=c+(255,),anchor='ls'); x+=f.getlength(ch)+track
        else: d.text((x,P+asc),t,font=f,fill=c+(255,),anchor='ls'); x+=f.getlength(t)
    a=np.asarray(im).astype('f4')/255
    if shadow:
        from scipy.ndimage import gaussian_filter
        sh=np.clip(gaussian_filter(a[...,3],5)*1.25,0,1)*.80; al=a[...,3]+sh*(1-a[...,3]); rgb=np.where(al[...,None]>1e-4,(a[...,:3]*a[...,3:4]+np.array(NAVY)/255*(sh*(1-a[...,3]))[...,None])/np.maximum(al,1e-4)[...,None],0); a=np.dstack([rgb,al]).astype('f4')
    return a,P,P+asc,w
def put(F,a,x,y,al=1.):
    x,y=int(round(x)),int(round(y)); h,w=a.shape[:2]; x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0 or al<=.003: return
    q=a[y0-y:y1-y,x0-x:x1-x]; m=q[...,3:4]*al; F[y0:y1,x0:x1]=F[y0:y1,x0:x1]*(1-m)+q[...,:3]*m
def eo(x,p=3): x=min(1,max(0,x)); return 1-(1-x)**p
def es(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def al(t,a,b,fi=.35,fo=.3): return max(0,min(1,(t-a)/fi,(b-t)/fo))
def txt(F,t,a,b,x,y,runs,anchor='l',track=0,dy=16,fi=.35,fo=.3,k=1.):
    A=al(t,a,b,fi,fo)*k
    if A<=0: return
    if isinstance(runs[0],str): runs=(runs,)
    s,px,by,w=spr(tuple(tuple(r) for r in runs),track); off=dy*(1-eo((t-a)/.6)); X=x-px-(0 if anchor=='l' else w if anchor=='r' else w/2); put(F,s,X,y-by+off,es(A))
def rect(F,x0,y0,x1,y1,c,a):
    x0,y0,x1,y1=[int(round(v)) for v in(x0,y0,x1,y1)]; x0,x1=max(0,x0),min(W,x1); y0,y1=max(0,y0),min(H,y1)
    if x1>x0 and y1>y0 and a>0: F[y0:y1,x0:x1]=F[y0:y1,x0:x1]*(1-a)+np.array(c,'f4')/255*a
def poly(F,pts,c,a,w=2.,dot=None):
    """antialiased line (and dot), 3x supersampled in its own box"""
    if a<=0: return
    xs=[p[0] for p in pts]+([dot[0]] if dot else []); ys=[p[1] for p in pts]+([dot[1]] if dot else []); m=12; x0,y0=int(max(-40,min(xs))-m),int(max(-40,min(ys))-m); x1,y1=int(min(W+40,max(xs))+m),int(min(H+40,max(ys))+m)
    if x1-x0<2 or y1-y0<2: return
    k=3; im=Image.new('L',((x1-x0)*k,(y1-y0)*k),0); d=ImageDraw.Draw(im); q=[((x-x0)*k,(y-y0)*k) for x,y in pts]
    if len(q)>1: d.line(q,fill=255,width=max(1,int(w*k)),joint='curve')
    if dot: X,Y,r=(dot[0]-x0)*k,(dot[1]-y0)*k,dot[2]*k; d.ellipse((X-r,Y-r,X+r,Y+r),fill=255)
    m_=np.asarray(im.resize((x1-x0,y1-y0),Image.BOX)).astype('f4')/255; put(F,np.dstack([np.full(m_.shape+(3,),np.array(c,'f4')/255),m_]),x0,y0,a)
def call(F,t,a,b,p,lab,lx,ly,c,side='l'):
    """label at a fixed place, leader line to the moving anchor p (0..1)"""
    A=es(al(t,a,b,.3,.25))
    if A<=0 or p is None: return
    s,px,by,w=spr(((lab,'d',22,WHITE),),0,False); px0,py0=p[0]*W,p[1]*H; g=eo((t-a)/.5); R=side=='r'; bx0=lx-(w+24 if R else 0); bx1=bx0+w+24; tx,ty=(bx0 if R else bx1),ly+16; el=(-1 if R else 1)*min(30,abs(px0-tx)*.4); X,Y=tx+el,ty
    poly(F,[(tx,ty),(X,Y),(X+(px0-X)*g,Y+(py0-Y)*g)],c,A*.95,2.); poly(F,[],c,A*g,2,(px0,py0,5.5)); poly(F,[],WHITE,A*g,2,(px0,py0,2.4)); rect(F,bx0,ly-3,bx1,ly+36,NAVY,.80*A); rect(F,*((bx0,ly-3,bx0+4,ly+36) if R else (bx1-4,ly-3,bx1,ly+36)),c,A); put(F,s,bx0+(14 if R else 9)-px,ly+24-by,A)
GR=np.clip((np.arange(H)-(H-250))/250,0,1)[:,None,None]**1.3
GT=np.clip((110-np.arange(H))/110,0,1)[:,None,None]**.8
def base(F,k=.72): F*=1-k*GR
def panel(F,x0,y0,x1,y1,a): rect(F,x0,y0,x1,y1,NAVY,.62*a)
def header(F,t,d,k,title,sub,price=None,note='rough estimate, one set',a=.15):
    c=KC.get(k,WHITE); base(F,.72*min(1,max(0,(t)/.4))); b=d+1
    rect(F,56,604,56+5,676,c,es(al(t,a,b)))
    if k in KC: txt(F,t,a,b,76,640,((k,'h',58,c),('   '+title,'b',34,WHITE)))
    else: txt(F,t,a,b,76,640,((title,'h',44,WHITE),))
    txt(F,t,a+.12,b,78,674,((sub,'m',22,SOFT),))
    if price: txt(F,t,a+.5,b,W-56,640,((price,'h',46,WHITE),),'r'); txt(F,t,a+.6,b,W-56,674,((note,'m',20,SOFT),),'r')
def strip(F,t,d,cur,a0=1.):
    F*=1-.86*GT; x=56; 
    for k in('v2.0','v2.1','v2.2','v2.3','v2.4','v2.5','v2.6'):
        on=k==cur; c=KC.get(k,SOFT) if on else DIM; s,px,by,w=spr(((k,'b' if on else 'd',21,c),),0); put(F,s,x-px,50-by,a0*(1 if on else .75)); 
        if on: rect(F,x,58,x+w,61,c,a0*es(min(1,t/.4)))
        x+=w+24
    s,px,by,w=spr((('DRAFT','b',19,(255,214,120)),('  calculated, not built yet','m',19,SOFT)),0); put(F,s,W-56-w-px,50-by,a0)
def interp(K,t):
    q=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(min(1,max(0,x)))
    if t<=K[0][0]: return K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t<=b: return x+(y-x)*q((t-a)/(b-a))
    return K[-1][1]
def big(F,t,a,b,x,y,lab,val,c=WHITE,anchor='l'):
    txt(F,t,a,b,x,y-40,((lab,'d',20,SOFT),),anchor); txt(F,t,a,b,x,y,((val,'h',40,c),),anchor)
# ---------------------------------------------------------------- texts of each shot
def o_title(F,t,d,A):
    x=640; txt(F,t,.85,9,x,330,(('HEM','h',150,RED),('Y','hi',150,RED)),dy=0,fi=.25)
    g=[]
    for w_ in('Harmonic','Equatorial','Mount'): g+=[(w_[0],'b',33,RED),(w_[1:]+' ','m',33,WHITE)]
    txt(F,t,1.35,9,x+6,384,tuple(g+[('Y','hi',33,RED),('ourself','m',33,WHITE)])); rect(F,x+6,412,x+6+560*eo((t-1.9)/.9),415,RED,es(al(t,1.9,9)))
    txt(F,t,2.1,9,x+6,462,(('A first look at what comes after v2.0','d',28,WHITE),)); txt(F,t,2.4,9,x+6,498,(('December 2026','m',22,SOFT),))
def o_byhand(F,t,d,A):
    base(F,.8); L=[('v1.0','July 2024',.3,2.0),('v1.1','December 2024',2.55,4.4),('v2.0','April 2025',5.05,6.3)]
    for k,s,a,b in L: txt(F,t,a,b,W-70,200,((k,'h',84,WHITE),),'r'); txt(F,t,a+.1,b,W-72,238,((s,'m',26,SOFT),),'r')
    for k,q in(('v1.0','v10'),('v1.1','v11'),('v2.0','v20')):
        if q in A: p=A[q]; txt(F,t,7.0,99,p[0]*W,p[1]*H-14,((k,'h',34,WHITE),),'c')
    txt(F,t,.7,99,56,636,(('From v1.0 to v2.0: all made by hand.','h',42,WHITE),)); txt(F,t,1.3,99,57,674,(('Designed, drawn, wired and tested by hand.','m',23,SOFT),))
def o_explode(F,t,d,A):
    base(F,.85); y=560; txt(F,t,.5,5.9,56,y,(('What comes next is a draft.','h',46,WHITE),)); txt(F,t,1.0,5.9,57,y+42,(('Six upgrades, so far designed only with Claude, the right tools and my own expertise.','d',24,WHITE),)); txt(F,t,1.7,5.9,57,y+78,(('Modelled in 3D and calculated. Not built, not tested yet.','m',23,(255,214,120)),))
def o_v21(F,t,d,A):
    c=KC['v2.1']; header(F,t,d,'v2.1','Power flange and fuses','New RA base flange with a high-current 12 V inlet','≈ €160'); strip(F,t,d,'v2.1')
    call(F,t,3.55,4.95,A['xt60'],'XT60 power inlet',90,470,c); call(F,t,2.8,4.95,A['f3'],'15 A fuse behind the inlet',W-90,250,c,'r'); call(F,t,5.5,7.65,A['cfus'],'Two fuses: one for the saddle, one for the mount',W-60,110,c,'r')
def o_v22(F,t,d,A):
    c=KC['v2.2']; header(F,t,d,'v2.2','New saddle','Vixen and Losmandy clamps in 7075-T6, with its connectors on board','≈ €220'); strip(F,t,d,'v2.2')
    call(F,t,4.2,6.9,A['c12'],'XT60 and two 12 V jacks',W-70,330,c,'r'); call(F,t,4.5,6.9,A['cusb'],'USB-C',90,440,c); call(F,t,7.25,8.8,A['st'],'Stops for the telescope bar',W-60,150,c,'r')
def o_wiring(F,t,d,A):
    header(F,t,d,None,'Wiring','Every wire drawn, with its route, its length and its pins'); strip(F,t,d,'')
    for n,a,l,x,y,s,c in(('pow',2.0,'12 V power',90,250,'l',(255,84,78)),('usb',3.6,'USB',90,330,'l',(200,206,220)),('pcb',4.8,'Main board',W-80,130,'r',(110,170,255)),('home',5.4,'Home sensors',W-80,470,'r',KC['v2.5']),('brk',6.2,'RA brake',W-80,390,'r',(255,206,40))): call(F,t,a,8.3,A[n],l,x,y,c,s)
def o_v23(F,t,d,A):
    c=KC['v2.3']; header(F,t,d,'v2.3','Quieter slews','Free firmware settings. RA motor and damping sheet are options','€0 to €20','settings are free'); strip(F,t,d,'v2.3')
    x0,x1,y0=890,1224,250; n=120; q=1-es((t-1.75)/.25)*1.; q2=es((t-3.95)/.5); amp=q*52+q2*9; X=np.linspace(x0,x1,n*3); ph=t*46; w_=np.sin(X*.55+ph)*.6+np.sin(X*1.31+ph*1.7)*.4; e=np.clip(np.sin(np.pi*(X-x0)/(x1-x0)),0,1)**.6; Aw=es(al(t,.2,99)); poly(F,list(zip(X,y0+w_*e*amp)),(255,120,96) if t<1.95 else c,Aw,2.4)
    if t<2.0: big(F,t,.25,2.0,x1,170,'Slew today','2.0°/s',anchor='r')
    else: big(F,t,3.9,99,x1,170,'Quiet slew','1.25°/s',c,'r'); txt(F,t,4.3,99,x1,310,(('no more whistle (calculated)','m',21,SOFT),),'r')
    call(F,t,4.3,6.9,A['mot'],'New RA motor',90,150,c); call(F,t,4.6,6.9,A['but'],'Damping sheet',90,470,c)
def o_v25(F,t,d,A):
    c=KC['v2.5']; header(F,t,d,'v2.5','Automatic homing','The mount finds home by itself, to about 0.1° (estimate). Needs v2.1 and v2.2','≈ €75'); strip(F,t,d,'v2.5')
    call(F,t,1.1,4.5,A['ca'],'Optical sensor',90,440,c); call(F,t,1.4,4.5,A['fa'],'Flag on the axis',W-80,190,c,'r')
    if t>4.75:
        e=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(min(1,max(0,x))); ra=-72*(1-e((t-5.)/2.)); de=118*(1-e((t-5.2)/2.4)); f=lambda v:('%+.1f°'%v).replace('-','−') if abs(v)>.04 else '0.0°'
        big(F,t,4.9,99,980,250,'RA',f(ra),c if t>7.0 else WHITE); big(F,t,4.9,99,980,350,'DEC',f(de),c if t>7.6 else WHITE); txt(F,t,7.65,99,980,420,(('Home found','h',32,c),))
def o_v26(F,t,d,A):
    c=KC['v2.6']; header(F,t,d,'v2.6','Counterweight','Up to 5 kg on a plate bolted from outside. The payload limit does not change','≈ €150','weight included'); strip(F,t,d,'v2.6')
    x=W-56-330; y=160; a=es(al(t,3.6,99)); panel(F,x-22,y-62,W-34,y+112,a)
    if a>0:
        txt(F,t,3.6,99,x,y-26,(('Torque on RA','d',24,WHITE),)); full=330; v=12.9-6.5*es((t-4.5)/1.0); rect(F,x,y,x+full,y+16,(70,84,112),a*.55); rect(F,x,y,x+full*v/12.9,y+16,c,a); txt(F,t,3.7,99,x,y+62,(('%.1f N·m'%v,'h',40,WHITE),)); txt(F,t,5.6,99,x+178,y+62,(('instead of 12.9','m',20,SOFT),)); txt(F,t,3.9,99,x,y+94,(('9 kg refractor at 48°, calculated','m',20,SOFT),))
def o_v24(F,t,d,A):
    c=KC['v2.4']; header(F,t,d,'v2.4','New alt-az base','Fine polar alignment, by hand or with motors','≈ €640','by hand. Motor kit: about €140 more'); strip(F,t,d,'v2.4')
    LAT=[(4.4,48),(5.6,65),(7.6,20),(9.0,48)]; AZ=[(8.6,0),(9.5,8),(10.7,-8),(11.5,0)]
    call(F,t,2.9,5.3,A['ma'],'Motor kit, bolted on (option)',90,150,c)
    if t<8.7: big(F,t,4.5,8.6,W-70,190,'Latitude, 20° to 65°','%.0f°'%interp(LAT,t),c,'r')
    else: big(F,t,8.7,11.5,W-70,190,'Azimuth, ±8°',('%+.1f°'%interp(AZ,t)).replace('-','−').replace('+0.0','0.0').replace('−0.0','0.0'),c,'r')
    call(F,t,9.3,11.6,A['wa'],'Altitude wheel',W-70,300,c,'r'); call(F,t,9.5,11.6,A['wz'],'Azimuth wheel',W-70,500,c,'r')
    panel(F,W-70-342,160,W-50,240,es(al(t,11.55,99))); txt(F,t,11.55,99,W-70,190,(('About 39 arcmin per wheel turn','d',24,WHITE),),'r'); txt(F,t,11.75,99,W-70,222,(('Motor software still to come','m',21,SOFT),),'r')
C12=json.load(open(S+'out/torque.json')) if os.path.exists(S+'out/torque.json') else None
def o_calc(F,t,d,A):
    header(F,t,d,None,'Calculated before it is cut','Strength, stiffness, torque, clearances, currents, temperatures'); strip(F,t,d,'')
    txt(F,t,.4,99,90,130,(('Stress in the v2.4 cradle','d',24,WHITE),)); 
    for i in range(160): u=i/159; st=np.array([[.03,.10,.42],[.02,.45,.72],[.10,.75,.45],[.95,.82,.10],[.92,.12,.08]])*1.; q=u*4; j=min(3,int(q)); rect(F,90+i*1.6,146,92+i*1.6,154,tuple((st[j]+(st[j+1]-st[j])*(q-j))**.75*255),es(al(t,.5,99)))
    txt(F,t,.6,99,90,180,(('low','m',20,SOFT),)); txt(F,t,.6,99,346,180,(('high','m',20,SOFT),),'r')
    x0,y0,w,h=740,470,440,270; a=es(al(t,.7,99)); txt(F,t,.7,99,x0,y0-h-46,(('Usable RA torque at 12 V (N·m)','d',24,WHITE),)); txt(F,t,.8,99,x0,y0-h-18,(('model, not measured','m',20,SOFT),))
    for i in range(0,5): y=y0-h*i/4.6; rect(F,x0,y,x0+w,y+1,(96,112,146),a*.45); txt(F,t,.8,99,x0-12,y+7,((f'{i*10}','m',20,SOFT),),'r',dy=0)
    for v in(0,1,2,3,4,5): txt(F,t,.8,99,x0+w*v/5,y0+28,((f'{v}','m',20,SOFT),),'c',dy=0)
    txt(F,t,.9,99,x0+w,y0+56,(('slew speed, °/s','m',20,SOFT),),'r',dy=0); 
    if C12: 
        X,Y=C12; n=int(len(X)*eo((t-.8)/1.5,2)); P=[(x0+w*x/5,y0-h*y/46) for x,y in zip(X,Y)][:max(2,n)]; poly(F,P,(255,214,120),a,3.4)
        i=min(range(len(X)),key=lambda i:abs(X[i]-2)); px,py=x0+w*X[i]/5,y0-h*Y[i]/46; b=es(al(t,2.2,99)); poly(F,[],WHITE,b,2,(px,py,6)); txt(F,t,2.2,99,px+14,py-12,(('28.9 N·m at 2°/s','d',22,WHITE),))
def o_docs(F,t,d,A): header(F,t,d,None,'Documented','Drawings, wiring diagrams and assembly guides, in English and French'); strip(F,t,d,'')
def o_finale(F,t,d,A):
    base(F,.55); x=56; txt(F,t,.4,99,x,92,(('v2.0','h',50,WHITE),('  to  ','m',34,SOFT),('v2.6','h',50,WHITE))); txt(F,t,.7,99,x,126,(('Upgrade kits for existing v2.0 mounts','m',24,SOFT),))
    L=[('v2.1','Power flange and fuses','≈ €160'),('v2.2','New saddle','≈ €220'),('v2.3','Quieter slews','€0 to €20'),('v2.4','Alt-az base','≈ €640'),('','with motors','≈ €780'),('v2.5','Automatic homing','≈ €75'),('v2.6','Counterweight','≈ €150')]
    for i,(k,n,p) in enumerate(L):
        a=3.5+.13*i; y=182+i*40; c=KC.get(k,WHITE)
        if k: txt(F,t,a,99,x,y,((k,'h',27,c),))
        txt(F,t,a,99,x+78,y,((n,'d' if k else 'm',25,WHITE if k else SOFT),)); txt(F,t,a,99,x+470,y,((p,'b',25,WHITE if k else SOFT),),'r')
    txt(F,t,4.9,99,x,476,(('Draft: calculated, not built or tested yet.','m',20,(255,214,120)),)); txt(F,t,5.1,99,x,502,(('Rough prices for one set, shipping and tax included.','m',19,SOFT),)); txt(F,t,5.3,99,x,526,(('No quotes yet.','m',19,SOFT),))
    txt(F,t,6.6,99,x,600,(('Coming over the next weeks and months.','b',32,WHITE),)); txt(F,t,7.6,99,x,652,(('Merry Christmas to the HEM','h',38,WHITE),('Y','hi',38,WHITE),(' community!','h',38,WHITE)))
ORDER=['title','byhand','explode','v21','v22','wiring','v23','v24','v25','v26','calc','docs','finale']; XF=7
def load(shot,i,mode,n):
    if mode=='draft': i=min(i//3*3,(n-1)//3*3)
    im=Image.open(S+f'out/{mode}/{shot}/{i:04d}.png').convert('RGB'); 
    if im.size!=(W,H): im=im.resize((W,H),Image.BICUBIC)
    return np.asarray(im).astype('f4')/255
ANC={}; CUTS=dict(v21=123,v25=113,v26=9)  # cuts inside a shot, softened over 6 frames
def frame(job):
    shot,i,n,prev,pn,mode,last,t0,k=job; t=t0+i/FPS*k; d=t0+n/FPS*k; tr=i/FPS
    if shot not in ANC: p=S+f'out/{shot}.an.json'; ANC[shot]=json.load(open(p)) if os.path.exists(p) else None
    F=load(shot,i,mode,n).copy(); c0=CUTS.get(shot,10**6)
    if c0<=i<c0+6: q=es((i-c0+1)/7); F=load(shot,c0-1,mode,n)*(1-q)+F*q
    A=ANC[shot][i] if ANC[shot] else {}
    if prev and i<XF: q=es((i+1)/(XF+1)); F=load(prev,pn-1,mode,pn)*(1-q)+F*q
    globals()['o_'+shot](F,t,d,A)
    if shot=='title': F*=es(t/.6)
    if last and tr>n/FPS-.7: F*=es((n/FPS-tr-.03)/.65)
    return (np.clip(F,0,1)*255+.5).astype('u1').tobytes()
def plan():
    I={s:json.load(open(S+f'out/{s}.json')) for s in ORDER}; st=[];t=0
    for s in ORDER: st.append(t); t+=I[s]['n']/FPS
    return I,st,t
if __name__=='__main__':
    mode,out=sys.argv[1:3]; I,starts,total=plan(); t0=time.time()
    if mode=='stills':   # out = folder ; shot:time ...
        for q in sys.argv[3:]:
            s,t=q.split(':'); m='draft' if os.path.isdir(S+f'out/draft/{s}') else 'final'; n=I[s]['n']; q0,qk=I[s]['t0'],I[s]['k']; b=frame((s,min(n-1,int((float(t)-q0)/qk*FPS)),n,None,0,m,False,q0,qk)); Image.frombytes('RGB',(W,H),b).save(f'{out}/{s}_{float(t):05.2f}.png')
        sys.exit()
    import sfx; pk=sfx.build(starts,ORDER,total); J=[]
    for k,s in enumerate(ORDER):
        n=I[s]['n']; p=ORDER[k-1] if k else None; J+=[(s,i,n,p,I[p]['n'] if p else 0,mode,k==len(ORDER)-1,I[s]['t0'],I[s]['k']) for i in range(n)]
    raw=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-']; vf=['-vf','hqdn3d=1.2:1.0:3:3,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p']; tag=['-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709']; mid=out[:-4]+'.mid.mp4'
    f=subprocess.Popen(raw+vf+['-c:v','libx264','-preset','veryfast','-crf','12' if mode=='final' else '21',*tag,mid],stdin=subprocess.PIPE)
    with Pool(5) as P:
        for b in P.imap(frame,J,chunksize=8): f.stdin.write(b)
    f.stdin.close(); f.wait(); t1=time.time(); MAXB=14.2e6; kb=int(min(2600,(MAXB*8/total)/1000-134)); x=['-c:v','libx264','-preset','slow' if mode=='final' else 'veryfast','-b:v',f'{kb}k','-maxrate',f'{kb*3}k','-bufsize',f'{kb*5}k','-profile:v','high','-pix_fmt','yuv420p',*tag]; pl=['-passlogfile',S+'out/pass']
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',mid,*x,'-pass','1',*pl,'-an','-f','null','/dev/null'],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',mid,'-i',S+'out/audio.wav',*x,'-pass','2',*pl,'-c:a','aac','-b:a','128k','-movflags','+faststart','-shortest',out],check=True)
    print('durée',round(total,1),'s',len(J),'images, assemblage',round(t1-t0),'s, encodage',round(time.time()-t1),'s,',kb,'kb/s,',round(os.path.getsize(out)/1e6,2),'Mo')
