"""Description of the whole mount: colours, bought components, sub-assemblies, kits. No FreeCAD here, only data.
Positions of v2.0 come from ASM_HEMY2.step (index.json made by step_index.py), positions of the kits from their published STEP files."""
import json, math, os, re
import codes
ICI=os.path.dirname(os.path.abspath(__file__)); RACINE=os.path.dirname(ICI)+'/'; DATA=os.environ.get('HEMY_STEP','/tmp/hemy-step')+'/'  # shapes cut by step_decoupe.py; only commerce.py and controle.py need them
# ---- colours: v2.0 = colour of the material, kits = one strong colour each
C=dict(cube=(.80,.722,.349),chassis=(.56,.61,.68),plaque=(.80,.83,.87),mobile=(.42,.50,.62),imprime=(.93,.84,.68),acier=(.62,.64,.67),acier_fonce=(.42,.44,.47),moteur=(.17,.18,.20),courroie=(.07,.07,.08),laiton=(.85,.68,.25),visserie=(.30,.31,.33),carte=(.10,.42,.24),noir=(.13,.13,.14),
       v21=(.78,.13,.17),v21c=(.95,.50,.46),v22=(.13,.34,.72),v22c=(.47,.68,.95),v23=(.15,.60,.33),v23c=(.47,.80,.55),v25=(.46,.22,.66),v25c=(.74,.58,.88),v26=(.95,.68,.08),v26c=(.98,.84,.45),v24=(.03,.42,.46),v24c=(.42,.80,.80),bronze=(.80,.62,.36),connecteur=(.93,.76,.20),
       bleu=(.10,.32,.85),rouge=(.85,.08,.10),vert=(.10,.60,.22),jaune=(.98,.83,.05),blanc=(.95,.95,.93),gris=(.55,.56,.58),beige=(.80,.66,.45))  # last line: wires
LEGENDE=[('Parts of v2.0',None),('Main frames A and B','chassis'),('Corner cubes','cube'),('Plates','plaque'),('Machined parts that move','mobile'),('3D prints','imprime'),('Reducers, bearings','acier'),('Motors','moteur'),('Brass spacers','laiton'),('Screws, nuts, washers','visserie'),('Electronic boards','carte'),
         ('Kits (dark = metal, light = 3D printed)',None),('Power kit','v21'),('Saddle kit','v22'),('Quiet kit','v23'),('Polar Base','v24'),('Homing kit','v25'),('Counterweight kit','v26')]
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
 'molette':(MECA,'C20 Knob M6 x 40','','noir',lambda c:c['name']=='06181-53206x40'), 'chercheur':(MECA,'C21 Viewfinder support','Optional','noir',_is('Polar viewfinder')),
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
  ('m3x6f','Countersunk screw M3x6','','visserie',['Screw M3x6, countersunk']),('m25x8f','Countersunk screw M2.5x8','','visserie',['Screw M2.5x8, countersunk']),('m3x20','Button head screw M3x20','','visserie',['Screw M3x20, button head']),('m3x8f','Countersunk screw M3x8','','visserie',['Screw M3x8, countersunk']),('m2x12','Socket head screw M2x12','','visserie',['Screw M2x12, socket head']),
  ('m5x12','Button head screw M5x12','','visserie',['Screw M5x12, button head']),('m3x4','Button head screw M3x4','','visserie',['Screw M3x4, button head']),('m3x8b','Button head screw M3x8','','visserie',['Screw M3x8, button head']),('ec3','Square nut M3','Thin model','visserie',['Thin square nut M3']),('eb3','Thin nut M3','','visserie',['Thin nut M3']),
  ('fils_bride','Wires, flange to INPUT','Drawn in the home position',('rouge','noir'),['Flange wires, from the RA tube to INPUT']),('fils_platine','Wires, saddle to SADDLE','Drawn in the home position',('rouge','noir'),['Saddle wires, from the DEC tube to SADDLE']),('fils_in','Wires, INPUT to fuse board','Drawn in the home position',('rouge','noir'),['IN wires of the fuse board']),
  ('fils_saddle','Wires, fuse board to SADDLE','Drawn in the home position',('rouge','noir'),['SADDLE wires of the fuse board']),('fils_frein','RA brake wires','Existing yellow wires','v26c',['Yellow wires of the RA brake']),
  ('colliers','Cable ties A, B, C and D','Hold the wires','noir',['Cable tie A, slot 2','Cable tie B, slot 3','Cable tie C, slot 4','Cable tie D, spacer of the RA motor'])],
 'SD':[('c12v','12 V board','With its connectors','carte',['12 V board with its sockets']),('cusb','USB-C board','','carte',['USB-C board']),('filet','Threaded insert M6 x 12','In the saddle, for the knobs','laiton',['Threaded insert M6']),
  ('m25x5f','Countersunk screw M2.5x5','','visserie',['Screw M2.5x5, countersunk']),('m3x8f2','Countersunk screw M3x8','','visserie',['Screw M3x8, countersunk']),('m2x8','Screw M2x8','','visserie',['Screw M2x8']),('em2','Nut M2','','visserie',['Nut M2']),('m5x12b','Button head screw M5x12','','visserie',['Screw M5x12, button head'])],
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
CAB='parts/cables/Cables v2.0','parts/cables/Cables with the kits','parts/bought/Spring'
_cb=json.load(open(ICI+'/json/cables.json')) if os.path.exists(ICI+'/json/cables.json') else {}
CABLE={('20:' if f==CAB[0] else '2k:' if f==CAB[1] else '')+c['cle']:(f,c['cle'],c['label'],c['note']) for f,L in _cb.items() for c in L}
def cab(p,*k): return [(p+q,CABLE[p+q][2],[UN]) for q in k]
# ---- native parts of the kits: key -> (file, colour)
PK={k:(codes.fichier(c),coul) for k,c,coul in (('bride','PW-01','v21'),('passe','PW-02','v21c'),('couvercle','PW-03','v21c'),('boitier','PW-04','v21c'),('toit','PW-05','v21c'),('capot','PW-06','v21'),('berceau','PW-07','v21c'),('berceau11','PW-08','v21c'),('garde','PW-09','v21c'),('isolant','PW-12','v21c'),('cale_b','PW-11','v21c'),('cale_h','PW-10','v21c'),
 ('platine22','SD-01','v22'),('cheminee','SD-03','v22c'),('tiroir','SD-05','v22c'),('arret','SD-02','v22'),('essai','SD-04','v22c'),
 ('drap_ad','HM-01','v25'),('drap_dec','HM-02','v25'),('sup_ad','HM-03','v25c'),('sup_dec','HM-04','v25c'),('contre','HM-05','v25c'),('jauge','HM-06','v25c'),('contrepoids','CW-01','v26'))}
# ---- sub-assemblies. A part = (source key, label, [matrices]); the first one is the fixed base. Everything is in the axes of the mount: RA = Z, DEC along X at z = 70.
# RULE: a sub-assembly belongs to one product only: the mount v2.0, one kit, or the Polar Base. Parts of a kit are never mixed with parts of the mount.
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
    add('bottom_k','mount','Bottom plate, without its screws','The four screws come with the Counterweight kit: they are longer',[A06])
    add('cables_k','mount','Cables, parts that stay',HOME+'. New paths, because of the kits',cab('2k:','cab_motad','cab_motdec','cab_frein','cab_gps','cab_wifi','col_mot'))
    rel=mul(inv(at(153)[0]),at(164)[0]); MORS=[M((x,53,19.5),(0,-1,0),(1,0,0)) for x in(-36,36)]
    add('saddle_k','mount','Saddle, parts that stay',STAY+'The flange of the reducer is turned by 18°',[('red_sortie','C06 DEC reducer, output flange',fois(T18((0,0,70),(1,0,0)),red(DEC,'sortie'))),mor(fois(PLAT,MORS)),mol([mul(PLAT,mul(q,rel)) for q in MORS]),res([M((-75.5,26.4,z),(0,1,0),(1,0,0)) for z in(34,106)])],[s6('new saddle on DEC reducer',fois(PLAT,VIS22))])
    # ---- kits
    add('pw_flange','power','Power kit - base flange','Fixed, under the mount. Replaces the output flange A11',[('bride','PW-01 Base flange',k1('Base flange')),('passe','PW-02 Cable tube',k1('Cable tube, fixed')),
        ('xt60','PW XT60 inlet of the flange',k1('Inlet XT60E1-M')),('fiche','PW XT60 plug of the cable',k1('XT60 plug of the cable')),('couvercle','PW-03 Connector cover',k1('Connector cover')),('boitier','PW-04 Inlet fuse box',k1('Inlet fuse box')),('toit','PW-05 Inlet fuse box roof',k1('Inlet fuse box roof')),('capot','PW-06 Inlet fuse box cap',k1('Inlet fuse box cap')),('cf3','PW Inlet fuse board (F3)',k1('Inlet fuse board')),('f3','PW Fuse F3, 15 A',k1('Fuse F3, inlet'))]+cab('2k:','cab_bride'),
        [('m3x6f','Countersunk screw M3x6 - cable tube (×6)',k1('Screw M3x6, countersunk')[:6]),('m3x6f','Countersunk screw M3x6 - connector cover (×2)',k1('Screw M3x6, countersunk')[6:]),('m25x8f','Countersunk screw M2.5x8 - XT60 inlet (×2)',k1('Screw M2.5x8, countersunk')),('m3x20','Button head screw M3x20 - inlet fuse box',k1('Screw M3x20, button head')),('m3x8f','Countersunk screw M3x8 - inlet fuse box',k1('Screw M3x8, countersunk')),('m2x12','Socket head screw M2x12 - hinge of the cap',k1('Screw M2x12, socket head'))])
    fils=lambda *K:[(k,KIT[k][1],[UN]) for k in K]
    add('pw_fuses','power','Power kit - fuse board and wires','Inside the mount, behind the bottom plate',[('berceau','PW-07 Fuse board cradle 12 mm',k1('Fuse board cradle')),('cfus','PW Fuse board (F1, F2)',k1('Fuse board')),('f1','PW Fuse F1 (saddle)',k1('Fuse F1, saddle')),('f2','PW Fuse F2 (mount)',k1('Fuse F2, mount')),('garde','PW-09 Wire guard',k1('Wire guard')),('isolant','PW-12 Insulating sheet',k1('Insulating sheet')),('mr30','PW Connector INPUT, MR30',k1('INPUT pair, MR30')),('xt30','PW Connector SADDLE, XT30U',k1('SADDLE pair, XT30U'))]+cab('2k:','cab_in1')+fils('fils_bride','fils_in','fils_saddle','colliers'),
        [('m3x4','Button head screw M3x4 - fuse board (×2)',k1('Screw M3x4, button head')),('ec3','Square nut M3 - fuse board (×2)',k1('Thin square nut M3')),('m3x8b','Button head screw M3x8 - wire guard (×2)',k1('Screw M3x8, button head')),('eb3','Thin nut M3 - wire guard (×2)',k1('Thin nut M3'))])
    add('sd_saddle','saddle','Saddle kit - saddle','Turns in DEC. Replaces the saddle A09, its board and its cover',[('platine22','SD-01 Saddle',k2('Saddle')),('cheminee','SD-03 Cable tube',k2('Cable tube')),('tiroir','SD-05 Drawer',k2('Drawer')),('c12v','SD 12 V board',k2('12 V board with its sockets')),('cusb','SD USB-C board',k2('USB-C board')),('arret','SD-02 Stop plate (×2)',k2('Stop plate'))]+cab('2k:','cab_usb_p','cab_12v_p'),
        [('filet','Threaded insert M6 - knobs (×2)',k2('Threaded insert M6')),('m25x5f','Countersunk screw M2.5x5 - cable tube (×4)',k2('Screw M2.5x5, countersunk')),('m3x8f2','Countersunk screw M3x8 - drawer (×2)',k2('Screw M3x8, countersunk')),('m2x8','Screw M2x8 - boards (×2)',k2('Screw M2x8')),('em2','Nut M2 - boards (×2)',k2('Nut M2')),('m5x12b','Button head screw M5x12 - stop plates (×4)',k2('Screw M5x12, button head'))])
    add('sd_cables','saddle','Saddle kit - cables in the body',HOME,cab('2k:','cab_usb','cab_12v')+fils('fils_platine')+cab('2k:','col_usb1','col_usb2'))
    add('qt','quiet','Quiet kit - RA motor and butyl sheet','Options. The rest of the Quiet kit is in the settings of the firmware',[('moteur23','QT RA motor 17HM15-1684S',[M((24.37766,-24.27117,63),(0,0,-1),(-.149276,-.988796,0))]),('butyle1','QT Butyl sheet, piece 1 (lateral plate B)',[M((-20,49,20),(0,-1,0),(1,0,0))]),('butyle3','QT Butyl sheet, piece 3 (lateral plate A)',[M((-2,-49,20),(0,1,0),(-1,0,0))])])
    add('hm_flag_ra','homing','Homing kit - RA flag','Fixed, on the cable tube of the Power kit',[('drap_ad','HM-01 RA flag',kp('homing','RA flag'))])
    add('hm_flag_dec','homing','Homing kit - DEC flag','Turns in DEC, on the cable tube of the Saddle kit',[('drap_dec','HM-02 DEC flag',kp('homing','DEC flag'))])
    for b,k,s,n,v,dx in(('RA','hm_ra','sup_ad','HM-03','m2x10a',(16.33,42.09,.6)),('DEC','hm_dec','sup_dec','HM-04','m2x10d',(11.32883,42.00167,.6))):
        q=lambda *n,b=b:kp('homing',*n,d=b+' homing'); add(k,'homing',f'Homing kit - {b} sensor','Clamped on a spacer of the '+('brake' if b=='RA' else 'DEC motor'),[(s,codes.label(n),q(b+' sensor bracket')),('contre',f'HM-05 Clamp bar, {b}',[mul(q('Clamp bar')[0],M(dx))]),('capt',f'HM Sensor board, {b}',q('Sensor board')),('tcpt',f'HM Optical sensor, {b}',q('Sensor TCPT1300X01')),('jst',f'HM JST connector, {b}',q('Connector JST SH'))],
            [(v,f'Screw M2x10 - {b} sensor bracket (×2)',q('Clamp bar')),('m2x5',f'Screw M2x5 - {b} sensor board (×2)',q('Sensor board'))])
    add('hm_cables','homing','Homing kit - cables',HOME,cab('2k:','cab_capad','cab_capdec'))
    kc=lambda *n:kp('counterweight',*n)
    add('cw','counterweight','Counterweight kit','The plate goes over the bottom plate A06, with four longer screws. Always both collars',[('contrepoids','CW-01 Counterweight plate',kc('Counterweight plate')),('barre','CW Counterweight bar Ø20',kc('Counterweight bar, 20 mm')),('poids','CW Counterweight, 5 kg at most',kc('Counterweight 5 kg')),('bague','CW Shaft collar Ø20 (×2)',kc('Shaft collar DIN 705 A20'))],
        [('m4x12','Socket head screw M4x12 - counterweight plate (×2)',kc('Screw M4x12, socket head')),('m3x12','Socket head screw M3x12 - counterweight plate (×2)',kc('Screw M3x12, socket head'))])
    se24(add)
    return S
def inv(a): return [[a[j][i] for j in range(3)]+[-sum(a[j][i]*a[j][3] for j in range(3))] for i in range(3)]
# ---- Polar Base. Positions: json/positions/base24.json (base_commerce.py), one frame for each moving group
LIB24=codes.commerce('PB')
B24=charge('base24') if os.path.exists(ICI+'/json/positions/base24.json') else {}
# key -> (name in the STEP, label, note, colour)
V24={k:(n,'PB-'+l,o[0] if o else '',c) for k,n,c,l,*o in (
 ('b01','B01_tripod_plate','v24','B01 Tripod plate'),('b02','B02_azimuth_plate','v24','B02 Azimuth plate'),('b03e','B03E_cheek_east','v24','B03E Cheek east'),('b03w','B03W_cheek_west','v24','B03W Cheek west'),('b04','B04_cradle','v24','B04 Cradle'),('b05','B05_yoke','v24','B05 Yoke'),
 ('b06','B06_hub','v24','B06 Altitude hub','Version without a flange possible, depending on its price'),('b07','B07_cross_pin_A','v24','B07 Cross pin'),('b08','B08_azimuth_cross_nut','v24','B08 Azimuth cross nut'),
 ('p01','P01_altitude_wheel_90T','v24c','P01 Altitude wheel, 90 teeth'),('p02','P02_azimuth_wheel','v24c','P02 Azimuth wheel'),('p03','P03_brake_flag','v24c','P03 Brake flag','Its arrow shows the axis of the cradle when the brake is tight'),('p04','P04_azimuth_pulley_48T','v24c','P04 Azimuth pulley, 48 teeth'),('p05','P05_azimuth_belt_cover','v24c','P05 Azimuth belt cover'),
 ('p06','P06_altitude_belt_cover','v24c','P06 Altitude belt cover'),('p07','P07_azimuth_cover','v24c','P07 Azimuth cover'),('p10','P10_latitude_scale','v24c','P10 Latitude scale','The scale printed on paper is glued on it'),('p11','P11_latitude_pointer','v24c','P11 Latitude pointer'),
 ('p15','P15_azimuth_switch_block','v24c','P15 Azimuth switch block'),('p16','P16_nut_bar','v24c','P16 Nut bar'),('p17','P17_pressure_pad','v24c','P17 Pressure pad'),('p18','P18_switch_cam_pointer','v24c','P18 Switch cam with pointer','Replaces the pointer P11 when the motor kit is fitted'),
 ('p12a','P12_centring_ring_nut','v24c','P12 Small centring ring - azimuth cross nut'),('p12b','P12_centring_ring_slide_0','v24c','P12 Thin centring ring - azimuth ring flange'),('p12c','P12_centring_ring_ring_0','v24c','P12 Small centring ring - azimuth ring spring'),('p12d','P12_centring_ring_pivot_E','v24c','P12 Large centring ring - pivot'),
 ('h02','H02_bearing_6804','acier','H02 Ball bearing 6804','Centres the azimuth plate'),('h03','H03_PTFE_sheet','blanc','H03 PTFE sliding sheet','0.5 mm, laid without glue'),
 ('h04a','H04_ring_slide_flange_0','bronze','H04 PTFE-bronze flange 15x8x1 - azimuth ring','Flanged bush PAF08, tube filed flush'),('h04p','H04_pivot_washer_in_E','bronze','H04 PTFE-bronze washer 20x36 - pivot'),('h04f','H04_brake_washer_in','bronze','H04 PTFE-bronze washer 12x24 - brake'),
 ('h05e','H05_nut_springs','acier_fonce','H05 Spring washers 16x8.2 - azimuth cross nut'),('h05a','H05_ring_springs_0','acier_fonce','H05 Spring washers 16x8.2 - azimuth ring'),('h06','H06_az_springs','acier_fonce','H06 Spring washers 12.5x6.2 - azimuth screw'),('h07f','H07_brake_springs','acier_fonce','H07 Spring washers 25x12.2 - brake'),('h07m','H07_hub_springs','acier_fonce','H07 Spring washers 25x12.2 - hub'),('h08','H08_pivot_springs_E','acier_fonce','H08 Spring washers 31.5x16.3 - pivot'),
 ('h09','H09_thrust_AXK1226_up','acier','H09 Needle thrust bearing AXK1226'),('h10','H10_thrust_F6-14M_W','acier','H10 Ball thrust bearing F6-14M'),('h11p','H11_pivot_screw_M12x35_low_E','visserie','H11 Low head screw M12x35 - pivot'),('h11b','H11_ring_IR12x16x20_E','acier','H11 Hardened ring IR 12x16x20'),('h11f','H11_brake_screw_12x20','visserie','H11 Shoulder screw 12x20 M10 - brake'),
 ('h12e','H12_nut_washer_18','visserie','H12 Large washer M6 - azimuth cross nut'),('h12a','H12_ring_washer_0','visserie','H12 Washer M6 - azimuth ring'),('h12m','H12_ring_washer_M8_0','visserie','H12 Washer M8 - azimuth ring'),('h12s','H12_washer_M18_E','visserie','H12 Washer M18 - pivot'),('h12p','H12_washer_M12_pivot_E','visserie','H12 Washer M12 - pivot'),('h12v','H12_az_washer_M6_a','visserie','H12 Washer M6 - azimuth screw'),('h12f','H12_washer_M12','visserie','H12 Washer M12 - brake'),
 ('h13p','H13_support_shim_E','visserie','H13 Shims 16x22 - pivot'),('h13f','H13_brake_shims','visserie','H13 Shims 12x18 - brake','Adjustment for a heavy telescope'),('h14p','H14_bush_16x18x10_E','bronze','H14 Bush 16x18x10 - pivot'),('h14v','H14_bush_6x8x10','bronze','H14 Bush 6x8x10 - azimuth screw'),
 ('h15c','H15_cone_screw_M8x25_E','visserie','H15 Cone point set screw M8x25 - yoke'),('h15e','H15_nut_M8_E','visserie','H15 Nut M8 - yoke'),('h16z','H16_azimuth_screw_M6x90','visserie','H16 Azimuth screw M6x90'),('h16l','H16_altitude_screw_M6x100','visserie','H16 Altitude screw M6x100'),
 ('h17v','H17_az_nut_M6','visserie','H17 Nut M6 - azimuth wheel'),('h17b','H17_az_nut_M6_thin','visserie','H17 Thin nut M6 - azimuth wheel'),('h17w','H17_nut_M4_wheel_0','visserie','H17 Nut M4 - altitude wheel'),('h18','H18_lock_nut_KM1','visserie','H18 Lock nut KM1'),('h19','H19_clamp_collar_10x24x9','visserie','H19 Clamp collar 10x24x9'),
 ('h20','H20_rim_pin_0','acier','H20 Dowel pin 4x8 - centring of the flange'),('h21b','H21_set_screw_M4x6_brass_tip_0','visserie','H21 Set screw M4x6, brass tip - cross pin'),('h21w','H21_set_screw_M4x6_wheel_0','visserie','H21 Set screw M4x6 - altitude wheel'),
 ('h22e','H22_nut_screw_M6x12_low','visserie','H22 Low head screw M6x20, cut to 12 - azimuth cross nut'),('h22a','H22_ring_screw_M6x20_low_0','visserie','H22 Low head screw M6x20 - azimuth ring'),('h22j','H22_foot_M6x16_E0','visserie','H22 Socket head screw M6x16 - foot of the cheeks'),
 ('h23e','H23_nut_pinch_M3x10','visserie','H23 Screw M3x16, cut to 10 - azimuth cross nut pinch'),('h23p','H23_bush_clamp_M4x16_E','visserie','H23 Screw M4x16 - bush clamping'),('h23b','H23_flange_screw_M5x16_0','visserie','H23 Screw M5x16 - flange of the mount'),
 ('k01z','K01_motor_azimuth','moteur','K01 Azimuth motor NEMA 17'),('k01l','K01_motor_altitude','moteur','K01 Altitude motor NEMA 17'),('k02z','K02_pulley_20T_azimuth','acier','K02 Pulley GT2 20 teeth - azimuth'),('k02l','K02_pulley_20T_altitude','acier','K02 Pulley GT2 20 teeth - altitude'),
 ('k04z','K04_belt_GT2_180_azimuth','courroie','K04 Belt GT2 180 mm - azimuth'),('k04l','K04_belt_GT2_200_altitude','courroie','K04 Belt GT2 200 mm - altitude'),('k05p','K05_set_screw_M3x6_0','visserie','K05 Set screw M3x6 - azimuth pulley'),('k05e','K05_nut_M3_0','visserie','K05 Nut M3 - azimuth pulley'),
 ('k05a','K05_motor_screw_M3x16_az0','visserie','K05 Screw M3x16 - azimuth motor and belt cover'),('k05b','K05_motor_washer_M3x16_az0','visserie','K05 Washer M3 - azimuth motor'),('k05c','K05_cover_screw_M3x8_az1','visserie','K05 Screw M3x8 - azimuth belt cover'),
 ('k05d','K05_motor_screw_M3x12_alt0','visserie','K05 Screw M3x12 - altitude motor'),('k05f','K05_motor_washer_M3x12_alt0','visserie','K05 Washer M3 - altitude motor'),('k05g','K05_motor_screw_M3x16_alt1','visserie','K05 Screw M3x16 - altitude motor'),('k05h','K05_cover_screw_M3x8_alt0','visserie','K05 Screw M3x8 - altitude belt cover'),
 ('k09la','K09_switch_alt','noir','K09 End switch altitude, D2SW-3L2H','A single switch for both ends: 20.4 and 64.7°'),('k09lb','K09_switch_alt_terminals_0','acier','K09 End switch altitude - terminals'),('k09lc','K09_switch_alt_lever','acier','K09 End switch altitude - lever','Drawn at mid-travel, it does not move'),('k09g','K09_switch_alt_roller','blanc','K09 End switches - rollers'),
 ('k09ma','K09_switch_minus','noir','K09 End switch AZ-, D2SW-3L2H','AZ- = base turned anticlockwise, seen from above'),('k09mb','K09_switch_minus_terminals_0','acier','K09 End switch AZ- - terminals'),('k09mn','K09_switch_minus_terminals_2','acier','K09 End switch AZ- - cut terminal'),('k09mc','K09_switch_minus_lever','acier','K09 End switch AZ- - lever','Drawn at mid-travel, it does not move'),
 ('k09pa','K09_switch_plus','noir','K09 End switch AZ+, D2SW-3L2H','AZ+ = base turned clockwise, seen from above'),('k09pb','K09_switch_plus_terminals_0','acier','K09 End switch AZ+ - terminals'),('k09pc','K09_switch_plus_lever','acier','K09 End switch AZ+ - lever','Drawn at mid-travel, it does not move'),
 ('k09v1','K09_screw_M2x10_alt0','visserie','K09 Screw M2x10 - end switch altitude'),('k09e1','K09_nut_M2_alt0','visserie','K09 Nut M2 - end switch altitude'),('k09v2','K09_screw_M2x12_minus0','visserie','K09 Screw M2x12 - azimuth end switches and lever stop'),('k09e2','K09_nut_M2_minus0','visserie','K09 Nut M2 - end switch AZ-'),('k09e3','K09_nut_M2_plus0','visserie','K09 Nut M2 - end switch AZ+'),
 ('k09v3','K09_screw_M3x12_clamp0','visserie','K09 Screw M3x12 - block P15 clamping'),('k09e4','K09_nut_M3_clamp0','visserie','K09 Nut M3 - block P15 clamping'),('k09v4','K09_screw_M3x12_cam','visserie','K09 Screw M3x12 - cam clamping'),('k09e5','K09_nut_M3_cam','visserie','K09 Nut M3 - cam clamping'))}
# parts rebuilt with sketches and features (base_pieces.py); the others are shapes in the library
NAT24={k:codes.fichier('PB-'+k.upper()) for k in 'b01 b02 b03e b03w b04 b05 b06 b07 b08 p07 p01 p02 p03 p04 p05 p06 p10 p11 p15 p16 p17 p18'.split()}
PK.update({k:(f,V24[k][3]) for k,f in NAT24.items() if os.path.exists(RACINE+f+'.FCStd')}); PK.update({k:(codes.fichier('PB-'+k.upper()),'v24c') for k in('p08','p12','p13','p14') if os.path.exists(RACINE+codes.fichier('PB-'+k.upper())+'.FCStd')})
def se24(add):
    if not B24: return
    def L(k): return [UN]+[q[1] for q in B24[V24[k][0]]['copies']]
    def q(*K): return [(k,V24[k][1]+(f' (×{len(L(k))})' if len(L(k))>1 else ''),L(k)) for k in K]
    D='polar-base'
    add('b1',D,'Tripod plate','Fixed, screwed on the tripod',q('b01','h02'))
    add('b2',D,'Azimuth cross nut','Slides in the V of the tripod plate and turns with the azimuth',q('b08','p07','p12a'),q('h22e','h05e','h12e','h23e'))
    add('b3',D,'Azimuth plate and cheeks','Turns by ±8.29° in azimuth',q('b02','h03','b03e','b03w','p10','h14p','h11b','h04p','h04a','p12b','p12c','p12d','h14v'),q('h22j','h22a','h05a','h12a','h12m','h11p','h12p','h13p','h08','h12s','h15c','h15e','h23p'))
    add('b3v',D,'Azimuth wheel','The M6 screw moves by 1 mm per turn: about 25 turns from -8 to +8°',q('h16z','p02','h10'),q('h17v','h17b','h06','h12v'))
    add('b4',D,'Cradle','Carries the mount. Tilts from 19.7 to 65.3° of latitude',q('b04','p03','h20','h04f'),q('h23b','h21b','h11f','h12f','h13f','h07f'))
    add('b4m',D,'Latitude pointer (base without motors)','Hidden at the start: show it when you hide the line "Polar Base - motors (option)", in place of the cam',q('p11'))
    add('b5',D,'Yoke','Pivots between the two cheeks',q('b05','h09'))
    add('b6',D,'Altitude wheel','67 turns from 20 to 65° of latitude',q('b06','p01'),q('h07m','h18','h19','h21w','h17w'))
    add('b7',D,'Altitude screw','Pushes the cradle: 1 mm per turn of the wheel',q('b07','h16l'))
    add('bk1',D,'Azimuth drive','Motor and belt of the azimuth, against the west cheek',q('k01z','k02z','k04z','p05'),q('k05a','k05b','k05c'))
    add('bk2',D,'Azimuth pulley','Turns with the azimuth wheel',q('p04'),q('k05p','k05e'))
    add('bk3',D,'Altitude drive','Fixed under the yoke',q('k01l','k02l','k04l','p06'),q('k05d','k05f','k05g','k05h'))
    add('bk4',D,'End switches','They cut the relay of the motors before each stop. Fixed relative to the cheeks',q('p15','p16','p17','k09la','k09lb','k09lc','k09ma','k09mb','k09mn','k09mc','k09pa','k09pb','k09pc','k09g'),q('k09v1','k09e1','k09v2','k09e2','k09e3','k09v3','k09e4'))
    add('bk5',D,'Cam and pointer','Turns with the cradle and pushes the altitude end switch. Replaces the pointer P11',q('p18'),q('k09v4','k09e5'))
    add('bk6',D,'Controller box','Approximate place: in reality, a strap holds it on a tripod leg, which is not drawn. Board, relay and connectors are not drawn either',[('p13','PB-P13 Controller box',[UN]),('p14','PB-P14 Controller lid',[UN])])
BOITIER=M((-39,-125,-105),(0,-1,0),(0,0,-1))   # beside the base, sockets at the top: shown there because the tripod is not drawn
def pose24(lat=48,az=0):
    """matrix of every moving group of the base, and of the mount (axes AD = Z) screwed on the cradle. mm, degrees"""
    AN,AU,YB,ZB,YP,ZP=92.5,8.6,-80.6,71.4,14.,62.5; l=math.radians(lat); Z=autour((0,0,0),(0,0,1),az); T=mul(Z,mul(M((0,YP,ZP)),autour((0,0,0),(1,0,0),lat-90)))
    y,z=YP+AU*math.cos(l)-AN*math.sin(l),ZP+AU*math.sin(l)+AN*math.cos(l); L=math.hypot(y-YB,z-ZB); inc=math.degrees(math.atan2(y-YB,z-ZB)); bras=mul(Z,mul(M((0,YB,ZB)),autour((0,0,0),(1,0,0),-inc))); a=math.radians(az); yn=(-87.5+2*math.sin(a))/math.cos(a)
    P=dict(b1=UN,b2=mul(M((2,yn,0)),autour((0,0,0),(0,0,1),az)),b3=Z,b3v=Z,b4=T,b5=bras,b6=bras,b7=mul(bras,M((0,0,L))),bk1=Z,bk2=Z,bk3=bras,bk4=Z,bk5=T,b4m=T,bk6=BOITIER)
    P['monture']=mul(T,mul(M((0,-46,22)),mul(autour((0,0,0),(0,0,1),90),M((0,0,30.5))))); return P
# the same poses as formulas of FreeCAD, for the table "Réglages" of the mounts with the base: (name, type, formula, note)
CALCUL24=[('lat','Angle','min(max(Latitude; 19.7deg); 65.3deg)','Latitude, limited by the stops'),('az','Angle','min(max(Azimuth; -8.29deg); 8.29deg)','Azimuth, limited by the stops'),
 ('pin_y','Length','14mm + 8.6mm * cos(lat) - 92.5mm * sin(lat)','Cross pin, distance from the centre'),('pin_z','Length','62.5mm + 8.6mm * sin(lat) + 92.5mm * cos(lat)','Axis of the arm, height'),
 ('arm','Length','sqrt((pin_y + 80.6mm)^2 + (pin_z - 71.4mm)^2)','Length of the arm, from its pivot to the cross pin'),('arm_angle','Angle','atan2(pin_y + 80.6mm; pin_z - 71.4mm)','Tilt of the arm'),
 ('nut_y','Length','(-87.5mm + 2mm * sin(az)) / cos(az)','Azimuth cross nut in its V'),('nut_x','Length','2mm * cos(az) + nut_y * sin(az)','Azimuth cross nut on the screw'),
 ('altitude_turns','Float','(67.2761030997mm - arm) / 1mm','Turns of the altitude wheel from 48° (1 mm per turn)'),('azimuth_turns','Float','(2mm - nut_x) / 1mm','Turns of the azimuth wheel from 0° (1 mm per turn)')]
def _pl(v,a,g): return f'create(<<placement>>; create(<<vector>>; {v[0]}; {v[1]}; {v[2]}); create(<<rotation>>; create(<<vector>>; {a[0]}; {a[1]}; {a[2]}); {g}))'
_X,_Z=(1,0,0),(0,0,1); _az=_pl((0,0,0),_Z,'Settings.az'); _bras=_az+' * '+_pl((0,'-80.6','71.4'),_X,'-1 * Settings.arm_angle')
EXPR24={'b2':_pl((2,'Settings.nut_y / 1mm',0),_Z,'Settings.az'),'b3':_az,'bk1':_az,'b4':_az+' * '+_pl((0,14,'62.5'),_X,'Settings.lat - 90deg'),'b5':_bras,'bk3':_bras,'b7':_bras+' * '+_pl((0,0,'Settings.arm / 1mm'),_Z,'0deg'),
 'b6':_bras+' * '+_pl((25,0,0),_Z,'Settings.altitude_turns * 360deg')+' * '+_pl((-25,0,0),_Z,'0deg'),'b3v':_az+' * '+_pl((0,'-87.5',24),_X,'Settings.azimuth_turns * 360deg')+' * '+_pl((0,'87.5',-24),_X,'0deg')}
EXPR24['bk2']=EXPR24['b3v']; EXPR24['bk4']=EXPR24['b3']; EXPR24['bk6']=_pl((-39,-125,-105),(1,1,-1),'120deg'); EXPR24['bk5']=EXPR24['b4m']=EXPR24['b4']; EXPR24['b1']=_pl((0,0,0),_Z,'0deg')
def place24(P): a=P.Rotation.Axis; return _pl([round(x,9) for x in P.Base],[round(x,12) for x in a],f'{math.degrees(P.Rotation.Angle):.10f}deg')
CALCUL24_AXES=[('ra','Angle','min(max(RA; -105deg); 90deg)','RA, within the limits of the firmware'),('dec','Angle','min(max(DEC; -180deg); 180deg)','DEC')]
EXPR24_RA=' * '+_pl((0,0,0),_Z,'Settings.ra'); EXPR24_DEC=' * '+_pl((0,0,70),_X,'Settings.dec')+' * '+_pl((0,0,-70),_X,'0deg')
CACHE24=('b4m',)   # hidden at first: shown by hand only
# ---- complete files. The tree is read from the ground up. One line of the tree = one product (mount v2.0, one kit or the Polar Base) and one moving body:
# (name, sub-assemblies, note, how it moves): 'ground' = fixed, 'RA' = turns with the body, 'DEC' = turns with the saddle, 'base' = placed by the table Settings.
# A line with several sub-assemblies is an App::Part ("Block"), not a simple folder: with a folder, FreeCAD 26.3 counts its parts twice in a STEP export
_body=lambda *k:('Mount v2.0 - body (turns in RA)',k,'The box: frame, drives, brake, electronics','RA')
V20=[('Mount v2.0 - foot (fixed)',('foot',),'','ground'),_body('frame','bottom','ra','ra_motor','dec','elec','usb','cables'),('Mount v2.0 - saddle (turns in DEC)',('saddle',),'','DEC')]
K20=lambda *foot:[('Mount v2.0 - foot, parts that stay (fixed)',foot,'The Power kit replaces the flange A11','ground'),_body('frame','bottom_k','ra','dec','elec','usb','cables_k'),('Mount v2.0 - saddle, parts that stay (turns in DEC)',('saddle_k',),'','DEC')]
KITS5=[('Power kit - base flange (fixed)',('pw_flange',),'','ground'),('Power kit - fuse board and wires (turns in RA)',('pw_fuses',),'','RA'),('Saddle kit - saddle (turns in DEC)',('sd_saddle',),'','DEC'),('Saddle kit - cables in the body (turn in RA)',('sd_cables',),'','RA'),('Quiet kit - RA motor and butyl sheet (turn in RA)',('qt',),'','RA'),
 ('Homing kit - RA flag (fixed)',('hm_flag_ra',),'','ground'),('Homing kit - two sensors (turn in RA)',('hm_ra','hm_dec','hm_cables'),'Optical sensors that see the flags at the home position','RA'),('Homing kit - DEC flag (turns in DEC)',('hm_flag_dec',),'','DEC'),('Counterweight kit (turns in RA)',('cw',),'','RA')]
PB24=[('Polar Base',('b1','b2','b3','b3v','b5','b6','b7','b4','b4m'),'Between the tripod and the mount. Latitude 19.7 to 65.3°, azimuth ±8.29°','base'),('Polar Base - motors (option)',('bk1','bk2','bk3','bk4','bk5','bk6'),'To see the base without motors: hide this line, then show "Latitude pointer" in the Polar Base','base')]
HAUT={'v20':('HEMY v2.0 mount',V20),'kits':('HEMY v2.0 mount with the 5 kits - NOT BUILT',K20('foot_k','vixen')+KITS5)}
if B24: HAUT['base']=('HEMY Polar Base - NOT BUILT',PB24); HAUT['tout']=('HEMY v2.0 mount with the 5 kits, on the Polar Base - NOT BUILT',PB24+K20('foot_k')+KITS5)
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
BASE24=[k for q in PB24 for k in q[1]]; ROLE=dict(cles('tout')) if B24 else {}        # sub-assemblies of the Polar Base; sub-assembly -> how it moves
def fichier(k):
    """key -> (file, object name in it or None for the body)"""
    if k=='gt16': return MECA,'p16'      # the 16-tooth pulley of the brake: 'p16' is also a part of the Polar Base
    if k in P20: return P20[k][0],None
    if k in PK: return PK[k][0],None
    if k in BIB: return BIB[k][0],k
    if k in KIT: return KIT[k][0],k
    if k in CABLE: return CABLE[k][:2]
    if k in V24: return LIB24,k
    return {'courroie166':MECA,'c23':VIS,'pcb09':ELEC}.get(k,codes.commerce('QT')),k
_tree='The tree goes from the ground up to the telescope. One line = one product (the mount v2.0, one kit or the Polar Base) and what it turns with. A click on the eye of a line hides everything in it.'
_names='Names: the number of the part, then its name, as on the order pages. A = machined, B = 3D printed, C = bought, S = screws, PCB = boards, all for the mount v2.0. PW, SD, QT, HM and CW = Power, Saddle, Quiet, Homing and Counterweight kits. PB = Polar Base.'
_mouse=['To turn the axes: double-click the assembly in the tree, then drag the saddle (DEC) or a main frame (RA) with the mouse.','To go back to the home position: close without saving.','Drawn at the home position. RA limits of the firmware: -105° to +90°. The direction is still to be checked on the mount.','','The DEC motor is turned by 3.97° compared with the Onshape drawing, so that the 166 mm belt has the right length.','','The cables are drawn at the home position, without slack. They are cut in the middle of the DEC shaft: one part turns with the saddle, the other stays in the body.','To move a cable: open its file in parts/cables/, then double-click its "Path".','','The order pages are right, and three things are still drawn as in the first Onshape drawing: 11 screws M3x30 in the saddle (fit 9), screws M4x8 on main frame A (fit M4x10 with a 0.8 mm washer), screws M5x10 under the Vixen plate (fit M5x12).']
LISEZ={'v20':['HEMY v2.0 mount','','The mount alone, without any kit. It has been built.','',_tree,'',_names,'','Colours: main frames grey-blue, corner cubes gold, plates light grey, moving parts dark grey, 3D prints sand, brass, screws almost black, boards green, motors and belts black.','']+_mouse}
_kits=['The kits are designed and calculated, but they have NOT been built or tested.','','The parts of the mount v2.0 that stay are in the three lines "Mount v2.0", in their own colours. Each kit has its own lines and its own colour (dark = metal, light = 3D printed):','  red = Power kit','  blue = Saddle kit','  green = Quiet kit','  purple = Homing kit','  yellow = Counterweight kit','','Wires: red = +, black = -.','']
LISEZ['kits']=['HEMY v2.0 mount with the 5 kits - NOT BUILT','']+_kits+[_tree,'',_names,'']+_mouse
_b=['The Polar Base goes between the tripod and the mount. Dark turquoise = metal, light turquoise = 3D printed.','Designed and calculated, NOT built or tested. The tripod, the motor cables, the controller board and the relay are not drawn.','',
 'To change the latitude or the azimuth: click "Settings" in the tree, then type the angle in the Data tab. Everything moves to its place, and the wheels turn by the right number of turns.','Stops: 19.7 to 65.3° and ±8.29°. The mouse moves nothing in this file: FreeCAD cannot drag a mechanism in a closed loop.','To see the base without motors: hide the line "Polar Base - motors (option)", then show "Latitude pointer (base without motors)" in the line "Polar Base".','End switches: their levers are drawn at mid-travel and do not move. So, very close to the stops, a roller goes a little into the cam or into the tripod plate. On the real base, the lever moves away.','Controller box: its place is only an example. A strap holds it on a leg of the tripod.','To go back to 48°: close without saving.','']
LISEZ['base']=['HEMY Polar Base - NOT BUILT','']+_b+['Numbers: PB-B = machined parts, PB-P = 3D printed parts, PB-H = bought parts, PB-K = motor kit.']
LISEZ['tout']=['HEMY v2.0 mount with the 5 kits, on the Polar Base - NOT BUILT','','THE POLAR BASE']+_b+['THE MOUNT','It is screwed straight on the cradle of the base, without the Vixen plate C18. RA (-105 to +90°) and DEC are also in "Settings".','To turn them with the mouse, open "HEMY v2.0 mount with the 5 kits - NOT BUILT".','']+_kits+[_tree,'',_names]
