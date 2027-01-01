"""Description of the whole mount: colours, bought components, sub-assemblies, kits. No FreeCAD here, only data.
Positions of v2.0 come from ASM_HEMY2.step (index.json made by step_index.py), positions of the kits from their published STEP files."""
import json, math, os, re
import codes
ICI=os.path.dirname(os.path.abspath(__file__)); RACINE=os.path.dirname(ICI)+'/'; DATA=os.environ.get('HEMY_STEP','/tmp/hemy-step')+'/'  # shapes cut by step_decoupe.py; only commerce.py and controle.py need them
# ---- colours: v2.0 = colour of the material, kits = one strong colour each
C=dict(cube=(.80,.722,.349),chassis=(.56,.61,.68),plaque=(.80,.83,.87),mobile=(.42,.50,.62),imprime=(.93,.84,.68),acier=(.62,.64,.67),acier_fonce=(.42,.44,.47),moteur=(.17,.18,.20),courroie=(.07,.07,.08),laiton=(.85,.68,.25),visserie=(.30,.31,.33),carte=(.10,.42,.24),noir=(.13,.13,.14),
       v21=(.78,.13,.17),v21c=(.95,.50,.46),v22=(.13,.34,.72),v22c=(.47,.68,.95),v23=(.15,.60,.33),v23c=(.47,.80,.55),v25=(.46,.22,.66),v25c=(.74,.58,.88),v26=(.95,.68,.08),v26c=(.98,.84,.45),v27=(.03,.42,.46),v27c=(.42,.80,.80),bronze=(.80,.62,.36),connecteur=(.93,.76,.20),
       bleu=(.10,.32,.85),rouge=(.85,.08,.10),vert=(.10,.60,.22),jaune=(.98,.83,.05),blanc=(.95,.95,.93),gris=(.55,.56,.58),beige=(.80,.66,.45))  # last line: wires
LEGENDE=[('Parts of v2.0',None),('Main frames A and B','chassis'),('Corner cubes','cube'),('Plates','plaque'),('Machined parts that move','mobile'),('3D prints','imprime'),('Reducers, bearings','acier'),('Motors','moteur'),('Brass spacers','laiton'),('Screws, nuts, washers','visserie'),('Electronic boards','carte'),
         ('Kits (dark = metal, light = 3D printed)',None),('Power kit','v21'),('Saddle kit','v22'),('Quiet kit','v23'),('Homing kit','v25'),('Counterweight of HEMY v2.1','v26'),('Polar Base','v27')]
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
VIS='parts/bought/Screws'; MECA='parts/bought/Mechanics'; ELEC='parts/bought/Electronics'
def _is(*n): return lambda c:c['name'] in n and len(c['path'])<4
FILS_FREIN=('____11','____12')  # stubs of the brake wires in the STEP: replaced by the real cable (cables.py)
BIB={
 'red_corps':(MECA,'C06 Reducer ZXK17-100 - body','Stays fixed to the main frame','acier',lambda c:c['top']==AD and 'ZXK17' in c['path'] and reducteur(c)=='corps'),
 'red_onde':(MECA,'C06 Reducer ZXK17-100 - wave generator','Turns with the large pulley, 100 times faster than the axis','acier_fonce',lambda c:c['top']==AD and 'ZXK17' in c['path'] and reducteur(c)=='onde'),
 'red_sortie':(MECA,'C06 Reducer ZXK17-100 - output flange','This is the part that turns the axis','acier_fonce',lambda c:c['top']==AD and 'ZXK17' in c['path'] and reducteur(c)=='sortie'),
 'moteur':(MECA,'C07 Motor NEMA 17 17HM15-0904S','0.9° per step','moteur',_is('17HM15-0904S')),
 'courroie200':(MECA,'C04 Belt GT2 200 mm','Width 6 mm','courroie',_is('Belt 200mm')),
 'p20':(MECA,'C02 Pulley GT2 20 teeth','Bore 5 mm','acier',_is('GT2-20T-5B')), 'p16':(MECA,'C01 Pulley GT2 16 teeth','Bore 5 mm','acier',lambda c:c['name']=='GT2-16T-5B'),
 'r625':(MECA,'C05 Bearing 625ZZ','','acier',lambda c:c['name']=='Bearing 625ZZ'), 'arbre':(MECA,'C08 Brake shaft Ø5x40','With a flat','acier',lambda c:c['name']=='Axe d5x40'),
 'frein':(MECA,'C15 Brake SWB-003','Locks the RA axis when the power is off','noir',lambda c:'SWB-003' in c['path'] and c['name'] not in FILS_FREIN),
 'poignee':(MECA,'C14 Handle 88 mm','Mentor 3270.0883','noir',lambda c:c['name'].startswith('3270')), 'vixen':(MECA,'C18 Vixen plate 80 mm','','mobile',_is('Vixen rail 80mm')),
 'chercheur':(MECA,'C21 Viewfinder support','Optional','noir',_is('Polar viewfinder')),
 'pcb01':(ELEC,'PCB01 Main board and its modules','HEMY Redux v2.6.5M with PCB02, PCB04, PCB05 and PCB06. The very small components are not drawn',None,lambda c:c['top']=='3D_PCB_Module_2'),
 'pcb07':(ELEC,'PCB07 Saddle board v2.0','12 V and USB-C, optional',None,lambda c:c['top'].startswith('AstraDove') and (c['name'].startswith('COMPOUND') or c['name'].startswith('i1Nd'))),
 'pcb08':(ELEC,'PCB08 Flange 12 V inlet','Optional',None,lambda c:c['name'].startswith('Xh8A')),
 'gps':(ELEC,'C17 GPS antenna 25 x 25','TE 2108852-1','imprime',_is('GPS C-2108852-1')), 'sma':(ELEC,'C16 SMA to U.FL cable','','laiton',_is('SMA to IPEX cable','SMA Washer')), 'wifi':(ELEC,'C19 Wi-Fi antenna 2.4 GHz','','noir',_is('GW.26.0112')),
}
def _v(k,label,name,col='visserie',ref=''): BIB[k]=(VIS,label,ref,col,lambda c,n=name:c['name']==n)
for k,l,n,*o in(('s01','S01 Washer M2','Chamfered plain washer normal M2'),('s02','S02 Washer M3','Chamfered plain washer normal M3'),('s03','S03 Washer M5','Chamfered plain washer normal M5'),('s04','S04 Socket head screw M2x10','Hex socket head cap screw M2x0.40 x 10'),('s05','S05 Socket head screw M3x10','Hex socket head cap screw M3x0.50 x 10'),('s06','S06 Socket head screw M3x30 class 12.9','Hex socket head cap screw M3x0.50 x 30'),
    ('s07','S07 Set screw M3x3, cone point','Cone point hex socket set screw M3x0.5 x 3'),('s08','S08 Button head screw M5x10','Socket button head screw M5x0.8 x 10','visserie','Under the Vixen plate, the parts list asks for M5x12 (S25)'),('s23','S23 Button head screw M5x8','Socket button head screw M5x0.8 x 8'),('s09','S09 Thin nut M2','Hex thin nut grade A & B M2'),('s10','S10 Thin nut M3','Hex thin nut grade A & B M3'),('s11','S11 Button head screw M3x10','Socket button head screw M3x0.5 x 10'),('s12','S12 Button head screw M3x12','Socket button head screw M3x0.5 x 12'),('s13','S13 Button head screw M3x16','Socket button head screw M3x0.5 x 16'),
    ('s14','S14 Button head screw M3x30','Socket button head screw M3x0.5 x 30'),('s15','S15 Button head screw M3x35','Socket button head screw M3x0.5 x 35'),('s16','S16 Button head screw M3x5','Socket button head screw M3x0.5 x 5'),('s17','S17 Button head screw M3x6','Socket button head screw M3x0.5 x 6'),('s18a','S20 Button head screw M4x8','Socket button head screw M4x0.7 x 8','visserie','Onshape drawing. On the real mount: M4x10 (S18) with a 0.8 mm washer (S24)'),('s18','S18 Button head screw M4x10','Socket button head screw M4x0.7 x 10'),('s19','S19 Button head screw M4x6','Socket button head screw M4x0.7 x 6')): _v(k,l,n,*o)
for k,l,n in(('c11','C11 Spacer M3x21 male-female','M3x21+6mm'),('c12','C12 Spacer M3x19','M3x19+6mm'),('c13','C13 Spacer M3x8','M3x8mm')): _v(k,l,n,'laiton')
# made parts of v2.0: key -> (file, label, colour)
P20={c:(codes.fichier(c),codes.label(c),coul) for coul,L in dict(chassis=('A01','A02'),plaque=('A03','A04','A05','A06'),mobile=('A07','A08','A09','A10','A11','A12'),imprime=('B01','B02','B03'),cube=('C10',)).items() for c in L}
P20={c:P20[c] for c in ('A01','A02','A03','A04','A05','A06','A07','A08','A09','A10','A11','A12','B01','B02','B03','C10')}
ONS={'Main frame A':'A01','Main frame B':'A02','Lateral A':'A03','Lateral B':'A04','Top plate':'A05','Bottom plate':'A06','Brake support':'A07','MotorRotSpacer':'A08','Dovetail tiny':'A09','Dovetail Fix':'A10','Housing DC base':'A11','Pulley 70Ts CNC':'A12','Dovetail PCB cover':'B01','GPS cover':'B02','I3D05 - Antenna Support':'B03'}
BIB['cube_m3']=(MECA,'C09 Corner cube M3','Joins the bottom plate and the lateral plates','cube',lambda c:c['name'].startswith('Ecrou carr') and c['defn']['vol']<1000)
CUBE=lambda c:c['name'].startswith('Ecrou carr') and c['defn']['vol']>1000
# ---- bought parts of the kits: (kit, file, key, label, note, colour, [names in the STEP]); one entry can join several solids
KIT={}
for kit,l in {'PW':[
  ('xt60','XT60 inlet of the flange','12 V inlet. Panel socket XT60E1-M','connecteur',['Inlet XT60E1-M']),('fiche','XT60 plug of the cable','Power cable side','connecteur',['XT60 plug of the cable']),
  ('cf3','Inlet fuse board F3','Inlet fuse','carte',['Inlet fuse board']),('f3','Fuse F3','Inlet','v21c',['Fuse F3, inlet']),('cfus','Fuse board','Fuses F1 and F2','carte',['Fuse board']),('f1','Fuse F1 (saddle)','','v21c',['Fuse F1, saddle']),('f2','Fuse F2 (mount)','','v21c',['Fuse F2, mount']),
  ('mr30','INPUT connector MR30','','connecteur',['INPUT pair, MR30']),('xt30','SADDLE connector XT30U','','connecteur',['SADDLE pair, XT30U']),
  ('m3x6f','Countersunk screw M3x6','','visserie',['Screw M3x6, countersunk']),('m3x20','Button head screw M3x20','','visserie',['Screw M3x20, button head']),('m3x8f','Countersunk screw M3x8','','visserie',['Screw M3x8, countersunk']),('m2x12','Socket head screw M2x12','','visserie',['Screw M2x12, socket head']),
  ('m5x12','Button head screw M5x12','','visserie',['Screw M5x12, button head']),('m3x4','Button head screw M3x4','','visserie',['Screw M3x4, button head']),('m3x8b','Button head screw M3x8','','visserie',['Screw M3x8, button head']),('ec3','Square nut M3','Thin model','visserie',['Thin square nut M3']),('eb3','Thin nut M3','','visserie',['Thin nut M3']),
  ('fils_bride','Wires, flange to INPUT','Drawn in the home position',('rouge','noir'),['Flange wires, from the RA tube to INPUT']),('fils_platine','Wires, saddle to SADDLE','Drawn in the home position',('rouge','noir'),['Saddle wires, from the DEC tube to SADDLE']),('fils_in','Wires, INPUT to fuse board','Drawn in the home position',('rouge','noir'),['IN wires of the fuse board']),
  ('fils_saddle','Wires, fuse board to SADDLE','Drawn in the home position',('rouge','noir'),['SADDLE wires of the fuse board']),('fils_frein','RA brake wires','Existing yellow wires','v26c',['Yellow wires of the RA brake']),
  ('colliers','Cable ties A, B, C and D','Hold the wires','noir',['Cable tie A, slot 2','Cable tie B, slot 3','Cable tie C, slot 4','Cable tie D, spacer of the RA motor'])],
 'SD':[('c12v','12 V board','With its connectors','carte',['12 V board with its sockets']),('cusb','USB-C board','','carte',['USB-C board']),
  ('m3x25','Socket head screw M3x25','','visserie',['Screw M3x25, socket head']),('m3x8f2','Countersunk screw M3x8','','visserie',['Screw M3x8, countersunk']),('m2x8','Screw M2x8','','visserie',['Screw M2x8']),('em2','Nut M2','','visserie',['Nut M2']),('m5x16f','Countersunk screw M5x16','','visserie',['Screw M5x16, countersunk'])],
 'HM':[('capt','Sensor board','','carte',['Sensor board']),('tcpt','Optical sensor','TCPT1300X01, sees the flag pass','noir',['Sensor TCPT1300X01']),('jst','JST connector','JST SH','imprime',['Connector JST SH']),('m2x10a','Screw M2x10 - sensor bracket RA (×2)','','visserie',['#0:1:1:9','#0:1:1:10']),('m2x10d','Screw M2x10 - sensor bracket DEC (×2)','','visserie',['#0:1:1:18','#0:1:1:19']),('m2x5','Screw M2x5 - sensor board (×2)','','visserie',['#0:1:1:11','#0:1:1:12'])],
 'CW':[('m4x12','Socket head screw M4x12','Replaces two M4x6 screws of the bottom plate','visserie',['Screw M4x12, socket head']),('m3x12','Socket head screw M3x12','Replaces two M3x5 screws of the bottom plate','visserie',['Screw M3x12, socket head']),('barre','Counterweight bar Ø20','','acier',['Counterweight bar, 20 mm']),('poids','Counterweight 5 kg','','noir',['Counterweight 5 kg']),('bague','Shaft collar Ø20','DIN 705 A20','acier_fonce',["Shaft collar DIN 705 A20"])]}.items():
    for k,lab,note,col,names in l: KIT[k]=(codes.commerce(kit),lab if re.match('.*([Ss]crew|[Nn]ut) M',lab) else f'{kit} {lab}',note,col,names,'kit_'+codes.KITS[kit][1])
_kc={}
def kcomp(d):
    """components of one kit STEP: name (without the numbers added by the export), path, matrix"""
    if d not in _kc:
        j=charge(d); _kc[d]=[dict(path=i['path'],defn=j['defs'][i['defn']],id=i['defn'],m=i['m'],col=i['col'] or j['defs'][i['defn']]['col']) for i in j['index']]
    return _kc[d]
def dans(c,n): return c['id']==n[1:] if n[0]=='#' else any(q==n or (q.startswith(n+' ') and q[len(n)+1:].isdigit()) for q in c['path'])

# ---- cables, made by cables.py from json/cables.json: (file, key) -> label
CAB='parts/cables/Cables v2.0','parts/cables/Cables with the kits','parts/bought/Spring','parts/cables/Cables v2.1'
_cb=json.load(open(ICI+'/json/cables.json')) if os.path.exists(ICI+'/json/cables.json') else {}
_c21=json.load(open(ICI+'/json/cables-v2.1.json',encoding='utf-8')) if os.path.exists(ICI+'/json/cables-v2.1.json') else []      # HEMY v2.1 and the leads of the Polar Base, made by sealed_body_cables.py
CABLE={('20:' if f==CAB[0] else '2k:' if f==CAB[1] else '')+c['cle']:(f,c['cle'],c['label'],c['note']) for f,L in _cb.items() for c in L}|{'21:'+c['key']:(CAB[3],'cable_'+c['key'],c['label'],c['note']) for c in _c21}
def cab(p,*k): return [(p+q,CABLE[p+q][2],[UN]) for q in k]
# ---- native parts of the kits: key -> (file, colour)
PK={k:(codes.fichier(c),coul) for k,c,coul in (('bride','PW-01','v21'),('passe','PW-02','v21c'),('couvercle','PW-03','v21c'),('boitier','PW-04','v21c'),('toit','PW-05','v21c'),('capot','PW-06','v21'),('berceau','PW-07','v21c'),('berceau11','PW-08','v21c'),('garde','PW-09','v21c'),('isolant','PW-12','v21c'),('cale_b','PW-11','v21c'),('cale_h','PW-10','v21c'),
 ('platine22','SD-01','v22'),('cheminee','SD-03','v22c'),('tiroir','SD-05','v22c'),('tiroir_c','SD-06','v22c'),('arret','SD-02','v22'),('essai','SD-04','v22c'),
 ('drap_ad','HM-01','v25'),('drap_dec','HM-02','v25'),('sup_ad','HM-03','v25c'),('sup_dec','HM-04','v25c'),('contre','HM-05','v25c'),('jauge','HM-06','v25c'))}
# ---- sub-assemblies. A part = (source key, label, [matrices]); the first one is the fixed base. Everything is in the axes of the mount: RA = Z, DEC along X at z = 70.
# RULE: a sub-assembly belongs to one product only: the mount v2.0, one kit or the Polar Base. Parts of a kit are never mixed with parts of the mount.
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
    def add(k,prod,lab,note,P,V=(),SUB=()): S[k]=dict(file=f'assemblies/{prod}/'+codes.simple(lab),label=lab,note=note,parts=P,vis=list(V),sub=list(SUB),prod=prod)
    # ---- mount v2.0
    s6=lambda t,L:('s06',f'S06 Socket head screw M3x30 - {t} (×{len(L)})',L)
    vixen=('vixen','C18 Vixen plate 80 mm',at(186))
    add('foot','mount','Foot','Fixed: goes on the tripod or on an alt/az base',[('A11','A11 Output flange',at(150)),('red_sortie','C06 RA reducer, output flange',red(AD,'sortie')),vixen,('pcb08','PCB08 Flange 12 V inlet',un('pcb08'))],
        [s6('output flange on RA reducer',at(*AD12)),('s08','S08 Button head screw M5x10 - Vixen plate (×4)',at(53,85,110,347))])
    add('frame','mount','Frame','Turns in RA and carries everything else',[('A01','A01 Main frame A',at(24)),('A02','A02 Main frame B',at(36)),('A03','A03 Lateral plate A',at(8)),('A04','A04 Lateral plate B',[mul(at(91)[0],M((0,0,-100)))]),('A05','A05 Top plate',at(88)),
        ('C10','C10 Corner cube M4 (×8)',at(35,51,94,104,119,120,123,131)),('cube_m3','C09 Corner cube M3 (×2)',at(93,136)),('poignee','C14 Handle 88 mm',un('poignee')),('chercheur','C21 Viewfinder support',at(1))],
        [('s18a','S20 Button head screw M4x8 - main frame A on cubes (×6)',at(12,74,76,80,83,92)),('s18','S18 Button head screw M4x10 - main frame B on cubes (×6)',at(18,49,103,105,125,148)),('s19','S19 Button head screw M4x6 - lateral plate A (×3)',at(25,43,146)),('s19','S19 Button head screw M4x6 - lateral plate B (×3)',at(32,42,90)),('s19','S19 Button head screw M4x6 - top plate (×2)',at(27,46)),
         ('s16','S16 Button head screw M3x5 - top plate (×2)',at(13,139)),('s17','S17 Button head screw M3x6 - lateral plates (×2)',at(58,132)),('s08','S08 Button head screw M5x10 - handle (×2)',at(28,187)),('s08','S08 Button head screw M5x10 - viewfinder support (×2)',at(52,459)),('s23','S23 Button head screw M5x8 - viewfinder support (×2)',at(19,48))])
    A06=('A06','A06 Bottom plate',at(55))
    add('bottom','mount','Bottom plate','Take it off to open the mount',[A06],[('s19','S19 Button head screw M4x6 - bottom plate (×2)',at(30,95)),('s16','S16 Button head screw M3x5 - bottom plate (×2)',at(77,133))])
    add('brake','mount','Brake','Holds the RA axis through the belt when the power is off',[('A07','A07 Brake support, frame side',at(251)),('A07','A07 Brake support, brake side',at(225)),('frein','C15 Brake SWB-003',un('frein')),('arbre','C08 Brake shaft Ø5x40',at(226)),('gt16','C01 GT2 pulley 16 teeth',at(214)),('r625','C05 Ball bearing 625ZZ (×2)',at(218,224))],
        [('c12','C12 Spacer M3x19 - brake (×3)',at(206,219,227)),('s05','S05 Socket head screw M3x10 - brake supports (×6)',at(209,210,212,213,223,228)),('s03','S03 Washer M5 - brake shaft (×2)',at(211,220)),('s04','S04 Socket head screw M2x10 - brake (×3)',at(205,207,216)),('s01','S01 Washer M2 - brake (×3)',at(215,217,222)),('s09','S09 Thin nut M2 - brake (×3)',at(204,208,221))])
    add('ra','mount','RA drive and brake','Bolted to main frame A: turns the body around the foot',[('red_corps','C06 RA reducer, body',red(AD,'corps')),('red_onde','C06 RA reducer, wave generator',red(AD,'onde')),('A12','A12 RA main pulley 70 teeth',at(202)),('A08','A08 RA motor support',at(193)),('p20','C02 RA motor pulley 20 teeth',at(203)),('courroie200','C04 RA belt GT2 200 mm',at(189))],
        [('s14','S14 Button head screw M3x30 - RA reducer (×7)',at(71,78,106,135,145,147,184)),('s15','S15 Button head screw M3x35 - RA reducer and brake (×3)',at(100,128,130)),('s02','S02 Washer M3 - RA reducer (×10)',at(23,38,44,68,72,82,87,114,117,143)),('s10','S10 Thin nut M3 - RA reducer (×10)',at(37,41,75,81,89,96,129,151,152,185)),('s13','S13 Button head screw M3x16 - RA motor support (×2)',at(195,200)),
         ('c11','C11 Spacer M3x21 - RA motor (×3)',at(188,190,198)),('s12','S12 Button head screw M3x12 - RA motor (×3)',at(191,192,197)),('s07','S07 Set screw M3x3 - RA pulley (×3)',at(194,196,199))],[('brake',UN)])
    add('ra_motor','mount','RA motor','17HM15-0904S',[('moteur','C07 RA motor 17HM15-0904S',at(201))])
    add('dec','mount','DEC drive','Bolted to main frame B: turns the saddle',[('red_corps','C06 DEC reducer, body',red(DEC,'corps')),('red_onde','C06 DEC reducer, wave generator',red(DEC,'onde')),('A12','A12 DEC main pulley 70 teeth',at(349)),('A08','A08 DEC motor support',fois(CORR,at(363))),('moteur','C07 DEC motor 17HM15-0904S',fois(CORR,at(353))),('p20','C02 DEC motor pulley 20 teeth',fois(CORR,at(356))),('courroie166','C03 DEC belt GT2 166 mm',[M((-18.5,0,70),(1,0,0),(0,24.1703,24.2427))])],
        [('s14','S14 Button head screw M3x30 - DEC reducer (×9)',at(5,17,56,65,67,69,73,109,144)),('s15','S15 Button head screw M3x35 - DEC reducer (×1)',at(79)),('s02','S02 Washer M3 - DEC reducer (×10)',at(0,21,33,34,57,62,113,115,126,346)),('s10','S10 Thin nut M3 - DEC reducer (×10)',at(7,11,26,40,47,54,107,108,134,137)),('s13','S13 Button head screw M3x16 - DEC motor support (×2)',at(357,361)),
         ('c11','C11 Spacer M3x21 - DEC motor (×3)',fois(CORR,at(355,362,364))),('s12','S12 Button head screw M3x12 - DEC motor (×3)',fois(CORR,at(350,358,360))),('s07','S07 Set screw M3x3 - DEC pulley (×3)',at(351,352,354))])
    add('elec','mount','Electronics and GPS','Under the top plate',[('pcb01','PCB01 Main board and its modules',un('pcb01')),('B03','B03 GPS antenna bracket',at(45)),('gps','C17 GPS antenna',at(86)),('B02','B02 GPS cover',at(39)),('sma','C16 Antenna cable SMA to U.FL',un('sma')),('wifi','C19 Wi-Fi antenna',at(127))],
        [('c13','C13 Spacer M3x8 - main board (×3)',at(22,29,149)),('s17','S17 Button head screw M3x6 - main board (×3)',at(102,138,460)),('s11','S11 Button head screw M3x10 - GPS cover (×2)',at(60,101)),('s10','S10 Thin nut M3 - GPS cover (×2)',at(111,112))])
    add('usb','mount','USB adapter','At the corner of the main board: connects the USB cable of the saddle to the Teensy',[('pcb09','PCB09 USB adapter',[M((-3.5,0,98.4))])],[('c23','C23 Spacer M3x11 - USB adapter',[M((-3.5,0,109.4))]),('s17','S17 Button head screw M3x6 - USB adapter',[M((-3.5,0,95.15),(0,0,-1))])])
    HOME='Drawn at the home position, without slack'
    add('cables','mount','Cables',HOME+'. The part that turns with the saddle is in the saddle',cab('20:','cab_motad','cab_motdec','cab_frein','cab_usb','cab_12v','cab_gps','cab_wifi','col_mot'))
    mol=lambda L:('molette','C20 Clamping knob M6 (×2)',L); mor=lambda L:('A10','A10 Saddle clamp (×2)',L); res=lambda L:('c22','C22 Spring Ø8 x 25 (×2)',L)
    add('saddle','mount','Saddle','Turns in DEC and holds the telescope',[('A09','A09 Saddle',at(179)),('red_sortie','C06 DEC reducer, output flange',red(DEC,'sortie')),mor(at(153,158)),mol(at(164,167)),('B01','B01 Saddle board cover',at(160)),('pcb07','PCB07 Saddle board',un('pcb07')),res([M((-73.5,26.4,z),(0,1,0),(1,0,0)) for z in(40,100)])]+cab('20:','cab_usb_p','cab_12v_p'),
        [s6('saddle on DEC reducer',at(*DEC11))])
    # ---- parts of the mount that stay when the kits are fitted, at their new place
    k1=lambda *n,**o:kp('power',*n,**o); k2=lambda *n:fois(PLAT,kp('saddle',*n)); STAY='Parts of the mount v2.0 that you keep. '
    add('foot_k','mount','Foot, parts that stay',STAY+'The flange of the reducer is turned by 18°',[('red_sortie','C06 RA reducer, output flange',fois(T18((0,0,0),(0,0,1)),red(AD,'sortie')))],[s6('base flange on RA reducer',fois(M((0,0,.2)),at(*AD12)))])
    add('vixen','mount','Vixen plate','Not needed on the Polar Base',[('vixen','C18 Vixen plate 80 mm',[mul(M((0,0,-3)),at(186)[0])])],[('m5x12','S25 Button head screw M5x12 - Vixen plate (×4)',k1('Screw M5x12, button head'))])
    add('cables_k','mount','Cables, parts that stay',HOME+'. New paths, because of the kits',cab('2k:','cab_motad','cab_motdec','cab_frein','cab_gps','cab_wifi','col_mot'))
    rel=mul(inv(at(153)[0]),at(164)[0]); MORS=[M((x,53,19.5),(0,-1,0),(1,0,0)) for x in(-36,36)]
    add('saddle_k','mount','Saddle, parts that stay',STAY+'The flange of the reducer is turned by 18°',[('red_sortie','C06 DEC reducer, output flange',fois(T18((0,0,70),(1,0,0)),red(DEC,'sortie'))),mor(fois(PLAT,MORS)),mol([mul(PLAT,mul(q,rel)) for q in MORS]),res([M((-75.5,26.4,z),(0,1,0),(1,0,0)) for z in(34,106)])],[s6('new saddle on DEC reducer',fois(PLAT,VIS22))])
    # ---- kits
    add('pw_flange','power','Power kit - base flange','Fixed, under the mount. Replaces the output flange A11',[('bride','PW-01 Base flange',k1('Base flange')),('passe','PW-02 Cable tube',k1('Cable tube, fixed')),
        ('xt60','PW XT60 inlet of the flange',k1('Inlet XT60E1-M')),('fiche','PW XT60 plug of the cable',k1('XT60 plug of the cable')),('couvercle','PW-03 Connector cover',k1('Connector cover')),('boitier','PW-04 Inlet fuse box',k1('Inlet fuse box')),('toit','PW-05 Inlet fuse box roof',k1('Inlet fuse box roof')),('capot','PW-06 Inlet fuse box cap',k1('Inlet fuse box cap')),('cf3','PW Inlet fuse board (F3)',k1('Inlet fuse board')),('f3','PW Fuse F3, 15 A',k1('Fuse F3, inlet'))]+cab('2k:','cab_bride'),
        [('m3x6f','Countersunk screw M3x6 - cable tube (×6)',k1('Screw M3x6, countersunk')),('m3x8f','Countersunk screw M3x8 - connector cover (×2)',k1('Screw M3x8, countersunk')),('m3x20','Button head screw M3x20 - inlet fuse box and its roof',k1('Screw M3x20, button head')),('m2x12','Socket head screw M2x12 - hinge of the cap',k1('Screw M2x12, socket head'))])
    fils=lambda *K:[(k,KIT[k][1],[UN]) for k in K]
    add('pw_fuses','power','Power kit - fuse board and wires','Inside the mount, behind the bottom plate',[('berceau','PW-07 Fuse board cradle 12 mm',k1('Fuse board cradle')),('cfus','PW Fuse board (F1, F2)',k1('Fuse board')),('f1','PW Fuse F1 (saddle)',k1('Fuse F1, saddle')),('f2','PW Fuse F2 (mount)',k1('Fuse F2, mount')),('garde','PW-09 Wire guard',k1('Wire guard')),('isolant','PW-12 Insulating sheet',k1('Insulating sheet')),('mr30','PW Connector INPUT, MR30',k1('INPUT pair, MR30')),('xt30','PW Connector SADDLE, XT30U',k1('SADDLE pair, XT30U'))]+cab('2k:','cab_in1')+fils('fils_bride','fils_in','fils_saddle','colliers'),
        [('m3x4','Button head screw M3x4 - fuse board (×2)',k1('Screw M3x4, button head')),('ec3','Square nut M3 - fuse board (×2)',k1('Thin square nut M3')),('m3x8b','Button head screw M3x8 - wire guard (×2)',k1('Screw M3x8, button head')),('eb3','Thin nut M3 - wire guard (×2)',k1('Thin nut M3'))])
    add('sd_saddle','saddle','Saddle kit - saddle','Turns in DEC. Replaces the saddle A09, its board and its cover',[('platine22','SD-01 Saddle',k2('Saddle')),('cheminee','SD-03 Cable tube',k2('Cable tube')),('tiroir','SD-05 Drawer',k2('Drawer')),('tiroir_c','SD-06 Drawer lid',k2('Drawer lid')),('c12v','SD 12 V board',k2('12 V board with its sockets')),('cusb','SD USB-C board',k2('USB-C board')),('arret','SD-02 Stop plate (×2)',k2('Stop plate'))]+cab('2k:','cab_usb_p','cab_12v_p'),
        [('m3x8f2','Countersunk screw M3x8 - cable tube (×3)',k2('Screw M3x8, countersunk')),('m3x25','Socket head screw M3x25 - drawer and its lid (×2)',k2('Screw M3x25, socket head')),('m2x8','Screw M2x8 - boards (×2)',k2('Screw M2x8')),('em2','Nut M2 - boards (×2)',k2('Nut M2')),('m5x16f','Countersunk screw M5x16 - stop plates (×4)',k2('Screw M5x16, countersunk'))])
    add('sd_cables','saddle','Saddle kit - cables in the body',HOME,cab('2k:','cab_usb','cab_12v')+fils('fils_platine')+cab('2k:','col_usb1','col_usb2'))
    add('qt','quiet','Quiet kit - RA motor and butyl sheet','Options. The rest of the Quiet kit is in the settings of the firmware',[('moteur23','QT RA motor 17HM15-1684S',[M((24.37766,-24.27117,63),(0,0,-1),(-.149276,-.988796,0))]),('butyle1','QT Butyl sheet, piece 1 (lateral plate B)',[M((-20,49,20),(0,-1,0),(1,0,0))]),('butyle3','QT Butyl sheet, piece 3 (lateral plate A)',[M((-2,-49,20),(0,1,0),(-1,0,0))])])
    add('hm_flag_ra','homing','Homing kit - RA flag','Fixed, on the cable tube of the Power kit',[('drap_ad','HM-01 RA flag',kp('homing','RA flag'))])
    add('hm_flag_dec','homing','Homing kit - DEC flag','Turns in DEC, on the cable tube of the Saddle kit',[('drap_dec','HM-02 DEC flag',kp('homing','DEC flag'))])
    for b,k,s,n,v,dx in(('RA','hm_ra','sup_ad','HM-03','m2x10a',(16.33,42.09,.6)),('DEC','hm_dec','sup_dec','HM-04','m2x10d',(11.32883,42.00167,.6))):
        q=lambda *n,b=b:kp('homing',*n,d=b+' homing'); add(k,'homing',f'Homing kit - {b} sensor','Clamped on a spacer of the '+('brake' if b=='RA' else 'DEC motor'),[(s,codes.label(n),q(b+' sensor bracket')),('contre',f'HM-05 Clamp bar, {b}',[mul(q('Clamp bar')[0],M(dx))]),('capt',f'HM Sensor board, {b}',q('Sensor board')),('tcpt',f'HM Optical sensor, {b}',q('Sensor TCPT1300X01')),('jst',f'HM JST connector, {b}',q('Connector JST SH'))],
            [(v,f'Screw M2x10 - {b} sensor bracket (×2)',q('Clamp bar')),('m2x5',f'Screw M2x5 - {b} sensor board (×2)',q('Sensor board'))])
    add('hm_cables','homing','Homing kit - cables',HOME,cab('2k:','cab_capad','cab_capdec'))
    se27(add)
    return S
def inv(a): return [[a[j][i] for j in range(3)]+[-sum(a[j][i]*a[j][3] for j in range(3))] for i in range(3)]
# ---- Polar Base. The made parts are in polar_base.py, the bought ones come from json/positions/polar-base.json (polar_base_export.py, polar_base_library.py), the electronics box from json/positions/electronics.json (polar_base_box.py). Each group has its own axes: pose27
_p27=lambda n:charge(n) if os.path.exists(ICI+f'/json/positions/{n}.json') else {}
LIB27=codes.commerce('PL'); L27=_p27('polar-base'); LIBE='parts/polar-base/PL Electronics'; E27=_p27('electronics')
# key -> (label, note, colour)
V27={k:('PL-'+l,n,c) for k,c,l,n in (
 ('lh03','visserie','H03 Socket head screw M6x30 - hold-down','9.7 mm in PL-B01'),('lh04','visserie','H04 Large washer M6, 18x1.2 - hold-down',''),('lh05','visserie','H05 Socket head screw M5x25 - mount on the tilt plate','Class 12.9. Two washers PL-H52 under each head: 7 mm in the flange of the mount'),('lh06','visserie','H06 Low head screw M6x12 - feet of the cheeks',''),
 ('lh07','visserie','H07 Cone point set screw M8x20','Yoke: 2. Altitude bar: 2'),('lh08','visserie','H08 Thin nut M8','On the cone point screws'),('lh08b','visserie','H08 Thin nut M8 - counter nut','On the azimuth screw. Turned by hand until it just presses its disc springs, then held by the clip PL-P22'),('lh10','visserie','H10 Nut M6 - under the altitude bar','One holds the bar. The others, locked against it, are the stop of the two longer rods'),('lh11','visserie','H11 Washer M6, 12x1.2',''),
 ('lh11b','visserie','H11 Two washers M6, 12x1.2 - rim screws','Under each PL-H35'),('lh12','acier_fonce','H12 Twelve disc springs 12.5x6.2x0.7 - hold-down','Six pairs in series; in a pair one lies in the other. Pressed by 5 flats of the screw: about 850 N'),('lh12b','acier_fonce','H12 Three disc springs 12.5x6.2x0.7 - altitude wheel','In series, pressed by 3 flats of the thin nut: about 500 N'),
 ('lh13','blanc','H13 PTFE disc 18, 0.14 mm - hold-down','Glass cloth with PTFE, cut with scissors, no glue. Its friction holds the azimuth against the wind'),
 ('lh14','visserie','H14 Threaded rod M6x100, named 91','For 46.4 to 60.5°'),('lh14b','visserie','H14 Threaded rod M6x120, named 111','For 30.5 to 47.8°'),('lh14c','visserie','H14 Threaded rod M6x113, named 104','For 36.1 to 52.5°: all of France'),
 ('lh15','acier','H15 Needle bearing AXK0619 with two washers',''),('lh16','visserie','H16 Self-locking nut M6','On top of the bar: tight, about 4 N·m. On the tip of the rod: low stop'),('lh18','visserie','H18 Hexagon screw M8x90 - azimuth','Threaded over its full length: 1.25 mm per turn'),('lh19','visserie','H19 Hexagon screw M6x30 - hold-down, north','No room there for a key'),
 ('lh21','visserie','H21 Thin nut M6 - second nut of the rod','Turns with the wheel, held by the crown PL-P04'),('lh23','acier','H23 Ball bearing 6705-2RS, inner ring','Held on the boss of the tripod plate'),('lh23b','acier','H23 Ball bearing 6705-2RS, outer ring','Turns with the azimuth plate'),('lh24','bronze','H24 Bush SF-1 8x10x8 - azimuth screw','Loose in the cheek, centred, 1 mm below each face'),
 ('lh25','acier_fonce','H25 Two disc springs 16x8.2x0.9 - azimuth screw',''),('lh25b','acier_fonce','H25 Two disc springs 16x8.2x0.9, nested - counter nut','One in the other, the same way, their small edge on the flat of the barrel nut. Pressed by hand, about 100 N: they take out most of the play of the thread'),('lh26','laiton','H26 Barrel nut M8, 12x40, sawn to 26.2','Turns in its bush when the azimuth moves. A flat, filed at home 5.5 mm from its axis, carries the springs of the counter nut'),('lh28','visserie','H28 Button head screw M4x16 - clamp','Three clamps: azimuth nut, two pivots'),
 ('lh30','acier','H30 Thrust ball bearing F8-16M',''),('lh31','visserie','H31 Self-locking nut M8 - azimuth screw',''),('lh35','visserie','H35 Socket head screw M6x25 - rim of the flange PW-01','Only with the base flange of the Power kit'),('lh36','acier','H36 Needle bearing AXK0821 with two washers',''),
 ('lh37','plaque','H37 Altitude wheel, GT2 pulley 80 teeth','Its bore is tapped M6 at home: it is the first nut of the rod. Shape simplified: measure yours, 17.3 mm high at most'),('lh41','plaque','H41 Azimuth wheel, GT2 pulley 60 teeth','Shape simplified'),
 ('lh42','visserie','H42 Washer M3, 7x0.5 - rings of the ball bearing',''),('lh43','bronze','H43 Bush SF-1 12x14x10 - azimuth nut',''),('lh44','acier_fonce','H44 Shoulder screw 10x12, M8 - altitude pivot','ISO 7379, class 12.9. Tight in the tilt plate, turns with it'),('lh45','acier','H45 Shim ring 10x16x1 - altitude pivot',''),
 ('lh46','bronze','H46 Bush SF-1 10x12x10 - altitude pivot',''),('lh47','visserie','H47 Button head screw M3x6 - rings of the ball bearing, latitude scale',''),('lh48','visserie','H48 Low head screw M4x10, Torx - altitude crown','In the threads of the hub of the wheel'),('lh49','visserie','H49 Set screw M3x5, flat point - counter nut','In the clip PL-P22: two stand on the tripod plate, the third blocks the nut PL-H08. In the flag PL-P25: one holds it on the head of the east PL-H44'),('lh50','visserie','H50 Washer M8, 16x1.5 - counter nut','Between its disc springs and the thin nut PL-H08'),('lh51','acier','H51 Needle bearing AXK7095, washer AS7095','70 x 95 x 1. One on PL-B01, one under PL-B02'),('lh51b','bronze','H51 Needle bearing AXK7095, cage with needles','70 x 95 x 4. Greased. It carries the azimuth plate'),('lh52','visserie','H52 Two small washers M5, 9x1 - mount on the tilt plate','Under each PL-H05'),
 ('lk01','moteur','K01 Motor NEMA 17 with its socket','StepperOnline 17HS15-1504S-X1. The lead is plugged in, 1 m, UL1007 AWG 24. Altitude: socket to the east. Azimuth: socket to the south'),('lk02','laiton','K02 GT2 pulley 16 teeth, bore 5',''),('lk03','courroie','K03 Belt GT2 186 mm - altitude','The azimuth has a longer one, PL-K33'),('lk33','courroie','K33 Belt GT2 174 mm - azimuth','The slots of PL-B07 also take a belt of 172 or 176 mm'),('lk07','visserie','K07 Button head screw M3x8 - azimuth motor',''),
 ('lk18','plaque','K18 Three small washers M5, 9 outside - motor plate','Between the cheek and PL-B07: 3 mm'),('lk19','visserie','K19 Button head screw M4x16 - motor plate, electronics box','Three in the west cheek, 9 mm. Two in the east one, 5 mm'),('lk21','acier','K21 L bracket for NEMA 17 - altitude motor','Shape simplified: measure yours'),
 ('lk22','visserie','K22 Button head screw M5x16 - altitude motor',''),('lk25','plaque','K25 Five small washers M5, 9 outside - altitude motor','Between the bracket and the yoke, 5 mm: they set the tension of the belt'),
 ('lk26','visserie','K26 Button head screw M3x6 - altitude motor',''),('lk27','visserie','K27 Two small washers M5, 9 outside - altitude motor',''),
 ('lk29','visserie','K29 Button head screw M3x8 - hood and azimuth crown','Two in the threads M3 of the motor plate PL-B07, one in the crown PL-P20'),('lk30','visserie','K30 Low head screw M4x10, Torx - hood','5 mm in the third thread M4 of the east cheek'),('lk32','visserie','K32 Thin nut M3 - azimuth crown','Under the screw K29 that holds the crown PL-P20'),('lk34','plaque','K34 Spacer 8x8 for M4 - electronics box','Between PL-P18 and the east cheek'))}
PK.update({'l'+k:(codes.fichier('PL-'+k.upper()),'v27' if k[0]=='b' else 'v27c') for k in 'b01 b02 b03 b04 b05 b06 b07 p04 p17 p18 p19 p20 p21 p22 p23 p24 p25'.split()})
def se27(add):
    if not L27: return
    D='polar-base'; W_=10+6    # top of the toothed part of the altitude wheel, from the axis of the yoke
    def q(g,*K): return [(k,V27[k][0]+(f' (×{len(L)})' if len(L)>1 else ''),L) for k in K for L in [L27[k][2][g]]]
    def n(c,*L): return ('l'+c.lower(),codes.label('PL-'+c)+(f' (×{len(L)})' if len(L)>1 else ''),list(L or [UN]))
    J=lambda x:M((x,9,47),(1,0,0),(0,1,0))
    add('q1',D,'Tripod plate','Fixed, screwed on the tripod',[n('B01')]+q('q1','lh51','lh51b','lh23','lh43'),q('q1','lh42','lh47','lh28','lh13','lh04','lh12','lh11','lh03','lh19'))
    add('q2',D,'Azimuth nut','Turns a little in the tongue of the tripod plate when the azimuth moves. With the counter nut and its springs, which take out most of the play of the thread, and its clip',q('q2','lh26')+[n('P22',M((0,0,20.3)))],q('q2','lh25b','lh50','lh08b','lh49'))
    add('q3',D,'Azimuth plate and cheeks','Turns in azimuth on the needle bearing PL-H51: ±6° in use, stops at ±6.5°',[n('B02',M((0,0,10.14))),n('B03',J(-45.5),J(35.5))]+q('q3','lh51','lh23b','lh46','lh45','lh24','lh36','lh30'),q('q3','lh42','lh47','lh06','lh28','lh07','lh08'))
    add('q4',D,'Azimuth wheel','The screw M8 moves by 1.25 mm per turn. It leans in the cheek by 0.5° at most',q('q4','lh18','lh41'),q('q4','lh25','lh31'))
    add('q5',D,'Tilt plate','Carries the mount. Tilts from 30.5 to 60.5° of latitude',[n('B04')]+q('q5','lh44'),q('q5','lh05','lh52','lh07','lh08'))
    add('q5r',D,'Rim screws of the flange PW-01','Only with the base flange of the Power kit',q('q5r','lh35','lh11b'))
    add('q6',D,'Yoke','Pivots between the two cheeks',[n('B05')]+q('q6','lh15'))
    add('q7',D,'Altitude wheel','Turns between its two needle bearings: 1 mm of rod per turn',q('q7','lh37')+[n('P04',M((0,0,W_)))]+q('q7','lh21'),q('q7','lh48','lh12b'))
    add('q8',D,'Altitude bar','Pivots between the ears of the tilt plate. The rod is screwed in it and does not turn. Two screws hold the latitude scale on it',[n('B06'),n('P21')],q('q8','lh10','lh11','lh16','lh47'))
    add('q8a',D,'Rod 91 (46.4 to 60.5 deg)','Threaded rod of 100 mm. Shown by itself above 52.5°',q('q8a','lh14'),q('q8a','lh16'))
    add('q8b',D,'Rod 111 with its stop (30.5 to 47.8 deg)','Threaded rod of 120 mm. Shown by itself below 36.1°',q('q8b','lh14b'),q('q8b','lh10','lh11','lh16'))
    add('q8c',D,'Rod 104 with its stop (36.1 to 52.5 deg)','Threaded rod of 113 mm, for all of France. Shown by itself from 36.1 to 52.5°',q('q8c','lh14c'),q('q8c','lh10','lh11','lh16'))
    add('qm1',D,'Altitude motor','Leans with the yoke. On two stacks of five washers, 18.6 mm east of the rod',q('qm1','lk01','lk21','lk02','lk03','lk25'),q('qm1','lk22','lk27','lk26'))
    add('qm2',D,'Azimuth motor and its plate','Turns with the azimuth plate. Beside the altitude motor, its shaft to the west',[n('B07',J(-52.5))]+q('qm2','lk01','lk02','lk33','lk18'),q('qm2','lk19','lk07'))
    add('qm6',D,'Azimuth crown','On the head of the azimuth screw, turns with it. For a finger, through the notch in the west side of the hood',[n('P20',M((-26.1015,0,0),(-1,0,0),(0,0,1)))],q('qm6','lk29','lk32'))
    add('qm5',D,'Motor hood','Turns with the azimuth plate and does not lean: the altitude motor moves inside it. Slides on from the south, three screws. Two notches leave the crowns of both wheels to a finger. Hide it to see the motors',[n('P19',M((0,-18,0)))],q('qm5','lk29','lk30'))
    if not E27: return
    e=lambda g,small:[(k,l+(f' (×{len(L[g])})' if len(L[g])>1 else ''),L[g]) for k,(l,_,L,t) in E27.items() if t==small and g in L]
    add('qm0',D,'Azimuth flag and scale','Fixed, on the square corner of the tripod plate. The sensor above it sees its edge at 0°. Read the scale at the tooth of the bracket: one mark = 1°',e('qm0',0),e('qm0',1))
    add('qm3',D,'Electronics box and home sensors','Turn with the azimuth plate. The box stands on the east cheek with the board ERB V2.0: its cover comes off to the east, one screw. Sensor of the azimuth on PL-B02, sensor of the altitude on top of the box',e('qm3',0)+q('qm3','lk34'),e('qm3',1)+q('qm3','lk19'))
    add('qm7',D,'Altitude flag','On the head of the east pivot screw, turns with the tilt plate. The sensor sees its edge at 47°: turn it on the head to set this, then tighten its set screw',e('qm7',0),e('qm7',1)+q('qm7','lh49'))
    add('qm4',D,'Leads of the two motors','Drawn for 48° of latitude, hidden elsewhere: the one of the altitude bends a little when the base tilts',cab('21:','base_az','base_alt'))
def pose27(lat=48,az=0):
    """matrix of every group of the base, and of the mount (RA = Z) screwed on the tilt plate. mm, degrees. The same as params.py of the base; + azimuth = toward the east"""
    l,a=math.radians(lat),math.radians(az); Z=autour((0,0,0),(0,0,1),-az); T=mul(Z,mul(M((0,9,47)),mul(autour((0,0,0),(1,0,0),lat-90),autour((0,0,0),(0,0,1),180))))
    y,z=9-83*math.sin(l),47+83*math.cos(l); L=math.hypot(y+73,z-38); S=mul(Z,mul(M((0,-73,38)),autour((0,0,0),(1,0,0),-math.degrees(math.atan2(y+73,z-38)))))
    hx,hy=-40.5*math.cos(a)-61.35*math.sin(a),40.5*math.sin(a)-61.35*math.cos(a); g=math.degrees(math.atan2(-61.65-hy,2.5-hx)); N=lambda o:mul(M(o),autour((0,0,0),(0,0,1),g)); R=mul(S,M((0,0,L)))
    return dict(q1=UN,q2=N((2.5,-61.65,0)),q3=Z,q4=N((hx,hy,20.3)),q5=T,q5r=T,q6=S,q7=S,q8=R,q8a=R,q8b=R,q8c=R,qm0=UN,qm1=S,qm2=Z,qm3=Z,qm4=Z,qm5=Z,qm7=T,qm6=N((hx,hy,20.3)),mount=mul(T,mul(M((0,29,39.5)),autour((0,0,0),(0,0,1),-90))))
# the same poses as formulas of FreeCAD, for the table "Settings": (name, type, formula, note)
CALCUL27=[('lat','Angle','min(max(Latitude; 30.5deg); 60.5deg)','Latitude, kept between the stops'),('az','Angle','min(max(Azimuth; -6.5deg); 6.5deg)','Azimuth, kept between the stops'),
 ('rod','Float','lat < 36.09deg ? 111 : (lat <= 52.51deg ? 104 : 91)','Threaded rod for this latitude: 104 for 36.1 to 52.5°, 111 below, 91 above. The right one is shown'),
 ('bar_y','Length','9mm - 83mm * sin(lat)','Altitude bar, distance from the azimuth axis'),('bar_z','Length','47mm + 83mm * cos(lat)','Altitude bar, height'),
 ('rod_length','Length','sqrt((bar_y + 73mm)^2 + (bar_z - 38mm)^2)','From the axis of the yoke to the axis of the bar'),('rod_lean','Angle','atan2(bar_y + 73mm; bar_z - 38mm)','Lean of the rod toward the pole'),
 ('hole_x','Length','-40.5mm * cos(az) - 61.35mm * sin(az)','Hole of the azimuth screw in the west cheek'),('hole_y','Length','40.5mm * sin(az) - 61.35mm * cos(az)','The same, toward the pole'),
 ('screw_length','Length','sqrt((hole_x - 2.5mm)^2 + (hole_y + 61.65mm)^2)','From this hole to the axis of the azimuth nut'),('screw_angle','Angle','atan2(-61.65mm - hole_y; 2.5mm - hole_x)','Direction of the azimuth screw'),
 ('altitude_turns','Float',f'({math.hypot(82-83*math.sin(math.radians(48)),9+83*math.cos(math.radians(48))):.12f}mm - rod_length) / 1mm','Turns of the altitude wheel from 48° (1 mm per turn)'),('azimuth_turns','Float',f'({math.hypot(43,.3):.12f}mm - screw_length) / 1.25mm','Turns of the azimuth wheel from 0° (1.25 mm per turn)')]
def _pl(v,a,g): return f'create(<<placement>>; create(<<vector>>; {v[0]}; {v[1]}; {v[2]}); create(<<rotation>>; create(<<vector>>; {a[0]}; {a[1]}; {a[2]}); {g}))'
_X,_Z=(1,0,0),(0,0,1); _az=_pl((0,0,0),_Z,'-1 * Settings.az'); _s=_az+' * '+_pl((0,-73,38),_X,'-1 * Settings.rod_lean'); _r=_s+' * '+_pl((0,0,'Settings.rod_length / 1mm'),_Z,'0deg')
EXPR27={'q1':_pl((0,0,0),_Z,'0deg'),'q2':_pl(('2.5','-61.65',0),_Z,'Settings.screw_angle'),'q3':_az,'q4':_pl(('Settings.hole_x / 1mm','Settings.hole_y / 1mm','20.3'),_Z,'Settings.screw_angle')+' * '+_pl((0,0,0),_X,'Settings.azimuth_turns * 360deg'),
 'q5':_az+' * '+_pl((0,9,47),_X,'Settings.lat - 90deg')+' * '+_pl((0,0,0),_Z,'180deg'),'q6':_s,'q7':_s+' * '+_pl((0,0,0),_Z,'Settings.altitude_turns * 360deg'),'q8':_r,'q8a':_r,'q8b':_r,'q8c':_r,'qm1':_s,'qm2':_az,'qm3':_az,'qm4':_az,'qm5':_az}
EXPR27['q5r']=EXPR27['qm7']=EXPR27['q5']; EXPR27['qm6']=EXPR27['q4']; EXPR27['qm0']=EXPR27['q1']
LEAD27='Settings.Motors ? (Settings.lat <= 48.5deg ? (Settings.lat >= 47.5deg ? (Settings.az <= 0.5deg ? (Settings.az >= -0.5deg ? 1 : 0) : 0) : 0) : 0) : 0'      # the cables that bend are drawn for latitude 48 and azimuth 0 only
VU27={'q8a':'Settings.rod == 91 ? 1 : 0','q8b':'Settings.rod == 111 ? 1 : 0','q8c':'Settings.rod == 104 ? 1 : 0','qm6':'Settings.Motors ? 1 : 0','qm0':'Settings.Motors ? 1 : 0','qm1':'Settings.Motors ? 1 : 0','qm2':'Settings.Motors ? 1 : 0','qm3':'Settings.Motors ? 1 : 0','qm7':'Settings.Motors ? 1 : 0','qm4':LEAD27,'qm5':'Settings.Motors ? 1 : 0'}      # shown only when they are used
def place27(P): a=P.Rotation.Axis; return _pl([round(x,9) for x in P.Base],[round(x,12) for x in a],f'{math.degrees(P.Rotation.Angle):.10f}deg')
CALCUL27_AXES=[('ra','Angle','min(max(RA; -105deg); 90deg)','RA, within the limits of the firmware'),('dec','Angle','min(max(DEC; -180deg); 180deg)','DEC')]
EXPR27_RA=' * '+_pl((0,0,0),_Z,'Settings.ra'); EXPR27_DEC=' * '+_pl((0,0,70),_X,'Settings.dec')+' * '+_pl((0,0,-70),_X,'0deg')
# ---- complete files. The tree is read from the ground up. One line of the tree = one product (mount v2.0, one kit or the Polar Base) and one moving body:
# (name, sub-assemblies, note, how it moves): 'ground' = fixed, 'RA' = turns with the body, 'DEC' = turns with the saddle, 'base' = placed by the table Settings.
# A line with several sub-assemblies is an App::Part ("Block"), not a simple folder: with a folder, FreeCAD 26.3 counts its parts twice in a STEP export
_body=lambda *k:('Mount v2.0 - body (turns in RA)',k,'The box: frame, drives, brake, electronics','RA')
V20=[('Mount v2.0 - foot (fixed)',('foot',),'','ground'),_body('frame','bottom','ra','ra_motor','dec','elec','usb','cables'),('Mount v2.0 - saddle (turns in DEC)',('saddle',),'','DEC')]
K20=lambda *foot:[('Mount v2.0 - foot, parts that stay (fixed)',foot,'The Power kit replaces the flange A11','ground'),_body('frame','bottom','ra','dec','elec','usb','cables_k'),('Mount v2.0 - saddle, parts that stay (turns in DEC)',('saddle_k',),'','DEC')]
KITS4=[('Power kit - base flange (fixed)',('pw_flange',),'','ground'),('Power kit - fuse board and wires (turns in RA)',('pw_fuses',),'','RA'),('Saddle kit - saddle (turns in DEC)',('sd_saddle',),'','DEC'),('Saddle kit - cables in the body (turn in RA)',('sd_cables',),'','RA'),('Quiet kit - RA motor and butyl sheet (turn in RA)',('qt',),'','RA'),
 ('Homing kit - RA flag (fixed)',('hm_flag_ra',),'','ground'),('Homing kit - two sensors (turn in RA)',('hm_ra','hm_dec','hm_cables'),'Optical sensors that see the flags at the home position','RA'),('Homing kit - DEC flag (turns in DEC)',('hm_flag_dec',),'','DEC')]
PB27=lambda *rim:[('Polar Base',('q1','q2','q3','q4','q6','q7','q8','q8a','q8b','q8c','q5')+rim,'Between the tripod and the mount. Latitude 30.5 to 60.5°, azimuth ±6°','base'),('Polar Base - motors and electronics',('qm1','qm2','qm6','qm3','qm0','qm7','qm4'),'Shown when "Motors" is true in Settings','base'),('Polar Base - motor hood',('qm5',),'Shown when "Motors" is true in Settings. Hide it to see the motors, the belts and the pulleys','base')]
HAUT={'v20':('HEMY v2.0 mount',V20),'kits':('HEMY v2.0 mount with the kits - NOT BUILT',K20('foot_k','vixen')+KITS4)}
if L27: HAUT['base']=('HEMY Polar Base - NOT BUILT',PB27())      # sealed_body_assembly.py adds the two files of HEMY v2.1: 'v21', and 'all' = on the Polar Base
def cles(h): return [(k,q[3]) for q in HAUT[h][1] for k in q[1]]                       # (sub-assembly, how it moves)
def tete(asm):
    """first level of the tree of a complete file: (object, line of HAUT)"""
    return [o for o in asm.Group if o.TypeId=='Assembly::AssemblyLink' or o.Name.startswith('Block')]
def liens(asm):
    """(path, link) of every sub-assembly of a complete file, inside the blocks of the tree or not"""
    for o in asm.Group:
        if o.TypeId=='Assembly::AssemblyLink': yield o.Name+'.',o
        elif o.Name.startswith('Block'): yield from((o.Name+'.'+q.Name+'.',q) for q in o.Group if q.TypeId=='Assembly::AssemblyLink')
def ligne(h,k): return next(q for q in HAUT[h][1] if k in q[1])
BASE27=[k for q in PB27('q5r') for k in q[1]]        # groups of the Polar Base
def fichier(k):
    """key -> (file, object name in it or None for the body)"""
    if k=='gt16': return MECA,'p16'      # the 16-tooth pulley of the brake
    if k in P20: return P20[k][0],None
    if k in PK: return PK[k][0],None
    if k in BIB: return BIB[k][0],k
    if k in KIT: return KIT[k][0],k
    if k in CABLE: return CABLE[k][:2]
    if k in V27: return LIB27,k
    if k in E27: return LIBE,k
    return {'courroie166':MECA,'molette':MECA,'molette32':MECA,'c23':VIS,'pcb09':ELEC}.get(k,codes.commerce('QT')),k
_tree='The tree goes from the ground up to the telescope. One line = one product (the mount v2.0, one kit or the Polar Base) and what it turns with. A click on the eye of a line hides everything in it.'
_names='Names: the number of the part, then its name, as on the order pages. A = machined, B = 3D printed, C = bought, S = screws, PCB = boards, all for the mount v2.0. PW, SD, QT and HM = Power, Saddle, Quiet and Homing kits. PL = Polar Base.'
_mouse=['To turn the axes: double-click the assembly in the tree, then drag the saddle (DEC) or a main frame (RA) with the mouse.','To go back to the home position: close without saving.','Drawn at the home position. RA limits of the firmware: -105° to +90°. The direction is still to be checked on the mount.','','The DEC motor is turned by 3.97° compared with the Onshape drawing, so that the 166 mm belt has the right length.','','The cables are drawn at the home position, without slack. They are cut in the middle of the DEC shaft: one part turns with the saddle, the other stays in the body.','To move a cable: open its file in parts/cables/, then double-click its "Path".','','The order pages are right, and three things are still drawn as in the first Onshape drawing: 11 screws M3x30 in the saddle (fit 9), screws M4x8 on main frame A (fit M4x10 with a 0.8 mm washer), screws M5x10 under the Vixen plate (fit M5x12).']
LISEZ={'v20':['HEMY v2.0 mount','','The mount alone, without any kit. It has been built.','',_tree,'',_names,'','Colours: main frames grey-blue, corner cubes gold, plates light grey, moving parts dark grey, 3D prints sand, brass, screws almost black, boards green, motors and belts black.','']+_mouse}
_kits=['The kits are designed and calculated, but they have NOT been built or tested.','','The parts of the mount v2.0 that stay are in the three lines "Mount v2.0", in their own colours. Each kit has its own lines and its own colour (dark = metal, light = 3D printed):','  red = Power kit','  blue = Saddle kit','  green = Quiet kit','  purple = Homing kit','','Wires: red = +, black = -.','']
LISEZ['kits']=[HAUT['kits'][0],'']+_kits+[_tree,'',_names,'']+_mouse
_b=['The Polar Base goes between the tripod and the mount. Dark turquoise = machined, light turquoise = 3D printed.','Designed and calculated, NOT built or tested. The tripod is not drawn.','',
 'To change the latitude or the azimuth: click "Settings" in the tree, then type the angle in the Data tab. Everything moves to its place, the two wheels turn by the right number of turns, and the right threaded rod is shown: 111 up to 36°, 104 from 36.1 to 52.5°, 91 from 52.6°.','To see the base without its motors: in "Settings", set "Motors" to false. The electronics box and the home sensors go with them. PL-B01 lies on the tripod, with or without the motors.','Range: 30.5 to 60.5°, and ±6° in use. The table stops at ±6.5°, where the metal touches. The motors may stay on over the whole range. The mouse moves nothing in this file: FreeCAD cannot drag a mechanism in a closed loop.',
 'With the motors, the electronics stand on the east cheek and turn with the base: box PL-P18, cover PL-P17, board FYSETC ERB V2.0. The two home sensors PL-E12 and their flags PL-P23 and PL-P25 are an option. The leads of the motors are drawn for 48° and azimuth 0: they are hidden elsewhere. Socket of the altitude motor to the EAST, socket of the azimuth motor to the SOUTH.','To go back to 48°: close without saving.','']
if L27: LISEZ['base']=[HAUT['base'][0],'']+_b+['Numbers: PL-B = machined parts, PL-P = 3D printed parts, PL-H = bought parts, PL-K = bought parts of the motors, PL-E = bought parts of the electronics.']
