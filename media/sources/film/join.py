"""join.py OUT.mp4 [STEP]   pictures + captions + voice + music -> film. Missing pictures repeat the last one (trial with STEP)"""
import sys, json, os, subprocess, wave
import numpy as np
from PIL import Image
from scipy.io import wavfile
from scipy.signal import resample_poly
from flat import label, ease, S01, D, X, Y, FPS
TM=json.load(open(D+'times.json')); V=json.load(open(D+'take/voice.json')); ORDER=list(TM); OUT=sys.argv[1]; SR=48000
CAP={ # scene: (text, start: sentence index + shift, length)
 'axes':[('Axe AD : il suit le ciel',0,.2,2.2),('Axe DEC : il choisit la cible',0,2.3,1.8)],
 'drive':[('Moteur, courroie, réducteur harmonique',0,1.0,6.0),('Frein : il serre quand le courant s\'arrête',1,.3,3.4)],
 'body':[('Boîtier en métal, un joint à chaque ouverture',0,1.4,5.6),('1,5 fois plus rigide que la v2.0 (calcul)',1,.6,4.6)],
 'cable':[('Un seul câble en bas',0,.5,2.5),('12 V et USB dans la platine',1,1.0,5.0),('Retour au départ à l\'allumage',2,.5,3.4)],
 'polar':[('Base polaire motorisée',0,1.6,3.4),('Hauteur',1,.2,2.2),('Gauche et droite',1,2.9,3.0),('Correction d\'après les étoiles',2,.4,3.4),('Des ressorts suppriment le jeu',2,4.1,3.2),('Tube de 238 mm, latitude 48° : il passe (calcul)',3,1.4,5.2)]}
C={k:[(label(t,28,2),TM[k]['S'][i]+a,l) for t,i,a,l in v] for k,v in CAP.items()}
T1=label('HEMY v2.1',92,0); T2=label('Monture de télescope à construire soi-même',30,5,(232,236,242,255)); E1=label('HEMY v2.1',80,0); E2=label('github.com/polvinc/HEMY',32,2); E3=label('Tout est calculé et dessiné : le premier exemplaire reste à construire.',24,5,(232,236,242,255))
CR=[label(t,17,7,(205,212,222,255)) for t in ('Voix : Kyutai TTS 1.6B, voix 5790 de CML-TTS (CC BY 4.0)     Musique : « Rynos Theme », Kevin MacLeod, incompetech.com (CC BY 4.0)','Firmware : OnStepX et Smart Web Server, Howard Dutton (GPL v3)     Images : Blender')]
def over(im,o,cx,cy,a,left=False):
    if a<=.004: return
    o=o.copy(); o.putalpha(o.getchannel('A').point(lambda v:int(v*a))); sh=Image.new('RGBA',o.size,(0,0,0,0)); sh.putalpha(o.getchannel('A').point(lambda v:int(v*.55))); x=cx if left else round(cx-o.width/2); im.paste(sh,(x+2,cy-o.height//2+2),sh); im.paste(o,(x,cy-o.height//2),o)
env=lambda t,a,l,f=.45: S01((t-a)/f)*S01((a+l-t)/f)
def titles(im,k,t,T):
    for o,a,l in C.get(k,()): over(im,o,64,Y-64,ease(env(t,a,l)),True)
    if k=='open': a=ease(env(t,1.0,T-1.4,.8)); over(im,T1,330,250,a); over(im,T2,330,322,ease(env(t,2.6,T-3.0,.8)))
    if k=='end':
        s=TM['end']['S'][1]; over(im,E1,330,212,ease((t-s-1.6)/.9)); over(im,E2,330,278,ease((t-s-2.2)/.9)); over(im,E3,X/2,Y-116,ease((t-s-2.9)/.9)); [over(im,c,X/2,Y-60+26*i,ease((t-s-3.4)/.9)) for i,c in enumerate(CR)]
def sound():
    N=int(sum(TM[k]['T'] for k in ORDER)*SR); voice=np.zeros(N)
    for k in ORDER:
        for s,n in zip(TM[k]['S'],sorted(x for x in V if x.startswith(k+'.'))):
            r,x=wavfile.read(D+'take/'+V[n]['file']); x=x.astype(float)/(32768 if x.dtype==np.int16 else 1); x=x if x.ndim==1 else x[:,0]; x=resample_poly(x,SR//np.gcd(SR,r),r//np.gcd(SR,r)); e=np.sqrt(np.mean(x[np.abs(x)>.01]**2)); x=np.tanh(x*10**(-19/20)/e*1.05)/1.05; i=int((TM[k]['at']+s)*SR); m=min(len(x),N-i); voice[i:i+m]+=x[:m]
    r,m=wavfile.read(D+'music.wav'); m=m.astype(float)/32768; assert r==SR; m=m if m.ndim==2 else np.stack([m,m],1)
    while len(m)<N: m=np.concatenate([m,m])
    m=m[:N]/np.sqrt(np.mean(m[:N]**2)); a=np.abs(voice); w=int(.35*SR); c=np.cumsum(np.concatenate([[0],a])); g=(c[np.minimum(np.arange(N)+w,N)]-c[np.maximum(np.arange(N)-w,0)])/(2*w); duck=np.clip(1-g/.012,0,1); duck=np.convolve(duck,np.ones(SR//4)/(SR//4),'same'); mix=m*(10**(-31/20)+(10**(-23/20)-10**(-31/20))*duck)[:,None]+voice[:,None]
    f=np.ones(N); f[:SR]=np.linspace(0,1,SR); f[-3*SR:]=np.linspace(1,0,3*SR); mix*=f[:,None]; print('sound peak',round(float(np.abs(mix).max()),2)); wavfile.write(D+'mix.wav',SR,np.int16(np.clip(mix,-.98,.98)*32767)); return N/SR
total=sound(); p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{X}x{Y}','-r',str(FPS),'-i','-','-i',D+'mix.wav','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',OUT],stdin=subprocess.PIPE)
last=None; done=0; lost=0; FADE=12
for k in ORDER:
    T=TM[k]['T']; n=round((TM[k]['at']+T)*FPS)-done; prev=last
    for i in range(n):
        f=D+f'fr/{k}/{i:04d}.png'
        if os.path.exists(f): raw=Image.open(f).convert('RGB')
        else: lost+=1
        im=Image.blend(prev,raw,ease((i+1)/FADE)) if prev is not None and i<FADE else raw.copy(); bare=im
        im=im.copy(); titles(im,k,i/FPS,T)
        if k==ORDER[0] and i<18: im=Image.blend(Image.new('RGB',im.size),im,ease(i/18))
        if k==ORDER[-1] and i>n-30: im=Image.blend(Image.new('RGB',im.size),im,ease((n-1-i)/29))
        p.stdin.write(im.tobytes())
    last=bare; done+=n
p.stdin.close(); p.wait(); print('film',round(done/FPS,1),'s, pictures missing',lost,os.path.getsize(OUT)//1000,'kB')
