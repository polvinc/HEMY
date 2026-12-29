"""FILM=en|fr join.py OUT.mp4   pictures + labels + voice + music -> film: the same pictures for both languages. Missing pictures repeat the last one. STILL=scene:frame,.. writes only these pictures, with labels"""
import sys, json, os, subprocess, glob, math
import numpy as np
from PIL import Image, ImageDraw
from scipy.io import wavfile
from scipy.signal import resample_poly
from flat import label, ease, S01, D, X, Y, FPS
TM=json.load(open(D+'times.json')); LG=os.environ.get('FILM','fr'); EN=LG=='en'; ORDER=list(TM)
V={}
for q in (['v3/take-uk254'] if EN else ['take','v3/take-fr']): V.update({k:dict(v,path=D+q+'/'+v['file']) for k,v in json.load(open(D+q+'/voice.json')).items()})
SAY=sorted(V,key=lambda k:(ORDER.index(k.split('.')[0]) if k.split('.')[0] in ORDER else 99,int(k.split('.')[1]))); SR=48000; mix=lambda a,b,u:a+(b-a)*u
INFO={}
for k in ORDER:
    INFO[k]={}
    for f in sorted(glob.glob(D+f'fr*/{k}-*.json'))+glob.glob(D+f'dry/{k}-*.json'): INFO[k].update({int(a):b for a,b in json.load(open(f)).items()})
CAP={ 'asm':[('Trépied et base polaire',0,1.6,5.0),('La monture, pièce par pièce',1,.3,5.6),('Télescope, caméra, ordinateur',2,.3,4.4)],
 'shoot':[('Les étoiles tournent, la monture suit',0,1.4,4.6)],
 # large line at the bottom left. scene: (text, sentence, shift, length)
 'axes':[('Axe AD : il suit le ciel',0,.2,2.2),('Axe DEC : il choisit la cible',0,2.3,1.8)],
 'drive':[('Le réducteur harmonique divise par 100',1,1.0,6.0),('Frein : il serre quand le courant s\'arrête',2,.3,3.4)],
 'body':[('Boîtier en métal, un joint à chaque ouverture',0,1.4,5.6),('1,5 fois plus rigide que la v2.0 (calcul)',1,.6,4.6)],
 'cable':[('Un seul câble en bas',0,.5,2.5),('12 V et USB dans la platine',1,1.0,5.0),('Retour au départ à l\'allumage',2,.5,3.4)],
 'polar':[('Base polaire motorisée',0,1.2,3.6),('Hauteur',1,.1,2.4),('Direction',1,2.6,3.4)],
 'alt':[('Hauteur : moteur, courroie, roue',0,1.6,4.0),('La roue est l\'écrou de la tige filetée',1,.4,5.0),('Le plateau bascule autour de ses pivots',2,.5,6.6),('Réglage fin',3,.4,5.6)],
 'azi':[('Direction : moteur, courroie, vis',0,.4,5.2),('La vis pousse, toute la partie haute tourne',1,1.6,6.8),('L\'écrou pivote avec la vis',2,.4,4.6)],
 'both':[('Correction d\'après les étoiles',0,.4,3.6),('Des ressorts gardent la visée',0,4.6,2.8),('Sans courant, rien ne bouge',1,.3,4.0)],
 'room':[('Tube de 238 mm, latitude 48° : il passe (calcul)',0,1.4,5.6)]}
# names that follow a part. scene: (text, point, x, y of the text, sentence, shift, length)
TAG={'drive':[('moteur','motor',330,130,0,1.9,6.2),('petite roue, 20 dents','pul',300,590,0,3.2,4.9),('courroie','belt',1010,500,0,4.4,3.7),('grande roue, 70 dents','big',300,330,0,5.6,2.5)],
 'polar':[('vers le pôle céleste','pole',250,120,0,3.0,3.0)],
 'alt':[('moteur','motor',1010,560,0,1.3,3.9),('courroie','belt',1040,300,0,3.6,2.4),('grande roue','wheel',250,250,0,2.7,3.0),('écrou : filetage M6','nut',260,250,1,.8,4.4),('tige filetée : elle ne tourne pas','rod',960,110,1,1.9,3.9),('plateau','plate',930,130,2,1.4,5.6),('pivot','pivot',1080,420,2,2.0,5.0),('pivot de l\'étrier','ypiv',900,610,2,4.4,2.8)],
 'azi':[('moteur','motor',1010,170,0,1.4,4.2),('courroie','belt',690,620,0,3.4,2.4),('roue et vis','wheel',250,560,0,2.2,3.4),('vis','screw',330,560,1,1.4,6.0),('écrou, tenu en bas','nut',960,560,1,2.0,5.8),('roulement à billes','bear',300,170,1,5.2,3.0),('écrou','nut',900,560,2,.5,4.6)],
 'both':[('ressorts','spr',980,480,0,5.2,2.2),('ressorts','spa',980,250,0,5.2,2.2)]}
CAP['hand']=[('À la main : interrupteur sur OFF',0,.5,5.8),('Par le toit du capot : la hauteur',1,.5,3.6),('Par le côté ouest : la direction',1,5.2,3.2),('La réglette montre la latitude',2,.4,5.4)]
TAG['hand']=[('encoche','na',250,330,1,.7,3.2),('couronne','cz',330,530,1,5.4,2.8),('ici, on lit la latitude','edge',250,420,2,1.6,4.6)]
# the same in English: words, not places
ENG={'Trépied et base polaire':'Tripod and polar base','La monture, pièce par pièce':'The mount, piece by piece','Télescope, caméra, ordinateur':'Telescope, camera, computer','Les étoiles tournent, la monture suit':'The stars turn, the mount follows','Axe AD : il suit le ciel':'RA axis: it follows the sky','Axe DEC : il choisit la cible':'DEC axis: it aims at the target',
 'Le réducteur harmonique divise par 100':'The harmonic drive divides by 100','Frein : il serre quand le courant s\'arrête':'Brake: it closes when the power goes off','Boîtier en métal, un joint à chaque ouverture':'Metal body, a seal at every opening','1,5 fois plus rigide que la v2.0 (calcul)':'1.5 times stiffer than v2.0 (calculated)','Un seul câble en bas':'One cable at the bottom','12 V et USB dans la platine':'12 V and USB at the saddle','Retour au départ à l\'allumage':'Back to home at power-up',
 'Base polaire motorisée':'Motorized polar base','Hauteur':'Altitude','Direction':'Azimuth','Hauteur : moteur, courroie, roue':'Altitude: motor, belt, wheel','La roue est l\'écrou de la tige filetée':'The wheel is the nut of the threaded rod','Le plateau bascule autour de ses pivots':'The plate tilts on its pivots','Réglage fin':'Fine setting','Direction : moteur, courroie, vis':'Azimuth: motor, belt, screw','La vis pousse, toute la partie haute tourne':'The screw pushes, the whole upper part turns','L\'écrou pivote avec la vis':'The nut turns with the screw',
 'Correction d\'après les étoiles':'Corrected from the stars','Des ressorts gardent la visée':'Springs hold the aim','Sans courant, rien ne bouge':'Without power, nothing moves','Tube de 238 mm, latitude 48° : il passe (calcul)':'238 mm tube, latitude 48°: it clears (calculated)','À la main : interrupteur sur OFF':'By hand: main switch OFF','Par le toit du capot : la hauteur':'Through the roof of the hood: altitude','Par le côté ouest : la direction':'Through the west side: azimuth','La réglette montre la latitude':'The scale shows the latitude',
 'moteur':'motor','petite roue, 20 dents':'small pulley, 20 teeth','courroie':'belt','grande roue, 70 dents':'large pulley, 70 teeth','vers le pôle céleste':'to the celestial pole','grande roue':'large wheel','écrou : filetage M6':'nut: M6 thread','tige filetée : elle ne tourne pas':'threaded rod: it does not turn','plateau':'plate','pivot':'pivot','pivot de l\'étrier':'pivot of the yoke','roue et vis':'wheel and screw','vis':'screw','écrou, tenu en bas':'nut, held at the bottom','roulement à billes':'ball bearing','écrou':'nut','ressorts':'springs','encoche':'notch','couronne':'crown','ici, on lit la latitude':'read the latitude here',
 'Monture de télescope à construire soi-même':'A telescope mount you build yourself','Tout est calculé et dessiné : le premier exemplaire reste à construire.':'All calculated and drawn: the first one is still to be built.','Voix : Kyutai TTS 1.6B, voix 5790 de CML-TTS (CC BY 4.0)     Musique : « Rynos Theme », Kevin MacLeod, incompetech.com (CC BY 4.0)':'Voice: Kyutai TTS 1.6B, voice p254 of VCTK (CC BY 4.0)     Music: "Rynos Theme", Kevin MacLeod, incompetech.com (CC BY 4.0)','Firmware : OnStepX et Smart Web Server, Howard Dutton (GPL v3)     Images : Blender':'Firmware: OnStepX and Smart Web Server, Howard Dutton (GPL v3)     Pictures: Blender',
 'ce que voit la caméra':'what the camera sees','le ciel dans la caméra':'the sky in the camera','pôle':'pole','pièces posées':'parts in place','photos de 5 min':'5 min pictures','axe AD':'RA axis','hauteur':'altitude','roue':'wheel','direction':'azimuth','latitude':'latitude','poussées du doigt':'pushes of the finger'}
W_=lambda t:ENG[t] if EN else t                       # a word that is missing stops the film: nothing stays in French by accident
CAP={k:[(W_(t),*q) for t,*q in v] for k,v in CAP.items()}; TAG={k:[(W_(t),*q) for t,*q in v] for k,v in TAG.items()}
C={k:[(label(t,28,2),TM[k]['S'][i]+a,l) for t,i,a,l in v] for k,v in CAP.items()}; G={k:[(label(t,21,2),p,x,y,TM[k]['S'][i]+a,l) for t,p,x,y,i,a,l in v] for k,v in TAG.items()}
T1=label('HEMY v2.1',92,0); T2=label(W_('Monture de télescope à construire soi-même'),30,5,(232,236,242,255)); E1=label('HEMY v2.1',80,0); E2=label('github.com/polvinc/HEMY',32,2); E3=label(W_('Tout est calculé et dessiné : le premier exemplaire reste à construire.'),24,5,(232,236,242,255))
CR=[label(W_(t),17,7,(205,212,222,255)) for t in ('Voix : Kyutai TTS 1.6B, voix 5790 de CML-TTS (CC BY 4.0)     Musique : « Rynos Theme », Kevin MacLeod, incompetech.com (CC BY 4.0)','Firmware : OnStepX et Smart Web Server, Howard Dutton (GPL v3)     Images : Blender')]
BLUE,GOLD=(90,190,255),(255,200,70)
def over(im,o,cx,cy,a,left=False):
    if a<=.004: return
    o=o.copy(); o.putalpha(o.getchannel('A').point(lambda v:int(v*a))); sh=Image.new('RGBA',o.size,(0,0,0,0)); sh.putalpha(o.getchannel('A').point(lambda v:int(v*.55))); x=cx if left else round(cx-o.width/2); im.paste(sh,(x+2,cy-o.height//2+2),sh); im.paste(o,(x,cy-o.height//2),o)
def draw(im,f):
    """f draws at twice the size on an empty picture, laid over im"""
    o=Image.new('RGBA',(2*X,2*Y),(0,0,0,0)); f(ImageDraw.Draw(o)); o=o.resize((X,Y),Image.LANCZOS); im.paste(o,(0,0),o)
env=lambda t,a,l,f=.45: S01((t-a)/f)*S01((a+l-t)/f)
def leader(d,p,q,w,a,col=(255,255,255)):
    """thin line from the point p to the edge of a text of width w centred on q"""
    x,y=q; e=(x-w/2-8,y) if p[0]<x-w/2 else (x+w/2+8,y) if p[0]>x+w/2 else (x,y+(18 if p[1]>y else -18)); c=(*col,int(235*a)); s=(0,0,0,int(110*a)); d.line([2*e[0]+3,2*e[1]+3,2*p[0]+3,2*p[1]+3],fill=s,width=4); d.line([2*e[0],2*e[1],2*p[0],2*p[1]],fill=c,width=4); d.ellipse([2*p[0]-9,2*p[1]-9,2*p[0]+9,2*p[1]+9],fill=c)
def dashed(d,p,q,c,w=5,n=14):
    for i in range(n): a,b=i/n,(i+.55)/n; d.line([2*mix(p[0],q[0],a),2*mix(p[1],q[1],a),2*mix(p[0],q[0],b),2*mix(p[1],q[1],b)],fill=c,width=w)
_t={}
def txt(s,n,i=2,c=(255,255,255,255)):
    if (s,n,i,c) not in _t: _t[s,n,i,c]=label(s,n,i,c)
    return _t[s,n,i,c]
num=lambda v,k=1,sg=False:(f'{v:+.{k}f}' if sg else f'{v:.{k}f}').replace('.','.' if EN else ',').replace('-','−')
def panel(im,rows,a,x=64,y=64):
    """figures that live with the picture: rows = (name, value)"""
    if a<=.004: return
    h=40*len(rows)+20; draw(im,lambda d:d.rounded_rectangle([2*x-24,2*y-20,2*(x+330),2*(y+h)-24],24,fill=(8,12,18,int(150*a))))
    for i,(n,v) in enumerate(rows): over(im,txt(W_(n),21,5,(205,215,228,255)),x+6,y+20+40*i,a,True); o=txt(v,26,0); over(im,o,x+312-o.width,y+20+40*i,a,True)
RNG=np.random.default_rng(5); STARS=[(x,y,r) for x,y,r in zip(RNG.uniform(-14,14,170),RNG.uniform(-14,14,170),RNG.uniform(.6,2.1,170))]
def sky(im,err,a):
    """what the camera sees: the pole comes to the cross"""
    if a<=.004: return
    cx,cy,r,z=1070,190,130,13.
    def f(d):
        d.ellipse([2*(cx-r),2*(cy-r),2*(cx+r),2*(cy+r)],fill=(6,9,20,int(225*a)),outline=(200,212,228,int(230*a)),width=5)
        for x,y,q in STARS:
            u,v=(x+err[0])*z,(y-err[1])*z
            if u*u+v*v<(r-6)**2: d.ellipse([2*(cx+u-q),2*(cy+v-q),2*(cx+u+q),2*(cy+v+q)],fill=(235,240,255,int(210*a)))
        c=(255,255,255,int(150*a)); d.line([2*(cx-r+8),2*cy,2*(cx+r-8),2*cy],fill=c,width=2); d.line([2*cx,2*(cy-r+8),2*cx,2*(cy+r-8)],fill=c,width=2); d.ellipse([2*(cx-20),2*(cy-20),2*(cx+20),2*(cy+20)],outline=c,width=3)
        u,v=err[0]*z,-err[1]*z; ok=math.hypot(u,v)<3; k=(*(GOLD if not ok else (110,235,130)),int(255*a)); d.ellipse([2*(cx+u-9),2*(cy+v-9),2*(cx+u+9),2*(cy+v+9)],outline=k,width=6); d.ellipse([2*(cx+u-3),2*(cy+v-3),2*(cx+u+3),2*(cy+v+3)],fill=k)
    draw(im,f); over(im,txt(W_('ce que voit la caméra'),18,5,(225,232,240,255)),cx,cy+r+20,a); over(im,txt(W_('pôle'),18,2,(*GOLD,255)),round(cx+err[0]*z+(30 if err[0]*z<60 else -30)),round(cy-err[1]*z-16),a)
pic=lambda k,i: next((p for p in (*((D+f'en/{k}/{i:04d}.png',) if EN else ()),D+f'fix/{k}/{i:04d}.png',D+f'fr/{k}/{i:04d}.png',D+f'frm/{k}/{i:04d}.png') if os.path.exists(p)),D+'none')
FIELD=[(x,y,m) for x,y,m in zip(RNG.uniform(-1,1,420),RNG.uniform(-1,1,420),RNG.power(2.2,420))]
def field(im,h,a):
    """what the camera gathers: the stars stand still, the faint ones come with the number of pictures"""
    if a<=.004: return
    cx,cy,r=1090,170,118
    def f(d):
        d.ellipse([2*(cx-r),2*(cy-r),2*(cx+r),2*(cy+r)],fill=(5,7,16,int(230*a)),outline=(200,212,228,int(230*a)),width=5)
        for x,y,m in FIELD:
            v=S01((.12+1.0*h-m)*3.2+.25*(m<.4))
            if v>0 and x*x+y*y<.90: q=2.6*(1-m)+.75; u,w=cx+x*r,cy+y*r; d.ellipse([2*(u-q),2*(w-q),2*(u+q),2*(w+q)],fill=(238,242,255,int(235*v*a)))
    draw(im,f); over(im,txt(W_('le ciel dans la caméra'),18,5,(225,232,240,255)),cx,cy+r+20,a)
def titles(im,k,t,T):
    for o,a,l in C.get(k,()): over(im,o,64,Y-64,ease(env(t,a,l)),True)
    J=INFO[k]; I=J.get(round(t*FPS)) or (J[min(J,key=lambda q:abs(q-t*FPS))] if J else {}); P=I.get('pt',{}); S=TM[k]['S']
    for o,p,x,y,a,l in G.get(k,()):
        v=ease(env(t,a,l))
        if v>.004 and p in P: draw(im,lambda d:leader(d,P[p],(x,y),o.width,v)); over(im,o,x,y,v)
    if k=='asm': panel(im,[('pièces posées',str(I['n']))],ease(env(t,2.6,S[2]+1.2)))
    if k=='shoot': a=ease(env(t,1.1,T-1.2)); panel(im,[('photos de 5 min',str(int(28*I['h'])))],a); field(im,I['h'],a)
    if k=='drive': panel(im,[('moteur',num(abs(I['motor']))+(' turns' if EN else ' tours')),('axe AD',num(abs(I['ra']))+'°')],ease(env(t,S[1]+1.0,7.0)))
    if k=='alt':
        a=S[2]+.9; v=ease(env(t,a,S[3]-a-.3)); s0=J[min(J,key=lambda q:abs(q-round((S[2]+1.5)*FPS)))]
        panel(im,[('hauteur',num(I['lat'])+'°')],ease(env(t,S[2]+.2,S[3]-S[2]-.5)))
        if v>.004:
            p,q=P['P0'],P['A']; r0=math.radians(-(s0['lat']-I['lat'])); q0=ROT.get('q') if t>S[2]+1.55 and 'q' in ROT else q
            if t<=S[2]+1.6: ROT['q']=q
            def f(d): dashed(d,p,(p[0]+(q0[0]-p[0])*1.12,p[1]+(q0[1]-p[1])*1.12),(255,255,255,int(200*v))); d.line([2*p[0],2*p[1],2*(p[0]+(q[0]-p[0])*1.12),2*(p[1]+(q[1]-p[1])*1.12)],fill=(*BLUE,int(240*v)),width=7)
            draw(im,f)
        panel(im,[('roue',num(abs(I['wheel']-I['n0']),2)+(' turn' if EN else ' tour')),('hauteur',num(abs(I['lat']-I['l0']),2)+'°')],ease(env(t,S[3]+.3,T-S[3])))
    if k=='azi':
        v=ease(env(t,S[1]+1.7,S[2]-S[1]-2.2)); panel(im,[('direction',num(abs(I['az']))+'°'+((' E' if I['az']>.04 else ' W' if I['az']<-.04 else '') if EN else (' est' if I['az']>.04 else ' ouest' if I['az']<-.04 else '')))],ease(env(t,S[1]+1.2,T-S[1]-1.4)))
        if v>.004: c,n0,n1=P['C'],P['N0'],P['N1']; draw(im,lambda d:(dashed(d,c,n0,(255,255,255,int(200*v))),d.line([2*c[0],2*c[1],2*n1[0],2*n1[1]],fill=(*BLUE,int(240*v)),width=7)))
    if k=='hand':
        n4=(S[1]+.35,3.9); panel(im,[('hauteur',num(I['lat'])+'°'),('poussées du doigt',str(I.get('ka',0)))],ease(env(t,*n4))); panel(im,[('direction',num(abs(I['az']))+'°'+((' W' if EN else ' ouest') if I['az']<-.04 else '')),('poussées du doigt',str(I.get('kz',0)))],ease(env(t,S[1]+5.1,3.5))); panel(im,[('latitude',num(I['lat'])+'°')],ease(env(t,S[2]+.5,T-S[2]-.9)))
    if k=='both': sky(im,I['err'],ease(env(t,S[0]+.3,5.5)))
    if k=='open': a=ease(env(t,1.0,T-1.4,.8)); over(im,T1,330,250,a); over(im,T2,330,322,ease(env(t,2.6,T-3.0,.8)))
    if k=='end':
        s=S[1]; over(im,E1,330,212,ease((t-s-1.6)/.9)); over(im,E2,330,278,ease((t-s-2.2)/.9)); over(im,E3,X/2,Y-116,ease((t-s-2.9)/.9)); [over(im,c,X/2,Y-60+26*i,ease((t-s-3.4)/.9)) for i,c in enumerate(CR)]
ROT={}
def sound():
    N=int(sum(TM[k]['T'] for k in ORDER)*SR); voice=np.zeros(N)
    for k in ORDER:
        for s,n in zip(TM[k]['S'],[x for x in SAY if x.startswith(k+'.')]):
            r,x=wavfile.read(V[n]['path']); x=x.astype(float)/(32768 if x.dtype==np.int16 else 1); x=x if x.ndim==1 else x[:,0]; x=resample_poly(x,SR//np.gcd(SR,r),r//np.gcd(SR,r)); e=np.sqrt(np.mean(x[np.abs(x)>.01]**2)); x=np.tanh(x*10**(-19/20)/e*1.05)/1.05; i=int((TM[k]['at']+s)*SR); m=min(len(x),N-i); voice[i:i+m]+=x[:m]
    r,m=wavfile.read(D+'music.wav'); m=m.astype(float)/32768; assert r==SR; m=m if m.ndim==2 else np.stack([m,m],1)
    while len(m)<N: m=np.concatenate([m,m])
    m=m[:N]/np.sqrt(np.mean(m[:N]**2)); a=np.abs(voice); w=int(.35*SR); c=np.cumsum(np.concatenate([[0],a])); g=(c[np.minimum(np.arange(N)+w,N)]-c[np.maximum(np.arange(N)-w,0)])/(2*w); duck=np.clip(1-g/.012,0,1); duck=np.convolve(duck,np.ones(SR//4)/(SR//4),'same'); mx=m*(10**(-31/20)+(10**(-23/20)-10**(-31/20))*duck)[:,None]+voice[:,None]
    f=np.ones(N); f[:SR]=np.linspace(0,1,SR); f[-3*SR:]=np.linspace(1,0,3*SR); mx*=f[:,None]; print('sound peak',round(float(np.abs(mx).max()),2)); wavfile.write(D+f'mix-{LG}.wav',SR,np.int16(np.clip(mx,-.98,.98)*32767)); return N/SR
if __name__=='__main__' and os.environ.get('STILL'):
    for a in os.environ['STILL'].split():
        k,_,L=a.partition(':')
        for i in [q for q in map(int,L.split(',')) if os.path.exists(pic(k,q))]: im=Image.open(pic(k,i)).convert('RGB'); titles(im,k,i/FPS,TM[k]['T']); im.save(D+f'still-{k}-{i:04d}.png')
def part(a,b,out):
    """scenes a to b-1 without sound. The first pictures of a scene are mixed with the last one of the scene before"""
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{X}x{Y}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-g','48','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    N=lambda k:round((TM[k]['at']+TM[k]['T'])*FPS)-round(TM[k]['at']*FPS); lost=0; FADE=12; raw=None
    end=lambda k:next(Image.open(pic(k,i)).convert('RGB') for i in range(N(k)-1,-1,-1) if os.path.exists(pic(k,i)))
    for k in ORDER[a:b]:
        T=TM[k]['T']; n=N(k); prev=end(ORDER[ORDER.index(k)-1]) if k!=ORDER[0] else None
        for i in range(n):
            f=pic(k,i)
            if os.path.exists(f): raw=Image.open(f).convert('RGB')
            else: lost+=1
            im=Image.blend(prev,raw,ease((i+1)/FADE)) if prev is not None and i<FADE else raw.copy(); titles(im,k,i/FPS,T)
            if k==ORDER[0] and i<18: im=Image.blend(Image.new('RGB',im.size),im,ease(i/18))
            if k==ORDER[-1] and i>n-30: im=Image.blend(Image.new('RGB',im.size),im,ease((n-1-i)/29))
            p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); print('scenes',ORDER[a],'to',ORDER[b-1],'pictures missing',lost,flush=True)
if __name__=='__main__' and os.environ.get('PART'): a,b=map(int,os.environ['PART'].split(',')); part(a,b,D+f'part-{LG}-{a}.mkv')
elif __name__=='__main__' and not os.environ.get('STILL'):
    OUT=sys.argv[1]; n=[TM[k]['T'] for k in ORDER]; c=[sum(n[:i]) for i in range(len(n)+1)]; P=5; cut=sorted({min(range(len(c)),key=lambda i:abs(c[i]-c[-1]*q/P)) for q in range(P+1)}); R_=[subprocess.Popen([sys.executable,os.path.abspath(__file__),'x'],env={**os.environ,'PART':f'{a},{b}'}) for a,b in zip(cut,cut[1:])]
    sound(); assert not any(r.wait() for r in R_); open(D+f'parts-{LG}.txt','w').write(''.join(f"file 'part-{LG}-{a}.mkv'\n" for a in cut[:-1]))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',D+f'parts-{LG}.txt','-i',D+f'mix-{LG}.wav','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',OUT],check=True); print('film',round(c[-1],1),'s',os.path.getsize(OUT)//1000,'kB')
