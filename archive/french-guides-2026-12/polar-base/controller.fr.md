# Base polaire – boîtier de commande et câblage du kit moteurs

*[In English](../../../upgrades/polar-base/controller.md) · [Tous les kits](../kits/README.fr.md)*

Le kit moteurs de la [base polaire](README.fr.md) est une option. À la main, la base fonctionne sans rien de tout cela. Cette page décrit la moitié électrique du kit : une carte du commerce commande les deux moteurs, azimut et altitude. La carte est une **FYSETC E4** (processeur ESP32 et drivers TMC2209, les circuits qui alimentent les moteurs). Elle est dans un boîtier imprimé, sanglé sur un pied du trépied. Trois fins de course (de petits interrupteurs à levier) sur la base sont censés couper le 12 V des moteurs avant la butée en métal. KStars et N.I.N.A. lui parlent par USB ou par Wi-Fi : KStars avec son pilote OAPA, N.I.N.A. avec l'extension Three Point Polar Alignment (TPPA).

<img src="../../../upgrades/polar-base/pictures/box-open.png" width="760" alt="Le boîtier ouvert : carte E4, relais dans son support sous deux serre-câbles, ventilateur sous le couvercle. Sur le petit côté, les prises moteur rondes AZ et ALT, l'interrupteur général et le presse-étoupe. Sur le grand côté, le bouton START et la prise END">

<img src="../../../upgrades/polar-base/pictures/box-closed.png" width="760" alt="Le boîtier fermé avec ses quatre pattes de sangle, sa grille d'air, et les repères AZ, ALT, ON, 12V, START, END et USB sur le couvercle">

> [!IMPORTANT]
> **Conçu et calculé, jamais construit ni essayé.** Le boîtier n'a jamais été imprimé. Le câblage et les fins de course n'ont jamais été essayés. Faites vérifier votre câblage 12 V par une personne qualifiée.

> [!WARNING]
> **Le [firmware](firmware/README.fr.md) est écrit, mais il n'a jamais tourné sur une vraie carte.** Il se compile pour les deux versions de la carte, et il a été essayé dans un simulateur sur ordinateur, avec le vrai pilote de KStars 3.8.6. Il ne connaît les bouts de course que si vous lui dites où est la base. Les [fins de course](#fins-de-course) et l'interrupteur général restent votre protection : restez à côté de la base, une main près de l'interrupteur général.

<a name="version-carte"></a>

## Avant d'acheter : quelle version de la carte ?

> [!CAUTION]
> **Demandez la version avant de commander.** Le firmware a une variante pour une carte **V1.3** et une pour une **V1.0**. Avec la mauvaise, les réglages des moteurs n'arrivent pas aux drivers. La page du fabricant donne toujours la V1.0 comme dernière version, et nous n'avons vu aucun plan d'une V1.3.

La version est imprimée en grand au milieu de la carte, par exemple « E4 V1.0 ».

| | V1.0 | V1.3 |
|---|---|---|
| D'où viennent nos informations | plan, schéma et photo du fabricant | seulement le nom et une broche, dans le code source d'OAPA. Nous n'avons trouvé ni plan ni schéma |
| Liaison série vers les drivers | GPIO 21 et 22, **et deux cavaliers** qui relient SCL et SDA aux broches voisines, près de l'ESP32 | GPIO 15, comme dans OAPA 1.3.7 |
| Variante du firmware | `hemy_base_e4_v10` | `hemy_base_e4_v13` |
| Petites résistances à côté des prises moteur | le schéma dit 0,22 Ω. La photo ressemble à 0,11 Ω, mais elle est floue | pas connu |
| Marche avec le câble USB seul | non | pas connu |

**Demandez au vendeur avant de commander** (texte anglais prêt à copier dans la [page en anglais](../../../upgrades/polar-base/controller.md#before-you-buy-which-board-version)) :

> Quelle version est imprimée sur la carte, V1.0 ou V1.3 ? Merci d'envoyer une photo de la carte que vous allez expédier. Les résistances à côté des prises moteur sont-elles marquées R110 ou R220 ? L'antenne est-elle sur la carte ?

- R110 veut dire 0,11 Ω, R220 veut dire 0,22 Ω. Lisez votre propre carte. Le firmware compte avec 0,11 Ω. Avec R220, changez `HEMY_R_SENSE=0.11f` en `0.22f` dans `platformio.ini` avant de compiler : sinon les moteurs reçoivent environ la moitié du courant.
- Avec R220, les drivers ne peuvent pas donner plus de 0,96 A efficace : le réglage de 1400 mA pour 10 à 15 kg n'est pas possible.
- Pour compiler et charger le firmware, suivez [sa page](firmware/README.fr.md#compiler-et-charger).

## Mesurez la carte et les pièces achetées

Le boîtier est dessiné d'après le plan du fabricant pour la carte marquée V1.0. Les trous d'une V1.3 peuvent être ailleurs. **Dans l'ordre : connaître la version, acheter, mesurer, puis imprimer.** Toutes les cotes sont en haut de [`controller_box.py`](../../../upgrades/polar-base/cad/controller_box.py).

| Cote | Dans le boîtier | Origine |
|---|---|---|
| Carte | 90,0 × 67,0 mm | cote du plan du fabricant |
| Trous | 4 de 3,2 mm, sur 83,5 × 60,5 mm | cote du plan du fabricant |
| Prise USB, type B | milieu à 13,8 mm du bord des connecteurs MOT | cote du plan du fabricant |
| Prise USB et antenne qui dépassent de la carte | 2,1 et 6,1 mm | lu à l'œil sur le plan, ± 0,5 mm |
| Place des connecteurs et des drivers | voir l'image | lu à l'œil sur le plan, ± 0,5 mm |
| Épaisseur de la carte | 1,6 mm | **supposé** |
| Hauteur des composants et des fiches au-dessus de la carte | 15 mm au plus, 16 mm libres sous le ventilateur | **supposé** |
| Partie moulée de votre fiche USB-B | ouverture de 18 mm de large, 15 mm de haut à pleine largeur | **supposé** |
| Trous des prises AZ, ALT et END | 12,3 mm | 12 mm sur une page de vendeur |
| Trou du presse-étoupe | 12,8 mm | 12,5 à 12,7 mm sur des pages de vendeurs |
| Trou de l'interrupteur général | 6,3 mm | **supposé** |
| Trou du bouton START | 12,3 mm. Le bouton peut faire 17,5 mm de large à l'extérieur et 22 mm de profondeur derrière la paroi | trou de 12 mm sur une page de vendeur, profondeur **supposée** |
| Relais | 28,5 mm de large et de haut au plus | fiches techniques : 22 à 26,2 mm |
| Support du relais | 34 mm de large et 28 mm de haut au plus. **Relais et support ensemble : 52 mm de long au plus** | fiches techniques, la longueur ensemble est **supposée** |
| Trou des inserts | 4,0 mm | **supposé**, suivez le fabricant de vos inserts |

## Pièces et prix

Les prix sont des **estimations, pas des devis**, en EUR TTC, pour un kit. « Vu » veut dire qu'une page de vendeur ou un résultat de recherche affichait ce prix le 24 décembre 2026.

### Pièces de cette page

| Pièce | Quantité | EUR estimés | Remarque |
|---|---|---|---|
| Carte FYSETC E4, avec l'antenne sur la carte | 1 | 33 | 20 à 47 EUR dans des résultats de recherche, 104 EUR chez un revendeur. Stock non vérifié |
| Ventilateur 40 × 40 × 10 mm, **12 V**, 0,1 A au plus | 1 | 6,5 | 4 à 14 EUR vus |
| Dissipateur 9 × 9 × 5 mm, avec adhésif thermique | 2 | 1,5 | pour les drivers X et Y. Certaines cartes sont livrées avec |
| Câble rond 2 × 0,75 mm² (18 AWG), 1,5 m, porte-fusible MINI en ligne, fusibles 3 A, fiche pour votre batterie **qui n'entre que dans un sens** (XT60 ou prise allume-cigare, jamais de pinces) | 1 jeu | 10 | |
| Câble rond 4 × 0,35 mm², diamètre 5 mm au plus, 0,6 m par moteur | 1,2 m | 3 | le câble vendu avec le moteur peut suffire |
| Connecteurs ronds GX12, prise et fiche : **4 broches** pour l'azimut, **5 broches** pour l'altitude | 1 + 1 | 3 | le nombre de broches est différent : on ne peut pas inverser les moteurs |
| Interrupteur général : miniature à levier, col M6, 3 A ou plus en continu | 1 | 1,5 | |
| Presse-étoupe PG7, pour câble de 3 à 6,5 mm | 1 | 1 | |
| Câble USB, A vers B, 2 à 3 m | 1 | 4 | |
| Sangles auto-agrippantes de 25 mm, bande de mousse de 3 à 5 mm | 2 + 1 | 2 | |
| Inserts en laiton M3, longueur 5,7 mm, diamètre 4,6 mm | 8 | 1,5 | 4 pour la carte, 4 pour le couvercle |
| Vis M3 : 4 de 8 mm (carte), 4 de 10 mm (couvercle), 4 de 16 mm avec écrous (ventilateur) | 12 | 1 | |
| Câbles JST-XH, 4 broches, pas de 2,54 mm, 0,35 mm² (22 AWG), **200 mm ou plus** | 2 | 1 | de MOT X et MOT Y vers les prises |
| Relais automobile, **12 V**, 30/40 A, 4 bornes, avec son support. **Bobine d'environ 85 Ω : mesurez 75 à 95 Ω entre les bornes 85 et 86** | 1 | 5 | pas un petit relais pour circuit imprimé : sa bobine prend trop peu de courant pour les contacts des fins de course |
| Bouton START : fermé seulement tant que vous appuyez. Trou de 12 mm, 12 V, 0,5 A ou plus | 1 | 2 | |
| Connecteur rond GX12, prise et fiche, **2 broches** | 1 | 1,5 | pour END. Il n'entre pas dans les prises moteur |
| Fiches en ligne à 2 broches (JST-SM) | 2 paires | 1,5 | une par câble de fins de course |
| Diode 1N4007 (3), résistance 330 Ω, 2 W (1), fusible réarmable (PTC) de 0,4 A en maintien, 0,8 A au déclenchement, 30 V ou plus (1) | 1 jeu | 1 | D2 et deux de rechange, R1, F2 |
| Câble 2 × 0,25 mm² (3 m), gaine thermorétractable avec colle, serre-câbles : 2 de 200 mm, 4,8 mm de large au plus, et quelques-uns de 2,5 mm | 1 jeu | 4 | câbles des fins de course |
| PETG ou ASA pour le boîtier et le couvercle, 161 g si l'impression est pleine | – | 4 | calculé sur le modèle |
| **Somme de cette page** | | **88** | |

### Le kit moteurs complet, chaque pièce comptée une seule fois

| Groupe | EUR estimés |
|---|---|
| Pièces de cette page | 88 |
| 3 fins de course Omron D2SW-3L2H, avec leurs petites vis et leurs écrous | 22 |
| 2 moteurs NEMA 17, 40 mm de long, **0,40 N·m ou plus, 1,5 A**, axe de 5 × 24 mm avec un méplat | 28 |
| 2 poulies GT2, 20 dents, alésage 5 mm, pour courroie de 6 mm | 6,4 |
| 2 courroies GT2 fermées, largeur 6 mm : 200 mm (altitude) et 180 mm (azimut) | 7,1 |
| Vis des moteurs, des capots et de la poulie d'azimut | 3 |
| Filament pour les capots de courroie, la poulie d'azimut, le crochet de tension et les pièces des fins de course | 1,5 |
| Port de deux ou trois commandes (supposé) | 21 |
| **Kit moteurs, tout compris** | **environ 177** |

- N'ajoutez pas les 88 EUR aux 177 EUR : ils sont dedans.
- Les fins de course, avec leur relais, leur bouton, leurs fiches et leur câble, comptent pour 38 EUR sur les 177. Un fin de course de rechange coûte environ 6 EUR de plus : il va aux trois places.
- La fourchette est large : 120 à 335 EUR.
- Pas dans le prix : la batterie ou l'alimentation 12 V, le PC, les outils.
- **Moteurs :** prenez des moteurs de 1,5 A. Beaucoup de moteurs bon marché de même taille ne donnent 0,40 N·m qu'à 1,7 A. Ils marchent, avec moins de marge : voir [le tableau des courants](#courants).

## Imprimer le boîtier

| Pièce | Fichier | Sur le plateau |
|---|---|---|
| P13, boîtier | [STEP](../../../upgrades/polar-base/step/PB-P13%20Controller%20box.step) · [STL](../../../upgrades/polar-base/stl/PB-P13%20Controller%20box.stl) | fond en bas |
| P14, couvercle | [STEP](../../../upgrades/polar-base/step/PB-P14%20Controller%20lid.step) · [STL](../../../upgrades/polar-base/stl/PB-P14%20Controller%20lid.stl) | **face extérieure en bas**, comme dans le fichier |

- Taille : 180 × 89 mm, 113 mm avec les pattes de sangle, 38,4 mm de haut avec le couvercle. Il tient sur une Ultimaker 2, S7 ou S8.
- PETG, ou ASA si le boîtier reste au soleil. Couches de 0,2 mm, 6 parois de 0,4 mm, **sans support**. Pas de carbone ni de métal dans le filament : l'antenne Wi-Fi est derrière la paroi.
- Les trous des côtés ont un petit toit en pointe, pour s'imprimer sans support. Les ponts horizontaux font 5 mm au plus.
- Posez les 8 inserts à chaud avec un fer à souder, bien droits, au ras du plastique.

<a name="cablage"></a>

## Câblage

<img src="pictures/wiring.fr.svg" width="900" alt="Schéma de câblage : source 12 V, fusible 3 A, presse-étoupe, interrupteur général, relais avec la diode D2, la résistance R1 et le petit fusible F2, bouton START, carte E4, ventilateur, deux prises moteur avec deux moteurs, prise END avec les trois fins de course en série, USB ou Wi-Fi vers le PC">

> [!CAUTION]
> - Faites tout le câblage avec le 12 V **et** l'USB débranchés.
> - **Ne branchez et ne débranchez jamais un moteur avec le 12 V allumé.** Cela peut détruire le driver. Ne mettez jamais de contact dans un fil de moteur.
> - Nous n'avons rien trouvé sur une protection de cette carte contre l'inversion de polarité. Considérez qu'elle n'est **pas protégée** : vérifiez + et − au multimètre. Le fusible et l'interrupteur général sont seulement dans le fil +. Avec + et − inversés, le courant de la batterie peut passer par les câbles USB et le PC, et ce fusible ne l'arrête pas.
> - La base a **son propre câble 12 V et son propre fusible**. N'alimentez jamais la monture ou la platine à travers ce boîtier, et ne prenez jamais le 12 V de la base sur la platine.

| De | Vers | Fil |
|---|---|---|
| Source + | fusible 3 A, à moins de 20 cm du + | 0,75 mm², rouge |
| Fusible | à travers le presse-étoupe, vers l'interrupteur général | 0,75 mm², rouge |
| Interrupteur général | relais, borne **30** | 0,75 mm², rouge |
| Relais, borne **87** | E4 `PWR IN`, **Vin** : la vis la plus proche du coin de la carte | 0,75 mm², rouge |
| Source − | à travers le presse-étoupe, vers E4 `PWR IN`, **GND** : la deuxième vis | 0,75 mm², noir |
| Relais, borne 30 | bouton START, première borne | 0,25 mm² |
| Bouton START, deuxième borne | fusible réarmable **F2**, puis prise **END** (2 broches), broche 1 | 0,25 mm² |
| Diode **D2** | de `Vin` de l'E4 vers la jonction de START et de F2. **Son anneau est du côté de START et de F2** | – |
| Prise END, broche 2 | relais, borne **86** | 0,25 mm² |
| Relais, borne **85** | E4 `PWR IN`, **GND** | 0,25 mm² |
| Résistance **R1**, 330 Ω, 2 W | entre les bornes 85 et 86, dans n'importe quel sens | – |
| Relais, borne 87a, s'il y en a une | rien. **Isolez-la :** elle porte 12 V quand le relais est au repos | – |
| Ventilateur, rouge et noir | E4, bloc de 2 × 3 broches à côté de MOT X : rouge sur `24V`, noir sur `GND` | fils du ventilateur, fiche à 2 broches |
| E4 `MOT X`, broches A2, A1, B1, B2 | prise **AZ** (4 broches), broches 1, 2, 3, 4 | câble JST-XH |
| E4 `MOT Y`, broches A2, A1, B1, B2 | prise **ALT** (5 broches), broches 1, 2, 3, 4. La broche 5 reste libre | câble JST-XH |
| Fiche AZ, broches 1 et 2, puis 3 et 4 | moteur d'azimut, première bobine, puis seconde bobine | 0,35 mm² |
| Fiche ALT, broches 1 et 2, puis 3 et 4 | moteur d'altitude, première bobine, puis seconde bobine | 0,35 mm² |
| Fiche END, broche 1 | fiche en ligne **est** : fin de course AZ− (COM et **NO**), puis AZ+ (COM et **NC**) | 0,25 mm² |
| Retour de la fiche est | fiche en ligne **ouest** : fin de course ALT (COM et **NC**), puis END, broche 2 | 0,25 mm² |
| E4 USB-B | PC | câble USB |

- Les broches marquées `24V` portent la tension de votre source, donc 12 V ici. Les autres sorties à côté de `PWR IN` (`HEATER`, `HOTBED`) restent vides, comme `MOT Z`, `MOT E` et les entrées de fin de course.
- **Repérez les deux bobines de chaque moteur au multimètre :** environ 2 à 3 Ω dans une bobine, aucun contact entre les deux bobines. Rouge avec bleu et vert avec noir est courant, mais ne vous fiez pas aux couleurs.
- Branchez le ventilateur sur ces broches et pas sur la prise `FAN` : le firmware ne commande pas cette prise. Le ventilateur tourne donc tant que la carte a son 12 V : **il vous montre l'état du relais.**
- Tournez l'interrupteur général pour que ON soit du côté du couvercle, là où est le repère. Marquez-le en rouge, et essayez de le trouver dans le noir, avec des gants, tous les câbles branchés.
- Faites des raccords aussi courts que possible dans le boîtier, sous gaine thermorétractable. Aucun fil ne doit pouvoir toucher les pales du ventilateur.
- Dénudez la gaine du câble 12 V juste derrière le presse-étoupe.
- **Relais :** mesurez d'abord la bobine seule (75 à 95 Ω), puis soudez R1. Avec R1, le multimètre montre environ 61 à 74 Ω. R1 dégage 0,4 à 0,6 W de chaleur (calculé) : laissez-la libre dans l'air, loin du plastique imprimé. Couchez le relais sur ses rails, support du côté du bouton START. Un serre-câble autour du relais, un autour du support. **Têtes des serre-câbles sur le côté, jamais dessus :** il ne reste que 1,8 mm sous le couvercle.
- Le câble de END vers les deux fiches en ligne est un Y, avec ses deux branches en série : voir [Préparer les fins de course](README.fr.md#preparer-fins-de-course). On peut échanger les deux fiches en ligne.

**Comment les fins de course coupent le courant**

1. Le 12 V de la carte passe par le relais. START fait coller le relais. Ensuite, le relais se tient tout seul, à travers D2 et les trois fins de course.
2. Un contact qui s'ouvre, une fiche débranchée ou un fil coupé fait retomber le relais. La carte, le ventilateur et les deux moteurs perdent le 12 V.
3. Rien ne redémarre tout seul. Seul START ramène le 12 V, et seulement quand les trois contacts sont fermés.
4. **Appuyez sur START, puis relâchez.** Ne le tenez jamais appuyé, ne le bloquez jamais. Avec une D2 en bon état, il ne contourne pas les fins de course.

### Fixer le boîtier au trépied

1. Collez deux bandes de mousse au dos du boîtier, en travers. Elles le tiennent sur le pied et laissent les fentes d'air libres.
2. Posez-le sur un pied, **prises en haut et USB en bas**, couvercle vers l'extérieur. Passez les deux sangles dans les pattes et autour du pied.
3. Pas sur le pied tourné vers le pôle : le contrepoids du kit Contrepoids est au-dessus. Vérifiez que le télescope n'atteint jamais le boîtier.
4. Laissez une boucle dans chaque câble de moteur. Faites pareil avec les deux câbles des fins de course. La prise du moteur d'altitude regarde vers l'ouest, celle du moteur d'azimut vers le nord. La fiche du moteur d'altitude et son coude peuvent dépasser de 10 mm au plus : attachez le câble vers le bas, le long du moteur. Aucun câble ne doit tirer à 20° ni à 65° de latitude, ni aux deux bouts de la course d'azimut. Les câbles ne sont pas dessinés dans le modèle 3D.
5. Le boîtier **ne résiste pas à la pluie**. Rentrez-le avec la monture.

<a name="courants"></a>

## Régler le courant des moteurs

Réglez la charge une seule fois, dans l'onglet `Base` de la [page de la carte](firmware/README.fr.md#la-page-de-la-base) : **up to 10 kg** (jusqu'à 10 kg) ou **10 to 15 kg**. La carte la garde. Ce choix règle le courant des deux moteurs, 10 % de maintien, et la façon de passer [la zone morte](#zone-morte). Une carte neuve commence avec « jusqu'à 10 kg ».

Les valeurs viennent du calcul de couple de la base, avec une rafale de 30 km/h. Notre but est une marge de 1,15.

| Télescope | Frein en arc de la base | Courant de marche, deux moteurs | Ventilateur | Marge en altitude, pire latitude : moteur 1,5 A / moteur 1,7 A | Marge en azimut |
|---|---|---|---|---|---|
| **jusqu'à 10 kg** | réglage léger | **1000 mA** | pas nécessaire, mais il tourne | 1,29 / 1,13 à 9,5 kg | 1,43 / 1,26 |
| **10 à 15 kg** | réglage lourd | **1400 mA** | **nécessaire** | 1,43 / 1,26 | 2,00 / 1,77 |

- Les valeurs d'azimut sont pour des rondelles de glissement avec un frottement de 0,06. Avec un frottement de 0,10, 1000 mA ne donnent que 1,04 en azimut, et 1400 mA donnent 1,45. **Si le moteur d'azimut perd des pas par une nuit froide, mettez 1400 mA en azimut.**
- Avec un moteur de 1,7 A et un télescope proche de 10 kg, mettez 1100 mA.
- Avec l'option Vixen (monture 43 mm plus haut, 10 kg au plus), la marge en altitude à 20° de latitude tombe à 1,19 avec un moteur de 1,5 A. Avec un moteur de 1,7 A, elle est de 1,05 : mettez 1100 mA.
- Ne dépassez jamais le courant écrit sur l'étiquette du moteur. Au-delà de 15 kg, rien n'est calculé. La base elle-même porte 15 kg seulement jusqu'à environ 55° de latitude, et environ 14 kg à 65°.
- Frein en arc ouvert, la marge en altitude est plus grande : 1,50 à 1000 mA avec 9,5 kg, 1,87 à 1400 mA avec 15 kg (moteur 1,5 A).

### KStars et N.I.N.A. ne changent pas les moteurs

Les deux programmes envoient un courant de marche et un courant de maintien à chaque connexion, souvent 600 mA. Le firmware public OAPA obéit. Avec 600 mA, le moteur d'altitude peut caler : la marge est de 0,6 à 0,8. **Ce firmware répond « ok » et garde ses propres valeurs.** Vous pouvez donc laisser tels quels les champs de courant, de maintien et de micropas.

Vous pouvez toujours régler un autre courant, de 400 à 1500 mA, sur la page de la carte. Au-delà, il refuse.

- Les valeurs sont en mA **efficaces (rms)**. 1000 mA efficaces font 1,4 A en crête, 1400 font 2,0 A. Avec des résistances de mesure de 0,11 Ω, les drivers peuvent donner 1,77 A efficace au plus.
- Le courant de maintien peut être faible, car les vis tiennent la base toutes seules. À 1400 mA et 10 %, chaque moteur dégage 0,1 W de chaleur. À 50 %, il dégage 2,3 W (calculé).
- **Pourquoi le ventilateur :** Watterott, qui vend des modules TMC2209, écrit qu'un petit dissipateur suffit jusqu'à 1 A efficace seulement, et qu'il faut un ventilateur au-delà. Aucun chiffre n'a été trouvé pour la carte E4. Faites donc l'essai de chauffe plus bas.

### Un axe à la fois

Courant pris sur le 12 V (calculé : 2,3 Ω par bobine, moteur chaud, 2 W par driver à 1,5 A supposés, avec 0,17 A pour le relais et R1) :

| Courant de marche | Un moteur qui tourne | Les deux moteurs qui tournent |
|---|---|---|
| 1000 mA | 0,9 à 1,1 A | 1,6 à 1,8 A |
| 1400 mA | 1,5 à 1,7 A | **2,7 à 3,0 A : trop près du fusible de 3 A** |

- **Le fusible de 3 A est prévu pour un seul moteur à la fois.** Ne mettez jamais un fusible plus gros pour cacher cela.
- Le firmware ne tourne jamais les deux moteurs ensemble. Quand KStars demande les deux axes, il bouge d'abord l'azimut, puis l'altitude.

<a name="rapports"></a>

## Rapports et pas

Une courroie fermée par axe va du moteur directement à la vis. La vis a un pas de 1,0 mm. 16 micropas font 3200 pas pour un tour de moteur.

| | Azimut | Altitude |
|---|---|---|
| Dents, volant et moteur | 48 et 20 | 90 et 20 |
| **Rapport** | **2,4** tours de moteur pour un tour de volant | **4,5** |
| Un tour de moteur, au télescope | 16,4 minutes d'arc | 8,7 minutes d'arc à 48° |
| Un pas entier (200 par tour) | 0,08 minute d'arc | 0,044 minute d'arc |
| Un micropas (1/16) | 0,005 minute d'arc | 0,003 minute d'arc |
| Pas de moteur pour 1 minute d'arc | 195 au milieu, 199 aux deux bouts | 322 à 20°, 367 à 48°, 384 à 65° |

**Le firmware fait ce calcul lui-même.** Il connaît la géométrie de la base. L'échelle que voient KStars et N.I.N.A. est donc la même partout :

| | Azimut | Altitude |
|---|---|---|
| **Unités par minute d'arc** (`Calibration`, `Calibration Factor`) | **300** | **300** |
| Vitesse à 2000 unités/s | 6,7 minutes d'arc par seconde | 6,7 minutes d'arc par seconde |

Tapez 300 et 300 une fois, dans KStars ou dans TPPA, **avant le premier alignement**. Gardez la vitesse entre 1000 et 2500 : 2000 est une bonne valeur. N'utilisez pas l'étalonnage automatique des programmes : il ne reste rien à étalonner.

Les micropas sont beaucoup plus fins que ce que la base peut suivre. La limite, c'est le frottement : voir [la zone morte](#zone-morte).

<a name="premiere-mise-sous-tension"></a>

## Première mise sous tension, sans charge

Télescope démonté, monture démontée. **Moteurs sur la table, pas sur la base.**

1. **Préparez les fins de course.** Branchez leurs deux câbles et la fiche END. Sur la table, le galet du fin de course AZ− pend dans le vide et son contact est ouvert : tenez son levier appuyé avec un élastique. **Enlevez l'élastique avant de monter le bloc P15 sur la base.**
2. Multimètre, 12 V et USB débranchés, interrupteur général sur ON : aucun contact entre + et − au porte-fusible. Mesurez aussi entre Vin et GND de la carte : pas de contact qui dure (un bip court, ce sont seulement les condensateurs). Tenez ensuite START appuyé et mesurez de nouveau au porte-fusible : environ 62 à 75 Ω, la bobine du relais avec R1. Près de 0 Ω, il y a un court-circuit. Regardez encore une fois l'anneau de D2.
3. Laissez les moteurs et l'USB débranchés. Alimentation de laboratoire à 12 V, limitée à 1 A, ou votre batterie avec le fusible. Interrupteur général sur ON. **Le ventilateur doit rester arrêté.** **Mesurez + sur la borne 30 du relais avant le premier appui sur START :** avec + et − inversés, le relais alimenterait la carte à l'envers.
4. **Appuyez sur START, relâchez.** Le relais claque, le ventilateur démarre et continue. Vérifiez : + sur Vin, le ventilateur souffle **vers l'intérieur**, rien ne chauffe, rien ne sent le brûlé. Si le relais crépite avec une alimentation de laboratoire, sa limite est trop basse : prenez la batterie avec le fusible.
5. Essayez le circuit des fins de course, avant de brancher un moteur :

   | Faites ceci | Doit donner |
   |---|---|
   | Appuyez sur le levier ALT | le ventilateur s'arrête |
   | Gardez-le appuyé, appuyez sur START | le ventilateur reste arrêté, **même tant que vous tenez START** |
   | Relâchez le levier | le ventilateur reste arrêté jusqu'à l'appui sur START |
   | La même chose avec le levier AZ+ | pareil |
   | Enlevez l'élastique du levier AZ−, puis remettez-le | le ventilateur s'arrête, et reste arrêté |
   | Débranchez chaque fiche en ligne, puis la fiche END | le ventilateur s'arrête à chaque fois |

   Sinon : voir [Ce que vous voyez, ce que cela veut dire](#pannes).
6. Interrupteur général sur OFF. [Chargez le firmware](firmware/README.fr.md#compiler-et-charger) avec le PC, avec la variante de **votre** carte. Une V1.0 n'est pas alimentée par le câble USB (lu dans son schéma) : mettez d'abord sur ON et appuyez sur START. Pour une V1.3, nous ne savons pas.
7. Interrupteur général sur OFF, attendez 10 s, branchez les deux moteurs, ON, START.
8. **Mode atelier.** Il tourne les moteurs lentement, à 600 mA, **sans limites logicielles**. Utilisez la page de la carte, ou le petit programme `hemy_base.py` avec ces mots (sa page explique [comment le lancer](firmware/README.fr.md#le-petit-programme)). Si un moteur tremble sans tourner, éteignez : un fil d'une bobine n'est pas à sa place.

   | Envoyez | Doit donner |
   |---|---|
   | `status` | une ligne `drivers: ok`. `not-read` ou `lost` : voir plus bas |
   | `service on` | `ok` |
   | `motor x 1` | exactement un tour du moteur d'**azimut**, en 6 s environ |
   | `motor y 1` | exactement un tour du moteur d'**altitude** |

   **Deux tours au lieu d'un veulent dire que les réglages n'arrivent pas aux drivers.** N'allez pas plus loin : voir [la version de la carte](#version-carte). Avec `drivers: not-read` et un tour exact, les réglages arrivent mais la carte ne sait pas lire les drivers. Les moteurs marchent, mais le firmware ne voit alors ni leur chaleur ni une coupure de courant, et il vous demande de confirmer la position à chaque démarrage.
9. Envoyez `service on,1000`, ou `1400` pour le réglage lourd. Mêmes mouvements. Le moteur doit être bien plus dur à arrêter à la main (pincez l'axe nu entre deux doigts : ni poulie, ni chiffon, ni gant).
10. **Fins de course avec un moteur qui tourne.** Toujours sur la table : envoyez `motor x 10` et appuyez sur le levier ALT. Le moteur et le ventilateur doivent s'arrêter, et après quelques secondes `status` doit afficher `drivers: lost`. Appuyez sur START, attendez 10 s, et faites pareil avec `motor y 10` et le levier AZ+.
11. **Essai de chauffe.** Couvercle fermé, un moteur qui va et vient pendant 5 minutes à votre courant (`motor x 10`, puis `motor x -10`). Éteignez, ouvrez, et mesurez le dissipateur : il doit rester sous 70 °C (notre limite, supposée). Plus chaud, ou si le moteur s'arrête tout seul : dissipateur plus grand, ou moins de courant. Laissez ensuite le relais collé 30 minutes et mesurez le relais et R1 : 60 °C au plus là où ils sont près du plastique imprimé (notre limite, supposée). Éloignez aussi F2 du plastique : il chauffe quand il se déclenche.
12. Fermez le couvercle. Montez les moteurs et les fins de course sur la base seulement maintenant : voir [le kit moteurs](README.fr.md#kit-moteurs).

<a name="fins-de-course"></a>

## Fins de course

Trois fins de course identiques gardent les quatre bouts de la course. Chacun s'ouvre avant la butée en métal et **est censé arrêter les deux moteurs**. Tous les chiffres sont calculés sur le modèle 3D. Rien n'a été construit ni essayé.

<img src="../../../upgrades/polar-base/pictures/end-switch-trips.png" width="900" alt="Les quatre points de déclenchement. Altitude : les rampes aux deux bouts de la came P18 poussent le galet. Azimut, côté plus : le bord de la plaque de trépied B01 pousse le galet. Azimut, côté moins : le galet tombe du même bord">

Dans l'image, *the contact opens* = le contact s'ouvre, *roller* = galet, *turn of the wheel* = tour de volant.

| Bout de course | Fin de course | S'ouvre à | Butée en métal | Votre réglage, en tours de volant avant le métal | Ce qui reste après toutes les erreurs |
|---|---|---|---|---|---|
| Altitude, en bas | ALT, poussé par la came P18 | environ 20,4° | 19,7° | **1 tour** | 0,42° |
| Altitude, en haut | le même, par l'autre bout de la came | environ 64,7° | 65,3° | **1 tour** | **0,22°** |
| Azimut, côté plus : base tournée dans le **sens horaire**, vue de dessus | AZ+, poussé par le bord de B01 | environ +7,8° | +8,29° | **¾ de tour** | 0,25° |
| Azimut, côté moins : base tournée dans le **sens antihoraire** | AZ−, son galet tombe du bord de B01 | environ −7,6° | −8,29° | **1 tour** | 0,35° |

> [!NOTE]
> Les repères AZ+ et AZ− comptent comme la boussole et comme OAPA : **AZ + tourne la base dans le sens horaire, vers le fin de course AZ+**. Seuls le modèle 3D et les fichiers de CAO comptent l'azimut dans l'autre sens.

**Ce qu'ils ne font pas**

- Ils ne remplacent pas l'interrupteur général. Il reste l'arrêt d'urgence, et quelqu'un reste à côté de la base.
- Ils n'arrêtent pas votre main : avec les volants, vous pouvez toujours aller jusqu'au métal.
- **Ils ne voient pas leurs propres pannes :** un relais au contact soudé, les deux fils de END écrasés ensemble, une came ou un bloc qui a glissé, un levier cassé. Seuls les essais de cette page les trouvent.

<a name="regler-fins-de-course"></a>

### Régler les fins de course

Une fois, avec les fins de course sur la base ([étapes 12 et 13](README.fr.md#pose-kit) du kit moteurs). **Télescope et contrepoids démontés, 12 V et USB débranchés.** Clé de 1,5 mm pour les vis M2, serrage léger. Débranchez les fiches en ligne et mettez un multimètre qui bipe du côté des fins de course : fiche **ouest** pour ALT, fiche **est** pour AZ+ et AZ−. Il bipe tant que les contacts sont fermés. Près du métal, tournez les volants doucement.

**Reculez d'abord ALT et AZ+ à fond :** ALT loin de la came, AZ+ loin de la plaque B01. AZ− est déjà à fond vers l'ouest et sa hauteur est réglée : ne le desserrez pas encore. **Arrivez ensuite sur chaque point en venant du milieu :** un contact qui s'est ouvert ne se referme que ½ à 2 tours plus loin en arrière (calculé).

1. **Altitude, en bas.** Descendez jusqu'au métal. Revenez de 3 tours, puis redescendez de 2 tours. Vous êtes à **1 tour** du métal, et le multimètre bipe. Faites glisser ALT vers la came jusqu'à ce que le bip s'arrête. Serrez ses deux vis.
2. **Altitude, en haut.** Partez du milieu et montez jusqu'à ce que le bip s'arrête. À partir de là, comptez les tours jusqu'au métal. Il faut **1 tour** ici aussi, ± ¼. Sinon, la came P18 doit tourner un peu sur la vis du pivot :
   - Plus d'1 tour : desserrez la vis de la came, tenez la came immobile, tournez le volant de la moitié de l'écart **vers le haut**, resserrez. Moins d'1 tour : pareil, mais tournez le volant **vers le bas**.
   - Reculez ALT et refaites 1 et 2.
   - Quand les deux bouts sont bons, serrez la vis de P18 jusqu'à ce que vous ne puissiez plus tourner la came avec deux doigts sur son aiguille. La fente de P18 ne doit pas être fermée. Tracez ensuite un trait de peinture sur l'encoche de la came et sur la tête de la vis du pivot.
3. **Azimut, côté plus.** Tournez la base dans le sens horaire jusqu'au métal. Revenez de 3 tours, puis repartez de 2 ¼ tours dans le sens horaire : vous êtes à **¾ de tour** du métal. Faites glisser AZ+ vers la plaque B01 jusqu'à ce que le bip s'arrête. Serrez, et **tenez chaque écrou par le dessous avec la clé plate mince de 4 mm** : rien d'autre ne le retient. La base doit être sur son trépied ou sur des cales, car les écrous ne sont qu'à 2 mm au-dessus du plan du trépied.
4. **Azimut, côté moins.** Tournez la base dans le sens antihoraire jusqu'au métal. Revenez de 3 tours, puis repartez de 2 tours dans le sens antihoraire : vous êtes à **1 tour** du métal. Desserrez à peine les vis de AZ−. **Tenez-le appuyé vers le bas, sur son trait de crayon,** et faites-le glisser vers l'est jusqu'à ce que le bip s'arrête : son levier le pousse vers le haut, et il n'y a que 0,35 mm de réserve. Serrez. Revenez au milieu : **le multimètre doit biper.** Pas de bip, et la hauteur est perdue : enlevez P15 et réglez de nouveau la [hauteur de AZ−](README.fr.md#preparer-fins-de-course).
5. **Contrôlez les quatre bouts, deux fois.** Partez du milieu, et comptez les tours entre le déclic et le métal. C'est bon entre ¾ et 1 ¼ tour, et entre ½ et 1 tour pour AZ+. En dehors : refaites le réglage. **Notez les quatre valeurs.**
6. Essayez AZ− 20 fois à la main : au-delà du déclic, puis retour. Le galet doit remonter sur B01 à chaque fois, et le bip doit revenir. Par calcul, sa réserve est très petite. S'il accroche, n'utilisez pas les moteurs.
7. Tracez un trait de peinture sur P15 et la joue est, et mettez un point de peinture à cheval sur la tête de chaque vis M2 et la pièce d'à côté. Un trait coupé montre plus tard que quelque chose a glissé.
8. Rebranchez les fiches. Attachez les câbles.

Pas de bip au point où vous voulez régler un fin de course, alors qu'il est reculé à fond ? Le vôtre est alors trop différent de celui que nous avons dessiné. Mesurez-le, et [imprimez de nouveau les pièces](README.fr.md#pieces-imprimees).

<a name="essai-fins-de-course"></a>

### Les essayer sous tension

Télescope et contrepoids toujours démontés. Après le réglage, faites **les essais 1 et 2 avant [la vérification du sens](#verifier-le-sens), et l'essai 3 après**.

1. Faites l'[essai du soir](#chaque-nuit).
2. **Les quatre bouts, sans moteur.** Interrupteur général sur OFF. Tournez un volant à la main au-delà du déclic. Interrupteur général sur ON, appuyez sur START : le ventilateur doit rester arrêté. OFF, revenez en arrière. Faites-le à chaque bout. C'est le seul essai pour AZ−, car on ne peut pas appuyer sur son levier.
3. **Avec les moteurs,** un bout après l'autre :
   - Interrupteur général sur OFF. À la main, tournez jusqu'au métal, puis revenez de la valeur que vous avez notée **plus 2 ½ tours**. Faites un repère sur le volant.
   - Interrupteur général sur ON, START. Envoyez `service on` : 600 mA, le moteur pousse alors moins de la moitié de ce qu'il pousse à 1400 mA. S'il ne tourne pas avec, envoyez `service on,1000`.
   - Allez vers le bout avec `turn x 3`, `turn x -3`, `turn y 3` ou `turn y -3` (tours de volant, environ un en 15 à 29 s), une main sur l'interrupteur général. Après environ 2 ½ tours de volant, le moteur et le ventilateur doivent s'arrêter.
   - **Si le volant a fait 2 ¾ tours et que le moteur tourne encore, interrupteur général sur OFF tout de suite :** il ne reste que ¼ de tour à 1 tour avant le métal. N'utilisez pas les moteurs avant d'avoir trouvé la panne.
   - Interrupteur général sur OFF, puis comptez les tours jusqu'au métal : il doit rester au moins ½ tour.
   - Après le dernier bout, envoyez `service off`, remettez la base sur ses repères et envoyez `middle` avec la latitude : voir [Dire à la base où elle est](#position).

**Télescope et contrepoids démontés : refaites l'essai 2 une fois par mois, après un choc et après chaque fusible grillé.** Il va plus loin que les fins de course, et au bout haut, la courroie d'altitude peut entrer dans l'espace du télescope. Si vous avez démonté P05, P15 ou P18, réglez de nouveau ce fin de course et recomptez ses tours.

### Après un déclenchement

1. Les deux moteurs et le ventilateur sont arrêtés. Le port COM peut disparaître. Le télescope ne bouge pas : les vis et les freins le tiennent.
2. Interrupteur général sur **OFF**.
3. Quel bout ? Regardez l'aiguille de latitude, et le côté vers lequel la base est tournée.
4. Tournez ce volant à la main pour vous éloigner de la butée : 1 tour, mais 2 à 2 ½ tours au bout haut de l'altitude (calculé).
5. Interrupteur général sur ON, appuyez sur START, relâchez. Si le ventilateur ne démarre pas, tournez encore un peu.
6. Remettez la base sur ses repères et [dites-lui où elle est](#position). Le firmware a vu la coupure, et il refuse de bouger jusque-là.
7. Cherchez pourquoi le moteur est allé si loin avant de continuer.

<a name="pannes"></a>

### Ce que vous voyez, ce que cela veut dire

| Vous voyez | Cela veut dire | Que faire |
|---|---|---|
| Le ventilateur tourne dès que l'interrupteur général est sur ON, sans START | le contact du relais est soudé, ou START est coincé | n'utilisez pas les moteurs, changez la pièce |
| Le ventilateur ne démarre pas, même tant que vous tenez START | un contact est ouvert, une fiche est débranchée ou un fil est coupé | éloignez-vous du bout de course, regardez les fiches |
| Le ventilateur tourne seulement tant que vous tenez START | D2 est coupée ou montée à l'envers | changez-la |
| Un levier est appuyé, et le ventilateur tourne tant que vous tenez START | **D2 est en court-circuit.** START contourne alors les fins de course | changez-la, n'utilisez pas les moteurs |
| Un levier est appuyé, et le ventilateur continue | le relais est soudé, ou les fils de END se touchent | n'utilisez pas les moteurs |
| Le ventilateur ne démarre pas, et F2 est chaud | un fil de fin de course touche le 0 V | trouvez-le, puis attendez que F2 soit froid |
| Le fusible grille quand vous appuyez sur START | un court-circuit après le relais, ou + et − sont inversés | trouvez la cause avant de remettre un fusible |

> [!WARNING]
> **Après un fusible grillé, ou quand F2 a été chaud, faites l'essai du soir. Puis, télescope et contrepoids démontés, refaites l'[essai 2](#essai-fins-de-course) aux quatre bouts** avant d'utiliser les moteurs. Un court-circuit peut détruire D2 ou souder un contact, et en usage normal vous ne le verriez pas. Si vous n'êtes pas sûr, montez une D2 neuve.

<a name="verifier-le-sens"></a>

## Vérifier le sens

Moteurs sur la base, **télescope et contrepoids toujours démontés**, base au milieu de sa course d'azimut et entre 45 et 50° de latitude. Une main sur l'interrupteur général. **Faites d'abord les essais 1 et 2 de [l'essai sous tension](#essai-fins-de-course).** Sur la base, les fins de course n'ont pas encore arrêté un moteur qui tourne.

OAPA a une règle fixe : **AZ + tourne la base dans le sens des aiguilles d'une montre, vue de dessus. ALT + relève l'axe polaire.**

Mettez le mode atelier en marche, comme à [la première mise sous tension](#premiere-mise-sous-tension) :

| Envoyez | Doit donner |
|---|---|
| `motor x 1` | un tour de moteur, 150° au volant d'azimut, la base tourne **dans le sens horaire** d'environ 16 minutes d'arc |
| `motor y 1` | un tour de moteur, 80° au volant d'altitude, l'axe polaire **monte** d'environ 9 minutes d'arc à 48° |

Le premier mouvement après un changement de sens donne moins : c'est [la zone morte](#zone-morte). Si un axe part du mauvais côté, inversez-le dans l'onglet `Base` de la page de la carte, ou envoyez `invert x 1` (`invert y 1` pour l'altitude). Ne changez pas les fils. La carte oublie alors sa position, car elle a compté à l'envers : remettez la base sur ses repères et [dites-le lui](#position) à nouveau. Parcourez ensuite la course lentement avec `turn`, une main sur l'interrupteur général, en regardant les courroies et les câbles. Arrêtez-vous 2 tours de volant avant chaque bout : les bouts viennent avec [l'essai sous tension](#essai-fins-de-course).

<a name="limites-de-course"></a>

## Limites de course

Le firmware refuse tout mouvement qui passerait ses **limites logicielles**, avant que le moteur démarre. KStars et N.I.N.A. donnent la raison. Les [fins de course](#fins-de-course) viennent après, puis le métal.

| Axe | Butées en métal | Les fins de course s'ouvrent à | Limites logicielles du firmware |
|---|---|---|---|
| Azimut | ± 8,29° | environ −7,6 et +7,8° | **± 7°** autour du milieu |
| Altitude | 19,7 et 65,3° | environ 20,4 et 64,7° | **21 et 64°** |

- **À la main,** toute la course de 20 à 65° et de ± 8° reste libre. Au-delà d'un fin de course, les moteurs n'ont pas de courant.
- Les limites logicielles sont ¾ à 1 ¼ tour de volant avant les fins de course, pour qu'aucun ne s'ouvre en usage normal.
- La limite de 65° est importante : à la butée en métal de 65,3°, la courroie d'altitude entre de 0,09 mm dans la zone libre du télescope.
- La carte compte seulement des pas, et **elle ne voit pas les volants.** Une limite logicielle vaut ce que vaut la position que vous lui donnez.
- En mode atelier, il n'y a pas de limites logicielles.
- Si un fin de course ne marche pas et qu'un moteur arrive en butée, il cale et ronfle. **Il est assez fort pour faire des dégâts :** à 1,4 A, le moteur d'altitude pousse avec 2540 à 3320 N, et la jambe de force de la base est calculée pour 3000 N. Le moteur d'azimut pousse avec 1360 à 1770 N, et l'écrou B08 se soulève vers 550 N. Arrêtez-le, éteignez, revenez en arrière avec le volant. Les butées sont des vis qui tiennent aussi la base : [changez-les après un blocage](README.fr.md#kit-moteurs), puis repartez du milieu.

<a name="position"></a>

### Dire à la base où elle est

Le firmware ne bouge rien tant qu'il ne connaît pas la position. **Les repères** sont le trait du milieu de l'azimut et une latitude sur l'échelle, celle de votre site.

1. Interrupteur général sur OFF. Mettez les deux volants sur les repères, à la main. Interrupteur sur ON, START.
2. Sur la page de la carte, tapez la latitude et appuyez sur **On the marks**. Ou envoyez `middle 48` avec le petit programme.

Deux façons de le faire moins souvent :

- **Toujours sur ses repères.** Appuyez sur ce bouton de la page (**At power-up**), ou envoyez `start marks`. À chaque mise sous tension, la carte tient alors l'étape 1 pour faite, et KStars peut bouger la base tout de suite. **C'est une promesse que vous faites chaque soir :** oubliez-la une fois, et les limites logicielles sont fausses d'autant. Si la dernière position en mémoire est à 2° au plus des repères, le firmware resserre les limites logicielles de cet écart. Les écarts de plusieurs soirées s'ajoutent, jusqu'à ce que vous appuyiez sur **On the marks**. Si la dernière position est plus loin, ou si la somme dépasse 4°, il vous demande.
- **Personne n'a touché aux volants.** La carte garde sa dernière position. Après une mise sous tension, elle la propose, et vous la confirmez sur la page ou avec `confirm`. Après une coupure au milieu d'un mouvement, elle ne propose rien : passez par les repères.

Quand seul l'USB ou le PC redémarre, la carte garde sa position toute seule, si elle sait lire les drivers.

**Trouvez le milieu une fois, à la main, télescope démonté, interrupteur général sur OFF :**
1. Azimut : tournez doucement le volant jusqu'à une butée. Revenez de **12 tours ¾**. C'est le milieu. Tracez un trait fin sur la tranche des deux plateaux ronds.
2. Altitude : l'échelle a un trait par degré, on la lit à environ 1° près. Plus exact : allez doucement à la butée de 65,3° et revenez de **27 tours pour 48°**, 34 ¾ pour 43°, 31 ¾ pour 45° ou 16 ¼ pour 55° (calculé).

<a name="zone-morte"></a>

## La zone morte quand on change de sens

Quand un moteur change de sens, le télescope reste d'abord immobile. C'est la *course morte* du [guide de la base](README.fr.md#description), et le `Backlash` des réglages. Ce n'est **pas** du jeu dans la courroie : la courroie donne 0,1 minute d'arc au plus. Les freins tiennent le télescope par frottement, et la vis doit d'abord bander dans l'autre sens le métal, qui fait ressort.

| Zone morte calculée, frottement 0,06 (0,04 à 0,10) | Minutes d'arc | Pas |
|---|---|---|
| Azimut | **1,9 à 2,3** (1,2 à 3,8) | 370 à 450 (240 à 750) |
| Altitude à 48°, frein en arc ouvert | **1,8** (1,2 à 2,8) | 650 (450 à 1040) |
| Altitude à 48°, frein fermé, réglage léger | 2,0 (1,4 à 3,3) | 740 (510 à 1210) |
| Altitude à 48°, frein fermé, réglage lourd | 2,7 (1,9 à 4,5) | 1000 (680 à 1640) |

Le frottement de vos rondelles n'est pas connu, et le firmware n'en a pas besoin. **Il finit toujours un mouvement du même côté :** sens horaire en azimut, pôle qui monte en altitude. Pour aller dans l'autre sens, il va d'abord plus loin que la plus grande zone morte du tableau, puis il revient. Chaque correction commence et finit donc avec le métal bandé du même côté, et la zone morte ne compte plus.

Il fait ensuite un **petit retour en arrière**, un peu moins que la zone morte. Le télescope ne bouge pas, mais presque toute la force restée dans la vis est partie.

- Une correction fait donc souvent tourner le moteur en aller-retour, pendant 2 à 9 s. C'est normal.
- **Coupez la compensation des programmes,** ou laissez-la : le firmware l'ignore. Elle serait faite deux fois.
- Dans le simulateur, les corrections tombent à 0,02 minute d'arc près pour tous les frottements du tableau. Sur une vraie base, attendez-vous à moins bien : personne n'en a mesuré une.
- Le tout premier mouvement après avoir tourné les volants à la main peut être faux de la zone morte au plus. Le suivant est bon.
- Si les corrections dans un sens sont toujours trop courtes, votre frottement est plus grand que calculé. Envoyez `deadzone y 2500 320` : le premier nombre est le chemin de remontée, en pas de moteur (`x` pour l'azimut, 3000 au plus), le second est le petit retour.

<a name="chaque-nuit"></a>

## Chaque nuit

1. Interrupteur général sur OFF, frein en arc fermé (sa flèche montre la vis du pivot). À la main : azimut sur le trait du milieu, latitude à mieux que 2°.
2. **Essai du soir des fins de course, environ 15 secondes :**

   | | Faites ceci | Le ventilateur doit |
   |---|---|---|
   | a | Interrupteur général sur ON | rester arrêté |
   | b | Appuyez sur START, relâchez | démarrer, et continuer |
   | c | Appuyez sur le levier ALT. Gardez-le appuyé et appuyez sur START | s'arrêter, et rester arrêté |
   | d | Relâchez les deux. Appuyez sur START, puis sur le levier AZ+ | démarrer, puis s'arrêter |
   | e | Appuyez sur START | démarrer, et continuer |

   **Si une seule ligne ne va pas, n'utilisez pas les moteurs cette nuit.** Tournez les volants à la main, interrupteur général sur OFF, et regardez [le tableau des pannes](#pannes). Gardez les doigts loin des volants et des courroies.

   Appuyez sur le levier AZ+ avec la pointe d'un crayon ou avec une clé Allen de 3 mm, par le sud, en l'éloignant de la plaque B01 : un doigt n'y passe pas. Faites pareil pour ALT si votre doigt ne l'atteint pas.

   **Un essai du soir réussi ne prouve pas que les quatre bouts sont gardés.** Il n'essaie pas AZ−, ni la position de la came P18 et du bloc P15. Regardez les traits de peinture, faites [l'essai 2](#essai-fins-de-course) une fois par mois, télescope démonté, et restez à côté de la base.
3. [Dites à la base où elle est](#position).
4. Connectez KStars ou N.I.N.A. et alignez : les étapes sont dans le [guide KStars](../kstars/README.fr.md#alignement-polaire-avec-la-base-motorisée), et [plus bas pour N.I.N.A.](#nina) **Restez près de la base, l'interrupteur général à portée de main.**
5. Réglage lourd : ouvrez le frein en arc pour la partie fine. Clé de 6 mm, tournez en arrière **jusqu'à ce que le bras de butée du drapeau rouge touche la vis du pivot**. La vis d'altitude tient le télescope. Avec le réglage léger, vous pouvez le laisser fermé.
6. Laissez le programme finir. Attendez que plus rien ne bouge, puis **interrupteur général sur OFF**.
7. Refermez le frein en arc si vous l'avez ouvert : lentement jusqu'à la butée franche, **10 N·m** (réglage léger : 7 N·m). La flèche doit de nouveau montrer la vis du pivot, à 5° près. Cela peut déplacer la visée de 0,8 minute d'arc au plus pendant que vous serrez, et 0,6 peut rester.
8. Mesurez de nouveau l'erreur, sans correction automatique. Si la visée a bougé, ouvrez le frein, visez plus haut de l'écart que vous avez vu, et refermez-le. Si la visée est bonne, **laissez le boîtier éteint**. Les vis et les freins tiennent. Plus de chaleur, plus de bruit.

Ne rallumez pas après l'alignement : un moteur peut sauter vers son pas le plus proche, jusqu'à 0,1 minute d'arc en altitude et 0,2 en azimut (calculé).

<a name="nina"></a>

### Réglages dans N.I.N.A.

Dans le panneau OAPA de TPPA, une seule fois :

| Champ | Valeur | Pourquoi |
|---|---|---|
| `Calibration Factor`, les deux axes | **300** | l'échelle fixe de cette base |
| `Factor from` | `Steps/arcmin` | |
| `Speed (steps/s)` | 2000 | |
| `Backlash mode` | `Off` | le firmware s'en charge. Une autre valeur est ignorée |
| `Move cap (')` | 30 | la plus grande correction en une fois |
| Courant, maintien, micropas | n'y touchez pas | le firmware les ignore |

Connectez d'abord la monture, puis OAPA : TPPA cherche la carte sur tous les ports COM, et mieux vaut que celui de la monture soit déjà pris (notre conseil, pas essayé). Un mouvement refusé est seulement écrit dans le journal de N.I.N.A. : **si rien ne bouge, regardez la page de la carte.** `Controller aligns` marche aussi, un axe à la fois.

## Tourner les volants à la main

1. Arrêtez tout mouvement dans le programme et attendez que les moteurs soient immobiles.
2. **Interrupteur général sur OFF.** Le firmware coupe le courant des moteurs 5 s après chaque mouvement, mais seul cet interrupteur est sûr.
3. Tournez lentement, un tour en cinq secondes au plus vite : le moteur tourne 2,4 ou 4,5 fois plus vite que votre main. Vous sentez de petits crans : c'est l'aimant du moteur. Un moteur tourné vite à la main produit une tension et l'envoie dans le driver.
4. Ensuite, la position dans la carte est fausse. Remettez la base sur ses repères et [dites-le-lui](#position) avant d'utiliser les moteurs.

## Sécurité

- **Les volants tournent avec les moteurs**, jusqu'à 0,4 tour par seconde. Gardez les doigts, les cheveux, les écharpes et les câbles loin des volants, des courroies et des poulies. Montez les capots de courroie.
- Pas de doigts non plus entre le berceau et les joues : en usage normal, la vis pousse jusqu'à environ 1000 N (calculé).
- **N'enlevez jamais la vis du frein en arc avec le télescope monté.** C'est aussi la butée d'altitude. Pour l'ouvrir, tournez-la en arrière seulement jusqu'à ce que le bras de butée touche la vis du pivot.
- **L'interrupteur général est l'arrêt d'urgence.** Les fins de course ne le remplacent pas, et START n'est pas un bouton d'arrêt.
- **Ne contournez jamais les fins de course :** pas de pont dans la fiche END, pas de bouton START bloqué.
- En usage normal, arrêtez d'abord le mouvement, puis éteignez. Quand le 12 V est coupé pendant qu'un moteur tourne, même par un fin de course, nous calculons 18 V au plus sur le driver, et il supporte 29 V. N'en faites quand même pas une habitude.
- Jamais sans le fusible de 3 A, jamais plus de 3 A, et seulement de 11 à 15 V. La carte accepte 24 V, mais pas ce kit : le ventilateur est en 12 V.
- Ne couvrez jamais la grille ni les fentes. Si le ventilateur s'arrête, n'utilisez plus les moteurs.
- Interrupteur général sur ON, un moteur peut démarrer à tout moment, même depuis un autre PC ou un téléphone. Ne touchez pas aux volants.
- **Wi-Fi de la carte.** Elle ouvre un réseau `hemy-base-…` avec sa propre clé, différente sur chaque carte. Lisez-la avec `hemy_base.py … wifi`, par le câble USB. Qui a la clé peut bouger la base : la page et le port 2323 ne demandent pas d'autre mot de passe. Si vous n'utilisez que l'USB, coupez le Wi-Fi : `wifi off`. Interrupteur général sur OFF dès que vos mains sont sur la base.
- **Dehors, une batterie de 12 V est la meilleure source.** Une alimentation secteur doit être fermée et à double isolation, 12 V, 3 A au moins. Gardez-la, avec toutes les prises secteur, à l'abri de la rosée et de la pluie, derrière un différentiel de 30 mA. Jamais d'alimentation de laboratoire dehors.
- Ce kit n'augmente pas la charge que la monture peut porter : voir la [page des kits](../kits/README.fr.md).

<a name="firmware-public"></a>

## Ce que fait le firmware

Tout est **calculé, compilé et simulé, jamais essayé sur une carte**. La [page du firmware](firmware/README.fr.md) donne la liste des essais.

| Il doit | Comment |
|---|---|
| prendre le courant de la charge | 1000 ou 1400 mA, 10 % de maintien, remis avant chaque mouvement. Plus de 1500 mA est refusé |
| libérer les moteurs | pas de courant à la mise sous tension, ni 5 s après chaque mouvement |
| avoir des limites logicielles | 21 et 64°, ± 7°. Tout le chemin d'un mouvement est vérifié avant le départ |
| savoir quand la position n'est pas sûre | après une coupure, ou une coupure pendant un mouvement, il refuse de bouger et dit pourquoi |
| bouger un axe à la fois | d'abord l'azimut, puis l'altitude |
| relâcher la force dans les vis | petit retour à la fin : 190 pas de moteur en azimut, 320 en altitude (430 en réglage lourd). Premières valeurs, à régler par un essai |
| surveiller la chaleur des drivers | il les lit toutes les 2 s, et arrête le mouvement s'ils sont trop chauds. **Seulement si la carte sait les lire :** `drivers: ok` dans `status` |
| s'arrêter quand le PC est perdu | après 5 s de silence pendant un mouvement |
| garder le protocole OAPA 1 | KStars et TPPA marchent sans changement |

## Non confirmé

- Tout ce qui concerne une carte V1.3 : dimensions, broches, cavaliers, résistances. Et si le fabricant vend encore la carte.
- **Les fins de course :** leur circuit, leurs points de déclenchement et leurs pièces imprimées sont seulement calculés. Aucun vrai fin de course n'a été mesuré.
- **R1 et F2** sont seulement calculés. R1 laisse retomber le relais plus vite qu'une simple diode, qu'un fabricant de relais (TE) déconseille. F2 limite le courant quand un fil de fin de course touche le 0 V.
- Les vraies dimensions du relais, de son support et du bouton START.
- La chauffe des drivers de l'E4 à 1,0 et 1,4 A efficace.
- Le frottement de la base, donc la vraie zone morte, la bonne taille du petit retour et la vraie marge des moteurs.
- Si la prise USB seule alimente une V1.3. Vérifiez-le : interrupteur général sur OFF, USB branché, aucune lumière ne doit être allumée. S'il y en a une, le relais pourrait rester collé : ne branchez alors l'USB qu'après START.
- Si l'ouverture du port redémarre la carte. Le firmware est fait pour : il garde sa position s'il peut lire que les drivers n'ont jamais perdu leur 12 V.
- Si une V1.3 sait lire ses drivers par son fil unique (GPIO 15). Sinon, le firmware marche sans surveiller la chaleur ni les coupures.
- La protection de l'entrée 12 V. La carte est donnée pour 12 à 24 V, mais rien n'a été trouvé sur son fonctionnement à 11 V.
- La profondeur des prises GX12, de l'interrupteur général et du presse-étoupe derrière la paroi : 14, 18 et 8 mm sont supposés, 39 mm sont libres devant le relais.

## Sources

- Carte, dimensions, broches, tension : https://fysetc.github.io/E4 et https://github.com/FYSETC/FYSETC-E4 (plan et image des broches ; un fichier STEP de la carte est dans son dossier `hardware`, pas utilisé ici).
- Firmware OAPA 1.3.7, protocole, valeurs par défaut, règle des sens, modes de compensation : https://github.com/michelebergo/oapa-firmware (relu le 24 décembre 2026).
- TPPA, version 2.2.9.0, noms et valeurs par défaut des champs, valeurs envoyées à la connexion : https://github.com/isbeorn/nina.plugin.polaralignment (relu le 24 décembre 2026). Son journal des versions dit que l'alignement automatique avec OAPA demande TPPA 2.2.7.0 et le firmware 1.3.3 ou plus récents.
- Refroidissement du TMC2209, pas de coupure sur un moteur qui tourne : https://learn.watterott.com/silentstepstick/faq/
- Ne jamais brancher un moteur sous tension : https://www.farnell.com/datasheets/3119144.pdf
- Fins de course : fiche technique Omron D2SW, https://omronfs.omron.com/en_US/ecb/products/pdf/en-d2sw.pdf
- Relais : fiches techniques Hongfa HFV4, Panasonic CB et TE F4 A. Diode sur la bobine d'un relais : note d'application TE 13C3311.
- Broches, résistances et alimentation USB d'une V1.0 : schéma « FYSETC E4_V1.0 SCH » dans le dossier `hardware` de la page du fabricant ci-dessus.
- GX12 : https://www.olimex.com/Products/Components/Connectors/CONNECTOR-GX12-4/ (trou de 12 mm, 5 A).
- Couple, rapports, limites, zone morte, prix : calcul de conception de la base polaire, dans [`params.py`](../../../upgrades/polar-base/cad/params.py). Fins de course : [`end_switches.py`](../../../upgrades/polar-base/cad/end_switches.py). Pas, courants et chaleur : notre propre calcul.
