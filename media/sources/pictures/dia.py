"""diagrams of the pages, as SVG: dia.py"""
import html
W='HEMY_REPO/'
INK,RED,BLUE,GREEN,GREY,LINE='#20262e','#c8202c','#1868c4','#1f8a4c','#5c6773','#c9d2db'
class S:
    def __init__(s,w,h): s.w,s.h,s.o=w,h,[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Helvetica, Arial, sans-serif">',f'<rect width="{w}" height="{h}" rx="16" fill="#f6f8fa"/>']
    def box(s,x,y,w,h,title,lines=(),fill='#ffffff',edge=LINE,ink=INK,size=20,sub=15.5,rx=12):
        s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{edge}" stroke-width="2"/>'); n=len(lines); y0=y+h/2-(n*21)/2+size*.36
        s.text(x+w/2,y0,title,size,ink,'middle',700)
        for i,l in enumerate(lines): s.text(x+w/2,y0+22+i*21,l,sub,ink if fill!='#ffffff' else GREY,'middle')
    def text(s,x,y,t,size=16,ink=INK,a='start',w=400): s.o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{ink}" text-anchor="{a}" font-weight="{w}">{html.escape(t)}</text>')
    def line(s,P,col,w=5,dash=None,arrow=False):
        d='M'+' L'.join(f'{x},{y}' for x,y in P); s.o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
        if arrow:
            (x0,y0),(x1,y1)=P[-2],P[-1]; import math; L=math.hypot(x1-x0,y1-y0); u,v=(x1-x0)/L,(y1-y0)/L; q=w*1.3+4; s.o.append(f'<path d="M{x1+u*q:.1f},{y1+v*q:.1f} L{x1-u*2-v*q*.8:.1f},{y1-v*2+u*q*.8:.1f} L{x1-u*2+v*q*.8:.1f},{y1-v*2-u*q*.8:.1f} Z" fill="{col}"/>')
    def tag(s,x,y,t,col,w=None):
        w=w or len(t)*8.6+18; s.o.append(f'<rect x="{x-w/2}" y="{y-14}" width="{w}" height="28" rx="7" fill="{col}"/>'); s.text(x,y+5.5,t,15,'#fff','middle',700)
    def save(s,f): s.o.append('</svg>'); open(W+f,'w').write('\n'.join(s.o)+'\n')
def one_cable():
    d=S(1200,640)
    d.text(40,50,'One cable to the mount, everything else on the telescope',26,INK,w=700)
    # telescope side
    d.box(330,86,560,150,'',(),'#ffffff',LINE); d.text(350,116,'On the telescope',17,GREY,w=700)
    d.box(352,134,160,82,'Camera',('focuser, heaters',)); d.box(530,134,160,82,'Mini computer',('KStars, N.I.N.A.',)); d.box(708,134,160,82,'Guide camera',())
    d.line([(512,190),(530,190)],BLUE,4); d.line([(690,190),(708,190)],BLUE,4)
    # mount
    d.box(330,290,560,176,'',(),'#2b3038','#2b3038'); d.text(610,322,'HEMY v2.1',22,'#fff','middle',700)
    d.box(352,340,240,46,'Saddle: 12 V sockets',(),'#404751','#404751','#fff',17); d.box(628,340,240,46,'Saddle: USB-C',(),'#404751','#404751','#fff',17)
    d.box(352,404,240,46,'Fuses F1 and F2 inside',(),'#404751','#404751','#fff',17); d.box(628,404,240,46,'Motors, brake, Wi-Fi',(),'#404751','#404751','#fff',17)
    d.line([(472,404),(472,392)],RED,5,arrow=False); d.line([(592,427),(628,427)],RED,5)
    d.line([(432,340),(432,250)],RED,6,arrow=True); d.line([(748,340),(748,250)],BLUE,5,arrow=True)
    # base
    d.box(330,540,560,64,'Polar Base',('two motors and their electronics',)); d.line([(472,466),(472,530)],RED,5,arrow=True); d.line([(748,466),(748,530)],BLUE,5,arrow=True); d.tag(610,500,'one round plug: 12 V and data',GREY,250)
    # battery
    d.box(40,404,150,92,'Battery',('12 V',)); d.line([(190,427),(342,427)],RED,8,arrow=True); d.tag(252,427,'fuse 15 A',RED,96); d.text(252,462,'XT60 plug',15,GREY,'middle')
    # phone
    d.box(1000,290,160,92,'Phone',('web page of HEMY',)); d.line([(1000,336),(900,336)],GREEN,4,'3 10'); d.text(945,320,'Wi-Fi',15,GREEN,'middle',700)
    # legend
    d.line([(1000,500),(1036,500)],RED,6); d.text(1048,506,'12 V',16); d.line([(1000,530),(1036,530)],BLUE,5); d.text(1048,536,'USB, data',16); d.line([(1000,560),(1036,560)],GREEN,4,'3 10'); d.text(1048,566,'Wi-Fi',16)
    d.save('hemy-v2.1/pictures/one-cable.svg')
def base_wiring():
    d=S(1200,620); d.text(40,50,'Electronics of the Polar Base',26,INK,w=700)
    d.box(440,110,330,400,'',(),'#1f5a3c','#1f5a3c'); d.text(605,150,'FYSETC ERB V2.0',21,'#fff','middle',700); d.text(605,174,'in the drawer PL-P18',15.5,'#d6e8dd','middle')
    g=lambda x,y,w,t: d.box(x,y,w,42,t,(),'#2c7350','#2c7350','#fff',15.5,rx=8)
    g(452,200,146,'24V  (12 V here)'); g(452,252,146,'GND'); g(452,304,146,'GPIO 5'); g(452,356,146,'GPIO 4'); g(452,440,146,'USB-C'); g(616,226,142,'SELECTOR'); g(616,330,142,'GEAR')
    # motors
    d.box(950,196,210,102,'Altitude motor',('raises and lowers','the axis')); d.box(950,308,210,102,'Azimuth motor',('turns the mount','left and right')); d.line([(758,247),(950,247)],INK,5); d.line([(758,351),(950,351)],INK,5)
    d.box(800,440,360,70,'Never unplug a motor with the 12 V on',('it kills its driver',),'#fff4e5','#e8b56a',INK,16)
    # mount
    d.box(40,150,250,250,'',()); d.text(165,176,'HEMY v2.1',20,INK,'middle',700); d.text(165,197,'round plug, 4 wires',15.5,GREY,'middle')
    for y,n,t,c in ((221,'1','+12 V, fuse 3 A',RED),(273,'2','ground',INK),(325,'3','data out',BLUE),(377,'4','data in',BLUE)):
        d.text(60,y+6,n,16,GREY,w=700); d.text(84,y+6,t,16,INK); d.line([(290,y),(452,y)] ,c,5)
    d.box(322,203,86,36,'switch',(),'#ffffff',RED,RED,15,rx=8)
    d.box(40,440,250,70,'Other mounts',('12 V with a 3 A fuse, and USB',)); d.line([(290,461),(452,461)],BLUE,5,'2 9'); 
    d.text(40,560,'With HEMY v2.1: its own cable only, no USB.   With another mount: 12 V on 24V and GND, through the switch, and a USB-C cable to the computer.',15.5,GREY)
    d.text(40,586,'The board has no protection against a wrong polarity: measure + and - before the first plug.',15.5,RED,w=700)
    d.save('polar-base/pictures/wiring.svg')
def mount_wiring():
    d=S(1460,830); d.text(40,48,'Wiring of HEMY v2.1',26,INK,w=700); d.text(40,76,'Solder on the bench, then only plugs in the mount.',16,GREY); G,G2='#1f5a3c','#2c7350'
    def zone(x,y,w,h,t): d.box(x,y,w,h,'',(),'#ffffff',LINE); d.text(x+18,y+28,t,16,GREY,w=700)
    def pcb(x,y,w,h,t,u=''): d.box(x,y,w,h,'',(),G,G); d.text(x+w/2,y+32,t,19,'#fff','middle',700); u and d.text(x+w/2,y+53,u,14.5,'#d6e8dd','middle')
    def pin(x,y,w,t): d.box(x,y-19,w,38,t,(),G2,G2,'#fff',15,rx=8)
    zone(40,104,300,228,'Saddle'); pcb(60,144,260,76,'12 V board','XT60 and two 5.5 x 2.1 mm jacks'); pcb(60,236,260,76,'USB-C board','to the computer')
    zone(40,420,300,340,'Foot of the mount'); d.box(60,462,260,72,'XT60 plug',('supply cable with its 15 A fuse',),'#fdecec',RED,INK,18); d.box(100,572,180,44,'Fuse 3 A',(),'#fdecec',RED,INK,17); d.box(60,662,260,78,'Round plug',('Polar Base: 12 V and data',),'#ffffff',INK,INK,18); d.line([(190,534),(190,572)],RED,5); d.line([(190,616),(190,662)],RED,5)
    pcb(440,352,230,268,'Power board','fuses, soft start'); [pin(455,y,200,t) for y,t in ((436,'F1  10 A, saddle'),(486,'F2  3 A, mount'),(536,'INPUT'),(586,'push button'))]
    pcb(800,104,250,560,'FYSETC ERB V2.0','processor and two motor drivers'); [pin(812,y,226,t) for y,t in ((196,'J8  USB'),(246,'ENDSTOP  RA sensor'),(296,'SENSOR  DEC sensor'),(346,'GEAR  RA motor'),(396,'SELECTOR  DEC motor'),(446,'SERVO  brake'),(496,'24V, GND  (12 V here)'),(546,'28, 29  Wi-Fi  -  2, 3  FRAM'),(596,'4, 5  Polar Base'))]
    # 12 V
    d.line([(320,182),(390,182),(390,436),(455,436)],RED,6); d.line([(320,498),(390,498),(390,536),(455,536)],RED,7); d.line([(655,486),(740,486),(740,496),(812,496)],RED,6); d.tag(390,330,'through DEC',GREY,108)
    # data
    d.line([(320,288),(430,288),(430,196),(812,196)],BLUE,5); d.line([(320,701),(740,701),(740,596),(812,596)],BLUE,5); d.tag(610,196,'USB cable, through DEC',GREY,196); d.tag(520,701,'two thin wires, through RA',GREY,216); d.box(700,632,84,34,'2 x 1 k',(),'#ffffff',BLUE,BLUE,14,rx=8)
    # small ones
    d.box(470,640,170,40,'Push button',(),size=16); d.line([(555,640),(555,605)],INK,4)
    for y,yb,t in ((246,166,'RA sensor'),(296,226,'DEC sensor'),(346,296,'RA motor'),(396,366,'DEC motor')): d.box(1290,yb-22,140,44,t,(),size=16); d.line([(1038,y),(1290,yb)],INK,4)
    d.box(1110,430,130,64,'D4184',('switch',),size=16,sub=14.5); d.box(1290,430,140,64,'Brake, RA',('24 V',),size=16,sub=14.5); d.line([(1038,446),(1110,452)],INK,4); d.line([(1240,462),(1290,462)],INK,4)
    d.box(1110,520,130,64,'MT3608',('12 V to 24 V',),size=16,sub=14.5); d.line([(1038,496),(1074,496),(1074,552),(1110,552)],RED,5); d.line([(1175,520),(1175,494)],RED,5)
    d.box(1290,520,140,64,'Wi-Fi module',('web page',),size=16,sub=14.5); d.box(1290,604,140,64,'FRAM',('memory',),size=16,sub=14.5); d.line([(1038,546),(1062,546),(1062,612),(1262,612),(1262,552),(1290,552)],INK,4); d.line([(1262,612),(1262,636),(1290,636)],INK,4)
    d.line([(1040,716),(1076,716)],RED,6); d.text(1088,722,'12 V, 24 V',16); d.line([(1040,746),(1076,746)],BLUE,5); d.text(1088,752,'USB, data',16); d.line([(1200,716),(1236,716)],INK,4); d.text(1248,722,'motors, sensors',16)
    d.text(40,800,'The push button switches the mount off. It does not switch off the sockets of the saddle nor the Polar Base.',16,INK)
    d.save('hemy-v2.1/pictures/wiring.svg')
one_cable(); base_wiring(); mount_wiring()
def brake():
    d=S(1200,560)
    d.text(40,48,'Brake test, seen from above, along the RA axis',26,INK,w=700)
    # mount
    d.o.append(f'<rect x="250" y="250" width="200" height="190" rx="10" fill="#e8edf2" stroke="{INK}" stroke-width="3"/>'); d.o.append(f'<circle cx="350" cy="345" r="62" fill="#fff" stroke="{GREY}" stroke-width="2"/><circle cx="350" cy="345" r="7" fill="{INK}"/>')
    d.text(350,430,'mount, on a bench',15,GREY,'middle'); d.text(350,325,'RA axis',16,INK,'middle',700)
    # saddle and bar, the bar goes to the right
    d.o.append(f'<rect x="262" y="206" width="176" height="44" rx="6" fill="#404751"/>'); d.text(350,234,'saddle',16,'#fff','middle',700)
    d.o.append(f'<rect x="230" y="172" width="700" height="34" rx="4" fill="{BLUE}"/>'); d.text(560,195,'stiff dovetail bar',16,'#fff','middle',700)
    # distance
    d.line([(350,166),(350,104)],GREY,2); d.line([(860,166),(860,104)],GREY,2); d.line([(610,118),(362,118)],GREY,3,arrow=True); d.line([(610,118),(848,118)],GREY,3,arrow=True); d.tag(605,118,'0.30 m',GREY,86)
    # force
    d.o.append(f'<circle cx="860" cy="189" r="8" fill="#fff" stroke="{INK}" stroke-width="3"/>'); d.line([(860,206),(860,268)],INK,4); d.o.append(f'<rect x="832" y="268" width="56" height="92" rx="9" fill="#fff" stroke="{INK}" stroke-width="3"/>'); d.text(860,308,'8.9',18,RED,'middle',700); d.text(860,328,'kg',15,RED,'middle',700)
    d.text(902,318,'luggage scale',16,INK); d.line([(860,360),(860,440)],RED,7,arrow=True); d.tag(860,476,'pull slowly: 87 N',RED,170); d.text(860,512,'then the other way',16,INK,'middle')
    # turning
    d.o.append(f'<path d="M 452 384 A 112 112 0 0 1 392 449" fill="none" stroke="{GREEN}" stroke-width="0"/>')
    d.box(940,196,230,86,'RA must not slip',('power off, no telescope,','no counterweight'),'#ffffff',GREEN,GREEN,18,14.5)
    d.save('hemy-v2.1/pictures/brake-test.svg')
