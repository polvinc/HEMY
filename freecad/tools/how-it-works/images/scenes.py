"""The scenes of the document "HEMY - How it works" (../how_it_works.py): one entry of S = one picture. No FreeCAD here.
Axes of the mount: RA along Z, DEC along X at Z = 70, saddle on the -X side. pose() tilts them for a latitude, north along +Y."""
import math, re
import engine, monture as m
RGB=lambda c:tuple(int(c[i:i+2],16)/255 for i in(1,3,5))
FIXED,AZIMUTH,LATITUDE,RA,DEC,STILL=map(RGB,('#8A919C','#2E9E6B','#2F6FD0','#F08A24','#9B4FC9','#D5D9DF'))      # one colour for each block that moves
PALE_BLUE,PALE_GREY,YELLOW,LIGHT=map(RGB,('#8FB4EE','#C3C9D2','#F2C230','#E9ECF0'))
S={}; X,Y,Z=(1,0,0),(0,1,0),(0,0,1); mX,mY,mZ=(-1,0,0),(0,-1,0),(0,0,-1)
SCREWS=r'S0[1-9] |S1[0-9] |S2[0-9] |[Ss]crew |Nut M|[Tt]hin nut|[Ss]quare nut|[Ww]asher|[Dd]owel pin|H1[1235] |H2[0123] |H0[5-8] |K05|terminals|rollers|lever|[Tt]hreaded insert'
CABLES=r'(?<!the )[Cc]able(?! t(?:ube|ie))|[Ww]ires'
# ---------------------------------------------------------------- the mount v2.0: three blocks, two movements
V20=[(k,move) for _,subs,_,move in m.V20 for k in subs]          # (sub-assembly, what it turns with): 'ground', 'RA' or 'DEC'
def tilt(lat=48): return m.mul(m.autour((0,0,0),X,lat-90),m.autour((0,0,0),Z,90))
def pose(lat=48,ra=0,dec=0,F=None):
    """what a part turns with -> matrix"""
    F=F or tilt(lat); A=m.mul(F,m.autour((0,0,0),Z,ra)); return dict(ground=F,RA=A,DEC=m.mul(A,m.autour((0,0,70),X,dec)))
SEAT=-78.5      # bottom of the groove of the saddle A09: the bar of the telescope sits there
def telescope(D):
    """a telescope drawn simply, only to show where it goes: it is not in the model. In the axes of the mount: along Z, on the saddle side"""
    x=SEAT-15; c=x-14-52; T=dict(sub='telescope',M=D)
    return [dict(T,label='dovetail bar',cut=((SEAT,-22,-60,x,22,200),7)),dict(T,label='ring foot 1',cube=(x-14,-20,-20,x,20,0)),dict(T,label='ring foot 2',cube=(x-14,-20,140,x,20,160)),dict(T,label='tube',cylinder=((c,0,-150),Z,48,370)),dict(T,label='dew shield',cylinder=((c,0,215),Z,58,105)),
            dict(T,label='ring 1',cylinder=((c,0,-22),Z,53,24)),dict(T,label='ring 2',cylinder=((c,0,138),Z,53,24)),dict(T,label='focuser',cylinder=((c,0,-215),Z,30,70)),dict(T,label='eyepiece',cylinder=((c,0,-250),Z,18,40))]
LEVEL=dict(ground=0,RA=1,DEC=2); MOVE={**dict(V20),'brake':'RA','telescope':'DEC'}; COLOUR=(FIXED,RA,DEC)
def block(i): return COLOUR[LEVEL[MOVE[i['sub']]]]
def turning(n): return lambda i:COLOUR[n] if LEVEL[MOVE[i['sub']]]>=n else STILL      # only what turns is in colour
def mount(name,view,lat=48,ra=0,dec=0,colour=None,tel=True,**k):
    P=pose(lat,ra,dec); S[name]={**dict(subs=[(q,P[t]) for q,t in V20],without=SCREWS+'|'+CABLES,view=view,colour=colour or block,more=telescope(P['DEC']) if tel else [],px=3400),**k}
SIDE=(-1,1.15,-.45); SOUTH=(-.45,1,-.25); NOTHING='$^'
mount('v2-telescope',(-1,1.0,-.42),colour=lambda i:LIGHT if i['sub']=='telescope' else None,without=CABLES,px=5200)       # title: true colours
S['v2-front']=dict(subs=[k for k,_ in V20],without=CABLES,view=(1,1.05,-.55),px=6400)      # standing up, true colours
mount('v2-blocks',SIDE)
for a in(20,48,65): mount(f'v2-lat{a}',(-1,0,0),lat=a,frame=(-360,360,-380,420))                  # seen from the east, north on the right
for t,a in zip('abc',(-70,0,70)): mount(f'v2-ra-{t}',SOUTH,ra=a,colour=turning(1),frame=(-360,360,-380,420))
for t,a in zip('abc',(-45,0,45)): mount(f'v2-dec-{t}',SIDE,dec=a,colour=turning(2),frame=(-360,360,-380,420))
# ---- the drive of the RA axis put together: what turns fast, slower, very slowly
FAST,SLOW,GREY=RGB('#D8432F'),RGB('#F2C230'),RGB('#AEB4BE')
S['v2-drive']=dict(subs=['ra','ra_motor'],without=SCREWS+'|'+CABLES,view=(1,1.3,-.8),px=3600,colour=lambda i:FAST if re.search('C02|C07',i['label']) else SLOW if re.search('A12|generator',i['label']) else GREY if re.search('C11|C12',i['label']) else None)
# ---- exploded view, standing up
S['v2-exploded']=dict(subs=[k for k,_ in V20],without=SCREWS+'|'+CABLES+'|C1[123] |C23 |C22 |PCB09',view=(1,1.1,-.62),gap=14,px=6400,fixed='^ra/',explode=[
 (Z,'^brake/',dict(by=48)),(Z,'^ra_motor/',dict(by=44)),(Z,'^elec/PCB01',dict(by=88)),(Z,'^elec/B03',dict(by=50)),(Z,'^elec/C17',dict(gap=9)),(Z,'^elec/B02',dict(gap=9)),(Z,'^elec/C19',dict(by=88)),(Z,'A05|C14',dict(gap=12)),
 (mZ,'frame/A01|C10',dict(where=lambda b:b[2]<20)),(mZ,'^foot/C06'),(mZ,'^foot/A11'),(mZ,'^foot/PCB08',dict(gap=9)),(mZ,'^foot/C18',dict(gap=12)),
 (mX,'^dec/',dict(by=112)),(mX,'frame/A02|C10',dict(where=lambda b:b[0]<-40)),(mX,'^saddle/C06'),(mX,'^saddle/B01',dict(gap=6)),(mX,'^saddle/PCB07',dict(gap=20)),(mX,'^saddle/A09'),(mX,'^saddle/A10',dict(by=0,like='^saddle/A09')),((0,1,0),'^saddle/C20',dict(by=22,like='^saddle/A09')),
 (X,'^bottom/|C09',dict(by=150)),(mY,'A03|C21',dict(by=112)),(Y,'A04',dict(by=112))])
# ---------------------------------------------------------------- kits: the mount is see-through, only the kit is in colour
BODY=['frame','bottom','ra','ra_motor','dec']
def kit(name,prefix,subs,**k): S['kit-'+name]={**dict(subs=subs,without=r'S0[1-9] |S1[0-9] |S2[0-9] |C14|C21',ghost=f'^(?!.*/{prefix}[ -])',view=(1,1.1,-.7),px=5200),**k}
kit('power','PW',['foot_k',*BODY,'saddle','pw_flange','pw_fuses'])
kit('saddle','SD',['foot',*BODY,'saddle_k','sd_saddle'])
kit('quiet','QT',['foot','frame','bottom','ra','dec','saddle','qt'])
kit('homing','HM',['foot_k',*BODY,'saddle_k','pw_flange','sd_saddle','hm_flag_ra','hm_flag_dec','hm_ra','hm_dec'],view=(1,-1.1,-.6))      # on the tubes of the Power and Saddle kits
kit('counterweight','CW',['foot','frame','bottom_k','ra','ra_motor','dec','saddle','cw'],view=(-1,1.2,-.6))
kit('all','(?:PW|SD|QT|HM|CW)',['foot_k','frame','bottom_k','ra','dec','saddle_k']+[k for _,subs,_,_ in m.KITS5 for k in subs]); S['all-kits']=S.pop('kit-all')
# ---------------------------------------------------------------- Polar Base
HAND=[k for k in m.PB24[0][1] if k!='b4m']; MOTORS=[k for k in m.PB24[1][1] if k!='bk6']      # without the controller box: its place is not fixed
P0=m.pose24(48,0); on=lambda *L:'^('+'|'.join(L)+')/'
S['polar-base']=dict(subs=[(k,P0[k]) for k in HAND+MOTORS],view=(1,1.15,-.55),px=5200)
S['polar-base-exploded']=dict(subs=[(k,P0[k]) for k in HAND+MOTORS],view=(1,1.15,-.55),px=5200,gap=12,fixed=on('b3'),explode=[(mZ,on('b1'),dict(gap=26)),(mY,on('b2'),dict(by=46)),(mX,on('b3v'),dict(by=58)),(mX,on('bk2'),dict(like='^b3v/',by=22)),(mX,on('bk1'),dict(by=120)),(Z,on('b4'),dict(by=95)),(mX,on('bk5'),dict(like='^b4/',by=40)),(mY,on('b5','b6','bk3'),dict(by=95)),(mY,on('b7'),dict(by=60)),((.7,-1,0),on('bk4'),dict(by=85))])
T=m.mul(P0['b4'],m.mul(m.autour((0,0,0),Z,90),m.M((-46,0,49.5)))); P=pose(F=T)      # the foot of v2.0 without its Vixen plate, screwed on the cradle
S['polar-base-mount']=dict(subs=[(k,P0[k]) for k in HAND+MOTORS]+[(q,P[t]) for q,t in V20],without=CABLES+'|C18|C21|S08 .*(Vixen|viewfinder)|S23',view=(1,1.15,-.55),colour=lambda i:None if i['sub'] in P0 else LIGHT,px=3400)
def base(name,view,kept,colour,lat=48,az=0,**k):
    """the base set by hand: the two screws and what they push; the rest is see-through"""
    P=m.pose24(lat,az); S[name]={**dict(subs=[(q,P[q]) for q in HAND+['b4m']],without=NOTHING,ghost=f'^(?!{kept})',view=view,colour=lambda i:None if i['ghost'] else colour[i['sub']],px=3000),**k}
ALT=dict(b4=LATITUDE,b4m=LATITUDE,b5=PALE_BLUE,b6=YELLOW,b7=YELLOW); SHOWN='b4/|b5/|b6/|b7/|b4m/'
base('base-latitude',(1,1.0,-.35),SHOWN,ALT); base('base-azimuth',(1,1.15,-.75),'b1/|b2/|b3v/',dict(b1=FIXED,b2=PALE_GREY,b3v=YELLOW))
for a in(20,48,65): base(f'base-lat{a}',(-1,0,0),SHOWN,ALT,lat=a,frame=(-130,70,-8,180))
for t,a in(('left',8),('middle',0),('right',-8)): base(f'base-az-{t}',(0,0,-1),'',{**{k:AZIMUTH for k in HAND+['b4m']},'b1':FIXED,'b2':FIXED,'b3v':YELLOW},az=a,up=(0,1,0),frame=(-100,100,-125,75))      # from above
if __name__=='__main__':
    for k,s in S.items():
        I=engine.build(s); b=[min(i['box'][r]+i['shift'][r] for i in I) for r in range(3)]+[max(i['box'][r+3]+i['shift'][r] for i in I) for r in range(3)]; print(f'{k:22}',len(I),'parts, box',[round(v) for v in b])
