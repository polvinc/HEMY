# Kit Contrepoids – deux fois moins de couple en AD

*[In English](../../../../upgrades/counterweight/README.md) · [Tous les kits](../README.fr.md)*

Ce kit met un contrepoids de 5 kg au plus du côté opposé au télescope. Une plaque usinée se visse par l'extérieur sur la plaque inférieure (A06), qui reste en place. Une barre de 20 mm, à acheter, se visse dans cette plaque. Deux colliers et la molette du contrepoids le tiennent sur la barre.

<img src="../../../../upgrades/counterweight/pictures/counterweight.png" width="760" alt="Vue 3D de la monture avec le kit contrepoids : une plaque jaune sur la plaque inférieure, une barre grise vissée en son centre, un contrepoids rond et noir avec sa molette, et un collier contre la face extérieure du contrepoids">

*En jaune : la nouvelle plaque. En gris et en noir : la barre, les colliers et le contrepoids, à acheter. En bleu et en rouge : les kits Platine et Alimentation. Ce kit n'en a pas besoin.*

> [!IMPORTANT]
> **Conçu et calculé, jamais construit ni essayé.** Une plaque, quatre petites vis et une barre tiennent 5 kg en l'air, près de vos mains et de vos pieds. Avant d'utiliser ce kit, faites vérifier la conception et votre travail par une personne qualifiée.

> [!WARNING]
> **Ce kit n'augmente pas la charge que la monture peut porter.** La limite de la [page des kits](../README.fr.md) reste la première condition : **10,7 kg au plus à 48° de latitude, 9,8 kg à 43°**, tant que votre propre monture n'a pas réussi l'[essai du frein](../../../../hemy-v2.0/assembly.fr.md#etape-18). Ne montez jamais un télescope de plus de 15 kg : ce chiffre n'est lui-même qu'un objectif de conception. Si le contrepoids manque ou tombe, le frein AD doit encore tenir le télescope seul.

## Ce qu'il fait, et ce qu'il ne fait pas

| | Avec le kit Contrepoids |
|---|---|
| Axe AD | le couple du télescope est à peu près divisé par deux. Le moteur, le frein et le réducteur travaillent moins |
| Trépied | plus stable quand le tube est sur le côté, car le contrepoids est de l'autre côté |
| Axe DEC | **rien ne change.** Vous équilibrez toujours le tube en DEC, et l'axe DEC n'a toujours pas de frein |
| Autoguidage | aucune promesse : rien n'a été mesuré |
| Charge permise | **inchangée** |
| Masse sur le trépied | environ 1,2 kg de plus pour la plaque, la barre et les colliers, plus le contrepoids lui-même. Vérifiez ce que votre trépied et votre table équatoriale peuvent porter |

## Ce qui change

| | Monture v2.0 | Avec le kit Contrepoids |
|---|---|---|
| Plaque inférieure A06 | tenue par 2 vis M4x6 et 2 vis M3x5 | reste en place, sous la nouvelle plaque. 2 vis **M4x12** et 2 vis **M3x12** tiennent les deux |
| Prises et interrupteur | dans les ouvertures de A06 | à la même place, au fond d'une fenêtre de 66,5 × 18 mm, profonde de 14 mm. Le levier de l'interrupteur est à environ 13 mm sous la surface |
| Perçage dans la monture | – | aucun. Il faut peut-être agrandir un peu les quatre trous de A06 |
| Repère des fils non tordus du kit Alimentation | – | toujours visible : la plaque s'arrête à 5 mm au-dessus du dessous du châssis principal A |
| Derrière la monture | rien | une barre de 230 mm et un contrepoids qui tournent avec l'axe AD. Ils balaient un cercle de **33 cm** de rayon |

### Marges calculées

Une marge de 2 veut dire que le métal commencerait à se plier sous une charge deux fois plus grande. Ces marges ne concernent que la plaque.

| Charge | Marge de la plaque | Objectif |
|---|---|---|
| Usage normal : 5 kg, leur milieu à 18 cm du bossage, la face ronde en relief sur laquelle la barre s'appuie | 15,1 | 4 |
| Usage normal, une vis M4 perdue | 7,9 | 4 |
| Poussée de 300 N (environ 30 kg) au bout de la barre : quelqu'un s'appuie dessus | 2,0 | 2 |
| Même poussée, une vis M4 perdue | **environ 1 : la plaque peut commencer à se plier** | – |

La plaque n'est pas la pièce la plus faible. Toutes ces valeurs sont calculées, elles aussi :

- **La barre est la première pièce qui se plie.** Si elle est en inox 304 recuit, son col, la partie fine à côté du filetage, commence à se plier sous une poussée d'environ 210 à 245 N à son bout. C'est moins que les 300 N du tableau : quelqu'un qui s'appuie sur la barre peut la plier.
- **Mais les assemblages vissés du châssis peuvent glisser avant,** à partir d'environ 100 à 170 N (10 à 17 kg) au bout de la barre, et plus tôt si des vis sont mal serrées. D'après le calcul, rien ne casse, mais le châssis peut rester décalé, et l'alignement polaire est à refaire. Ces valeurs dépendent du frottement supposé : les vraies peuvent être environ deux fois plus petites ou plus grandes. Si l'on pousse de côté, l'axe AD peut tourner avant, dès environ 87 N.
- **Roulement du réducteur AD.** Avec un télescope de 10,7 kg, le contrepoids de 5 kg réduit le moment qui fait basculer ce roulement, d'environ 28 à 20 N·m, mais augmente la force totale, d'environ 140 à 200 N. Ce moment n'est pas le couple sur l'axe AD, dont la limite est donnée plus bas. Quelqu'un qui pousse avec 300 N au bout de la barre, dans le sens de l'axe AD, ajoute environ 90 N·m. La limite de ce réducteur n'est pas connue : 124 N·m est la valeur d'un modèle semblable. Il ne resterait presque pas de marge.
- **Vis.** Dans la poussée de 300 N, la vis M4 la plus chargée subit une traction de 652 N, et la vis M3 la plus chargée de 601 N. Dans des cubes d'angle en aluminium tendre, les filetages ont alors une marge d'environ 3,2 (M4) et 2,2 (M3) avec les vis les plus courtes que ce guide accepte.
- **Le serrage charge plus les filetages qu'une personne qui s'appuie.** Aux couples de ce guide, la marge des mêmes filetages n'est que d'environ 1,2 à 1,8 (M4) et 1,2 à 1,7 (M3). Elle dépend du frottement et de la longueur de la vis. Ne dépassez jamais ces couples.
- **Poser la monture brutalement est pire que s'appuyer dessus.** Avec le contrepoids en place, une chute de 1,3 cm seulement sur un sol dur peut charger la barre jusqu'à environ 800 N.

Donc : **ne soulevez jamais la monture par la barre, ne vous appuyez jamais dessus, et retirez le contrepoids avant de déplacer le trépied.**

**Faut-il des plaques latérales plus épaisses ?** Non. D'après deux calculs, passer de 3 à 5 mm ne réduirait la flexion du châssis que de 3 à 16 %, et ne soulagerait pas les vis. Mais ces plaques doivent toujours être là : sans elles, le châssis plierait au moins 8 fois plus. S'il manque une plaque latérale, ou une seule des [28 vis du châssis](../../../../hemy-v2.0/assembly.fr.md#vis-du-chassis), ne montez **ni télescope ni contrepoids**.

<a name="mon-telescope"></a>

## Est-ce pour mon télescope ?

<a name="conditions"></a>

### Trois conditions d'abord

Le télescope doit remplir les trois **sans** le contrepoids.

1. **La limite de masse de la page des kits :** 10,7 kg au plus à 48°, 9,8 kg à 43°, tant que votre monture n'a pas réussi l'essai du frein. Réussi veut dire que l'axe AD tient à 87 N dans les deux sens. Faites cet essai **sans le contrepoids et sans la barre** : ils fausseraient le résultat. Refaites-le après tout travail sur la courroie AD : elle porte aussi le frein. Entre 43 et 48°, prenez 9,8 kg. Au-delà de 48°, restez à 10,7 kg. Plus près de l'équateur, prenez moins : le même calcul donne 9,3 kg à 40° et 8,2 kg à 30°.
2. **Le télescope seul reste en dessous de 20 N·m.** Vous le calculez plus bas. Un essai du frein réussi supprime la condition 1. **Il ne supprime jamais celle-ci.**
3. **Jamais plus de 15 kg,** quoi que dise le calcul.

### La règle

Masses en kg, distances en cm.

1. [Équilibrez le tube en DEC](../../../../hemy-v2.0/assembly.fr.md#equilibrage).
2. Pesez le télescope tel que vous l'utilisez : caméra, chercheur, anneaux et queue d'aronde compris.
3. Mesurez la hauteur de son centre de gravité au-dessus de la platine, à partir de la face où repose la queue d'aronde. Sur une lunette, il est à peu près à la hauteur de l'axe du tube, un peu plus haut s'il y a du matériel dessus. En cas de doute, prenez le plus grand chiffre : 1 cm change le résultat.
4. Calculez **T = masse du télescope × (hauteur + 7,85) + 7**. Avec la nouvelle platine, prenez 8,05 au lieu de 7,85.
5. Multipliez T par le facteur de votre latitude : c'est le couple du télescope seul, en N·m. Il doit rester en dessous de 20. Si votre latitude est entre deux lignes, prenez la ligne la plus proche de l'équateur.

   | Latitude, nord ou sud | Facteur | T le plus grand permis |
   |---|---|---|
   | 0° | 0,0981 | 203 |
   | 30° | 0,0850 | 235 |
   | 40° | 0,0751 | 266 |
   | 43° | 0,0717 | 278 |
   | 45° | 0,0694 | 288 |
   | 48° | 0,0656 | 304 |
   | 60° | 0,0491 | 407 |

6. Calculez **C = contrepoids × distance + 14**. La distance va de l'axe AD au milieu du contrepoids. **Visez C = la moitié de T. Ne laissez jamais C dépasser T :** le contrepoids deviendrait alors le côté lourd.
7. Sur la monture, vous ne pouvez pas mesurer depuis l'axe AD. Mesurez depuis le **bossage**, la face ronde en relief de la plaque, sur laquelle la barre s'appuie. Il est à 7 cm de l'axe AD. Donc : distance depuis le bossage = (T ÷ 2 − 14) ÷ contrepoids − 7.
8. Multipliez T − C par le même facteur : c'est le couple qui reste avec le contrepoids.

### Exemple : 9 kg, 12 cm, 45° de latitude

| Étape | Calcul | Résultat |
|---|---|---|
| Limite de masse | 9 kg, pour 9,8 kg permis | permis |
| T | 9 × (12 + 7,85) + 7 | 186 |
| Télescope seul | 186 × 0,0694 | 12,9 N·m, en dessous de 20 : permis |
| Objectif pour C | 186 ÷ 2 | 93 |
| Distance à l'axe AD, avec 3,5 kg | (93 − 14) ÷ 3,5 | 22,6 cm |
| Distance depuis le bossage | 22,6 − 7 | **15,6 cm**, jusqu'au milieu du contrepoids |
| Couple avec le contrepoids | C = 3,5 × 22,6 + 14 = 93,1, puis (186 − 93,1) × 0,0694 | 6,4 N·m, deux fois moins |

### Où peut se placer le contrepoids

Mesurez toujours depuis le bossage :

- face proche du contrepoids : **42 mm au moins**. Plus près, il écraserait les fiches ;
- milieu du contrepoids : **180 mm au plus** ;
- avec un contrepoids large, laissez aussi la place du collier extérieur. Sur une barre de 230 mm, le milieu peut être à 215 mm moins la moitié de la largeur du contrepoids, au plus.

**Télescopes légers :** si T est en dessous de 160, un contrepoids de 5 kg est trop lourd, même aussi près que possible. Prenez 2 à 3 kg, ou pas de contrepoids du tout.

### Positions pour quelques télescopes

Calculées pour la platine v2.0 et un contrepoids de 40 mm de large, arrondies à 0,5 cm. Les hauteurs sont des exemples : mesurez la vôtre. Les couples du télescope seul concordent avec le [modèle de la monture](../../../../engineering/hemy_model.py).

| Télescope équipé | Hauteur du centre de gravité | T | Télescope seul à 43° / 45° / 48° | Permis ? | Contrepoids, et son milieu depuis le bossage | Avec le contrepoids, à 45° |
|---|---|---|---|---|---|---|
| Petite lunette, 5 kg | 8 cm | 86 | 6,2 / 6,0 / 5,7 N·m | Oui, mais le kit apporte peu | 2 kg à 7,5 cm, ou aucun | 3,0 N·m |
| Lunette de 80 mm, 7 kg | 10 cm | 132 | 9,5 / 9,2 / 8,7 N·m | Oui, mais le kit apporte peu | 3 kg à 10,5 cm, ou aucun | 4,5 N·m |
| Lunette de 100 mm, 9 kg | 12 cm | 186 | 13,3 / 12,9 / 12,2 N·m | Oui | 3,5 kg à 15,5 cm, ou 5 kg à 9 cm | 6,4 N·m |
| Lunette de 100 mm, 9 kg | 15 cm | 213 | 15,3 / 14,8 / 14,0 N·m | Oui | 5 kg à 11,5 cm | 7,4 N·m |
| Lunette de 100 mm, 10 kg | 12 cm | 206 | 14,7 / 14,3 / 13,5 N·m | À 48° : oui. À 43 et 45° : **seulement après un essai du frein réussi** | 5 kg à 11 cm | 7,0 N·m |
| Lunette de 100 mm, 11 kg | 12 cm | 225 | 16,2 / 15,6 / 14,8 N·m | **Seulement après un essai du frein réussi** | 5 kg à 12,5 cm | 7,9 N·m |
| Lunette de 100 mm, 12 kg | 12 cm | 245 | 17,6 / 17,0 / 16,1 N·m | **Seulement après un essai du frein réussi** | 5 kg à 14,5 cm | 8,6 N·m |
| Lunette de 100 mm, 13 kg | 12 cm | 265 | 19,0 / 18,4 / 17,4 N·m | **Seulement après un essai du frein réussi**, et près de la limite | 5 kg à 16,5 cm | 9,3 N·m |
| Lunette de 100 mm, 13 kg | 15 cm | 304 | **21,8 / 21,1 / 20,0 N·m** | **NON** | – | – |
| Lunette de 100 mm, 13 kg | 18 cm | 343 | **24,6 / 23,8 / 22,5 N·m** | **NON** | – | – |
| Tout télescope de 15 kg | 18 cm | 395 | **28,3 / 27,4 / 25,9 N·m** | **NON** | – | – |

> [!WARNING]
> **Ne vous laissez pas tromper par le couple avec le contrepoids.** Pour les trois dernières lignes, 5 kg à 18 cm ramèneraient le couple entre 11 et 18 N·m à 45°. Cela paraît bon, mais ce n'est **pas permis** : le télescope seul est trop lourd pour le frein.
> À 48°, la lunette de 13 kg dont le centre de gravité est à 15 cm est juste à la limite de 20 N·m. Une erreur de 1 cm sur cette hauteur suffit à la dépasser : considérez qu'elle n'est pas permise.
> Plus près de l'équateur, le couple est plus élevé. La lunette de 13 kg dont le centre de gravité est à 12 cm donne 22,5 N·m à 30° de latitude : elle n'y est pas permise.

## Avant de commander

**Ne commandez rien avant d'avoir fait ces cinq contrôles.**

1. Votre télescope remplit les [trois conditions](#conditions), et vous connaissez le contrepoids qu'il vous faut et sa position.
2. Il y a la place pour la barre et le contrepoids : voir [Volume à laisser libre](#volume).
3. Sans télescope sur la monture, regardez les douze vis M4 des deux châssis principaux. Sortez une vis à la fois, mesurez-la et remettez-la : 1,0 N·m au plus pour une M4x10.
   - Les six sous le châssis principal A doivent être des **M4x10, chacune avec une rondelle M4 de 0,8 mm sous sa tête**, comme à l'[étape 2 du guide de montage](../../../../hemy-v2.0/assembly.fr.md#etape-2). Sans cette rondelle, le bout de la vis touche les autres vis du cube.
   - Les six du châssis principal B doivent être des **M4x10 sans rondelle** : [comment les atteindre](#vis-chassis-b).
   - Une M4x8 n'a que 2 à 3 mm de filetage dans son cube : remettez-la à la main, sans forcer. Achetez une M4x10 neuve pour chaque M4x8, et les rondelles qui manquent. Mettez-les avant de remonter un télescope.
4. Mesurez vos fiches. D'après le modèle 3D, la fenêtre accepte :

   | Fiche | Taille maximale | Remarque |
   |---|---|---|
   | USB-C, droite | 12,35 × 6,5 mm | une fiche coudée ne passe probablement pas |
   | Raquette, jack de 3,5 mm | 11 mm de diamètre | une fiche de 11 mm ne passe qu'à 0,3 mm de la fiche USB-C : une plus fine est préférable |
   | Alimentation, jack 5,5 × 2,1 mm | 14 mm de diamètre | à côté d'une fiche de 10 mm, il reste 21,4 mm pour votre doigt sur l'interrupteur. À côté d'une fiche de 14 mm, 19,4 mm, et cette fiche passe à moins de 1 mm de l'interrupteur |

5. Si vous le pouvez, imprimez d'abord la plaque en plastique, à partir de son [fichier STEP](../../../../upgrades/counterweight/step/CW-01%20Counterweight%20plate.step). Tenez-la contre la plaque inférieure, puis essayez vos fiches et l'interrupteur. **La plaque imprimée ne doit jamais porter un contrepoids.**

<img src="../../../../upgrades/counterweight/pictures/window.png" width="640" alt="Vue de face de la plaque jaune sans la barre. Dans la fenêtre, de gauche à droite : fiche USB-C en blanc, fiche de 3,5 mm en bleu, fiche d'alimentation en vert, puis l'interrupteur. En dessous : le bossage rond avec son trou taraudé, puis le texte gravé">

*La fenêtre avec des fiches de la taille maximale. En blanc : USB-C. En bleu : raquette. En vert : alimentation. L'interrupteur est à droite.*

## Commander les pièces

### Pièce usinée

| Pièce | Quantité | Matière | Fichiers |
|---|---|---|---|
| Plaque contrepoids | 1 | 6061-T6, 116 × 117 × 18 mm, environ 450 g. Brute d'usinage, ou anodisée avec son filetage M12 bouché | **[Plan pour l'atelier, en anglais](../../../../upgrades/counterweight/drawings/CW-01%20Counterweight%20plate.pdf)**, [STEP](../../../../upgrades/counterweight/step/CW-01%20Counterweight%20plate.step), [STEP sans texte](../../../../upgrades/counterweight/step/CW-01%20Counterweight%20plate,%20without%20text.step) |

Le [kit complet](../../../../upgrades/counterweight/step/Counterweight%20kit,%20complete.step) s'y trouve aussi, avec chaque pièce à sa place.

**Envoyez toujours le plan avec le fichier STEP :** un fichier STEP ne dit pas quel trou est taraudé. Les deux décrivent la même pièce, même si le plan donne un autre nom au fichier STEP. Demandez à l'atelier de confirmer ces points :

- **un seul** trou est taraudé, celui du milieu : M12 × 1,75, fraisé après le chanfrein d'entrée, avec au moins 13,5 mm de filet complet ;
- le fond de ce trou est **plat**, à 15,2 mm sous la face du bossage (+0/−0,2 mm). Un foret ordinaire, à pointe, irait trop loin : il doit rester au moins 1,8 mm de métal ;
- les quatre autres trous sont lisses. Les têtes de leurs vis s'appuient à **6,4 mm** (M4) et **7,0 mm** (M3) de la face des appuis, à ±0,1 mm. Ces deux profondeurs règlent la longueur de vis qui entre dans la monture ;
- les quatre appuis du dos sont dans un même plan, à 0,05 mm près, avec un congé de 0,7 mm à leur pied. N'acceptez pas un congé plus petit ;
- le texte est gravé à 0,4 mm de profondeur, ou marqué au laser. Pour le laser, envoyez le fichier STEP sans texte.

Le texte est en anglais, pour les constructeurs de tous les pays :

| Sur la plaque | Ce que cela veut dire |
|---|---|
| `MAX 5 kg` | jamais de contrepoids plus lourd |
| `CENTRE 180 mm FROM BOSS` | milieu du contrepoids à 180 mm du bossage, au plus |
| `BAR M12 x 1.75, STUD 10-14 mm` | le seul filetage qui convient, et la longueur du bout fileté |
| `OUTER COLLAR ALWAYS` | jamais sans le collier extérieur |
| `DO NOT LIFT OR LEAN` | ne pas soulever la monture par la barre, ne pas s'appuyer dessus |
| `TELESCOPE LAST ON, FIRST OFF` | le télescope se monte en dernier et se retire en premier |

### Pièces à acheter

| Pièce | Quantité | Ce qu'il faut vérifier |
|---|---|---|
| Barre de contrepoids, 20 mm de diamètre, 230 mm de long sans son bout fileté | 1 | Filetage **M12 × 1,75**, épaulement plat, bout fileté de **10 à 14 mm**. Il existe aussi des barres en M12 × 1,25 et en M12 × 1,5 : elles ne conviennent pas |
| Rondelle M12 en acier, épaisse de 2,5 mm | 1 | seulement si le bout fileté mesure plus de 14 mm, jusqu'à 16 mm |
| Collier d'arbre DIN 705 A20 : 20 × 32 × 14 mm, avec une vis sans tête M6x8 | 2 | un de chaque côté du contrepoids |
| Contrepoids vendu pour 5 kg ou moins | 1 | **vrai alésage de 20 mm** : les mêmes modèles existent aussi en 18 et 25 mm. 150 mm de diamètre au plus, 30 à 80 mm de large, avec une molette de serrage |
| Bouchon pour le bout de la barre | 1 | si votre barre peut en recevoir un |
| Vis à tête cylindrique **M4x12**, ISO 4762, classe 8.8 ou plus | 2, achetez-en environ 10 | vous choisissez en mesurant |
| Vis à tête cylindrique **M3x12**, ISO 4762, classe 8.8 ou plus | 2, achetez-en environ 10 | de même |
| Vis à tête bombée **M4x10** | 12 au plus | seulement à la place des M4x8 des deux châssis : voir [Avant de commander](#avant-de-commander) |
| Rondelle M4, épaisse de **0,8 mm** | 6 au plus | seulement celles qui manquent sous la tête des six M4x10 du châssis principal A |
| Cube d'angle C10, 12 mm, M4 | 1 de rechange | pour essayer les filetages. Même vendeur que ceux de la monture |
| Cube d'angle C09, 10 × 10 × 6 mm, M3 | 1 de rechange | de même |
| Frein-filet moyen, graisse, feutre peinture | – | |
| Étiquette pour la plaque supérieure (A05, le côté de la poignée) | 1 | les mêmes lignes que sur la plaque, plus `PAYLOAD NOT INCREASED` (charge non augmentée). En position home, la plaque regarde vers le bas et personne ne voit son texte |

La barre ZWO BC230 a le bon diamètre et la bonne longueur. Un propriétaire a mesuré 12 mm sur son bout fileté. Le fabricant ne donne pas cette valeur : **mesurez la vôtre.** Une barre avec un bout en M12 et un bout en M16 peut aussi convenir. Pour la TS-Optics G25M12, le texte et la photo de la boutique ne concordent pas sur le bout fileté : demandez avant d'acheter.

Un contrepoids « de 5 kg » pèse souvent 5,1 kg. C'est accepté, jusqu'à **5,2 kg** sur votre balance.

### Outils

- Clés Allen de 2 ; 2,5 et 3 mm.
- Un tournevis dynamométrique de 0,3 à 1,3 N·m, avec des embouts de 2 ; 2,5 et 3 mm. L'embout de 2,5 mm doit être long : au moins 45 mm hors du manche, 8 mm de diamètre au plus, pour passer à côté de la platine. Un embout de 75 à 100 mm convient. Son bout doit être plus fin, 6 mm de diamètre au plus sur 5 mm de long : le logement des vis M3 ne fait que 6,2 mm de large.
- Une clé à sangle, un pèse-bagages, une sangle pour l'essai de traction, une balance pour peser le télescope et le contrepoids.
- Un pied à coulisse avec sa tige de profondeur, une règle de 30 cm, une cale de 0,4 mm, un écrou M12, un aimant.
- Un crochet en plastique, une perceuse avec des forets de 3,2 et 4,3 mm, un outil à ébavurer, une lime fine.
- Un petit étau ou une pince pour tenir un cube de rechange. Des vis ou deux serre-joints solides pour fixer votre table équatoriale à un établi.

<a name="pieces-recues"></a>

## Contrôler les pièces reçues

1. **Plaque :** posez son dos sur une vitre. Elle ne doit pas basculer sur ses quatre appuis.
2. **Filetage de la barre :** vissez dessus un écrou M12 ordinaire, à la main. Il doit tourner librement sur toute la longueur. S'il se bloque, le pas n'est pas le bon : n'utilisez pas cette barre.
3. **Bout fileté de la barre :** mesurez-le à partir de l'épaulement.
   - De 10 à 14 mm : bon.
   - Plus de 14 mm, jusqu'à 16 mm : mettez **une seule** rondelle M12 en acier, épaisse de 2,5 mm, sous l'épaulement, pour que 14 mm au plus entrent dans la plaque.
   - Moins de 10 mm, ou plus de 16 mm : n'utilisez pas cette barre. N'empilez jamais de rondelles. Un bout fileté trop long pousse sur le fond du trou, où il ne reste qu'environ 2 mm de métal.
4. **Contrepoids :** posez-le sur la balance, 5,2 kg au plus. Il doit glisser sur la barre sans jeu visible.
5. **Clé à sangle :** essayez-la sur la barre. Si elle glisse sur l'acier lisse, vous ne pourrez pas serrer la barre : trouvez-en une autre avant de continuer.

<a name="montage"></a>

## Monter le kit sur la monture

Suivez les [règles pour tous les kits](../README.fr.md#regles).

<a name="vis-chassis-b"></a>

### Contrôler les six vis du châssis principal B

Ces six M4x10 sont à l'extérieur du châssis principal B, derrière la platine. D'après le calcul, elles sont parmi les vis les plus chargées du châssis. Contrôlez-les maintenant : à partir de l'étape 1, la monture est couchée sur sa platine, qui les cache.

- **a.** Retirez le télescope : l'axe DEC n'a pas de frein. Pas de contrepoids non plus. Laissez la monture sur son trépied, en position home.
- **b.** Avec la nouvelle platine, entourez l'embout de 2,5 mm de ruban isolant : à 90°, il passe à 5 mm du tiroir des connecteurs, où arrive le 12 V.
- **c.** Allumez la monture, attendez que la date et l'heure soient connues, puis lancez le suivi : les moteurs tiennent alors les deux axes.
- **d.** Placez-vous derrière la monture, du côté de son pied. Avec les boutons de direction, tournez l'axe DEC jusqu'à la position du tableau. Les angles partent de la position home. « À droite » veut dire que l'avant de la platine, du côté de la poignée, pointe à droite.

  | Platine | Position de l'axe DEC | Vis que vous atteignez |
  |---|---|---|
  | v2.0 | **45°** (38 à 51°), les molettes vers la poignée | les six |
  | Kit Platine | **45° à droite** (32 à 57°) | celle de gauche, du côté de la poignée |
  | Kit Platine | **90°** (86 à 94°), les molettes vers la poignée | les quatre le long du châssis principal A |
  | Kit Platine | **45° à gauche** (32 à 57°) | celle de droite, du côté de la poignée |

  Ces angles sont lus dans le modèle 3D. Si une tête reste derrière le bord de la platine, corrigez avec les boutons. N'entrez jamais la clé de travers.
- **e.** Attendez que l'axe s'arrête. **La première fois, sortez chacune de ces vis, une à la fois, et mesurez-la : ce doit être une M4x10.** Une M4x8 n'a là que 2 mm de filetage : ne la serrez pas à 1,0 N·m, remplacez-la par une M4x10. Contrôlez ensuite les vis à **1,0 N·m**, comme l'explique le [tableau des 28 vis](../../../../hemy-v2.0/assembly.fr.md#vis-du-chassis). **Personne ne touche aux commandes tant qu'un outil ou un doigt est derrière la platine.** Comptez les têtes : il doit y en avoir six, bien à plat.
- **f.** Ramenez l'axe DEC en position home avec les boutons.
- **g. Seulement avec le kit Alimentation :** une des six vis sous le châssis principal A est cachée par le petit boîtier du fusible F3. Si vous ne l'avez pas contrôlée en montant la nouvelle bride, tournez l'axe AD de 60 à 90° avec les boutons, pour que la platine penche **à droite**. Débranchez l'alimentation et les câbles, retirez la monture du trépied et contrôlez cette vis à 1,0 N·m. Remettez la monture sur le trépied et rebranchez-la. Ramenez ensuite l'axe AD en position home : étapes 3 à 6 de [Allumer](#allumer).

### Ouvrir la monture

1. Amenez la monture en position home avec les moteurs : platine en haut, sa rainure parallèle à l'axe AD. Retirez le télescope. Débranchez l'alimentation, puis les câbles USB. Couchez la monture sur une surface souple, posée sur sa platine, **la plaque inférieure vers le haut**.
2. Retirez les quatre vis de la plaque inférieure A06 : 2 M4x6 et 2 M3x5. **Gardez-les :** il vous les faudra si vous retirez le kit.
3. Soulevez A06 par le bord d'une de ses ouvertures, avec le crochet en plastique. **Pas d'outil en métal :** avec le kit Alimentation, la carte à fusibles est juste derrière.

### Préparer les vis, A06 hors de la monture

<img src="../../../../upgrades/counterweight/pictures/screws.png" width="560" alt="Coupe à travers la plaque jaune et la plaque inférieure. En haut, une vis M3 dans son petit cube d'angle. En bas, une vis M4 dans son cube plus gros, juste au-dessus du bout d'une autre vis qui vient par-dessous, à travers le châssis principal A">

*Coupe à travers une vis M3, en haut, et une vis M4, en bas. En jaune : la nouvelle plaque. Plaque grise et mince : A06. La vis qui vient par-dessous est la M4x10 du châssis principal A : une M4 qui dépasse de 4,0 mm derrière A06 bute dessus.*

4. Contrôlez les quatre trous de A06. Chaque vis neuve doit tomber à travers son trou par son propre poids. Sinon, agrandissez le trou à 4,3 mm (M4) ou à 3,2 mm (M3). Enlevez ensuite les bavures sur les deux faces, et tous les copeaux de métal.
5. Choisissez les vis en mesurant. Tenez la plaque et A06 ensemble, enfoncez une vis à fond, et mesurez ce qui dépasse **derrière A06** :

   | Vis | Derrière A06 | Sur la plaque seule, depuis la face des appuis |
   |---|---|---|
   | M4x12 | **3,3 à 3,8 mm** | 5,3 à 5,8 mm |
   | M3x12 | **2,8 à 3,2 mm** | 4,8 à 5,2 mm |

   La dernière colonne ne vaut que pour une plaque A06 d'exactement 2,0 mm. **Trop longue :** la vis s'arrête sur une autre vis dans le cube. Elle paraît serrée mais ne serre rien. Raccourcissez-la. **Trop courte :** le filetage peut s'arracher. Prenez une autre vis. Dans ces limites, préférez les vis les plus longues : le filetage tient mieux.

   Pour chaque vis, notez aussi à quelle profondeur est sa tête sous la face avant de la plaque. Posez la tige de profondeur sur le bord de la tête, pas dans son creux. **Gardez chaque vis pour son trou :** cette profondeur vous servira à l'étape 10.
6. Essayez les filetages sur les cubes d'angle **de rechange**, jamais sur ceux de la monture. Tenez la plaque et A06 ensemble, et passez une vis que vous avez choisie à travers les deux, dans le cube de rechange, tenu dans un petit étau ou avec une pince. Serrez-la trois fois, à **1,3 N·m pour la M4** et **0,65 N·m pour la M3**. Si un filetage devient mou, ne montez pas le kit sur des cubes de cette sorte : remettez A06 avec ses anciennes vis. Un aimant vous dit si un cube est en acier.

### Contrôler les dix-huit autres vis

7. Chaque cube d'angle qui va tenir la plaque est lui-même tenu par deux autres vis. Les autres vis du châssis comptent aussi : si elles sont mal serrées, le châssis peut glisser. Contrôlez ces dix-huit vis avec le tournevis dynamométrique, sans jamais dépasser ces valeurs :

   | Vis | Où | Couple, au plus |
   |---|---|---|
   | 2 M4x10, chacune avec sa rondelle de 0,8 mm | sous le châssis principal A, du côté de A06 | 1,0 N·m |
   | 2 M4x6 | plaques latérales, à côté de A06, du côté du châssis principal A | 1,0 N·m |
   | 2 M3x5 (M3x6 sur certaines montures existantes) | plaques latérales, à côté de A06, du côté de la plaque supérieure | 0,5 N·m |
   | 2 M3x5 | plaque supérieure, à côté de A06 | **0,3 N·m** : elles ne tiennent que sur 2 mm de filetage |
   | 4 M4x10, chacune avec sa rondelle de 0,8 mm | sous le châssis principal A, du côté de la platine | 1,0 N·m |
   | 4 M4x6 | plaques latérales, du côté de la platine | 1,0 N·m |
   | 2 M4x6 | plaque supérieure, du côté de la platine | **0,7 N·m** : elles ne tiennent que sur 3 mm de filetage |

   Ces couples sont calculés, pas essayés. Si le tournevis n'atteint pas une vis, prenez une clé Allen ordinaire, son bras court dans la vis, avec les forces données sous le tableau des [28 vis du châssis](../../../../hemy-v2.0/assembly.fr.md#vis-du-chassis). Avec le kit Alimentation, une des quatre M4x10 du côté de la platine est cachée. Ne la contrôlez pas ici, mais monture fermée, comme au [point g](#vis-chassis-b).

   Si vos plaques latérales ont des vis M3x6, regardez leurs têtes : elles doivent être bien à plat. Sinon, le bout de la vis bute sur la vis de la plaque supérieure, dans le petit cube, et elle ne serre rien. Raccourcissez-la de 1 mm ou mettez une M3x5.

### Monter la plaque

8. **Avec le kit Alimentation ou Platine,** posez d'abord une bande de papier sur les fils, près de l'ouverture, et tenez A06 à sa place. Le papier doit encore glisser. Sinon, repliez le fil qui appuie. Remettez ensuite A06. Posez la plaque dessus, la fenêtre devant les prises. Mettez une goutte de frein-filet sur chaque vis, et engagez les quatre à la main, chacune dans son trou : les M4x12 du côté du châssis principal A, les M3x12 du côté de la plaque supérieure.
9. Serrez en croix, un peu à la fois : **1,0 N·m pour les M4x12, 0,5 N·m pour les M3x12. Pas plus.** Si une vis tourne sans se serrer, arrêtez : son filetage est abîmé. Remplacez le cube d'angle.
10. Mesurez de nouveau à quelle profondeur sont les têtes sous la face avant de la plaque. Vous devez retrouver la profondeur notée à l'étape 5, à 0,1 mm près : environ **3,6 mm** pour les M4, **4,0 mm** pour les M3. Une tête plus haute veut dire que la vis bute sur quelque chose : retirez-la et mesurez-la de nouveau.
11. Glissez la cale de 0,4 mm entre la plaque et les bords de la monture, tout autour. Elle doit passer partout, sauf aux quatre coins, où elle bute sur les appuis : c'est normal. La plaque ne doit toucher A06 que par ces quatre appuis.
12. L'alimentation toujours débranchée, enfoncez chaque fiche à fond et basculez l'interrupteur dans les deux sens. Retirez ensuite les fiches.

<a name="barre"></a>

### Monter la barre

> [!CAUTION]
> **Ne serrez et ne desserrez jamais la barre sur un trépied, ni aujourd'hui ni plus tard.** La traction, 75 N ou plus, peut le faire basculer. Retirez le télescope, puis le contrepoids, et débranchez l'alimentation. Posez la monture sur un établi ou au sol, et fixez-la ou faites-la tenir par une deuxième personne.

13. Fixez la monture à un établi. Le plus simple : posez-la sur sa table équatoriale, la base avec la pince Vixen, et fixez cette table au bord de l'établi avec des vis ou deux serre-joints solides. Orientez la table pour que la barre soit dans le vide. Ne mettez pas les serre-joints sur la monture elle-même.
14. Nettoyez le filetage de la barre et celui de la plaque, et mettez-y un peu de graisse. Vissez la barre à la main jusqu'à ce que son épaulement touche le bossage, ou la rondelle, **tout autour**. Si elle s'arrête avant, retirez-la et [mesurez son bout fileté](#pieces-recues) de nouveau.
15. Serrez la barre à **15 N·m, 18 N·m au plus**. Mettez la clé à sangle sur la barre, près du bossage. Accrochez le pèse-bagages **au manche de la clé, à 20 cm de l'axe de la barre**, et tirez à angle droit du manche jusqu'à lire **7,5 kg**, 9 kg au plus. Si quelqu'un tient la monture, c'est par son corps, pas par la platine. À la main, vous n'atteignez qu'environ 2 N·m, et la barre pourrait se desserrer.
16. Tracez un trait de peinture en travers de la barre et du bossage. Si un jour le trait est coupé, c'est que la barre a tourné.

## Contrôles, la monture sur un établi

<a name="traction"></a>

### Tirer sur la barre

> [!CAUTION]
> **Fixez solidement la monture à un établi, comme à l'étape 13. Ne faites jamais cet essai sur un trépied libre :** la traction peut le faire basculer, sur vous.

1. Faites cet essai seulement après avoir contrôlé les 28 vis du châssis. Attendez aussi que le frein-filet soit pris : suivez le temps indiqué sur le flacon, souvent 24 heures.
2. Pas de télescope, pas de contrepoids, alimentation débranchée. Personne à côté de la barre ni dessous.
3. Serrez un collier au bout de la barre. Passez une sangle autour de la barre, juste avant ce collier, pour qu'elle ne puisse pas glisser hors de la barre. Accrochez le pèse-bagages à l'autre bout de la sangle, et tirez de là.
4. Tirez **dans la direction de l'axe AD**, qui passe par le centre de la bride de base. Tirez lentement, jusqu'à **10 kg** affichés, jamais plus : d'abord en vous éloignant de la table équatoriale, puis vers elle.
5. Vous ne devez entendre aucun claquement, ni voir aucun jour sous l'épaulement de la barre ou aux coins de la plaque. Un claquement veut dire qu'un assemblage a bougé : contrôlez les 28 vis et recommencez l'essai.
6. Contrôlez de nouveau les 28 vis. Contrôler veut dire : régler le tournevis dynamométrique au même couple qu'avant et tourner dans le sens du serrage. La vis ne doit pas bouger.
   - D'abord les quatre vis de la plaque. Si l'une d'elles tourne, retirez-la, nettoyez-la, mettez du frein-filet neuf et resserrez-la.
   - Ensuite les douze vis des plaques latérales et de la plaque supérieure. Si l'une d'elles tourne, serrez-la à son couple et contrôlez les autres vis du même cube.
   - Puis les six du châssis principal B, [comme avant](#vis-chassis-b). Il faut rebrancher l'alimentation pour ce contrôle : débranchez-la de nouveau après. Avec le kit Alimentation, tournez d'abord l'axe AD comme au [point g](#vis-chassis-b) : en position home, une des vis du point suivant est cachée.
   - Enfin les six sous le châssis principal A, quand la monture quitte la table équatoriale. Avant, le tournevis dynamométrique n'a pas la place.
7. Resserrez la barre à 15 N·m : les pièces se tassent sous la première charge. Tracez un nouveau trait de peinture si l'ancien a bougé.

<a name="ordre"></a>

### Poser le contrepoids, toujours dans cet ordre

**Avant de toucher au contrepoids :**

- La monture doit déjà être là où la barre va tourner. Le [premier tour](#premier-tour) demande un cercle libre de 33 cm de rayon autour de l'axe AD. Si votre établi ne laisse pas cette place, posez la monture sur son trépied **maintenant**, installé comme dans [À chaque session](#session). **Ne portez jamais la monture avec le contrepoids :** s'il est déjà en place, retirez-le d'abord.
- Laissez l'alimentation débranchée du côté de la batterie ou de l'alimentation. Branchez les câbles dans la fenêtre, et mettez l'interrupteur de la monture sur marche. Une fois le contrepoids posé, votre main n'a presque plus de place.
- Attachez les câbles. Ceux qui entrent dans la fenêtre tournent avec la monture : attachez-les sur le côté de la monture, avec assez de longueur pour toute la course. Le câble d'alimentation du kit Alimentation ne tourne pas : attachez-le le long de la table équatoriale.
- Mettez à portée de main le collier extérieur, sa vis déjà desserrée, et la clé Allen. À deux, c'est plus facile.

En position home, la barre descend en pente. **Un contrepoids de 5 kg glisse et tombe tout seul.** Ne mettez jamais un pied dessous, et ne laissez personne le faire.

1. Glissez le **collier intérieur** sur la barre. Sa face extérieure doit être à : distance du milieu du contrepoids − la moitié de sa largeur. Exemple avec un contrepoids de 4 cm de large : 15,6 − 2 = 13,6 cm du bossage. Jamais moins de 4,2 cm. Marquez cette place sur la barre au feutre peinture, puis serrez le collier avec la clé Allen.
2. Glissez le **contrepoids** contre lui, et **continuez à le tenir**.
3. Tournez sa **molette** vers le côté de la poignée (plaque supérieure A05), à l'opposé de la bride de base, et serrez-la.
4. Glissez le **collier extérieur** contre le contrepoids, et serrez-le. Mettez le bouchon si vous en avez un.
5. Seulement maintenant, lâchez le contrepoids, lentement.

Serrez les vis sans tête des colliers à environ 4 N·m (valeur calculée) : fermement, avec une clé Allen normale. Contrôlez ensuite les distances depuis le bossage : 42 mm au moins jusqu'à la face proche, 180 mm au plus jusqu'au milieu.

<a name="retirer"></a>

### Retirer le contrepoids, toujours dans cet ordre

Le télescope est déjà retiré, et le courant est coupé du côté de l'alimentation.

1. Mettez une main sous le contrepoids. **Sa molette reste serrée.** Retirez le bouchon, puis le collier extérieur.
2. Tenez le contrepoids contre le collier intérieur. À deux, l'un de vous le tient à deux mains.
3. Desserrez la molette **en dernier**, puis faites glisser le contrepoids hors de la barre à deux mains.

<a name="allumer"></a>

### Allumer, toujours dans cet ordre

L'interrupteur de la monture est derrière le contrepoids, et le frein AD s'ouvre pendant environ 1,5 s à la mise sous tension. Vous allumez donc à l'autre bout du câble d'alimentation.

1. Avec un télescope, **tenez le tube maintenant, et jusqu'à la fin de cette liste** (sauf à l'étape 5) : l'axe DEC n'a pas de frein.
2. Laissez l'interrupteur de la monture sur marche. Allumez **du côté de la batterie ou de l'alimentation**, jamais avec une main derrière le contrepoids. Choisissez une alimentation qui a son propre interrupteur. Si la vôtre n'en a pas, branchez le câble à ce bout-là, mais seulement avec une alimentation de 12 V : voir « No capacitor at the input » dans les [défauts connus des cartes](../../../../hemy-v2.0/wiring.md#known-issues-of-the-boards) (en anglais).
3. Regardez la monture. La platine doit être en haut, sa rainure parallèle à l'axe AD. Avec le kit Alimentation, les deux traits de peinture doivent être l'un en face de l'autre. Le firmware ne voit pas un mouvement fait à la main ou pendant la mise sous tension.
4. Attendez que la date et l'heure soient connues : avant, la monture refuse de bouger.
5. Si un axe n'est pas à sa place, lancez le suivi : les moteurs tiennent alors les deux axes. **Lâchez le tube et la barre,** ramenez l'axe avec les boutons de direction, puis tenez de nouveau le tube.
6. Réinitialisez la position home : **Home (Reset)** sur la page web, ou `:hF#`. Cela coupe aussi les moteurs.
7. Lancez le suivi : c'est lui qui met les moteurs en marche. Alors seulement, vous pouvez lâcher le tube.

### Premier tour

Faites-le sans télescope, avec le contrepoids en place. Restez à côté de la monture pendant tout ce temps.

1. Monture en position home, câbles branchés et attachés. Placez la batterie ou l'alimentation hors d'un cercle de 33 cm de rayon autour de l'axe AD.
2. [Allumez, dans cet ordre](#allumer). Gardez ensuite une main sur la fiche d'alimentation, **du côté de la batterie ou de l'alimentation**. **Ne gardez jamais la main sur l'interrupteur de la monture :** il tourne avec elle, et il est face au contrepoids.
3. Tournez lentement l'axe AD avec les boutons de direction jusqu'à ce que la barre soit **horizontale** : c'est à 90° de la position home. Faites ensuite de même de l'autre côté. Rien ne doit toucher, et aucun câble ne doit tirer.
4. D'un des deux côtés, l'axe AD peut continuer jusqu'à environ 105° : la barre est alors à environ 10° au-dessus de l'horizontale. Nous ne savons pas encore de quel côté. Continuez lentement de chaque côté, et n'allez jamais plus loin.
5. **Il n'y a pas de butée mécanique.** Le firmware arrête peut-être l'axe AD tout seul près de ces angles, mais personne ne l'a essayé sur une monture, et avec un ancien firmware ses limites AD sont de ±360°. Ne comptez pas dessus. Si l'axe va plus loin, tirez la fiche.
6. Si vous avez tiré la fiche, restez hors du cercle de 33 cm quand vous la rebranchez : la barre peut retomber d'un coup. Reprenez ensuite à l'étape 3 de [Allumer](#allumer).
7. Revenez en position home, éteignez du côté de l'alimentation, puis [retirez le contrepoids](#retirer) : il ne doit pas rester sur la monture sans télescope.
8. Refaites ce premier tour à chaque nouvelle latitude : le contrepoids passe alors à un autre endroit au-dessus du trépied.

### Avant de monter un télescope

- [ ] Têtes des quatre vis à la profondeur notée, la cale de 0,4 mm passe partout sauf aux appuis
- [ ] Frein-filet pris, puis essai de traction fait sur un établi, dans les deux sens : aucun claquement, aucun jour
- [ ] Les [28 vis du châssis](../../../../hemy-v2.0/assembly.fr.md#vis-du-chassis) contrôlées et la barre resserrée après cet essai
- [ ] Trait de peinture en travers de la barre et du bossage
- [ ] Contrepoids entre deux colliers, distances mesurées depuis le bossage
- [ ] Premier tour fait : la barre, le contrepoids et les câbles passent partout
- [ ] Étiquette collée sur la plaque supérieure (A05)
- [ ] Télescope seul en dessous de 20 N·m, et limite de masse ou [essai du frein](../../../../hemy-v2.0/assembly.fr.md#etape-18) respectés

<a name="session"></a>

## À chaque session

**Installer**

1. Regardez la barre : trait de peinture en place, épaulement fermé tout autour. Si vous devez la monter ou la resserrer, faites-le maintenant, **avant** de poser la monture sur le trépied : voir [Déplacer et transporter la monture](#transport).
2. Mettez **une jambe du trépied vers le pôle**, sous le contrepoids : au nord dans l'hémisphère nord, au sud dans l'hémisphère sud. Accrochez un sac lourd au trépied. En dessous de 30° de latitude, ajoutez une rallonge de colonne : le contrepoids passe près de cette jambe.
3. Posez la monture sur le trépied, en position home, alimentation débranchée du côté de la batterie ou de l'alimentation. Si la monture n'est pas en position home, ramenez-la d'abord avec les moteurs, sans contrepoids ni télescope, puis débranchez de nouveau l'alimentation.
4. Branchez et attachez les câbles, puis posez le collier intérieur, le contrepoids et le collier extérieur, [dans cet ordre](#ordre).
5. Montez le télescope **en dernier**, juste après le contrepoids. [Équilibrez-le en DEC](../../../../hemy-v2.0/assembly.fr.md#equilibrage), courant coupé, puis revenez en position home.
6. **Tenez le tube.** Ensuite, allumez, réinitialisez la position home et lancez le suivi, [dans cet ordre](#allumer).
7. Ne lâchez le tube que lorsque le suivi fonctionne, et avant de lancer un goto. **Ensuite, pas de main sur la barre, le contrepoids ou la tête du trépied quand l'axe AD tourne.** Rien ne détecte un contact, et le moteur peut pousser avec environ 200 N au bout de la barre (valeur calculée). Avec le kit Home, la course du contrepoids doit aussi être libre avant chaque homing.

**Démonter**

1. Amenez la monture en position home avec les moteurs. **Tenez le tube,** puis éteignez du côté de l'alimentation : l'axe DEC n'a pas de frein. Ne retirez ni caméra ni accessoire avant le télescope : le tube ne serait plus équilibré.
2. Retirez le télescope **en premier**.
3. Retirez ensuite le contrepoids, [dans cet ordre](#retirer).
4. La barre peut rester sur la monture si celle-ci ne voyage pas. C'est mieux pour son filetage.

> [!CAUTION]
> **Ne laissez jamais la monture avec le contrepoids et sans le télescope.** Sur un trépied léger dont la jambe est du mauvais côté, une poussée de côté d'environ 7 N au bout de la barre peut suffire à le faire basculer. C'est moins que le poids de 1 kg (calculé, pour un trépied supposé).

**Après la première nuit,** retirez le télescope et le contrepoids, contrôlez les [28 vis du châssis](../../../../hemy-v2.0/assembly.fr.md#vis-du-chassis), celles de la plaque comprises, et resserrez la barre à 15 N·m, [jamais sur le trépied](#barre). Contrôlez de nouveau les 28 vis une fois par an.

<a name="panne"></a>

### Si le courant est coupé ou si les moteurs s'arrêtent

**Tenez tout de suite le tube :** l'axe DEC n'a pas de frein. Éteignez du côté de l'alimentation, pour que le courant ne revienne pas par surprise. Si la monture est en position home, démontez comme d'habitude.

**Si elle n'est pas en position home, n'agissez pas seul.** Un côté est plus lourd que l'autre, et le frein AD s'ouvre pendant environ 1,5 s quand le courant revient : la barre ou le tube peut basculer.

- **Le courant revient :** une personne tient le tube d'une main et la barre de l'autre, debout à côté de leur course, jamais dessous. L'autre personne allume du côté de l'alimentation. Continuez ensuite à l'étape 3 de [Allumer](#allumer).
- **Le courant ne revient pas, ou les moteurs ne marchent plus :** une personne tient le trépied et la barre. L'autre retire le télescope, puis tout de suite le contrepoids, [dans cet ordre](#retirer).

<a name="transport"></a>

## Déplacer et transporter la monture

- Retirez le **télescope**, puis le **contrepoids**, avant de déplacer le trépied ou de le reposer, **même d'un mètre**.
- Pour un trajet en voiture, retirez aussi la barre, [jamais sur le trépied](#barre).
- Ne soulevez jamais la monture par la barre.
- Chaque fois que vous remontez la barre, refaites les étapes 13 à 16 de [Monter la barre](#barre) **avant** de poser la monture sur le trépied. Sans établi, une deuxième personne tient la monture. Effacez l'ancien trait de peinture et tracez-en un nouveau. Après la première session, resserrez la barre à 15 N·m : les pièces se tassent.

**Après un choc, une chute, ou si quelqu'un s'est appuyé sur la barre,** suivez les étapes ci-dessous. Suivez-les aussi si la barre ou le contrepoids a touché quelque chose moteurs en marche : le moteur peut pousser avec environ 200 N, plus que ce qui peut faire glisser les assemblages.

1. Retirez le télescope, puis le contrepoids, [dans cet ordre](#retirer).
2. Remplacez une barre tordue.
3. Contrôlez les [28 vis du châssis](../../../../hemy-v2.0/assembly.fr.md#vis-du-chassis) et le jeu de l'axe AD. Vérifiez que toutes les plaques sont bien à plat.
4. S'il manque une vis, ou si un filetage est abîmé, ne montez **ni télescope ni contrepoids** avant la réparation.
5. Refaites l'alignement polaire.

<a name="ouvrir"></a>

## Ouvrir la monture plus tard

Pour changer le fusible F1 ou F2 (kit Alimentation), pour [contrôler les câbles](../README.fr.md#controle-cables) une fois par an, ou pour tout autre travail à l'intérieur, l'ordre est :

1. Si les moteurs marchent, amenez d'abord la monture en position home. **S'ils ne marchent plus et que la monture n'est pas en position home, n'agissez pas seul :** voir [Si le courant est coupé ou si les moteurs s'arrêtent](#panne).
2. Tenez le tube, car l'axe DEC n'a pas de frein. Éteignez, puis débranchez l'alimentation du côté de la batterie ou de l'alimentation.
3. Retirez le télescope, puis le contrepoids, [dans cet ordre](#retirer). Si les moteurs marchent, contrôlez maintenant les six vis du châssis principal B, [comme avant](#vis-chassis-b) : l'essai de traction, à la fin, le demande, et la platine les cachera. Débranchez ensuite de nouveau l'alimentation.
4. Débranchez tous les câbles de la monture. Retirez la monture du trépied et couchez-la sur une surface souple, posée sur sa platine, **la plaque vers le haut**. Une deuxième personne tient son corps pendant que vous retirez la barre.
5. Retirez les quatre vis de la plaque, 2 M4x12 et 2 M3x12. Elles tenaient aussi A06 : gardez la monture couchée. **La plaque vient seule.**
6. Soulevez A06 par le bord d'une ouverture, avec le crochet en plastique. Pas d'outil en métal.

Pour refermer, refaites les étapes 5 et 7 à 16 de [Monter le kit sur la monture](#montage) : mesurez les vis, contrôlez les autres, puis serrez aux mêmes couples, avec du frein-filet neuf. Refaites ensuite tout l'essai [Tirer sur la barre](#traction), avant de poser le contrepoids. Si vous avez sorti le berceau du kit Alimentation, vérifiez d'abord que ses deux cales de 10 mm sont sur la table. Refaites aussi l'essai de la bande de papier et les contrôles au multimètre du [guide du kit Alimentation](../power/README.fr.md#controles).

> [!CAUTION]
> **À chaque jeu de vis sa plaque.** Les M4x12 et les M3x12 ne passent qu'à travers la nouvelle plaque. Sans cette plaque, montez A06 avec ses anciennes vis M4x6 et M3x5 : les longues toucheraient les autres vis dans les cubes, ou entreraient trop loin dans la monture.

<a name="volume"></a>

## Volume à laisser libre

La barre et le contrepoids tournent avec l'axe AD. Laissez cet anneau libre autour de l'axe AD, sur un tour complet. Il existe aussi en [fichier STEP](../../../../upgrades/counterweight/step/Counterweight%20kit,%20swept%20volume.step).

| | De | À |
|---|---|---|
| Distance à l'axe AD | 85 mm | **330 mm** |
| Hauteur, mesurée le long de l'axe AD à partir du dessous du châssis principal A | 15 mm **en dessous** | 180 mm au-dessus |

- Environ 1 cm de marge est compris. L'anneau est bon pour une barre de 230 mm, ou de 250 mm avec son bouchon, et pour un contrepoids de 150 mm de diamètre au plus, sa molette tournée vers le côté de la poignée (plaque supérieure A05).
- En pratique : entre 8,5 et 33 cm de l'axe AD, rien de fixe ne doit monter à plus de 15,5 mm au-dessus du dessous de la nouvelle bride, ou de 12,5 mm au-dessus du dessous de la bride v2.0.
- Regardez tout ce qui ne tourne pas : la table équatoriale et ses molettes, une base motorisée, la tête et les jambes du trépied, le câble d'alimentation, une caméra d'alignement polaire.
- **Si vous dessinez ou achetez une base motorisée,** laissez ce volume libre dès le début. Le jeu avec une base motorisée n'a pas été vérifié.
- Cet anneau ne concerne que la barre et le contrepoids. La platine, ses molettes et le télescope ont besoin de leur propre place.
