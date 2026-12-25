"""The PDF file of the mechanics: cover, contents, one page per kit, then every sheet of ../../drawings.
python3 dossier.py [folder of the pictures] -> ../../pdf/*.pdf      (needs: pip install pymupdf)"""
import fitz, glob, json, os, re, sys, unicodedata
ICI=os.path.dirname(os.path.abspath(__file__)); RAC=os.path.dirname(os.path.dirname(ICI))+'/'; sys.path.insert(0,ICI+'/ensembles'); sys.dont_write_bytecode=True
import scenes as SC, codes
PH=(sys.argv[1] if len(sys.argv)>1 else os.environ.get('RENDUS','/tmp/hemy-rendus')).rstrip('/')+'/'; SORTIE=RAC+'pdf/'; DATE=os.environ.get('HEMY_DATE','2026-12-25')
FONTE=next(p for p in ('/Applications/FreeCAD.app/Contents/Resources/share/Mod/TechDraw/Resources/fonts/osifont-lgpl3fe.ttf','/usr/share/fonts/truetype/osifont/osifont.ttf') if os.path.exists(p)); F=fitz.Font(fontfile=FONTE)
MM=72/25.4; W,H=420,297; NOIR,GRIS,BLEU,ROUGE=(0,0,0),(.42,.45,.5),(.12,.27,.5),(.72,.1,.1)
JAMAIS='Conçu et calculé, jamais fabriqué ni essayé.'
CHARGE='Ces kits n\'augmentent pas la charge que la monture peut porter : 10,7 kg à 48° de latitude, 9,8 kg à 43°, tant que l\'essai du frein du guide de montage n\'est pas réussi.'
KITS=[
 ('2','HEMY v2.0','La monture de base',['Monture équatoriale harmonique, position home AD vertical et DEC horizontal.','Toutes les pièces ont été redessinées dans FreeCAD d\'après le modèle Onshape. Les taraudages et les tolérances des plans publiés A09 et A11 sont repris.','Commander d\'après la nomenclature qui suit : elle compte les pièces de l\'assemblage.'],'v20-d3',[]),
 ('PW','Kit Alimentation','Bride de base et fusibles',[JAMAIS,'Remplace la bride de sortie A11. Prise XT60 sur la partie qui ne tourne pas, avec un bras qui retient le câble ; fusible F3 juste derrière la prise ; petite carte à fusibles dans la monture (F1 pour la platine, F2 pour la monture).','Pour l\'ouvrir : plaques inférieure et supérieure, plaque latérale A.','La bride porte toute la monture et le télescope : la faire vérifier, ainsi que le câblage, par une personne qualifiée.'],'p21',['k21','f21']),
 ('SD','Kit Platine','Prises 12 V et USB-C',[JAMAIS,'Remplace la platine A09. Vraies sorties 12 V, prise USB-C pour câbles à vis, butées pour la queue d\'aronde du télescope. Les mâchoires, ressorts et molettes de la v2.0 resservent.','La platine tient le télescope : l\'imprimer d\'abord en plastique et l\'essayer sans télescope, puis faire vérifier la conception par une personne qualifiée.'],'p22',['k22']),
 ('QT','Kit Silence','Moins de bruit',[JAMAIS,'Surtout des réglages. Puis, en option, un autre moteur AD et de la feuille amortissante collée sur les plaques latérales.','Aucune pièce à usiner ni à imprimer : ce kit n\'a donc qu\'un plan d\'implantation.','Avec le kit Alimentation : jamais le morceau 2 de la feuille, et un morceau 1 plus court (voir le guide).'],'p23',['p23']),
 ('PB','Base polaire','Viser le pôle céleste',['En cours de conception. Calculée, jamais fabriquée ni essayée.','Se place entre le trépied et la monture, pour pointer l\'axe AD vers le pôle céleste. À la main avec un volant par axe ; le kit moteurs (plans E6 à E9) est une option.','Réglages : 19,7 à 65,3° en latitude, ±8,29° en azimut.','La base porte la monture et le télescope au-dessus de personnes et de matériel : une personne qualifiée doit vérifier les pièces qui portent la charge, les plans et le travail avant toute fabrication.','Plus au sud, la charge permise baisse : 8,7 kg à 35°, 8,2 kg à 30°, 7,5 kg à 20°.'],'base-3d',['b12','b3','b3v','b4','b567','bk12','bk3','bk4','bk6']),
 ('HM','Kit Home','Retour au départ',[JAMAIS,'Un capteur optique par axe : la monture retrouve seule sa position home. Précision visée : environ 0,1° (estimation).','Demande les kits Alimentation et Platine : les drapeaux se glissent sur leurs tubes passe-câble.'],'p25',['k25a','k25d']),
 ('CW','Kit Contrepoids','Moins d\'effort sur l\'axe AD',[JAMAIS,'Une plaque vissée par l\'extérieur sur la plaque inférieure A06, une barre Ø20 et un contrepoids de 5 kg au plus. Environ deux fois moins de couple sur l\'axe AD. Il n\'augmente pas la charge permise.','La bague extérieure est obligatoire. Le télescope se pose en dernier et s\'enlève en premier.','Une plaque, quatre petites vis et une barre tiennent 5 kg en l\'air : faire vérifier la conception et le travail par une personne qualifiée.'],'p26',['k26'])]
class Page:
    def __init__(s,d): p=d.new_page(-1,W*MM,H*MM); p.insert_font('osi',FONTE); s.d,s.n=d,p.number
    @property
    def p(s): return s.d[s.n]       # asked again each time: adding pages makes the old ones stale
    def t(s,x,y,t,h=3.,c=NOIR,al='l',gras=False):
        w=F.text_length(t,h*MM*1.38)/MM; x=x-w/2 if al=='c' else x-w if al=='r' else x; s.p.insert_text((x*MM,y*MM),t,fontsize=h*MM*1.38,fontname='osi',color=c,render_mode=2 if gras else 0,border_width=.035 if gras else 0); return w
    def para(s,x,y,w,t,h=3.2,c=NOIR,pas=1.75,puce=''):
        L=[]; l=''
        for m in t.split(' '):
            if l and F.text_length(l+' '+m,h*MM*1.38)/MM>w: L.append(l); l=m
            else: l=(l+' '+m).strip()
        for i,l in enumerate(L+[l]):
            if puce and not i: s.t(x-4,y,puce,h,c)
            s.t(x,y,l,h,c); y+=h*pas
        return y
    def ligne(s,x0,y0,x1,y1,e=.25,c=NOIR): s.p.draw_line((x0*MM,y0*MM),(x1*MM,y1*MM),color=c,width=e*MM)
    def image(s,f,x,y,w,h): s.p.insert_image(fitz.Rect(x*MM,y*MM,(x+w)*MM,(y+h)*MM),filename=f,keep_proportion=True)
    def lien(s,x0,y0,x1,y1,n): s.p.insert_link(dict(kind=fitz.LINK_GOTO,**{'from':fitz.Rect(x0*MM,y0*MM,x1*MM,y1*MM)},page=n,to=fitz.Point(0,0)))
    def table(s,x,y,tete,L,h=2.5,l=4.6,larg=None,ymax=H-14):
        """rows that fit; gives back (right, bottom, rest of the rows)"""
        w=larg or [max(F.text_length(str(r[i]),h*MM*1.38)/MM for r in [tete]+L)+3 for i in range(len(tete))]; n=max(0,min(len(L),int((ymax-y)/l)-1)); R=[tete]+L[:n]
        for j,r in enumerate(R):
            if not j: s.p.draw_rect(fitz.Rect(x*MM,y*MM,(x+sum(w))*MM,(y+l)*MM),color=None,fill=(.9,.92,.95))
            a=x
            for i,c in enumerate(r): s.t(a+1.5,y+j*l+l*.5+h*.5,str(c),h,gras=not j); a+=w[i]
        for j in range(len(R)+1): s.ligne(x,y+j*l,x+sum(w),y+j*l,.12,GRIS)
        a=x
        for q in w+[0]: s.ligne(a,y,a,y+len(R)*l,.12,GRIS); a+=q
        return x+sum(w),y+len(R)*l,L[n:]
def cle(n):
    """order of the sheets of one folder: general views, assemblies, then parts"""
    m=re.match(r'([A-Z]*)(\d*)(.*)$',n.split(' - ')[0]); g='GEABPK'.find(m[1][:1]) if m[1] else 3; return (g,m[1],int(m[2] or 0),m[3])
def cartouche(p):
    """number and title of a sheet, read in its title block"""
    r=p.rect; b=lambda x0,y0,x1,y1:fitz.Rect(r.x1-x0*MM,r.y1-y0*MM,r.x1-x1*MM,r.y1-y1*MM); f=lambda q:' '.join(w[4] for w in sorted(p.get_text('words',clip=q),key=lambda w:(round(w[1]/4),w[0]))); g=lambda t:re.sub(r'^(PIÈCE|N° DE PLAN)\s*','',t).strip()
    return g(f(b(189,43.5,72,34))),g(f(b(71,43.5,11,34)))
def casse(t):
    """capitals of a title -> normal writing"""
    t=t.capitalize(); t=re.sub(r'\b(ad|dec|gps|usb|gt2|ptfe|f\d|xt\d+|pcb\d*|km1|eq\d)\b',lambda m:m[0].upper(),t); t=re.sub(r'\b(vixen|losmandy)\b',lambda m:m[0].capitalize(),t); t=re.sub(r' ?\(\d/\d\)$','',t); t=re.sub(r'\bm(\d+)\b',r'M\1',t); return re.sub(r' (a|b)$',lambda m:m[0].upper(),t).replace('Eq5','EQ5')
REM={'Vis CHC M3x30':'classe 12.9','Vis M5x12 bombée':'classe 8.8 ou plus','Vis M4x12 cyl':'classe 8.8 ou plus','Vis M3x12 cyl':'classe 8.8 ou plus','Rondelles ressort':'nombre par paquet : voir le guide','Rondelles de réglage':'nombre par paquet : voir le guide'}
def achats(k,noms):
    """what is not drawn in this kit: bought parts, screws, parts kept from the v2.0"""
    D={}; REF=json.load(open(PH+'ref.json'))
    for n in noms:
        vus=set()
        for p in SC.pieces(n):
            c=(n,p['se'],p['label']); m=re.search(r'\(×(\d+)\)',p['label'])
            if p['fichier'] in REF or re.search(r'P12 Bague|Fins? de course.* - (bornes|levier|borne coupée|galets)',p['label']): continue
            if m and c in vus: continue
            vus.add(c); t=re.sub(r' - série$','',re.sub(r' ?\(×\d+\)','',p['label'])); t=re.sub(codes.DEBUT,'',t); q=re.match(r'^((?:[ABCSHKP]|PCB)\d+[EWab]?) (.*)$',t); r,t=(q[1],q[2]) if q else ('',t)
            if re.search('Câble|^Fils',t): continue
            t=t.split(' - ')[0]; t=SC.singulier(re.sub(' de la v2.0$','',t)); v0='reprise de la v2.0' if p['fichier'].startswith('parts/mount/') or r[:1]=='C' else next((c for m,c in REM.items() if t.startswith(m)),''); D[(r,t,v0)]=D.get((r,t,v0),0)+(int(m[1]) if m else 1)
    return [[f'{n} paquet'+'s'*(n>1) if 'paquet' in v else n,r,t,v] for (r,t,v),n in sorted(D.items(),key=lambda q:(q[0][2][:7]=='reprise',q[0][0]=='' ,q[0][0],q[0][1]))]
def nomenclature_v20():
    D={}
    for se in SC.V2+['cables']+['frein']:
        for p in SC.R[se]['pieces']:
            m=re.search(r'\(×(\d+)\)',p['label']); t=re.sub(r' - série$','',re.sub(r' ?\(×\d+\)','',p['label'])); q=re.match(r'^((?:[ABCS]|PCB)\d+) (.*)$',t); r,t=(q[1],q[2]) if q else ('',t)
            if r=='C06': t='Réducteur harmonique (corps, générateur, bride de sortie)' ; n=1 if 'corps' in p['label'] else 0
            else: n=int(m[1]) if m else len(p['M'])
            if 'Câble' in t and r in('C07','C15','C17') or r=='C16' and 'Wi-Fi' in t: continue      # the wires of a part that is already counted
            t=SC.singulier(t.split(' - ')[0])
            if r in('A07','A08','A12','C01','C02','C06','C07'): t=re.sub(r',? (côté \w+|AD|DEC)(?=[ ,]|$)','',t)
            c=(r,t) if r[:1]!='A' and r!='C06' and r!='' else (r,'' if r else t); o=D.setdefault(c,[0,t]); o[0]+=n
    K=lambda c:(re.sub(r'\d','',c[0]),int(re.sub(r'\D','',c[0]) or 0),c[1]); return [[c[0] or '–',D[c][1],D[c][0]] for c in sorted(D,key=K)]
def ensemble(d,titre,sous,choix,complet):
    """one PDF: choix = kits in it"""
    S=[]                       # (kit, pdf, number, title, format, page)
    for k in choix:
        for f in sorted(glob.glob(RAC+codes.plans(k[0])+'*.pdf'),key=lambda f:cle(os.path.basename(f))): S.append([k,f])
    c=Page(d); c.p.draw_rect(fitz.Rect(0,0,W*MM,H*MM),color=None,fill=(1,1,1)); c.image(PH+('tout-a' if complet else choix[0][4])+'.png',165,18,240,250)
    c.t(24,72,'HEMY',26,BLEU,gras=True); c.t(24,92,'Dossier mécanique',11,gras=True); y=c.para(24,108,130,sous,5,GRIS); c.ligne(24,y+2,150,y+2,.5,BLEU); y+=14
    if complet:
        for k in choix: c.t(24,y,k[1],4.2,gras=True); c.t(68,y,k[2],4.2); y+=8.4
    y=max(y+8,215); y=c.para(24,y,128,('Les kits et la base polaire sont des études : calculés, jamais fabriqués ni essayés.' if complet else choix[0][3][0]) if complet or choix[0][0]!='2' else 'Monture v2.0. Projet open source, licence GPL-3.0.',3.4,ROUGE if complet or choix[0][0]!='2' else NOIR); c.t(24,270,f'{DATE}   ·   plans faits avec FreeCAD (TechDraw), format A3 et A2   ·   licence GPL-3.0',3.2,GRIS); TOC=[[1,'Couverture',1]]
    # pages before the sheets: contents (1 or 2), then one page per kit in front of its sheets
    s=Page(d); TOC.append([1,'Sommaire et conventions',2]); fiches={}
    for k in choix:
        n0=len(d); fiches[k[0]]=n0; g=Page(d); TOC.append([1,f'{k[1]} – {k[2]}',n0+1]); g.t(20,28,k[1],12,BLEU,gras=True); g.t(20+F.text_length(k[1],12*MM*1.38)/MM+8,28,k[2],8); g.ligne(20,34,W-20,34,.5,BLEU); g.image(PH+k[4]+'.png',18,42,176,200); y=48
        for i,t in enumerate(k[3]): y=g.para(208,y,W-232,t,3.4,ROUGE if (i==0 or 'qualifiée' in t) and k[0]!='2' else NOIR,puce='•')+1.6
        if k[0]!='2': y=g.para(208,y,W-232,CHARGE,3.4,puce='•')+1.6
        reste=[]
        if k[0]=='2':
            T=nomenclature_v20(); g.t(204,y+8,'NOMENCLATURE GÉNÉRALE',3.4,gras=True); r,_,reste=g.table(204,y+11,['Réf.','Désignation','Nb'],T,2.4,4.4,ymax=H-16)
            if reste: _,_,reste=g.table(r+6,y+11,['Réf.','Désignation','Nb'],reste,2.4,4.4,ymax=H-16)
        else:
            T=achats(k[0],k[5]); g.t(204,y+8,'PIÈCES À ACHETER OU À REPRENDRE',3.4,gras=True); g.t(204,y+13,'comptées dans les plans d\'ensemble ; liste d\'achat complète (dimensions exactes, colliers, colle, fils) : guide du kit',2.5,GRIS); r,_,reste=g.table(204,y+16,['Nb','Réf.','Désignation','Remarque'],T,2.4,4.4,ymax=H-16)
        x=W
        while reste:
            if x>W-80: g=Page(d); g.t(20,24,k[1]+(' – nomenclature, suite' if k[0]=='2' else ' – pièces à acheter ou à reprendre, suite'),5,BLEU,gras=True); x=20
            r,_,reste=g.table(x,32,['Réf.','Désignation','Nb'] if k[0]=='2' else ['Nb','Réf.','Désignation','Remarque'],reste,2.4,4.4); x=r+6
        for q in [s for s in S if s[0] is k]:
            e=fitz.open(q[1]); n=len(d); d.insert_pdf(e); r,t=None,None; ti,re_=cartouche(e[0]); q+=[re_,ti,'A2' if e[0].rect.width>1400 else 'A3',n]; TOC.append([2,f'{re_} – {casse(ti)}',n+1])
    # contents
    s.t(20,24,'Sommaire',9,BLEU,gras=True); s.ligne(20,29,W-20,29,.5,BLEU); L=[]
    for k in choix: L+=[(0,f'{k[1]} – {k[2]}','',fiches[k[0]])]+[(1,q[2],casse(q[3]),q[5]) for q in S if q[0] is k]
    col=(W-40-2*8)/3; x,y=20,38
    for niv,a,b,n in L:
        if y>H-(16 if niv else 26): x+=col+8; y=38
        if niv==0: y+=2.5 if y>38 else 0; s.t(x,y,a,3.6,BLEU,gras=True)
        else:
            s.t(x+2,y,a,2.7); m=b
            while F.text_length(m,2.7*MM*1.38)/MM>col-42: m=m[:-2]
            s.t(x+30,y,m+('…' if m!=b else ''),2.7)
        s.t(x+col,y,str(n+1),2.7,al='r'); s.lien(x,y-3.4,x+col,y+1.2,n); y+=5.4 if niv==0 else 4.75
    x3=20+2*(col+8); y=y+14 if x>=x3-1 else 38; s.t(x3,y,'Conventions',5.5,BLEU,gras=True); s.ligne(x3,y+2.5,W-20,y+2.5,.3,BLEU); y+=9
    CONV=['Projection : premier dièdre (européenne). Cotes en millimètres. L\'état, la matière, la finition et les tolérances sont dans chaque cartouche.','Numéros : HEMY2-A.. pièces usinées de la v2.0, HEMY2-B.. pièces imprimées ; HEMY-PW kit Alimentation, HEMY-SD kit Platine, HEMY-QT kit Silence, HEMY-HM kit Home, HEMY-CW kit Contrepoids ; HEMY-PB-B.. pièces usinées et HEMY-PB-P.. pièces imprimées de la base polaire ; -E.. plans d\'ensemble ; -G.. encombrement.','Dans les nomenclatures : C.. pièces achetées, S.. visserie, H.. et K.. pièces achetées de la base polaire et de son kit moteurs.','AD : axe d\'ascension droite. DEC : axe de déclinaison.']
    C2=['Les modèles FreeCAD et les fichiers des plans sont dans le dossier freecad du projet. Ces plans suivent les modèles : après une modification, rouvrir le plan et recalculer.','Pour commander une pièce usinée : envoyer le fichier STEP et le plan. Le STEP donne la forme, le plan donne les filetages et les tolérances.','Pour les pièces des kits et de la base polaire qui ont un plan publié dans un dossier drawings du projet, ce plan publié reste la référence.','Quantités : comptées dans les assemblages FreeCAD. Le numéro de plan désigne la pièce.']
    for u in CONV+C2: y=s.para(x3+4,y,col-5,u,2.9,puce='•')+1.6
    for i,p in enumerate(d):       # page number on every page, with a way back to the contents
        w,h=p.rect.width/MM,p.rect.height/MM; p.insert_font('osi',FONTE); t=f'{titre}   ·   page {i+1} / {len(d)}   ·   sommaire'; l=F.text_length(t,2.1*MM*1.38)/MM; p.insert_text(((w-14-l)*MM,(h-1.5)*MM),t,fontsize=2.1*MM*1.38,fontname='osi',color=GRIS)
        if i>1: p.insert_link(dict(kind=fitz.LINK_GOTO,**{'from':fitz.Rect((w-16-l)*MM,(h-5)*MM,(w-10)*MM,h*MM)},page=1,to=fitz.Point(0,0)))
    d.set_toc(TOC); d.set_metadata(dict(title=titre,subject='Plans mécaniques de la monture HEMY',creator='FreeCAD + dossier.py',producer='PyMuPDF')); return S
if __name__=='__main__':
    os.makedirs(SORTIE,exist_ok=True)
    A=[('HEMY - Dossier mecanique complet','HEMY, dossier mécanique','Monture v2.0, kits et base polaire',KITS,True)]+[('HEMY '+('v2.0' if k[0]=='2' else codes.nom(k[0]))+' - Dossier mecanique',f'HEMY {k[1].replace("HEMY ","")}, dossier mécanique',f'{k[1]} – {k[2]}',[k],False) for k in KITS]
    for f,t,s,c,g in A:
        if len(sys.argv)>2 and not re.search(sys.argv[2],f): continue
        d=fitz.open(); S=ensemble(d,t,s,c,g); d.rewrite_images(dpi_threshold=190,dpi_target=170,quality=78); d.save(SORTIE+f+'.pdf',garbage=4,deflate=True,use_objstms=1); print(f'{f} : {len(d)} pages, {os.path.getsize(SORTIE+f+".pdf")/1e6:.1f} Mo')
        for q in S if g else []:
            if not q[2] or not q[3]: print('   cartouche illisible :',q[1])
