"""Assembly drawings: coloured exploded view, balloons, parts list. The pictures come first (ensembles/rendu.sh folder scene,...).
RENDUS=folder fais.sh ensembles:pied,ad"""
import json, sys
from mep import *
sys.path.insert(0,os.path.join(ICI,'ensembles')); import scenes as SC
import v20, kits, kits2, v24, v24p, monture
SE=monture.se()
RENDUS=os.environ.get('RENDUS','/tmp/hemy-rendus')+'/'
ETATS={'2':'VERSION 2.0','2.1':'CALCULÉ, JAMAIS FABRIQUÉ NI ESSAYÉ','2.4':v24.ETAT}
# file of a part -> number of its drawing
REF={}
for M,pre in((v20,'HEMY2-'),(kits,'HEMY'),(kits2,'HEMY')):
    for r,t in M.P.items(): REF[('Kit v'+r.split('-')[0]+'/HEMY'+r.split('-')[0]+' - '+t[1]) if pre=='HEMY' else t[1][:-6] if t[1].endswith('.FCStd') else t[1]]=pre+r
for r,t in v24.M.items(): REF['Kit v2.4/HEMY2.4 - '+t[0]]='HEMY2.4-'+r
for r,t in v24p.P.items(): REF['Kit v2.4/HEMY2.4 - '+t[1]]='HEMY2.4-'+r
json.dump(REF,open(RENDUS+'ref.json','w'),ensure_ascii=False)      # for dossier.py
class PlanE(Plan):
    """drawing file without a model of its own"""
    def __init__(s,modele,sortie):
        s.modele=modele; s.nom=os.path.basename(sortie); s.out=sortie+'.FCStd'; s.pdf=sortie+'.pdf'; os.makedirs(os.path.dirname(s.out),exist_ok=True)
        for q in (s.out,s.pdf):
            if os.path.exists(q): os.remove(q)
        s.doc=A.newDocument('Plan'); s.doc.Label=s.nom; s.doc.saveAs(s.out); s.F=[]; s.pb=[]; s.sh=None
def coupe_label(t):
    """label of the model -> (reference, name, use)"""
    t=re.sub(r' - série$','',re.sub(r' ?\(×\d+\)','',t)); t=re.sub(r'^v2\.\d ','',t); m=re.match(r'^((?:[ABCSHKP]|PCB)\d+[EWab]?) (.*)$',t); r,t=(m[1],m[2]) if m else ('',t); m=re.match(r'^(.*?) - (.*)$',t); return r,*((m[1],m[2]) if m and not t.startswith('Kit') else (t,''))
def etale(L,pas,a,b):
    """places along a line, at least `pas` apart, as near as possible to the wanted ones, between a and b"""
    L=sorted(L,key=lambda q:q[0]); B=[]
    for v,k in L:
        B.append([v,1,[k]])
        while len(B)>1 and B[-2][0]+(B[-2][1]+B[-1][1])/2*pas>B[-1][0]: q=B.pop(); p=B.pop(); n=p[1]+q[1]; B.append([(p[0]*p[1]+q[0]*q[1])/n,n,p[2]+q[2]])
    out={}
    for c,n,ks in B:
        for i,k in enumerate(ks): out[k]=c+(i-(n-1)/2)*pas
    K=[k for _,_,ks in B for k in ks]
    for i,k in enumerate(K): out[k]=max(out[k],a+i*pas)
    for i,k in enumerate(reversed(K)): out[k]=min(out[k],b-i*pas)
    return out
def lignes(sc,J,num):
    """rows of the parts list, with the point of each one in the picture"""
    D={}
    for p in J['pieces']:
        if re.search(r'Fins? de course.* - (bornes|levier|borne coupée|galets)',p['label']): continue      # pieces of a bought switch
        k=(p['se'],p['label']) if not sc.get('par_se') else num.get(p['se'],p['se'])
        d=D.setdefault(k,dict(p,qte=0,pts=[])); d['qte']=max(d['qte'],p['qte']) if re.search(r'\(×\d+\)',p['label']) else d['qte']+1
        if 'x' in p: d['pts'].append((p.get('sur',0),p['x'],p['y']))
    return D
def bulle(f,a,c,t,r=3.7):
    """line from the part to a numbered circle"""
    n=math.hypot(c[0]-a[0],c[1]-a[1]) or 1; e=(c[0]-(c[0]-a[0])/n*r,c[1]-(c[1]-a[1])/n*r); x0,x1,y0,y1=min(a[0],c[0]-r)-1.5,max(a[0],c[0]+r)+1.5,min(a[1],c[1]-r)-1.5,max(a[1],c[1]+r)+1.5; P=lambda q:(q[0]-x0,y1-q[1]); (ax,ay),(cx,cy),(ex,ey)=P(a),P(c),P(e)
    f.svg((x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0,f'<path d="M{ax:.2f} {ay:.2f}L{ex:.2f} {ey:.2f}" stroke="#fff" stroke-width=".55" fill="none"/><path d="M{ax:.2f} {ay:.2f}L{ex:.2f} {ey:.2f}" stroke="#000" stroke-width=".2" fill="none"/><circle cx="{ax:.2f}" cy="{ay:.2f}" r=".8" fill="#000" stroke="#fff" stroke-width=".25"/><circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r}" fill="#fff" stroke="#000" stroke-width=".3"/><text x="{cx:.2f}" y="{cy+1.15:.2f}" font-family="osifont" font-size="{3.3 if len(str(t))<3 else 2.8}" text-anchor="middle">{t}</text>',f'Bulle {t}')
def image(f,nom,x,y,l,h,lab):
    o=f.add('DrawViewImage','Image',lab); o.ImageFile=RENDUS+nom+'.png'; o.Width=l; o.Height=h; from PySide import QtGui; q=QtGui.QImage(RENDUS+nom+'.png'); o.ScaleType='Custom'; o.Scale=l/(q.width()/10.); o.X=x; o.Y=y; return o
TETE=['N°','Nb','Référence','Désignation','Pour']
def nomenclature(L):
    T=[]
    for i,(k,d) in enumerate(L,1):
        r,n,u=coupe_label(d['label'])
        if re.match('Rondelles (ressort|de réglage)',n): u=(u+' ' if u else '')+'(paquet : voir le guide)'
        if re.match(r'P\d',r) and d['fichier'].startswith('Kit v2.4'): r='HEMY2.4-'+r
        T.append([i,d['qte'],REF.get(d['fichier'],'HEMY2-'+r if r[:1] in 'AB' and r and d['fichier'].startswith('HEMY2 ') else r or '–'),n[:60],(u[:52]+(' (caché ici)' if u else 'caché sur cette vue')) if not d['pts'] else u[:52]])
    return T
def largeur(T,tete,h): return sum(max(larg(str(r[i]),h)*(1.06 if not j else 1) for j,r in enumerate([tete]+T))+3.4 for i in range(len(tete)))
def fichier(k):
    if k in('cables','v20-eclate'): return 'HEMY v2.0 - Monture complete.FCStd'
    if SC.S[k].get('visibles'): return 'HEMY v2.0 + kits - Monture complete.FCStd'
    if k=='base': return 'HEMY v2.4 - Base polaire.FCStd'
    a=SC.S[k]['se'][0]; return SE[a if isinstance(a,str) else a[0]]['file']+'.FCStd'
def eclate(k):
    sc=SC.S[k]; J=json.load(open(RENDUS+k+'.json')); W,H=J['W'],J['H']; kit=sc.get('kit','2'); d='v2.0' if kit=='2' else 'Kit v'+kit
    p=PlanE(fichier(k),RACINE+f'Plans/{d}/{sc["ref"].split("-",1)[1]} - {sc["titre"]}'.replace("'",'’')); num=sc.get('num',{}); D=lignes(sc,J,num); L=list(D.items())
    if sc.get('par_se'): L=sorted(L,key=lambda q:str(q[0])); tit,tete,T='SOUS-ENSEMBLES',['N°','Sous-ensemble','Plan'],[[a,*sc['se_nom'][a]] for a,_ in L]; ht,lt=2.8,5.4
    else: tit,tete,T='NOMENCLATURE',TETE,nomenclature(L); ht,lt=2.4,4.4
    n=len(L); lw=largeur(T,tete,ht)+4; hh=(n+1)*lt+6; best=None; notes=sc.get('notes',[]); asm=J.get('asm')
    # two ways to share the sheet: picture on the left of the list, or above it
    for fmt,(FW,FH) in (('A3',(420,297)),('A2',(594,420))):
        for mode in('gauche','haut'):
            c=max(lw,150 if notes else 0) if mode=='gauche' else lw
            if mode=='gauche' and hh+(len(notes)*9+8 if notes else 0)>FH-20-52: continue
            if mode=='haut' and lw>FW-25-184: continue
            gw,gh=(FW-25-c-6,FH-26) if mode=='gauche' else (FW-25,FH-20-max(hh+4,52+(13+6.2*len(notes) if notes else 0))-6); m=30
            if mode=='gauche' and gw>FW-25-184-4: gw=max(FW-25-184-4,gw if gw/W*H<FH-90 else 0)
            e=min((gw-(m if mode=='gauche' else 6))/W,(gh-(m if mode=='haut' else 6))/H)*(1 if fmt=='A3' else .62)
            if best is None or e>best[0]*1.001: best=(e,fmt,mode,gw,gh,FW,FH,c)
        if best and sc.get('fmt')!='A2' and n<=40: break
    e,fmt,mode,gw,gh,FW,FH,c=best; e=min(e if fmt=='A3' else e/.62,sc.get('emax',2.6))
    f=p.feuille(sc['ref'],sc['titre'].upper(),'voir la nomenclature','–',fmt,'',tol='–',etat=sc.get('etat',ETATS.get(kit,ETATS['2.1'])),masse=0,notes=notes,projet='HEMY v2.0' if kit=='2' else 'HEMY v'+kit)
    x0,y1=15,FH-10; cx,cy=x0+gw/2,y1-gh/2; l,h=W*e,H*e; image(f,k,cx,cy,l,h,'Image - '+sc['titre'].lower()); f.zones.append((cx-l/2,cy-h/2,cx+l/2,cy+h/2)); X=lambda q:(cx-l/2+q[1]*e,cy-h/2+q[2]*e)
    pts={i:max(d['pts'],default=None) for i,(q,d) in enumerate(L,1)}; q={i:X(a) for i,a in pts.items() if a}
    for i,a in pts.items():
        if a is None: p.pb.append(f'pas de bulle : {L[i-1][1]["label"]}')
    horiz=mode=='gauche'; c0=0 if horiz else 1; o=1-c0; cotes=[[],[]]
    for r,i in enumerate(sorted(q,key=lambda i:q[i][c0])): cotes[0 if r<len(q)/2 else 1].append(i)
    for s_,K in enumerate(cotes):
        lim=(cx-l/2-8,cx+l/2+8) if horiz else (cy-h/2-8,cy+h/2+8); fixe=max(lim[0],x0+6 if horiz else y1-gh+3) if s_==0 else min(lim[1],x0+gw-5 if horiz else y1-6); a,b=(y1-gh+6,y1-6) if horiz else (x0+6,x0+gw-6); pas=min(9.5,(b-a)/max(1,len(K)-1)) if K else 9
        for i,v in etale([(q[i][o],i) for i in K],pas,a,b).items(): bulle(f,q[i],(fixe,v) if horiz else (v,fixe),L[i-1][0] if sc.get('par_se') else i)
    tx,ty=(FW-10-c,FH-14) if mode=='gauche' else (20,y1-gh-4); r,b=f.tableau(tx,ty,tit,tete,T,h=ht,ligne=lt)
    if notes: yn=f.notes(tx,b-6,c-4) if mode=='gauche' else f.notes(FW-188,y1-gh-4,174)
    if asm:         # small picture of the parts put together, where there is room
        if mode=='gauche': zx0,zx1,zy0,zy1=tx,FW-12,60,(yn if notes else b)-9
        else: zx0,zx1,zy0,zy1=r+6,FW-192,12,y1-gh-10
        w_,h_=asm; ea=min((zx1-zx0)/w_,(zy1-zy0)/h_,e*.8)
        if min(zx1-zx0,zy1-zy0)>28: xa,ya=(zx0+zx1)/2,(zy0+zy1)/2; image(f,k+'-asm',xa,ya,w_*ea,h_*ea,'Image - assemblé'); f.zones.append((xa-w_*ea/2,ya-h_*ea/2,xa+w_*ea/2,ya+h_*ea/2)); f.texte(xa,min(zy1+4,ya+h_*ea/2+3),'ASSEMBLÉ',2.6,gras=True)
    return p
def cote(f,a,b,d,axe,txt,h=3.2):
    """dimension between two points of the paper; axe 0 = horizontal line at height d, 1 = vertical line at x = d"""
    P=lambda q:q if axe==0 else (q[1],q[0]); (a0,a1),(b0,b1)=P(a),P(b); x0,x1=min(a0,b0),max(a0,b0); lo,hi=min(a1,b1,d)-6,max(a1,b1,d)+6; w,hh=x1-x0+8,hi-lo; X=lambda u:u-x0+4; Y=lambda v:hi-v
    S=''.join(f'M{X(u):.2f} {Y(v+(1 if d>v else -1)):.2f}L{X(u):.2f} {Y(d+(1.5 if d>v else -1.5)):.2f}' for u,v in((a0,a1),(b0,b1)))+f'M{X(x0):.2f} {Y(d):.2f}L{X(x1):.2f} {Y(d):.2f}'; F=''.join(f'<path d="M{X(u):.2f} {Y(d):.2f}l{s*2.6:.2f} .45l0 -.9z" fill="#000"/>' for u,s in((x0,1),(x1,-1)))
    if axe==0: f.svg((x0+x1)/2,(lo+hi)/2,w,hh,f'<path d="{S}" stroke="#000" stroke-width=".2" fill="none"/>{F}','Cote '+txt); f.texte((x0+x1)/2,d+2.4,txt,h)
    else:
        c=lambda u,v:(v-lo,x1+4-u)
        p=lambda u,v:'%.2f %.2f'%c(u,v); S=''.join(f'M{p(u,v+(1 if d>v else -1))}L{p(u,d+(1.5 if d>v else -1.5))}' for u,v in((a0,a1),(b0,b1)))+f'M{p(x0,d)}L{p(x1,d)}'; F=''.join(f'<path d="M{p(u,d)}L{p(u+s*2.6,d+.45)}L{p(u+s*2.6,d-.45)}z" fill="#000"/>' for u,s in((x0,1),(x1,-1)))
        f.svg((lo+hi)/2,(x0+x1)/2,hh,w,f'<path d="{S}" stroke="#000" stroke-width=".2" fill="none"/>{F}','Cote '+txt); f.texte(d-2-larg(txt,h)/2,(x0+x1)/2,txt,h)
GEN=dict(v20=dict(ref='HEMY2-G',titre='Vue générale et encombrement',vues='v20',d3=['v20-d3','v20-a3'],kit='2',ech=1.,sans='Câble',table=('CARACTÉRISTIQUES',['Élément','Valeur'],[['Réduction AD et DEC','350:1'],['Vitesse de pointage','5°/s'],['Alimentation','12 V, 3 A'],['Liaisons','USB-C, Wi-Fi, Bluetooth'],['Électronique','TeenAstro']]),notes=['Position home : axe AD vertical, axe DEC horizontal.','Encombrement mesuré sur l\'assemblage FreeCAD, molettes, poignée et têtes de vis comprises.','Caractéristiques : reprises du plan HEMY2-MainDrawing.']),
  base=dict(ref='HEMY2.4-G1',titre='Base polaire, encombrement',vues='base',d3=['base-3d','base-main'],kit='2.4',ech=1.,notes=['Dessinée à 48° de latitude, avec le kit moteurs. En dessous : la version à la main.','Réglages : 19,7 à 65,3° en latitude, ±8,29° en azimut.']),
  tout=dict(ref='HEMY2.4-G2',titre='Monture complète, tous les kits',vues='tout',d3=['tout-a','tout-b'],kit='2.4',ech=.4,notes=['Monture v2.0 avec les kits v2.1 à v2.6, sur la base v2.4 à 48° de latitude, en position home.','Encombrement mesuré sur l\'assemblage FreeCAD, contrepoids compris, sans télescope ni trépied.']))
def general(k):
    g=GEN[k]; kit=g['kit']; N=g['vues']; p=PlanE('HEMY v2.0 - Monture complete.FCStd' if k=='v20' else 'HEMY v2.4 - Base polaire.FCStd' if k=='base' else 'HEMY v2.0 + kits + base v2.4 - Monture complete.FCStd',RACINE+f'Plans/{"v2.0" if kit=="2" else "Kit v"+kit}/{g["ref"].split("-",1)[1]} - {g["titre"]}'); FW,FH=594,420; e=g['ech']
    f=p.feuille(g['ref'],g['titre'].upper(),'–','1:1' if e==1 else '1:2,5','A2','',tol='–',etat=ETATS[kit],masse=0,notes=g['notes'],projet='HEMY v2.0' if kit=='2' else 'HEMY v2.4')
    B=[i['b'] for i in SC.monte(SC.S[N+'-droite']) if not re.search('Câble|Fils',i['label'])]; lo=[min(b[r] for b in B) for r in range(3)]; hi=[max(b[r+3] for b in B) for r in range(3)]; J={v:json.load(open(RENDUS+f'{N}-{v}.json')) for v in('droite','avant','haut')}
    x0,y1=44,FH-26; DX,DY,DZ=[(hi[r]-lo[r])*e for r in range(3)]; esp=26
    def pose(v,x,y,u,w):       # (x, y) = place of the model point whose picture coordinates are (u, w)
        j=J[v]; l,h=j['W']*e,j['H']*e; cx=x+(j['u0']-u)*e+l/2; cy=y+(j['w0']-w)*e+h/2; image(f,f'{N}-{v}',cx,cy,l,h,'Image - '+v); f.zones.append((cx-l/2,cy-h/2,cx+l/2,cy+h/2))
    pose('droite',x0,y1,lo[0],hi[2]); xa=x0+DX+esp; pose('avant',xa,y1,-hi[1],hi[2]); yb=y1-DZ-esp; pose('haut',x0,yb,lo[0],hi[1])
    v=lambda q:f'{q/e:.0f}'; cote(f,(x0,y1),(x0+DX,y1),y1+8,0,v(DX)); cote(f,(xa,y1),(xa+DY,y1),y1+8,0,v(DY)); cote(f,(x0,y1-DZ),(x0,y1),x0-10,1,v(DZ)); cote(f,(x0,yb-DY),(x0,yb),x0-10,1,v(DY))
    zx0=xa+DY+16; zx1=FW-14; y=y1+6; hd=(y1+6-66-(len(g['notes'])*9+10)-(34 if g.get('table') else 0))/len(g['d3'])
    for n in g['d3']:
        j=json.load(open(RENDUS+n+'.json')); q=min((zx1-zx0)/j['W'],(hd-4)/j['H']); image(f,n,(zx0+zx1)/2,y-hd/2,j['W']*q,j['H']*q,'Image - '+n); f.zones.append(((zx0+zx1)/2-j['W']*q/2,y-hd/2-j['H']*q/2,(zx0+zx1)/2+j['W']*q/2,y-hd/2+j['H']*q/2)); y-=hd
    if g.get('table'): _,y=f.tableau(FW-188,y,*g['table'],h=2.6,ligne=4.8)
    f.notes(FW-188,y-5,174); return p
def plan(k): return general(k[2:]) if k[:2]=='G-' else eclate(k)
P={k:None for k,s in SC.S.items() if not s.get('seule')}; P.update({'G-'+k:None for k in GEN})
