from lab2 import *
W='HEMY_REPO/hemy-v2.1/pictures/'
o,a,b=two('mount~a','mount~b'); d=ImageDraw.Draw(o); X=1300
for p,q,n in ((a['sockets'],(120,520),2),((470,322),(420,200),3),((535,392),(600,225),4),((400,640),(180,980),5),(b['button'],(X+800,250),6),(b['wifi'],(X+640,230),7),(a['weight'],(1060,1010),8),(b['xt'],(X+720,1010),9),(b['knob'],(X+1230,560),1),((388,796),(330,1010),10)): bubble(d,p,q,n,1.35)
save(o,W+'overview.jpg',1600,(0,110,2600,1130))
i,p,w=load('mount~exploded'); o=back(*i.size); o.alpha_composite(i); d=ImageDraw.Draw(o)
for q,t,at in (((168,740),(270,930),'Drawer: 12 V, USB-C'),((480,440),(330,300),'Saddle'),((640,510),(720,160),'DEC plate'),((770,440),(960,330),'Power board, fuses'),((1010,560),(1150,440),'DEC motor and reducer'),((950,200),(1180,120),'Top plate, handle'),((1290,500),(1400,330),'Door with its seal'),((560,1000),(330,1130),'Door'),((1080,850),(1240,1040),'RA motor, reducer, brake'),((1310,720),(1560,560),'ERB board, modules'),((1510,900),(1700,700),'Rear plate'),((1660,880),(1740,1130),'Counterweight support'),((1020,1130),(1260,1190),'RA plate'),((900,1300),(640,1370),'Flange, 12 V plug')):
    if t: name(d,q,(at if isinstance(at,tuple) else t),(t if isinstance(t,str) else at),1.05)
save(o,W+'exploded.jpg',1600,(60,60,1960,1450))
o,a,b=two('inside~my','inside~py'); d=ImageDraw.Draw(o)
for q,at,t in ((a['fuse1'],(420,190),'Power board, F1 and F2'),((790,560),(1040,470),'RA motor'),((490,560),(170,860),'DEC reducer'),((540,800),(190,980),'RA reducer'),((700,700),(1000,820),'Belt'),((290,480),(170,250),'12 V and USB-C'),((X+590,480),(X+330,190),'DEC motor'),((X+520,700),(X+230,900),'Brake'),((X+560,590),(X+190,340),'Plugs: 12 V, button, brake'),((X+800,560),(X+1090,250),'Belt'),((X+640,1005),(X+640,1090),'12 V in, XT60'),((440,985),(330,1095),'Plug of the Polar Base')): name(d,q,at,t,1.15)
save(o,W+'inside.jpg',1600,(0,110,2600,1150))
