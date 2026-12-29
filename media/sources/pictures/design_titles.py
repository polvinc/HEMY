"""short titles on the six pictures: title.py OUTFOLDER"""
import sys,os
from PIL import Image,ImageDraw,ImageFont
D='HEMY_WORK/six2/out/'; O=sys.argv[1]; os.makedirs(O,exist_ok=True); F=lambda s,b:ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',s,index=b)
L=(('whole','1-overview','HEMY v2.1','Telescope mount on its motorized polar base'),('exploded','2-mount-exploded','Mount, exploded view','Sealed body, two strain wave drives, brake, electronics'),('section','3-mount-section','Mount, section through both axes','Wires run through the hollow shafts'),('drive','4-mount-x-ray','Mount, x-ray view','Drives, sensors, boards and wiring'),('base_exploded','5-base-exploded','Polar base, exploded view','Azimuth and altitude, two motors, two belts'),('base_section','6-base-section','Polar base, section through the altitude screw','Disc springs take out the play of the thread'))
for k,(n,f,t,u) in enumerate(L):
    if not os.path.exists(D+n+'~.png'): continue      # a picture that was not drawn again
    i=Image.open(D+n+'~.png').convert('RGB'); W=2400; i=i.resize((W,round(i.height*W/i.width)),Image.LANCZOS); d=ImageDraw.Draw(i); y=i.height-150; d.rectangle([70,y,77,y+86],fill=(205,35,45)); d.text((102,y-4),t,font=F(46,1),fill=(240,243,247)); d.text((102,y+54),u,font=F(30,0),fill=(165,176,190)); d.text((W-70,y+54),f'3D model · {k+1}/6',font=F(30,0),fill=(120,132,148),anchor='ra')
    i.save(f'{O}/HEMY-v2.1-{f}.jpg',quality=91,optimize=True); print(f,i.size,os.path.getsize(f'{O}/HEMY-v2.1-{f}.jpg')//1000,'kB')
