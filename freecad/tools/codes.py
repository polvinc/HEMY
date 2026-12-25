"""Names of the parts and of their files. One rule: number, then name, such as "A09 Saddle". The same name is used in the tree of FreeCAD,
for the STEP and STL files, for the workshop drawings and in the lists of parts.
Numbers: A, B, C, S, PCB = mount v2.0; two letters in front = a kit or the Polar Base, as on the drawings (HEMY-PW-01).
Until December 2026 the kits had numbers, v2.1 to v2.6. The short names inside these scripts still use the last two digits:
k21 and v21 = Power kit, 22 = Saddle, 23 = Quiet, 24 = Polar Base, 25 = Homing, 26 = Counterweight."""
import re, unicodedata
KITS={'PW':('21','power','Power kit'),'SD':('22','saddle','Saddle kit'),'QT':('23','quiet','Quiet kit'),
      'PB':('24','polar-base','Polar Base'),'HM':('25','homing','Homing kit'),'CW':('26','counterweight','Counterweight kit')}
PIECES={
 'A01':'Main frame A','A02':'Main frame B','A03':'Lateral plate A','A04':'Lateral plate B','A05':'Top plate','A05b':'Top plate without antennas','A06':'Bottom plate','A07':'Brake support','A08':'Motor support',
 'A09':'Saddle','A10':'Saddle clamp','A11':'Output flange','A12':'Main pulley 70 teeth','A13':'Brake shaft coupling','B01':'Saddle board cover','B02':'GPS cover','B03':'GPS antenna bracket','C10':'Corner cube M4',
 'PW-01':'Base flange','PW-02':'Cable tube','PW-03':'Connector cover','PW-04':'Inlet fuse box','PW-05':'Inlet fuse box roof','PW-06':'Inlet fuse box cap','PW-07':'Fuse board cradle 12 mm','PW-08':'Fuse board cradle 11 mm',
 'PW-09':'Wire guard','PW-10':'Upper spacer 10 mm','PW-11':'Lower spacer 10 mm','PW-12':'Insulating sheet',
 'SD-01':'Saddle','SD-02':'Stop plate','SD-03':'Cable tube','SD-04':'Trial tube','SD-05':'Drawer',
 'HM-01':'RA flag','HM-02':'DEC flag','HM-03':'RA sensor bracket','HM-04':'DEC sensor bracket','HM-05':'Clamp bar','HM-06':'Gauge',
 'CW-01':'Counterweight plate',
 'PB-B01':'Tripod plate','PB-B02':'Azimuth plate','PB-B03E':'Cheek east','PB-B03W':'Cheek west','PB-B04':'Cradle','PB-B05':'Yoke','PB-B06':'Altitude hub','PB-B07':'Cross pin','PB-B08':'Azimuth cross nut',
 'PB-B10':'Tripod adapter EQ5-EQ6','PB-B10A':'Adapter bush M10 (EQ5)','PB-B10B':'Adapter bush M12 (EQ6)','PB-B11':'Saddle plate (Vixen option)','PB-B12':'Dovetail bar (Vixen option)',
 'PB-P01':'Altitude wheel','PB-P02':'Azimuth wheel','PB-P03':'Brake flag','PB-P04':'Azimuth pulley','PB-P05':'Azimuth belt cover','PB-P06':'Altitude belt cover','PB-P07':'Azimuth cover','PB-P08':'Tension hook',
 'PB-P10':'Latitude scale','PB-P11':'Latitude pointer','PB-P12':'Centring rings','PB-P13':'Controller box','PB-P14':'Controller lid','PB-P15':'Azimuth switch block','PB-P16':'Nut bar','PB-P17':'Pressure pad','PB-P18':'Switch cam with pointer'}
ONSHAPE={'A01': 'Main frame A', 'A02': 'Main frame B', 'A03': 'Lateral A', 'A04': 'Lateral B', 'A05': 'Top plate', 'A05b': 'Top plate without antennas', 'A06': 'Bottom plate', 'A07': 'Brake support', 'A08': 'Motor Support', 'A09': 'Dovetail', 'A10': 'Dovetail Fix', 'A11': 'Output DC base', 'A12': 'Pulley 70Ts CNC', 'A13': 'SWB-003-shaft coupling', 'B01': 'I3D - Dovetail PCB cover', 'B02': 'I3D - GPS cover', 'B03': 'I3D - Antenna Support', 'C10': 'Cube M4 12x12x12'}      # names of the v2.0 parts in Onshape, used by parts.py, pulley.py and noms.py
STEP={'mount':'mount/step','power':'upgrades/power/step','saddle':'upgrades/saddle/step','homing':'upgrades/homing/step','counterweight':'upgrades/counterweight/step','polar-base':'upgrades/polar-base/step'}      # folders of the published STEP files
def simple(t): return unicodedata.normalize('NFD',t.replace('’',"'").replace('–','-').replace('Ø','').replace('/','-')).encode('ascii','ignore').decode()      # name of a file: no accents
def dossier(code): return KITS[code[:2]][1] if code[:2] in KITS else 'mount'
def label(code): return f'{code} {PIECES[code]}'                                           # name in the tree of FreeCAD, and name of the published files
def fichier(code): return f'parts/{dossier(code)}/{simple(label(code))}'                   # its file, without .FCStd
FINI={'PB-B06':', with saw cuts','PB-B08':', with slit'}      # two brass parts are also published plain, to be sawn at home
def publie(code,plus=''): return f'{STEP[dossier(code)]}/{simple(label(code))}{plus or FINI.get(code,"")}.step'    # its published STEP file, from the root of the repository
def onshape(nom): return next(c for c,n in ONSHAPE.items() if n==nom)                     # name in Onshape -> number
def commerce(kit): return f'parts/{KITS[kit][1]}/{kit} Bought parts'                       # bought parts of a kit
def titre(f):
    """file -> name of the document in the tree"""
    n=f.split('/')[-1]; c=n.split(' ')[0]; return label(c) if c in PIECES else n
def code(f): return re.split(r'[/ ]',re.sub(r'^.*/parts/|^parts/','',f))[1]                # file -> number of the part
def nom(code): return KITS[code][2]
REFERENCE=r'(?:(?:PW|SD|QT|HM|CW)-\d+|PB-[BPHK]\d+[EWS]?|PCB\d+|[ABCS]\d+b?)'             # number of a part
def coupe(t):
    """label in the tree -> (number, name); a bought part of a kit has only the letters of the kit: no number"""
    t=re.sub(r' - series$','',re.sub(r' ?\(×\d+\)','',t)); m=re.match(f'^({REFERENCE}) (.*)$',t); return (m[1],m[2]) if m else ('',re.sub(r'^(?:PW|SD|QT|HM|CW) ','',t))
def propre(png):
    """removes the hidden texts of a picture: FreeCAD writes the path of the file in it"""
    b=open(png,'rb').read(); o=b[:8]; i=8
    while i<len(b):
        n=int.from_bytes(b[i:i+4],'big')+12
        if b[i+4:i+8] not in(b'tEXt',b'iTXt',b'zTXt',b'eXIf',b'tIME'): o+=b[i:i+n]
        i+=n
    if o!=b: open(png,'wb').write(o)
