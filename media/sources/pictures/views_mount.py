"""The exploded views of HEMY v2.1 with their lists of parts. Same form as views_base.py. X+ = rear plate, X- = saddle, Y = the two doors, Z = up along the RA axis."""
import re, os, sys
PAINT = 'mount'; MESH = 'HEMY_WORK/six/mesh/mount.npz'
WIRES = r'^(12 V|24 V|Trigger|Cable|Data|Lead|Ribbon|Supply|USB cable|USB and base|Wires)'
KEY = dict(size=(620, 560), at=(10, 0, 58), dist=1500, lens=150, el=20); KEYDROP = WIRES + '|CW |SB-28|M6x16|C18'; KEYHIDE = '$^'; KEYSHELL = r'^SB-(01|02|03|04|10|11) |^SB Handle'      # the pale shell: no doors, so that the inside shows
# what stands on the picture for a part: its number, or its size when the 3D file gives it no number
L = [(r'^SB Power board', 'Power board'), (r'^SB Fuse (F\d)', r'\1'), (r'^PW Connector (\w+),', r'\1'), (r'^PW XT60 inlet', 'XT60 inlet'), (r'^PW XT60 plug', 'XT60 plug'), (r'^SB GX12-4 (\w+)', r'GX12 \1'), (r'^SB Fuse holder', 'Fuse holder'), (r'^SB Fuse MINI', 'Fuse 3 A'),
     (r'^SD 12 V', 'SD-12V'), (r'^SD USB', 'SD-USB'), (r'^HM (Optical|JST|Sensor)', 'HM-sensor'), (r'^SB ERB V2.0', 'ERB'), (r'^SB ERB strip', 'Strips'), (r'^SB Boost', 'MT3608'), (r'^SB MOSFET', 'D4184'), (r'^SB FRAM', 'FRAM'), (r'^SB Wi-Fi module', 'PCB02'), (r'^SB Handle', 'Handle'), (r'^SB Vent', 'Vent'), (r'^SB Push button', 'Push button'), (r'^SB Insulating', 'Insulating sheet'),
     (r'^SB Silicone (\w+)', r'Silicone \1'), (r'^SB O-ring ([\d.]+) x (\d)', r'O-ring \1×\2'), (r'^SB V-ring', 'V-ring V-80A'), (r'^SB Drain', 'M6×8'), (r'^SB Sealing washer M4', 'Seal M4'), (r'^SB Washer 6.4', 'Washer 6.4×12'), (r'^SB Washer 9 x 0.8', 'Washer 9×0.8'), (r'^SB Washer M3', 'Washer M3'),
     (r'^Square nut M3', 'Square nut M3'), (r'^Nut M2', 'Nut M2'), (r'^SB Screw M3x35', 'S15'), (r'^SB Screw M3x25', 'M3×25'), (r'^SB Screw (M\d)x(\d+) button', r'\1×\2'), (r'(?:SB Screw|Countersunk screw|SB Screw) (M\d)x(\d+)( countersunk)?', r'\1×\2'), (r'^Button head screw M3x4', 'M3×4'), (r'^Screw (M\d)x(\d+)', r'\1×\2'),
     (r'^CW Counterweight bar', 'Bar'), (r'^CW Counterweight,', 'Weight'), (r'^CW Shaft collar', 'Collar')]
def ref(n):
    m = re.match(r'((?:SB|PW|SD|HM)-\d+|[ABCS]\d\d)\b', n)
    if m: return m[1]
    for a, b in L:
        m = re.search(a, n)
        if m: return m.expand(b)
    return n
MADE = {'SB-01', 'SB-02', 'SB-03', 'SB-04', 'SB-05', 'SB-09', 'SB-10', 'SB-11', 'SB-28', 'A07', 'A08', 'A10', 'A12', 'SD-02'}
def kind(n):
    r = ref(n) if ' ' in n else n; return 'made' if r in MADE else 'printed' if re.match(r'(SB|PW|HM)-\d\d$', r) else 'bought'
RA, DEC = (lambda c: c[2] < 45), (lambda c: c[2] >= 45)
def out(c, d, m=(5, 0, 64)):                          # away from the middle of the body, along the nearest face
    return (d if c[0] > m[0] else -d, 0, 0)
def ring(x, y, z):                                    # the screws of the ring come from the front and the rear
    return (-150, 0, 0) if x < 0 else (150, 0, 0)
def one(z0, z1, *v): return lambda x, y, z: v if z0 <= z <= z1 else None
VIEWS = [
 dict(id='01-flange', en='Flange, at the foot of the mount', fr='Bride, au pied de la monture', note_en='Option, not drawn: Vixen plate C18, four S25, four washers M5 9 × 1.', note_fr="En option, non dessinés : queue d'aronde Vixen C18, quatre S25, quatre rondelles M5 9 × 1.", cam=(-58, -24), moves=[
  ('SB-19', lambda x, y, z: (0, 0, 66) if z < 20 else None), ('M3x6 countersunk', lambda x, y, z: (0, 0, 40) if z < 20 else None), ('V-ring V-80A RA', (0, 0, 32)), ('SB-11', (0, 0, 0)), ('SB-30', (0, 0, -34)), ('Washer 9 x 0.8', (0, 0, -50)), ('M3x5 button', (0, 0, -64)),
  ('^S06', (0, 0, -78)), ('PW-02', (0, 0, -165)), ('M3x6 - cable tube', (0, 0, -190)), ('Silicone cork RA', (0, 0, -214))], parts=[
  ('SB-11', 1, 'Joins the mount to the Polar Base or to a dovetail', "Relie la monture à la Polar Base ou à une queue d'aronde"),
  ('S06', 12, 'Class 12.9. This flange on the RA reducer', 'Classe 12.9. Cette bride sur le réducteur AD'),
  ('SB-19', 1, 'Fixed under the plate SB-01, round the rubber ring', 'Fixe sous la plaque SB-01, autour du joint'),
  ('M3×6', 10, 'Countersunk. Four hold this cover, six the cable tube', 'Fraisées. Quatre tiennent ce cache, six le tube des câbles'),
  ('V-ring V-80A', 1, 'Turns with the flange and keeps the rain out', 'Tourne avec la bride et arrête la pluie'),
  ('SB-30', 1, 'Carries this rubber ring', 'Porte ce joint'),
  ('M3×5', 3, 'Button head. This ring on the flange', 'Bombées. Cette couronne sur la bride'),
  ('Washer 9×0.8', 3, 'Under these three screws', 'Sous ces trois vis'),
  ('PW-02', 1, 'The wires pass inside, up to the body', "Les fils passent dedans, jusqu'au boîtier"),
  ('Silicone cork', 1, 'Moulded in place, closes this tube', 'Moulé sur place, ferme ce tube')]),
 dict(id='02-sockets', en='Sockets under the flange: 12 V and Polar Base', fr='Prises sous la bride : 12 V et Polar Base', cam=(-62, 20), key=dict(az=128, el=-8), moves=[
  ('SB-13', (0, 0, 0)), ('M3x10 button', (0, 0, -46)), ('XT60 inlet', (34, 0, 24)), ('XT60 plug', (52, 0, 24)), ('SB Fuse holder', (0, 0, 40)), ('SB Fuse MINI', (0, 0, 62)), ('GX12-4 socket', (0, -34, 14)), ('GX12-4 plug', (0, -52, 14))], parts=[
  ('SB-13', 1, 'Printed housing of the sockets, under the flange', 'Boîtier imprimé des prises, sous la bride'),
  ('M3×10', 2, 'Button head. This housing under the flange', 'Bombées. Ce boîtier sous la bride'),
  ('XT60 inlet', 1, 'Entry of the 12 V', 'Entrée du 12 V'),
  ('XT60 plug', 1, 'On the supply cable', "Sur le câble d'alimentation"),
  ('GX12 socket', 1, 'To the Polar Base: 12 V and data', 'Vers la Polar Base : 12 V et données'),
  ('GX12 plug', 1, 'On the cable of the Polar Base', 'Sur le câble de la Polar Base'),
  ('Fuse holder', 1, 'For the fuse of the Polar Base', 'Pour le fusible de la Polar Base'),
  ('Fuse 3 A', 1, 'Protects the Polar Base', 'Protège la Polar Base')]),
 dict(id='03-ra-drive', en='RA drive: the axis that follows the sky', fr="Entraînement AD : l'axe qui suit le ciel", cam=(-52, 22), moves=[
  ('^S14 .*RA', (0, 0, -92)), ('SB-01', (0, 0, -52)), ('Drain', (0, 0, -84)), ('^C06 RA', (0, 0, 0)), ('^S02 .*RA', lambda x, y, z: (0, 0, 16) if z < 30 else (0, 0, 108) if (x, y) > (30, 0) and abs(y) < 5 else None), ('^S10 .*RA', (0, 0, 30)),
  ('RA pulley', (0, 0, 44)), ('^A12 RA', (0, 0, 44)), ('^C04', (0, 0, 66)), ('^S15|M3x35', lambda x, y, z: (0, 0, 118) if abs(y) < 5 and z < 40 else None), ('^A08 RA', (0, 0, 92)), ('^S13 .*RA', (0, 0, 116)), ('^S12 .*RA', (0, 0, 80)), ('^C11 .*RA', (0, 0, 108)), ('^C02 RA', (0, 0, 116)), ('^C07 RA', (0, 0, 140))],
  parts=[
  ('SB-01', 1, 'Floor of the body', 'Plancher du boîtier'),
  ('M6×8', 2, 'With a sealing washer: closes the two drain holes', "Avec rondelle étanche : ferme les deux trous d'écoulement"),
  ('C06', 1, 'Reducer 1:100. Its output ring carries the flange', 'Réducteur 1:100. Sa couronne de sortie porte la bride'),
  ('S14', 7, 'From below, through the plate and the reducer', 'Par-dessous, à travers la plaque et le réducteur'),
  ('S02', 8, 'Seven under the nuts, one under S15. Two more under S13, not drawn', 'Sept sous les écrous, une sous S15. Deux de plus sous S13, non dessinées'),
  ('S10', 7, 'On these screws', 'Sur ces vis'),
  ('A12', 1, 'Aluminium, on the input of the reducer. Never printed: the guiding depends on it', "En aluminium, sur l'entrée du réducteur. Jamais imprimée : le guidage en dépend"),
  ('S07', 3, 'This pulley on its shaft', 'Cette poulie sur son arbre'),
  ('C04', 1, '200 mm. Joins motor, large pulley and brake', '200 mm. Relie moteur, grande poulie et frein'),
  ('A08', 1, 'Support of the motor', 'Support du moteur'),
  ('S13', 2, 'This support on the reducer, each on a washer S02, not drawn', 'Ce support sur le réducteur, chacune sur une rondelle S02, non dessinée'),
  ('S15', 1, 'Cut to 32 mm, from inside: support and reducer on the plate', 'Coupée à 32 mm, par le dedans : support et réducteur sur la plaque'),
  ('C11', 3, '21 mm, between the support and the motor', '21 mm, entre le support et le moteur'),
  ('S12', 3, 'The support on these spacers', 'Le support sur ces entretoises'),
  ('C02', 1, '20 teeth, on the shaft of the motor', "20 dents, sur l'axe du moteur"),
  ('C07', 1, 'RA motor', 'Moteur AD')]),
 dict(id='04-brake', en='Brake: holds the telescope when the power is off', fr='Frein : tient le télescope sans courant', cam=(38, 20), moves=[
  ('^S02 .*RA', lambda x, y, z: (0, 0, -72) if z > 30 and y > 10 else None), ('M3x35', lambda x, y, z: (0, 0, -24) if z < 40 and y > 10 else None), ('^A07 .*frame', (0, 0, -80)), ('^S05', lambda x, y, z: (0, 0, -106) if z < 40 else (0, 0, 44)), ('^C12', (0, 0, -12)),
  ('^C05', lambda x, y, z: (0, 0, -62) if z < 40 else (0, 0, 18)), ('^S03', lambda x, y, z: (0, 0, -10) if z < 40 else (0, 0, 14)), ('^C01', (0, 0, 2)), ('^C08', (0, 0, 78)), ('^A07 .*brake', (0, 0, 34)), ('^S09', (0, 0, 14)), ('^S01', (0, 0, 24)), ('^S04', (0, 0, 60)), ('^C15', (0, 0, 122))], parts=[
  ('C15', 1, '24 V. Closed without power', '24 V. Fermé sans courant'),
  ('S04', 3, 'The brake on its upper support', 'Le frein sur son support du haut'),
  ('S01', 3, 'With these screws', 'Avec ces vis'),
  ('S09', 3, 'On these screws', 'Sur ces vis'),
  ('A07', 2, 'Lower and upper support, both the same', 'Support du bas et du haut, identiques'),
  ('C12', 3, '19 mm, between the two supports', '19 mm, entre les deux supports'),
  ('S05', 6, 'The supports on these spacers', 'Les supports sur ces entretoises'),
  ('C08', 1, 'Shaft of the brake, 5 × 40', 'Axe du frein, 5 × 40'),
  ('C05', 2, 'Ball bearings, one in each support', 'Roulements, un dans chaque support'),
  ('S03', 2, 'Between bearings and pulley', 'Entre roulements et poulie'),
  ('C01', 1, '16 teeth, in the belt C04', '16 dents, dans la courroie C04'),
  ('S15', 2, 'Cut to 32 mm: the lower support, through the reducer, on SB-01', 'Coupées à 32 mm : le support du bas, à travers le réducteur, sur SB-01'),
  ('S02', 2, 'Under these two screws', 'Sous ces deux vis')]),
 dict(id='05-dec-drive', en='DEC drive', fr='Entraînement DEC', cam=(-38, 20), side='tb', moves=[
  ('^S14 .*DEC', (-92, 0, 0)), ('SB-02', (-48, 0, 0)), ('^C06 DEC', (0, 0, 0)), ('^S02 .*DEC', lambda x, y, z: (22, 0, 0) if x < -25 else (128, 0, 14)), ('^S10 .*DEC', (36, 0, 0)), ('DEC pulley|^A12 DEC', (52, 0, 0)), ('^C03', (80, 0, 0)),
  ('^S13 .*DEC', (138, 0, 14)), ('M3x35', lambda x, y, z: (140, 0, 14) if x < 0 else None), ('^A08 DEC', (112, 0, 14)), ('^S12 .*DEC', (96, 0, 14)), ('^C11 .*DEC', (132, 0, 14)), ('^C02 DEC', (142, 0, 14)), ('^C07 DEC', (170, 0, 14))], parts=[
  ('SB-02', 1, 'Front plate of the body', 'Plaque avant du boîtier'),
  ('C06', 1, 'The same reducer as in RA. It carries the saddle', 'Le même réducteur qu’en AD. Il porte la platine'),
  ('S14', 9, 'From outside, through the plate and the reducer', "Par l'extérieur, à travers la plaque et le réducteur"),
  ('S02', 10, 'Nine under the nuts, one under S15. Two more under S13, not drawn', 'Neuf sous les écrous, une sous S15. Deux de plus sous S13, non dessinées'),
  ('S10', 9, 'On these screws', 'Sur ces vis'),
  ('A12', 1, 'Aluminium, on the input of the reducer. Never printed: the guiding depends on it', "En aluminium, sur l'entrée du réducteur. Jamais imprimée : le guidage en dépend"),
  ('S07', 3, 'This pulley on its shaft', 'Cette poulie sur son arbre'),
  ('C03', 1, '166 mm, from the motor to this pulley', '166 mm, du moteur à cette poulie'),
  ('A08', 1, 'Support of the motor', 'Support du moteur'),
  ('S13', 2, 'This support on the reducer, each on a washer S02, not drawn', 'Ce support sur le réducteur, chacune sur une rondelle S02, non dessinée'),
  ('S15', 1, 'Cut to 32 mm, from inside: support and reducer on the plate', 'Coupée à 32 mm, par le dedans : support et réducteur sur la plaque'),
  ('C11', 3, '21 mm, between the support and the motor', '21 mm, entre le support et le moteur'),
  ('S12', 3, 'The support on these spacers', 'Le support sur ces entretoises'),
  ('C02', 1, '20 teeth, on the shaft of the motor', "20 dents, sur l'axe du moteur"),
  ('C07', 1, 'DEC motor', 'Moteur DEC')]),
 dict(id='06-body', en='The body: four plates and two doors', fr='Le boîtier : quatre plaques et deux portes', cam=(-50, 22), moves=[
  ('SB-01', (0, 0, -70)), ('SB-02', (-85, 0, 0)), ('SB-03', (0, 0, 70)), ('SB-04', (85, 0, 0)), ('M4x10', ring), ('SB-05 .*-Y', (0, -95, 0)), ('SB-05 .*\\+Y', (0, 95, 0)), ('135 x 2 .*-Y', (0, -62, 0)), ('135 x 2 .*\\+Y', (0, 62, 0)), ('M3x8 countersunk .*-Y', (0, -130, 0)), ('M3x8 countersunk .*\\+Y', (0, 130, 0))], parts=[
  ('SB-01', 1, 'Below: carries the RA reducer', 'En bas : porte le réducteur AD'),
  ('SB-02', 1, 'In front: carries the DEC reducer', 'Devant : porte le réducteur DEC'),
  ('SB-03', 1, 'On top: handle and window', 'Dessus : poignée et fenêtre'),
  ('SB-04', 1, 'Behind: electronics, button, antenna', 'Derrière : électronique, bouton, antenne'),
  ('M4×10', 13, 'Low head. Hold the four plates together', 'Tête basse. Tiennent les quatre plaques ensemble'),
  ('SB-05', 2, 'Left and right, both the same', 'À gauche et à droite, identiques'),
  ('O-ring 135×2', 2, 'In the groove of each door', 'Dans la gorge de chaque porte'),
  ('M3×8', 32, 'Countersunk. Sixteen for each door', 'Fraisées. Seize par porte')]),
 dict(id='07-top', en='Top plate: handle and window', fr='Plaque du dessus : poignée et fenêtre', cam=(-56, 26), moves=[
  ('SB Screw M4x12', (0, 0, -62)), ('SB-03', (0, 0, 0)), ('Sealing washer M4', (0, 0, 20)), ('SB Handle', (0, 0, 46)), ('O-ring 38', (0, 0, 14)), ('SB-09', (0, 0, 34)), ('Washer M3 .*window', (0, 0, 48)), ('M3x8 .*window', (0, 0, 62))], parts=[
  ('SB-03', 1, 'Lid of the body', 'Couvercle du boîtier'),
  ('Handle', 1, '96 mm between its screws', '96 mm entre ses vis'),
  ('M4×12', 2, 'From below, into the handle', 'Par-dessous, dans la poignée'),
  ('Seal M4', 2, 'Steel and rubber washer, inside, under the head of each of these screws', "Rondelle acier et caoutchouc, à l'intérieur, sous la tête de chacune de ces vis"),
  ('SB-09', 1, 'Plastic. Closes the opening, nothing is behind it', "En plastique. Ferme l'ouverture, il n'y a rien derrière"),
  ('O-ring 38×2', 1, 'Under this window', 'Sous cette fenêtre'),
  ('M3×8', 4, 'This window on the plate', 'Cette fenêtre sur la plaque'),
  ('Washer M3', 4, 'Under these screws', 'Sous ces vis')]),
 dict(id='08-electronics', en='Rear plate and electronics', fr='Plaque arrière et électronique', note_en='Not drawn: the wires, their plugs and the foam tape, see [electronics](boards/erb/README.md).', note_fr='Non dessinés : les fils, leurs connecteurs et la mousse adhésive, voir [électronique](boards/erb/README.md) (en anglais).', cam=(-128, 20), side='tb', moves=[
  ('SB-04', (62, 0, 0)), ('SB Vent', (112, -64, 0)), ('^C19', (128, 0, 0)), ('Washer 6.4', (112, 0, 0)), ('O-ring 6', (100, 0, 0)), ('^C16', (34, 0, 0)), ('Push button', (112, 0, 46)), ('SB-25', (-24, 0, 0)), ('SB Wi-Fi module', (-46, 0, 0)), ('SB-29', (-72, 0, 0)), ('M3x8 .*Wi-Fi', (-102, 0, 0)),
  ('ERB V2.0', (-40, 0, 0)), ('ERB strip', (-62, 0, 0)), ('^S17 .*ERB', (-92, 0, 0)), ('Boost', (0, 0, -8)), ('MOSFET', (0, 0, 0)), ('FRAM', (0, 0, 10))], parts=[
  ('SB-04', 1, 'Rear plate of the body', 'Plaque arrière du boîtier'),
  ('ERB', 1, 'Bought board: runs both motors, the brake and the Polar Base', 'Carte achetée : pilote les deux moteurs, le frein et la Polar Base'),
  ('S17', 3, 'This board on its posts', 'Cette carte sur ses plots'),
  ('Strips', 2, 'Female strips, one on J8, one block on the pins', 'Barrettes femelles, une sur J8, un bloc sur les broches'),
  ('MT3608', 1, 'Makes the 24 V of the brake', 'Fabrique le 24 V du frein'),
  ('D4184', 1, 'Opens the brake when the ERB says so', "Ouvre le frein sur l'ordre de l'ERB"),
  ('FRAM', 1, 'Remembers the settings and the position', 'Garde les réglages et la position'),
  ('PCB02', 1, 'Wi-Fi module', 'Module Wi-Fi'),
  ('SB-25', 1, 'Holds this module', 'Tient ce module'),
  ('SB-29', 1, 'Presses this module on its bracket', 'Plaque ce module sur son support'),
  ('M3×8', 2, 'Button head. Clamp and bracket on the plate', 'Bombées. Patte et support sur la plaque'),
  ('C16', 1, 'From the Wi-Fi module to the antenna', "Du module Wi-Fi à l'antenne"),
  ('O-ring 6×1', 1, 'Seals this passage', 'Rend ce passage étanche'),
  ('Washer 6.4×12', 1, 'On this passage, outside', "Sur ce passage, à l'extérieur"),
  ('C19', 1, 'Wi-Fi antenna', 'Antenne Wi-Fi'),
  ('Push button', 1, 'On and off', 'Marche et arrêt'),
  ('Vent', 1, 'Lets the air pass, not the water', "Laisse passer l'air, pas l'eau")]),
 dict(id='09-fuses', en='Power board', fr="Carte d'alimentation", cam=(-60, 26), moves=[
  ('SB-17', (0, 0, 0)), ('Square nut', (0, 0, 14)), ('SB Power board', (0, 0, 34)), ('SB Fuse F1', (0, 0, 62)), ('SB Fuse F2', (0, 0, 62)), ('M3x4 - fuse', (0, 0, 52)), ('Insulating', (0, 0, 78)), ('PW Connector SADDLE', (22, 0, -14)), ('PW Connector', (0, 0, -14)), ('Washer M3 cradle', (0, 0, -40)), ('M3x10 .*cradle', (0, 0, -60))], parts=[
  ('SB-17', 1, 'Printed cradle, under the top plate', 'Berceau imprimé, sous la plaque du dessus'),
  ('Power board', 1, 'Shares out the 12 V, blocks a reversed supply, starts the mount softly', "Partage le 12 V, bloque une alimentation inversée, démarre la monture en douceur"),
  ('F1', 1, '10 A, red: saddle', '10 A, rouge : platine'),
  ('F2', 1, '3 A, violet: mount', '3 A, violet : monture'),
  ('M3×4', 2, 'This board in its cradle', 'Cette carte dans son berceau'),
  ('Square nut M3', 2, 'In the cradle, for these screws', 'Dans le berceau, pour ces vis'),
  ('Insulating sheet', 1, 'Between the fuses and the top plate', 'Entre les fusibles et la plaque du dessus'),
  ('INPUT', 1, 'MR30: the 12 V comes in', 'MR30 : le 12 V arrive'),
  ('SADDLE', 1, 'XT30: the 12 V goes to the saddle', 'XT30 : le 12 V part vers la platine'),
  ('M3×10', 2, 'The cradle under the top plate', 'Le berceau sous la plaque du dessus'),
  ('Washer M3', 2, 'Under these screws', 'Sous ces vis')]),
 dict(id='10-saddle', en='Saddle, its drawer and its sockets', fr='Platine, son tiroir et ses prises', cam=(-140, 20), side='tb', moves=[
  ('SB-19', lambda x, y, z: (112, 0, 0) if z > 20 else None), ('M3x6 countersunk', lambda x, y, z: (86, 0, 0) if z > 20 else None), ('V-ring V-80A DEC', (72, 0, 0)), ('SB-10', (0, 0, 0)), ('M3x25', lambda x, y, z: (-52, 0, 0) if x > -70 else (-128, -76, 0)), ('SB-18', (-78, 0, 0)), ('Silicone ring', (-62, 0, 0)), ('Silicone cork DEC', (-104, 0, 0)),
  ('SB-23', (-146, 0, 0)), ('M3x10 countersunk', (-168, 0, 0)), ('SB-21', (0, -76, 0)), ('SD 12 V', (-28, -76, 0)), ('SD USB', (-34, -76, 0)), ('SB-22', (-86, -76, 0)), ('M2x8', (-58, -76, 0)), ('Nut M2', (28, -76, 0))], parts=[
  ('SB-10', 1, 'Carries the telescope. 7075-T6 only', 'Porte le télescope. En 7075-T6 seulement'),
  ('M3×25', 14, 'Class 12.9. Twelve hold the saddle on the DEC reducer, two the lid of the drawer', 'Classe 12.9. Douze tiennent la platine sur le réducteur DEC, deux le couvercle du tiroir'),
  ('V-ring V-80A', 1, 'Turns with the saddle and keeps the rain out', 'Tourne avec la platine et arrête la pluie'),
  ('SB-19', 1, 'Fixed on SB-02, round this rubber ring', 'Fixe sur SB-02, autour de ce joint'),
  ('M3×6', 4, 'Countersunk. This cover on the plate', 'Fraisées. Ce cache sur la plaque'),
  ('SB-18', 1, 'The wires of the saddle pass inside', 'Les fils de la platine passent dedans'),
  ('Silicone cork', 1, 'Moulded in place, closes this tube', 'Moulé sur place, ferme ce tube'),
  ('Silicone ring', 1, 'Moulded in place, round this tube', 'Moulé sur place, autour de ce tube'),
  ('SB-23', 1, 'Covers the middle of the saddle', 'Couvre le centre de la platine'),
  ('M3×10', 3, 'Countersunk. This cap and the tube on the saddle', 'Fraisées. Ce cache et le tube sur la platine'),
  ('SB-21', 1, 'Holds the two boards', 'Tient les deux cartes'),
  ('SB-22', 1, 'Lid of this drawer', 'Couvercle de ce tiroir'),
  ('SD-12V', 1, 'The 12 V sockets for the telescope', 'Les prises 12 V pour le télescope'),
  ('SD-USB', 1, 'The USB-C socket', 'La prise USB-C'),
  ('M2×8', 2, 'These boards in the drawer', 'Ces cartes dans le tiroir'),
  ('Nut M2', 2, 'On these screws', 'Sur ces vis')]),
 dict(id='11-clamps', en='Clamps of the saddle', fr='Mâchoires de la platine', cam=(-140, 22), moves=[
  ('^A10', (0, 62, 0)), ('^C22', (0, 38, 0)), ('^C20', (0, 108, 0)), ('SD-02', (-52, 0, 0)), ('M5x16', (-84, 0, 0))], ghost=[('SB-10', (0, 0, 0))], parts=[
  ('A10', 2, 'Hold the dovetail of the telescope', "Tiennent la queue d'aronde du télescope"),
  ('C20', 2, 'M6 × 40, head 32 mm, with a brass washer S22. Tighten the clamps by hand', 'M6 × 40, tête de 32 mm, avec une rondelle laiton S22. Serrent les mâchoires à la main'),
  ('C22', 2, 'Open the clamps again', 'Rouvrent les mâchoires'),
  ('SD-02', 2, 'Option. The dovetail cannot fall out', "Option. La queue d'aronde ne peut pas tomber"),
  ('M5×16', 4, 'Countersunk. These plates on the saddle', 'Fraisées. Ces plaques sur la platine')]),
 dict(id='12-home', en='Home sensors: the mount finds its zero', fr='Capteurs de départ : la monture retrouve son zéro', note_en='Not drawn: four nuts M2, two glued in each bar HM-05, for the screws M2 × 10. The gauges HM-06 are a tool, not drawn.', note_fr='Non dessinés : quatre écrous M2, deux collés dans chaque barrette HM-05, pour les vis M2 × 10. Les cales HM-06 sont un outil, non dessiné.', cam=(40, 22), moves=[
  ('HM-01', (0, -20, -30)), ('HM-02', (0, -40, 0)), ('HM-03', (0, 24, -10)), ('HM (Sensor|Optical|JST).*RA', (0, 4, -10)), ('M2x5 - RA', (0, -16, -10)), ('HM-05 .*RA', (0, 24, 16)), ('M2x10 - RA', (24, 24, -10)),
  ('HM-04', (-20, 0, 34)), ('HM (Sensor|Optical|JST).*DEC', (6, -22, 34)), ('M2x5 - DEC', (30, -22, 34)), ('HM-05 .*DEC', (-20, 26, 34)), ('M2x10 - DEC', (-20, 48, 34))], two={'HM-sensor': ['RA', 'DEC'], 'M2×5': ['RA', 'DEC'], 'M2×10': ['RA', 'DEC'], 'HM-05': ['RA', 'DEC']}, parts=[
  ('HM-01', 1, 'Turns with the RA axis, passes through its sensor', "Tourne avec l'axe AD, passe dans son capteur"),
  ('HM-02', 1, 'The same in DEC', 'Le même en DEC'),
  ('HM-sensor', 2, 'One small board for each axis', 'Une petite carte par axe'),
  ('HM-03', 1, 'Holds the RA board', 'Tient la carte AD'),
  ('HM-04', 1, 'Holds the DEC board', 'Tient la carte DEC'),
  ('M2×5', 4, 'The boards on these brackets', 'Les cartes sur ces supports'),
  ('HM-05', 2, 'Clamp each bracket on its place', 'Serrent chaque support à sa place'),
  ('M2×10', 4, 'With these bars', 'Avec ces barrettes')]),
 dict(id='13-counterweight', en='Counterweight, an option', fr='Contrepoids, en option', cam=(-56, 20), key=dict(drop=WIRES + '|C18', at=(100, 0, 62), lens=104), side='tb', moves=[
  ('SB-28', (24, 0, 0)), ('M6x16', (62, 0, 0)), ('CW Counterweight bar', (70, 0, 0)), ('CW Counterweight,', (160, 0, 0)), ('CW Shaft', lambda x, y, z: (130, 0, 0) if x < 260 else (190, 0, 0))], ghost=[('SB-04', (0, 0, 0))], parts=[
  ('SB-28', 1, 'On the rear plate', 'Sur la plaque arrière'),
  ('M6×16', 4, 'This support on the plate', 'Ce support sur la plaque'),
  ('Bar', 1, '20 mm, screwed into the support, M12', '20 mm, vissée dans le support, M12'),
  ('Weight', 1, '5 kg at most', '5 kg au plus'),
  ('Collar', 2, 'One on each side of the weight', 'Une de chaque côté du poids')])]

PARTS = {   # number or size: English, French
 'SB-01': ('RA plate', 'Plaque AD'), 'SB-02': ('DEC plate', 'Plaque DEC'), 'SB-03': ('Top plate', 'Plaque du dessus'), 'SB-04': ('Rear plate', 'Plaque arrière'), 'SB-05': ('Door', 'Porte'), 'SB-09': ('Window, plastic', 'Fenêtre, en plastique'), 'SB-10': ('Saddle', 'Platine'), 'SB-11': ('Flange', 'Bride'),
 'SB-28': ('Counterweight support', 'Support du contrepoids'), 'A07': ('Brake support', 'Support du frein'), 'A08': ('Motor support', 'Support de moteur'), 'A10': ('Saddle clamp', 'Mâchoire de la platine'), 'A12': ('Large pulley, 70 teeth', 'Grande poulie, 70 dents'), 'SD-02': ('Stop plate', "Plaque d'arrêt"),
 'SB-13': ('Housing of the sockets', 'Boîtier des prises'), 'SB-17': ('Cradle of the power board', "Berceau de la carte d'alimentation"), 'SB-18': ('DEC cable tube', 'Tube des câbles DEC'), 'SB-19': ('V-ring cover', 'Cache du V-ring'), 'SB-21': ('Saddle drawer', 'Tiroir de la platine'), 'SB-22': ('Lid of the drawer', 'Couvercle du tiroir'), 'SB-23': ('Saddle cap', 'Cache de la platine'),
 'SB-25': ('Wi-Fi bracket', 'Support du module Wi-Fi'), 'SB-29': ('Wi-Fi clamp', 'Patte du module Wi-Fi'), 'SB-30': ('Flange ring', 'Couronne de la bride'), 'PW-02': ('RA cable tube', 'Tube des câbles AD'),
 'HM-01': ('RA flag', 'Drapeau AD'), 'HM-02': ('DEC flag', 'Drapeau DEC'), 'HM-03': ('RA sensor bracket', 'Support du capteur AD'), 'HM-04': ('DEC sensor bracket', 'Support du capteur DEC'), 'HM-05': ('Clamp bar', 'Barrette de serrage'),
 'C01': ('GT2 pulley, 16 teeth', 'Poulie GT2, 16 dents'), 'C02': ('GT2 pulley, 20 teeth', 'Poulie GT2, 20 dents'), 'C03': ('GT2 belt, 166 mm', 'Courroie GT2, 166 mm'), 'C04': ('GT2 belt, 200 mm', 'Courroie GT2, 200 mm'), 'C05': ('Ball bearing 625ZZ', 'Roulement 625ZZ'), 'C06': ('Harmonic reducer', 'Réducteur harmonique'), 'C07': ('Motor NEMA 17', 'Moteur NEMA 17'), 'C08': ('Brake shaft', 'Axe du frein'),
 'C11': ('Hexagon spacer M3 × 21', 'Entretoise hexagonale M3 × 21'), 'C12': ('Hexagon spacer M3 × 19', 'Entretoise hexagonale M3 × 19'), 'C15': ('Brake SWB-003', 'Frein SWB-003'), 'C16': ('Cord of the Wi-Fi antenna', "Cordon de l'antenne Wi-Fi"), 'C19': ('Wi-Fi antenna', 'Antenne Wi-Fi'), 'C20': ('Clamping knob', 'Molette de serrage'), 'C22': ('Spring', 'Ressort'),
 'S01': ('Washer M2', 'Rondelle M2'), 'S02': ('Washer M3', 'Rondelle M3'), 'S03': ('Washer M5', 'Rondelle M5'), 'S04': ('Socket screw M2 × 10', 'Vis CHC M2 × 10'), 'S05': ('Socket screw M3 × 10', 'Vis CHC M3 × 10'), 'S06': ('Socket screw M3 × 30', 'Vis CHC M3 × 30'), 'S09': ('Thin nut M2', 'Écrou bas M2'), 'S10': ('Thin nut M3', 'Écrou bas M3'), 'S12': ('Button screw M3 × 12', 'Vis à tête bombée M3 × 12'), 'S13': ('Button screw M3 × 16', 'Vis à tête bombée M3 × 16'),
 'S14': ('Button screw M3 × 30', 'Vis à tête bombée M3 × 30'), 'S15': ('Button screw M3 × 35, cut to 32', 'Vis à tête bombée M3 × 35, coupée à 32'), 'S17': ('Button screw M3 × 6', 'Vis à tête bombée M3 × 6'),
 'ERB': ('Board FYSETC ERB V2.0', 'Carte FYSETC ERB V2.0'), 'Strips': ('Female strips, 2.54 mm', 'Barrettes femelles, 2,54 mm'), 'MT3608': ('Boost converter', 'Module élévateur'), 'D4184': ('MOSFET module', 'Module MOSFET'), 'FRAM': ('Memory board', 'Carte mémoire'), 'PCB02': ('Wi-Fi module', 'Module Wi-Fi'), 'Power board': ('Power board', "Carte d'alimentation"), 'SD-12V': ('12 V board of the saddle', 'Carte 12 V de la platine'), 'SD-USB': ('USB-C board of the saddle', 'Carte USB-C de la platine'), 'HM-sensor': ('Sensor board', 'Carte du capteur'),
 'F1': ('Fuse MINI 10 A', 'Fusible MINI 10 A'), 'F2': ('Fuse MINI 3 A', 'Fusible MINI 3 A'), 'Fuse 3 A': ('Fuse MINI 3 A', 'Fusible MINI 3 A'), 'Fuse holder': ('Fuse holder', 'Porte-fusible'), 'INPUT': ('MR30 connector', 'Connecteur MR30'), 'SADDLE': ('XT30 connector', 'Connecteur XT30'), 'XT60 inlet': ('XT60 inlet, male', 'Embase XT60, mâle'), 'XT60 plug': ('XT60 plug, female', 'Fiche XT60, femelle'), 'GX12 socket': ('GX12-4 socket', 'Embase GX12-4'), 'GX12 plug': ('GX12-4 plug', 'Fiche GX12-4'),
 'Handle': ('Handle', 'Poignée'), 'Vent': ('Vent M12 × 1.5', 'Évent M12 × 1,5'), 'Push button': ('Push button PVA6L', 'Bouton-poussoir PVA6L'), 'Insulating sheet': ('Insulating sheet', 'Film isolant'), 'V-ring V-80A': ('Rubber ring V-80A', 'Joint V-ring V-80A'), 'Silicone cork': ('Silicone cork', 'Bouchon de silicone'), 'Silicone ring': ('Silicone ring', 'Anneau de silicone'),
 'O-ring 135×2': ('O-ring 135 × 2', 'Joint torique 135 × 2'), 'O-ring 38×2': ('O-ring 38 × 2', 'Joint torique 38 × 2'), 'O-ring 6×1': ('O-ring 6 × 1', 'Joint torique 6 × 1'), 'Seal M4': ('Sealing washer M4', 'Rondelle étanche M4'), 'Washer 6.4×12': ('Washer M6, 12 mm', 'Rondelle M6, 12 mm'), 'Washer 9×0.8': ('Large washer M3', 'Rondelle large M3'), 'Washer M3': ('Washer M3', 'Rondelle M3'),
 'Square nut M3': ('Square nut M3', 'Écrou carré M3'), 'Nut M2': ('Nut M2', 'Écrou M2'), 'S07': ('Set screw M3 × 3, cone point', 'Vis sans tête M3 × 3, bout pointu'), 'Bar': ('Counterweight bar', 'Barre de contrepoids'), 'Weight': ('Counterweight', 'Contrepoids'), 'Collar': ('Shaft collar, 20 mm', "Bague d'arrêt, 20 mm")}
for q in {p[0] for v in VIEWS for p in v['parts']}:
    m = re.match(r'(M\d)×(\d+)$', q)
    if m: PARTS[q] = (f'Screw {m[1]} × {m[2]}', f'Vis {m[1]} × {m[2]}')
PAGE = dict(folder='hemy-v2.1',
 en=dict(head='# Every part of HEMY v2.1\n\n[Home](../README.md) · [HEMY v2.1](README.md) · **Parts** · [Buy](buy.md) · [Build](build.md) · [Wiring](wiring.md) · [Use](use.md) · *[En français](parts.fr.md)*', legend='**Blue:** machined. **Orange:** 3D printed. **Grey:** bought ready made. Wires are not shown: see [Wiring](wiring.md).',
  intro='Thirteen exploded views. Each part carries its number on the picture, and its line is in the table right below. The same numbers are in the 3D files, the drawings, the shopping list and the assembly steps. A part without a number carries its size or its name.',
  end='Shops and prices: [Buy](buy.md). Order of assembly: [Build](build.md). The base below: [parts of the Polar Base](../polar-base/parts.md).'),
 fr=dict(head='# Toutes les pièces de HEMY v2.1\n\n[Accueil](../README.fr.md) · [HEMY v2.1](README.fr.md) · **Pièces** · [Acheter](buy.fr.md) · [Construire](build.fr.md) · [Câblage](wiring.fr.md) · [Utiliser](use.fr.md) · *[In English](parts.md)*', legend='**Bleu :** usiné. **Orange :** imprimé en 3D. **Gris :** acheté tout fait. Les fils ne sont pas montrés : voir [Câblage](wiring.fr.md).',
  intro="Treize vues éclatées. Chaque pièce porte son numéro sur l'image, et sa ligne est dans le tableau juste en dessous. Les mêmes numéros sont dans les fichiers 3D, les plans, la liste d'achats et les étapes de montage. Une pièce sans numéro porte sa taille ou son nom, en anglais.",
  end="Boutiques et prix : [Acheter](buy.fr.md). Ordre de montage : [Construire](build.fr.md). La base, en dessous : [pièces de la Polar Base](../polar-base/parts.fr.md)."))
def names(R): return {l: {k: v[i] for k, v in PARTS.items()} for i, l in enumerate(('en', 'fr'))}
def check(R):
    """the quantities of the views against the 3D file"""
    if not os.path.exists(MESH): return [f'the quantities were NOT compared with the 3D file: {MESH} is missing']
    import numpy as np; A = {}; B = {}; seen = {}
    for n in np.load(MESH)['N']:
        l, p, q = str(n).rsplit('|', 2)
        if re.search(WIRES, l) or '@' in l or 'C18' in l or 'Optical' in l or 'JST' in l: continue
        seen.setdefault((l, p), set()).add(q)
    for (l, p), q in seen.items():
        m = re.search(r'\(×(\d+)\)', l); k = int(m[1]) if m else len(q) if 'series' in l else 1
        if l.startswith('C06') and not l.endswith('body'): k = 0
        A[ref(l)] = A.get(ref(l), 0) + k
    for v in VIEWS:
        for r, q, *_ in v['parts']: B[r] = B.get(r, 0) + q
    return [f'{r}: 3D {A.get(r, 0)}, views {B.get(r, 0)}' for r in sorted(set(A) | set(B)) if A.get(r, 0) != B.get(r, 0) and r not in ('SB-01', 'SB-02', 'SB-03', 'SB-04')] + [f'no name for {r}' for r in B if r not in PARTS]
