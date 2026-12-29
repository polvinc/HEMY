"""inter.py SCENE: the odd pictures of a slow scene, calculated from their two neighbours by the movement of the image (ffmpeg minterpolate)"""
import sys,os,subprocess,shutil
D='HEMY_WORK/film2/'; k=sys.argv[1]; s=D+f'frm/{k}/'; t=D+f'seq-{k}/'; shutil.rmtree(t,ignore_errors=True); os.makedirs(t+'o'); L=sorted(int(f[:4]) for f in os.listdir(s) if f.endswith('.png') and int(f[:4])%2==0); assert L==list(range(0,L[-1]+1,2)),'a picture is missing'
for i,n in enumerate(L): os.symlink(s+f'{n:04d}.png',t+f'{i:04d}.png')
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','12','-i',t+'%04d.png','-vf','minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none',t+'o/%04d.png'],check=True)
o=sorted(os.listdir(t+'o')); import numpy as np; from PIL import Image
g=lambda p:np.asarray(Image.open(p).convert('RGB').resize((320,180)),float); a=[np.abs(g(t+'o/'+o[j])-g(s+f'{L[5]:04d}.png')).mean() for j in range(min(20,len(o)))]; z=int(np.argmin(a))-L[5]; print(k,len(L),'drawn',len(o),'out, shift',z,'difference',round(min(a),2)); c=0
for n in range(1,L[-1],2):
    p=s+f'{n:04d}.png'
    if not os.path.exists(p) and n+z<len(o): shutil.copy(t+'o/'+o[n+z],p); c+=1
print(c,'added')
