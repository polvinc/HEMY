"""The short picture file: how HEMY and its base move, exploded views, what each kit is for. For readers who do not know mechanics.
python3 comprendre.py [folder of the pictures] -> ../../pdf/HEMY - Comprendre la monture.pdf
Pictures: ensembles/rendu.sh and zones.py with the scenes mv-* of ensembles/mouvements.py, and p21 p22 p23 p25 p26 base base-3d of scenes.py (needs: pip install pymupdf pillow scipy)"""
import fitz, io, json, math, os, re, sys, numpy as np
from PIL import Image
ICI=os.path.dirname(os.path.abspath(__file__)); RAC=os.path.dirname(os.path.dirname(ICI))+'/'; sys.path[:0]=[ICI+'/ensembles',os.path.dirname(ICI)]; sys.dont_write_bytecode=True
import scenes as SC, mouvements as MV, monture as m, reperes
from scipy import ndimage as ND
SC.S.update(MV.S)
PH=(sys.argv[1] if len(sys.argv)>1 else os.environ.get('RENDUS','/tmp/hemy-rendus')).rstrip('/')+'/'; SORTIE=RAC+'pdf/HEMY - Comprendre la monture.pdf'; DATE=os.environ.get('HEMY_DATE','2026-12-25')
MM=72/25.4; W,H=297,210; MG=14; H1=lambda c:tuple(int(c[i:i+2],16)/255 for i in(1,3,5))
ENCRE,GRIS,PALE,FILET,BLANC=H1('#1B2230'),H1('#5A6472'),H1('#F3F5F8'),H1('#CBD2DB'),(1,1,1)
FIXE,AZ,LA,AD,DE,JAUNE,ROUGE=map(H1,('#6E7682','#23804F','#2459B0','#D26A0A','#7F3BB0','#F2C230','#C22F22'))
CLAIR=lambda c,f=.88:tuple(1-(1-v)*(1-f) for v in c)
TTC='/System/Library/Fonts/Supplemental/PTSans.ttc'
def fontes():
    """PT Sans of macOS, or DejaVu Sans elsewhere: {name: bytes}"""
    try:
        from fontTools.ttLib import TTCollection
        c=TTCollection(TTC); R={}
        for n,i in(('n',0),('g',7),('i',1)): b=io.BytesIO(); c.fonts[i].save(b); R[n]=b.getvalue()
        return R
    except Exception:
        d='/usr/share/fonts/truetype/dejavu/DejaVuSans'; return {n:open(d+s+'.ttf','rb').read() for n,s in(('n',''),('g','-Bold'),('i','-Oblique'))}
FB=fontes(); FT={k:fitz.Font(fontbuffer=v) for k,v in FB.items()}; larg=lambda t,s,f='n':FT[f].text_length(t,s)/MM
NB='\u00a0'
class Page:
    def __init__(s,d,titre=None,sous=None):
        p=d.new_page(-1,W*MM,H*MM); s.d,s.n=d,p.number
        for k,v in FB.items(): p.insert_font(k,fontbuffer=v)
        if titre: s.t(MG,20,titre,23,f='g'); 
        if sous: s.p2=s.para(MG,28,W-2*MG,sous,12.5,GRIS)
    @property
    def p(s): return s.d[s.n]
    def t(s,x,y,t,c=11,col=ENCRE,f='n',al='l'):
        w=larg(t,c,f); x=x-w/2 if al=='c' else x-w if al=='r' else x; s.p.insert_text((x*MM,y*MM),t,fontsize=c,fontname=f,color=col); return w
    def lignes(s,w,t,c,f='n'):
        """words with **bold** -> lines of (text, font, width)"""
        M=[]; g=False; t=re.sub(r' ([:;?!»])',NB+r'\1',t); t=re.sub(r'« ','«'+NB,t); t=re.sub(r'(\d) (V|kg|mm|cm|h)\b',r'\1'+NB+r'\2',t)      # no line starts with « : » or a unit
        for bout in re.split(r'(\*\*)',t):
            if bout=='**': g=not g; continue
            for i,x in enumerate(re.split(r'( )',bout)):
                if x: M.append((x,'g' if g else f))
        L=[[]]; x=0; mot=[]
        def pose():
            nonlocal x,mot
            l=sum(larg(a,c,b) for a,b in mot)
            if x+l>w and L[-1]:
                while L[-1] and L[-1][-1][0]==' ': L[-1].pop()
                L.append([]); x=0
            L[-1]+=mot; x+=l; mot=[]
        for a,b in M+[(' ',f)]:
            if a==' ':
                pose()
                if L[-1]: L[-1].append((a,b)); x+=larg(a,c,b)
            else: mot.append((a,b))
        return L
    def para(s,x,y,w,t,c=11,col=ENCRE,f='n',inter=1.32,al='l',puce=None):
        """paragraph; y = first baseline; gives back the next free baseline"""
        if puce: s.p.draw_circle(((x+1.1)*MM,(y-c*.12)*MM if 0 else (y-c*.115)*MM),.8*MM,color=None,fill=puce); x+=4.6; w-=4.6
        for l in s.lignes(w,t,c,f):
            a=x if al=='l' else x-sum(larg(q,c,g) for q,g in l)/2
            for q,g in l: s.p.insert_text((a*MM,y*MM),q,fontsize=c,fontname=g,color=col); a+=larg(q,c,g)
            y+=c*inter/MM
        return y
    def hauteur(s,w,t,c=11,inter=1.32): return len(s.lignes(w,t,c))*c*inter/MM
    def rect(s,x,y,w,h,fond=None,bord=None,e=.3,r=2.2): s.p.draw_rect(fitz.Rect(x*MM,y*MM,(x+w)*MM,(y+h)*MM),color=bord,fill=fond,width=e*MM,radius=min(.5,r/min(w,h)) if r else None)
    def trait(s,P,c=ENCRE,e=.35,tirets=None,ferme=False): s.p.draw_polyline([(a*MM,b*MM) for a,b in P],color=c,width=e*MM,dashes=tirets,lineCap=1,lineJoin=1,closePath=ferme)
    def pointe(s,a,b,c,l=3.2,g=1.25):
        """arrowhead at b, coming from a"""
        u=np.subtract(b,a); u=u/(np.linalg.norm(u) or 1); n=np.array([-u[1],u[0]]); q=np.array(b)+u*l*.35; P=[q,q-u*l+n*g,q-u*l*.78,q-u*l-n*g]; s.p.draw_polyline([(v[0]*MM,v[1]*MM) for v in P],color=c,fill=c,width=.1,closePath=True)
    def fleche(s,P,c,e=1.,deux=False,halo=True,tirets=None):
        P=[tuple(q) for q in P]; l,g=3.2+e*1.7,1.1+e*.95
        def bout(P):      # the line stops inside the arrowhead, which follows the last millimetres of the curve
            Q=list(P); r=l*.62
            while len(Q)>1 and r>0:
                q=math.dist(Q[-1],Q[-2])
                if q>r: Q[-1]=tuple(np.add(Q[-1],np.multiply(np.subtract(Q[-2],Q[-1]),r/q))); r=0
                else: Q.pop(); r-=q
            return Q
        L=bout(P); L=bout(L[::-1])[::-1] if deux else L; a=L[-1]; b=L[0]
        if halo: s.trait(L,BLANC,e+1.1)
        s.trait(L,c,e,tirets)
        for u,v in((a,P[-1]),(b,P[0]))[:1+deux]: s.pointe(u,np.subtract(v,np.multiply(np.subtract(v,u),l*.35/max(math.dist(u,v),1e-6))),c,l,g)
    def image(s,nom,x,y,w,h,coupe=None,al='c',va='c',dpi=230,ech=None,sol=0.):
        """the picture without its white edges, as big as possible in the box; gives back the function: mm of model on the picture -> mm of the page"""
        J=json.load(open(PH+nom+'.json')); im=Image.open(PH+nom+'.png').convert('RGB'); a=np.asarray(im.convert('L'))<250; k=im.width/J['W']
        r,c=np.flatnonzero(a.any(1)),np.flatnonzero(a.any(0)); B=[c[0],r[0],c[-1]+1,r[-1]+1]
        if coupe: B=[(coupe[0]-J['u0'])*k,(J['w0']+J['H']-coupe[3])*k,(coupe[2]-J['u0'])*k,(J['w0']+J['H']-coupe[1])*k]; B=[int(round(v)) for v in B]
        im=im.crop(B); e=min(w/im.width,h/im.height) if not ech else ech/k; l,t=im.width*e,im.height*e; X=x+(w-l)*(.5 if al=='c' else 0 if al=='l' else 1); Y=y+(h-t)*(.5 if va=='c' else 0 if va=='h' else 1)
        if ech: Y=y+h-((J['w0']+J['H']-sol)*k-B[1])*e      # same scale and same ground for several pictures
        px=int(l/25.4*dpi)
        if px<im.width: im=im.resize((px,max(1,int(t/25.4*dpi))),Image.LANCZOS)
        b=io.BytesIO(); im.save(b,'JPEG',quality=90,subsampling=0); s.p.insert_image(fitz.Rect(X*MM,Y*MM,(X+l)*MM,(Y+t)*MM),stream=b.getvalue())
        f=lambda u,v:(X+((u-J['u0'])*k-B[0])*e,Y+((J['w0']+J['H']-v)*k-B[1])*e); f.e=k*e; f.boite=(X,Y,l,t); return f
def repere(vue,haut=(0,0,1)):
    n=-np.array(vue,float); n/=np.linalg.norm(n); x=np.cross(np.array(haut,float),n); x/=np.linalg.norm(x); return x,np.cross(n,x)
def proj(nom,M=None):
    """(x,y,z) in the axes M -> mm on the picture"""
    v=SC.S[nom]; X,Y=repere(v.get('vue',SC.ISO),v.get('haut',(0,0,1)))
    def f(q):
        q=np.array(q,float)
        if M is not None: A=np.array([r[:4] for r in M[:3]],float); q=A[:,:3]@q+A[:,3]
        return float(q@X),float(q@Y)
    return f
def arc(o,a,r,g0,g1,n=48,x0=None):
    """points of an arc in space: centre o, axis a"""
    a=np.array(a,float); a/=np.linalg.norm(a); u=np.cross(a,(0,0,1) if abs(a[2])<.9 else (1,0,0)) if x0 is None else np.array(x0,float); u/=np.linalg.norm(u); v=np.cross(a,u); return [np.array(o)+r*(math.cos(t)*u+math.sin(t)*v) for t in np.radians(np.linspace(g0,g1,n))]
def cible(nom,motif):
    """a point well inside the visible part whose name is given"""
    z=np.load(PH+nom+'.npz'); J=json.load(open(PH+nom+'.json')); px=float(z['px']); G=[p['k']+1 for p in SC.pieces(nom) if re.search(motif,p['se']+'/'+p['label'])]; a=np.isin(z['ids'],G)
    if not a.any(): raise SystemExit(f'{nom}: rien de visible pour {motif}')
    D=ND.distance_transform_edt(np.pad(a,1))[1:-1,1:-1]; r,c=np.unravel_index(D.argmax(),D.shape); return J['u0']+(c+.5)*px,J['w0']+(r+.5)*px
def etiquettes(pg,nom,f,L,xg,xd,y0,y1,wg=52,wd=52,c=10.5):
    """names around a picture. L: (what to point at, title, line under it, side 'g' or 'd', colour)"""
    for cote,x,w in(('g',xg,wg),('d',xd,wd)):
        E=[]
        for q in L:
            if q[3]!=cote: continue
            P=q[0][1:] if q[0][0]=='page' else f(*(cible(nom,q[0]) if isinstance(q[0],str) else q[0])); h=4.4+(pg.hauteur(w,q[2],c-1.2,1.24) if q[2] else 0); E.append([P,q,h])
        E.sort(key=lambda e:e[0][1]); Y=[]; b=y0       # one under the other, as near as possible to the parts
        T=sum(e[2] for e in E); lib=max(0,(y1-y0-T)/max(1,len(E)-1)) if len(E)>1 else 0; esp=min(3.4,lib)
        pos=[e[0][1]-e[2]/2 for e in E]
        for _ in range(300):
            for i in range(len(E)-1):
                d=pos[i]+E[i][2]+esp-pos[i+1]
                if d>0: pos[i]-=d/2; pos[i+1]+=d/2
            if E: pos[0]=max(pos[0],y0); pos[-1]=min(pos[-1],y1-E[-1][2])
        for (P,q,h),y in zip(E,pos):
            co=q[4] if len(q)>4 else ENCRE; xb=x+w+1.5 if cote=='g' else x-1.5; a=(xb,y+2.6); pg.trait([a,P],BLANC,1.1); pg.trait([a,P],GRIS,.3); pg.p.draw_circle((P[0]*MM,P[1]*MM),1.*MM,color=BLANC,fill=co,width=.25*MM)
            if cote=='g': wt=larg(q[1],c,'g'); pg.t(x+w-wt,y+3.6,q[1],c,co,'g'); yy=y+7.7; [ (pg.t(x+w-larg(''.join(u for u,_ in l).rstrip(),c-1.2),yy+i*(c-1.2)*1.24/MM,''.join(u for u,_ in l).rstrip(),c-1.2,GRIS)) for i,l in enumerate(pg.lignes(w,q[2],c-1.2)) ] if q[2] else None
            else: pg.t(x,y+3.6,q[1],c,co,'g'); pg.para(x,y+7.7,w,q[2],c-1.2,GRIS,inter=1.24) if q[2] else None
def encadre(pg,x,y,w,titre,texte,col,c=11,mg=4.5):
    """box with a title; gives back its bottom"""
    T=texte if isinstance(texte,list) else [texte]; h=mg*2+(5.6 if titre else 0)+sum(pg.hauteur(w-2*mg-(4.6 if len(T)>1 else 0),t,c) for t in T)+1.3*(len(T)-1)-1.4+(1.2 if len(T)>1 else 0); pg.rect(x,y,w,h,CLAIR(col,.9)); yy=y+mg+2.8
    if titre: pg.t(x+mg,yy,titre,c+1.2,col,'g'); yy+=5.6+(1.2 if len(T)>1 else 0)
    for t in T: yy=pg.para(x+mg,yy,w-2*mg,t,c,puce=col if len(T)>1 else None)+1.3
    return y+h
def pastille(pg,x,y,n,col,r=3.6): pg.p.draw_circle((x*MM,y*MM),r*MM,color=None,fill=col); pg.t(x,y+1.45*r/3.6,str(n),12*r/3.6,BLANC,'g','c')
ETAT='La v2.0 a été construite. Les kits et la base sont dessinés et calculés, **jamais fabriqués ni essayés**. Presque tous les chiffres sont des calculs ou des estimations, même pour la v2.0.'
d=fitz.open()
# ------------------------------------------------------------------ 1 at a glance
p=Page(d); f=p.image('mv-titre',114,10,128,186); p.t(MG,40,'HEMY',52,AD,'g'); y=p.para(MG,53,100,'Comprendre la monture',25,f='g',inter=1.15); y=p.para(MG,y+1,94,'Ce qui bouge, ce qui fait bouger, et à quoi sert chaque kit. Les mots sont expliqués page 10.',13.5,GRIS)
y=p.para(MG,y+6,94,'HEMY est une **monture** : la machine qui porte un télescope, le dirige vers une étoile, puis le tourne très lentement pour suivre le ciel.',12.5)
y=p.para(MG,y+3,94,'Ce document montre la version la plus complète : la monture v2.0, ses cinq kits et sa base polaire. Un **kit** ajoute ou change des pièces de la monture.',12.5); encadre(p,MG,y+3,96,'Où en est le projet ?',ETAT,ROUGE,11.5)
g=proj('mv-titre',m.pose24(48,0)['monture'])
etiquettes(p,'mv-titre',f,[(g((-158,0,190)),'Télescope','un exemple : il ne fait pas partie de HEMY','d'),(('page',178.9,103.9),'Platine','elle serre le télescope','d'),(('page',203,113),'Boîtier','les moteurs et l\'électronique','d'),('ferm26/Contrepoids : Contrepoids','Contrepoids','en option, comme tous les kits','d'),('b1/.*B01','Base','elle porte et oriente tout','d')],0,243,16,190,10,41,12)
p.t(178,200,'Le trépied se place dessous. Il n\'est pas dessiné.',10.5,GRIS,al='c')
# ------------------------------------------------------------------ 2 why
p=Page(d,'Le ciel tourne, la monture tourne avec lui','Vu de la Terre, tout le ciel semble tourner autour d\'un point fixe : le pôle céleste.')
X0,Y0,LX,LY=MG,34,112,70; p.rect(X0,Y0,LX,LY,H1('#14203A'),r=0); pc=(X0+58,Y0+22); import random; rnd=random.Random(11); t0=(X0+22,Y0+LY-20); pris=[(pc[0]+1,pc[1]-7,pc[0]+50,pc[1]+6),(X0,t0[1]-11,X0+22,t0[1]-3)]      # no star under the words
for i in range(27):
    r=5+i*2.4
    for e_ in range(60):
        g0=(i*137.5+rnd.uniform(-1,1)*e_*3)%360; P=[(pc[0]+r*math.cos(t),pc[1]-r*math.sin(t)) for t in np.radians(np.linspace(g0,g0+45,30))]      # 45 degrees = 3 hours
        if all(X0+2<a<X0+LX-2 and Y0+2<b<Y0+LY-11 and not any(q[0]<a<q[2] and q[1]<b<q[3] for q in pris) for a,b in P): break
    else: continue
    p.trait(P,H1(rnd.choice(('#8FA6D6','#C9D6F2','#F4E6C2'))),rnd.choice((.28,.4,.55))); p.p.draw_circle((P[-1][0]*MM,P[-1][1]*MM),.55*MM,color=None,fill=BLANC)
p.p.draw_circle((pc[0]*MM,pc[1]*MM),1.2*MM,color=None,fill=H1('#FFD25A')); p.t(pc[0]+3.5,pc[1]-1.2,'pôle céleste',11.5,H1('#FFD25A'),'g'); p.t(pc[0]+3.5,pc[1]+3.4,'l\'étoile Polaire est tout près',9.5,H1('#FFD25A'))
p.p.draw_rect(fitz.Rect(X0*MM,(Y0+LY-9)*MM,(X0+LX)*MM,(Y0+LY)*MM),color=None,fill=H1('#2B3B33')); p.trait([t0,pc],H1('#FF9A3C'),.7,'[5 3] 0')
for k in(-5,0,5): p.trait([t0,(t0[0]+k,Y0+LY-9)],H1('#C9CED6'),.9)
p.p.draw_circle((t0[0]*MM,t0[1]*MM),2.3*MM,color=None,fill=H1('#FF9A3C')); p.t(X0+4,t0[1]-5,'axe AD',11.5,H1('#FF9A3C'),'g'); p.t(X0+LX/2,Y0+LY-3.2,'vers le nord   ·   chaque trait : une étoile pendant 3 heures',9.8,BLANC,al='c')
x=X0+LX+10; y=40
for n,(a,b,c) in enumerate((('Le ciel tourne','Toutes les étoiles font un tour en un peu moins de 24 heures, à cause de la rotation de la Terre.',FIXE),('On vise le pôle','La **base** incline et oriente la monture, pour que son axe principal pointe vers le pôle céleste. Cet axe s\'appelle **AD** (ascension droite).',AZ),('Un seul moteur suffit','L\'axe AD tourne alors à la même vitesse que le ciel, dans le même sens. L\'étoile reste presque immobile dans l\'image. Pour les longues poses, une petite caméra corrige les derniers écarts.',AD))):
    pastille(p,x+3.6,y-1.6,n+1,c); p.t(x+10,y,a,14,c,'g'); y=p.para(x+10,y+5.6,W-MG-x-10,b,12)+4.6
p.t(MG,114,'Plus on habite au nord, plus le pôle est haut dans le ciel',15,LA,'g'); p.t(MG,120,'L\'axe AD s\'incline d\'autant de degrés que la latitude (0° à l\'équateur, 90° au pôle Nord). En bleu : tout ce que la base incline.',11.5,GRIS)
def angle(p,f,g,la,R,l0,l1,e=1.):
    """axis AD drawn on a picture seen from the side, with its angle above the horizon"""
    a,b=f(*g((0,0,l0))),f(*g((0,0,l1))); p.trait([a,b],BLANC,1.5); p.fleche([a,b],AD,.65*e,halo=False,tirets='[6 2.5 1.5 2.5] 0'); s=1 if b[0]>a[0] else -1; p.trait([a,(a[0]+s*(R+8),a[1])],GRIS,.3,'[2 2] 0'); p.trait([(a[0]+s*R*math.cos(t),a[1]-R*math.sin(t)) for t in np.radians(np.linspace(0,la,30))],LA,.6)
    t=math.radians(la/2); q=(a[0]+s*(R+6*e)*math.cos(t),a[1]-(R+6*e)*math.sin(t)) if la>30 or e==1 else (a[0]+s*(R+4),a[1]+2.6); p.p.draw_circle((q[0]*MM,q[1]*MM),(4.4 if la>30 or e==1 else 2.4)*e*MM,color=None,fill=BLANC,fill_opacity=.85); p.t(q[0],q[1]+1.6*e,f'{la}°',12*e,LA,'g','c')
for k,(la,l) in enumerate(((20,'20° : Cuba'),(48,'48° : Rennes, Strasbourg'),(65,'65° : Islande'))):
    n=f'mv-lat{la}'; x=MG+k*92; f=p.image(n,x,125,86,72,coupe=(-405,-215,405,515)); angle(p,f,proj(n,m.pose24(la,0)['monture']),la,22,-10,350); p.t(x+43,200,l,12,ENCRE,'g','c')
# ------------------------------------------------------------------ 3 five blocks, four movements
p=Page(d,'Cinq blocs, quatre mouvements','Chaque bloc porte le suivant. Quand un bloc tourne, tout ce qu\'il porte tourne avec lui.'); f=p.image('mv-blocs',MG+2,38,118,152,al='l'); G=m.pose24(48,0)['monture']; Z0=m.pose24(48,0)['b3']; n='mv-blocs'
def ligne(o,a,l0,l1,M,c):
    g=proj(n,M); a=np.array(a,float); A_,B_=[f(*g(np.array(o)+a*l)) for l in(l0,l1)]; p.trait([A_,B_],BLANC,1.3); p.trait([A_,B_],c,.55,'[6 2.5 1.5 2.5] 0')
def tour(o,a,r,g0,g1,M,c,e=1.25,deux=True): g=proj(n,M); p.fleche([f(*g(q)) for q in arc(o,a,r,g0,g1,72)],c,e,deux)
def numero(q,M,c,k): a=f(*proj(n,M)(q)); p.p.draw_circle((a[0]*MM,a[1]*MM),4.*MM,color=None,fill=BLANC); pastille(p,*a,k,c,3.4)
ligne((0,0,70),(1,0,0),-352,-215,G,DE); tour((-285,0,70),(1,0,0),36,20,325,G,DE); numero((-372,0,70),G,DE,5)
ligne((0,0,0),(0,0,1),158,300,G,AD); tour((0,0,245),(0,0,1),36,-40,265,G,AD); numero((0,0,318),G,AD,4)
ligne((0,14,62.5),(1,0,0),64,128,Z0,LA); tour((98,14,62.5),(1,0,0),22,30,320,Z0,LA); numero((141,14,62.5),Z0,LA,3)
tour((0,0,14),(0,0,1),112,198,268,None,AZ); numero((117,22,14),None,AZ,2); numero((6,-104,-3),None,FIXE,1)
x=142; y=42
for i,(a,c,b,q,w) in enumerate((('Plaque fixe',FIXE,'Vissée sur le trépied, posé face au nord. Elle ne bouge jamais.','',''),('Plateau (azimut)',AZ,'Il corrige la direction, de 8° au plus vers la gauche ou la droite.','À la main, un volant','roue verte, en début de nuit'),('Berceau (latitude)',LA,'Il incline l\'ensemble, de 20 à 65°, pour viser le pôle céleste.','À la main, un volant','roue bleue, en début de nuit'),('Axe AD',AD,'Il tourne autour de la ligne qui vise le pôle. C\'est lui qui suit les étoiles.','Un moteur','pendant l\'observation'),('Axe DEC (déclinaison)',DE,'Il fait tourner la platine et le télescope. Avec l\'axe AD, il vise une autre étoile.','Un moteur','à chaque nouvelle cible'))):
    p.rect(x,y,W-MG-x,26,CLAIR(c,.9)); p.rect(x,y,2.4,26,c,r=0); pastille(p,x+10,y+8.4,i+1,c,4.2); p.t(x+17,y+10,a,15.5,c,'g'); p.para(x+17,y+16,73 if q else 118,b,11.2,inter=1.22)
    if q: p.t(x+94,y+10,q,11.5,ENCRE,'g'); p.t(x+94,y+15.2,w,10.2,GRIS)
    y+=28.6
p.t(x,y+4,'Ici, la base porte ses deux moteurs, en option : ils font tourner les volants pour vous.',10.5,GRIS)
# ------------------------------------------------------------------ 4 the base: two wheels, two screws
JF=H1('#9A7400')
p=Page(d,'La base : deux volants, deux vis','Le volant est la roue que l\'on tourne à la main. Un tour fait avancer la vis de 1 mm et change la visée de deux tiers de degré environ.')
p.t(MG,39,'Latitude : comme un cric',15,LA,'g'); f=p.image('mv-visalt',MG+4,41,84,70); b=f.boite
etiquettes(p,'mv-visalt',f,[(('page',78,46),'Berceau','il porte la monture','d',LA),(tuple(np.add(cible('mv-visalt','b7/.*H16'),(-3.5,12))),'Vis','elle monte ou descend','d',JF),('b5/.*B05','Traverse','elle retient l\'écrou','d',LA),('b6/.*P01','Volant et écrou','ils tournent ensemble','d',JF)],0,MG+91,42,110,10,34,10.5)
x=144; pas=47
for k,(la,l) in enumerate(((20,'20° : vis longue'),(48,'48°'),(65,'65° : vis courte'))): n=f'mv-blat{la}'; f=p.image(n,x+k*pas,44,42,46,coupe=(-130,-8,70,168)); angle(p,f,proj(n,m.pose24(la,0)['monture']),la,7.2,-30,42,.62); p.t(x+k*pas+21,95,l,11.5,LA,'g','c')
p.t(x+1,40,'axe AD',10,AD,'g'); p.trait([(x+14.5,38.8),(x+21,38.8)],AD,.5,'[6 2.5 1.5 2.5] 0'); p.pointe((x+14,38.8),(x+21,38.8),AD,2.6,1.)
p.para(x,101,W-MG-x,'Vous tournez le volant. L\'écrou, caché au centre, tourne avec lui, sur place, et la vis monte ou descend. Elle pousse ou tire le **berceau**, qui bascule avec toute la monture. Il faut 67 tours pour aller de 20 à 65°.',11.2)
p.trait([(MG,117),(W-MG,117)],FILET,.3)
p.t(MG,125.5,'Azimut : comme un étau',15,AZ,'g'); f=p.image('mv-visaz',MG+4,127,84,62)
etiquettes(p,'mv-visaz',f,[('b3v/.*P02','Volant et vis','ils tournent ensemble','d',JF),('b2/.*P07','Écrou','sous ce cache, il reste sur la plaque fixe','d',FIXE),('b1/.*B01','Plaque fixe','vissée sur le trépied','d',FIXE)],0,MG+91,131,189,10,34,10.5)
for k,(q,l) in enumerate((('g','8° vers la gauche'),('m','au milieu'),('d','8° vers la droite'))): p.image(f'mv-az{q}',x+k*pas,121,42,45); p.t(x+k*pas+21,170.5,l,11,AZ,'g','c')
p.para(x,176.5,W-MG-x,'Vous tournez le volant, et la vis avec lui. L\'écrou est retenu par la plaque fixe : c\'est donc tout le reste qui tourne un peu, à gauche ou à droite, autour du centre. Vue de dessus, le nord en haut : en gris, la plaque fixe ; en vert, ce qui tourne.',11.2)
p.t(MG,200.5,'Des ressorts serrent les pièces en permanence : elles tiennent seules, même pendant le réglage. Une caméra et un logiciel montrent l\'erreur qui reste.',10.8,ENCRE,'g')
# ------------------------------------------------------------------ 5 the two motor axes
p=Page(d,'La monture : deux axes, deux moteurs','Une fois la base réglée, elle ne bouge plus. En couleur, ce qui tourne ; en gris, ce qui reste immobile.')
for r,(c,a,t,k_) in enumerate((('ad','Axe AD : suivre',['Tout ce qui est en orange tourne autour de la ligne qui vise le pôle.','Pour suivre une étoile, il tourne de 15° par heure. Pour aller vers une autre cible, il va jusqu\'à 2° par seconde (1,25° avec les réglages du kit Silence).','Des câbles passent au centre : il ne doit pas faire de tour complet. Le logiciel est prévu pour l\'arrêter avant, mais ce n\'est pas encore essayé. Il n\'y a pas de butée en métal.'],AD),('dec','Axe DEC : choisir',['Seuls la platine et le télescope tournent. Le boîtier ne bouge pas.','Avec les deux axes ensemble, le télescope peut viser presque tout le ciel.','Un peu après que la cible est passée au plus haut, le suivi s\'arrête. On redemande la cible : le télescope est prévu pour passer de l\'autre côté de la monture (pas encore essayé).'],DE))):
    y=35+r*77; p.t(MG,y+6,a,16,k_,'g'); yy=y+13
    for q in t: yy=p.para(MG,yy,82,q,11.1,puce=k_,inter=1.26)+1.2
    for k,s in enumerate('gmd'):
        X=100+k*62; n=f'mv-{c}{s}'; f=p.image(n,X,y,60,61,ech=.1,sol=-45); p.t(X+30,y+72.5,('tourné d\'un côté','au milieu','tourné de l\'autre côté')[k],11,k_,'g','c')
        if n=='mv-adg': g=proj(n,m.pose24(48,0)['monture']); a_,b_=f(*g((0,0,162))),f(*g((0,0,370))); p.t(b_[0]+3,b_[1]+3,'vers le pôle',10,AD,'g'); p.trait([a_,b_],BLANC,1.3); p.fleche([a_,b_],AD,.6,halo=False,tirets='[6 2.5 1.5 2.5] 0')
    if r==0: p.trait([(MG,y+76),(W-MG,y+76)],FILET,.3)
p.rect(MG,190,W-2*MG,11,CLAIR(ROUGE,.9)); p.para(MG+4,197,W-2*MG-6,'**Sans courant,** l\'axe AD a un frein, mais pas l\'axe DEC : le télescope peut basculer. Tenez-le quand vous éteignez, et de l\'allumage jusqu\'au départ du suivi.',11.2,ENCRE)
# ------------------------------------------------------------------ 6 from the motor to the axis
p=Page(d,'Comment un petit moteur fait tourner un gros télescope','Le moteur a peu de force. Une courroie, puis un réducteur, divisent sa vitesse et multiplient sa force. C\'est pareil sur les deux axes.')
VI,MO=H1('#C93A28'),H1('#A87C00'); f=p.image('mv-moteur',MG+50,36,116,101)
etiquettes(p,'mv-moteur',f,[('Silence : Moteur','Moteur','il avance par petits pas : 400 pour un tour','d',VI),('ad23/C02','Petite roue','20 dents','d',VI),('C06 Réducteur AD, corps','Réducteur','il divise la vitesse par 100','d',FIXE),('frein/C15','Frein','sur l\'axe AD seulement : sans courant, il bloque la courroie','g',ENCRE),('C04','Courroie','elle a des dents : elle ne glisse pas','g',ENCRE),('A12','Grande roue','70 dents','g',MO),('ad23/C06.*onde','Axe de la grande roue','il traverse le réducteur et tourne avec elle','g',MO)],MG,MG+170,38,99,46,72,11.5)
encadre(p,MG+170,103.5,W-2*MG-170,'Et qu\'est-ce qui reste immobile ?','Sur l\'axe AD, la sortie du réducteur, pas dessinée ici, est vissée au pied : c\'est le boîtier, avec son moteur, qui tourne autour. Sur l\'axe DEC, le boîtier ne bouge pas : la sortie fait tourner la platine.',AD,10.6,4)
y=161.5; x1=40; xg=118; r1,r2=5.2,18.2; p.rect(MG,140,W-2*MG,53,PALE); s_=(r2-r1)/(xg-x1); a=math.asin(s_)       # diagram: wheels at their true ratio, the belt goes round them
rb=.35; P=[(x1+(r1+rb)*math.cos(t),y-(r1+rb)*math.sin(t)) for t in np.linspace(math.pi/2+a,3*math.pi/2-a,30)]+[(xg+(r2+rb)*math.cos(t),y-(r2+rb)*math.sin(t)) for t in np.linspace(-math.pi/2-a,math.pi/2+a,60)]; p.trait(P,ENCRE,1.1,ferme=True)
def roue(x,y,r,dents,col):
    P=[]
    for i in range(dents*4): t=2*math.pi*i/(dents*4); q=r+(.3 if i%4 in(1,2) else -.35); P.append((x+q*math.cos(t),y+q*math.sin(t)))
    p.p.draw_polyline([(u*MM,v*MM) for u,v in P],color=col,fill=CLAIR(col,.35),width=.2*MM,closePath=True); p.p.draw_circle((x*MM,y*MM),1.1*MM,color=None,fill=BLANC)
roue(x1,y,r1,20,VI); roue(xg,y,r2,70,MO)
p.fleche([(xg+r2+4,y),(188,y)],MO,1.6,halo=False); p.rect(192,y-16,34,32,CLAIR(FIXE,.55),FIXE,.5); p.t(209,y-3,'réducteur',12,ENCRE,'g','c'); p.t(209,y+4,'÷ 100',17,ENCRE,'g','c'); p.fleche([(229,y),(239,y)],FIXE,1.6,halo=False)
p.t(x1,y+26.5,'350 tours du moteur',13,VI,'g','c'); p.t(xg,y+26.5,'100 tours de la grande roue',13,MO,'g','c'); p.t(W-MG-23,y-.5,'1 tour',21,AD,'g','c'); p.t(W-MG-23,y+6.5,'de l\'axe',13,AD,'g','c'); p.t(79,y-1.5,'courroie',11,GRIS,al='c'); p.t(79,y+3.5,'÷ 3,5',14,ENCRE,'g','c')
p.t(MG,200,'Pour suivre une étoile, le moteur fait un tour en 4 minutes environ, et la grande roue en 14 minutes environ. Le télescope, lui, semble immobile.',11.5,ENCRE)
# ------------------------------------------------------------------ 7 exploded view of the mount
KIT={'Alimentation':H1('#B8261F'),'Platine':H1('#1F4FA8'),'Silence':H1('#1F7A35'),'Home':H1('#7A2FA0'),'Contrepoids':H1('#A66F00'),'Base polaire':H1('#0B6B6B')}
p=Page(d,'La monture, démontée','Une couleur par kit : rouge Alimentation, bleu Platine, vert Silence, violet Home, jaune Contrepoids. La base est page 8.'); f=p.image('mv-eclate',MG+49,34,170,152)
etiquettes(p,'mv-eclate',f,[('C14|A05','Couvercle et poignée','','g'),('elec/PCB01','Électronique','la carte qui commande tout, et le GPS','g'),('capt_dec/Home : Support','Capteurs · kit Home','un par axe, ici sur l\'axe DEC','g',KIT['Home']),('dec/C06','Axe DEC','son réducteur, derrière lui son moteur','g'),('plat22/Platine : Platine','Platine · kit Platine','elle serre le télescope et donne du courant à la caméra','g',KIT['Platine']),('chassis/A02','Châssis','deux plaques épaisses, à angle droit','g'),('pied24/Alimentation : Toit|pied24/Alimentation : Capot','Prise · kit Alimentation','l\'arrivée du 12 V, avec son fusible','g',KIT['Alimentation']),
 (tuple(np.add(cible('mv-eclate','ferm26/Contrepoids : Contrepoids'),(-5,62))),'Contrepoids de 5 kg','kit Contrepoids, 5 kg au plus','d',KIT['Contrepoids']),('ferm26/Contrepoids : Plaque','Plaque · kit Contrepoids','elle porte le contrepoids','d',KIT['Contrepoids']),('ad23/Silence : Moteur','Moteur AD · kit Silence','un autre modèle, en option','d',KIT['Silence']),('ad23/C06 Réducteur AD, corps','Axe AD','son réducteur, et la grande roue au-dessus','d'),('pied24/Alimentation : Bride','Bride · kit Alimentation','le pied de la monture, vissé sur la base : il ne tourne pas','d',KIT['Alimentation'])],MG,W-MG-47,34,188,46,47,10.8)
q=f(*cible('mv-eclate','fus21/Alimentation : Berceau')); xf,yf=q[0]+3,49; p.trait([(xf+6,yf+7),q],BLANC,1.1); p.trait([(xf+6,yf+7),q],GRIS,.3); p.p.draw_circle((q[0]*MM,q[1]*MM),1.*MM,color=BLANC,fill=KIT['Alimentation'],width=.25*MM); p.t(xf,yf,'Fusibles · kit Alimentation',10.8,KIT['Alimentation'],'g'); p.t(xf,yf+4.3,'platine et monture',9.6,GRIS)
p.t(MG,200,'La monture est dessinée droite ; sur la base, elle penche vers le pôle. Les vis, les câbles et la feuille du kit Silence ne sont pas montrés.',10.5,GRIS)
# ------------------------------------------------------------------ 8 exploded view of the base
p=Page(d,'La base polaire, démontée','En vert foncé : le métal taillé en atelier. En turquoise : les pièces imprimées en 3D. En noir, en gris et en bronze : ce qui s\'achète.'); f=p.image('base',MG+52,36,166,152)
etiquettes(p,'base',f,[('b4/Polaire B04','Berceau','il bascule et porte la monture','d'),('b7/Polaire B07','Vis de latitude','accrochée au berceau par ce cylindre','d'),('bk3/Polaire K01','Moteur de latitude','en option','d'),('b5/Polaire B05','Traverse','elle tient le volant et son écrou','d'),('b6/Polaire P01|b6/Polaire B06','Volant de latitude','il fait monter ou descendre la vis','d'),('bk4/Polaire K09 Fin de course AZ-, ','Interrupteurs','avec les moteurs : prévus pour les arrêter avant la butée','d'),('b2/Polaire P07','Écrou d\'azimut','sous ce cache','d'),('b1/Polaire B01','Plaque fixe','vissée sur le trépied','d'),
 ('bk5/Polaire P18','Aiguille','elle montre la latitude','g'),(('page',113.5,117.5),'Plateau et joues','ils tournent sur la plaque fixe ; les joues tiennent le berceau','g'),('b3/Polaire P10','Échelle','papier à coller, un trait par degré, pour le premier réglage','g'),('bk1/Polaire K01','Moteur d\'azimut','en option. « ALT » : repère d\'un interrupteur','g'),('b3v/Polaire P02','Volant d\'azimut','il oriente la monture, un peu à gauche ou à droite','g')],MG,W-MG-48,36,192,50,48,10.8)
p.t(MG,200,'La base pèse environ 3 kg et relève la monture de 11 cm environ. On peut la construire sans moteurs. Leur boîtier de commande n\'est pas montré.',10.5,GRIS)
# ------------------------------------------------------------------ 9 the kits
p=Page(d,'Cinq kits et une base, chacun pour un problème','Vous gardez votre monture v2.0 et vous ne changez que quelques pièces. Prenez seulement les kits qui vous sont utiles.')
C=[('Alimentation','bride et fusibles','p21','La prise électrique d\'origine est petite, et rien ne protège l\'électronique à l\'entrée.','Une nouvelle bride en métal, une prise plus solide et trois fusibles. Les fils passent dans un tube.','Seul ou avec les autres'),
 ('Platine','prises 12 V et USB-C','p22','Une seule prise 12 V pour la caméra et les accessoires, et des fils qui frottent.','Une platine plus longue, trois prises 12 V et une prise USB-C.','De préférence avec le kit Alimentation'),
 ('Silence','moins de bruit','p23','La monture siffle quand elle va vite d\'une cible à l\'autre.','Des réglages gratuits : le sifflement devrait disparaître. En échange, elle va moins vite. En option : un autre moteur, et une feuille qui amortit le bruit.','Seul ou avec les autres'),
 ('Base polaire','viser le pôle','base-3d','Il faut un support qui incline la monture et vise le pôle céleste avec précision.','Deux volants, deux vis fines, et des ressorts qui tiennent la position. Moteurs en option.','Seul ou avec les autres, sans ouvrir la monture'),
 ('Home','retour au départ','p25','Au démarrage, la position de départ se règle à l\'œil.','Un petit capteur de lumière par axe : la monture retrouve seule cette position.','**Demande les kits Alimentation et Platine**'),
 ('Contrepoids','moins d\'effort','p26','Le télescope pend d\'un côté : le moteur et le frein doivent le retenir.','Un poids de l\'autre côté, comme sur une balançoire. Bien réglé, il divise par deux environ l\'effort sur l\'axe AD.','Vérifier qu\'il ne touche pas la base motorisée')]
w,h=(W-2*MG-8)/3,77
for i,(k,t,im,a,b,q) in enumerate(C):
    x,y=MG+i%3*(w+4),35+i//3*(h+4); c=KIT[k]; p.rect(x,y,w,h,BLANC,FILET,.35); p.rect(x,y,w,11,CLAIR(c,.86)); p.t(x+4,y+7.6,k,14,c,'g'); p.t(x+4+larg(k,14,'g')+3,y+7.6,t,11.5,ENCRE); p.image(im,x+2,y+13,36,52); xx=x+40; l=w-42.5
    p.t(xx,y+17,'Le problème',9.8,c,'g'); yy=p.para(xx,y+21.4,l,a,10.3,inter=1.2); p.t(xx,yy+2.2,'La solution',9.8,c,'g'); p.para(xx,yy+6.6,l,b,10.3,inter=1.2); p.trait([(x+4,y+h-9),(x+w-4,y+h-9)],FILET,.3); p.para(x+4,y+h-3.4,w-8,q,10.5,c)
p.para(MG,200,W-2*MG,'**Aucun kit ne permet de monter un télescope plus lourd** (limite : page 10), pas même le contrepoids. Tous sont calculés, jamais fabriqués ni essayés.',11.4,ROUGE)
# ------------------------------------------------------------------ 10 before starting
p=Page(d,'Avant de se lancer'); y=32; p.t(MG,y,'Dans quel ordre ?',15,AD,'g'); O=[('Silence','les réglages','gratuits, réversibles'),('Alimentation + Platine','le même jour','on ouvre la monture une fois'),('Home','les capteurs','après les deux précédents'),('Contrepoids','le contrepoids','se monte en dernier')]; x=MG; bw=48
for i,(a,b,c) in enumerate(O):
    k=KIT[a.split(' + ')[0]]; p.rect(x,y+4,bw,21,CLAIR(k,.86))
    if i==1: p.rect(x+bw/2,y+4,bw/2,21,CLAIR(KIT['Platine'],.86)); p.rect(x+bw/2-3,y+4,5,21,CLAIR(KIT['Platine'],.86),r=0); l=larg(a,11.5,'g'); q=x+bw/2-l/2; q+=p.t(q,y+11,'Alimentation',11.5,k,'g'); q+=p.t(q,y+11,' + ',11.5,GRIS,'g'); p.t(q,y+11,'Platine',11.5,KIT['Platine'],'g')
    else: p.t(x+bw/2,y+11,a,14,k,'g','c')
    p.t(x+bw/2,y+16.2,b,11,ENCRE,al='c'); p.t(x+bw/2,y+21.2,c,9.8,GRIS,al='c')
    if i<3: p.fleche([(x+bw+1.6,y+14.5),(x+bw+6.6,y+14.5)],GRIS,.9,halo=False)
    x+=bw+8.5
p.rect(x+3,y+4,W-MG-x-3,21,CLAIR(KIT['Base polaire'],.86)); q=(x+3+W-MG)/2; p.t(q,y+11,'Base polaire',11.5,KIT['Base polaire'],'g','c'); p.t(q,y+16.2,'à part',11,al='c'); p.t(q,y+21.2,'quand vous voulez',9.8,GRIS,al='c'); p.t(MG,y+32,'Le moteur AD du kit Silence, si vous le prenez, se monte avant le kit Alimentation ou le même jour.',11,GRIS)
lw=133; yb=encadre(p,MG,70,lw,'À ne jamais oublier',['**Le poids.** Télescope et accessoires, sans le contrepoids : 10,7 kg au plus à 48° de latitude, 9,8 kg à 43°, 8,2 kg à 30°, 7,5 kg à 20°. C\'est un calcul, pour un centre de gravité à 20 cm au plus de la platine. Essayez d\'abord le frein, sans télescope : voir le guide de montage de la v2.0, étape 18.','**La main sur le télescope** quand on éteint, et de l\'allumage jusqu\'au départ du suivi : l\'axe DEC n\'a pas de frein, et celui de l\'axe AD s\'ouvre un instant à l\'allumage.','**Le contrepoids d\'abord, le télescope ensuite.** Pour démonter, l\'inverse.','**Un trépied large et lourd.** Le télescope pend d\'un côté : un trépied léger peut se renverser.','**12 V seulement,** avec un fusible près de la batterie.','**Un contrôle par une personne qualifiée :** le câblage 12 V et les pièces qui portent la charge, avant de les fabriquer et de les utiliser.'],ROUGE,11.8,5)
x=MG+lw+8; p.t(x,78.5,'Les mots à connaître',15,LA,'g'); y=86.5
for a,b in(('**AD** (ascension droite)','l\'axe qui vise le pôle et suit les étoiles.'),('**DEC** (déclinaison)','l\'axe qui porte le télescope.'),('**Pôle céleste**','le point du ciel qui ne bouge pas.'),('**Azimut**','la direction sur l\'horizon, à gauche ou à droite.'),('**Latitude**','de 0° à l\'équateur à 90° au pôle Nord.'),('**Volant**','la roue que l\'on tourne à la main.'),('**Berceau**','la pièce de la base qui bascule et porte la monture.'),('**Bride**','la pièce ronde qui relie la monture à la base.'),('**Boîtier**','la caisse en métal, avec moteurs et électronique.'),('**Platine**','la pièce qui serre la barre fixée sous le télescope.'),('**Réducteur**','il ralentit la rotation et augmente la force.'),('**Position de départ** (« home »)','télescope au-dessus, vers le pôle.')): y=p.para(x,y,W-MG-x,f'{a} : {b}',11.6,inter=1.24)+2.6
p.t(MG,200,'Pour aller plus loin : le dossier mécanique complet (plans cotés et vues éclatées) et les guides de montage de chaque kit.',10.5,GRIS)
# ------------------------------------------------------------------ foot of the pages
for i,g in enumerate(d):
    [g.insert_font(k,fontbuffer=v) for k,v in FB.items()]
    t=f'HEMY · Comprendre la monture · {DATE} · licence GPL-3.0'; g.insert_text((MG*MM,(H-3.2)*MM),t,fontsize=8,fontname='n',color=GRIS); t=f'{i+1} / {len(d)}'; g.insert_text(((W-MG-larg(t,8))*MM,(H-3.2)*MM),t,fontsize=8,fontname='n',color=GRIS)
d.set_toc([[1,t,i+1] for i,t in enumerate(('HEMY en un coup d\'œil','Le ciel tourne','Cinq blocs, quatre mouvements','La base : deux volants, deux vis','La monture : deux axes','Du moteur au télescope','La monture démontée','La base démontée','Les kits','Avant de se lancer'))]); d.set_metadata(dict(title='HEMY : comprendre la monture',subject='Vue éclatée et mouvements de la monture HEMY et de sa base',creator='FreeCAD + comprendre.py',producer='PyMuPDF'))
d.subset_fonts(); d.save(SORTIE,garbage=4,deflate=True,use_objstms=1); print(f'{len(d)} pages, {os.path.getsize(SORTIE)/1e6:.1f} Mo')
