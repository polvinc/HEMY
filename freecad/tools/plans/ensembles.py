"""Assembly drawings: coloured exploded view, balloons, parts list. The pictures come first (ensembles/rendu.sh folder scene,...).
RENDUS=folder fais.sh ensembles:pied,ad"""
import json, sys
from mep import *
sys.path.insert(0,os.path.join(ICI,'ensembles')); import scenes as SC, reperes as RP, numpy as np
import v20, kits, kits2, base_usinees, base_imprimees, monture, codes
SE=monture.se()
RENDUS=os.environ.get('RENDUS','/tmp/hemy-rendus')+'/'
ETATS={'2':'VERSION 2.0','PW':'CALCULÉ, JAMAIS FABRIQUÉ NI ESSAYÉ','PB':base_usinees.ETAT}
# file of a part -> number of its drawing
REF={}
for M,pre in((v20,'HEMY2-'),(kits,'HEMY-'),(kits2,'HEMY-')):
    for r,t in M.P.items(): REF[codes.modele(r[:2],t[1]) if pre=='HEMY-' else t[1][:-6] if t[1].endswith('.FCStd') else t[1]]=pre+r
for r,t in base_usinees.M.items(): REF['parts/polar-base/HEMY Polar Base - '+t[0]]='HEMY-PB-'+r
for r,t in base_imprimees.P.items(): REF['parts/polar-base/HEMY Polar Base - '+t[1]]='HEMY-PB-'+r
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
    t=re.sub(r' - série$','',re.sub(r' ?\(×\d+\)','',t)); t=re.sub(codes.DEBUT,'',t); m=re.match(r'^((?:[ABCSHKP]|PCB)\d+[EWab]?) (.*)$',t); r,t=(m[1],m[2]) if m else ('',t); m=re.match(r'^(.*?) - (.*)$',t); return r,*((m[1],m[2]) if m else (t,''))
def lignes(k,num):
    """rows of the parts list: key -> dict(label, qte, ..., G = parts of each circle, numbers in the map of zones.py)"""
    sc=SC.S[k]; D={}; reste=[]
    for p in SC.pieces(k):
        if RP.SUITE.search(p['label']): reste.append(p); continue
        c6=not sc.get('par_se') and re.match(r'(C06 Réducteur \w+), (.*)$',re.sub(r' ?\(×\d+\)','',p['label'])); key=(p['se'],c6[1] if c6 else p['label']) if not sc.get('par_se') else num.get(p['se'],p['se'])
        d=D.setdefault(key,dict(p,qte=0,G={},I=[])); d['qte']=1 if c6 else max(d['qte'],p['qte']) if re.search(r'\(×\d+\)',p['label']) else d['qte']+1; d['G'].setdefault(c6[2] if c6 else '',[]).append(p['k']+1); d['I'].append(p)
        if c6: d['label']=c6[1]+" - corps et générateur d'onde"
    for p in reste:         # terminals, lever and roller go with their switch, for the crossings
        t=re.sub(r' - .*','',p['label']); z=[d for d in D.values() if d['label'].startswith(t)] or [d for d in D.values() if 'Fin de course' in d['label'].split(' - ')[0]]
        if z: c=lambda q:[(q['b'][r]+q['b'][r+3])/2+q['dep'][r] for r in range(3)]; min(z,key=lambda d:math.dist(c(d['I'][0]),c(p))).setdefault('avec',[]).append(p['k']+1)
    return D
def bulle(f,a,c,t,r=RP.R,point=.8,cache=False):
    """line from the part to a numbered circle; a hidden part: broken line, hollow point"""
    tr=' stroke-dasharray="1.8 1"' if cache else ''
    n=math.hypot(c[0]-a[0],c[1]-a[1]) or 1; e=(c[0]-(c[0]-a[0])/n*r,c[1]-(c[1]-a[1])/n*r); x0,x1,y0,y1=min(a[0],c[0]-r)-1.5,max(a[0],c[0]+r)+1.5,min(a[1],c[1]-r)-1.5,max(a[1],c[1]+r)+1.5; P=lambda q:(q[0]-x0,y1-q[1]); (ax,ay),(cx,cy),(ex,ey)=P(a),P(c),P(e)
    f.svg((x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0,f'<path d="M{ax:.2f} {ay:.2f}L{ex:.2f} {ey:.2f}" stroke="#fff" stroke-width=".55" fill="none"/><path d="M{ax:.2f} {ay:.2f}L{ex:.2f} {ey:.2f}" stroke="#000" stroke-width=".2" fill="none"{tr}/><circle cx="{ax:.2f}" cy="{ay:.2f}" r="{point:.2f}" fill="{"#fff" if cache else "#000"}" stroke="{"#000" if cache else "#fff"}" stroke-width="{.2 if cache else .25}"/><circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r}" fill="#fff" stroke="#000" stroke-width=".3"/><text x="{cx:.2f}" y="{cy+1.15:.2f}" font-family="osifont" font-size="{3.3 if len(str(t))<3 else 2.8}" text-anchor="middle">{t}</text>',f'Bulle {t}')
def image(f,nom,x,y,l,h,lab):
    o=f.add('DrawViewImage','Image',lab); o.ImageFile=RENDUS+nom+'.png'; o.Width=l; o.Height=h; from PySide import QtGui; q=QtGui.QImage(RENDUS+nom+'.png'); o.ScaleType='Custom'; o.Scale=l/(q.width()/10.); o.X=x; o.Y=y; return o
TETE=['N°','Nb','Référence','Désignation','Pour']
def nomenclature(L):
    T=[]
    for i,(k,d) in enumerate(L,1):
        r,n,u=coupe_label(d['label']); nb=d['qte']; n=SC.singulier(n)
        if re.match('Rondelles ressort|Cales',n): nb=f'{nb} paquet'+'s'*(nb>1); u=(u+', ' if u else '')+'nombre : voir le guide'
        if re.match(r'P\d',r) and d['fichier'].startswith('parts/polar-base/'): r='HEMY-PB-'+r
        n+={'HEMY-PB-B08S':', fendu','HEMY-PB-B06S':', traits de scie'}.get(REF.get(d['fichier']),'')
        T.append([i,nb,REF.get(d['fichier'],'HEMY2-'+r if r[:1] in 'AB' and r and d['fichier'].startswith('parts/mount/') else r or '–'),n[:60],u[:60]])
    vide=not any(r[-1] for r in T); return TETE[:-1] if vide else TETE,[r[:-1] for r in T] if vide else T
def largeur(T,tete,h): return sum(max(larg(str(r[i]),h)*(1.06 if not j else 1) for j,r in enumerate([tete]+T))+3.4 for i in range(len(tete)))
def fichier(k):
    if k in('cables','v20-eclate'): return 'HEMY v2.0 - Monture complete.FCStd'
    if SC.S[k].get('visibles'): return 'HEMY v2.0 + kits - Monture complete.FCStd'
    if k=='base': return 'HEMY Base polaire.FCStd'
    a=SC.S[k]['se'][0]; return SE[a if isinstance(a,str) else a[0]]['file']+'.FCStd'
class Cibles(dict): partiel=False      # partiel: some of the parts of a row are hidden
def cible(k,L,J):
    """(row, group) -> (points where its circle can point, hidden or not). Depths in mm of paper"""
    z=np.load(RENDUS+k+'.npz'); from PySide import QtGui; q=QtGui.QImage(RENDUS+k+'.png').convertToFormat(QtGui.QImage.Format.Format_RGB888); im=np.frombuffer(q.constBits(),np.uint8).reshape(q.height(),q.bytesPerLine())[:,:q.width()*3].reshape(q.height(),q.width(),3); ids,px=z['ids'],float(z['px']); sc=SC.S[k]; out=Cibles(); vus=np.bincount(ids.ravel(),minlength=9999)*px*px; e0=min(250/J['W'],230/J['H'],sc.get('emax',2.6))      # e0: about the scale of the sheet
    n=-np.array(sc.get('vue',SC.ISO),float); n/=np.linalg.norm(n); h=np.array(sc.get('haut',(0,0,1)),float); x=np.cross(h,n); x/=np.linalg.norm(x); y=np.cross(n,x)
    for i,(_,d) in enumerate(L,1):
        if not sc.get('par_se') and 1<len(d['I']) and '' in d['G']: v=[vus[g]*e0*e0>.7 for g in d['G']['']]; out.partiel|=any(v) and not all(v)
        but=sc.get('but',{}).get(_) if sc.get('par_se') else None      # the part of a whole sub-assembly that its circle must show
        for g,G in d['G'].items():
            G=[p['k']+1 for p in d['I'] if re.search(but,p['label'])] if but else G
            p=next(p for p in d['I'] if p['k']+1==G[0]); c=np.array([(p['b'][r]+p['b'][r+3])/2+p['dep'][r] for r in range(3)]); out[(i,g)]=RP.candidats(ids,G,px,e0,im,bool(sc.get('fantome')),(float(c@x-J['u0']),float(c@y-J['w0'])),7. if sc.get('par_se') else 3.)
    return out
def eclate(k):
    sc=SC.S[k]; J=json.load(open(RENDUS+k+'.json')); W,H=J['W'],J['H']; kit=sc.get('kit','2')
    p=PlanE(fichier(k),RACINE+codes.plans(kit)+f'{sc["ref"].split("-")[-1]} - {sc["titre"]}'.replace("'",'’')); num=sc.get('num',{}); D=lignes(k,num); L=list(D.items()); MA='voir les plans '+sc['plans'] if sc.get('par_se') else 'voir les plans des pièces' if any(d['fichier'] in REF for d in D.values()) else 'pièces du commerce'
    if sc.get('par_se'): L=sorted(L,key=lambda q:str(q[0])); tit,tete,T='SOUS-ENSEMBLES',['N°','Sous-ensemble','Plan'],[[a,*sc['se_nom'][a]] for a,_ in L]; ht,lt=2.8,5.4
    else: tit,(tete,T)='NOMENCLATURE',nomenclature(L); ht,lt=2.4,4.4
    n=len(L); lw=largeur(T,tete,ht)+4; hh=(n+1)*lt+6; best=None; notes=list(sc.get('notes',[])); asm=J.get('asm'); BU=cible(k,L,J); notes+=['Trait interrompu et rond vide : pièce cachée sur cette vue.'] if any(c for _,c in BU.values()) else []; notes+=['Certaines pièces identiques sont cachées : Nb les compte toutes.'] if BU.partiel else []
    # two ways to share the sheet: picture on the left of the list, or above it
    for fmt,(FW,FH) in (('A3',(420,297)),('A2',(594,420))):
        for mode in('gauche','haut'):
            c=max(lw,150 if notes else 0) if mode=='gauche' else lw
            if mode=='gauche' and hh+(len(notes)*9+8 if notes else 0)>FH-20-52: continue
            if mode=='haut' and lw>FW-25-184: continue
            gw,gh=(FW-25-c-6,FH-26) if mode=='gauche' else (FW-25,FH-20-max(hh+4,52+(13+6.2*len(notes) if notes else 0))-6); m=34
            if mode=='gauche' and gw>FW-25-184-4: gw=max(FW-25-184-4,gw if gw/W*H<FH-90 else 0)
            e=min((gw-(m if mode=='gauche' else 6))/W,(gh-(m if mode=='haut' else 6))/H)*(1 if fmt=='A3' else .62)
            if best is None or e>best[0]*1.001: best=(e,fmt,mode,gw,gh,FW,FH,c)
        if best and sc.get('fmt')!='A2' and n<=40: break
    e,fmt,mode,gw,gh,FW,FH,c=best; e=min(e if fmt=='A3' else e/.62,sc.get('emax',2.6))
    f=p.feuille(sc['ref'],sc['titre'].upper(),MA,'–',fmt,'–',tol='–',etat=sc.get('etat',ETATS.get(kit,ETATS['PW'])),masse=0,notes=notes,projet='HEMY v2.0' if kit=='2' else 'HEMY '+codes.nom(kit))
    x0,y1=15,FH-10; cx,cy=x0+gw/2,y1-gh/2; l,h=W*e,H*e; image(f,k,cx,cy,l,h,'Image - '+sc['titre'].lower()); f.zones.append((cx-l/2,cy-h/2,cx+l/2,cy+h/2)); X=lambda q:(cx-l/2+q[1]*e,cy-h/2+q[2]*e)
    horiz=mode=='gauche'; lim=(cx-l/2-8,cx+l/2+8) if horiz else (cy-h/2-8,cy+h/2+8); fixes=(max(lim[0],x0+9 if horiz else y1-gh+3),min(lim[1],x0+gw-5 if horiz else y1-9)); span=(y1-gh+6,y1-6) if horiz else (x0+6,x0+gw-6)
    z=np.load(RENDUS+k+'.npz'); ids,px=z['ids'],float(z['px']); lut=np.zeros(int(ids.max())+2,np.uint8)
    for i,(_,d) in enumerate(L,1):
        for g in [g for G in d['G'].values() for g in G]+d.get('avec',[]):
            if g<len(lut): lut[g]=i
    li=lut[ids]; aire=np.bincount(li.ravel(),minlength=len(L)+1)*(px*e)**2; poids={i:3. if aire[i]<60 else 1.8 if aire[i]<250 else .6 if aire[i]<1200 else .2 for i in range(1,len(L)+1)}; inv=lambda x,y:(((y-(cy-h/2))/e/px).astype(int),((x-(cx-l/2))/e/px).astype(int))
    items={}
    for (i,g),(C,_) in BU.items(): items[(i,g)]=[]; [items[(i,g)].append((*X((0,u,w)),dd,pr,cx_)) for u,w,dd,pr,cx_ in C]
    pl=RP.Placeur(li,inv,items,fixes,span,horiz,poids); et,B,prix=pl.cherche()
    for q,ce in sorted(B.items()): i=q[0]; a=items[q][et[q][0]]; bulle(f,a[:2],ce,L[i-1][0] if sc.get('par_se') else i,point=min(.8,max(.45,a[2])),cache=BU[q][1])
    p.info=f'{k}: prix {prix:.1f}, cachées {[L[q[0]-1][1]["label"][:24] for q in B if BU[q][1]]}'; print(p.info,flush=True)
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
    S=''.join(f'M{X(u):.2f} {Y(v+(1 if d>v else -1)):.2f}L{X(u):.2f} {Y(d+(1.5 if d>v else -1.5)):.2f}' for u,v in((a0,a1),(b0,b1)))+f'M{X(x0):.2f} {Y(d):.2f}L{X(x1):.2f} {Y(d):.2f}'; F=''.join(f'<path d="M{X(u):.2f} {Y(d):.2f}l{s*2.6:.2f} .45l0 -.9z" fill="#000" stroke="#000" stroke-width=".05"/>' for u,s in((x0,1),(x1,-1)))
    if axe==0: f.svg((x0+x1)/2,(lo+hi)/2,w,hh,f'<path d="{S}" stroke="#000" stroke-width=".2" fill="none"/>{F}','Cote '+txt); f.texte((x0+x1)/2,d+2.4,txt,h)
    else:
        c=lambda u,v:(v-lo,x1+4-u)
        p=lambda u,v:'%.2f %.2f'%c(u,v); S=''.join(f'M{p(u,v+(1 if d>v else -1))}L{p(u,d+(1.5 if d>v else -1.5))}' for u,v in((a0,a1),(b0,b1)))+f'M{p(x0,d)}L{p(x1,d)}'; F=''.join(f'<path d="M{p(u,d)}L{p(u+s*2.6,d+.45)}L{p(u+s*2.6,d-.45)}z" fill="#000" stroke="#000" stroke-width=".05"/>' for u,s in((x0,1),(x1,-1)))
        f.svg((lo+hi)/2,(x0+x1)/2,hh,w,f'<path d="{S}" stroke="#000" stroke-width=".2" fill="none"/>{F}','Cote '+txt); f.texte(d-2-larg(txt,h)/2,(x0+x1)/2,txt,h)
GEN=dict(v20=dict(ref='HEMY2-G',titre='Vue générale et encombrement',vues='v20',d3=[('v20-d3','VUE 3D'),('v20-a3','VUE 3D, AUTRE CÔTÉ')],kit='2',ech=1.,sans='Câble',table=('CARACTÉRISTIQUES',['Élément','Valeur'],[['Réduction AD et DEC','350:1'],['Vitesse de pointage','2°/s'],['Frein','sur l\'axe AD seulement'],['Alimentation','12 V, 3 A'],['Liaisons','USB-C, Wi-Fi, GPS'],['Électronique','carte dérivée de TeenAstro Redux, OnStepX 10.25i']]),notes=['Position home : axe AD vertical, axe DEC horizontal.','Encombrement mesuré sur l\'assemblage FreeCAD, molettes, poignée et têtes de vis comprises.','Caractéristiques : celles du README du projet. Elles remplacent celles du plan HEMY2-MainDrawing.']),
  base=dict(ref='HEMY-PB-G1',titre='Base polaire, encombrement',vues='base',d3=[('base-3d','VUE 3D, AVEC LE KIT MOTEURS'),('base-main','VUE 3D, VERSION À LA MAIN')],kit='PB',ech=1.,notes=['Les trois vues cotées sont dessinées à 48° de latitude, avec le kit moteurs.','Réglages : 20 à 65° en latitude, ±8° en azimut. Butées en métal à 19,7 et 65,3°, et à ±8,29°. Avec les moteurs, les fins de course coupent un peu avant.']),
  tout=dict(ref='HEMY-PB-G2',titre='Monture complète, tous les kits',vues='tout',d3=[('tout-a','VUE 3D'),('tout-b','VUE 3D, AUTRE CÔTÉ')],kit='PB',ech=.4,notes=['Monture v2.0 avec tous les kits, sur la base polaire à 48° de latitude, en position home.','Encombrement mesuré sur l\'assemblage FreeCAD, contrepoids compris, sans télescope ni trépied.']))
def general(k):
    g=GEN[k]; kit=g['kit']; N=g['vues']; p=PlanE('HEMY v2.0 - Monture complete.FCStd' if k=='v20' else 'HEMY Base polaire.FCStd' if k=='base' else 'HEMY v2.0 + kits + base polaire - Monture complete.FCStd',RACINE+codes.plans(kit)+f'{g["ref"].split("-")[-1]} - {g["titre"]}'); FW,FH=594,420; e=g['ech']
    f=p.feuille(g['ref'],g['titre'].upper(),'voir les plans des pièces','1:1' if e==1 else '1:2,5','A2','–',tol='–',etat=ETATS[kit],masse=0,notes=g['notes'],projet='HEMY v2.0' if kit=='2' else 'HEMY '+codes.nom(kit))
    t=json.load(open(RENDUS+f'tailles-{N}.json')); lo,hi=t['lo'],t['hi']; J={v:json.load(open(RENDUS+f'{N}-{v}.json')) for v in('droite','avant','haut')}
    x0,y1=44,FH-35; DX,DY,DZ=[(hi[r]-lo[r])*e for r in range(3)]; esp=24
    def pose(v,x,y,u,w):       # (x, y) = place of the model point whose picture coordinates are (u, w)
        j=J[v]; l,h=j['W']*e,j['H']*e; cx=x+(j['u0']-u)*e+l/2; cy=y+(j['w0']-w)*e+h/2; image(f,f'{N}-{v}',cx,cy,l,h,'Image - '+v); f.zones.append((cx-l/2,cy-h/2,cx+l/2,cy+h/2))
    pose('droite',x0,y1,lo[0],hi[2]); xa=x0+DX+esp; pose('avant',xa,y1,-hi[1],hi[2]); yb=y1-DZ-esp; pose('haut',x0,yb,lo[0],hi[1])
    for t,x,y in(('VUE DE FACE',x0+DX/2,y1+16),('VUE DE GAUCHE',xa+DY/2,y1+16),('VUE DE DESSUS',x0+DX/2,yb+5)): f.texte(x,y,t,3.2,gras=True)
    v=lambda q:f'{math.floor(q/e+.505)}'; cote(f,(x0,y1),(x0+DX,y1),y1+8,0,v(DX)); cote(f,(xa,y1),(xa+DY,y1),y1+8,0,v(DY)); cote(f,(x0,y1-DZ),(x0,y1),x0-10,1,v(DZ)); cote(f,(x0,yb-DY),(x0,yb),x0-10,1,v(DY))
    zx0=xa+DY+16; zx1=FW-14; y=y1+21; hd=(y1+21-66-(len(g['notes'])*9+10)-(34 if g.get('table') else 0))/len(g['d3'])
    for n,nom in g['d3']:
        j=json.load(open(RENDUS+n+'.json')); q=min((zx1-zx0)/j['W'],(hd-10)/j['H']); image(f,n,(zx0+zx1)/2,y-hd/2,j['W']*q,j['H']*q,'Image - '+n); f.zones.append(((zx0+zx1)/2-j['W']*q/2,y-hd/2-j['H']*q/2,(zx0+zx1)/2+j['W']*q/2,y-hd/2+j['H']*q/2)); f.texte((zx0+zx1)/2,y-hd/2+j['H']*q/2+3,nom,3.2,gras=True); y-=hd
    if g.get('table'): _,y=f.tableau(FW-188,y,*g['table'],h=2.6,ligne=4.8)
    f.notes(FW-188,y-5,174); return p
def plan(k): return general(k[2:]) if k[:2]=='G-' else eclate(k)
P={k:None for k,s in SC.S.items() if not s.get('seule')}; P.update({'G-'+k:None for k in GEN})
