"""Description of the whole mount: colours, bought components, sub-assemblies, kits. No FreeCAD here, only data.
Positions of v2.0 come from ASM_HEMY2.step (index.json made by step_index.py), positions of the kits from their published STEP files."""
import json, math, os
ICI=os.path.dirname(os.path.abspath(__file__)); RACINE=os.path.dirname(ICI)+'/'; DATA=os.environ.get('HEMY_STEP','/tmp/hemy-step')+'/'  # shapes cut by step_decoupe.py; only commerce.py and controle.py need them
# ---- colours: v2.0 = colour of the material, kits = one strong colour each
C=dict(cube=(.80,.722,.349),chassis=(.56,.61,.68),plaque=(.80,.83,.87),mobile=(.42,.50,.62),imprime=(.93,.84,.68),acier=(.62,.64,.67),acier_fonce=(.42,.44,.47),moteur=(.17,.18,.20),courroie=(.07,.07,.08),laiton=(.85,.68,.25),visserie=(.30,.31,.33),carte=(.10,.42,.24),noir=(.13,.13,.14),
       v21=(.78,.13,.17),v21c=(.95,.50,.46),v22=(.13,.34,.72),v22c=(.47,.68,.95),v23=(.15,.60,.33),v23c=(.47,.80,.55),v25=(.46,.22,.66),v25c=(.74,.58,.88),v26=(.95,.68,.08),v26c=(.98,.84,.45),v24=(.03,.42,.46),v24c=(.42,.80,.80),bronze=(.80,.62,.36),connecteur=(.93,.76,.20),
       bleu=(.10,.32,.85),rouge=(.85,.08,.10),vert=(.10,.60,.22),jaune=(.98,.83,.05),blanc=(.95,.95,.93),gris=(.55,.56,.58),beige=(.80,.66,.45))  # last line: wires
LEGENDE=[('Pièces de la v2.0',None),('Châssis A et B','chassis'),('Cubes d\'angle','cube'),('Plaques','plaque'),('Pièces usinées qui bougent','mobile'),('Impressions 3D','imprime'),('Réducteurs, roulements','acier'),('Moteurs','moteur'),('Entretoises en laiton','laiton'),('Vis, écrous, rondelles','visserie'),('Cartes électroniques','carte'),
         ('Kits (foncé = métal, clair = impression 3D)',None),('v2.1 Bride et fusibles','v21'),('v2.2 Platine','v22'),('v2.3 Silence','v23'),('v2.4 Base polaire','v24'),('v2.5 Home automatique','v25'),('v2.6 Contrepoids','v26')]
# ---- small matrix tools (3x4 rows)
def M(o=(0,0,0),z=(0,0,1),x=(1,0,0)):
    n=math.sqrt(sum(c*c for c in z)); z=[c/n for c in z]; d=sum(a*b for a,b in zip(x,z)); x=[a-d*b for a,b in zip(x,z)]; n=math.sqrt(sum(c*c for c in x)); x=[c/n for c in x]
    y=[z[1]*x[2]-z[2]*x[1],z[2]*x[0]-z[0]*x[2],z[0]*x[1]-z[1]*x[0]]; return [[x[i],y[i],z[i],o[i]] for i in range(3)]
def mul(a,b): return [[sum(a[i][k]*b[k][j] for k in range(3))+(a[i][3] if j==3 else 0) for j in range(4)] for i in range(3)]
def autour(p,axe,deg):
    """rotation around the axis through p"""
    a=math.radians(deg); c,s=math.cos(a),math.sin(a); n=math.sqrt(sum(q*q for q in axe)); u=[q/n for q in axe]
    R=[[c*(i==j)+(1-c)*u[i]*u[j]+s*{(0,1):-u[2],(0,2):u[1],(1,0):u[2],(1,2):-u[0],(2,0):-u[1],(2,1):u[0]}.get((i,j),0) for j in range(3)] for i in range(3)]
    return [R[i]+[p[i]-sum(R[i][k]*p[k] for k in range(3))] for i in range(3)]
UN=M()
# ---- components of the full v2.0 STEP
def charge(d): return json.load(open(ICI+'/json/positions/'+d+'.json'))
def nom(s): return s.split(' <')[0]
_c=None
def comp():
    global _c
    if _c is None:
        j=charge('comp'); _c=[]
        for i in j['index']:
            p=[nom(x) for x in i['path']]; _c.append(dict(path=p,name=p[-1],top=p[0],defn=j['defs'][i['defn']],m=i['m'],pos=[r[3] for r in i['m']],z=[r[2] for r in i['m']],col=i['col'] or j['defs'][i['defn']]['col']))
    return _c
AD,DEC='Reducer & Pulley & Brake','Reducer & Pulley'
SORTIE=('XBK17-6','XBK17-4-1','XBK17-1'); ONDE=('XBK17-3-1','17-')
def reducteur(c):
    n=c['name']; b=c['defn']['box']
    if n.startswith('XBK17-4-1-1') or n.startswith('XBK17-4-2'): return 'corps'
    if n.startswith(SORTIE) or n in('M3X16','M3X16_1','M3X16_2','M3X16_3') or (n.endswith('_1') and '6805' in n) or n=='G25355_1': return 'sortie'
    if n.startswith(ONDE) or ('6805' in n and max(b[3],-b[0])<17): return 'onde'
    return 'corps'
# library of bought parts: key -> (file, label, reference, colour, choice)
VIS='Commerce/Visserie'; MECA='Commerce/Mecanique'; ELEC='Commerce/Electronique'
def _is(*n): return lambda c:c['name'] in n and len(c['path'])<4
FILS_FREIN=('____11','____12')  # stubs of the brake wires in the STEP: replaced by the real cable (cables.py)
BIB={
 'red_corps':(MECA,'C06 Réducteur ZXK17-100 - corps','Reste fixé au châssis','acier',lambda c:c['top']==AD and 'ZXK17' in c['path'] and reducteur(c)=='corps'),
 'red_onde':(MECA,'C06 Réducteur ZXK17-100 - générateur d\'onde','Tourne avec la grande poulie, 100 fois plus vite que l\'axe','acier_fonce',lambda c:c['top']==AD and 'ZXK17' in c['path'] and reducteur(c)=='onde'),
 'red_sortie':(MECA,'C06 Réducteur ZXK17-100 - bride de sortie','C\'est elle qui fait tourner l\'axe','acier_fonce',lambda c:c['top']==AD and 'ZXK17' in c['path'] and reducteur(c)=='sortie'),
 'moteur':(MECA,'C07 Moteur NEMA 17 17HM15-0904S','0,9° par pas','moteur',_is('17HM15-0904S')),
 'courroie200':(MECA,'C04 Courroie GT2 200 mm','Largeur 6 mm','courroie',_is('Belt 200mm')),
 'p20':(MECA,'C02 Poulie GT2 20 dents','Alésage 5 mm','acier',_is('GT2-20T-5B')), 'p16':(MECA,'C01 Poulie GT2 16 dents','Alésage 5 mm','acier',lambda c:c['name']=='GT2-16T-5B'),
 'r625':(MECA,'C05 Roulement 625ZZ','','acier',lambda c:c['name']=='Bearing 625ZZ'), 'arbre':(MECA,'C08 Arbre du frein Ø5x40','Avec un méplat','acier',lambda c:c['name']=='Axe d5x40'),
 'frein':(MECA,'C15 Frein SWB-003','Bloque l\'axe AD quand le courant est coupé','noir',lambda c:'SWB-003' in c['path'] and c['name'] not in FILS_FREIN),
 'poignee':(MECA,'C14 Poignée 88 mm','Mentor 3270.0883','noir',lambda c:c['name'].startswith('3270')), 'vixen':(MECA,'C18 Plaque Vixen 80 mm','','mobile',_is('Vixen rail 80mm')),
 'molette':(MECA,'C20 Molette M6 x 40','','noir',lambda c:c['name']=='06181-53206x40'), 'chercheur':(MECA,'C21 Support de chercheur','Facultatif','noir',_is('Polar viewfinder')),
 'pcb01':(ELEC,'PCB01 Carte principale et ses modules','HEMY Redux v2.6.5M avec PCB02, PCB04, PCB05 et PCB06. Les très petits composants ne sont pas dessinés',None,lambda c:c['top']=='3D_PCB_Module_2'),
 'pcb07':(ELEC,'PCB07 Carte de la platine v2.0','12 V et USB-C, facultative',None,lambda c:c['top'].startswith('AstraDove') and (c['name'].startswith('COMPOUND') or c['name'].startswith('i1Nd'))),
 'pcb08':(ELEC,'PCB08 Carte 12 V de la bride v2.0','Facultative',None,lambda c:c['name'].startswith('Xh8A')),
 'gps':(ELEC,'C17 Antenne GPS 25 x 25','TE 2108852-1','imprime',_is('GPS C-2108852-1')), 'sma':(ELEC,'C16 Câble SMA vers U.FL','','laiton',_is('SMA to IPEX cable','SMA Washer')), 'wifi':(ELEC,'C19 Antenne Wi-Fi 2,4 GHz','','noir',_is('GW.26.0112')),
}
def _v(k,label,name,col='visserie',ref=''): BIB[k]=(VIS,label,ref,col,lambda c,n=name:c['name']==n)
for k,l,n,*o in(('s01','S01 Rondelle M2','Chamfered plain washer normal M2'),('s02','S02 Rondelle M3','Chamfered plain washer normal M3'),('s03','S03 Rondelle M5','Chamfered plain washer normal M5'),('s04','S04 Vis CHC M2x10','Hex socket head cap screw M2x0.40 x 10'),('s05','S05 Vis CHC M3x10','Hex socket head cap screw M3x0.50 x 10'),('s06','S06 Vis CHC M3x30 classe 12.9','Hex socket head cap screw M3x0.50 x 30'),
    ('s07','S07 Vis sans tête M3x3 conique','Cone point hex socket set screw M3x0.5 x 3'),('s08','S08 Vis bombée M5x10','Socket button head screw M5x0.8 x 10','visserie','Sous la plaque Vixen, la nomenclature demande des M5x12 (S25)'),('s23','S23 Vis bombée M5x8','Socket button head screw M5x0.8 x 8'),('s09','S09 Écrou bas M2','Hex thin nut grade A & B M2'),('s10','S10 Écrou bas M3','Hex thin nut grade A & B M3'),('s11','S11 Vis bombée M3x10','Socket button head screw M3x0.5 x 10'),('s12','S12 Vis bombée M3x12','Socket button head screw M3x0.5 x 12'),('s13','S13 Vis bombée M3x16','Socket button head screw M3x0.5 x 16'),
    ('s14','S14 Vis bombée M3x30','Socket button head screw M3x0.5 x 30'),('s15','S15 Vis bombée M3x35','Socket button head screw M3x0.5 x 35'),('s16','S16 Vis bombée M3x5','Socket button head screw M3x0.5 x 5'),('s17','S17 Vis bombée M3x6','Socket button head screw M3x0.5 x 6'),('s18a','S18 Vis bombée M4x8','Socket button head screw M4x0.7 x 8','visserie','Dessin Onshape. Sur la vraie monture : M4x10 (S18) avec une rondelle de 0,8 mm (S24)'),('s18','S18 Vis bombée M4x10','Socket button head screw M4x0.7 x 10'),('s19','S19 Vis bombée M4x6','Socket button head screw M4x0.7 x 6')): _v(k,l,n,*o)
for k,l,n in(('c11','C11 Entretoise M3x21 mâle-femelle','M3x21+6mm'),('c12','C12 Entretoise M3x19','M3x19+6mm'),('c13','C13 Entretoise M3x8','M3x8mm')): _v(k,l,n,'laiton')
# made parts of v2.0: key -> (file, label, colour, correction of the frame)
P20={'A01':('HEMY2 - Main frame A','A01 Châssis principal A','chassis'),'A02':('HEMY2 - Main frame B','A02 Châssis principal B','chassis'),'A03':('HEMY2 - Lateral A','A03 Plaque latérale A','plaque'),'A04':('HEMY2 - Lateral B','A04 Plaque latérale B','plaque'),'A05':('HEMY2 - Top plate','A05 Plaque supérieure','plaque'),'A06':('HEMY2 - Bottom plate','A06 Plaque inférieure','plaque'),
     'A07':('HEMY2 - Brake support','A07 Support de frein','mobile'),'A08':('HEMY2 - Motor Support','A08 Support moteur','mobile'),'A09':('HEMY2 - Dovetail','A09 Platine Vixen / Losmandy','mobile'),'A10':('HEMY2 - Dovetail Fix','A10 Mâchoire de la platine','mobile'),'A11':('HEMY2 - Output DC base','A11 Bride de sortie AD v2.0','mobile'),'A12':('HEMY2 - Pulley 70Ts CNC','A12 Poulie principale 70 dents','mobile'),
     'B01':('HEMY2 - I3D - Dovetail PCB cover','B01 Capot de la carte de la platine','imprime'),'B02':('HEMY2 - I3D - GPS cover','B02 Capot GPS','imprime'),'B03':('HEMY2 - I3D - Antenna Support','B03 Support de l\'antenne GPS','imprime'),'C10':('HEMY2 - Cube M4 12x12x12','C10 Cube d\'angle 12x12x12 M4','cube')}
ONS={'Main frame A':'A01','Main frame B':'A02','Lateral A':'A03','Lateral B':'A04','Top plate':'A05','Bottom plate':'A06','Brake support':'A07','MotorRotSpacer':'A08','Dovetail tiny':'A09','Dovetail Fix':'A10','Housing DC base':'A11','Pulley 70Ts CNC':'A12','Dovetail PCB cover':'B01','GPS cover':'B02','I3D05 - Antenna Support':'B03'}
BIB['cube_m3']=(MECA,'C09 Cube d\'angle 10x10x6 M3','Relie la plaque inférieure et les plaques latérales','cube',lambda c:c['name'].startswith('Ecrou carr') and c['defn']['vol']<1000)
CUBE=lambda c:c['name'].startswith('Ecrou carr') and c['defn']['vol']>1000
# ---- bought parts of the kits: (kit, file, key, label, note, colour, [names in the STEP]); one entry can join several solids
def _k(kit): return f'Kit {kit}/HEMY{kit[1:].replace("2.","2.")} - Pieces du commerce'
KIT={}
for kit,l in {'v2.1':[
  ('xt60','Prise XT60E1-M (embase)','Entrée 12 V','connecteur',['Embase XT60E1-M']),('fiche','Fiche XT60 du câble','Côté câble d\'alimentation','connecteur',['Fiche XT60 du câble']),
  ('cf3','Carte du fusible d\'entrée F3','','carte',['Carte du fusible d\'entrée']),('f3','Fusible F3 (entrée)','','v21c',['Fusible F3, entrée']),('cfus','Carte à fusibles F1 et F2','','carte',['Carte à fusibles']),('f1','Fusible F1 (platine)','','v21c',['Fusible F1, platine']),('f2','Fusible F2 (monture)','','v21c',['Fusible F2, monture']),
  ('mr30','Connecteur MR30 - ENTRÉE','','connecteur',['Paire ENTRÉE, MR30']),('xt30','Connecteur XT30U - PLATINE','','connecteur',['Paire PLATINE, XT30U']),
  ('m3x6f','Vis M3x6 fraisée','','visserie',['Vis M3x6 fraisée']),('m25x8f','Vis M2,5x8 fraisée','','visserie',['Vis M2,5x8 fraisée']),('m3x20','Vis M3x20 bombée','','visserie',['Vis M3x20 bombée']),('m3x8f','Vis M3x8 fraisée','','visserie',['Vis M3x8 fraisée']),('m2x12','Vis M2x12 cylindrique','','visserie',['Vis M2x12 cylindrique']),
  ('m5x12','Vis M5x12 bombée','','visserie',['Vis M5x12 bombée']),('m3x4','Vis M3x4 bombée','','visserie',['Vis M3x4 bombée']),('m3x8b','Vis M3x8 bombée','','visserie',['Vis M3x8 bombée']),('ec3','Écrou carré bas M3','','visserie',['Écrou carré bas M3']),('eb3','Écrou bas M3','','visserie',['Écrou bas M3']),
  ('fils_bride','Fils : bride vers ENTRÉE','Dessinés en position home',('rouge','noir'),['Fils de la bride, du tube AD à ENTRÉE']),('fils_platine','Fils : platine vers PLATINE','Dessinés en position home',('rouge','noir'),['Fils de la platine, du tube DEC à PLATINE']),('fils_in','Fils : ENTRÉE vers carte à fusibles','Dessinés en position home',('rouge','noir'),['Fils IN de la carte à fusibles']),
  ('fils_saddle','Fils : carte à fusibles vers PLATINE','Dessinés en position home',('rouge','noir'),['Fils SADDLE de la carte à fusibles']),('fils_frein','Fils du frein AD','Fils jaunes existants','v26c',['Fils jaunes du frein AD']),
  ('colliers','Colliers A, B, C et D','Tiennent les fils','noir',['Collier A, fente 2','Collier B, fente 3','Collier C, fente 4','Collier D, entretoise du moteur AD'])],
 'v2.2':[('c12v','Carte 12 V avec ses prises','','carte',['Carte 12 V avec ses prises']),('cusb','Carte USB-C','','carte',['Carte USB-C']),('filet','Filet rapporté M6 x 12','Dans la platine, pour les molettes','laiton',['Filet rapporté M6']),
  ('m25x5f','Vis M2,5x5 fraisée','','visserie',['Vis M2,5x5 fraisée']),('m3x8f2','Vis M3x8 fraisée','','visserie',['Vis M3x8 fraisée']),('m2x8','Vis M2x8','','visserie',['Vis M2x8']),('em2','Écrou M2','','visserie',['Écrou M2']),('m5x12b','Vis M5x12 bombée','','visserie',['Vis M5x12 bombée'])],
 'v2.5':[('capt','Carte du capteur','','carte',['Sensor board']),('tcpt','Capteur optique TCPT1300X01','Voit passer le drapeau','noir',['Sensor TCPT1300X01']),('jst','Connecteur JST SH','','imprime',['Connector JST SH']),('m2x10a','Vis M2x10 - support du capteur AD (×2)','','visserie',['#0:1:1:9','#0:1:1:10']),('m2x10d','Vis M2x10 - support du capteur DEC (×2)','','visserie',['#0:1:1:18','#0:1:1:19']),('m2x5','Vis M2x5 - carte du capteur (×2)','','visserie',['#0:1:1:11','#0:1:1:12'])],
 'v2.6':[('m4x12','Vis M4x12 cylindrique','Remplace deux vis M4x6 de la plaque inférieure','visserie',['Vis M4x12, tête cylindrique']),('m3x12','Vis M3x12 cylindrique','Remplace deux vis M3x5 de la plaque inférieure','visserie',['Vis M3x12, tête cylindrique']),('barre','Barre de contrepoids Ø20','','acier',['Barre de contrepoids, 20 mm']),('poids','Contrepoids de 5 kg','','noir',['Contrepoids de 5 kg']),('bague','Bague d\'arrêt DIN 705 A20','','acier_fonce',["Collier d'arbre DIN 705 A20"])]}.items():
    for k,lab,note,col,names in l: KIT[k]=(f'Kit {kit}/HEMY2{kit[2:]} - Pieces du commerce',lab,note,col,names,'kit_'+kit)
_kc={}
def kcomp(d):
    """components of one kit STEP: name (without the numbers added by the export), path, matrix"""
    if d not in _kc:
        j=charge(d); _kc[d]=[dict(path=i['path'],defn=j['defs'][i['defn']],id=i['defn'],m=i['m'],col=i['col'] or j['defs'][i['defn']]['col']) for i in j['index']]
    return _kc[d]
def dans(c,n): return c['id']==n[1:] if n[0]=='#' else any(q==n or (q.startswith(n+' ') and q[len(n)+1:].isdigit()) for q in c['path'])

# ---- cables, made by cables.py from json/cables.json: (file, key) -> label
CAB='Cables/Cables v2.0','Cables/Cables kits','Commerce/Ressort'
_cb=json.load(open(ICI+'/json/cables.json')) if os.path.exists(ICI+'/json/cables.json') else {}
CABLE={('20:' if f==CAB[0] else '2k:' if f==CAB[1] else '')+c['cle']:(f,c['cle'],c['label'],c['note']) for f,L in _cb.items() for c in L}
def cab(p,*k): return [(p+q,CABLE[p+q][2],[UN]) for q in k]
# ---- native parts of the kits: key -> (file, colour)
PK={'bride':('Kit v2.1/HEMY2.1 - Base flange','v21'),'passe':('Kit v2.1/HEMY2.1 - Cable tube','v21c'),'couvercle':('Kit v2.1/HEMY2.1 - Connector cover','v21c'),'boitier':('Kit v2.1/HEMY2.1 - Inlet fuse box','v21c'),'toit':('Kit v2.1/HEMY2.1 - Inlet fuse box roof','v21c'),'capot':('Kit v2.1/HEMY2.1 - Inlet fuse box cap','v21'),
 'berceau':('Kit v2.1/HEMY2.1 - Fuse board cradle','v21c'),'berceau11':('Kit v2.1/HEMY2.1 - Fuse board cradle 11 mm','v21c'),'garde':('Kit v2.1/HEMY2.1 - Wire guard','v21c'),'isolant':('Kit v2.1/HEMY2.1 - Insulating sheet','v21c'),'cale_b':('Kit v2.1/HEMY2.1 - Lower spacer 10 mm','v21c'),'cale_h':('Kit v2.1/HEMY2.1 - Upper spacer 10 mm','v21c'),
 'platine22':('Kit v2.2/HEMY2.2 - Saddle','v22'),'cheminee':('Kit v2.2/HEMY2.2 - Cable tube','v22c'),'tiroir':('Kit v2.2/HEMY2.2 - Drawer','v22c'),'arret':('Kit v2.2/HEMY2.2 - Stop plate','v22'),'essai':('Kit v2.2/HEMY2.2 - Trial tube','v22c'),
 'drap_ad':('Kit v2.5/HEMY2.5 - RA flag','v25'),'drap_dec':('Kit v2.5/HEMY2.5 - DEC flag','v25'),'sup_ad':('Kit v2.5/HEMY2.5 - RA sensor bracket','v25c'),'sup_dec':('Kit v2.5/HEMY2.5 - DEC sensor bracket','v25c'),'contre':('Kit v2.5/HEMY2.5 - Clamp bar','v25c'),'jauge':('Kit v2.5/HEMY2.5 - Gauge','v25c'),
 'contrepoids':('Kit v2.6/HEMY2.6 - Counterweight plate','v26')}
# ---- sub-assemblies. A part = (source key, label, [matrices]); the first one is the fixed base. Everything is in the axes of the mount: AD = Z, DEC along X at z = 70
def at(*n): return [comp()[i]['m'] for i in n]
def un(k,top=None): return [next(c['m'] for c in comp() if BIB[k][4](c) and (top is None or c['top']==top))]
def red(top,g):
    """frame of one half of a reducer: the solid that is first in the library part"""
    n=next(c['name'] for c in comp() if c['top']==AD and 'ZXK17' in c['path'] and reducteur(c)==g); return [next(c['m'] for c in comp() if c['top']==top and 'ZXK17' in c['path'] and c['name']==n)]
def kp(kit,*noms,n=None,d=None):
    L=[c['m'] for c in kcomp('kit_'+kit) if any(dans(c,q) for q in noms) and (d is None or c['path'][0].startswith(d))]; return L if n is None else L[n:n+1]
def fois(A,L): return [mul(A,m) for m in L]
CORR=autour((0,9.575,105.73),(1,0,0),-3.967)  # DEC motor turned until the 166 mm belt fits; Onshape draws it 1.3 mm too far
PLAT=M((-62.5,0,70),(-1,0,0),(0,0,1)); T18=lambda p,a:autour(p,a,-18)
VIS22=[M((sx*x,y,15.5)) for x,y in((25.68,8.34),(25.68,-8.34),(21.84,15.87),(21.84,-15.87),(15.87,21.84),(8.34,25.68)) for sx in(1,-1)]
AD12=(2,14,15,16,20,59,61,63,64,99,124,140); DEC11=(3,9,70,84,97,98,116,118,122,142,348)
def se():
    S={}
    def add(k,f,lab,note,P,V=(),SUB=()): S[k]=dict(file=f,label=lab,note=note,parts=P,vis=list(V),sub=list(SUB))
    B='Sous-ensembles/'
    add('pied',B+'1 Pied AD v2.0','1 Pied AD v2.0','Fixe : se monte sur le trépied ou sur la base',[('A11','A11 Bride de sortie AD',at(150)),('red_sortie','C06 Bride de sortie du réducteur AD',red(AD,'sortie')),('vixen','C18 Plaque Vixen 80 mm',at(186)),('pcb08','PCB08 Carte 12 V de la bride',un('pcb08'))],
        [('s06','S06 Vis CHC M3x30 - bride sur réducteur AD (×12)',at(*AD12)),('s08','S08 Vis bombée M5x10 - plaque Vixen (×4)',at(53,85,110,347))])
    add('chassis',B+'2 Chassis','2 Châssis','Tourne en AD et porte tout le reste',[('A01','A01 Châssis principal A',at(24)),('A02','A02 Châssis principal B',at(36)),('A03','A03 Plaque latérale A',at(8)),('A04','A04 Plaque latérale B',[mul(at(91)[0],M((0,0,-100)))]),('A05','A05 Plaque supérieure',at(88)),
        ('C10','C10 Cubes d\'angle M4 (×8)',at(35,51,94,104,119,120,123,131)),('cube_m3','C09 Cubes d\'angle M3 (×2)',at(93,136)),('poignee','C14 Poignée 88 mm',un('poignee')),('chercheur','C21 Support de chercheur',at(1))],
        [('s18a','S18 Vis bombée M4x8 - châssis A sur cubes (×6)',at(12,74,76,80,83,92)),('s18','S18 Vis bombée M4x10 - châssis B sur cubes (×6)',at(18,49,103,105,125,148)),('s19','S19 Vis bombée M4x6 - plaque latérale A (×3)',at(25,43,146)),('s19','S19 Vis bombée M4x6 - plaque latérale B (×3)',at(32,42,90)),('s19','S19 Vis bombée M4x6 - plaque supérieure (×2)',at(27,46)),
         ('s16','S16 Vis bombée M3x5 - plaque supérieure (×2)',at(13,139)),('s17','S17 Vis bombée M3x6 - plaques latérales (×2)',at(58,132)),('s08','S08 Vis bombée M5x10 - poignée (×2)',at(28,187)),('s08','S08 Vis bombée M5x10 - support de chercheur (×2)',at(52,459)),('s23','S23 Vis bombée M5x8 - support de chercheur (×2)',at(19,48))])
    A06=('A06','A06 Plaque inférieure',at(55))
    add('fermeture',B+'2b Plaque inferieure','2b Plaque inférieure','À retirer pour ouvrir la monture',[A06],[('s19','S19 Vis bombée M4x6 - plaque inférieure (×2)',at(30,95)),('s16','S16 Vis bombée M3x5 - plaque inférieure (×2)',at(77,133))])
    add('frein',B+'3b Bloc frein','3b Bloc frein','Bloque l\'axe AD par la courroie quand le courant est coupé',[('A07','A07 Support de frein, côté châssis',at(251)),('A07','A07 Support de frein, côté frein',at(225)),('frein','C15 Frein SWB-003',un('frein')),('arbre','C08 Arbre du frein Ø5x40',at(226)),('p16','C01 Poulie GT2 16 dents',at(214)),('r625','C05 Roulements 625ZZ (×2)',at(218,224))],
        [('c12','C12 Entretoise M3x19 - bloc frein (×3)',at(206,219,227)),('s05','S05 Vis CHC M3x10 - supports de frein (×6)',at(209,210,212,213,223,228)),('s03','S03 Rondelle M5 - arbre du frein (×2)',at(211,220)),('s04','S04 Vis CHC M2x10 - frein (×3)',at(205,207,216)),('s01','S01 Rondelle M2 - frein (×3)',at(215,217,222)),('s09','S09 Écrou bas M2 - frein (×3)',at(204,208,221))])
    for k,suite,mot in(('ad','',('moteur','C07 Moteur AD 17HM15-0904S',at(201))),('ad23',' (moteur v2.3)',('moteur23','v2.3 Moteur AD 17HM15-1684S',[M((24.37766,-24.27117,63),(0,0,-1),(-.149276,-.988796,0))]))):
        add(k,B+'3 Axe AD'+suite,'3 Axe AD - motorisation et frein','Fixé sur le châssis A, fait tourner la monture autour du pied',[('red_corps','C06 Réducteur AD, corps',red(AD,'corps')),('red_onde','C06 Réducteur AD, générateur d\'onde',red(AD,'onde')),('A12','A12 Poulie principale AD, 70 dents',at(202)),('A08','A08 Support moteur AD',at(193)),mot,('p20','C02 Poulie moteur AD 20 dents',at(203)),('courroie200','C04 Courroie AD GT2 200 mm',at(189))],
        [('s14','S14 Vis bombée M3x30 - réducteur AD (×7)',at(71,78,106,135,145,147,184)),('s15','S15 Vis bombée M3x35 - réducteur AD et frein (×3)',at(100,128,130)),('s02','S02 Rondelle M3 - réducteur AD (×10)',at(23,38,44,68,72,82,87,114,117,143)),('s10','S10 Écrou bas M3 - réducteur AD (×10)',at(37,41,75,81,89,96,129,151,152,185)),('s13','S13 Vis bombée M3x16 - support moteur AD (×2)',at(195,200)),
         ('c11','C11 Entretoise M3x21 - moteur AD (×3)',at(188,190,198)),('s12','S12 Vis bombée M3x12 - moteur AD (×3)',at(191,192,197)),('s07','S07 Vis sans tête M3x3 - poulie AD (×3)',at(194,196,199))],[('frein',UN)])
    add('dec',B+'4 Axe DEC','4 Axe DEC - motorisation','Fixé sur le châssis B, fait tourner la platine',[('red_corps','C06 Réducteur DEC, corps',red(DEC,'corps')),('red_onde','C06 Réducteur DEC, générateur d\'onde',red(DEC,'onde')),('A12','A12 Poulie principale DEC, 70 dents',at(349)),('A08','A08 Support moteur DEC',fois(CORR,at(363))),('moteur','C07 Moteur DEC 17HM15-0904S',fois(CORR,at(353))),('p20','C02 Poulie moteur DEC 20 dents',fois(CORR,at(356))),('courroie166','C03 Courroie DEC GT2 166 mm',[M((-18.5,0,70),(1,0,0),(0,24.1703,24.2427))])],
        [('s14','S14 Vis bombée M3x30 - réducteur DEC (×9)',at(5,17,56,65,67,69,73,109,144)),('s15','S15 Vis bombée M3x35 - réducteur DEC (×1)',at(79)),('s02','S02 Rondelle M3 - réducteur DEC (×10)',at(0,21,33,34,57,62,113,115,126,346)),('s10','S10 Écrou bas M3 - réducteur DEC (×10)',at(7,11,26,40,47,54,107,108,134,137)),('s13','S13 Vis bombée M3x16 - support moteur DEC (×2)',at(357,361)),
         ('c11','C11 Entretoise M3x21 - moteur DEC (×3)',fois(CORR,at(355,362,364))),('s12','S12 Vis bombée M3x12 - moteur DEC (×3)',fois(CORR,at(350,358,360))),('s07','S07 Vis sans tête M3x3 - poulie DEC (×3)',at(351,352,354))])
    add('elec',B+'5 Electronique et GPS','5 Électronique et GPS','Sous la plaque supérieure',[('pcb01','PCB01 Carte principale et modules',un('pcb01')),('B03','B03 Support de l\'antenne GPS',at(45)),('gps','C17 Antenne GPS',at(86)),('B02','B02 Capot GPS',at(39)),('sma','C16 Câble SMA vers U.FL',un('sma')),('wifi','C19 Antenne Wi-Fi',at(127))],
        [('c13','C13 Entretoise M3x8 - carte principale (×3)',at(22,29,149)),('s17','S17 Vis bombée M3x6 - carte principale (×3)',at(102,138,460)),('s11','S11 Vis bombée M3x10 - capot GPS (×2)',at(60,101)),('s10','S10 Écrou bas M3 - capot GPS (×2)',at(111,112))])
    add('platine',B+'6 Platine DEC v2.0','6 Platine DEC v2.0','Tourne en DEC et porte le télescope',[('A09','A09 Platine Vixen / Losmandy',at(179)),('red_sortie','C06 Bride de sortie du réducteur DEC',red(DEC,'sortie')),('A10','A10 Mâchoires de la platine (×2)',at(153,158)),('molette','C20 Molettes M6 (×2)',at(164,167)),('B01','B01 Capot de la carte de la platine',at(160)),('pcb07','PCB07 Carte de la platine',un('pcb07')),('c22','C22 Ressorts Ø8 x 25 (×2)',[M((-73.5,26.4,z),(0,1,0),(1,0,0)) for z in(40,100)])]+cab('20:','cab_usb_p','cab_12v_p'),
        [('s06','S06 Vis CHC M3x30 - platine sur réducteur DEC (×11)',at(*DEC11))])
    # ---- kits
    K='Sous-ensembles kits/'; k1=lambda *n,**o:kp('v2.1',*n,**o); k2=lambda *n:fois(PLAT,kp('v2.2',*n))
    add('pied21',K+'1 Pied AD (kit v2.1)','1 Pied AD - kit v2.1','Fixe. Remplace le pied v2.0. Porte aussi le drapeau AD du kit v2.5',[('bride','v2.1 Bride d\'accouplement',k1("Bride d'accouplement v2.1")),('red_sortie','C06 Bride de sortie du réducteur AD, tournée de 18°',fois(T18((0,0,0),(0,0,1)),red(AD,'sortie'))),('vixen','C18 Plaque Vixen 80 mm',[mul(M((0,0,-3)),at(186)[0])]),('passe','v2.1 Tube passe-câble',k1('Passe-câble fixe')),('drap_ad','v2.5 Drapeau AD',kp('v2.5','RA flag')),
        ('xt60','v2.1 Prise XT60 de la bride',k1('Embase XT60E1-M')),('fiche','v2.1 Fiche XT60 du câble',k1('Fiche XT60 du câble')),('couvercle','v2.1 Couvercle de la prise',k1('Couvercle de la prise')),('boitier','v2.1 Boîtier du fusible d\'entrée',k1("Boîtier du fusible d'entrée")),('toit','v2.1 Toit du boîtier du fusible d\'entrée',k1('Toit du boîtier du fusible')),('capot','v2.1 Capot du boîtier du fusible d\'entrée',k1("Capot du fusible d'entrée")),('cf3','v2.1 Carte du fusible F3',k1("Carte du fusible d'entrée")),('f3','v2.1 Fusible F3',k1('Fusible F3, entrée'))]+cab('2k:','cab_bride'),
        [('s06','S06 Vis CHC M3x30 - bride v2.1 sur réducteur AD (×12)',fois(M((0,0,.2)),at(*AD12))),('m5x12','Vis M5x12 bombée - plaque Vixen (×4)',k1('Vis M5x12 bombée')),('m3x6f','Vis M3x6 fraisée - tube passe-câble (×6)',k1('Vis M3x6 fraisée')[:6]),('m3x6f','Vis M3x6 fraisée - couvercle (×2)',k1('Vis M3x6 fraisée')[6:]),('m25x8f','Vis M2,5x8 fraisée - prise XT60 (×2)',k1('Vis M2,5x8 fraisée')),('m3x20','Vis M3x20 bombée - boîtier F3',k1('Vis M3x20 bombée')),('m3x8f','Vis M3x8 fraisée - boîtier F3',k1('Vis M3x8 fraisée')),('m2x12','Vis M2x12 - charnière du capot F3',k1('Vis M2x12 cylindrique'))])
    S['pied24']=dict(S['pied21'],file='Sous-ensembles base v2.4/1 Pied AD (kit v2.1, sur la base)',label='1 Pied AD - kit v2.1, vissé sur la base',note='Sans la plaque Vixen C18 : la bride se visse directement sur le berceau de la base v2.4',parts=[q for q in S['pied21']['parts'] if q[0]!='vixen'],vis=[q for q in S['pied21']['vis'] if q[0]!='m5x12'])
    add('ferm26',K+'2b Plaque inferieure (kit v2.6)','2b Plaque inférieure - kit v2.6','Contrepoids. La plaque se visse par-dessus A06, avec quatre vis plus longues',[A06,('contrepoids','v2.6 Plaque contrepoids',kp('v2.6','Plaque contrepoids')),('barre','v2.6 Barre de contrepoids Ø20',kp('v2.6','Barre de contrepoids, 20 mm')),('poids','v2.6 Contrepoids de 5 kg',kp('v2.6','Contrepoids de 5 kg')),('bague','v2.6 Bagues d\'arrêt Ø20 (×2)',kp('v2.6',"Collier d'arbre DIN 705 A20"))],
        [('m4x12','Vis M4x12 cylindrique - plaque contrepoids (×2)',kp('v2.6','Vis M4x12, tête cylindrique')),('m3x12','Vis M3x12 cylindrique - plaque contrepoids (×2)',kp('v2.6','Vis M3x12, tête cylindrique'))])
    rel=mul(inv(at(153)[0]),at(164)[0]); MORS=[M((x,53,19.5),(0,-1,0),(1,0,0)) for x in(-36,36)]
    add('plat22',K+'6 Platine DEC (kit v2.2)','6 Platine DEC - kit v2.2','Remplace la platine v2.0. Tourne en DEC. Porte aussi le drapeau DEC du kit v2.5',[('platine22','v2.2 Platine à queue d\'aronde',k2("Platine à queue d'aronde v2.2")),('red_sortie','C06 Bride de sortie du réducteur DEC, tournée de 18°',fois(T18((0,0,70),(1,0,0)),red(DEC,'sortie'))),('cheminee','v2.2 Tube passe-câble',k2('Cheminée de câbles')),('drap_dec','v2.5 Drapeau DEC',kp('v2.5','DEC flag')),('tiroir','v2.2 Tiroir des connecteurs',k2('Tiroir de prises')),
        ('c12v','v2.2 Carte 12 V',k2('Carte 12 V avec ses prises')),('cusb','v2.2 Carte USB-C',k2('Carte USB-C')),('arret','v2.2 Plaque d\'arrêt (×2)',k2("Plaque d'arrêt")),('A10','A10 Mâchoire de la platine (×2)',fois(PLAT,MORS)),('molette','C20 Molettes de la v2.0 (×2)',[mul(PLAT,mul(q,rel)) for q in MORS]),('c22','C22 Ressorts de la v2.0 (×2)',[M((-75.5,26.4,z),(0,1,0),(1,0,0)) for z in(34,106)])]+cab('2k:','cab_usb_p','cab_12v_p'),
        [('s06','S06 Vis CHC M3x30 - platine v2.2 sur réducteur DEC (×12)',fois(PLAT,VIS22)),('filet','Filet rapporté M6 - molettes (×2)',k2('Filet rapporté M6')),('m25x5f','Vis M2,5x5 fraisée - tube passe-câble (×4)',k2('Vis M2,5x5 fraisée')),('m3x8f2','Vis M3x8 fraisée - tiroir (×2)',k2('Vis M3x8 fraisée')),('m2x8','Vis M2x8 - cartes (×2)',k2('Vis M2x8')),('em2','Écrou M2 - cartes (×2)',k2('Écrou M2')),('m5x12b','Vis M5x12 bombée - plaques d\'arrêt (×4)',k2('Vis M5x12 bombée'))])
    add('fus21',K+'Kit v2.1 - Carte a fusibles','Kit v2.1 - Carte à fusibles','Derrière la plaque inférieure',[('berceau','v2.1 Berceau de la carte à fusibles',k1('Berceau de la carte à fusibles')),('cfus','v2.1 Carte à fusibles',k1('Carte à fusibles')),('f1','v2.1 Fusible F1 (platine)',k1('Fusible F1, platine')),('f2','v2.1 Fusible F2 (monture)',k1('Fusible F2, monture')),('garde','v2.1 Écran des fils',k1('Écran des fils')),('isolant','v2.1 Feuille isolante',k1('Feuille isolante')),('mr30','v2.1 Connecteur ENTRÉE MR30',k1('Paire ENTRÉE, MR30')),('xt30','v2.1 Connecteur PLATINE XT30U',k1('Paire PLATINE, XT30U'))],
        [('m3x4','Vis M3x4 bombée - carte à fusibles (×2)',k1('Vis M3x4 bombée')),('ec3','Écrou carré M3 - carte à fusibles (×2)',k1('Écrou carré bas M3')),('m3x8b','Vis M3x8 bombée - écran des fils (×2)',k1('Vis M3x8 bombée')),('eb3','Écrou bas M3 - écran des fils (×2)',k1('Écrou bas M3'))])
    HOME='Câbles dessinés en position home, sans mou. La partie qui tourne est avec la platine'
    add('cables',B+'7 Cablage v2.0','7 Câblage v2.0',HOME,cab('20:','cab_motad','cab_motdec','cab_frein','cab_usb','cab_12v','cab_gps','cab_wifi','col_mot'))
    add('cables2k',K+'7 Cablage (kits)','7 Câblage - kits',HOME,cab('2k:','cab_motad','cab_motdec','cab_frein','cab_usb','cab_12v','cab_in1','cab_capad','cab_capdec','cab_gps','cab_wifi')+[(k,'v2.1 '+KIT[k][1],[UN]) for k in('fils_bride','fils_platine','fils_in','fils_saddle','colliers')]+cab('2k:','col_mot','col_usb1','col_usb2'))
    add('usb',B+'5b Adaptateur USB PCB09','5b Adaptateur USB PCB09','Au coin de la carte principale : relie le câble USB au Teensy',[('pcb09','PCB09 Adaptateur USB',[M((-3.5,0,98.4))])],[('c23','C23 Entretoise M3x11 - adaptateur USB',[M((-3.5,0,109.4))]),('s17','S17 Vis bombée M3x6 - adaptateur USB',[M((-3.5,0,95.15),(0,0,-1))])])
    add('butyle',K+'Kit v2.3 - Amortissement','Kit v2.3 - Amortissement (option)','Feuilles de butyle. Le reste du kit v2.3 est dans le firmware',[('butyle1','v2.3 Butyle, morceau 1 (plaque latérale B)',[M((-20,49,20),(0,-1,0),(1,0,0))]),('butyle3','v2.3 Butyle, morceau 3 (plaque latérale A)',[M((-2,-49,20),(0,1,0),(-1,0,0))])])
    for a,b,k,s,v,dx in(('AD','RA','capt_ad','sup_ad','m2x10a',(16.33,42.09,.6)),('DEC','DEC','capt_dec','sup_dec','m2x10d',(11.32883,42.00167,.6))):
        q=lambda *n,b=b:kp('v2.5',*n,d=b+' homing'); add(k,K+f'Kit v2.5 - Capteur home {a}',f'Kit v2.5 - Capteur home {a}','Serré sur une entretoise du moteur '+a,[(s,f'v2.5 Support du capteur {a}',q(b+' sensor bracket')),('contre',f'v2.5 Contre-mâchoire {a}',[mul(q('Clamp bar')[0],M(dx))]),('capt',f'v2.5 Carte du capteur {a}',q('Sensor board')),('tcpt',f'v2.5 Capteur optique {a}',q('Sensor TCPT1300X01')),('jst',f'v2.5 Connecteur JST {a}',q('Connector JST SH'))],
            [(v,f'Vis M2x10 - support du capteur {a} (×2)',q('Clamp bar')),('m2x5',f'Vis M2x5 - carte du capteur {a} (×2)',q('Sensor board'))])
    se24(add)
    return S
def inv(a): return [[a[j][i] for j in range(3)]+[-sum(a[j][i]*a[j][3] for j in range(3))] for i in range(3)]
# ---- kit v2.4: motorised alt/az base. Positions: json/positions/base24.json (base24.py), one frame for each moving group
LIB24='Kit v2.4/HEMY2.4 - Pieces du commerce'
B24=charge('base24') if os.path.exists(ICI+'/json/positions/base24.json') else {}
# key -> (name in the STEP, label, note, colour)
V24={k:(n,'v2.4 '+l,o[0] if o else '',c) for k,n,c,l,*o in (
 ('b01','B01_tripod_plate','v24','B01 Plaque de trépied'),('b02','B02_azimuth_plate','v24','B02 Plateau d\'azimut'),('b03e','B03E_cheek_east','v24','B03E Joue est'),('b03w','B03W_cheek_west','v24','B03W Joue ouest'),('b04','B04_cradle','v24','B04 Berceau'),('b05','B05_yoke','v24','B05 Traverse'),
 ('b06','B06_hub','v24','B06 Moyeu d\'altitude','Variante sans collerette possible, selon son prix'),('b07','B07_cross_pin_A','v24','B07 Tourillon'),('b08','B08_azimuth_cross_nut','v24','B08 Écrou d\'azimut'),
 ('p01','P01_altitude_wheel_90T','v24c','P01 Volant d\'altitude, 90 dents'),('p02','P02_azimuth_wheel','v24c','P02 Volant d\'azimut'),('p03','P03_brake_flag','v24c','P03 Drapeau du frein','Sa flèche montre l\'axe du berceau quand le frein est serré'),('p04','P04_azimuth_pulley_48T','v24c','P04 Poulie d\'azimut, 48 dents'),('p05','P05_azimuth_belt_cover','v24c','P05 Capot de la courroie d\'azimut'),
 ('p06','P06_altitude_belt_cover','v24c','P06 Capot de la courroie d\'altitude'),('p07','P07_azimuth_cover','v24c','P07 Cache-poussière de l\'écrou d\'azimut'),('p10','P10_latitude_scale','v24c','P10 Échelle de latitude','L\'échelle imprimée sur papier se colle dessus'),('p11','P11_latitude_pointer','v24c','P11 Aiguille de latitude'),
 ('p15','P15_azimuth_switch_block','v24c','P15 Bloc des fins de course d\'azimut'),('p16','P16_nut_bar','v24c','P16 Barrette à écrous'),('p17','P17_pressure_pad','v24c','P17 Patin de pression'),('p18','P18_switch_cam_pointer','v24c','P18 Came des fins de course, avec aiguille','Remplace l\'aiguille P11 quand le kit moteurs est monté'),
 ('p12a','P12_centring_ring_nut','v24c','P12 Petite bague de centrage - écrou d\'azimut'),('p12b','P12_centring_ring_slide_0','v24c','P12 Bague de centrage mince - collerette de la couronne'),('p12c','P12_centring_ring_ring_0','v24c','P12 Petite bague de centrage - ressort de la couronne'),('p12d','P12_centring_ring_pivot_E','v24c','P12 Grande bague de centrage - pivot'),
 ('h02','H02_bearing_6804','acier','H02 Roulement 6804','Centre le plateau d\'azimut'),('h03','H03_PTFE_sheet','blanc','H03 Feuille de glissement PTFE','0,5 mm, posée sans colle'),
 ('h04a','H04_ring_slide_flange_0','bronze','H04 Collerette PTFE-bronze 15x8x1 - couronne d\'azimut','Coussinet à collerette PAF08, tube limé au ras'),('h04p','H04_pivot_washer_in_E','bronze','H04 Rondelle PTFE-bronze 20x36 - pivot'),('h04f','H04_brake_washer_in','bronze','H04 Rondelle PTFE-bronze 12x24 - frein'),
 ('h05e','H05_nut_springs','acier_fonce','H05 Rondelles ressort 16x8,2 - écrou d\'azimut'),('h05a','H05_ring_springs_0','acier_fonce','H05 Rondelles ressort 16x8,2 - couronne d\'azimut'),('h06','H06_az_springs','acier_fonce','H06 Rondelles ressort 12,5x6,2 - vis d\'azimut'),('h07f','H07_brake_springs','acier_fonce','H07 Rondelles ressort 25x12,2 - frein'),('h07m','H07_hub_springs','acier_fonce','H07 Rondelles ressort 25x12,2 - moyeu'),('h08','H08_pivot_springs_E','acier_fonce','H08 Rondelles ressort 31,5x16,3 - pivot'),
 ('h09','H09_thrust_AXK1226_up','acier','H09 Butée à aiguilles AXK1226'),('h10','H10_thrust_F6-14M_W','acier','H10 Butée à billes F6-14M'),('h11p','H11_pivot_screw_M12x35_low_E','visserie','H11 Vis M12x35 tête basse - pivot'),('h11b','H11_ring_IR12x16x20_E','acier','H11 Bague trempée IR 12x16x20'),('h11f','H11_brake_screw_12x20','visserie','H11 Vis épaulée 12x20 M10 - frein'),
 ('h12e','H12_nut_washer_18','visserie','H12 Rondelle M6 large - écrou d\'azimut'),('h12a','H12_ring_washer_0','visserie','H12 Rondelle M6 - couronne d\'azimut'),('h12m','H12_ring_washer_M8_0','visserie','H12 Rondelle M8 - couronne d\'azimut'),('h12s','H12_washer_M18_E','visserie','H12 Rondelle M18 - pivot'),('h12p','H12_washer_M12_pivot_E','visserie','H12 Rondelle M12 - pivot'),('h12v','H12_az_washer_M6_a','visserie','H12 Rondelle M6 - vis d\'azimut'),('h12f','H12_washer_M12','visserie','H12 Rondelle M12 - frein'),
 ('h13p','H13_support_shim_E','visserie','H13 Cales 16x22 - pivot'),('h13f','H13_brake_shims','visserie','H13 Cales 12x18 - frein','Réglage pour un télescope lourd'),('h14p','H14_bush_16x18x10_E','bronze','H14 Coussinet 16x18x10 - pivot'),('h14v','H14_bush_6x8x10','bronze','H14 Coussinet 6x8x10 - vis d\'azimut'),
 ('h15c','H15_cone_screw_M8x25_E','visserie','H15 Vis M8x25 à pointe conique - traverse'),('h15e','H15_nut_M8_E','visserie','H15 Écrou M8 - traverse'),('h16z','H16_azimuth_screw_M6x90','visserie','H16 Vis d\'azimut M6x90'),('h16l','H16_altitude_screw_M6x100','visserie','H16 Vis d\'altitude M6x100'),
 ('h17v','H17_az_nut_M6','visserie','H17 Écrou M6 - volant d\'azimut'),('h17b','H17_az_nut_M6_thin','visserie','H17 Écrou bas M6 - volant d\'azimut'),('h17w','H17_nut_M4_wheel_0','visserie','H17 Écrou M4 - volant d\'altitude'),('h18','H18_lock_nut_KM1','visserie','H18 Écrou à encoches KM1'),('h19','H19_clamp_collar_10x24x9','visserie','H19 Bague de serrage 10x24x9'),
 ('h20','H20_rim_pin_0','acier','H20 Goupille 4x8 - centrage de la bride'),('h21b','H21_set_screw_M4x6_brass_tip_0','visserie','H21 Vis sans tête M4x6, bout laiton - tourillon'),('h21w','H21_set_screw_M4x6_wheel_0','visserie','H21 Vis sans tête M4x6 - volant d\'altitude'),
 ('h22e','H22_nut_screw_M6x12_low','visserie','H22 Vis M6x20 tête basse, coupée à 12 - écrou d\'azimut'),('h22a','H22_ring_screw_M6x20_low_0','visserie','H22 Vis M6x20 tête basse - couronne d\'azimut'),('h22j','H22_foot_M6x16_E0','visserie','H22 Vis CHC M6x16 - pied des joues'),
 ('h23e','H23_nut_pinch_M3x10','visserie','H23 Vis M3x16, coupée à 10 - pincement de l\'écrou d\'azimut'),('h23p','H23_bush_clamp_M4x16_E','visserie','H23 Vis M4x16 - serrage des coussinets'),('h23b','H23_flange_screw_M5x16_0','visserie','H23 Vis M5x16 - bride de la monture'),
 ('k01z','K01_motor_azimuth','moteur','K01 Moteur NEMA 17 d\'azimut'),('k01l','K01_motor_altitude','moteur','K01 Moteur NEMA 17 d\'altitude'),('k02z','K02_pulley_20T_azimuth','acier','K02 Poulie GT2 20 dents - azimut'),('k02l','K02_pulley_20T_altitude','acier','K02 Poulie GT2 20 dents - altitude'),
 ('k04z','K04_belt_GT2_180_azimuth','courroie','K04 Courroie GT2 180 mm - azimut'),('k04l','K04_belt_GT2_200_altitude','courroie','K04 Courroie GT2 200 mm - altitude'),('k05p','K05_set_screw_M3x6_0','visserie','K05 Vis sans tête M3x6 - poulie d\'azimut'),('k05e','K05_nut_M3_0','visserie','K05 Écrou M3 - poulie d\'azimut'),
 ('k05a','K05_motor_screw_M3x16_az0','visserie','K05 Vis M3x16 - moteur et capot d\'azimut'),('k05b','K05_motor_washer_M3x16_az0','visserie','K05 Rondelle M3 - moteur d\'azimut'),('k05c','K05_cover_screw_M3x8_az1','visserie','K05 Vis M3x8 - capot d\'azimut'),
 ('k05d','K05_motor_screw_M3x12_alt0','visserie','K05 Vis M3x12 - moteur d\'altitude'),('k05f','K05_motor_washer_M3x12_alt0','visserie','K05 Rondelle M3 - moteur d\'altitude'),('k05g','K05_motor_screw_M3x16_alt1','visserie','K05 Vis M3x16 - moteur d\'altitude'),('k05h','K05_cover_screw_M3x8_alt0','visserie','K05 Vis M3x8 - capot d\'altitude'),
 ('k09la','K09_switch_alt','noir','K09 Fin de course altitude, D2SW-3L2H','Un seul interrupteur pour les deux bouts : 20,4 et 64,7°'),('k09lb','K09_switch_alt_terminals_0','acier','K09 Fin de course altitude - bornes'),('k09lc','K09_switch_alt_lever','acier','K09 Fin de course altitude - levier','Dessiné à mi-course, il ne bouge pas'),('k09g','K09_switch_alt_roller','blanc','K09 Fins de course - galets'),
 ('k09ma','K09_switch_minus','noir','K09 Fin de course AZ-, D2SW-3L2H','AZ- = base tournée dans le sens antihoraire, vue de dessus'),('k09mb','K09_switch_minus_terminals_0','acier','K09 Fin de course AZ- - bornes'),('k09mn','K09_switch_minus_terminals_2','acier','K09 Fin de course AZ- - borne coupée'),('k09mc','K09_switch_minus_lever','acier','K09 Fin de course AZ- - levier','Dessiné à mi-course, il ne bouge pas'),
 ('k09pa','K09_switch_plus','noir','K09 Fin de course AZ+, D2SW-3L2H','AZ+ = base tournée dans le sens horaire, vue de dessus'),('k09pb','K09_switch_plus_terminals_0','acier','K09 Fin de course AZ+ - bornes'),('k09pc','K09_switch_plus_lever','acier','K09 Fin de course AZ+ - levier','Dessiné à mi-course, il ne bouge pas'),
 ('k09v1','K09_screw_M2x10_alt0','visserie','K09 Vis M2x10 - fin de course altitude'),('k09e1','K09_nut_M2_alt0','visserie','K09 Écrou M2 - fin de course altitude'),('k09v2','K09_screw_M2x12_minus0','visserie','K09 Vis M2x12 - fins de course d\'azimut et butée du levier'),('k09e2','K09_nut_M2_minus0','visserie','K09 Écrou M2 - fin de course AZ-'),('k09e3','K09_nut_M2_plus0','visserie','K09 Écrou M2 - fin de course AZ+'),
 ('k09v3','K09_screw_M3x12_clamp0','visserie','K09 Vis M3x12 - serrage du bloc P15'),('k09e4','K09_nut_M3_clamp0','visserie','K09 Écrou M3 - serrage du bloc P15'),('k09v4','K09_screw_M3x12_cam','visserie','K09 Vis M3x12 - serrage de la came'),('k09e5','K09_nut_M3_cam','visserie','K09 Écrou M3 - serrage de la came'))}
# parts rebuilt with sketches and features (kit_v24.py); the others are shapes in the library
NAT24={k:'Kit v2.4/HEMY2.4 - '+n for k,n in dict(b01='Tripod plate',b02='Azimuth plate',b03e='Cheek east',b03w='Cheek west',b04='Cradle',b05='Yoke',b06='Altitude hub (with saw cuts)',b07='Cross pin',b08='Azimuth cross nut (with slit)',p07='Azimuth cover',p01='Altitude wheel',p02='Azimuth wheel',p03='Brake flag',p04='Azimuth pulley (kit)',p05='Azimuth belt cover (kit)',p06='Altitude belt cover (kit)',p10='Latitude scale',p11='Latitude pointer',p15='Azimuth switch block (kit)',p16='Nut bar (kit)',p17='Pressure pad (kit)',p18='Switch cam with pointer (kit)').items()}
PK.update({k:(f,V24[k][3]) for k,f in NAT24.items() if os.path.exists(RACINE+f+'.FCStd')}); PK.update({k:('Kit v2.4/HEMY2.4 - '+n,'v24c') for k,n in(('p08','Tension hook (kit tool)'),('p12','Centring rings (set)'),('p13','Controller box'),('p14','Controller lid')) if os.path.exists(RACINE+'Kit v2.4/HEMY2.4 - '+n+'.FCStd')})
def se24(add):
    if not B24: return
    def L(k): return [UN]+[q[1] for q in B24[V24[k][0]]['copies']]
    def q(*K): return [(k,V24[k][1]+(f' (×{len(L(k))})' if len(L(k))>1 else ''),L(k)) for k in K]
    D='Sous-ensembles base v2.4/'
    add('b1',D+'Base 1 - Pied','Base 1 - Pied','Fixe, vissé sur le trépied',q('b01','h02'))
    add('b2',D+'Base 2 - Ecrou azimut','Base 2 - Écrou d\'azimut','Glisse dans le V de la plaque de trépied et tourne avec l\'azimut',q('b08','p07','p12a'),q('h22e','h05e','h12e','h23e'))
    add('b3',D+'Base 3 - Plateau azimut et joues','Base 3 - Plateau d\'azimut et joues','Tourne de ±8,29° en azimut',q('b02','h03','b03e','b03w','p10','h14p','h11b','h04p','h04a','p12b','p12c','p12d','h14v'),q('h22j','h22a','h05a','h12a','h12m','h11p','h12p','h13p','h08','h12s','h15c','h15e','h23p'))
    add('b3v',D+'Base 3b - Volant azimut','Base 3b - Volant d\'azimut','La vis M6 avance de 1 mm par tour : environ 25 tours de -8 à +8°',q('h16z','p02','h10'),q('h17v','h17b','h06','h12v'))
    add('b4',D+'Base 4 - Berceau','Base 4 - Berceau','Porte la monture. S\'incline de 19,7 à 65,3° de latitude',q('b04','p03','h20','h04f'),q('h23b','h21b','h11f','h12f','h13f','h07f'))
    add('b4m',D+'Base 4b - Index (a la main)','Base 4b - Aiguille de latitude (à la main)','Masqué au départ : à afficher quand vous masquez le kit moteurs, à la place de la came',q('p11'))
    add('b5',D+'Base 5 - Bras altitude','Base 5 - Traverse','Pivote entre les deux joues',q('b05','h09'))
    add('b6',D+'Base 6 - Volant altitude','Base 6 - Volant d\'altitude','67 tours de 20 à 65° de latitude',q('b06','p01'),q('h07m','h18','h19','h21w','h17w'))
    add('b7',D+'Base 7 - Vis altitude','Base 7 - Vis d\'altitude','Pousse le berceau : 1 mm par tour de volant',q('b07','h16l'))
    add('bk1',D+'Base K1 - Kit moteurs, azimut','Base K1 - Kit moteurs, azimut (option)','Pour voir la base réglée à la main : masquez K1 à K6 et affichez « Base 4b »',q('k01z','k02z','k04z','p05'),q('k05a','k05b','k05c'))
    add('bk2',D+'Base K2 - Kit moteurs, poulie azimut','Base K2 - Kit moteurs, poulie d\'azimut (option)','Tourne avec le volant d\'azimut',q('p04'),q('k05p','k05e'))
    add('bk3',D+'Base K3 - Kit moteurs, altitude','Base K3 - Kit moteurs, altitude (option)','Fixé sous la traverse',q('k01l','k02l','k04l','p06'),q('k05d','k05f','k05g','k05h'))
    add('bk4',D+'Base K4 - Kit moteurs, fins de course','Base K4 - Kit moteurs, fins de course (option)','Coupent le relais des moteurs avant chaque butée. Fixes par rapport aux joues',q('p15','p16','p17','k09la','k09lb','k09lc','k09ma','k09mb','k09mn','k09mc','k09pa','k09pb','k09pc','k09g'),q('k09v1','k09e1','k09v2','k09e2','k09e3','k09v3','k09e4'))
    add('bk5',D+'Base K5 - Kit moteurs, came','Base K5 - Kit moteurs, came et aiguille (option)','Tourne avec le berceau et pousse le fin de course d\'altitude. Remplace l\'aiguille P11',q('p18'),q('k09v4','k09e5'))
    add('bk6',D+'Base K6 - Kit moteurs, boitier','Base K6 - Kit moteurs, boîtier de commande (option)','Place indicative : en vrai, une sangle le tient sur un pied du trépied, qui n\'est pas dessiné. Carte, relais et prises ne sont pas dessinés non plus',[('p13','v2.4 P13 Boîtier de commande',[UN]),('p14','v2.4 P14 Couvercle du boîtier de commande',[UN])])
BOITIER=M((-39,-125,-105),(0,-1,0),(0,0,-1))   # beside the base, sockets at the top: shown there because the tripod is not drawn
def pose24(lat=48,az=0):
    """matrix of every moving group of the base, and of the mount (axes AD = Z) screwed on the cradle. mm, degrees"""
    AN,AU,YB,ZB,YP,ZP=92.5,8.6,-80.6,71.4,14.,62.5; l=math.radians(lat); Z=autour((0,0,0),(0,0,1),az); T=mul(Z,mul(M((0,YP,ZP)),autour((0,0,0),(1,0,0),lat-90)))
    y,z=YP+AU*math.cos(l)-AN*math.sin(l),ZP+AU*math.sin(l)+AN*math.cos(l); L=math.hypot(y-YB,z-ZB); inc=math.degrees(math.atan2(y-YB,z-ZB)); bras=mul(Z,mul(M((0,YB,ZB)),autour((0,0,0),(1,0,0),-inc))); a=math.radians(az); yn=(-87.5+2*math.sin(a))/math.cos(a)
    P=dict(b1=UN,b2=mul(M((2,yn,0)),autour((0,0,0),(0,0,1),az)),b3=Z,b3v=Z,b4=T,b5=bras,b6=bras,b7=mul(bras,M((0,0,L))),bk1=Z,bk2=Z,bk3=bras,bk4=Z,bk5=T,b4m=T,bk6=BOITIER)
    P['monture']=mul(T,mul(M((0,-46,22)),mul(autour((0,0,0),(0,0,1),90),M((0,0,30.5))))); return P
# the same poses as formulas of FreeCAD, for the table "Réglages" of the mounts with the base: (name, type, formula, note)
CALCUL24=[('lat','Angle','min(max(Latitude; 19.7deg); 65.3deg)','Latitude, limitée par les butées'),('az','Angle','min(max(Azimut; -8.29deg); 8.29deg)','Azimut, limité par les butées'),
 ('axe_y','Length','14mm + 8.6mm * cos(lat) - 92.5mm * sin(lat)','Tourillon, distance au centre'),('axe_z','Length','62.5mm + 8.6mm * sin(lat) + 92.5mm * cos(lat)','Axe du bras, hauteur'),
 ('bras','Length','sqrt((axe_y + 80.6mm)^2 + (axe_z - 71.4mm)^2)','Longueur du bras, du pivot à l\'axe'),('bras_angle','Angle','atan2(axe_y + 80.6mm; axe_z - 71.4mm)','Inclinaison du bras'),
 ('ecrou_y','Length','(-87.5mm + 2mm * sin(az)) / cos(az)','Écrou d\'azimut dans son V'),('ecrou_x','Length','2mm * cos(az) + ecrou_y * sin(az)','Écrou d\'azimut sur la vis'),
 ('tours_altitude','Float','(67.2761030997mm - bras) / 1mm','Tours du volant d\'altitude depuis 48° (1 mm par tour)'),('tours_azimut','Float','(2mm - ecrou_x) / 1mm','Tours du volant d\'azimut depuis 0° (1 mm par tour)')]
def _pl(v,a,g): return f'create(<<placement>>; create(<<vector>>; {v[0]}; {v[1]}; {v[2]}); create(<<rotation>>; create(<<vector>>; {a[0]}; {a[1]}; {a[2]}); {g}))'
_X,_Z=(1,0,0),(0,0,1); _az=_pl((0,0,0),_Z,'Reglages.az'); _bras=_az+' * '+_pl((0,'-80.6','71.4'),_X,'-1 * Reglages.bras_angle')
EXPR24={'b2':_pl((2,'Reglages.ecrou_y / 1mm',0),_Z,'Reglages.az'),'b3':_az,'bk1':_az,'b4':_az+' * '+_pl((0,14,'62.5'),_X,'Reglages.lat - 90deg'),'b5':_bras,'bk3':_bras,'b7':_bras+' * '+_pl((0,0,'Reglages.bras / 1mm'),_Z,'0deg'),
 'b6':_bras+' * '+_pl((25,0,0),_Z,'Reglages.tours_altitude * 360deg')+' * '+_pl((-25,0,0),_Z,'0deg'),'b3v':_az+' * '+_pl((0,'-87.5',24),_X,'Reglages.tours_azimut * 360deg')+' * '+_pl((0,'87.5',-24),_X,'0deg')}
EXPR24['bk2']=EXPR24['b3v']; EXPR24['bk4']=EXPR24['b3']; EXPR24['bk6']=_pl((-39,-125,-105),(1,1,-1),'120deg'); EXPR24['bk5']=EXPR24['b4m']=EXPR24['b4']; EXPR24['b1']=_pl((0,0,0),_Z,'0deg')
def place24(P): a=P.Rotation.Axis; return _pl([round(x,9) for x in P.Base],[round(x,12) for x in a],f'{math.degrees(P.Rotation.Angle):.10f}deg')
CALCUL24_AXES=[('ad','Angle','min(max(AD; -105deg); 90deg)','AD, dans les limites du firmware'),('dec','Angle','min(max(DEC; -180deg); 180deg)','DEC')]
EXPR24_AD=' * '+_pl((0,0,0),_Z,'Reglages.ad'); EXPR24_DEC=' * '+_pl((0,0,70),_X,'Reglages.dec')+' * '+_pl((0,0,-70),_X,'0deg')
BASE24=[(k,'base') for k in('b1','b2','b3','b3v','b4','b4m','b5','b6','b7','bk1','bk2','bk3','bk4','bk5','bk6')]; CACHE24=('b4m',)   # hidden at first: by hand only
# ---- complete mounts: (sub-assembly, how it is held: 'sol', 'fixe' or an axis)
HAUT={'v20':('HEMY v2.0 - Monture complete','HEMY v2.0',[('pied','sol'),('chassis','AD'),('fermeture','fixe'),('ad','fixe'),('dec','fixe'),('elec','fixe'),('platine','DEC'),('usb','fixe'),('cables','fixe')]),
      'kits':('HEMY v2.0 + kits - Monture complete','HEMY v2.0 + kits v2.1, v2.2, v2.3, v2.5 et v2.6',[('pied21','sol'),('chassis','AD'),('ferm26','fixe'),('ad23','fixe'),('dec','fixe'),('elec','fixe'),('plat22','DEC'),('fus21','fixe'),('usb','fixe'),('cables2k','fixe'),('butyle','fixe'),('capt_ad','fixe'),('capt_dec','fixe')])}
if B24:
    HAUT['base']=('HEMY v2.4 - Base polaire','HEMY v2.4 - Base polaire',BASE24)
    HAUT['tout']=('HEMY v2.0 + kits + base v2.4 - Monture complete','HEMY v2.0 + kits v2.1 à v2.6',BASE24+[('pied24','berceau')]+[q for q in HAUT['kits'][2] if q[0]!='pied21'])
def fichier(k):
    """key -> (file, object name in it or None for the body)"""
    if k in P20: return P20[k][0],None
    if k in PK: return PK[k][0],None
    if k in BIB: return BIB[k][0],k
    if k in KIT: return KIT[k][0],k
    if k in CABLE: return CABLE[k][:2]
    if k in V24: return LIB24,k
    return {'courroie166':MECA,'c23':VIS,'pcb09':ELEC}.get(k,'Kit v2.3/HEMY2.3 - Pieces du commerce'),k
LISEZ={'v20':['HEMY v2.0 - monture complète','','Couleurs : châssis gris-bleu, cubes d\'angle dorés, plaques gris clair, pièces mobiles gris foncé, impressions 3D sable,','laiton, vis presque noires, cartes vertes, moteurs et courroies noirs.','','Faire tourner les axes : double-cliquez sur l\'assemblage dans l\'arbre, puis tirez la platine (DEC) ou le châssis (AD) à la souris.','Pour revenir à la position home : fermez sans enregistrer.','Position dessinée : home. Limites AD du firmware : -105° à +90°. Le sens reste à vérifier sur la monture.','','Le moteur DEC est tourné de 3,97° par rapport au dessin Onshape, pour que la courroie de 166 mm soit à la bonne longueur.','','Les câbles sont dessinés pour la position home, sans mou. Ils sont coupés au milieu du tube DEC : une partie tourne avec la platine, l\'autre reste au châssis.','Pour déplacer un câble : ouvrez le fichier dans Cables/, puis double-cliquez sur son « Trajet ».']}
LISEZ['kits']=['HEMY v2.0 avec les kits v2.1, v2.2, v2.3, v2.5 et v2.6','','Couleurs des kits (foncé = métal, clair = impression 3D) :','  rouge = v2.1 bride et fusibles','  bleu = v2.2 platine','  vert = v2.3 silence (options)','  turquoise = v2.4 base polaire','  violet = v2.5 home automatique','  jaune = v2.6 contrepoids','Les pièces gardées de la v2.0 ont les couleurs de la v2.0.','','Le kit v2.4 (base alt-azimutale) est encore en cours : il n\'est pas ici.','Les kits sont calculés, mais ils n\'ont jamais été fabriqués ni essayés.','','Rouge : le + ; noir : le -.']+LISEZ['v20'][5:]
_b=['Base polaire réglable, motorisable. Turquoise foncé = métal, turquoise clair = impression 3D.','Dessinée et calculée, jamais fabriquée ni essayée. Trépied, câbles des moteurs, carte et relais ne sont pas dessinés.','',
 'Changer la latitude, l\'azimut : cliquez sur « Réglages » dans l\'arbre, puis tapez l\'angle dans l\'onglet Données. Tout se place, et les volants de la base tournent du bon nombre de tours.','Butées : 19,7 à 65,3° et ±8,29°. La souris ne tire rien dans ce fichier : FreeCAD ne sait pas déplacer un mécanisme en boucle fermée.','Voir la base réglée à la main : masquez les six sous-ensembles « Base K1 » à « Base K6 », puis affichez « Base 4b - Aiguille de latitude ».','Fins de course : leurs leviers sont dessinés à mi-course et ne bougent pas. Tout près des butées, un galet entre donc un peu dans la came ou dans la plaque de trépied : en vrai, le levier s\'écarte.','Boîtier de commande : sa place est indicative. En vrai, une sangle le tient sur un pied du trépied.','Pour revenir à 48° : fermez sans enregistrer.']
LISEZ['base']=['HEMY v2.4 - base polaire','']+_b
LISEZ['tout']=['HEMY v2.0 avec les kits v2.1 à v2.6','','La base v2.4 :']+_b+['','La monture : elle est vissée directement sur le berceau, sans la plaque Vixen C18. AD (-105 à +90°) et DEC se tapent aussi dans « Réglages ».','Pour les tourner à la souris, ouvrez plutôt « HEMY v2.0 + kits - Monture complete ».']+[x for x in LISEZ['kits'][2:] if 'v2.4 (base' not in x and not x.startswith(('Faire tourner','Pour revenir'))]
