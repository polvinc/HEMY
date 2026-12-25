"""Drawings of the Polar Base. The machined parts: same views, dimensions, tolerances, notes and tables as the workshop drawings of
polar-base/cad (read by base_releve.py into base_plans.json), made again in FreeCAD on the native models, in French."""
import json
from mep import *
from base_fr import fr as fr_, tol, virgule
COUPES={}      # letter of a section on the published sheet -> (its letter here, only the cut material is drawn)
def fr(t):
    """in French; the letters of the datums (A, B...) are not used again for sections; 'section' = only the cut, 'coupe' = also what is behind"""
    def nom(m):
        L,mince=COUPES.get(m[2],(m[2],False)); mot=('section' if mince else 'coupe'); return (mot.upper() if m[1].isupper() else mot.capitalize() if m[1][0].isupper() else mot)+f' {L}-{L}'
    t=re.sub(r'\b(COUPE|[Cc]oupe) (\w)-\2(?!\w)',nom,fr_(t)); t=TEXTES.get(t,t); return t.replace('du trou 5','du trou 5 de la feuille 1') if 'est du trou 5' in t else t
TEXTES={'2 × poche de 9,5,':'2 × poche, R4,75 autour','autour de trois trous Ø5,5,':'de trois trous Ø5,5,'}
def mince(r,b,ref):
    R,U,k=V(*r['R']),V(*r['U']),r['k']
    if ref=='B01' and 'B-B' in r['label'] or not r['thin']: return False
    z=[abs(e) for e in (R*V(b.XLength,0,0),R*V(0,b.YLength,0),R*V(0,0,b.ZLength),U*V(b.XLength,0,0),U*V(0,b.YLength,0),U*V(0,0,b.ZLength))]; return max((z[0]+z[1]+z[2])*k-(r['box'][2]-r['box'][0]),(z[3]+z[4]+z[5])*k-(r['box'][3]-r['box'][1]))>3
def lettres_coupes(ref,d,b):
    COUPES.clear(); t=json.dumps([o for S in d['sheets'] for r in S['views'] for o in r['ops']]); refs=set(re.findall(r'\[\[=(\w)\]\]',t))|{o.get('datum') or o.get('t') for S in d['sheets'] for r in S['views'] for o in r['ops'] if o['op']=='datum' or o.get('datum')}; libre=[c for c in 'ABCDEFGHJKL' if c not in refs]
    for S in d['sheets']:
        for r in S['views']:
            if r['cut']: L=re.search(r'(\w)-\w',r['label'])[1]; COUPES[L]=(libre[len(COUPES)],mince(r,b,ref))
def note(t,S):
    """the general notes speak only of what is on this sheet"""
    x=json.dumps([S['views'],[o for o in S['ops'] if o['op']!='notes']],default=str); F=[q for q in('h6','H7','f7') if re.search(r'\b'+q+r'\b',x)]; et=lambda L:', '.join(L[:-1])+' et '+L[-1] if len(L)>1 else L[0]
    if t.startswith('Les ajustements h6, H7 et f7 sont plus serrés'):
        if not F: return None
        t=('Les ajustements '+et(F)+' sont plus serrés' if len(F)>1 else f'L\'ajustement {F[0]} est plus serré')+t[len('Les ajustements h6, H7 et f7 sont plus serrés'):]
        return t if len(F)>1 else t.replace('ne peut pas les tenir','ne peut pas le tenir')
    m=re.search(r'ce plan donne (les taraudages|les filetages), les profondeurs(, les ajustements)?(, la planéité)? et la rugosité\.',t)
    if m: L=[m[1],'les profondeurs']+(['les ajustements'] if re.search(r'\b(h6|h9|H7|f7)\b',x) else [])+(['la planéité'] if 'FLAT' in x else [])+(['la rugosité'] if 'Ra ' in x else []); t=t[:m.start()]+'ce plan donne '+et(L)+'.'+t[m.end():]
    return t
ETAT="BASE POLAIRE EN COURS DE CONCEPTION. CALCULÉE, JAMAIS FABRIQUÉE NI ESSAYÉ. À FAIRE VÉRIFIER AVANT TOUTE FABRICATION"
J=json.load(open(os.path.join(ICI,'base_plans.json'),encoding='utf-8')); K='parts/polar-base/HEMY Polar Base - '
# number: (file, step of the model or None, density)
M=dict(B01=('Tripod plate',None,2.7),B02=('Azimuth plate',None,2.7),B03E=('Cheek east',None,2.7),B03W=('Cheek west',None,2.7),B04=('Cradle',None,2.7),B05=('Yoke',None,2.7),B06=('Altitude hub (with saw cuts)','Percage001',8.45),B06S=('Altitude hub (with saw cuts)',None,8.45),
 B07=('Cross pin',None,8.45),B08=('Azimuth cross nut (with slit)','Percage001',8.45),B08S=('Azimuth cross nut (with slit)',None,8.45),B10=('Tripod adapter EQ5-EQ6',None,2.7),B10A=('Adapter bush M10 (EQ5)',None,7.85),B10B=('Adapter bush M12 (EQ6)',None,7.85),B11=('Saddle plate (Vixen option)',None,2.7),B12=('Dovetail bar (Vixen option)',None,2.7))
TITRES={('B03W','OUTER SIDE'):(160,189.5)}
AUTO={('B04','TOP VIEW'),('B10','TOP VIEW'),('B04','EAST SIDE'),('B04','WEST SIDE')}      # titles put back under their view
LONG={('B03W','A'):20,('B05','A'):9}      # section lines longer than usual, so that their letters are clear of the other lines
DOUBLE={('B05','VIEW FROM BELOW','B',37.51),('B03W','OUTER SIDE','L',7.),('B03W','OUTER SIDE','L',3.),('B06S','TOP VIEW','R',1.)}      # sizes given twice on the published sheet: once is enough
P={}
ISO={'FLAT':'PLAN','SQUARE':'PERP','COAX':'COAX','POS':'POS','PARALLEL':'PARA'}
def rang(t):
    """tolerance frames and roughness in the way of mep.jeton"""
    t=re.sub(r'\[\[=(\w)\]\]',r'<=\1>',t); t=re.sub(r'\[\[(\w+)\|([^\]]*)\]\]',lambda m:'<'+ISO[m[1]]+'|'+m[2]+'>',t); return fr2(t)
def fr2(t):
    """French, without touching what stands between < >"""
    L=re.split(r'(<[^>]*>)',t); s=' '.join(q.strip() for q in L if q.strip() and not q.startswith('<')); z=[virgule(q) for q in L if q.startswith('<')]
    return '  '.join(([s] if s else [])+z)
def cadre(f,x,y,t,l=4.8):
    f.svg(x,y,l+.4,l+.4,f'<rect x=".2" y=".2" width="{l}" height="{l}" fill="#fff" stroke="#000" stroke-width=".25"/><text x="{l/2+.2}" y="{l/2+1.3}" font-family="osifont" font-size="3.8" text-anchor="middle">{t}</text>','Référence '+t)
def plan(ref):
    d=J[ref]; n,etape,dens=M[ref]; p=Plan(K+n+'.FCStd',RACINE+f'drawings/polar-base/{ref} - {d["file"]}',corps=etape); p.taps={}; p.ref_=ref; b=p.sh.optimalBoundingBox(False,False); lettres_coupes(ref,d,b)
    for i,S in enumerate(d['sheets']): feuille(p,ref,S,d,b,dens)
    return p
def feuille(p,ref,S,d,b,dens):
    f=p.feuille('HEMY-PB-'+ref,fr(S['name'])+('' if len(d['sheets'])==1 else f' ({S["sheet"].replace(" ","")})'),fr(S['material']),S['scale'].split(' ')[0],S['size'],fr(S['finish']),etat=ETAT,densite=dens,projet='HEMY base polaire',notes=[])
    if M[ref][1]: f.champs['MODELE']=f'HEMY Polar Base - {d["file"]}.step'      # the FreeCAD model of this one also holds the slit
    v0=S['views'][0]['bb'] if ref!='B04' else d['sheets'][0]['views'][0]['bb']; off=V((b.XMin+b.XMax-v0[0]-v0[3])/2,(b.YMin+b.YMax-v0[1]-v0[4])/2,(b.ZMin+b.ZMax-v0[2]-v0[5])/2)
    for a,c in zip((b.XLength,b.YLength,b.ZLength),(v0[3]-v0[0],v0[4]-v0[1],v0[5]-v0[2])):
        if abs(a-c)>.02: f.pb.append(f'le modèle fait {a:.3f} et le plan {c:.3f}')
    f.origine_=off; vues=[]; bases={}
    for r in S['views']:
        for o in r['ops']:
            if o['op'] in('plane','plane2'): bases[o['t']]=r
    ordre=sorted(S['views'],key=lambda r:bool(r['cut'])); fait={}
    for r in ordre:
        R,U=V(*r['R']),V(*r['U']); c=V(*r['o'])+off; lab=fr(r['label']); k=r['k']; taps={float(a):t for a,t in r['taps'].items()}; at=tuple(r['at']); kw=dict(taps=taps,label_at=TITRES[ref,r['label'].split(' (')[0]] if (ref,r['label'].split(' (')[0]) in TITRES else tuple(r['label_at']) if r['label_at'] and (ref,r['label'].split(' (')[0]) not in AUTO else None,ecart=r['first'])
        if '3D' in lab:
            if R.cross(U).z<-.1 and 'DESSOUS' not in lab: lab+=', DE DESSOUS'
            v=f.vue((tuple(R),tuple(U)),at,k,lab,axes=False,ep=.35,o=c); r['v']=v; continue
        rot=None
        if ref=='B01' and 'B-B' in r['label']: rot=A.Rotation(V(0,0,1),55); R,U=rot.multVec(R),rot.multVec(U); c=rot.multVec(V(*r['o']))+off
        r['off']=off; r['rot']=rot
        if r['cut']:
            L0=re.search(r'(\w)-\w',r['label'])[1]; L=COUPES[L0][0]; ax,pos,cote=r['cut']; q=V(0,0,0); q['XYZ'.index(ax)]=pos; nn=V(0,0,0); nn['XYZ'.index(ax)]=cote
            if rot: q,nn=rot.multVec(q),rot.multVec(nn)
            base=bases[L0]['v']; kw['jeu']=7.5
            if COUPES[L0][1]: v=f.locale(base,L,tuple(q+off),tuple(nn),at,k,lab,R=tuple(R),U=tuple(U),o=c,boite=((5+off.x if 'à l\'est du trou' in lab else -1e3,-1e3,-1e3),(1e3,1e3,1e3)),tranche=.05,**kw)      # only the cut itself, as on the original
            elif 'à l\'est du trou' in lab: v=f.locale(base,L,tuple(q+off),tuple(nn),at,k,lab,R=tuple(R),U=tuple(U),o=c,boite=((5+off.x,-1e3,-1e3),(1e3,1e3,1e3)),**kw)
            else: v=f.coupe(base,L,tuple(q+off),tuple(nn),at,k,lab,R=tuple(R),U=tuple(U),origine=c,long=LONG.get((ref,L0),0),**kw)
        else: v=f.vue((tuple(R),tuple(U)),at,k,lab,o=c,**kw)
        r['v']=v
        v.ecartv=9.
    for r in S['views']:
        if r.get('off') is None: continue
        v=r['v']; o0=off if r['rot'] is None else r['rot'].inverted().multVec(off); du,dw=(o0*V(*r['R']),o0*V(*r['U'])); X=lambda q:(q[0]+du,q[1]+dw)
        for o in r['ops']:
            try: joue(f,v,r,o,X)
            except BaseException as e: f.pb.append(f'{o["op"]} {o.get("rows") or o.get("text") or o.get("v") or ""} dans {r["label"]} : {e!r}'[:200])
    if ref=='B01':       # 3/8 thread of the hole in the middle, in the section along the slots
        for r in S['views']:
            if r.get('rot') is None: continue
            v=r['v']; h=min((t for t in trous(p.sh,2) if math.hypot(t.at.x-off.x,t.at.y-off.y)<.1),key=lambda t:t.d); d_,lo,hi=min(h.pas); u,w=v.uw((off.x,off.y,0)); v.axe((u,lo),(u,hi))
            for e in(4.7625,-4.7625): v.ligne((u+e,lo),(u+e,hi),1,FIN)
    if ref=='B08S':      # the slit cuts the cross thread M6 in two: its thin lines are drawn here
        for r in S['views']:
            v=r['v']; z=11.3+off.z; x0,x1=off.x-6.5,off.x+6.5
            if r['label'].startswith('SIDE'): v.cercle(*v.uw((0,off.y,z)),3,100,350,1,FIN)
            elif 'A-A' in r['label']:
                for e in(3,-3): v.ligne(v.uw((x0,off.y,z+e)),v.uw((x1,off.y,z+e)),1,FIN)
            elif 'B-B' in r['label']: v.cercle(*v.uw((off.x,off.y,z)),3,100,350,1,FIN)
    j=0
    for o in S['ops']:
        t=o['op']
        if t=='notes': f.notes(o['x'],o['y'],o['w'],h=o['h'],L=[z if ref not in('B02','B11','B12') else z.replace('Positions des trous et des lumières','Positions des trous') for z in (note(REMPLACE.get((ref,i+1),fr(q)),S) for i,q in enumerate(o['L'])) if z])
        elif t=='table':
            if ref=='B02' and o['rows'][0][-1].startswith('H7'): o['rows'][0][3]+=' H7'; o['rows'][0][-1]='–'      # the fit goes with the diameter
            f.tableau(o['x'],o['y'],fr(o['title']),['filet plein' if q=='full' else fr(q) or 'Rep.' for q in o['head']],[[{'deux':'les deux','débouchant':'débouchante' if o['title'].startswith('SLOTS') else 'débouchant'}.get(fr(q),fr(q)) for q in L] for L in o['rows']],h=o['h'],ligne=o['pitch'])
        elif t=='line': f.svg((o['a'][0]+o['b'][0])/2,(o['a'][1]+o['b'][1])/2,abs(o['a'][0]-o['b'][0])+2,abs(o['a'][1]-o['b'][1])+2,trait(o),'Filet extérieur')
        elif t=='contour':
            F=o['fig']; x0,x1=min(q[0] for q in F)-9,max(q[0] for q in F)+9; y0,y1=min(q[1] for q in F)-9,max(q[1] for q in F)+9; la=o['label_at'] or ((x0+x1)/2,y0+2); lw=larg(fr(o['name']),2.8)*.54+1; T=reperes(F,o['tags'],[(la[0]-lw,la[1]-2.2,la[0]+lw,la[1]+2.2)]+[(q['x']-1,q['y']-q['pitch']*(len(q['rows'])+3),q['x']+120,q['y']+3) for q in S['ops'] if q['op']=='table'])
            s='<path d="M'+'L'.join(f'{x-x0:.2f} {y1-y:.2f}' for x,y in F)+'Z" fill="none" stroke="#000" stroke-width=".35"/>'
            for x,y,_ in o['tags']: s+=f'<circle cx="{x-x0:.2f}" cy="{y1-y:.2f}" r="{.5 if any(0<math.hypot(x-a,y-b)<1.6 for a,b,_ in o["tags"]) else .7}"/>'
            for x,y,t_,L_ in T: s+=(f'<path d="M{L_[0]-x0:.2f} {y1-L_[1]:.2f}L{L_[2]-x0:.2f} {y1-L_[3]:.2f}" stroke="#000" stroke-width=".18"/>' if L_ else '')+f'<text x="{x-x0:.2f}" y="{y1-y+1.05:.2f}" font-family="osifont" font-size="3.1" text-anchor="middle">{t_}</text>'
            f.svg((x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0,s,'Contour - '+fr(o['name'])); f.pb+=PB; PB.clear(); la=o['label_at'] or ((x0+x1)/2,y0+2); f.texte(la[0],la[1],fr(o['name']),2.8,gras=True); f.zones.append((x0,y0,x1,y1))
def reperes(F,T,obst=()):
    """places of the numbers round an outline: outside, beside their own point; where points are close together, a thin leader goes from the point to its number"""
    n=len(F); aire=sum(F[i][0]*F[(i+1)%n][1]-F[(i+1)%n][0]*F[i][1] for i in range(n)); sg=1 if aire>0 else -1; R=[]; bte=lambda x,y,t:(x-larg(t,2.3)/2,y-1.2,x+larg(t,2.3)/2,y+1.2)
    croise=lambda a,b,c,d:(lambda o:o(a,b,c)*o(a,b,d)<0 and o(c,d,a)*o(c,d,b)<0)(lambda p,q,r:(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]))
    for x,y,t in T:
        i=min(range(n),key=lambda i:math.hypot(F[i][0]-x,F[i][1]-y)); N=[]
        for a,b in((F[i-1],F[i]),(F[i],F[(i+1)%n])):
            l=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; N.append((sg*(b[1]-a[1])/l,-sg*(b[0]-a[0])/l))
        a0=math.atan2(N[0][1]+N[1][1],N[0][0]+N[1][0]); w=larg(t,2.3); best=None
        for d in(2.4,2.8,3.3,4.6,5.4,6.4,7.4,8.6,10.):
            for e in(0,12,-12,25,-25,40,-40,55,-55,75,-75,100,-100,125,-125):
                a=a0+math.radians(e); c_,s_=math.cos(a),math.sin(a); q=(x+(d+w/2-.8)*c_,y+d*s_); b=(q[0]-w/2-.3,q[1]-1.4,q[0]+w/2+.3,q[1]+1.4)
                if any(coupe_seg(b,F[j],F[(j+1)%n],.1) for j in range(n)) or any(touche(b,(u-.7,v-.7,u+.7,v+.7),.1) for u,v,_ in T) or any(touche(b,z,.1) for z in obst): continue
                if any(touche(b,bte(u,v,z),.4) or L and coupe_seg(b,L[:2],L[2:],.2) for u,v,z,L in R): continue
                moi=math.hypot(q[0]-x,q[1]-y); autre=min((math.hypot(q[0]-u,q[1]-v) for u,v,z in T if z!=t),default=99); L=None; c=d+abs(e)/40
                if autre<moi+1.2 or d>4:
                    if d<4: continue
                    p=(x+.9*c_,y+.9*s_); z=max(.0,min(1,1-min((w/2+.5)/max(abs(q[0]-p[0]),1e-6),1.6/max(abs(q[1]-p[1]),1e-6)))); L=(*p,p[0]+(q[0]-p[0])*z,p[1]+(q[1]-p[1])*z); c+=2
                    if math.hypot(L[2]-L[0],L[3]-L[1])<.8 or any(croise(L[:2],L[2:],F[j],F[(j+1)%n]) for j in range(n)) or any(coupe_seg((u-.6,v-.6,u+.6,v+.6),L[:2],L[2:],.1) for u,v,z in T if z!=t) or any(coupe_seg(bte(u,v,z),L[:2],L[2:],.3) or M_ and croise(L[:2],L[2:],M_[:2],M_[2:]) for u,v,z,M_ in R): continue
                if best is None or c<best[0]: best=(c,q,L)
        if best: R.append((*best[1],t,best[2]))
        else: R.append((x+4*math.cos(a0),y+4*math.sin(a0),t,None)); PB.append(f'contour : pas de place pour le numéro {t}')
    return R
PB=[]
REMPLACE={('B05',8):'Seule la lumière b, la plus au nord, a un lamage (ligne c du tableau). La paroi à côté est mince : ne pas élargir le lamage.',('B12',4):'Toutes les positions partent du milieu de la barre. Dans la vue de dessous, X est positif vers la gauche. Les lamages sont dans la face large.',('B08',2):'Pièce tournée avec un trou transversal. Les hauteurs sont mesurées depuis la face du dessous.'}
def trait(o):
    x0,y1=min(o['a'][0],o['b'][0])-1,max(o['a'][1],o['b'][1])+1; return f'<path d="M{o["a"][0]-x0:.2f} {y1-o["a"][1]:.2f}L{o["b"][0]-x0:.2f} {y1-o["b"][1]:.2f}" stroke="#000" stroke-width="{o["w"]}"/>'
COTES=dict(T='H',B='B',L='G',R='D')
def joue(f,v,r,o,X):
    """one operation of the original sheet, on the view of FreeCAD"""
    t=o['op']; k=r['k']
    if t=='dim' and (f.p.ref_,re.split(r' \(',r['label'])[0],o['side'],round(o['v'],2)) in DOUBLE: return
    if t=='dim':
        a,b=X(o['a']),X(o['b']); hor=o['side'] in 'TB'; i=0 if hor else 1; cote=COTES[o['side']]; val=round(o['v'],2); tx=o['text'] or o['pre']+'<>'+o['tol']
        if o['text'] and '<>' not in tx:       # text with the measured value written out
            z=g(val).replace(',','.')
            if re.search(r'(?<![\d.])'+re.escape(z)+r'(?![\d.])',tx): tx=re.sub(r'(?<![\d.])'+re.escape(z)+r'(?![\d.])','<>',tx,count=1)
        tx=tol(virgule(tx)) if '<>' in tx and not re.search('[a-z]{3}',tx) else fr(tx) if o['text'] and '<>' in o['text'] else virgule(tol(tx.replace(' from datum',' depuis')))
        for q,h in ((a,o['half'][0]),(b,o['half'][1])):
            if v.sommet(u=q[0] if hor else None,w=None if hor else q[1],tol=.003)[0] is None: v.ajoute(*q); (h or f.libres.append(f'point libre pour {g(o["v"])} dans {r["label"]}'))
        rg=o['row']
        if o['at'] is None and rg is None: rg=v.rang[cote]
        at=None if o['at'] is None else o['at']+(r['at'][1] if hor else r['at'][0])
        (v.h if hor else v.w)(a[i],b[i],cote,rg,tx,at=at,h=o['h'],dec=o['shift'],pa=a[1-i],pb=b[1-i])
        if o['datum']:
            l=at if at is not None else (v.box[3]+v.ecart+v.jeu*rg if cote=='H' else v.box[1]-v.ecart-v.jeu*rg if cote=='B' else v.box[0]-9-v.jeu*rg if cote=='G' else v.box[2]+9+v.jeu*rg)
            z=min(v.pap(*a)[i],v.pap(*b)[i]); q=(z-7.4,l) if hor else (l,z-7.4); cadre(f,*q,o['datum'])
            tri='M2.6 0L.2 1.4L2.6 2.8Z' if hor else 'M0 .2L1.4 2.6L2.8 .2Z'
            f.svg(*((z-1.2,l) if hor else (l,z-1.2)),2.8,2.8,f'<path d="{tri}"/>','Référence'); f.svg(*((z-3.7,l) if hor else (l,z-3.7)),2.6,2.6,f'<path d="M{"0 1.3H2.6" if hor else "1.3 0V2.6"}" stroke="#000" stroke-width=".25"/>','Référence')
    elif t=='angle':
        c=X(o['c']); q=[]
        for a,l in ((o['a0'],o['legs'][0]),(o['a1'],o['legs'][1])):
            l=(l or o['r'])/k; q.append((c[0]+l*math.cos(math.radians(a)),c[1]+l*math.sin(math.radians(a))))
        r_=27 if f.p.ref_=='B02' else o['r']; v.angle(c,q[0],q[1],r_,h=2.8)
        if f.p.ref_=='B02': v.axe(c,(c[0]+48*math.cos(math.radians(55)),c[1]+48*math.sin(math.radians(55))),2.)      # as far as hole 5, clear of hole 6
    elif t=='note':
        P_=o['p']; pap=P_[0]=='papier'; u,w=(P_[1],P_[2]) if pap else X(P_); R=['groove 21 wide, 4.5 deep, open to the top.','Its centre line:','from Y -52.61, Z -12.7','to Y -45.61, Z 3.3,','then straight up']==o['rows'] and ['rainure de 21, ↧4,5, ouverte en haut.','Sa ligne moyenne va de Y -52,61, Z -12,7','à Y -45,61, Z 3,3, puis tout droit','vers le haut'] or o['rows']; d=tuple(o['d']); d=(15,14) if '52.0, 15.0' in str(o['p']) else d; kw=dict(patte=o['shelf'],papier=pap); 
        if o['right'] is not None: kw['droite']=o['right']
        if o['dot']: kw['bout']='Dot'
        if not o['arrow']: kw['bout']='None'
        if any('[[' in q or '<' in q for q in R): rep_iso(v,u,w,d,[rang(fr(q)) if '[[' in q or '<' in q else fr(q) for q in R],**kw)
        else: v.rep(u,w,d,'\n'.join(fr(q) for q in R).replace('filet plein 10 mini','filet plein\n10 mini'),o['h'],**kw)
    elif t=='radius':
        c=X(o['c']); a=math.radians(o['a']); tx=virgule(o['text'] or 'R'+g(o['r'])); v.rep(c[0]+o['r']*math.cos(a),c[1]+o['r']*math.sin(a),tuple(o['d']),tx)
    elif t=='datum': u,w=X(o['p']); reference(v,u,w,tuple(o['d']),o['t'])
    elif t=='axis': a,b=X(o['a']),X(o['b']); (v.axe(a,b,o['over']) if o['over'] else v.ligne(a,b))
    elif t=='pitch': c=X(o['c']); v.cercle(c[0],c[1],o['r'],*((None,None) if abs(o['a1']-o['a0'])>=240 else (o['a0'],o['a1'])))
    elif t=='mark': u,w=X(o['p']); v.marque(u,w,o['t'],o['r'],-35 if (f.p.ref_,o['t'])==('B10','6') else o['prefer'] if o['prefer'] is not None else 45,h=o['h'])
for k in J: P[k]=(plan,K,{})
