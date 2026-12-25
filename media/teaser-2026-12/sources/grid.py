import sys,glob
from PIL import Image
o,c,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=sys.argv[4:]; h=w*720//1280
G=Image.new('RGB',(c*w+(c-1)*6,((len(fs)+c-1)//c)*(h+6)-6),(60,60,60))
for i,f in enumerate(fs): G.paste(Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS),((i%c)*(w+6),(i//c)*(h+6)))
G.save(o,quality=90)
