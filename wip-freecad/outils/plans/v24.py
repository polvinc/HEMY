"""Drawings of kit v2.4. The machined parts: same views, dimensions, tolerances, notes and tables as the workshop drawings of
hardware/cad/v2.4 (read by releve_v24.py into v24.json), made again in FreeCAD on the native models, in French."""
import json
from mep import *
from fr24 import fr, tol, virgule
ETAT="KIT v2.4 EN COURS DE CONCEPTION. CALCULÉ, JAMAIS FABRIQUÉ NI ESSAYÉ. À FAIRE VÉRIFIER AVANT TOUTE FABRICATION"
J=json.load(open(os.path.join(ICI,'v24.json'),encoding='utf-8')); K='Kit v2.4/HEMY2.4 - '
# number: (file, step of the model or None, density)
M=dict(B01=('Tripod plate',None,2.7),B02=('Azimuth plate',None,2.7),B03E=('Cheek east',None,2.7),B03W=('Cheek west',None,2.7),B04=('Cradle',None,2.7),B05=('Yoke',None,2.7),B06=('Altitude hub (with saw cuts)','Percage001',8.45),B06S=('Altitude hub (with saw cuts)',None,8.45),
 B07=('Cross pin',None,8.45),B08=('Azimuth cross nut (with slit)','Percage001',8.45),B08S=('Azimuth cross nut (with slit)',None,8.45),B10=('Tripod adapter EQ5-EQ6',None,2.7),B10A=('Adapter bush M10 (EQ5)',None,7.85),B10B=('Adapter bush M12 (EQ6)',None,7.85),B11=('Saddle plate (Vixen option)',None,2.7),B12=('Dovetail bar (Vixen option)',None,2.7))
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
    d=J[ref]; n,etape,dens=M[ref]; p=Plan(K+n+'.FCStd',RACINE+f'Plans/Kit v2.4/{ref} - {d["file"]}',corps=etape); p.taps={}; b=p.sh.optimalBoundingBox(False,False)
    for i,S in enumerate(d['sheets']): feuille(p,ref,S,d,b,dens)
    return p
def feuille(p,ref,S,d,b,dens):
    f=p.feuille('HEMY2.4-'+ref,fr(S['name'])+('' if len(d['sheets'])==1 else f' ({S["sheet"].replace(" ","")})'),fr(S['material']),S['scale'].split(' ')[0],S['size'],fr(S['finish']),etat=ETAT,densite=dens,projet='HEMY v2.4',notes=[])
    v0=S['views'][0]['bb'] if ref!='B04' else d['sheets'][0]['views'][0]['bb']; off=V((b.XMin+b.XMax-v0[0]-v0[3])/2,(b.YMin+b.YMax-v0[1]-v0[4])/2,(b.ZMin+b.ZMax-v0[2]-v0[5])/2)
    for a,c in zip((b.XLength,b.YLength,b.ZLength),(v0[3]-v0[0],v0[4]-v0[1],v0[5]-v0[2])):
        if abs(a-c)>.02: f.pb.append(f'le modèle fait {a:.3f} et le plan {c:.3f}')
    f.origine_=off; vues=[]; bases={}
    for r in S['views']:
        for o in r['ops']:
            if o['op'] in('plane','plane2'): bases[o['t']]=r
    ordre=sorted(S['views'],key=lambda r:bool(r['cut'])); fait={}
    for r in ordre:
        R,U=V(*r['R']),V(*r['U']); c=V(*r['o'])+off; lab=fr(r['label']); k=r['k']; taps={float(a):t for a,t in r['taps'].items()}; at=tuple(r['at']); kw=dict(taps=taps,label_at=tuple(r['label_at']) if r['label_at'] else None,ecart=r['first'])
        if '3D' in lab: v=f.vue((tuple(R),tuple(U)),at,k,lab,axes=False,ep=.35,o=c); r['v']=v; continue
        rot=None
        if ref=='B01' and 'B-B' in lab: rot=A.Rotation(V(0,0,1),55); R,U=rot.multVec(R),rot.multVec(U); c=rot.multVec(V(*r['o']))+off
        r['off']=off; r['rot']=rot
        if r['cut']:
            L=re.search(r'(\w)-\w',lab)[1]; ax,pos,cote=r['cut']; q=V(0,0,0); q['XYZ'.index(ax)]=pos; nn=V(0,0,0); nn['XYZ'.index(ax)]=cote
            if rot: q,nn=rot.multVec(q),rot.multVec(nn)
            base=bases[L]['v']; kw['jeu']=7.5
            z=[abs(e) for e in (R*V(b.XLength,0,0),R*V(0,b.YLength,0),R*V(0,0,b.ZLength),U*V(b.XLength,0,0),U*V(0,b.YLength,0),U*V(0,0,b.ZLength))]; plus=max((z[0]+z[1]+z[2])*k-(r['box'][2]-r['box'][0]),(z[3]+z[4]+z[5])*k-(r['box'][3]-r['box'][1]))
            if r['thin'] and not rot and plus>3: v=f.locale(base,L,tuple(q+off),tuple(nn),at,k,lab,R=tuple(R),U=tuple(U),o=c,boite=((5+off.x if 'à l\'est du trou' in lab else -1e3,-1e3,-1e3),(1e3,1e3,1e3)),tranche=.05,**kw)      # only the cut itself, as on the original
            elif 'à l\'est du trou' in lab: v=f.locale(base,L,tuple(q+off),tuple(nn),at,k,lab,R=tuple(R),U=tuple(U),o=c,boite=((5+off.x,-1e3,-1e3),(1e3,1e3,1e3)),**kw)
            else: v=f.coupe(base,L,tuple(q+off),tuple(nn),at,k,lab,R=tuple(R),U=tuple(U),origine=c,**kw)
        else: v=f.vue((tuple(R),tuple(U)),at,k,lab,o=c,**kw)
        r['v']=v
        v.ecartv=9.
    for r in S['views']:
        if r.get('off') is None: continue
        v=r['v']; o0=off if r['rot'] is None else r['rot'].inverted().multVec(off); du,dw=(o0*V(*r['R']),o0*V(*r['U'])); X=lambda q:(q[0]+du,q[1]+dw)
        for o in r['ops']:
            try: joue(f,v,r,o,X)
            except BaseException as e: f.pb.append(f'{o["op"]} {o.get("rows") or o.get("text") or o.get("v") or ""} dans {r["label"]} : {e!r}'[:200])
    j=0
    for o in S['ops']:
        t=o['op']
        if t=='notes': f.notes(o['x'],o['y'],o['w'],h=o['h'],L=[fr(q) for q in o['L']])
        elif t=='table': f.tableau(o['x'],o['y'],fr(o['title']),[fr(q) for q in o['head']],[[fr(q) for q in L] for L in o['rows']],h=o['h'],ligne=o['pitch'])
        elif t=='line': f.svg((o['a'][0]+o['b'][0])/2,(o['a'][1]+o['b'][1])/2,abs(o['a'][0]-o['b'][0])+2,abs(o['a'][1]-o['b'][1])+2,trait(o),'Filet extérieur')
        elif t=='contour':
            F=o['fig']; x0,x1=min(q[0] for q in F)-9,max(q[0] for q in F)+9; y0,y1=min(q[1] for q in F)-9,max(q[1] for q in F)+9; n=len(o['tags']); T=S['pos'][o['i0']:o['i0']+n]
            s='<path d="M'+'L'.join(f'{x-x0:.2f} {y1-y:.2f}' for x,y in F)+'Z" fill="none" stroke="#000" stroke-width=".35"/>'
            for x,y,_ in o['tags']: s+=f'<circle cx="{x-x0:.2f}" cy="{y1-y:.2f}" r=".7"/>'
            for x,y,t_ in T: s+=f'<text x="{x-x0:.2f}" y="{y1-y+1.05:.2f}" font-family="osifont" font-size="3.1" text-anchor="middle">{t_}</text>'
            f.svg((x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0,s,'Contour - '+fr(o['name'])); la=o['label_at'] or ((x0+x1)/2,y0+2); f.texte(la[0],la[1],fr(o['name']),2.8,gras=True); f.zones.append((x0,y0,x1,y1))
def trait(o):
    x0,y1=min(o['a'][0],o['b'][0])-1,max(o['a'][1],o['b'][1])+1; return f'<path d="M{o["a"][0]-x0:.2f} {y1-o["a"][1]:.2f}L{o["b"][0]-x0:.2f} {y1-o["b"][1]:.2f}" stroke="#000" stroke-width="{o["w"]}"/>'
COTES=dict(T='H',B='B',L='G',R='D')
def joue(f,v,r,o,X):
    """one operation of the original sheet, on the view of FreeCAD"""
    t=o['op']; k=r['k']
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
            tri='M0 0L2.4 1.4L0 2.8Z' if hor else 'M0 2.4L1.4 0L2.8 2.4Z'
            f.svg(*((z-1.2,l) if hor else (l,z-1.2)),2.8,2.8,f'<path d="{tri}"/>','Référence'); f.svg(*((z-3.7,l) if hor else (l,z-3.7)),2.6,2.6,f'<path d="M{"0 1.3H2.6" if hor else "1.3 0V2.6"}" stroke="#000" stroke-width=".25"/>','Référence')
    elif t=='angle':
        c=X(o['c']); q=[]
        for a,l in ((o['a0'],o['legs'][0]),(o['a1'],o['legs'][1])):
            l=(l or o['r'])/k; q.append((c[0]+l*math.cos(math.radians(a)),c[1]+l*math.sin(math.radians(a))))
        v.angle(c,q[0],q[1],o['r'],h=2.8)
    elif t=='note':
        P_=o['p']; pap=P_[0]=='papier'; u,w=(P_[1],P_[2]) if pap else X(P_); R=o['rows']; d=tuple(o['d']); kw=dict(patte=o['shelf'],papier=pap); 
        if o['right'] is not None: kw['droite']=o['right']
        if o['dot']: kw['bout']='Dot'
        if not o['arrow']: kw['bout']='None'
        if any('[[' in q or '<' in q for q in R): rep_iso(v,u,w,d,[rang(fr(q)) if '[[' in q or '<' in q else fr(q) for q in R],**kw)
        else: v.rep(u,w,d,'\n'.join(fr(q) for q in R),o['h'],**kw)
    elif t=='radius':
        c=X(o['c']); a=math.radians(o['a']); tx=virgule(o['text'] or 'R'+g(o['r'])); v.rep(c[0]+o['r']*math.cos(a),c[1]+o['r']*math.sin(a),tuple(o['d']),tx)
    elif t=='datum': u,w=X(o['p']); reference(v,u,w,tuple(o['d']),o['t'])
    elif t=='axis': a,b=X(o['a']),X(o['b']); (v.axe(a,b,o['over']) if o['over'] else v.ligne(a,b))
    elif t=='pitch': c=X(o['c']); v.cercle(c[0],c[1],o['r'],*((None,None) if abs(o['a1']-o['a0'])>=360 else (o['a0'],o['a1'])))
    elif t=='mark': u,w=X(o['p']); v.marque(u,w,o['t'],o['r'],o['prefer'] if o['prefer'] is not None else 45,h=o['h'])
for k in J: P[k]=(plan,K,{})
