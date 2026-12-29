"""dissolve.py   scene drive: the parts that become glass change at once when the see-through material comes in. Ten pictures drawn twice, solid (SOLID=1) and see-through, are mixed"""
import os,sys
from PIL import Image
D='HEMY_WORK/film2/'; os.makedirs(D+'fix/drive',exist_ok=True)
for i in [*range(60,70),*range(245,255)]:
    w=(i-59)/11 if i<100 else (255-i)/11; w=w*w*(3-2*w); f=f'{i:04d}.png'
    Image.blend(Image.open(D+'solid/drive/'+f).convert('RGB'),Image.open(D+'fr/drive/'+f).convert('RGB'),w).save(D+'fix/drive/'+f)
print('20 pictures mixed')
