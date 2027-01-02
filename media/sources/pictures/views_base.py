"""The exploded views of the Polar Base with their lists of parts: what is on each picture, how far it is moved, what it does. Read by views.py (picture) and views_page.py (numbers and pages).
moves: (words in the name, displacement in mm). The first line that fits counts. GHOST = drawn pale, without a number."""
W = (0, .302, .953)      # along the threaded rod, at 48 deg
w = lambda d, x=0, y=0, z=0: (x + W[0] * d, y + W[1] * d, z + W[2] * d)
VIEWS = [
 dict(id='1-azimuth-bearing', en='Tripod plate and azimuth bearing', fr="Plaque de trépied et roulement d'azimut", cam=(-58, 24), moves=[
  ('PL-H28 .*nut', (62, 0, -205)), ('PL-B01', (0, 0, -205)), ('PL-H43', (0, -48, -180)), ('PL-H26', (0, -48, -145)), ('PL-H51 .*lower', (0, 0, -172)), ('PL-H51 .*cage', (0, 0, -156)), ('PL-H51 .*upper', (0, 0, -140)), ('PL-H23 .*inner', (0, 0, -108)), ('PL-H42 .*inner', (0, 0, -93)), ('PL-H47 .*inner', (0, 0, -79)),
  ('PL-H47 .*outer', (0, 0, -60)), ('PL-H42 .*outer', (0, 0, -47)), ('PL-H23 .*outer', (0, 0, -32)), ('PL-B02', (0, 0, 0)), ('PL-H13', (0, 0, 22)), ('PL-H04', (0, 0, 36)), ('PL-H12 .*hold', (0, 0, 50)), ('PL-H11 .*hold', (0, 0, 66)), ('PL-H03|PL-H19', (0, 0, 92))], two={'PL-H23': ['inner', 'outer'], 'PL-H47': ['inner', 'outer'], 'PL-H42': ['inner', 'outer']}, parts=[
  ('PL-B01', 1, 'Fixed on the tripod, with or without the motors. Everything turns on it', 'Fixe, sur le trépied, avec ou sans moteurs. Tout tourne dessus'),
  ('PL-B02', 1, 'Turns in azimuth, carries both cheeks', 'Tourne en azimut, porte les deux joues'),
  ('PL-H51', 1, 'Carries the azimuth plate on a circle of 70 to 95 mm', "Porte le plateau d'azimut sur un cercle de 70 à 95 mm"),
  ('PL-H23', 1, 'Centre of the azimuth. Two rings', "Centre de l'azimut. Deux bagues"),
  ('PL-H13', 3, 'Under the large washers: they slide, and their friction holds the azimuth', "Sous les rondelles larges : elles glissent, et leur frottement tient l'azimut"),
  ('PL-H47', 6, 'Three hold each ring of the bearing', 'Trois tiennent chaque bague du roulement'),
  ('PL-H42', 6, 'Under these screws', 'Sous ces vis'),
  ('PL-H03', 2, 'Hold-down screws, east and west', 'Vis de maintien, est et ouest'),
  ('PL-H19', 1, 'Hold-down screw, north', 'Vis de maintien, nord'),
  ('PL-H11', 3, 'Under each hold-down screw', 'Sous chaque vis de maintien'),
  ('PL-H12', 36, 'Twelve on each hold-down screw, in six pairs: they press the azimuth plate on its bearing', "Douze par vis de maintien, en six paires : elles pressent le plateau d'azimut sur sa butée"),
  ('PL-H04', 3, 'Under the springs', 'Sous les ressorts'),
  ('PL-H26', 1, 'Nut of the azimuth screw, in the tongue of PL-B01', "Écrou de la vis d'azimut, dans la languette de PL-B01"),
  ('PL-H43', 1, 'Round this nut', 'Autour de cet écrou'),
  ('PL-H28', 1, 'Closes the tongue on the nut', "Serre la languette sur l'écrou")]),
 dict(id='2-azimuth-screw', en='Azimuth screw, its wheel and its counter nut', fr="Vis d'azimut, sa molette et son contre-écrou", cam=(-52, 22), side='tb', moves=[
  ('PL-P22', (118, 0, 0)), ('PL-H49 .*counter nut 3$', (118, 0, 24)), ('PL-H49 .*counter', (118, 0, -14)), ('PL-H08 .*counter', (136, 0, 0)), ('PL-H50', (150, 0, 0)), ('PL-H25 .*counter', (164, 0, 0)), ('PL-H18', (-190, 0, 0)), ('PL-K29 .*crown', (-104, 0, 34)), ('PL-K32', (-104, 0, 17)), ('PL-P20', (-104, 0, 0)), ('PL-H41', (-68, 0, 0)), ('PL-H36', (-40, 0, 0)), ('PL-H24 .*cheek', (-20, 0, 0)), ('PL-H30', (40, 0, 0)), ('PL-H25', (58, 0, 0)), ('PL-H31', (76, 0, 0))], ghost=[('PL-B03 Cheek west', (0, 0, 0))], two={'PL-H25': ['azimuth', 'counter']}, parts=[
  ('PL-H18', 1, 'The azimuth screw: 1.25 mm for one turn', "La vis d'azimut : 1,25 mm par tour"),
  ('PL-P20', 1, 'Printed grip on the head of the screw, for a finger. Only with the motors', 'Prise imprimée sur la tête de la vis, pour un doigt. Seulement avec les moteurs'),
  ('PL-K29', 1, 'Holds this crown on a flat of the head', 'Tient cette couronne sur un pan de la tête'),
  ('PL-K32', 1, 'Its nut', 'Son écrou'),
  ('PL-H41', 1, 'Azimuth wheel, turned by hand or by the belt', "Molette d'azimut, tournée à la main ou par la courroie"),
  ('PL-H36', 1, 'Between the wheel and the cheek', 'Entre la molette et la joue'),
  ('PL-H24', 1, 'In the cheek, round the screw', 'Dans la joue, autour de la vis'),
  ('PL-H30', 1, 'On the other side of the cheek', "De l'autre côté de la joue"),
  ('PL-H25', 4, 'Two at the cheek take out the play along the screw. Two at the counter nut take out most of the play of the thread', 'Deux à la joue suppriment le jeu dans le sens de la vis. Deux au contre-écrou suppriment la plus grande partie du jeu du filet'),
  ('PL-H31', 1, 'Presses the two springs at the cheek', 'Comprime les deux ressorts de la joue'),
  ('PL-H08', 1, 'The counter nut. The barrel nut PL-H26 of view 1 carries the load', "Le contre-écrou. C'est l'écrou cylindrique PL-H26 de la vue 1 qui porte la charge"),
  ('PL-H50', 1, 'Between the counter nut and its springs', 'Entre le contre-écrou et ses ressorts'),
  ('PL-P22', 1, 'Turns this nut when you set it, then keeps it from turning', "Tourne cet écrou au réglage, puis l'empêche de tourner"),
  ('PL-H49', 3, 'Two are the feet of this clip on PL-B01, one blocks the nut in it', "Deux sont les pieds de ce clip sur PL-B01, une bloque l'écrou dedans")]),
 dict(id='3-cheeks-and-tilt', en='Cheeks, altitude pivot and tilt plate', fr="Joues, pivot d'altitude et plateau basculant", cam=(-40, 24), moves=[
  ('PL-H52|PL-H11 .*rim', (0, 76, 87)), ('PL-H35|PL-H05', (0, 59, 68)), ('PL-B04', (0, 92, 104)),
  ('PL-H44 .* W', (-148, 0, 0)), ('PL-H46 .* W', (-108, 0, 0)), ('PL-H28 .* W', (-62, 34, -52)), ('PL-B03 Cheek west', (-62, 0, 0)), ('PL-H45 .* W', (-30, 0, 0)), ('PL-H08 .*W yoke', (-122, 0, 0)), ('PL-H07 .*W yoke', (-96, 0, 0)), ('PL-H06 .* W', (-62, 0, -45)),
  ('PL-H44 .* E', (148, 0, 0)), ('PL-H46 .* E', (108, 0, 0)), ('PL-H28 .* E', (62, 34, -52)), ('PL-B03 Cheek east', (62, 0, 0)), ('PL-H45 .* E', (30, 0, 0)), ('PL-H08 .*E yoke', (122, 0, 0)), ('PL-H07 .*E yoke', (96, 0, 0)), ('PL-H06 .* E', (62, 0, -45)),
  ('PL-H07 .*bar 1', (-34, 92, 104)), ('PL-H08 .*bar 1', (-50, 92, 104)), ('PL-H07 .*bar -1', (34, 92, 104)), ('PL-H08 .*bar -1', (50, 92, 104))], two={'PL-B03': ['west', 'east'], 'PL-H07': ['yoke', 'bar'], 'PL-H08': ['yoke', 'bar'], 'PL-H44': ['W$', 'E$'], 'PL-H46': ['W$', 'E$'], 'PL-H45': ['W$', 'E$']}, parts=[
  ('PL-B03', 2, 'Left and right, both the same. They carry the pivot and the yoke', "À gauche et à droite, identiques. Elles portent le pivot et l'étrier"),
  ('PL-B04', 1, 'Tilts with the latitude, carries the mount', 'Bascule avec la latitude, porte la monture'),
  ('PL-H44', 2, 'The altitude pivot', "Le pivot d'altitude"),
  ('PL-H46', 2, 'In the cheeks, round the pivot', 'Dans les joues, autour du pivot'),
  ('PL-H45', 2, 'Between the cheeks and the tilt plate', 'Entre les joues et le plateau basculant'),
  ('PL-H28', 2, 'Close the cheeks on the pivot: no play', 'Serrent les joues sur le pivot : plus de jeu'),
  ('PL-H06', 6, 'From below, through PL-B02 into the cheeks', 'Par-dessous, à travers PL-B02, dans les joues'),
  ('PL-H07', 4, 'Two hold the yoke PL-B05, two the bar PL-B06', "Deux tiennent l'étrier PL-B05, deux la barre PL-B06"),
  ('PL-H08', 4, 'Lock these four screws', 'Bloquent ces quatre vis'),
  ('PL-H05', 6, 'Hold the flange of the mount', 'Tiennent la bride de la monture'),
  ('PL-H52', 12, 'Two under each of these screws', 'Deux sous chacune de ces vis'),
  ('PL-H35', 2, 'The same, near the rim: HEMY v2.1, or v2.0 with the flange of the Power kit', 'Idem, près du bord : HEMY v2.1, ou v2.0 avec la bride du kit Alimentation'),
  ('PL-H11', 4, 'Two under each of these two screws', 'Deux sous chacune de ces deux vis')]),
 dict(id='4-altitude', en='Altitude: yoke, wheel, threaded rod and scale', fr='Altitude : étrier, molette, tige filetée et réglette', cam=(-62, 26), moves=[
  ('PL-H16 Stop', w(-86)), ('PL-B05', w(-66)), ('PL-H15 .*lower', w(-10)), ('PL-H37', w(8)), ('PL-H48', w(26)), ('PL-P04', w(34)), ('PL-H21', w(52)), ('PL-H12 .*altitude', w(66)), ('PL-H15 .*upper', w(80)), ('PL-H14', w(140)), ('PL-H11 .*stop', w(144)), ('PL-H10 .*stop', w(150)), ('PL-H10', w(160)), ('PL-B06', w(172)), ('PL-P21', w(118, -78, -20, 0)), ('PL-H47 .*scale', w(118, -78, -42, 0)), ('PL-H11 .*bar', w(182)), ('PL-H16 Lock', w(192))], two={'PL-H16': ['Stop', 'Lock'], 'PL-H15': ['lower', 'upper'], 'PL-H11': ['of the stop', 'top of the bar'], 'PL-H10': ['of the stop@2', 'under the bar@1']}, parts=[
  ('PL-B05', 1, 'Aluminium frame between the two cheeks. The wheel turns in its window', 'Cadre en aluminium entre les deux joues. La molette tourne dans sa fenêtre'),
  ('PL-H37', 1, 'Altitude wheel and nut of the rod: 1 mm for one turn', "Molette d'altitude et écrou de la tige : 1 mm par tour"),
  ('PL-P04', 1, 'Printed crown on the hub of this wheel. It holds the thin nut, and it is the grip for a finger', "Couronne imprimée sur le moyeu de cette molette. Elle retient l'écrou bas, et c'est la prise pour le doigt"),
  ('PL-H48', 2, 'Hold the crown on the wheel', 'Tiennent la couronne sur la molette'),
  ('PL-H21', 1, 'Second nut of the rod, in the slot of the crown: takes out the play', 'Deuxième écrou de la tige, dans la fente de la couronne : supprime le jeu'),
  ('PL-H12', 3, 'Push this nut down', 'Poussent cet écrou vers le bas'),
  ('PL-H15', 2, 'Above the springs and under the wheel', 'Au-dessus des ressorts et sous la molette'),
  ('PL-H14', 1, 'Raises and lowers the mount. 113 mm for France', 'Monte et descend la monture. 113 mm pour la France'),
  ('PL-H11', 2, 'One above the bar. One under the two nuts of the low stop', 'Une au-dessus de la barre. Une sous les deux écrous de la butée basse'),
  ('PL-H10', 3, 'One under the bar. Two locked one against the other: the low stop of the rod of 113 mm. For the rod of 120 mm, three nuts and two washers', "Un sous la barre. Deux bloqués l'un contre l'autre : la butée basse de la tige de 113 mm. Pour la tige de 120 mm, trois écrous et deux rondelles"),
  ('PL-B06', 1, 'The rod is screwed in it. It turns in the fork of PL-B04', 'La tige y est vissée. Elle tourne dans la fourche de PL-B04'),
  ('PL-P21', 1, 'Latitude on the left, gap in mm on the right. Read at the top edge of the yoke', "Latitude à gauche, cote en mm à droite. Se lit au bord du haut de l'étrier"),
  ('PL-H47', 2, 'The scale on the south side of the bar', 'La réglette sur le côté sud de la barre'),
  ('PL-H16', 2, 'One above the bar, one at the tip of the rod: high stop', 'Un au-dessus de la barre, un au bout de la tige : butée haute')]),
 dict(id='5-motors-and-hood', en='The two motors and their hood', fr='Les deux moteurs et leur capot', cam=(-128, 24), moves=[
  ('PL-P19', (-20, -40, 158)), ('PL-K29 .*hood', (-72, -40, 158)), ('PL-K30', (34, -40, 158)),
  ('PL-K19 .*no', (-150, 0, 0)), ('PL-B07', (-92, 0, 0)), ('PL-K18', (-62, 0, 0)), ('PL-K07', (-122, -20, 0)), ('PL-K01 Az', (-40, -20, 0)), ('PL-K02 .*azimuth', (-120, -20, -45)), ('PL-K33', (-140, 10, -20)),
  ('PL-K21', (100, -20, 0)), ('PL-K25', (100, 12, 0)), ('PL-K22', (100, -75, 0)), ('PL-K27', (100, -52, 0)), ('PL-K01 Alt', (100, -20, -62)), ('PL-K26', (100, -20, 42)), ('PL-K02 .*altitude', (100, -20, 70)), ('PL-K03 .*altitude', (165, 0, 60))], two={'PL-K01': ['Azi', 'Alt'], 'PL-K02': ['azimuth', 'altitude']}, parts=[
  ('PL-K01', 2, 'Azimuth on the west cheek, altitude under the yoke', "Azimut sur la joue ouest, altitude sous l'étrier"),
  ('PL-K02', 2, 'On the shaft of each motor', "Sur l'axe de chaque moteur"),
  ('PL-K03', 1, 'Altitude, from the motor to the wheel. The longer one', 'Altitude, du moteur à la molette. La plus longue'),
  ('PL-K33', 1, 'Azimuth, from the motor to the wheel', 'Azimut, du moteur à la molette'),
  ('PL-B07', 1, 'Carries the azimuth motor', "Porte le moteur d'azimut"),
  ('PL-K07', 4, 'Azimuth motor on this plate', "Moteur d'azimut sur cette plaque"),
  ('PL-K18', 9, 'Three in each stack, between this plate and the cheek', 'Trois par pile, entre cette plaque et la joue'),
  ('PL-K19', 3, 'This plate on the west cheek', 'Cette plaque sur la joue ouest'),
  ('PL-K21', 1, 'Carries the altitude motor', "Porte le moteur d'altitude"),
  ('PL-K26', 4, 'Altitude motor on this bracket', "Moteur d'altitude sur cette équerre"),
  ('PL-K25', 10, 'Five in each stack, between this bracket and the yoke', "Cinq par pile, entre cette équerre et l'étrier"),
  ('PL-K22', 2, 'This bracket on the yoke', "Cette équerre sur l'étrier"),
  ('PL-K27', 4, 'Two under each of these screws', 'Deux sous chacune de ces vis'),
  ('PL-P19', 1, 'Covers motors, belts and pulleys. Two notches for a finger, one for the leads', 'Couvre moteurs, courroies et poulies. Deux encoches pour un doigt, une pour les câbles'),
  ('PL-K29', 2, 'Hood on PL-B07, west side', 'Capot sur PL-B07, côté ouest'),
  ('PL-K30', 1, 'Hood on the east cheek', 'Capot sur la joue est')]),
 dict(id='6-electronics', en='Electronics box and home sensors', fr='Boîtier électronique et capteurs de référence', cam=(-60, 22), moves=[
  ('PL-P18', (0, 0, 0)), ('PL-E02', (0, -52, 0)), ('PL-K34', (-26, 0, 0)), ('PL-K19 .*box', (36, 0, 0)), ('PL-E01', (95, 0, 0)), ('Box: screw', (122, 0, 0)), ('PL-P17', (190, 0, 0)), ('PL-E08 .*cover', (216, 0, 0)), ('Box: tie', (-20, -40, 0)),
  ('PL-P23', (34, 84, -28)), ('PL-E08 .*flag', (34, 84, -2)), ('PL-E13 .*azimuth', (34, 84, 20)), ('PL-E12 .*azimuth', (34, 84, 42)), ('PL-P24', (34, 84, 62)), ('PL-E08 .*sensor', (34, 84, 88)),
  ('PL-E12 .*altitude', (0, 30, 62)), ('PL-E13 .*altitude', (0, 54, 62)), ('PL-P25', (0, 20, 104)), ('PL-H49 .*flag', (0, 44, 104))], ghost=[('PL-B03 Cheek east', (-64, 0, 0))], put={'PL-E08 sensor': 'R', 'PL-P24': 'R', 'PL-E12 azimuth': 'R', 'PL-E13 azimuth': 'R', 'PL-E08 flag': 'R', 'PL-P23': 'R', 'PL-E12 altitude': 'L', 'PL-E13 altitude': 'L', 'PL-P25': 'L', 'PL-H49': 'L'}, two={'PL-E08': ['cover@1', 'flag@2', 'sensor@2'], 'PL-E12': ['azimuth', 'altitude'], 'PL-E13': ['azimuth', 'altitude']}, parts=[
  ('PL-P18', 1, 'On the east cheek, turns with the base. Carries the board, the main switch and one sensor', "Sur la joue est, tourne avec la base. Porte la carte, l'interrupteur et un capteur"),
  ('PL-P17', 1, 'Two hooks and one screw', 'Deux crochets et une vis'),
  ('PL-E01', 1, 'Drives both motors', 'Commande les deux moteurs'),
  ('PL-E02', 1, 'Cuts the 12 V: the emergency stop', "Coupe le 12 V : l'arrêt d'urgence"),
  ('PL-K19', 2, 'The box on the cheek', 'Le boîtier sur la joue'),
  ('PL-K34', 2, 'Between the box and the cheek', 'Entre le boîtier et la joue'),
  ('PL-E08', 5, 'One for the cover, two for PL-P23, two for PL-P24', 'Une pour le couvercle, deux pour PL-P23, deux pour PL-P24'),
  ('PL-K31', 3, 'Two hold the cables behind the box, one the lead of the azimuth sensor', "Deux tiennent les câbles derrière le boîtier, un le cordon du capteur d'azimut"),
  ('PL-P23', 1, 'On PL-B01. Shows the azimuth, ± 6°, and passes through the sensor', "Sur PL-B01. Montre l'azimut, ± 6°, et passe dans le capteur"),
  ('PL-P24', 1, 'On PL-B02. Carries the azimuth sensor and the pointer of the scale', "Sur PL-B02. Porte le capteur d'azimut et l'index de l'échelle"),
  ('PL-P25', 1, 'On the head of the east pivot screw. Passes through the altitude sensor', "Sur la tête de la vis épaulée est. Passe dans le capteur d'altitude"),
  ('PL-H49', 1, 'Holds this flag', 'Tient ce drapeau'),
  ('PL-E12', 2, 'Option. The same as in HEMY v2.1: azimuth 0° and latitude 47°', 'En option. La même que dans HEMY v2.1 : azimut 0° et latitude 47°'),
  ('PL-E13', 4, 'These boards on PL-P24 and on the box', 'Ces cartes sur PL-P24 et sur le boîtier')])]

ref = lambda n: 'PL-K31' if n.startswith('Box: tie') else n.split(' ')[0]      # the ties of the box have no number in the 3D files
PAGE = dict(folder='polar-base',
 en=dict(head='# Every part of the Polar Base\n\n[Home](../README.md) · [Polar Base](README.md) · **Parts** · [Buy](buy.md) · [Build](build.md) · [Use](use.md) · *[En français](parts.fr.md)*',
  intro='Six exploded views. Each part carries its full number on the picture, and its line is in the table right below. The same numbers are in the 3D files, the drawings, the shopping list and the assembly steps.',
  end='Shops and prices: [Buy](buy.md). Order of assembly: [Build](build.md). Exact sizes of every part: [list](cad/PARTS.md). To turn it in 3D: [STEP file](step/HEMY%20Polar%20Base%20complete%20at%2048%20deg.step?raw=true).'),
 fr=dict(head='# Toutes les pièces de la Polar Base\n\n[Accueil](../README.fr.md) · [Polar Base](README.fr.md) · **Pièces** · [Acheter](buy.fr.md) · [Construire](build.fr.md) · [Utiliser](use.fr.md) · *[In English](parts.md)*',
  intro="Six vues éclatées. Chaque pièce porte son numéro complet sur l'image, et sa ligne est dans le tableau juste en dessous. Les mêmes numéros sont dans les fichiers 3D, les plans, la liste d'achats et les étapes de montage.",
  end="Boutiques et prix : [Acheter](buy.fr.md). Ordre de montage : [Construire](build.fr.md). Cotes exactes de chaque pièce : [liste](cad/PARTS.md) (en anglais). Pour tourner autour en 3D : [fichier STEP](step/HEMY%20Polar%20Base%20complete%20at%2048%20deg.step?raw=true)."))
def names(R):
    import json; P = json.load(open(R + '/media/sources/guide/steps-base.json'))['parts']; return {l: {k: v[l] for k, v in P.items()} for l in ('en', 'fr')}
def check(R):
    """the quantities of the views against cad/PARTS.md"""
    import re; A = {}; B = {}
    for x in open(R + '/polar-base/cad/PARTS.md'):
        c = [q.strip() for q in x.split('|')]
        if len(c) > 4 and c[1].startswith('PL-') and re.match(r'\d', c[2]):
            for r in c[1].split(', '): A[r] = A.get(r, 0) + eval(re.match(r'\d+( × \d+)?', c[2])[0].replace('×', '*'))
    for v in VIEWS:
        for r, q, *_ in v['parts']: B[r] = B.get(r, 0) + q
    return [f'{r}: list {A.get(r, 0)}, views {B.get(r, 0)}' for r in sorted(set(A) | set(B)) if A.get(r, 0) != B.get(r, 0) and r not in PAGE.get('extra', {})]
