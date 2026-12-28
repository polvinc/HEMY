# Laisser HEMY dehors toute l'année et viser des satellites : dossier d'étude

28 décembre 2026. **Tout est dessiné et calculé. Rien n'est fabriqué ni essayé.** Les noms des pièces sont en anglais, comme dans la 3D.

## 1. Réponse

**Oui, c'est faisable, avec un kit pour la v2.0 actuelle.** Aucune pièce usinée, aucun perçage dans la monture : dix références imprimées en ASA blanc (14 pièces avec les doubles et les cales), un joint du commerce, du mastic et de la graisse. **Environ 155 € de pièces, 190 € livré, 250 € avec l'Ethernet,** pour quelqu'un qui imprime l'ASA chez lui.

![La monture avec deux antennes Yagi sur un mât](../upgrades/weather/pictures/satellites.png)

| Ta demande | Résultat |
|---|---|
| Dehors toute l'année | Oui sur le papier, si les joints sont bien posés. **Axe AD vertical (satellites) :** aucune eau sur l'électronique ni sur les réducteurs dans le calcul, jusqu'à 90 km/h de vent. **Axe incliné (astronomie) :** bon sous la pluie, moyen sous une longue pluie battante |
| Deux Yagi, 2 à 5 kg | Oui, équilibrées. 3,3 kg sur la platine avec deux Diamond légères. La paire WiMo X-Quad fait 6,2 kg avec son support : un peu plus que prévu |
| Satellites **et** astronomie | Oui, sans toucher à l'étanchéité : deux commandes et un redémarrage |
| Vitesse | 2°/s suffisent |
| 150 à 300 € | Oui pour le kit. **Les antennes, leur support et le mât sont à part** (partie 5) |
| Un kit que d'autres peuvent refaire | Oui, avec une imprimante fermée et de la patience pour les joints : 15 endroits à étancher à la main |

**Points forts de la v2.0 pour cet usage :**

- 28,9 N·m par axe (calculé) et presque pas de jeu ;
- Wi-Fi, USB et GPS déjà dans la boîte ;
- toutes les prises sont groupées sur une seule face ;
- les réducteurs ont déjà un joint sur leur arbre creux, vu en photo ;
- le frein AD se ferme seul quand le courant est coupé.

**Ce qui reste à prouver :** la mécanique, le joint de DEC d'abord (partie 9). **Ce qui reste à écrire :** le logiciel (partie 4) et le guide de montage.

## 2. Par où l'eau entre aujourd'hui

La v2.0 n'a pas été faite pour la pluie. Les chiffres sont calculés pour une pluie de 10 mm/h, l'eau qui ruisselle comprise.

| Endroit | v2.0, sans vent / 36 km/h | Avec le kit |
|---|---|---|
| Prises de la plaque arrière A06 | jusqu'à 67 / 134 mL/h | 0 / 0 |
| Plaque du dessus A05 (GPS, antenne Wi-Fi, vis) | 101 / 123 | 0 / 0 |
| Deux fentes de la plaque A03 | 17 / 41 | 0 / 0 |
| Axe DEC, derrière la platine | 34 / 44 | 0 / 0 |
| Axe AD, entre la boîte et le pied | 76 / 97 | 0 / 6, sur la graisse du collier, avant le joint |

Le trou central de la platine et ses deux prises donnent aussi sur l'arbre creux DEC, donc sur la carte.

**L'idée du kit :** le côté du pied est le seul qui ne regarde jamais le ciel, quelle que soit la position. Un capot ouvert seulement de ce côté protège toute la boîte. Il reste alors deux passages à traiter, les deux axes.

## 3. Ce que le kit change

![Vue éclatée du kit](../upgrades/weather/pictures/exploded.png)

| Pièce | Rôle |
|---|---|
| **WX-01 Hood** | Le capot blanc, 142 × 116 × 168 mm, 256 g. Une seule tige M5 le tient, sous la poignée. Aucun trou dans son toit |
| **WX-02 V-ring carrier** + joint V-ring V-80A | Le joint de DEC. Il tourne avec la platine et sa lèvre frotte sur le châssis |
| **WX-03 RA collar**, **WX-04 RA umbrella** | Le collier et le parapluie de l'axe AD. **Rien ne frotte sur l'axe qui suit les étoiles** : l'eau est écartée et s'égoutte |
| WX-05, WX-06, WX-10 | Trois bouchons : platine, arbre creux DEC, fente du pied |
| WX-07 Drip strip | Elle fait tomber l'eau avant qu'elle ne coule sous la boîte |
| WX-08 Tail grid | Sortie des câbles, air, et pas de guêpes |
| WX-09 Gauge | Une cale de montage, à garder |

![Coupe de l'axe DEC](../upgrades/weather/pictures/dec-joint.png)

- **Ce qu'on enlève :** les cartes et prises PCB07 (platine) et PCB08 (pied), le support de chercheur, la pile ML1220 (elle ne supporte que 60 °C, et le GPS donne l'heure). Les deux molettes passent à 25 mm de diamètre au plus.
- **Pour lever le capot :** deux vis et une tige. La platine reste en place. Pour atteindre les cartes, il faut en plus couper un cordon de mastic et le refaire.
- **Contrôle en 3D :** aucune pièce n'en touche une autre là où elle ne doit pas, et les deux axes font un tour complet. Entre ce qui tourne et ce qui ne tourne pas, il reste 1,8 mm entre le capot et les molettes, et 0,55 mm entre le porte-joint et les têtes des vis M3 : c'est l'endroit à mesurer en premier.
- **Où mettre le mastic :** [les 15 endroits en image](../upgrades/weather/pictures/sealing-places.png).

### Prix du kit

| | € TTC |
|---|---|
| Bobine d'ASA blanc, 1 kg (il en faut environ 340 g) | 17,5 |
| Joint V-ring V-80A en FKM | 12 |
| Mastic MS polymère, graisse, mousse EPDM | 30 |
| Câble 12 V d'extérieur (10 m), prise étanche, câble USB-C coudé | 48 |
| Vernis pour les cartes | 14 |
| Molettes, visserie inox, inserts, joint torique, petites pièces | 33 |
| **Total** | **environ 155** |
| Port, 4 à 6 boutiques (estimé) | 30 à 40 |
| Option Ethernet : point d'accès d'extérieur TP-Link EAP110-Outdoor | 60 |

À peu près la moitié de ces prix a été lue sur une page de boutique ; le reste vient d'extraits de recherche ou d'estimations. **Sans imprimante ASA, le prix n'est pas connu :** il faut un devis. JLC3DP refuse les pièces de moins de 30 × 30 × 10 mm.

**L'Ethernet s'arrête au pied du mât.** Le dernier mètre se fait en Wi-Fi : aucune des cartes de la v2.0 n'a de prise réseau.

## 4. Viser des satellites

### Vitesse et angle

- **2°/s suffisent.** L'azimut est trop lent dans 21 % des passages de l'ISS, pendant 22 s en moyenne. Si le logiciel commence à tourner un peu avant, la perte reste au plus vers 1,4 dB en 145 MHz et 2,4 dB en 435 MHz avec les X-Quad (l'ouverture des Diamond n'est pas connue). Aller plus vite coûterait du couple, donc de la tenue au vent.
- **La vraie limite est la butée à ±180° en azimut.** Environ un passage de l'ISS sur deux la traverse et serait coupé. Avec **±270°**, plus aucun, à condition que le programme parte du bon tour (sinon 26 %). Le firmware l'accepte : c'est un réglage, suivi d'un nouveau flash.
- **Passer d'un usage à l'autre** se fait par deux commandes et un redémarrage. Essayé avec le vrai firmware, sur une monture simulée.

### Logiciel

Gpredict, SatDump, Look4Sat et SatNOGS parlent tous le même langage, `rotctld`, que OnStepX ne connaît pas. Un petit programme doit traduire. **Un prototype existe** et suit l'ISS sur la monture simulée : 0,4° d'écart au pire quand elle culmine à 44 ou 64°, 6 à 15° au pire entre 75 et 88°. Il reste à faire :

1. la butée à ±270° ;
2. le retour du Wi-Fi après une coupure de courant : aujourd'hui, la monture abandonne après 8 s, avant que la box soit prête ;
3. des mots de passe autres que ceux d'origine ;
4. le programme de traduction complet : choix du bon tour, moteurs remis en marche après une coupure, démarrage automatique.

## 5. Antennes et mât : une deuxième liste

La platine est sur un côté de la monture, donc le montage habituel, une antenne de chaque côté sur l'axe d'élévation, est impossible. Le support proposé n'utilise que des pièces du commerce. **Il est équilibré sans contrepoids,** et en azimut-élévation le poids ne fatigue aucun des deux moteurs.

| | Paire légère : Diamond A144S5R + A430S10R2 | Meilleure paire : WiMo X-Quad 2 m + 70 cm |
|---|---|---|
| Sur la platine | 3,3 kg | 6,2 kg |
| Polarisation | linéaire | circulaire |
| Antennes et coaxial | 155 € | 640 € |
| Support | 88 € | 105 € |
| Tête et mât de 2,5 m | 72 € | 72 € |
| **Total, sans le port** | **environ 315 €** | **environ 815 €** |

Une seule pièce est à faire soi-même : [une plaque de 100 × 100 × 8 mm](weather-kit/mast_plate.step) en aluminium, à la perceuse à colonne. Elle reste sous la monture et reçoit la queue d'aronde actuelle pour l'astronomie. Il faut ajouter la terre du mât : à voir avec un électricien.

## 6. Vent, chaleur, froid

- **Vent habituel (30 km/h) :** environ 6 % du couple des moteurs.
- **Rafales de 90 km/h :** 17 N·m en azimut et 15 en élévation avec la paire légère, 14 et 20 avec les X-Quad, pour 28,9 disponibles. Sur le papier, la monture tient, **moteurs allumés et antennes équilibrées.** Le couple des moteurs n'a jamais été mesuré.
- **Courant coupé :** l'azimut tient jusqu'à 97 km/h avec son frein. L'élévation n'a pas de frein : elle peut glisser à partir de 55 à 60 km/h dans l'estimation basse. Les antennes ne heurtent alors rien, mais la position est perdue. Quand le courant revient, les moteurs restent coupés jusqu'à une commande.
- **La monture reste donc sous tension :** environ 5 W, 50 kWh par an. Cela garde aussi la boîte sèche. Ne pas utiliser Park avec les antennes : cette commande coupe les moteurs.
- **Plein soleil, 35 °C :** environ 52 °C sur la boîte avec un capot blanc neuf, contre 62 °C sans capot. **Le blanc est obligatoire :** noir, le capot dépasserait 80 °C.
- **Froid :** sous tension, l'électronique devrait tenir. La graisse des réducteurs par grand froid n'est pas connue : sous 0 °C, préchauffer et tourner à demi-vitesse. Un démarrage à froid sous 0 °C sort des limites du processeur. Pas de mouvement sous une pluie verglaçante.
- **Orage :** rien ne résiste à un coup direct. Il faut débrancher à la maison le 12 V, le coaxial et le réseau. L'élévation n'est alors plus tenue : si le vent est annoncé aussi, démonter ou attacher les antennes.
- **Pas pour** le jet d'eau, l'air salin ni la neige poudreuse.

## 7. Compatibilité

| Avec | |
|---|---|
| Les réglages du kit Silence | Pour l'astronomie seulement : 1,25°/s, trop lent pour les satellites |
| Polar Base Light | Oui en 3D, avec le pied d'origine A11 |
| Kit Alimentation (PW-01) | Non : le parapluie n'entre pas, et ce kit limite l'azimut à ±180° |
| Kit Platine (SD-01) | Pas encore : trois pièces seraient à redessiner |
| Kit Home | Pas encore : il demande les deux kits ci-dessus |
| Kit Contrepoids | Non : sa plaque prend la place du capot |

## 8. À mesurer sur ta monture avant d'imprimer

Une soirée. Platine en place pour la première mesure et pour l'effort sur DEC, puis démontée.

| Mesure | Outil | Valeur dans la 3D |
|---|---|---|
| Entre le châssis et la platine, 4 points | pied à coulisse | 8,5 mm |
| Bague de sortie du réducteur DEC | pied à coulisse | 64,0 mm |
| Têtes des dix vis M3 autour : hauteur | pied à coulisse | 1,65 mm |
| **Face du châssis autour de DEC, où la lèvre du joint frotte** | œil, doigt, réglet | plane et lisse. Si elle est sablée, il faut la polir ou coller une bague fine |
| Haut de la barre de la poignée, au-dessus de la plaque | pied à coulisse | 33 mm. La tige passe 0,5 mm sous la barre |
| **Effort pour faire tourner DEC, courant coupé** | peson à 0,5 m de l'axe | entre 14 et 68 N. **C'est la mesure la plus utile** |
| Courant réel sous 12 V | ampèremètre | environ 1,2 A en mouvement |

## 9. Ordre des essais

1. Les mesures ci-dessus.
2. Imprimer WX-02, WX-05 et les cales, acheter le joint : montage à blanc sur DEC. **Moins de 40 € hors port, et cela décide de tout le reste.**
3. Un capot d'essai en PLA, à l'intérieur : passage des axes, montage.
4. Le firmware, les deux réparations connues des cartes (résistance de PCB05, broches 3 et 4 de U11), le vernis.
5. Les pièces en ASA, le mastic, 24 h de séchage.
6. **La douche :** cartes sorties, papier pesé avant et après, droite puis inclinée, 5 min par position. Il faut 0 g.
7. Un mois dehors sans antenne, sous tension, avec un enregistreur d'humidité.
8. Le frein, puis les antennes par vent faible. Écouter aussi le bruit radio de la monture sur 145 et 435 MHz, et émettre à faible puissance : le capot en plastique ne protège pas les cartes des ondes.

**Entretien ensuite :** les 28 vis du châssis après la première nuit, puis une fois par an avec les cordons de mastic. La graisse de l'axe AD deux fois la première année, puis une fois par an.

## 10. Ce qu'on peut dire aux radioamateurs

- **Aujourd'hui :** « A telescope mount, and a kit designed to leave it in the rain and follow satellites with light Yagis. The kit is not built, not tested. »
- **Après la douche :** « Splash-tested at home », avec les grammes trouvés.
- **Jamais :** « waterproof » ni un indice IP. Ce n'est pas non plus un remplaçant du Yaesu, qui a 2 à 5 fois plus de couple.

**Ce qu'aucun rotor du marché vu dans l'étude ne propose :** une seule machine pour le télescope et les antennes, ouverte et réparable, assez précise pour des antennes plus pointues. Pour comparer, avec des prix lus en boutique ou vus dans un extrait de recherche fin décembre : Yaesu G-5500DC 949 à 990 €, plus 569 € d'interface ; SPID RAS 1240 € ; Discovery Drive 799 $ ; SatNOGS v3 à construire, 300 à 400 $. Une HEMY v2.0 coûte 820 à 850 $ de pièces, environ 1000 $ si on n'en fait qu'une, plus le kit.

**Point faible à dire franchement :** pour des satellites seulement, un SatNOGS ou un Discovery Drive coûte moins cher. HEMY est intéressante pour celui qui veut les deux usages.

## 11. Fichiers

| | |
|---|---|
| Kit : pièces à imprimer (STEP, STL), images | [`upgrades/weather`](../upgrades/weather/README.md) |
| Monture complète avec le kit, FreeCAD | `freecad/HEMY v2.0 mount with the Weather kit - NOT BUILT.FCStd` |
| Script des pièces, ordre de montage en 14 étapes, règles | [`freecad/tools/kit_weather.py`](../freecad/tools/kit_weather.py) |
| Études détaillées, calculs, prototype du programme | [`engineering/weather-kit`](weather-kit/README.md) |
