"""The pictures of the short PDF file (../comprendre.py): which sub-assemblies, seen from where, and how they come apart. No FreeCAD here.
A step = (direction, what, options): the parts of `what` go together along the direction, just far enough to be clear of what is already placed.
`what` = regular expression on "sub-assembly/label"; options: ou = test on the box (x0,y0,z0,x1,y1,z1), jeu = gap in mm, plus = extra distance."""
import json, os, re, math, sys
ICI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(os.path.dirname(ICI))); import codes
R=json.load(open(ICI+'/boites.json'))
X,Y,Z=(1,0,0),(0,1,0),(0,0,1); mX,mY,mZ=(-1,0,0),(0,-1,0),(0,0,-1); ISO=(1,1.1,-.7)
def qte(p): q=re.search(r'\(×(\d+)\)',p['label']); return int(q[1]) if q else len(p['M'])
def boite(M,b):
    """box moved by a matrix (only its corners)"""
    if M is None: return b
    P=[(b[i],b[j],b[k]) for i in(0,3) for j in(1,4) for k in(2,5)]; Q=[[sum(M[r][c]*p[c] for c in range(3))+M[r][3] for r in range(3)] for p in P]; return [min(q[r] for q in Q) for r in range(3)]+[max(q[r] for q in Q) for r in range(3)]
def mul(a,b): return b if a is None else [[sum(a[i][k]*b[k][j] for k in range(3))+(a[i][3] if j==3 else 0) for j in range(4)] for i in range(3)]
# the M2 screws of the Homing kit are drawn as one block with their nut: here they come apart. Box of the block in its own axes (the screw lies along X)
SEP={'m2x10a':((9.33,34.83,2.2),(21.33,48.7,6.2)),'m2x10d':((4.33,34.74,2.2),(16.33,48.61,6.2))}
def forme(App,Part,sh,i):
    """the shape to draw: the whole part, or only the screw or the nut of a block of SEP"""
    q=i.get('forme')
    if not q: return sh
    if q=='frein':      # holes that touch the edge of a plate: FreeCAD draws a square instead of this face. 0.005 mm less and it is right
        L=[]
        for s in sh.Solids:
            if not s.isValid(): b=s.BoundBox; s=s.copy(); s.fixTolerance(1e-3); s=s.common(Part.makeBox(b.XLength+4,b.YLength+4,b.ZLength+1-.005,App.Vector(b.XMin-2,b.YMin-2,b.ZMin-1))).Solids[0]
            L.append(s)
        return Part.Compound(L)
    L=[]
    for s in sh.Solids:
        b=s.BoundBox; x,c=b.XMin,App.Vector(b.XMin,b.Center.y,b.Center.z); X=App.Vector(1,0,0); bte=lambda a,e:Part.makeBox(e-a,20,20,App.Vector(x+a,c.y-10,c.z-10)); cyl=lambda r,a,e:Part.makeCylinder(r,e-a,c+X*a,X)
        L.append(s.common(bte(-1,9)).fuse(cyl(1,8.9,12)).removeSplitter() if q=='vis' else s.common(bte(10.25,11.85)).cut(cyl(.95,9,13)))
    return Part.Compound(L)
def monte(sc):
    """all the parts of a scene with their final places"""
    I=[]
    def met(k,M):
        for p in R[k]['pieces']:
            if 'sans' in sc and re.search(sc['sans'],k+'/'+p['label']): continue
            if p['objet'] in SEP:
                (a0,b0,c0),(a1,b1,c1)=SEP[p['objet']]
                for t,f,q in(('Vis M2x10','vis',(a0,b0,c0,a1,b1,c1)),('Écrou M2','ecrou',(a0+10.25,b0,c0,a0+11.85,b1,c1))):
                    for n,m in enumerate(p['M']): l=p['label'].replace('Vis M2x10',t); I.append(dict(se=k,nom=k+'/'+l,key=p['key']+f,n=n,M=mul(M,m),b=boite(mul(M,m),q),dep=[0,0,0],mis=False,fant=False,label=l,qte=qte(p),fichier=p['fichier'],objet=p['objet'],note=p['note'],g=p['g'],forme=f))
                continue
            for n,(m,b) in enumerate(zip(p['M'],p['boites'])): I.append(dict(forme='frein' if p['objet']=='frein' else None,se=k,nom=k+'/'+p['label'],key=p['key'],n=n,M=mul(M,m),b=boite(M,b),dep=[0,0,0],mis=False,fant=False,label=p['label'],qte=qte(p),fichier=p['fichier'],objet=p['objet'],note=p['note'],g=p['g']))
        for a,m in R[k]['sub']: met(a,mul(M,m))
    for s in sc['se']: k,M=s if isinstance(s,(tuple,list)) else (s,None); met(k,M)
    for i in I: i['fant']=bool(sc.get('fantome') and re.search(sc['fantome'],i['nom']))
    fixes=sc.get('fixe','$^'); plus=lambda i,d,q:[a+q*c for a,c in zip(i['dep'],d)]
    for i in I: i['mis']=bool(re.search(fixes,i['nom']))
    def reel(i): return [i['b'][r]+i['dep'][r%3] for r in range(6)]
    for et in sc.get('eclate',[]):
        d,quoi,o=(*et,{})[:3] if len(et)<4 else et; n=math.sqrt(sum(c*c for c in d)); d=[c/n for c in d]; jeu=o.get('jeu',sc.get('jeu',8)); a=max(range(3),key=lambda r:abs(d[r])); sg=1 if d[a]>0 else -1; ot=[r for r in range(3) if r!=a]
        G=[i for i in I if not i['mis'] and re.search(quoi,i['nom']) and (o.get('ou') is None or o['ou'](i['b']))]
        if not G: raise SystemExit(f'{sc["titre"]}: rien pour {quoi}')
        if o.get('avec'):      # starts from where this other part went
            z=next(i for i in I if re.search(o['avec'],i['nom']) and i['mis'] and (o.get('ou') is None or not o.get('meme') or o['ou'](i['b'])))['dep']
            for i in G: i['dep']=list(z)
        q=0.
        for i in G:
            b=reel(i)
            for j in I:
                if not j['mis']: continue
                c=reel(j)
                if all(b[r]<c[r+3]-.3 and b[r+3]>c[r]+.3 for r in ot): q=max(q,(c[a+3]-b[a]+jeu) if sg>0 else (b[a+3]-c[a]+jeu))
        q+=o.get('plus',0); q=o.get('de',q)
        for i in G: i['dep']=plus(i,d,q); i['mis']=True
    for i in I:
        if not i['mis'] and sc.get('eclate'): raise SystemExit(f'{sc["titre"]}: pas de règle pour {i["nom"]}')
    return I
S={}
# ---------------------------------------------------------------- kits
KITS=['pied21','chassis','ferm26','ad23','dec','plat22','fus21','butyle','capt_ad','capt_dec']
def place(kit,garde,**k): KS=[x for x in KITS if x!='butyle' or kit=='QT']; KS=KS if kit=='CW' else ['fermeture' if x=='ferm26' else x for x in KS]; S['p'+codes.KITS[kit][0]]={**dict(titre='Implantation du '+codes.nom(kit),se=KS,sans='S0[1-9]|S1[0-9]|S2[0-9]|C14|C21',fantome=f'^(?!.*(?:{garde}))',vue=(1,1.1,-.7)),**k}
place('PW','/PW[ -]'); place('SD','/SD[ -]'); place('QT','/QT '); place('HM','/HM[ -]',vue=(1,-1.1,-.6)); place('CW','/CW[ -]',vue=(-1,1.2,-.6))
# ---------------------------------------------------------------- Polar Base
import monture as m
PO=m.pose24(48,0)
BG=['b1','b2','b3','b3v','b4','b5','b6','b7','bk1','bk2','bk3','bk4','bk5']; g_=lambda *L:'^('+'|'.join(L)+')/'
S['base']=dict(titre='Base polaire, vue éclatée',se=[(k,PO[k]) for k in BG],par_se=True,vue=(1,1.15,-.55),jeu=12,fixe=g_('b3'),eclate=[(mZ,g_('b1'),dict(jeu=26)),(mY,g_('b2'),dict(de=46)),(mX,g_('b3v'),dict(de=58)),(mX,g_('bk2'),dict(avec='^b3v/',de=22)),(mX,g_('bk1'),dict(de=120)),(Z,g_('b4'),dict(de=95)),(mX,g_('bk5'),dict(avec='^b4/',de=40)),(mY,g_('b5','b6','bk3'),dict(de=95)),(mY,g_('b7'),dict(de=60)),((.7,-1,0),g_('bk4'),dict(de=85))],
)
# whole mount and base
mo=PO['monture']; TOUT=[(k,PO[k]) for k in BG]+[(k,mo) for k in('pied24','chassis','ferm26','ad23','dec','elec','plat22','fus21','usb','capt_ad','capt_dec')]
S['base-3d']=dict(ref='',titre='',se=[(k,PO[k]) for k in BG],vue=(1,1.15,-.55),seule=True)
def pieces(nom):
    """the parts of a scene that are listed; k = number of the part in the map of zones.py"""
    return [dict(i,k=k) for k,i in enumerate(monte(S[nom])) if not i['fant']]
if __name__=='__main__':
    for k,s in S.items():
        if s.get('seule'): continue
        try: I=monte(s)
        except (SystemExit,StopIteration) as e: print('!!',k,repr(e)); continue
        b=[min(i['b'][r]+i['dep'][r] for i in I) for r in range(3)]+[max(i['b'][r+3]+i['dep'][r] for i in I) for r in range(3)]; print(k,len(I),[round(x) for x in b])
