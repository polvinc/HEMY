"""teaser.py OUT.mp4   one minute in English, music only, cut from the pictures of the film. STILL=n,n.. writes only these pictures"""
import sys, os, subprocess, json, math
os.environ.pop('X',None); S_=os.environ.pop('STILL',None)
import numpy as np
from PIL import Image
from scipy.io import wavfile
import join as J
from join import *
SEG=[ # scene, first second, last second, seconds on the screen
 ('open',.9,5.9,3.6),('asm',.6,27.5,20.5),('shoot',.3,7.9,6.0),('drive',2.9,8.7,4.6),('alt',14.2,21.6,5.4),('azi',8.9,16.6,5.4),('both',.4,6.6,5.0),('end',3.2,14.9,7.5)]
L=lambda t,n=28,i=2,c=(255,255,255,255): label(t,n,i,c)
W1,W2=L('HEMY v2.1',92,0),L('A telescope mount you build yourself',30,5,(232,236,242,255)); E=[L('HEMY v2.1',80,0),L('github.com/polvinc/HEMY',32,2),L('Designed, drawn and calculated. The first one is still to be built.',24,5,(232,236,242,255))]; CRE=[L(t,17,7,(205,212,222,255)) for t in ('Music: "Rynos Theme", Kevin MacLeod, incompetech.com (CC BY 4.0)     Pictures: Blender','Firmware: OnStepX and Smart Web Server, Howard Dutton (GPL v3)')]
CAPS={'asm':[(L('From nothing'),.6,3.4),(L('A motorized polar base'),4.2,4.2),(L('A sealed metal body, two harmonic drives'),8.8,6.6),(L('Telescope, camera, computer'),15.6,4.2)],'shoot':[(L('The sky turns. HEMY follows.'),.8,4.6)],'drive':[(L('Motor, belt, harmonic drive: 350 turns for one'),.3,4.0)],'alt':[(L('Polar base: a turning nut lifts the mount'),.3,4.8)],'azi':[(L('A long screw turns it toward the pole'),.3,4.8)],'both':[(L('The camera sees the stars, the base corrects'),.3,4.4)]}
def over_(im,k,u,t,T):
    """u: second in the scene of the film, t: second in this cut"""
    I_=INFO[k]; I=I_.get(round(u*FPS)) or I_[min(I_,key=lambda q:abs(q-u*FPS))]
    for o,a,l in CAPS.get(k,()): over(im,o,64,Y-64,ease(env(t,a,l)),True)
    if k=='open': over(im,W1,330,250,ease(env(t,.5,9,.6))); over(im,W2,330,322,ease(env(t,1.1,9,.6)))
    if k=='asm': panel(im,[('parts in place',str(I['n']))],ease(env(t,1.6,15.)))
    if k=='shoot': a=ease(env(t,.8,4.8)); panel(im,[('5 min pictures',str(int(28*I['h'])))],a); J.field(im,I['h'],a)
    if k=='alt': panel(im,[('altitude',f"{I['lat']:.1f}°")],ease(env(t,.4,4.6)))
    if k=='azi': panel(im,[('azimuth',f"{abs(I['az']):.1f}°"+(' E' if I['az']>.04 else ' W' if I['az']<-.04 else ''))],ease(env(t,.4,4.6)))
    if k=='both': J.sky(im,I['err'],ease(env(t,.4,4.3)))
    if k=='end': over(im,E[0],330,212,ease((t-.8)/.8)); over(im,E[1],330,278,ease((t-1.3)/.8)); over(im,E[2],X/2,Y-116,ease((t-1.9)/.8)); [over(im,c,X/2,Y-60+26*i,ease((t-2.3)/.8)) for i,c in enumerate(CRE)]
_txt=J.txt
J.txt=lambda s,*a:_txt({'le ciel dans la caméra':'the sky in the camera','ce que voit la caméra':'what the camera sees','pôle':'pole'}.get(s,s),*a)
def raw(k,i):
    while i>=0:
        p=pic(k,i)
        if os.path.exists(p): return Image.open(p).convert('RGB')
        i-=1
if __name__=='__main__':
    F=[]
    for k,a,b,T in SEG: n=round(T*FPS); F+=[(k,mix(a,b,j/(n-1)),j/FPS,T,j,n) for j in range(n)]
    N=len(F); print('teaser',round(N/FPS,1),'s')
    if S_:
        for i in map(int,S_.split(',')): k,u,t,T,j,n=F[i]; im=raw(k,round(u*FPS)); over_(im,k,u,t,T); im.save(D+f'still-T-{i:04d}.png')
        sys.exit()
    r,m=wavfile.read(D+'music.wav'); m=(m.astype(float)/32768)[:round(N/FPS*r)]; m=m if m.ndim==2 else np.stack([m,m],1); m=m/np.sqrt(np.mean(m**2))*10**(-19/20); f=np.ones(len(m)); f[:r//2]=np.linspace(0,1,r//2); f[-3*r:]=np.linspace(1,0,3*r); m=np.tanh(m*f[:,None]*1.02)/1.02; print('peak',round(np.abs(m).max(),2)); wavfile.write(D+'mix-t.wav',r,np.int16(np.clip(m,-.98,.98)*32767))
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{X}x{Y}','-r',str(FPS),'-i','-','-i',D+'mix-t.wav','-c:v','libx264','-preset','medium','-crf',os.environ.get('CRF','21'),'-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',sys.argv[1]],stdin=subprocess.PIPE); last=None; FADE=10
    for q,(k,u,t,T,j,n) in enumerate(F):
        if j==0: prev=last
        im=raw(k,round(u*FPS)); im=Image.blend(prev,im,ease((j+1)/FADE)) if prev is not None and j<FADE else im; last=im.copy(); over_(im,k,u,t,T)
        if q<14: im=Image.blend(Image.new('RGB',im.size),im,ease(q/14))
        if q>N-26: im=Image.blend(Image.new('RGB',im.size),im,ease((N-1-q)/25))
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait(); print(os.path.getsize(sys.argv[1])//1000,'kB')
