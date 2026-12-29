"""labels on the pictures: number bubbles or short English names, with a thin line. used by final.py"""
import sys, json; sys.path.insert(0,'HEMY_WORK/scope')
from PIL import Image, ImageDraw, ImageFont
import numpy as np
D='HEMY_WORK/pic/out/'; F=lambda s,b=1: ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',int(s),index=b); INK,BLUE=(32,38,46),(24,104,196)
def back(w,h,a=(249,250,252),b=(214,222,230)):
    y,x=np.mgrid[0:h,0:w]; d=np.hypot((x-w*.5)/(w*.8),(y-h*.5)/(h*.8)); k=np.clip(d,0,1)[...,None]**1.7; return Image.fromarray((np.array(a)*(1-k)+np.array(b)*k).astype('uint8'),'RGB').convert('RGBA')
def load(n): i=Image.open(D+n+'~.png').convert('RGBA'); return i,json.load(open(D+n+'.json'))['points'],i.width
def bubble(d,p,q,n,s=1.,col=BLUE):
    r=27*s; d.line([tuple(p),tuple(q)],fill=col,width=int(3*s)); d.ellipse([p[0]-5*s,p[1]-5*s,p[0]+5*s,p[1]+5*s],fill=col); d.ellipse([q[0]-r,q[1]-r,q[0]+r,q[1]+r],fill=col,outline='white',width=int(4*s)); d.text(tuple(q),str(n),font=F(32*s),fill='white',anchor='mm')
def name(d,p,q,t,s=1.,col=INK):
    f=F(30*s); w=d.textlength(t,font=f); h=46*s; d.line([tuple(p),tuple(q)],fill=col,width=int(3*s)); d.ellipse([p[0]-6*s,p[1]-6*s,p[0]+6*s,p[1]+6*s],fill=col,outline='white',width=int(2*s)); d.rounded_rectangle([q[0]-w/2-16*s,q[1]-h/2,q[0]+w/2+16*s,q[1]+h/2],10*s,fill=col); d.text(tuple(q),t,font=f,fill='white',anchor='mm')
def two(a,b,h=1250):
    (i,p,_),(j,q,_)=load(a),load(b); W=i.width+j.width; o=back(W,h); o.alpha_composite(i,(0,0)); o.alpha_composite(j,(i.width,0)); return o,p,{k:(v[0]+i.width,v[1]) for k,v in q.items()}
def save(im,f,w=1600,crop=None):
    im=im.convert('RGB'); im=im.crop(crop) if crop else im; im.resize((w,round(im.height*w/im.width)),Image.LANCZOS).save(f,quality=88,optimize=True); print(f.split('/')[-1],w,round(im.height*w/im.width))
