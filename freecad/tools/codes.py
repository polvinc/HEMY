"""Names of the parts and of their files. One rule: number, then name, such as "A09 Saddle". The same name is used in the tree of FreeCAD,
for the STEP and STL files, for the workshop drawings and in the lists of parts.
Numbers: A, B, C, S, PCB = mount v2.0; two letters in front = a kit, HEMY v2.1 or the Polar Base, as on the drawings (HEMY-PW-01).
Until December 2026 the kits had numbers, v2.1 to v2.6. The short names inside these scripts still use the last two digits:
k21 and v21 = Power kit, 22 = Saddle, 23 = Quiet, 25 = Homing, 26 = counterweight of HEMY v2.1, 27 = Polar Base."""
import re, unicodedata
KITS={'PW':('21','power','Power kit'),'SD':('22','saddle','Saddle kit'),'QT':('23','quiet','Quiet kit'),
      'HM':('25','homing','Homing kit'),'CW':('26','counterweight','Counterweight kit'),
      'PL':('27','polar-base','Polar Base')}
PIECES={
 'A01':'Main frame A','A02':'Main frame B','A03':'Lateral plate A','A04':'Lateral plate B','A05':'Top plate','A05b':'Top plate without antennas','A06':'Bottom plate','A07':'Brake support','A08':'Motor support',
 'A09':'Saddle','A10':'Saddle clamp','A11':'Output flange','A12':'Main pulley 70 teeth','A13':'Brake shaft coupling','B01':'Saddle board cover','B02':'GPS cover','B03':'GPS antenna bracket','C10':'Corner cube M4',
 'PW-01':'Base flange','PW-02':'Cable tube','PW-03':'Connector cover','PW-04':'Inlet fuse box','PW-05':'Inlet fuse box roof','PW-06':'Inlet fuse box cap','PW-07':'Fuse board cradle 12 mm','PW-08':'Fuse board cradle 11 mm',
 'PW-09':'Wire guard','PW-10':'Upper spacer 10 mm','PW-11':'Lower spacer 10 mm','PW-12':'Insulating sheet',
 'SD-01':'Saddle','SD-02':'Stop plate','SD-03':'Cable tube','SD-04':'Trial tube','SD-05':'Drawer','SD-06':'Drawer lid',
 'HM-01':'RA flag','HM-02':'DEC flag','HM-03':'RA sensor bracket','HM-04':'DEC sensor bracket','HM-05':'Clamp bar','HM-06':'Gauge',
 'PL-B01':'Tripod plate','PL-B02':'Azimuth plate','PL-B03':'Cheek','PL-B04':'Tilt plate','PL-B05':'Yoke','PL-B06':'Altitude bar','PL-B07':'Motor plate','PL-B08':'Riser plate',
 'PL-P04':'Altitude crown','PL-P05':'Stop sleeve','PL-P16':'Stop sleeve of rod 104','PL-P17':'Electronics cover','PL-P18':'Electronics drawer','PL-P19':'Motor hood','PL-P20':'Azimuth crown','PL-P21':'Latitude scale','PL-P22':'Counter nut clip'}
PIECES.update({'SB-01':'RA plate','SB-02':'DEC plate','SB-03':'Top plate','SB-04':'Rear plate','SB-05':'Door','SB-09':'GPS window','SB-10':'Saddle','SB-11':'Output flange'})      # body of HEMY v2.1, never built. SB-06, SB-07 and SB-08 of the first issue are gone
PIECES.update({'SB-13':'Inlet housing','SB-17':'Fuse board cradle','SB-18':'DEC cable tube','SB-19':'V-ring cover'})      # HEMY v2.1, printed parts. SB-12, SB-14, SB-15 and SB-16 of the first issue are gone
PIECES.update({'SB-21':'Saddle drawer','SB-22':'Saddle drawer lid','SB-23':'Saddle cap'})      # HEMY v2.1, printed parts of the saddle SB-10
PIECES.update({'SB-24':'Main pulley 70 teeth PA12'})      # HEMY v2.1, printed, used twice. The aluminium pulley A12 stays as a spare
PIECES.update({'SB-25':'Wi-Fi bracket'})      # HEMY v2.1, printed: holds the Wi-Fi module on the rear plate
PIECES.update({'SB-28':'Counterweight support'})      # HEMY v2.1, machined: carries the bar of the counterweight
PIECES.update({'SB-29':'Wi-Fi clamp'})      # HEMY v2.1, printed: presses the Wi-Fi module on SB-25, under its lower screw
PIECES.update({'SB-30':'Flange ring'})      # HEMY v2.1, printed: round the metal disc of the flange SB-11, roof of the housing SB-13
KITS['SB']=('29','sealed-body','Sealed body')
ONSHAPE={'A01': 'Main frame A', 'A02': 'Main frame B', 'A03': 'Lateral A', 'A04': 'Lateral B', 'A05': 'Top plate', 'A05b': 'Top plate without antennas', 'A06': 'Bottom plate', 'A07': 'Brake support', 'A08': 'Motor Support', 'A09': 'Dovetail', 'A10': 'Dovetail Fix', 'A11': 'Output DC base', 'A12': 'Pulley 70Ts CNC', 'A13': 'SWB-003-shaft coupling', 'B01': 'I3D - Dovetail PCB cover', 'B02': 'I3D - GPS cover', 'B03': 'I3D - Antenna Support', 'C10': 'Cube M4 12x12x12'}      # names of the v2.0 parts in Onshape, used by parts.py, pulley.py and noms.py
STEP={'mount':'hemy-v2.0/step','power':'upgrades/power/step','saddle':'upgrades/saddle/step','homing':'upgrades/homing/step','polar-base':'polar-base/step'}      # folders of the published STEP files
STEP['sealed-body']='hemy-v2.1/step'
def simple(t): return unicodedata.normalize('NFD',t.replace('’',"'").replace('–','-').replace('Ø','').replace('/','-')).encode('ascii','ignore').decode()      # name of a file: no accents
def dossier(code): return KITS[code[:2]][1] if code[:2] in KITS else 'mount'
def label(code): return f'{code} {PIECES[code]}'                                           # name in the tree of FreeCAD, and name of the published files
def fichier(code): return f'parts/{dossier(code)}/{simple(label(code))}'                   # its file, without .FCStd
def publie(code,plus=''): return f'{STEP[dossier(code)]}/{simple(label(code))}{plus}.step'    # its published STEP file, from the root of the repository
def onshape(nom): return next(c for c,n in ONSHAPE.items() if n==nom)                     # name in Onshape -> number
def commerce(kit): return f'parts/{KITS[kit][1]}/{kit} Bought parts'                       # bought parts of a kit
def titre(f):
    """file -> name of the document in the tree"""
    n=f.split('/')[-1]; c=n.split(' ')[0]; return label(c) if c in PIECES else n
def code(f): return re.split(r'[/ ]',re.sub(r'^.*/parts/|^parts/','',f))[1]                # file -> number of the part
def nom(code): return KITS[code][2]
REFERENCE=r'(?:(?:PW|SD|QT|HM|CW)-\d+|PL-[BPHKE]\d+|PCB\d+|[ABCS]\d+b?)'             # number of a part
REFERENCE=REFERENCE.replace('(?:',r'(?:SB-\d+|',1)                             # Sealed body
def coupe(t):
    """label in the tree -> (number, name); a bought part of a kit has only the letters of the kit: no number"""
    t=re.sub(r' - series$','',re.sub(r' ?\(×\d+\)','',t)); m=re.match(f'^({REFERENCE}) (.*)$',t); return (m[1],m[2]) if m else ('',re.sub(r'^(?:PW|SD|QT|HM|CW|PL) ','',t))
def propre(png):
    """removes the hidden texts of a picture: FreeCAD writes the path of the file in it"""
    b=open(png,'rb').read(); o=b[:8]; i=8
    while i<len(b):
        n=int.from_bytes(b[i:i+4],'big')+12
        if b[i+4:i+8] not in(b'tEXt',b'iTXt',b'zTXt',b'eXIf',b'tIME'): o+=b[i:i+n]
        i+=n
    if o!=b: open(png,'wb').write(o)
