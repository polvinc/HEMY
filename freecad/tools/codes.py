"""Names of the parts and of their files. One rule: number, then French name. The file has the same name, without accents.
Numbers: A, B, C, S, PCB = mount v2.0 (parts list); two letters in front = kit or polar base, the same as on the drawings (HEMY-PW-01).
Until December 2026 the kits had numbers, v2.1 to v2.6. The short names inside these scripts still use the last two digits:
k21, pied21 and v21 = Power kit, 22 = Saddle, 23 = Quiet, 24 = Polar Base, 25 = Homing, 26 = Counterweight."""
import re, unicodedata
KITS={'PW':('21','power','Power','kit Alimentation'),'SD':('22','saddle','Saddle','kit Platine'),'QT':('23','quiet','Quiet','kit Silence'),
      'PB':('24','polar-base','Polar Base','base polaire'),'HM':('25','homing','Homing','kit Home'),'CW':('26','counterweight','Counterweight','kit Contrepoids')}
# number -> (English name = name of the published STEP file, French name)
PIECES={
 'A01':('Main frame A','Châssis principal A'),'A02':('Main frame B','Châssis principal B'),'A03':('Lateral A','Plaque latérale A'),'A04':('Lateral B','Plaque latérale B'),'A05':('Top plate','Plaque supérieure'),'A05b':('Top plate without antennas','Plaque supérieure, sans antennes'),
 'A06':('Bottom plate','Plaque inférieure'),'A07':('Brake support','Support de frein'),'A08':('Motor Support','Support moteur'),'A09':('Dovetail','Platine Vixen et Losmandy'),'A10':('Dovetail Fix','Mâchoire de la platine'),'A11':('Output DC base','Bride de sortie AD'),
 'A12':('Pulley 70Ts CNC','Poulie principale, 70 dents'),'A13':('SWB-003-shaft coupling','Accouplement de l\'arbre du frein'),
 'B01':('I3D - Dovetail PCB cover','Capot de la carte de la platine'),'B02':('I3D - GPS cover','Capot GPS'),'B03':('I3D - Antenna Support','Support de l\'antenne GPS'),'C10':('Cube M4 12x12x12','Cube d\'angle M4'),
 'PW-01':('Base flange','Bride d\'accouplement'),'PW-02':('Cable tube','Tube passe-câble'),'PW-03':('Connector cover','Couvercle de la prise'),'PW-04':('Inlet fuse box','Boîtier du fusible d\'entrée'),'PW-05':('Inlet fuse box roof','Toit du boîtier du fusible d\'entrée'),'PW-06':('Inlet fuse box cap','Capot du boîtier du fusible d\'entrée'),
 'PW-07':('Fuse board cradle','Berceau de la carte à fusibles, 12 mm'),'PW-08':('Fuse board cradle 11 mm','Berceau de la carte à fusibles, 11 mm'),'PW-09':('Wire guard','Écran des fils'),'PW-10':('Upper spacer 10 mm','Cale haute, 10 mm'),'PW-11':('Lower spacer 10 mm','Cale basse, 10 mm'),'PW-12':('Insulating sheet','Feuille isolante'),
 'SD-01':('Saddle','Platine à queue d\'aronde'),'SD-02':('Stop plate','Plaque d\'arrêt'),'SD-03':('Cable tube','Tube passe-câble'),'SD-04':('Trial tube','Tube d\'essai'),'SD-05':('Drawer','Tiroir des connecteurs'),
 'HM-01':('RA flag','Drapeau AD'),'HM-02':('DEC flag','Drapeau DEC'),'HM-03':('RA sensor bracket','Support du capteur AD'),'HM-04':('DEC sensor bracket','Support du capteur DEC'),'HM-05':('Clamp bar','Contre-mâchoire'),'HM-06':('Gauge','Jauge 0,6 - 1,6 mm'),
 'CW-01':('Counterweight plate','Plaque contrepoids'),
 'PB-B01':('Tripod plate','Plaque de trépied'),'PB-B02':('Azimuth plate','Plateau d\'azimut'),'PB-B03E':('Cheek east','Joue est'),'PB-B03W':('Cheek west','Joue ouest'),'PB-B04':('Cradle','Berceau'),'PB-B05':('Yoke','Traverse'),
 'PB-B06':('Altitude hub (with saw cuts)','Moyeu d\'altitude'),'PB-B07':('Cross pin','Tourillon'),'PB-B08':('Azimuth cross nut (with slit)','Écrou d\'azimut'),'PB-B10':('Tripod adapter EQ5-EQ6','Adaptateur de trépied EQ5-EQ6'),'PB-B10A':('Adapter bush M10 (EQ5)','Douille M10 (EQ5)'),'PB-B10B':('Adapter bush M12 (EQ6)','Douille M12 (EQ6)'),
 'PB-B11':('Saddle plate (Vixen option)','Plaque porte-platine (option Vixen)'),'PB-B12':('Dovetail bar (Vixen option)','Queue d\'aronde (option Vixen)'),
 'PB-P01':('Altitude wheel','Volant d\'altitude, 90 dents'),'PB-P02':('Azimuth wheel','Volant d\'azimut'),'PB-P03':('Brake flag','Drapeau du frein'),'PB-P04':('Azimuth pulley (kit)','Poulie d\'azimut, 48 dents'),'PB-P05':('Azimuth belt cover (kit)','Capot de la courroie d\'azimut'),'PB-P06':('Altitude belt cover (kit)','Capot de la courroie d\'altitude'),
 'PB-P07':('Azimuth cover','Cache-poussière de l\'écrou d\'azimut'),'PB-P08':('Tension hook (kit tool)','Crochet de tension'),'PB-P10':('Latitude scale','Échelle de latitude'),'PB-P11':('Latitude pointer','Aiguille de latitude'),'PB-P12':('Centring rings (set)','Bagues de centrage'),'PB-P13':('Controller box','Boîtier de commande'),'PB-P14':('Controller lid','Couvercle du boîtier de commande'),
 'PB-P15':('Azimuth switch block (kit)','Bloc des fins de course d\'azimut'),'PB-P16':('Nut bar (kit)','Barrette à écrous'),'PB-P17':('Pressure pad (kit)','Patin de pression'),'PB-P18':('Switch cam with pointer (kit)','Came des fins de course, avec aiguille')}
def simple(t): return unicodedata.normalize('NFD',t.replace('’',"'").replace('–','-')).encode('ascii','ignore').decode()      # name of a file: no accents
def dossier(code): return KITS[code[:2]][1] if code[:2] in KITS else 'mount'
def label(code): return f'{code} {PIECES[code][1]}'                                        # name in the tree of FreeCAD
def fichier(code): return f'parts/{dossier(code)}/{simple(label(code))}'                   # its file, without .FCStd
def numero(kit,anglais): return next(c for c,(e,_) in PIECES.items() if e==anglais and dossier(c)==(KITS[kit][1] if kit in KITS else 'mount'))
def modele(kit,anglais): return fichier(numero(kit,anglais))                               # kit = '2' for the mount
def anglais(f): c=re.split(r'[/ ]',re.sub(r'^.*/parts/|^parts/','',f))[1]; return PIECES[c][0]     # file -> name of the STEP file
def commerce(kit): return f'parts/{KITS[kit][1]}/{kit} Pieces du commerce'                 # bought parts of a kit
def titre(f):
    """file -> name of the document in the tree, with its accents"""
    n=f.split('/')[-1]; c=n.split(' ')[0]; return label(c) if c in PIECES else re.sub('Pieces','Pièces',re.sub('^Cables','Câbles',{'Mecanique':'Mécanique','Electronique':'Électronique'}.get(n,n)))
def nom(code): return KITS[code][3]
REFERENCE=r'(?:(?:PW|SD|QT|HM|CW)-\d+|PB-[BPHK]\d+[EWS]?|PCB\d+|[ABCS]\d+b?)'             # number of a part
def coupe(t):
    """label in the tree -> (number, name); a bought part of a kit has only the letters of the kit: no number"""
    t=re.sub(r' - série$','',re.sub(r' ?\(×\d+\)','',t)); m=re.match(f'^({REFERENCE}) (.*)$',t); return (m[1],m[2]) if m else ('',re.sub(r'^(?:PW|SD|QT|HM|CW) ','',t))
