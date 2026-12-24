import sys,json; sys.path.insert(0,'.'); import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.io import wavfile
import comp
I,st,tot=comp.plan(); R,y=wavfile.read('out/audio.wav'); y=y/32768.; m=y.mean(1); n=R//10; r=np.array([np.sqrt((m[i:i+n]**2).mean()) for i in range(0,len(m)-n,n)]); db=20*np.log10(r+1e-6)
print('durée',round(len(y)/R,2),'plan',round(tot,2),'crête',round(20*np.log10(np.abs(y).max()),1),'dB')
for s,a in zip(comp.ORDER,st): k=db[int(a*10):int((a+I[s]['n']/30)*10)]; print(f'{s:8s} {a:6.1f}s  max {k.max():6.1f} dB  médiane {np.median(k):6.1f} dB  silence {100*(k<-60).mean():3.0f}%')
fig,ax=plt.subplots(2,1,figsize=(17,7),sharex=True); t=np.arange(len(m))/R; ax[0].plot(t[::40],m[::40],lw=.4); ax[1].specgram(m,2048,R,noverlap=512,vmin=-140,vmax=-40); ax[1].set_ylim(0,12000)
for s,a in zip(comp.ORDER,st): ax[0].axvline(a,c='r',lw=.6); ax[0].text(a,.92,s,fontsize=8)
plt.tight_layout(); plt.savefig('look/aud.png',dpi=80)
