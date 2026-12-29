"""blend.py: where two runs of a scene join with another light, the old light goes over to the new one in 20 pictures. ov/ = the same pictures with the light of the run before"""
import os,glob,shutil
from PIL import Image
D='HEMY_WORK/film2/'; ease=lambda x:x*x*(3-2*x); n=0
for k in sorted(os.listdir(D+'ov')):
    if not os.path.isdir(D+'ov/'+k): continue
    L=sorted(glob.glob(D+f'ov/{k}/*.png')); os.makedirs(D+'fix/'+k,exist_ok=True)
    for j,p in enumerate(L):
        f=os.path.basename(p); q=next(x for x in(D+f'fr/{k}/{f}',D+f'frm/{k}/{f}') if os.path.exists(x)); Image.blend(Image.open(p).convert('RGB'),Image.open(q).convert('RGB'),ease((j+1)/(len(L)+1))).save(D+f'fix/{k}/{f}',compress_level=1); n+=1
print(n,'blended')
