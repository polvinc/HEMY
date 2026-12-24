"""Sound effects only, all synthesised. sfx.py -> out/audio.wav, from the events of each shot"""
import numpy as np,json,sys
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
from scipy.io import wavfile
S='/Users/paulvincent/PyProg/HEMY/wip-video/sources/'; R=48000; rng=np.random.default_rng(5)
def T(d): return np.arange(int(d*R))/R
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,min(hi,R/2.1)],'band',fs=R,output='sos'),x)
def lpf(x,f,o=2): return sosfilt(butter(o,f,'low',fs=R,output='sos'),x)
def hpf(x,f,o=2): return sosfilt(butter(o,f,'high',fs=R,output='sos'),x)
def N(n): return rng.standard_normal(n)
def env(t,a,d): return np.minimum(t/a,1)*np.exp(-np.maximum(t-a,0)/d)
def modal(fs,ds,gs,d,tr=.0015):
    t=T(d); y=sum(g*np.sin(2*np.pi*f*t+rng.uniform(0,6))*np.exp(-t/q) for f,q,g in zip(fs,ds,gs)); k=int(tr*R); y[:k]*=np.linspace(0,1,k); return y
def sweepnoise(d,f0,f1,shape,q=.9):
    """band noise with a moving centre, by blocks"""
    n=int(d*R); x=N(n); out=np.zeros(n); H=2048; w=np.hanning(H); X=np.pad(x,(H,H)); O=np.zeros(n+2*H); fr=np.fft.rfftfreq(H,1/R)
    for i in range(0,n+H,H//4):
        u=min(1,i/n); f=f0*(f1/f0)**u; g=np.exp(-(np.log(np.maximum(fr,1)/f)/q)**2); O[i:i+H]+=np.fft.irfft(np.fft.rfft(X[i:i+H]*w)*g)*w
    y=O[H:H+n]; return y/np.abs(y).max()*shape(np.linspace(0,1,n))
def norm(x,p=1.): return x/np.abs(x).max()*p
def whoosh(): return norm(sweepnoise(.75,350,2600,lambda u:np.sin(np.pi*u**1.5)**2)+.5*sweepnoise(.75,140,420,lambda u:np.sin(np.pi*u**1.4)**2),.6)
def whoosh2(): return norm(sweepnoise(.65,2200,300,lambda u:np.sin(np.pi*u**.7)**2),.5)
def screw():
    """short ratchet: three small metal ticks and a stop"""
    y=np.zeros(int(.16*R)); f=rng.uniform(.94,1.07)
    for i,(a,g) in enumerate(((0,.5),(.022,.6),(.044,.7),(.07,1.))):
        m=modal([3150*f,5240*f,7900*f,1480*f],[.006,.004,.003,.010+.012*(i==3)],[.7,.6,.35,.5*(i==3)],.08)*g; k=int(a*R); y[k:k+len(m)]+=m
    return norm(y,.6)
def ratchet():
    y=np.zeros(int(.62*R)); t0=0; 
    for i in range(15): m=modal([2400+30*i,4700,6900],[.005,.004,.003],[.8,.6,.3],.04)*(.5+.5*rng.random()); k=int(t0*R); y[k:k+len(m)]+=m; t0+=.034+.002*rng.random()
    return norm(y,.5)
def click(): return norm(modal([1850,3900,6100],[.007,.004,.003],[.8,.7,.4],.06)+np.pad(modal([950,2500],[.012,.006],[.7,.4],.05),(int(.012*R),0))[:int(.06*R)],.6)
def clunk(): t=T(.4); return norm(np.sin(2*np.pi*(88+60*np.exp(-t/.02))*t)*np.exp(-t/.07)+modal([310,742,1290,2210],[.05,.035,.022,.014],[.55,.4,.3,.2],.4)+.35*lpf(N(len(t)),1800)*np.exp(-t/.012),.95)
def heavy(): t=T(.8); return norm(np.sin(2*np.pi*(52+45*np.exp(-t/.03))*t)*np.exp(-t/.16)*1.3+modal([196,431,865,1433],[.16,.10,.06,.03],[.45,.35,.2,.15],.8)+.3*lpf(N(len(t)),900)*np.exp(-t/.02),1.)
def plug(): 
    y=np.zeros(int(.22*R)); a=bp(N(int(.07*R)),1500,5000)*np.linspace(.1,.6,int(.07*R)); y[:len(a)]+=a*.35; m=modal([1250,2650,4300,520],[.016,.010,.006,.03],[.8,.6,.4,.6],.15); y[int(.07*R):int(.07*R)+len(m)]+=m; return norm(y,.75)
def slide(): n=int(.45*R); return norm(bp(N(n),700,3800)*np.sin(np.pi*np.linspace(0,1,n))**1.4*(1+.35*np.sin(2*np.pi*47*np.arange(n)/R)),.35)
def zipt():
    y=np.zeros(int(.3*R)); t0=0; i=0
    while t0<.24: m=modal([3300+i*28,5900],[.0025,.002],[.8,.5],.015); k=int(t0*R); y[k:k+len(m)]+=m*(.5+.02*i); t0+=.0105-.00012*i; i+=1
    return norm(y,.5)
def wirep(): n=int(1.15*R); u=np.linspace(0,1,n); return norm(bp(N(n),1800,7000)*np.sin(np.pi*u)**.8*(.55+.45*np.sin(2*np.pi*(9+6*u)*u*1.15))+.0,.22)
def relay(): return norm(np.r_[modal([1150,2900,5200,390],[.010,.006,.004,.02],[.8,.7,.4,.6],.045),modal([900,2300,4600],[.012,.006,.004],[.6,.5,.3],.12)],.8)
def thud(): t=T(.3); return norm(lpf(N(len(t)),420)*np.exp(-t/.035)+.8*np.sin(2*np.pi*95*t)*np.exp(-t/.05),.7)
def tick(): return norm(modal([2100,4100],[.010,.005],[.7,.3],.05),.35)
def paper(): n=int(.17*R); u=np.linspace(0,1,n); return norm(hpf(N(n),2200)*np.sin(np.pi*u**.6)**2*(.6+.4*np.abs(lpf(N(n),90)*9).clip(0,1)),.32)
def beep(f=1318): t=T(.42); return norm((np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t))*env(t,.004,.09),.34)
def beep2(): t=T(.65); a=(np.sin(2*np.pi*1318*t))*env(t,.004,.06); b=np.zeros_like(t); k=int(.09*R); b[k:]=(np.sin(2*np.pi*1976*t)+.2*np.sin(4*np.pi*1976*t))[:len(t)-k]*env(t,.004,.14)[:len(t)-k]; return norm(a+b,.38)
def boom(): t=T(2.2); return norm(np.sin(2*np.pi*(41+26*np.exp(-t/.09))*t)*np.exp(-t/.55)+.18*lpf(N(len(t)),260)*np.exp(-t/.4),.9)
def drone(d=4.6): n=int(d*R); u=np.linspace(0,1,n); return norm(lpf(N(n),190,3)*np.sin(np.pi*u)**.7,.30)
def scan(): n=int(.9*R); u=np.linspace(0,1,n); t=u*.9; return norm(np.sin(2*np.pi*np.cumsum(420+1500*u**2)/R)*np.sin(np.pi*u)**2*.35+sweepnoise(.9,900,5200,lambda v:np.sin(np.pi*v)**2)[:n]*.6,.34)
def rattle():
    y=np.zeros(int(.9*R))
    for i in range(26): m=modal([rng.uniform(2200,5200),rng.uniform(5200,8800)],[.007,.004],[.7,.5],.05)*rng.uniform(.2,.8); k=int(rng.uniform(0,.82)*R); y[k:k+len(m)]+=m
    return norm(y,.4)
def creak(): n=int(1.3*R); t=np.arange(n)/R; ph=np.cumsum(38+26*np.sin(np.pi*t/1.3))/R; s=(ph%1<.09).astype(float); return norm(bp(s,240,1500)*np.sin(np.pi*t/1.3)**1.2,.30)
def step_motor(d,f0=300,rough=.0,peak=1.,accel=.35):
    """stepper + belt: tone that follows the speed, trapezoid in speed"""
    n=int(d*R); u=np.linspace(0,1,n); a=accel; v=np.clip(np.minimum(u/a,(1-u)/a),0,1); v=v*v*(3-2*v); f=f0*(.15+.85*v)*peak; ph=2*np.pi*np.cumsum(f)/R
    y=sum(g*np.sin(k*ph+k) for k,g in((1,1.),(2,.45),(3,.28),(4,.12),(6,.08)))+.25*np.sin(.5*ph); y+=rough*(np.sin(7*ph)+.7*np.sin(11.3*ph)+.5*np.sin(13*ph)); y=lpf(y,2600)
    y+=.16*bp(N(n),500,3000)*v; return norm(y*v**.6*(1+.06*np.sin(2*np.pi*11*u*d)),.30)
def whine(d=1.95): 
    n=int(d*R); t=np.arange(n)/R; f=np.minimum(1,t/.25); ph=2*np.pi*np.cumsum(880*f)/R; y=np.sin(ph)+.8*np.sin(3*ph+1)+.6*np.sin(5.02*ph)+.35*np.sin(2*ph)+.3*np.sin(.5*ph); y+=.3*bp(N(n),900,5000); y=y*np.minimum(1,t/.12)*np.clip((d-t)/.18,0,1)*(1+.2*np.sin(2*np.pi*31*t)); return norm(y,.42)
def hum(d=2.9): 
    n=int(d*R); t=np.arange(n)/R; f=np.minimum(1,t/.5); ph=2*np.pi*np.cumsum(150*f)/R; y=np.sin(ph)+.3*np.sin(2*ph)+.05*np.sin(3*ph); y=lpf(y,420)+.05*lpf(N(n),700); return norm(y*np.minimum(1,t/.35)*np.clip((d-t)/.6,0,1),.16)
def wind(d=13.): n=int(d*R); u=np.linspace(0,1,n); g=lpf(N(n),.35,1); g=.55+.45*g/np.abs(g).max(); return norm(bp(N(n),160,720,1)*g*np.minimum(1,u*8)*np.clip((1-u)*7,0,1),.20)
def bells():
    """sleigh bells: shaken, no melody"""
    y=np.zeros(int(2.*R))
    for j,(a,g) in enumerate(((0,1.),(.19,.45),(.38,.85),(.57,.4),(.76,.65),(.95,.3),(1.14,.45))):
        for i in range(9): f=rng.uniform(4300,8600); m=modal([f,f*1.51,f*2.03],[.07,.045,.03],[.7,.4,.2],.4)*rng.uniform(.4,1)*g; k=int((a+rng.uniform(0,.028))*R); y[k:k+len(m)]+=m
    return norm(y,.30)
FX=dict(whoosh=whoosh,whoosh2=whoosh2,screw=screw,ratchet=ratchet,click=click,clunk=clunk,heavy=heavy,plug=plug,slide=slide,zip=zipt,wire=wirep,relay=relay,thud=thud,tick=tick,paper=paper,beep=beep,beep2=beep2,boom=boom,drone=drone,scan=scan,rattle=rattle,creak=creak,whine=whine,hum=hum,wind=wind,bells=bells)
def make(k,arg):
    if k=='motor': return step_motor(arg or 2.5,250,.05)
    if k=='motor2': return step_motor(arg or 2.5,330,.08)
    return FX[k](arg) if arg else FX[k]()
def room():
    t=T(.9); L=N(len(t))*np.exp(-t/.16); Rr=N(len(t))*np.exp(-t/.16); L,Rr=lpf(hpf(L,250),5200),lpf(hpf(Rr,250),5200); return L/np.sqrt((L**2).sum()),Rr/np.sqrt((Rr**2).sum())
def build(starts,shots,total):
    out=np.zeros((int((total+.5)*R),2)); wet=np.zeros(len(out)); 
    for s,t0 in zip(shots,starts):
        for e in json.load(open(S+f'out/{s}.json'))['ev']:
            y=make(e[1],e[3] if len(e)>3 else None)*e[2]; k=int((t0+e[0])*R); 
            if k<0: y=y[-k:]; k=0
            y=y[:len(out)-k]; p=rng.uniform(-.28,.28) if e[1] in('screw','click','tick','paper','plug','zip') else 0
            out[k:k+len(y),0]+=y*np.cos((p+1)*np.pi/4)*1.2; out[k:k+len(y),1]+=y*np.sin((p+1)*np.pi/4)*1.2; wet[k:k+len(y)]+=y*(.5 if e[1] in('boom','heavy','drone','wind') else 1)
    L,Rr=room(); out[:,0]+=.16*fftconvolve(wet,L)[:len(out)]; out[:,1]+=.16*fftconvolve(wet,Rr)[:len(out)]
    nn=len(out); bed=np.stack([lpf(N(nn),420,2)+.25*bp(N(nn),700,2400) for _ in(0,1)],1); bed*=.0050/np.sqrt((bed**2).mean()); u=np.arange(nn)/R; out+=bed*(1+.25*np.sin(2*np.pi*.07*u))[:,None]*np.clip(u/1.5,0,1)[:,None]  # soft room tone, so that pauses are not digital silence
    out=hpf(out.T,28).T; out=np.tanh(out*1.15)/1.05; pk=np.abs(out).max(); out*=.89/pk; f=int(.6*R); out=out[:int(total*R)]; out[-f:]*=np.linspace(1,0,f)[:,None]; wavfile.write(S+'out/audio.wav',R,(out*32767).astype('i2')); return pk
if __name__=='__main__':
    for k in list(FX)+['motor','motor2']: y=make(k,None); assert np.isfinite(y).all() and np.abs(y).max()<=1.001,k
    print('sons',len(FX)+2,'ok')
