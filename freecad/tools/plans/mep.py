"""Drawing sheets with TechDraw (FreeCAD): views, sections, dimensions, hole tables, notes. Runs in a FreeCAD window, also with
QT_QPA_PLATFORM=offscreen (nothing on the screen).
One drawing file per part, next to the model, like a .slddrw: its views follow the model. Paper coordinates in mm from the bottom left corner.
In a view, u = model coordinate along the direction to the right, w = along the direction up."""
import FreeCAD as A, FreeCADGui as G, TechDraw, TechDrawGui, Part, os, re, sys, math, time, html, datetime
from PySide import QtCore, QtGui
ICI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(ICI)); RACINE=os.path.dirname(os.path.dirname(ICI))+'/'; V=A.Vector
QtCore.QLocale.setDefault(QtCore.QLocale('fr_FR'))
NOIR=(0.,0.,0.,1.); FIN,FORT,AXE=.18,.5,.13; H=3.0    # line widths, text height
DATE=os.environ.get('HEMY_DATE') or datetime.date.today().isoformat()
def g(v,n=2):
    s=f'{v:.{n}f}'.rstrip('0').rstrip('.') if n else f'{v:.0f}'
    return ('0' if s in('-0','') else s).replace('.',',')
def calme(n=4):
    """waits until the threads of TechDraw (hidden lines, sections) have finished"""
    from PySide import QtCore
    p=QtCore.QThreadPool.globalInstance(); k=0; t=time.time()
    while k<n and time.time()-t<90:
        pompe(.02); k=k+1 if p.activeThreadCount()==0 else 0
def suivi(*a):
    if os.environ.get('SUIVI'): print('%.1f'%time.time(),*a,flush=True,file=open(os.environ['SUIVI'],'a'))
def pompe(s=.05):
    t=time.time()
    while 1:
        QtCore.QCoreApplication.processEvents()
        if time.time()-t>=s: break
        time.sleep(.005)
_m={}
def larg(t,h=H):
    """width of a text in mm"""
    if not _m: f=QtGui.QFont('osifont'); f.setPixelSize(100); _m['f']=QtGui.QFontMetricsF(f)
    return max((_m['f'].horizontalAdvance(r) for r in t.split('\n')),default=0)/100*h*1.36
VUES={'dessus':((1,0,0),(0,1,0)),'dessous':((-1,0,0),(0,1,0)),'face':((1,0,0),(0,0,1)),'arriere':((-1,0,0),(0,0,1)),'droite':((0,1,0),(0,0,1)),'gauche':((0,-1,0),(0,0,1))}
def pas(d): return {2:.4,2.5:.45,3:.5,4:.7,5:.8,6:1,8:1.25,10:1.5,12:1.75}.get(d)
def fil(t,cl='6H'):
    """M6 -> M6 × 1 – 6H"""
    m=re.match(r'^M([\d.,]+)$',t); return f'{t} × {g(pas(float(m[1].replace(",","."))))} – {cl}' if m else t
def nominal(t): return 9.525 if t.startswith('3/8') else float(re.match(r'M([\d.,]+)',t)[1].replace(',','.'))
# ---------------------------------------------------------------- round holes, read from the model
class Trou:
    def __init__(s,at): s.at,s.pas,s.cones=at,[],[]          # pas = [(diameter, low, high)]
    d=property(lambda s:min(s.pas)[0]); lo=property(lambda s:min(p[1] for p in s.pas)); hi=property(lambda s:max(p[2] for p in s.pas))
_t={}
def trous(sh,axe):
    """holes along an axis of the model, looked for once for each part"""
    k=(sh.hashCode(),axe)
    if k not in _t: _t[k]=trous_(sh,axe)
    return _t[k]
def trous_(sh,axe):
    """round holes whose axis is parallel to X, Y or Z (0, 1, 2)"""
    G_={}
    for f in sh.Faces:
        u=f.Surface
        if u.__class__.__name__ not in('Cylinder','Cone') or abs(u.Axis[axe])<.99999: continue
        a,b,c,d=f.ParameterRange; m=f.valueAt((a+b)/2,(c+d)/2); n=f.normalAt((a+b)/2,(c+d)/2); o=u.Center if hasattr(u,'Center') and u.__class__.__name__=='Cylinder' else u.Apex
        r=m-o; r=r-u.Axis*(r*u.Axis)
        if n*r>=0: continue
        k=tuple(round(o[i],2)+0. for i in range(3) if i!=axe); bb=f.BoundBox; lo,hi=((bb.XMin,bb.XMax),(bb.YMin,bb.YMax),(bb.ZMin,bb.ZMax))[axe]
        if u.__class__.__name__=='Cone': G_.setdefault(k,{}).setdefault('cone',[]).append((b-a,lo,hi,max(e.Curve.Radius for e in f.Edges if hasattr(e.Curve,'Radius'))*2 if any(hasattr(e.Curve,'Radius') for e in f.Edges) else 0,o))
        else: G_.setdefault(k,{}).setdefault(round(2*u.Radius,2),[]).append((b-a,lo,hi,0,o))
    R=[]
    for k,D in G_.items():
        o=next(iter(D.values()))[0][4]; at=[o.x,o.y,o.z]; t=Trou(None)
        for d,L in D.items():
            lv=sorted({round(q,4) for x in L for q in x[1:3]}); run=None
            for l0,l1 in zip(lv,lv[1:]):
                plein=sum(x[0] for x in L if x[1]<(l0+l1)/2<x[2])>math.radians(300)
                if plein: run=[run[0],l1] if run else [l0,l1]
                if run and (not plein or l1==lv[-1]):
                    (t.cones.append((L[0][3],*run)) if d=='cone' else t.pas.append((d,*run))); run=None
        if not t.pas: continue
        at[axe]=t.hi; t.at=V(*at); d,lo,hi=min(t.pas); q=V(t.at)
        def libre(z): q[axe]=z; return not sh.isInside(q,1e-6,True)
        bas=min([t.lo]+[c[1] for c in t.cones]); haut=max([t.hi]+[c[2] for c in t.cones])
        t.bas,t.haut=libre(bas-.02),libre(haut+.02); t.b,t.h=bas,haut; R.append(t)
    return R
PASSE={}       # drawn diameter -> diameter to drill, for the plain holes of screws (filled by the sheet)
def coord(t):
    """(8,9, 15,4) -> (8,9 ; 15,4): the comma is already the decimal sign"""
    return re.sub(r'\((±?-?\d+(?:,\d+)?), (±?-?\d+(?:,\d+)?)\)',r'(\1 ; \2)',t)
def txt_trou(t,taps={},fonds={},prec=2,inv=False,dos='dessous'):
    """'Ø5 débouchant, lamage Ø10 ↧5,5 dessous' ; taps = {drill: thread}"""
    P=sorted(t.pas); d,lo,hi=P[0]; th=taps.get(d); perce=t.bas and t.haut
    s=(f'{fil(th)}, perçage ' if th and not th.startswith('3/8') else f'{th}, perçage ' if th else '')+f'Ø{g(d)} '
    if perce and not th and d in PASSE: s=f'Ø{g(PASSE[d])} débouchant (M{d:.0f})'
    else: s+='débouchant' if perce else '↧'+g(hi-lo)+('' if (t.bas if inv else t.haut) else ' '+dos)
    for D,l,h in P[1:]:
        if l>lo+1e-3 and h<hi-1e-3: continue
        if D-d<.05: continue
        s+=f', lamage Ø{g(D)} ↧{g(h-l)}'+(' '+dos if ((l+h)/2<(lo+hi)/2)!=inv else '')
    for D,l,h in t.cones:
        if h-l>.8 and any(abs(D-q[0])<.1 for q in P[1:]): s+=', fond conique'      # the cone at the bottom of a counterbore
        elif h-l>.8: s+=f', fraisure Ø{g(D)}'+(' '+dos if ((l+h)/2<(lo+hi)/2)!=inv else '')
    return s
# ---------------------------------------------------------------- the drawing file of a part
class Plan:
    def __init__(s,modele,sortie,corps=None,pdf=None):
        s.modele=modele; s.nom=os.path.basename(sortie); s.out=sortie+'.FCStd'; s.pdf=pdf or sortie+'.pdf'; os.makedirs(os.path.dirname(s.out),exist_ok=True); os.makedirs(os.path.dirname(s.pdf),exist_ok=True)
        for q in (s.out,s.pdf):
            if os.path.exists(q): os.remove(q)
        s.src=A.openDocument(RACINE+modele,True); s.doc=A.newDocument('Plan'); s.doc.Label=s.nom; s.doc.saveAs(s.out); A.setActiveDocument(s.doc.Name)
        B=[o for o in s.src.Objects if o.TypeId=='PartDesign::Body']; s.corps=next((o for o in B if o.Name==corps or o.Label==corps),None) or s.src.getObject(corps) if corps else B[0] if B else next(o for o in s.src.Objects if o.isDerivedFrom('Part::Feature')); s.sh=s.corps.Shape; s.F=[]; s.pb=[]
    def lien(s,o):
        """link to a body or a step of the model, for the round pieces of the details"""
        s.L=getattr(s,'L',{})
        if o.Document is s.doc: return o
        if o.Name not in s.L: l=s.L[o.Name]=s.doc.addObject('App::Link','Modele'); l.Label='Modèle - '+o.Label; l.LinkedObject=o
        return s.L[o.Name]
    def renomme(s,t):
        """'Trous A1 et A2' in a note -> the letters really given in the table (a letter of a section is never used for a hole)"""
        D=getattr(s,'lettre',{}); return re.sub(r"\b[Tt]rous? [A-H]\d?(?:(?:, | et )[A-H]\d?)*\b",lambda m:re.sub(r'\b([A-H])(?=\d?\b)',lambda q:D.get(q[1],q[1]),m[0]),t)
    def feuille(s,*a,**k): f=Feuille(s,*a,**k); s.F.append(f); return f
    def fin(s):
        for i,f in enumerate(s.F): f.finit(i+1,len(s.F))
        suivi('fini'); s.doc.recompute(); suivi('recalcul'); calme(); pompe(.4); suivi('calme'); L=[]
        for i,f in enumerate(s.F):
            f.page.ViewObject.doubleClicked(); pompe(.4); q=s.pdf if len(s.F)==1 else s.pdf[:-4]+f'~{i+1}.pdf'
            TechDrawGui.exportPageAsPdf(f.page,q); suivi('pdf'); pompe(.4); L.append(q)
        s.F[0].page.ViewObject.doubleClicked(); pompe(.2); suivi('avant enregistrement')
        s.doc.Comment='Mise en plan. Les vues et les cotes suivent le modèle : '+s.modele; s.doc.save(); suivi('enregistre')
        for f in s.F: s.pb+=f.pb
        return L
class Feuille:
    def __init__(s,plan,ref,titre,mat,ech='1:1',fmt='A3',fini='',tol='ISO 2768-m',etat='',masse=None,notes=(),densite=2.7,projet='HEMY'):
        s.p=plan; s.d=plan.doc; s.W,s.Ht=(420,297) if fmt=='A3' else (594,420); s.pb=[]; s.genre=[]; s.textes=[]; s.segs=[]; s.zones=[]; s.marques=[]; s.vues=[]; s.lettres={}; s.libres=[]; s.cotes=[]; s.renvois=[]; s.lignes_cote=[]; s.prises=set()
        n=len(plan.F)+1; s.page=s.d.addObject('TechDraw::DrawPage','Feuille'); s.page.Label=f'{ref} - feuille {n}'; t=s.d.addObject('TechDraw::DrawSVGTemplate','Cartouche'); t.Label=f'Cartouche {n}'; t.Template=RACINE+f'drawings/templates/HEMY {fmt}.svg'; s.page.Template=t; s.page.KeepUpdated=True; s.t=t
        s.page.ViewObject.doubleClicked(); pompe(.15)
        m=masse if masse is not None else plan.sh.Volume*densite/1000
        s.champs=dict(ETAT=etat,TITRE=titre,REF=ref,MATIERE=mat,FINITION=fini or '–',MASSE=(g(m,0) if m>=100 else g(m,1))+' g' if m else '-',ECHELLE=ech,PROJET=projet,MODELE=os.path.basename(plan.modele)[:-6],DATE=DATE,TOLERANCES=tol)
        s.liste=list(notes); s.x0,s.y0,s.x1,s.y1=15,10,s.W-10,s.Ht-10; s.zones.append((s.x1-180,s.y0,s.x1,s.y0+46))
    def add(s,ty,nom,lab=None):
        o=s.d.addObject('TechDraw::'+ty,nom); s.page.addView(o)
        if lab: o.Label=lab
        return o
    def maj(s): calme(1); s.d.recompute(); calme(2)
    # ---- views
    def vue(s,nom,at,k=1.,label='',o=None,**kw): v=Vue(s,nom,at,k,label,o,**kw); s.vues.append(v); return v
    def coupe(s,base,L,o,n,at,k=1.,label=None,R=None,U=None,**kw):
        """section L-L of the view `base` through the point o; n = side that is taken away (towards the reader); long = mm added at each end of its line, to keep the letters clear"""
        n=V(*n).normalize(); so=V(*o); d=s.p.sh.BoundBox.Center-so; o=tuple(so+d-n*(d*n)); U=V(*(U or (tuple(n.cross(V(*R))) if R else tuple(base.U) if abs(base.U*n)<.1 else (0,0,1) if abs(n.z)<.1 else (0,1,0)))); R=V(*R) if R else U.cross(n)
        v=Vue(s,(tuple(R),tuple(U)),at,k,label if label is not None else f'COUPE {L}-{L}'+('' if abs(k-s.k0)<1e-6 else f' ({ech(k)})'),kw.pop('origine',None),coupe=(base,L,V(*o),n),**kw); s.vues.append(v); return v
    @property
    def k0(s): a,b=s.champs['ECHELLE'].split(' ')[0].split(':'); return float(a.replace(',','.'))/float(b.replace(',','.'))
    def detail(s,base,L,c,ray,at,k,label=None,pref=45,**kw):
        """enlarged view of a circle of the view `base`, centre c = (u, w): a round piece of the model, cut out in the drawing file (much faster than the detail of TechDraw)"""
        v=Vue(s,(tuple(base.R),tuple(base.U)),at,k,label if label is not None else f'DÉTAIL {L} ({ech(k)})',base.R*c[0]+base.U*c[1],detail=(base,L,c,ray),**kw); s.vues.append(v); base.cercle(*c,ray,None,None,1,FIN); base.marque(*c,L,ray,pref,4.); return v
    def locale(s,base,L,so,n,at,k,label,R,U,boite,**kw):
        """section L-L of the view `base` that shows only a box of the part ((x0,y0,z0),(x1,y1,z1))"""
        n=V(*n).normalize(); v=Vue(s,(tuple(R),tuple(U)),at,k,label,kw.pop('o',None),locale=(base,L,V(*so),n,boite),**kw); s.vues.append(v); base.trait_dessine(L,V(*so),n); return v
    def iso(s,at,k,d=(1,-1,.8),label='VUE 3D',doux=False,label_at=None,src=None):
        n=V(*d).normalize(); R=V(0,0,1).cross(n).normalize(); return s.vue((tuple(R),tuple(n.cross(R))),at,k,label,axes=False,ep=.35,doux=doux,label_at=label_at,src=src)
    # ---- texts
    def texte(s,x,y,t,h=H,al='c',gras=False,lab=None,libre=False):
        t=coord(t); o=s.add('DrawViewAnnotation','Texte',lab or 'Texte - '+t[:30]); o.Text=t.split('\n'); o.Font='osifont'; o.TextSize=h; o.TextStyle='Bold' if gras else 'Normal'; w=larg(t,h)*(1.04 if gras else 1)
        c=x if al=='c' else x+w/2 if al=='l' else x-w/2; o.X=c; o.Y=y+.18*h; s.occupe(c,y,w,h*(1+1.4*t.count('\n')),t); return o
    def occupe(s,x,y,w,h,t): s.genre.append(sys._getframe(1).f_code.co_name); s.textes.append(((x-w/2,y-h/2,x+w/2,y+h/2),t))
    def notes(s,x,y,w,titre='NOTES',h=2.6,L=None):
        L=[coord(s.p.renomme(t)) for t in L or s.liste]; o=s.add('DrawRichAnno','Notes',titre.capitalize()); ligne=lambda t:re.sub(r' ([:;!?×%»])','\u00a0\\1',t.replace('« ','«\u00a0') if '<' in t and '</' in t else html.escape(t,False).replace('« ','«\u00a0'))
        ligne_=ligne; ligne=lambda t:re.sub(r'r([.,])',r'r<span style="color:#000001">\1</span>',ligne_(t))      # osifont pulls the full stop under the r
        o.AnnoText=f'<html><body style="font-family:osifont;font-size:{h*3.0:.1f}pt;line-height:72%"><b>{titre}</b>'+''.join(f'<br>{i}. {ligne(t)}' for i,t in enumerate(L,1))+'</body></html>'
        o.ShowFrame=False; o.MaxWidth=w; o.X=x; o.Y=y; n=1+sum(1+int(larg(t,h)*1.04//w) for t in L); s.zones.append((x,y-n*h*1.75-1,x+w,y)); return y-n*h*1.75-1
    def tableau(s,x,y,titre,tete,L,h=2.6,ligne=5.0,larges=None):
        """(x, y) = top left corner. Returns (right, bottom)"""
        T=[list(tete)]+[[coord(str(c)) for c in r] for r in L]; o=s.d.addObject('Spreadsheet::Sheet','Table'); o.Label='Table - '+titre.lower()[:40]; col=[chr(65+i) for i in range(len(tete))]
        W=larges or [max(larg(r[i],h)*(1.06 if not j else 1) for j,r in enumerate(T))+3.4 for i in range(len(tete))]
        for i,r in enumerate(T):
            for j,c in enumerate(r): o.set(col[j]+str(i+1),"'"+c)
            o.setRowHeight(str(i+1),round(ligne/.26458))
        a,b='A1',col[-1]+str(len(T)); o.setAlignment(f'{a}:{b}','center|vcenter'); o.setStyle(f'A1:{col[-1]}1','bold')
        for c,w in zip(col,W): o.setColumnWidth(c,round(w/.26458))
        w=sum(round(q/.26458) for q in W)*.26458; H_=len(T)*round(ligne/.26458)*.26458; o.recompute(); v=s.add('DrawViewSpreadsheet','Tableau','Tableau - '+titre.lower()[:40]); v.Source=o; v.CellStart=a; v.CellEnd=b; v.Font='osifont'; v.TextSize=h*3.85; v.LineWidth=.25
        yt=y-(5 if titre else 0); x+w>s.x1 and s.pb.append(f'tableau {titre} : dépasse du cadre de {x+w-s.x1:.1f}'); v.X=x+w/2; v.Y=yt-H_/2; s.zones.append((x,yt-H_,x+w,yt))
        if titre: s.texte(x,y-1.6,titre,h,'l',True)
        return x+w,yt-H_
    def svg(s,x,y,w,h,corps,lab='Symbole'):
        """drawing in mm, origin at the top left; (x, y) = centre on the paper"""
        q=25.4/6; W,H_=[math.ceil(v/q-1e-6)*q for v in((max(w,h),)*2 if max(w,h)>3*min(w,h) else (w,h))]      # whole numbers of pixels at 90 and at 96 dpi: otherwise long narrow symbols come out up to 1 % too big
        o=s.add('DrawViewSymbol','Symbole',lab); o.Symbol=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.4f}mm" height="{H_:.4f}mm" viewBox="{(w-W)/2:.4f} {(h-H_)/2:.4f} {W:.4f} {H_:.4f}">{corps}</svg>'; o.X=x; o.Y=y; return o
    # ---- end: marks in the free places, title block
    def libre(s,b,j,jt=None):
        """nothing nearer than j (lines) or jt (other texts)"""
        jt=j if jt is None else jt
        if b[0]<s.x0+1 or b[2]>s.x1-1 or b[1]<s.y0+1 or b[3]>s.y1-1: return False
        for a,_ in s.textes:
            if a[0]-jt<b[2] and b[0]<a[2]+jt and a[1]-jt<b[3] and b[1]<a[3]+jt: return False
        for a in s.zones:
            if a[0]-j<b[2] and b[0]<a[2]+j and a[1]-j<b[3] and b[1]<a[3]+j: return False
        return not any(coupe_seg(b,p,q,j) for p,q in s.segs)
    def degage(s):
        """a line drawn after a number or a note can go through it: the number slides along its own line, the note turns round its point"""
        loin=(-1e4,-1e4,-1e4,-1e4)
        for v,c,hor,l,d,m,p0,p1,w,h,i in s.cotes:
            bx=lambda m:(m-w/2,l+d-h/2,m+w/2,l+d+h/2) if hor else (l-d-h/2,m-w/2,l-d+h/2,m+w/2)
            t=s.textes[i][1]; s.textes[i]=(loin,t); q=m
            if not s.libre(bx(m),.1):
                L=[m+e*k*.5 for k in range(1,int((p1-p0)*2)+1) for e in(1,-1)]; L=[z for z in L if z-w/2-.8>p0 and z+w/2+.8<p1 and p1-p0>PETIT]+[z for k in range(16) for z in(p1+3.4+w/2+k,p0-3.4-w/2-k)]
                q=next((z for j,jt in((1.2,1.6),(.4,1.6),(.3,.8)) for z in L if s.libre(bx(z),j,jt)),None)
                if q is None: s.pb.append(f'cote {t} : un trait la touche, pas de place libre'); q=m
                elif hor: c.X=q-v.X
                else: c.Y=q-v.Y
            s.textes[i]=(bx(q),t)
        for R in s.renvois:
            i,j=R['i'],R['j']; t=s.textes[i][1]; S=s.segs[j:j+2]; s.textes[i]=(loin,t); s.segs[j:j+len(S)]=[((-1e4,-1e4),(-1e4,-1e4))]*len(S); d=R['d']; b,S2=R['boite'](d); ok=lambda b,S,j:s.libre(b,j,j) and not any(coupe_seg(e,p,q,.2) for e,_ in s.textes for p,q in S)
            if not ok(b,S2,.1):
                n=math.hypot(*d); a0=math.atan2(d[1],d[0]); E=[(n*k*math.cos(a0+math.radians(a)),n*k*math.sin(a0+math.radians(a))) for a in(0,8,-8,16,-16,25,-25,35,-35,50,-50,65,-65) for k in(1,1.15,.85,1.3,.7,1.5,1.8)]
                e=next((e for e in E if (e[0]>=0)==(d[0]>=0) and ok(*R['boite'](e),.5)),None)
                if e is None: s.pb.append(f'note {t[:30]} : un trait la touche, pas de place libre')
                else: R['pose'](e); b,S2=R['boite'](e)
            s.textes[i]=(b,t); s.segs[j:j+len(S)]=S2[:len(S)]
    def finit(s,i,n):
        suivi('finit'); s.degage(); [v.calque() for v in s.vues]; suivi('calques')
        for v in s.vues:
            if v.label:
                x,y=v.label_at or ((v.box[0]+v.box[2])/2,v.bas-6.5); w=larg(v.label,3.4)*1.04
                y0=y
                for z in range(26):
                    if s.libre((x-w/2,y-2.4,x+w/2,y+2.4),.8,2.): break
                    y-=1.
                else: s.pb.append(f'titre {v.label} : pas de place'); y=y0
                s.texte(x,y,v.label,3.4,gras=True)
        for v,c,r,t,h,pref in s.marques:
            autres=[(c2,r2) for _,c2,r2,t2,_,_ in s.marques if t2!=t and math.hypot(c2[0]-c[0],c2[1]-c[1])>.5]; proche=lambda q:all(math.hypot(q[0]-c2[0],q[1]-c2[1])-r2>math.hypot(q[0]-c[0],q[1]-c[1])-r+1.2 for c2,r2 in autres)
            w=larg(t,h)*1.04; ok=None
            dedans=[(c[0]+r*.55*math.cos(math.radians(a)),c[1]+r*.55*math.sin(math.radians(a))) for a in(45,135,-45,-135,20,160)] if r>7.5 and pref==45 and h<3.5 else []; ok=next((q for q in dedans if s.libre((q[0]-w/2,q[1]-h/2,q[0]+w/2,q[1]+h/2),.9)),None)
            for an,jm,jt in [] if ok else [(z,1,2.6) for z in(.7,1.5,2.6)]+[(z,1,.9) for z in(.7,1.5,2.6,4)]+[(z,0,.5) for z in(.7,1.5,2.6,4,6,8.5,11)]:
                for a in sorted(range(0,360,15),key=lambda a:abs((a-pref+180)%360-180)):
                    ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a)); q=(c[0]+(r+an+w/2*abs(ca))*ca,c[1]+(r+an+h/2)*sa); b=(q[0]-w/2,q[1]-h/2,q[0]+w/2,q[1]+h/2)
                    if s.libre(b,.9 if jm else .5,jt) and not(jm and (not proche(q) or any(croise((c[0]+(r+.5)*ca,c[1]+(r+.5)*sa),q,*z) for z in s.segs if abs(z[0][0]-c[0])<60 and abs(z[0][1]-c[1])<60))): ok=q; break
                if ok: break
            if ok and not dedans and math.hypot(ok[0]-c[0],ok[1]-c[1])>r+9: s.segs.append((c,ok))
            if not ok: s.pb.append(f'pas de place pour le repère {t}'); ok=(c[0]+r+3,c[1]+r+3)
            b=s.add('DrawViewBalloon','Repere','Repère '+t); b.SourceView=v.v; b.Text=t; b.BubbleShape='None'; b.EndType='None'; b.KinkLength=0; b.OriginX=(c[0]-v.X)/v.k; b.OriginY=(c[1]-v.Y)/v.k; b.X=(ok[0]-v.X)/v.k; b.Y=(ok[1]+1.1-v.Y)/v.k; b.ViewObject.LineVisible=False; b.ViewObject.Fontsize=h; b.ViewObject.Font='osifont'; s.occupe(*ok,w,h,t)
        if os.environ.get('CALIB'): import json; json.dump([(b,t,k) for (b,t),k in zip(s.textes,s.genre)],open(os.environ['CALIB'],'w'))
        T=dict(s.t.EditableTexts); T.update(s.champs,FEUILLE=f'{i} / {n}'); s.t.EditableTexts=T
        for b,t in s.textes:
            if b[0]<s.x0 or b[1]<s.y0 or b[2]>s.x1 or b[3]>s.y1: s.pb.append(f'hors du cadre : {t}')
PETIT=6.4      # mm of paper: a shorter dimension has its arrows and its number outside
def croise(a,b,c,d):
    """do the segments a-b and c-d cross"""
    f=lambda p,q,r:(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]); return f(a,b,c)*f(a,b,d)<0 and f(c,d,a)*f(c,d,b)<0
def touche(a,b,j=0.): return a[0]-j<b[2] and b[0]<a[2]+j and a[1]-j<b[3] and b[1]<a[3]+j
def ech(k): return f'{g(k)}:1' if k>=1 else f'1:{g(1/k)}'
def coupe_seg(b,p,q,j):
    x0,y0,x1,y1=b[0]-j,b[1]-j,b[2]+j,b[3]+j; t0,t1=0.,1.; dx,dy=q[0]-p[0],q[1]-p[1]
    for d,a,lo,hi in ((dx,p[0],x0,x1),(dy,p[1],y0,y1)):
        if abs(d)<1e-9:
            if a<lo or a>hi: return False
        else:
            u,v=(lo-a)/d,(hi-a)/d
            if u>v: u,v=v,u
            t0,t1=max(t0,u),min(t1,v)
            if t0>t1: return False
    return True
class Vue:
    def __init__(s,f,nom,at,k,label,o,coupe=None,detail=None,caches=False,axes=True,ep=FORT,doux=False,taps=None,label_at=None,ecart=9.,jeu=7.5,src=None,locale=None,tranche=0,long=0.,hach=False):
        s.tranche=tranche; s.f,s.k,s.taps=f,float(k),taps or getattr(f.p,'taps',{}); s.coupe_=coupe; s.fond=[]; s.det=None; s.ecart,s.jeu=ecart,jeu; q=coupe or detail or locale; q and s.f.prises.add(q[1])
        R,U=VUES[nom] if isinstance(nom,str) else nom; s.R,s.U=V(*R).normalize(),V(*U).normalize(); s.N=s.R.cross(s.U); sh=f.p.sh
        if coupe:
            base,L,so,n=coupe; v=s.v=f.add('DrawViewSection','Coupe',f'Coupe {L}-{L}'); v.BaseView=base.v; s.src=base.src; v.XSource=[s.src]; v.SectionNormal=n; v.SectionOrigin=so; v.SectionSymbol=L; s.gc=so
        elif detail:
            base,L,c,ray=detail; s.det,s.ray=c,ray; n=base.N; d=f.d; src=getattr(base,'src',None) or f.p.corps; bb=sh.BoundBox; m=bb.Center*n; lo=m-bb.DiagonalLength/2-5
            hi=V(*base.coupe_[2])*n if base.coupe_ else m+bb.DiagonalLength/2+5; T=d.addObject('Part::Cylinder','Decoupe'); T.Label=f'Découpe {L}'; T.Radius=ray; T.Height=hi-lo; T.Placement=A.Placement(s.R*c[0]+s.U*c[1]+n*lo,A.Rotation(V(0,0,1),n))
            C=d.addObject('Part::Common','Loupe'); C.Label=f'Loupe {L}'; C.Base=f.p.lien(src); C.Tool=T; d.recompute(); v=s.v=f.add('DrawViewPart','Vue',f'Détail {L}'); v.XSource=[C]; s.coupe_=base.coupe_
            if C.Shape.isNull() or not C.Shape.Faces: f.pb.append(f'détail {L} : découpe vide')
        elif locale:
            base,L,so,n,(b0,b1)=locale; d=f.d; bb=sh.BoundBox; lo,hi=[max(b0[i],(bb.XMin,bb.YMin,bb.ZMin)[i]-1) for i in range(3)],[min(b1[i],(bb.XMax,bb.YMax,bb.ZMax)[i]+1) for i in range(3)]; i=max(range(3),key=lambda i:abs(n[i]))
            if n[i]>0: hi[i]=so[i]; lo[i]=max(lo[i],so[i]-s.tranche) if s.tranche else lo[i]
            else: lo[i]=so[i]; hi[i]=min(hi[i],so[i]+s.tranche) if s.tranche else hi[i]
            T=d.addObject('Part::Box','Decoupe'); T.Label=f'Découpe {L}'; T.Length,T.Width,T.Height=[b-a for a,b in zip(lo,hi)]; T.Placement=A.Placement(V(*lo),A.Rotation())
            C=d.addObject('Part::Common','Morceau'); C.Label=f'Morceau {L}'; C.Base=f.p.lien(base.src); C.Tool=T; d.recompute(); v=s.v=f.add('DrawViewPart','Coupe',f'Coupe {L}-{L}'); v.XSource=[C]; s.src=C; s.coupe_=(base,L,so,n)
        else: v=s.v=f.add('DrawViewPart','Vue',(label or 'Vue').capitalize()); s.src=src or f.p.corps; v.XSource=[s.src]
        v.Direction=s.N; v.XDirection=s.R; v.ScaleType='Custom'; v.Scale=s.k; v.HardHidden=caches; v.SmoothVisible=doux
        if coupe: v.CutSurfaceDisplay='PatHatch'; v.NameGeomPattern='Diagonal4'; v.HatchScale=.5
        v.X,v.Y=at; vo=v.ViewObject; vo.LineWidth=ep; vo.HiddenWidth=.2; vo.IsoWidth=.18; vo.FaceTransparency=100
        if coupe:
            vo.CutSurfaceTransparency=100; vo.WeightPattern=.13; b=base.v.ViewObject
            for q,w in (('SectionLineFontsize',4.),('SectionLineArrowsize',2.8)):
                for z in (vo,b):
                    if hasattr(z,q): setattr(z,q,w)
        calme(); f.d.recompute()
        suivi('vue',label or nom,at)
        t0=time.time()
        while time.time()-t0<60:        # the edges are looked for by other threads: never read them before the end
            calme()
            if s.nb_aretes(): break
        calme(); suivi('aretes')
        if not coupe: s.gc=v.getGeometricCenter()
        s.cale(sh)
        suivi('cale')
        # paper position
        c=sh.BoundBox.Center; s.X=s.Y=0.; P=s.pts(); us=[p[0] for p in P]; ws=[p[1] for p in P]
        if o is None: du,dw=(min(us)+max(us))/2,(min(ws)+max(ws))/2
        else: q=V(*o)-s.gc; du,dw=q*s.R,q*s.U
        s.X,s.Y=at[0]-du*s.k,at[1]-dw*s.k; v.X,v.Y=s.X,s.Y
        s.f0=(s.X,s.Y); s.o=(s.gc*s.R,s.gc*s.U)      # model coordinates (u, w) of the middle of the view
        s.box=(s.X+min(us)*s.k,s.Y+min(ws)*s.k,s.X+max(us)*s.k,s.Y+max(ws)*s.k); s.rang=dict(H=0,B=0,G=0,D=0); s.decal=dict(H=0,B=0,G=0,D=0)
        for l in s.lignes(): f.segs+=list(zip(l,l[1:]))
        if coupe and base is not None: base.trait_coupe(L,so,n,long,v)
        s.fils=[]
        if detail and base.coupe_: s.hachure(base.coupe_[2],base.coupe_[3])
        if locale: s.hachure(so,n)
        if coupe and hach:       # TechDraw leaves out some cut faces: hatching made here
            v.CutSurfaceDisplay='Color'; m=sh.BoundBox.DiagonalLength+9; q=Part.makeBox(2*m,2*m,m,V(-m,-m,-m)); q.Placement=A.Placement(so,A.Rotation(V(0,0,1),n)); s.hachure(so,n,sh.common(q).Faces)
        if coupe or locale: s.coutures()
        suivi('box')
        if axes: s.axes()
        suivi('axes'); s.label,s.label_at,s.bas=label,label_at,s.box[1]
    def cale(s,sh):
        """the middle that TechDraw takes for the view can be some hundredths beside the box of the model: found again on the corners"""
        o=(s.gc*s.R,s.gc*s.U); M=[(v.Point*s.R-o[0],v.Point*s.U-o[1]) for v in sh.Vertexes]; N={}; L=[]
        while len(L)<150:
            try: p=s.v.getVertexByIndex(len(L)).Point; L.append((p.x,p.y))
            except BaseException: break
        for x,y in L:
            for q in {(round(a-x,3)+0.,round(b-y,3)+0.) for a,b in M if abs(a-x)<.4 and abs(b-y)<.4}: N[q]=N.get(q,0)+1
        if N:
            q=max(N,key=lambda k:(N[k],-abs(k[0])-abs(k[1])))
            if N[q]>=3: s.gc=s.gc+s.R*q[0]+s.U*q[1]
    # ---- what the view shows
    def nb_aretes(s):
        try: s.v.getEdgeByIndex(0); return True
        except BaseException: return False
    def aretes(s):
        """edges of the view, read once: they do not change after the view is made"""
        if getattr(s,'_ar',None): return s._ar
        L=[]
        while 1:
            try: L.append(s.v.getEdgeByIndex(len(L)))
            except BaseException: s._ar=L; return L
    def pts(s):
        """points of the edges, from the middle of the view, not scaled"""
        return [(p.x,p.y) for e in s.aretes() for p in e.discretize(2 if e.Curve.__class__.__name__=='Line' else 24)]
    def lignes(s): return [[(s.X+p.x*s.k,s.Y+p.y*s.k) for p in e.discretize(2 if e.Curve.__class__.__name__=='Line' else 72)] for e in s.aretes()]
    def som(s):
        if getattr(s,'_so',None): return s._so
        L=[]
        while 1:
            try: p=s.v.getVertexByIndex(len(L)).Point; L.append((p.x+s.o[0],p.y+s.o[1]))
            except BaseException: s._so=L; return L
    def pap(s,u,w): return s.X+(u-s.o[0])*s.k,s.Y+(w-s.o[1])*s.k
    def uw(s,P): P=V(*P) if not isinstance(P,A.Vector) else P; return P*s.R,P*s.U
    def loc(s,u,w): return V(u-s.o[0],w-s.o[1],0)
    # ---- thin lines: axes, threads, pitch circles
    def calque(s):
        """lines of a section that TechDraw must not see: a line that ends inside the cut metal removes its hatching"""
        if not s.fond: return
        x0,y0,x1,y1=s.box[0]-32,s.box[1]-32,s.box[2]+32,s.box[3]+32
        if s.det: r=s.ray*s.k; c=s.pap(*s.det); x0,y0,x1,y1=c[0]-r-2,c[1]-r-2,c[0]+r+2,c[1]+r+2
        T={4:'5 1 1 1',1:'',2:'2 1'}; b=''
        for P,n,ep in s.fond: b+='<path d="M'+'L'.join(f'{x-x0:.3f} {y1-y:.3f}' for x,y in P)+f'" fill="none" stroke="#000" stroke-width="{ep}"'+(f' stroke-dasharray="{",".join(g(float(z)/1) for z in T[n].split())}"' if T[n] else '')+'/>'
        o=s.f.svg((x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0,b,'Axes et hachures - '+s.v.Label)
        if hasattr(o,'Owner'): o.Owner=s.v; o.X=(x0+x1)/2-s.X; o.Y=(y0+y1)/2-s.Y
    def hachure(s,o,n,F=None,pas=2.2):
        """hatching of a detail of a section (TechDraw makes none): lines at 45 degrees in the cut faces, inside the circle"""
        d=n*V(*o); F=[x for x in F or (s.v.XSource[0] if s.det else s.src).Shape.Faces if x.Surface.__class__.__name__=='Plane' and abs(abs(x.Surface.Axis.normalize()*n)-1)<1e-6 and abs(x.CenterOfMass*n-d)<1e-3]; W=[w for x in F for w in x.Wires]
        if not W: s.f.pb.append(f'coupe sans matière : {s.v.Label}')
        C=s.pap(*s.det) if s.det else ((s.box[0]+s.box[2])/2,(s.box[1]+s.box[3])/2); r=s.ray*s.k-.2 if s.det else math.hypot(s.box[2]-s.box[0],s.box[3]-s.box[1]); S=[]
        for w in W:
            for e in w.Edges:
                P=[s.pap(*s.uw(p)) for p in (e.discretize(120) if e.Curve.__class__.__name__!='Line' else [z.Point for z in e.Vertexes])]; S+=list(zip(P,P[1:]))
        for i in range(int((-1.42*r)//pas),int((1.42*r)//pas)+1):      # x - y = c
            c=C[0]-C[1]+i*pas*math.sqrt(2); h=(c-(C[0]-C[1]))/math.sqrt(2)
            if abs(h)>=r: continue
            L=[]
            for a,b in S:
                fa,fb=a[0]-a[1]-c,b[0]-b[1]-c
                if (fa>0)!=(fb>0): z=fa/(fa-fb); L.append(((a[0]+z*(b[0]-a[0]))+(a[1]+z*(b[1]-a[1])))/math.sqrt(2))
            L.sort(); m=(C[0]+C[1])/math.sqrt(2); e=math.sqrt(r*r-h*h)
            for u,v in zip(L[::2],L[1::2]):
                u,v=max(u,m-e),min(v,m+e)
                if v-u>.05: k=c/math.sqrt(2); s.fond.append(([((q_+k)/math.sqrt(2),(q_-k)/math.sqrt(2)) for q_ in (u,v)],1,.13))
    def ligne(s,a,b,n=4,ep=AXE):
        if s.coupe_ or s.det:
            if s.det:
                p,q=[(z[0]-s.det[0],z[1]-s.det[1]) for z in (a,b)]; d=(q[0]-p[0],q[1]-p[1]); A_=d[0]**2+d[1]**2; B_=p[0]*d[0]+p[1]*d[1]; D_=B_**2-A_*(p[0]**2+p[1]**2-s.ray**2)
                if D_<=0: return
                l,h=max(0,(-B_-math.sqrt(D_))/A_),min(1,(-B_+math.sqrt(D_))/A_)
                if h-l<1e-3: return
                a,b=(a[0]+l*d[0],a[1]+l*d[1]),(a[0]+h*d[0],a[1]+h*d[1])
            s.fond.append(([s.pap(*a),s.pap(*b)],n,ep)); s.f.segs.append((s.pap(*a),s.pap(*b))); return
        s._so=None; t=s.v.makeCosmeticLine(s.loc(*a),s.loc(*b),1,ep,NOIR); s.style(t,n); p,q=s.pap(*a),s.pap(*b); s.f.segs.append((p,q))
    def style(s,t,n):
        if n!=1: c=s.v.getCosmeticEdge(t); f=dict(c.Format); f['lineNumber']=n; f['style']=n; c.Format=f
        s.v.refreshAllCosmetic()
    def cercle(s,u,w,r,a0=None,a1=None,n=4,ep=AXE):
        if s.coupe_ or s.det:
            c=s.pap(u,w); L=[(c[0]+r*s.k*math.cos(math.radians(a)),c[1]+r*s.k*math.sin(math.radians(a))) for a in [(a0 or 0)+((a1 if a1 is not None else 360)-(a0 or 0))*i/60 for i in range(61)]]; s.fond.append((L,n,ep)); s.f.segs+=list(zip(L,L[1:])); return
        s._so=s._ar=None; t=s.v.makeCosmeticCircle(s.loc(u,w),r,1,ep,NOIR) if a0 is None else s.v.makeCosmeticCircleArc(s.loc(u,w),r,a0,a1,1,ep,NOIR); s.style(t,n)
        c=s.pap(u,w); L=[(c[0]+r*s.k*math.cos(math.radians(a)),c[1]+r*s.k*math.sin(math.radians(a))) for a in [(a0 or 0)+((a1 if a1 is not None else 360)-(a0 or 0))*i/36 for i in range(37)]]; s.f.segs+=list(zip(L,L[1:]))
    def cache(s,u0,w0,u1,w1):
        """hides the straight edges inside a small box: joins of a rounding, not real edges"""
        for i,e in enumerate(s.aretes()):
            if e.Curve.__class__.__name__=='Line' and all(u0<=z.Point.x+s.o[0]<=u1 and w0<=z.Point.y+s.o[1]<=w1 for z in e.Vertexes): s.v.formatGeometricEdge(i,1,.18,NOIR,0)
    def axe(s,a,b,d=3.):
        p=math.hypot(b[0]-a[0],b[1]-a[1]); e=d/s.k/p; s.ligne((a[0]-(b[0]-a[0])*e,a[1]-(b[1]-a[1])*e),(b[0]+(b[0]-a[0])*e,b[1]+(b[1]-a[1])*e))
    def cercles_vus(s): return [(e.Curve.Center.x+s.o[0],e.Curve.Center.y+s.o[1],e.Curve.Radius) for e in s.aretes() if e.Curve.__class__.__name__=='Circle']
    def coutures(s):
        """a round hole cut along its axis shows the seam of its cylinder, a thick line on the axis: hidden"""
        k=max(range(3),key=lambda i:abs(s.N[i]))
        if abs(s.N[k])<.99999: return
        so=s.coupe_[2]; Z=[]
        for j in range(3):
            if j==k: continue
            for t in trous(s.f.p.sh,j):
                if abs(t.at[k]-so[k])>.06: continue
                for _,lo,hi in t.pas+t.cones:
                    p,q=V(t.at),V(t.at); p[j],q[j]=lo-.02,hi+.02; Z.append((s.uw(p),s.uw(q)))
        for i,e in enumerate(s.aretes()):
            if e.Curve.__class__.__name__!='Line': continue
            P=[(z.Point.x+s.o[0],z.Point.y+s.o[1]) for z in e.Vertexes]
            if any(all(min(a[0],b[0])-.03<=p[0]<=max(a[0],b[0])+.03 and min(a[1],b[1])-.03<=p[1]<=max(a[1],b[1])+.03 for p in P) for a,b in Z): s.v.formatGeometricEdge(i,1,.18,NOIR,0)
    def axes(s):
        k=max(range(3),key=lambda i:abs(s.N[i]))
        if abs(s.N[k])<.99999: return
        sh=s.f.p.sh; C=s.cercles_vus(); s.trous=[]
        for t in trous(sh,k):
            u,w=s.uw(t.at); r=[d for d,*_ in t.pas if any(abs(c[0]-u)<.02 and abs(c[1]-w)<.02 and abs(c[2]-d/2)<.02 for c in C)]
            if not r or s.det and math.hypot(u-s.det[0],w-s.det[1])>s.ray: continue
            s.trous.append(t); m=max(r)/2+1.8/s.k; s.ligne((u-m,w),(u+m,w)); s.ligne((u,w-m),(u,w+m))
            for d in r:
                if d in s.taps: s.cercle(u,w,nominal(s.taps[d])/2,100,350,1,FIN)
        if s.coupe_:        # holes cut along their axis
            so=s.coupe_[2]
            for j in range(3):
                if j==k: continue
                for t in trous(sh,j):
                    if abs(t.at[k]-so[k])>.06: continue
                    p,q=V(t.at),V(t.at); p[j],q[j]=t.b,t.h; a,b=s.uw(p),s.uw(q); s.axe(a,b,2.5); n=(1,0) if abs(a[0]-b[0])<1e-6 else (0,1)
                    for d,lo,hi in t.pas:
                        if d in s.taps:
                            r=nominal(s.taps[d])/2; N3=s.R if n==(1,0) else s.U; e=V(0,0,0); e[j]=1; q0=V(t.at); q0[j]=0; m=max(12,int((hi-lo)*4)); pas=(hi-lo)/m; z0=q0+e*(lo-1)-V(1,1,1)*(r+2)+e*(r+2); T_=[2*r+4]*3; T_[j]=hi-lo+2; bloc=sh.common(Part.makeBox(*T_,z0))
                            for z in (r,-r):      # only where there is material beside the thread
                                D=[bloc.isInside(q0+e*(lo+pas*(i+.5))+N3*((r+d/2)/2*(1 if z>0 else -1)),.001,False) for i in range(m)]; i=0
                                while i<m:
                                    if not D[i]: i+=1; continue
                                    i0=i
                                    while i<m and D[i]: i+=1
                                    a,b=[tuple(c+z*n_ for c,n_ in zip(s.uw(q0+e*(lo+pas*i_)),n)) for i_ in(i0,i)]; s.ligne(a,b,1,FIN)
    def trait_coupe(s,L,so,n,long=0.,v=None):
        """keeps the place of the section line that TechDraw draws"""
        u,w=s.uw(so); d=(n*s.R,n*s.U); p=s.pap(u,w); e=(-d[1],d[0]); l=max(s.box[2]-s.box[0],s.box[3]-s.box[1])
        lo=min(((x-p[0])*e[0]+(y-p[1])*e[1]) for x in (s.box[0],s.box[2]) for y in (s.box[1],s.box[3])); hi=max(((x-p[0])*e[0]+(y-p[1])*e[1]) for x in (s.box[0],s.box[2]) for y in (s.box[1],s.box[3]))
        
        if long: v.SectionLineStretch=(hi-lo+2*long)/(hi-lo); lo,hi=lo-long,hi+long
        a,b=[(p[0]+t*e[0],p[1]+t*e[1]) for t in (lo-10,hi+10)]; s.f.segs.append((a,b))
        for q in (a,b): c=(q[0]+d[0]*10,q[1]+d[1]*10); s.f.segs.append((q,c)); s.f.occupe(c[0]+d[0]*3.2,c[1]+d[1]*3.6-(.7 if abs(d[0])>.7 else 0),3.6,4.4,L)
    def trait_dessine(s,L,so,n):
        """section line drawn by the library, for a local section"""
        s.trait_coupe(L,so,n); u,w=s.uw(so); d=(n*s.R,n*s.U); p=s.pap(u,w); hor=abs(d[1])>.5; s.traits=getattr(s,'traits',[]); m=p[1 if hor else 0]; x=3 if any(h==hor and abs(z-m)<17 for h,z in s.traits) else 10; s.traits.append((hor,m)); a,b=((s.box[0]-x,p[1]),(s.box[2]+x,p[1])) if hor else ((p[0],s.box[1]-x),(p[0],s.box[3]+x)); s.fond.append(([a,b],4,.25))
        for q in (a,b):
            c=(q[0]+d[0]*6.5,q[1]+d[1]*6.5); s.fond.append(([q,c],1,.3)); s.fond+=[([q,(q[0]+d[0]*2.6+e*d[1],q[1]+d[1]*2.6+e*d[0])],1,.3) for e in (.5,-.5,.25,-.25,0)]; s.f.svg(c[0]+d[0]*3.4,c[1]+d[1]*3.4,5,5,f'<text x="2.5" y="4.1" font-family="osifont" font-size="5.4" text-anchor="middle">{L}</text>','Lettre '+L)
    # ---- dimensions: always on points of the view
    def sommet(s,u=None,w=None,pu=None,pw=None,tol=None):
        """name of a point of the view at u (or w, or both), the nearest to (pu, pw)"""
        tol=tol or (.03 if s.det else .012); S=s.som(); q=[i for i,p in enumerate(S) if (u is None or abs(p[0]-u)<tol) and (w is None or abs(p[1]-w)<tol)]
        if q:
            i=min(q,key=lambda i:(round(max(abs(S[i][0]-u) if u is not None else 0,abs(S[i][1]-w) if w is not None else 0),3))*1e6+((S[i][0]-pu)**2 if pu is not None and u is None else 0)+((S[i][1]-pw)**2 if pw is not None and w is None else 0))
            if max(abs(S[i][0]-u) if u is not None else 0,abs(S[i][1]-w) if w is not None else 0)>.003: return s.ajoute(S[i][0] if u is None else u,S[i][1] if w is None else w),True     # TechDraw puts some corners 0.01 mm beside
            return 'Vertex%d'%i,False
        for cu,cw,r in s.cercles_vus():     # limit of a circle
            for x,y in ((cu-r,cw),(cu+r,cw),(cu,cw-r),(cu,cw+r),(cu,cw)):
                if (u is None or abs(x-u)<tol) and (w is None or abs(y-w)<tol): return s.ajoute(x,y),True
        for e in s.aretes():                # limit of a curve, or a point on a line
            L=[(p.x+s.o[0],p.y+s.o[1]) for p in e.discretize(200)] if e.Curve.__class__.__name__!='Line' else [(p.Point.x+s.o[0],p.Point.y+s.o[1]) for p in e.Vertexes]
            for x,y in L:
                if (u is None or abs(x-u)<tol) and (w is None or abs(y-w)<tol): return s.ajoute(x,y),True
        o=getattr(s,'orig',None)
        if o and (u is None or abs(o[0]-u)<tol) and (w is None or abs(o[1]-w)<tol): return s.ajoute(*o),True
        return None,False
    def ajoute(s,u,w):
        s._so=None; s.v.makeCosmeticVertex(s.loc(u,w)); s.v.refreshAllCosmetic(); return 'Vertex%d'%(len(s.som())-1)
    def cote(s,ty,refs,x,y,spec,h=H,style='ISO Oriented',ext='Normal'):
        c=s.f.add('DrawViewDimension','Cote'); c.Type=ty; c.References2D=[(s.v,r) for r in refs]; c.FormatSpec=spec; c.Arbitrary='%' not in spec; c.X=x-s.X; c.Y=y-s.Y; o=c.ViewObject; o.StandardAndStyle=style; o.Font='osifont'; o.Fontsize=h; o.Arrowsize=2.6; o.LineWidth=FIN; o.RenderingExtent=ext; o.AllowSnap=False; c.recompute(); return c
    def _lin(s,hor,a,b,cote,rang,at,t,h,dec,pa,pb,attendu=None):
        """a, b = values along the dimension; pa, pb = where to take them, across"""
        f=s.f; i=0 if hor else 1; sg=1 if cote in'HD' else -1; bord={'H':s.box[3],'B':s.box[1],'G':s.box[0],'D':s.box[2]}[cote]
        if rang is None: rang=s.rang[cote]; s.rang[cote]+=1
        else: s.rang[cote]=max(s.rang[cote],rang+1)
        l=bord+sg*((s.ecart if hor else getattr(s,'ecartv',s.ecart))+s.jeu*rang) if at is None else at
        loin=1e4*sg; R=[]
        for v,p in ((a,pa),(b,pb)):
            n,neuf=s.sommet(u=v if hor else None,w=None if hor else v,pu=None if hor else (p if p is not None else loin),pw=(p if p is not None else loin) if hor else None)
            if n is None: f.pb.append(f'cote {g(abs(b-a))} : rien à {"u" if hor else "w"}={v} dans {s.v.Label}'); return
            R.append(n)
        p0,p1=sorted((s.pap(a,0)[0],s.pap(b,0)[0]) if hor else (s.pap(0,a)[1],s.pap(0,b)[1])); spec=t.replace('<>','%.2w').replace('%.2w','\0').replace('%','%%').replace('\0','%.2w'); lisible=t.replace('<>',g(abs(b-a))); w=larg(lisible,h); m=(p0+p1)/2+dec
        d=h*.9; bx=lambda m,l,e=0.:(m-w/2,l+d-h/2-e,m+w/2,l+d+h/2) if hor else (l-d-h/2,m-w/2,l-d+h/2+e,m+w/2)
        if at is None:
            l+=s.decal[cote]; lig=lambda l:((min(p0,m-w/2),l-.6,max(p1,m+w/2),l+.6) if hor else (l-.6,min(p0,m-w/2),l+.6,max(p1,m+w/2)))
            for z in range(24):       # not over a text, nor on top of another dimension
                if any(touche(lig(l),b,.3) for b,_ in f.textes) or any(h_==hor and abs(l-l_)<5.6 and p0<b_-.5 and a_<p1-.5 for h_,l_,a_,b_ in f.lignes_cote): l+=sg; s.decal[cote]+=sg
                else: break
        if not dec:
            if w+1.2>p1-p0 or p1-p0<PETIT: m=next((q for q in (p1+3.6+w/2,p0-3.6-w/2) if f.libre(bx(q,l),.3)),p1+3.6+w/2)
            elif not f.libre(bx(m,l),.35):
                m=next((z for j,jt in((1.2,1.6),(.35,.8)) for k in range(1,int(p1-p0)) for z in(m+k,m-k) if z+w/2+.8<p1 and z-w/2-.8>p0 and f.libre(bx(z,l),j,jt)),m)
        z=0 if ',' in lisible else .125*h; x,y=(m,l+d-z) if hor else (l-d+z,m); c=s.cote('DistanceX' if hor else 'DistanceY',R,x,y,spec,h)
        val=c.getRawValue(); f.lignes_cote.append((hor,l,p0,p1))
        suivi('cote',a,b)
        if abs(val-abs(b-a))>.006: f.pb.append(f'cote {g(abs(b-a),3)} mesurée {g(val,3)} dans {s.v.Label}')
        if cote=='B': s.bas=min(s.bas,l)
        if hor: f.occupe(m,l+d,w,h,lisible)
        else: f.occupe(l-d,m,h,w,lisible)
        f.cotes.append((s,c,hor,l,d,m,p0,p1,w,h,len(f.textes)-1))
        lo,hi=min(p0,m-w/2)-(0 if p1-p0>w+7 else 5),max(p1,m+w/2)+(0 if p1-p0>w+7 else 5); f.segs.append(((lo,l),(hi,l)) if hor else ((l,lo),(l,hi))); S=s.som()
        for n in R:
            q=s.pap(*S[int(n[6:])]); z=q[i]; f.segs.append(((z,q[1]),(z,l+sg*1.5)) if hor else ((q[0],z),(l+sg*1.5,z)))
        return c
    def h(s,a,b,cote='B',rang=None,t='<>',at=None,h=H,dec=0.,pa=None,pb=None): return s._lin(True,a,b,cote,rang,at,t,h,dec,pa,pb)
    def w(s,a,b,cote='G',rang=None,t='<>',at=None,h=H,dec=0.,pa=None,pb=None): return s._lin(False,a,b,cote,rang,at,t,h,dec,pa,pb)
    def suite(s,vals,cote='B',rang=None,**k):
        """chain of dimensions on one line"""
        if rang is None: rang=s.rang[cote]
        for a,b in zip(vals,vals[1:]): (s.h if cote in'HB' else s.w)(a,b,cote,rang,**k)
    def dep(s,zero,vals,cote='B',rang=None,**k):
        """each value from the same zero, one line each"""
        for v in vals: (s.h if cote in'HB' else s.w)(zero,v,cote,rang if rang is None else rang,**k); rang=None if rang is None else rang+1
    def cercle_de(s,u,w,r,tol=.02):
        for i,e in enumerate(s.aretes()):
            if e.Curve.__class__.__name__=='Circle' and abs(e.Curve.Radius-r)<tol and abs(e.Curve.Center.x+s.o[0]-u)<tol and abs(e.Curve.Center.y+s.o[1]-w)<tol: return i
    def _rond(s,ty,u,w,r,d,t,h):
        i=s.cercle_de(u,w,r)
        if i is None: s.f.pb.append(f'{ty} {g(r)} : pas de cercle en ({g(u)}, {g(w)}) dans {s.v.Label}'); return
        c=s.pap(u,w); x,y=c[0]+d[0],c[1]+d[1]; L=t.replace('<>',g(r*(2 if ty=='Diameter' else 1))); w_=larg(L,h); l=math.hypot(*d); a=(c[0]+r*s.k*d[0]/l,c[1]+r*s.k*d[1]/l)
        X=x+(w_/2 if d[0]>=0 else -w_/2); o=s.cote(ty,[f'Edge{i}'],X,y,t.replace('<>','%.2w'),h,'ISO Referencing','Minimal'); s.f.occupe(X,y,w_,h*1.4,L); s.f.segs.append((a,(x,y-h*.8)))
        def boite(d): l=math.hypot(*d); x,y=c[0]+d[0],c[1]+d[1]; X=x+(w_/2 if d[0]>=0 else -w_/2); return (X-w_/2,y-h*.7,X+w_/2,y+h*.7),[((c[0]+r*s.k*d[0]/l,c[1]+r*s.k*d[1]/l),(x,y-h*.8))]
        def pose(d): b,_=boite(d); o.X=(b[0]+b[2])/2-s.X; o.Y=(b[1]+b[3])/2-s.Y
        s.f.renvois.append(dict(i=len(s.f.textes)-1,j=len(s.f.segs)-1,d=d,boite=boite,pose=pose))
    def dia(s,u,w,d,vers,t='Ø<>',h=H): s._rond('Diameter',u,w,d/2,vers,t,h)
    def ray(s,u,w,r,vers,t='R<>',h=H): s._rond('Radius',u,w,r,vers,t,h)
    def angle(s,c,a,b,r,t='<>',h=H,dec=0.):
        """angle at the point c between the points a and b (model u, w); r = radius of the arc on the paper"""
        R=[s.sommet(u=p[0],w=p[1])[0] or s.ajoute(*p) for p in (a,c,b)]; f=lambda p:math.atan2(p[1]-c[1],p[0]-c[0]); m0,m1=f(a),f(b); d=(m1-m0+math.pi)%(2*math.pi)-math.pi; m=m0+d/2+math.radians(dec); C=s.pap(*c); L=t.replace('<>',g(abs(math.degrees(d)))+'°'); x,y=C[0]+(r+h)*math.cos(m),C[1]+(r+h)*math.sin(m)
        s.cote('Angle3Pt',R,x,y,t.replace('<>','%.2w'),h); s.f.occupe(x,y,larg(L,h)*max(.5,abs(math.sin(m))),h*1.6,L); q=[(C[0]+r*math.cos(m0+d*i/12),C[1]+r*math.sin(m0+d*i/12)) for i in range(13)]; s.f.segs+=list(zip(q,q[1:]))
    # ---- notes with an arrow, marks, symbols
    def rep(s,u,w,d,t,h=2.8,bout='Filled arrow',droite=None,patte=3.,papier=False,vide=False):
        """leader from the point (u, w) by d = (dx, dy) on the paper, then the text"""
        t=coord(t); a=(u,w) if papier else s.pap(u,w); dr=d[0]>=0 if droite is None else droite; sg=1 if dr else -1; b=(a[0]+d[0],a[1]+d[1]); L=larg(t,h) if t.strip() else 0; X=b[0]+sg*(patte+1+L/2)
        o=s.f.add('DrawViewBalloon','Note','Note - '+t.split('\n')[0][:30]); o.SourceView=s.v; o.Text=t; o.BubbleShape='None'; o.EndType=bout; o.EndTypeScale=.55; o.KinkLength=patte; o.OriginX=(a[0]-s.X)/s.k; o.OriginY=(a[1]-s.Y)/s.k; o.X=(X-s.X)/s.k; o.Y=(b[1]-s.Y)/s.k; q=o.ViewObject; q.Fontsize=h; q.Font='osifont'; q.LineWidth=FIN
        n=t.count('\n')+1; s.f.occupe(X,b[1]-1.1,L,h*(1+2.05*(n-1)),t); s.f.segs+=[(a,b),(b,(b[0]+sg*patte,b[1]))]
        def boite(d): b=(a[0]+d[0],a[1]+d[1]); X=b[0]+sg*(patte+1+L/2); H_=h*(1+2.05*(n-1)); return (X-L/2,b[1]-1.1-H_/2,X+L/2,b[1]-1.1+H_/2),[(a,b),(b,(b[0]+sg*patte,b[1]))]
        def pose(d): o.X=(a[0]+d[0]+sg*(patte+1+L/2)-s.X)/s.k; o.Y=(a[1]+d[1]-s.Y)/s.k
        if t.strip() and not papier: s.f.renvois.append(dict(i=len(s.f.textes)-1,j=len(s.f.segs)-2,d=d,boite=boite,pose=pose))
        return b[0]+sg*(patte+1),b[1]
    def marque(s,u,w,t,r=0.,pref=45,h=2.8): s.f.marques.append((s,s.pap(u,w),r*s.k,t,h,pref))
    def origine(s,u=0,w=0,noms='XY',l=9.,sens=(1,1),saut=None):
        """small axes at the zero of the coordinates"""
        x,y=s.pap(u,w); a,b=sens; z=l+7       # saut = (from, to): the vertical arrow is left out there, on the paper
        def fl(dx,dy,saut=None):
            T=[(1.2,saut[0]),(saut[1],l)] if saut else [(0,l)]
            return ''.join(f'<path d="M{z+p*dx} {z+p*dy}L{z+q*dx} {z+q*dy}" stroke="#c00" stroke-width=".35"/>' for p,q in T)+f'<path d="M{z+(l+2.4)*dx} {z+(l+2.4)*dy}L{z+l*dx-.7*dy} {z+l*dy-.7*dx}L{z+l*dx+.7*dy} {z+l*dy+.7*dx}Z" fill="#c00"/>'
        T=lambda x,y,t:''.join(f'<text x="{z+x:.2f}" y="{z-y+1.3:.2f}" font-family="osifont" font-size="3.8" {q} text-anchor="middle">{t}</text>' for q in('fill="#fff" stroke="#fff" stroke-width=".5"','fill="#c00"')); cX,cY=(a*(l+1.),b*2.7),(a*2.5,b*(l+1.))      # beside the arrows
        s.orig=(u,w); s.f.svg(x,y,2*z,2*z,fl(a,0)+fl(0,-b,saut)+f'<circle cx="{z}" cy="{z}" r=".9" fill="none" stroke="#c00" stroke-width=".3"/>'+T(*cX,noms[0])+T(*cY,noms[1]),'Origine des cotes')
        for p,q in (((x+cX[0],y+cX[1]),(x+a*(l+2.4),y)),((x+cY[0],y+cY[1]),(x,y+b*(l+2.4)))): s.f.occupe(*p,2.6,3.2,'origine'); s.f.segs.append(((x,y),q))
    def table_trous(s,x,y,titre=None,taps=None,ordre=None,zero=(0,0),sens=(1,1),fmt=None,noms='XY',filtre=None,texte=None,h=2.6,lettres='ABCDEFGHJKLMNP',ligne=5.,coupe_en=None,dep0=0):
        """hole table in the way of SolidWorks: one letter for each kind, a number for each hole; the marks go on the view"""
        taps=taps or s.taps; T=[t for t in s.trous if not filtre or filtre(t)]; K={}
        for t in T: K.setdefault(texte(t) if texte else txt_trou(t,taps,inv=max(s.N,key=abs)<0,dos='dessous' if s.N.z>.9 else 'au dos'),[]).append(t)
        cle=ordre or (lambda k:(-len(K[k]),K[k][0].d)); L=[]; n=0
        dispo=[c for c in lettres if c not in s.f.prises]; s.f.p.lettre=D=getattr(s.f.p,'lettre',{})
        for i,k in enumerate(sorted(K,key=cle)):
            D[lettres[i+dep0]]=dispo[i+dep0]
            q=[(t,)+s.uw(t.at) for t in K[k]]; q.sort(key=lambda z:(-round(z[2],2),round(z[1],2)))
            for j,(t,u,w) in enumerate(q,1):
                m=dispo[i+dep0]+(str(j) if len(q)>1 else ''); L.append([m,g(sens[0]*(u-zero[0])),g(sens[1]*(w-zero[1])),k]); vu=[d for d,*_ in t.pas if s.cercle_de(u,w,d/2) is not None]; s.marque(u,w,m,max(max(vu)/2,nominal(taps[t.d])/2 if t.d in taps else 0),45)
        tt=['Rep.',noms[0],noms[1],'Trou']; c=coupe_en or max(1,len(L)); b=y; X=x
        for i in range(0,len(L),c): X,b2=s.f.tableau(X if not i else X+3,y,(titre or 'TROUS, DEPUIS L\'ORIGINE') if not i else ' ',tt,L[i:i+c],h,ligne); b=min(b,b2)
        return X,b
# ---------------------------------------------------------------- tolerance frames, roughness, datum letters
def jeton(t,h=2.6):
    """'<PLAN|0,05>' '<PERP|0,02|A>' '<Ra 1,6>' '<=B>' and plain text -> (svg, width), baseline in the middle at y = h*1.1"""
    y=h*1.15; x=0; s=''; T=lambda x,t,k=1.:f'<text x="{x:.2f}" y="{y+h*.42*k:.2f}" font-family="osifont" font-size="{h*1.36*1.18*k:.2f}">{html.escape(t,False)}</text>'      # x 1.18: the text of a symbol comes out 15 % too small
    for q in re.split(r'(<[^>]*>)',t):
        if not q: continue
        if q[0]!='<': q=q.rstrip()+' '; s+=T(x,q); x+=larg(q,h)*1.07+.6; continue
        if q[1]=='=' and x: s+=f'<path d="M{x:.2f} {y:.2f}L{x+1.3*h:.2f} {y:.2f}" stroke="#000" stroke-width=".25"/>'; x+=1.3*h
        q=q[1:-1]
        if q.startswith('Ra'):
            L=larg(q,h*.85); P=lambda a,b:f'{x+a*h:.2f} {y-b*h:.2f}'; s+=f'<path d="M{P(.15,.1)}L{P(.55,-.6)}L{P(1.35,.85)}L{x+2*h+L-.2:.2f} {y-.85*h:.2f}M{P(.15,.1)}L{P(.95,.1)}" fill="none" stroke="#000" stroke-width=".25"/><text x="{x+1.5*h:.2f}" y="{y+h*.4:.2f}" font-family="osifont" font-size="{h*1.16*1.18:.2f}">{q}</text>'; x+=2*h+L+.6; continue
        for i,c in enumerate(q.split('|')):
            sym=i==0 and c[0]!='='; c=c.lstrip('='); L=2*h if sym else larg(c,h)+1.1*h; s+=f'<rect x="{x:.2f}" y="{y-h:.2f}" width="{L:.2f}" height="{2*h:.2f}" fill="none" stroke="#000" stroke-width=".25"/>'; m=x+h
            if not sym: s+=T(x+.55*h,c)
            else:
                P=lambda a,b:f'{m+a*h:.2f} {y-b*h:.2f}'; O=lambda r:f'<circle cx="{m:.2f}" cy="{y:.2f}" r="{r*h:.2f}" fill="none" stroke="#000" stroke-width=".25"/>'; tr=lambda d:f'<path d="{d}" fill="none" stroke="#000" stroke-width=".25"/>'
                s+={'PLAN':tr(f'M{P(-.7,-.35)}L{P(.35,-.35)}L{P(.7,.35)}L{P(-.35,.35)}Z'),'PERP':tr(f'M{P(-.6,-.5)}L{P(.6,-.5)}M{P(0,-.5)}L{P(0,.6)}'),'COAX':O(.32)+O(.62),'POS':O(.4)+tr(f'M{P(-.7,0)}L{P(.7,0)}M{P(0,-.7)}L{P(0,.7)}'),'PARA':tr(f'M{P(-.45,-.55)}L{P(.05,.55)}M{P(-.05,-.55)}L{P(.45,.55)}')}[c]
            x+=L
        x+=.4
    return s,x
def rep_iso(s,u,w,d,rangs,h=2.6,**k):
    """leader with tolerance frames or roughness signs in its rows"""
    droite=k.get('droite',d[0]>=0); x,y=s.rep(u,w,d,' ',h,**k); x-=(3.1 if rangs[0][0]=='<' else 0)*(1 if droite else -1); S=[jeton(r,h) for r in rangs]; W=max(q[1] for q in S)+.4; hh=2.45*h
    s.f.svg(x+(W/2 if droite else -W/2),y-hh*(len(S)-1)/2,W,hh*len(S),''.join(f'<g transform="translate({0.2 if droite else W-q[1]-.2:.2f} {i*hh:.2f})">{q[0]}</g>' for i,q in enumerate(S)),'Tolérance - '+rangs[0][:30]); s.f.occupe(x+(W/2 if droite else -W/2),y-hh*(len(S)-1)/2,W,hh*len(S)-.8,rangs[0])
Vue.rep_iso=rep_iso
def reference(s,u,w,d,lettre,l=5.):
    """datum sign on a face"""
    x,y=s.pap(u,w); n=math.hypot(*d); a,b=d[0]/n,d[1]/n; z=l+7; P=lambda p,q:f'{z+p*a-q*b:.2f} {z-(p*b+q*a):.2f}'; c=(z+(l+2.4)*a,z-(l+2.4)*b)
    s.f.svg(x,y,2*z,2*z,f'<path d="M{P(0,1.4)}L{P(0,-1.4)}L{P(2.4,0)}Z"/><path d="M{P(0,0)}L{P(l,0)}" stroke="#000" stroke-width=".25"/><rect x="{c[0]-2.4:.2f}" y="{c[1]-2.4:.2f}" width="4.8" height="4.8" fill="#fff" stroke="#000" stroke-width=".25"/><text x="{c[0]:.2f}" y="{c[1]+1.2:.2f}" font-family="osifont" font-size="3.8" text-anchor="middle">{lettre}</text>','Référence '+lettre)
    s.f.occupe(x+(l+2.4)*a,y+(l+2.4)*b,4.8,4.8,'référence '+lettre)
Vue.reference=reference
