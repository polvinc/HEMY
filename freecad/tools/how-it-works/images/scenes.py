"""The scenes of the document "HEMY - How it works" (../how_it_works.py): one entry of S = one picture. No FreeCAD here.
Axes of the mount: RA along Z, DEC along X at Z = 70, saddle on the -X side. pose() tilts them for a latitude, north along +Y."""
import math, re
import engine, monture as m
RGB=lambda c:tuple(int(c[i:i+2],16)/255 for i in(1,3,5))
FIXED,AZIMUTH,LATITUDE,RA,DEC,STILL=map(RGB,('#8A919C','#2E9E6B','#2F6FD0','#F08A24','#9B4FC9','#D5D9DF'))      # one colour for each block that moves
PALE_BLUE,PALE_GREY,YELLOW,LIGHT=map(RGB,('#8FB4EE','#C3C9D2','#F2C230','#E9ECF0'))
S={}; X,Y,Z=(1,0,0),(0,1,0),(0,0,1); mX,mY,mZ=(-1,0,0),(0,-1,0),(0,0,-1)
SCREWS=r'S0[1-9] |S1[0-9] |S2[0-9] |[Ss]crew |Nut M|[Tt]hin nut|[Ss]quare nut|[Ww]asher|[Dd]owel pin|[Tt]hreaded insert'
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
# ---------------------------------------------------------------- pictures of the kit pages, true colours: how_it_works.py puts them in upgrades/power/pictures and upgrades/saddle/pictures
WHITE,CAP_BLUE,FUSE_BLUE=map(RGB,('#E9E6DF','#2C62B8','#3F86DD')); real=lambda i:CAP_BLUE if 'PW-06' in i['label'] else FUSE_BLUE if 'Fuse F3,' in i['label'] else WHITE if re.search('PW-0[2345]',i['label']) else None      # the colours that the guide names
FLANGE=['foot_k','vixen','pw_flange']; FLANGE_VIEWS=dict(a=(-1,-1.1,-.75),b=(1,.35,-.45),c=(-1,.6,.55),d=(0,0,-1))
for k,v in FLANGE_VIEWS.items(): S['page-base-flange-'+k]=dict(subs=FLANGE,without=r'PW .*[Ww]ires',view=v,colour=real,px=2200,**(dict(up=(0,1,0)) if k=='d' else {}))
CAP=(-33.4,-8.6)      # hinge of the cap of the inlet fuse box
S['page-inlet-fuse']=dict(subs=['pw_flange'],without='PW-05|PW-03|M3x8|M3x20',view=(.75,1,-.95),px=3400,colour=real,turned=[('PW-06',m.autour((*CAP,0),Z,100))])
S['page-fuse-board']=dict(subs=['foot_k','vixen','frame','ra','ra_motor','brake','dec','pw_flange','pw_fuses'],without=SCREWS+'|A0[345] |C14|C21|C09|PW-12',view=(-1,1.1,-.6),px=3400,colour=lambda i:real(i) or (WHITE if re.search('PW-(07|08|09)',i['label']) else None))      # without the plates and the insulating sheet, which hide it
S['page-saddle']=dict(subs=['saddle_k','sd_saddle'],without='C06|SD .*cable',view=(1,1.1,-.5),px=3400)
if __name__=='__main__':
    for k,s in S.items():
        I=engine.build(s); b=[min(i['box'][r]+i['shift'][r] for i in I) for r in range(3)]+[max(i['box'][r+3]+i['shift'][r] for i in I) for r in range(3)]; print(f'{k:22}',len(I),'parts, box',[round(v) for v in b])
