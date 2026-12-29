"""flat scenes of the film: web (phones), build (guide), own (kits).   flat.py SCENE [frame,frame]"""
import sys, json, os, glob, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D='HEMY_WORK/film2/'; R=D+'../repo/'; W='HEMY_REPO/'
EN=os.environ.get('FILM')=='en'; TM=json.load(open(D+'times.json')); FPS=24; X,Y=1280,720
S01=lambda x:max(0.,min(1.,x)); ease=lambda x:(lambda u:u*u*(3-2*u))(S01(x)); mix=lambda a,b,u:a+(b-a)*u
F=lambda s,i=0:ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',s,index=i)   # 0 bold, 2 demi, 5 medium, 7 regular
def back():
    y,x=np.mgrid[0:Y,0:X]; r=np.clip(np.hypot((x-X*.5)/(X*.62),(y-Y*.42)/(Y*.95)),0,1)[...,None]; u=r*r*(3-2*r); a=np.array([122,137,155.]); b=np.array([14,16,21.]); n=np.random.default_rng(1).normal(0,.8,(Y,X,1)); return Image.fromarray(np.uint8(np.clip(a+(b-a)*u+n,0,255))).convert('RGBA')
BG=back()
def card(im,w,rad=16):
    """picture on a white card with round corners and a shadow"""
    im=im.convert('RGBA'); f=w/im.width; im=im.resize((w,round(im.height*f)),Image.LANCZOS); o=Image.new('RGBA',im.size,(255,255,255,255)); o.alpha_composite(im); m=Image.new('L',(im.width*2,im.height*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,m.width-1,m.height-1),rad*2,fill=255); o.putalpha(m.resize(im.size,Image.LANCZOS)); return shadow(o)
def shadow(o,p=30):
    c=Image.new('RGBA',(o.width+2*p,o.height+2*p),(0,0,0,0)); s=Image.new('L',c.size,0); s.paste(o.getchannel('A').point(lambda v:v*150//255),(p,p+8)); c.putalpha(s.filter(ImageFilter.GaussianBlur(12))); c.alpha_composite(o,(p,p)); return c
def put(im,o,cx,cy,a=1.):
    if a<=.003: return
    if a<.997: o=o.copy(); o.putalpha(o.getchannel('A').point(lambda v:int(v*a)))
    x,y=round(cx-o.width/2),round(cy-o.height/2); im.alpha_composite(o,(max(0,x),max(0,y)),(max(0,-x),max(0,-y))) if x<X and y<Y and x+o.width>0 and y+o.height>0 else None
def label(t,s=26,i=2,col=(255,255,255,255)):
    f=F(s,i); b=f.getbbox(t); o=Image.new('RGBA',(b[2]+8,sum(f.getmetrics())+4),(0,0,0,0)); ImageDraw.Draw(o).text((4,2),t,font=f,fill=col); return o
def web():
    P=[shadow(Image.open(f'{W}media/web-page-2026-12/{n}.png').convert('RGBA').resize((287,600),Image.LANCZOS)) for n in ('3-sky-object','1-move','2-objects','5-sky-on-target','8-sky-red')]; big=label('OnStepX',74,0); sub=label('free software by Howard Dutton' if EN else 'logiciel libre de Howard Dutton',28,5,(225,232,240,255)); s2=label('set up for HEMY' if EN else 'réglé pour HEMY',28,5,(225,232,240,255))
    def f(t,T,S):
        im=BG.copy(); u=ease((t-S[1]+.7)/1.1); a=ease((t-.4)/.8)*(1-u); put(im,big,X/2,300-26*u,a); put(im,sub,X/2,372-26*u,ease((t-1.4)/.8)*(1-u)); put(im,s2,X/2,412-26*u,ease((t-2.6)/.8)*(1-u))
        for k,(o,x) in enumerate(zip(P,(640,346,934,52,1228))):
            v=ease((t-S[1]+.5-.18*k)/1.0); put(im,o,x-10*(t-S[1])*(0 if k==0 else 1 if x<640 else -1),364+(1-v)*420,v)
        return im
    return f
def build():
    G=sorted(glob.glob(W+'hemy-v2.1/build/[0-9]*.jpg'))+sorted(glob.glob(W+'polar-base/build/[0-9]*.jpg')); pick=[G[i] for i in np.linspace(0,len(G)-1,17).astype(int)]; C=[card(Image.open(p),560,14) for p in pick]; n=len(C); L=[label(t,30,2) for t in (('Files to send out','Shopping list','A picture for every step') if EN else ('Fichiers à envoyer','Liste des achats','Une image par étape'))]
    def f(t,T,S):
        im=BG.copy(); s=-.6+(n-.55-.35*T)*ease(t/(T-.8))+.35*min(t,T-.25)
        for k,o in enumerate(C):
            d=k-s
            if abs(d)<2.4: z=1-.16*min(abs(d),2); q=o if z>.995 else o.resize((int(o.width*z),int(o.height*z)),Image.BILINEAR); put(im,q,X/2+d*500,318+16*abs(d),S01(1.25-.42*abs(d)))
        for k,o in enumerate(L): put(im,o,(250,640,1030)[k],624,ease((t-S[0]-(1.7,3.5,5.1)[k])/.5))
        return im
    return f
def own():
    P=[card(Image.open(W+f'upgrades/pictures/kit-{k}.png'),216) for k in ('quiet','power','saddle','homing')]; b=D+'base-card.png'; P.append(card(Image.open(b),216)); hh=max(p.height for p in P); L=['Silence','Alimentation','Platine','Home','Polar Base']; M=['plus silencieuse','courant par le pied','prises sur la platine','retour au départ','vise le pôle']
    if EN: L=['Quiet','Power','Saddle','Homing','Polar Base']; M=['less noise','power through the foot','sockets at the saddle','back to home','aims at the pole']
    A=[label(t,27,0) for t in L]; B=[label(t,20,5,(222,230,238,255)) for t in M]; q=label('Already have a HEMY?' if EN else 'Vous avez déjà une HEMY ?',40,0)
    def f(t,T,S):
        im=BG.copy(); put(im,q,X/2,112,ease((t-.3)/.7))
        for k in range(5):
            v=ease((t-S[0]-1.7-(.42*k if k<4 else 2.4))/.7); x=X/2+(k-2)*243; put(im,P[k],x,340+(1-v)*60,v); put(im,A[k],x,508,v); put(im,B[k],x,542,v)
        return im
    return f
if __name__=='__main__':
    k=sys.argv[1]; I=TM[k]; f=globals()[k](); O=D+('en/' if EN else 'fr/')+k; os.makedirs(O,exist_ok=True); n=round(I['T']*FPS)
    for i in ([int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else range(n)): f(i/FPS,I['T'],I['S']).convert('RGB').save(f'{O}/{i:04d}.png',compress_level=1)
    print(k,n)
