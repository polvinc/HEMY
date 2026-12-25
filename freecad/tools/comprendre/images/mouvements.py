"""scenes of the short picture file (../comprendre.py): the same parts as scenes.py, one colour for each block that moves, in several positions.
Coordinates: mount = axis AD along Z, axis DEC along X at Z=70; pose24 of monture.py puts it on the base."""
import re, math, monture as m, scenes as SC
RV=lambda c:tuple(int(c[i:i+2],16)/255 for i in(1,3,5))
FIXE,AZIM,LATI,CAD,CDEC,GRIS=map(RV,('#8A919C','#2E9E6B','#2F6FD0','#F08A24','#9B4FC9','#D5D9DF'))
BLOC=dict(b1=0,b2=0,b3=1,b3v=1,bk1=1,bk2=1,bk4=1,b5=2,b6=2,b7=2,bk3=2,b4=2,bk5=2,b4m=2,pied24=2,plat22=4); COUL=(FIXE,AZIM,LATI,CAD,CDEC)      # the others turn with AD
MONT=[k for k,_ in SC.TOUT if k not in SC.BG]; NB=5
def rot(p,a,g): return m.autour(p,a,g)
def pose(lat=48,az=0,ad=0,dec=0):
    """sub-assembly -> matrix"""
    P=m.pose24(lat,az); F=P['monture']; A=m.mul(F,rot((0,0,0),(0,0,1),ad)); D=m.mul(A,rot((0,0,70),(1,0,0),dec)); return {**{k:P[k] for k in SC.BG},**{k:F if k=='pied24' else D if k=='plat22' else A for k in MONT}}
VISSERIE='S0[1-9]|S1[0-9]|S2[0-9]|Vis |Écrou M|Écrou bas|Écrou carré|Rondelle|Goupille|H1[1235] |H2[0123]|H0[5-8]|K05|bornes|galets|levier|borne coupée|Filet rapporté'
def lunette(D):
    """a telescope drawn simply, only to show where it goes: the real one is not in the model. In the axes of the mount: along Z, on the DEC side"""
    x=-93.; c=x-13-52; Z=(0,0,1); T=dict(se='lunette',M=D)
    return [dict(T,label='queue d\'aronde du télescope',boite=(x-13,-22,-60,x+2,22,200)),dict(T,label='collier',boite=(x-26,-20,-20,x-12,20,0)),dict(T,label='collier 2',boite=(x-26,-20,140,x-12,20,160)),dict(T,label='tube',cyl=((c,0,-150),Z,48,370)),dict(T,label='pare-buée',cyl=((c,0,215),Z,58,105)),dict(T,label='anneau 1',cyl=((c,0,-22),Z,53,24)),dict(T,label='anneau 2',cyl=((c,0,138),Z,53,24)),dict(T,label='porte-oculaire',cyl=((c,0,-215),Z,30,70)),dict(T,label='oculaire',cyl=((c,0,-250),Z,18,40))]
def scene(nom,vue,lat=48,az=0,ad=0,dec=0,coul=None,tel=True,**k):
    P=pose(lat,az,ad,dec); S[nom]={**dict(ref='',titre=nom,se=[(q,P[q]) for q in SC.BG+MONT],sans=VISSERIE,vue=vue,coul=coul or bloc,plus=lunette(P['plat22']) if tel else [],px=3400),**k}
def bloc(i): return COUL[4 if i['se']=='lunette' else BLOC.get(i['se'],3)]
def seul(n):
    """only one block in colour"""
    return lambda i:COUL[n] if (4 if i['se']=='lunette' else BLOC.get(i['se'],3))>=n else GRIS
BOUGE=lambda n:(lambda i:COUL[n] if (4 if i['se']=='lunette' else BLOC.get(i['se'],3))>=n else GRIS)
S={}; V3=(-1,1.15,-.45); BLEUC,GRISC,JAUNE_=RV('#8FB4EE'),RV('#C3C9D2'),RV('#F2C230')
scene('mv-titre',(-1,1.0,-.42),coul=lambda i:RV('#E9ECF0') if i['se']=='lunette' else None,sans='^$|(/|PB-[HK]\\d+ )Vis (bombée |fraisée |cylindrique |tête basse |à pointe conique )?M|Vis CHC M6x16|bornes',px=4600)      # cover, real colours
scene('mv-blocs',V3)                                                             # the five blocks
for a in(20,48,65): scene(f'mv-lat{a}',(-1,0,0),lat=a,coul=BOUGE(2),cadre=(-420,420,-260,520))     # seen from the side
for t,a in(('g',-70),('m',0),('d',70)): scene(f'mv-ad{t}',V3,ad=a,dec=45,coul=BOUGE(3),cadre=(-430,430,-330,530))
for t,a in(('g',-45),('m',0),('d',45)): scene(f'mv-dec{t}',V3,dec=a,ad=0,coul=BOUGE(4),cadre=(-430,430,-330,530))
# ---- the base alone, set by hand: the two screws and what they push; the rest is see-through
def base(nom,vue,garde,coul,lat=48,az=0,moteurs=False,**k):
    P=m.pose24(lat,az); G=[q for q in SC.BG if moteurs or q[:2]!='bk']+([] if moteurs else ['b4m']); S[nom]={**dict(ref='',titre=nom,se=[(q,P[q]) for q in G],sans='$^',fantome=f'^(?!{garde})',vue=vue,coul=lambda i:None if i['fant'] else coul(i),px=3000),**k}
base('mv-base',(1,1.15,-.55),'',bloc)
base('mv-visaz',(1,1.15,-.75),'b1/|b2/|b3v/',lambda i:{'b1':FIXE,'b2':GRISC,'b3v':RV('#F2C230')}[i['se']])
base('mv-visalt',(1,1.0,-.35),'b4/|b5/|b6/|b7/|b4m/',lambda i:{'b4':LATI,'b4m':LATI,'b5':BLEUC,'b6':RV('#F2C230'),'b7':RV('#F2C230')}[i['se']])
for a in(20,48,65): base(f'mv-blat{a}',(-1,0,0),'b4/|b5/|b6/|b7/|b4m/',lambda i:{'b4':LATI,'b4m':LATI,'b5':BLEUC,'b6':RV('#F2C230'),'b7':RV('#F2C230')}[i['se']],lat=a,cadre=(-130,70,-8,180))
for t,a in(('g',8),('m',0),('d',-8)): base(f'mv-az{t}',(0,0,-1),'',lambda i:FIXE if i['se'] in('b1','b2') else JAUNE_ if i['se']=='b3v' else AZIM,az=a,haut=(0,1,0),cadre=(-100,100,-125,75))      # from above
# ---- the drive of the AD axis put together: what turns fast, slower, very slowly
VITE,MOYEN,LENT=map(RV,('#D8432F','#F2C230','#8A919C'))
S['mv-moteur']=dict(ref='',titre='Entraînement AD',se=['ad23','frein'],sans='S0[1-9]|S1[0-9]|S2[0-9]|Vis |Écrou|Rondelle|Fils|Câble|HM-',vue=(1,1.3,-.8),px=3000,coul=lambda i:VITE if re.search('C02|C07|17HM',i['label']) else MOYEN if re.search('A12|énérateur',i['label']) else RV('#AEB4BE') if re.search('C11|C12',i['label']) else None)
# ---- exploded view of the mount with its kits, standing up, colours of the assembly (one colour for each kit)
X,Y,Z,mX,mY,mZ=(1,0,0),(0,1,0),(0,0,1),(-1,0,0),(0,-1,0),(0,0,-1)
S['mv-eclate']=dict(ref='',titre='Éclaté de la monture',se=['pied24','chassis','ferm26','ad23','dec','elec','plat22','fus21','usb','capt_ad','capt_dec'],sans='S0[1-9]|S1[0-9]|S2[0-9]|Vis |Écrou|Rondelle|Filet rapporté|Fils|Câble|C21',coul=lambda i:RV('#B4BAC4') if 'Cube d' in i['label'] else None,par_se=True,vue=(1,1.1,-.62),jeu=16,fixe='^ad23/|^frein/',px=5200,eclate=[
 (mZ,'chassis/A01|C10',dict(ou=lambda b:b[2]<20)),(mZ,'pied24/(?!HM-)',dict(jeu=26)),(mZ,'pied24/',dict(avec='pied24/PW-01',de=0)),(Z,'^capt_ad/',dict(de=0)),(Z,'^dec/',dict(plus=6)),(Z,'^capt_dec/',dict(avec='^dec/C06',de=0)),(mX,'A02|C10',dict(ou=lambda b:b[0]<-40)),(mX,'plat22/',dict(jeu=30)),(X,'C10|C09',dict(de=0)),(X,'^fus21/',dict(de=70)),(X,'^ferm26/',dict(de=150)),(Z,'elec/|usb/'),(Z,'A05|oignée'),(mY,'A03|C21',dict(plus=34)),(Y,'A04',dict(plus=34))])
