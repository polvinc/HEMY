# Câblage de la HEMY v2.1

[Accueil](../README.fr.md) · [HEMY v2.1](README.fr.md) · [Pièces](parts.fr.md) · [Acheter](buy.fr.md) · [Construire](build.fr.md) · **Câblage** · [Utiliser](use.fr.md) · *[In English](wiring.md)*

Soudez à l'établi. Dans la monture, il ne reste qu'à emboîter des connecteurs : le [guide de montage](build.fr.md) dit quand.

<img src="pictures/wiring.svg" width="900" alt="Tous les câbles de la monture : alimentation, pied, carte d'alimentation, carte ERB, modules, moteurs, capteurs et platine">

*Sur le schéma : supply = alimentation, power board = carte d'alimentation, push button = bouton-poussoir, saddle = platine, brake = frein. RA = AD, l'ascension droite : c'est le nom anglais, gravé et imprimé.*

> [!CAUTION]
> - **12 V seulement, de 11 à 15 V. Contrôlez le + et le − au multimètre avant le premier branchement.** La platine donne à votre caméra la tension de votre alimentation. Une batterie LiPo de quatre éléments, pleine, donne 16,8 V : c'est trop.
> - **Le + et le − inversés :** la carte d'alimentation arrête le courant pour la monture, la platine et la Polar Base (calculé). Sous une HEMY v2.0, la base a son propre câble et rien ne la protège.
> - **Débranchez l'alimentation avant d'ouvrir une porte.** Le bouton-poussoir coupe la monture et la Polar Base, pas la platine. Un moteur branché ou débranché sous tension peut détruire son circuit de commande.

## Les fusibles

Fusibles à lame, format MINI. **Jamais une valeur plus forte.** Si un fusible saute deux fois, cherchez le court-circuit.

| Fusible | Valeur | Où | Protège |
|---|---|---|---|
| **F0** | **15 A** | câble d'alimentation, à moins de 20 cm du + de la batterie. **Obligatoire** | le câble, et les fils jusqu'à la carte d'alimentation |
| **F1** | **10 A** | [carte d'alimentation](boards/power/README.md) (en anglais), derrière la porte du côté des prises | la platine, 7,5 A au plus en service |
| **F2** | **3 A** | à côté de F1 | la monture et la Polar Base |
| Base | **2 A** | boîtier sous la monture, par l'extérieur | la Polar Base. Il doit sauter avant F2 : pas de 3 A ici |

Chaque jack de la platine a aussi son fusible de 5 A, soudé sur la carte.

## Les câbles

Du fil de cuivre, jamais d'aluminium cuivré. Pour le 12 V, le rouge est le +, le noir la masse. AWG est la taille du fil : petit numéro, gros fil. XH, PA, PAL, PH, ZH et SH sont de petits connecteurs JST, avec leur nombre de contacts.

**Les longueurs viennent du modèle 3D, sans mou :** coupez 2 à 3 cm plus long, essayez, puis raccourcissez. En **gras :** la vraie longueur. « 65 + 35 » = de chaque côté du connecteur.

| Câble | De | À | Fil | Longueur, mm | Connecteurs |
|---|---|---|---|---|---|
| Alimentation | batterie | pied de la monture | 14 AWG | **1500 au plus** | XT60, femelle côté câble |
| INPUT | XT60 du pied | carte d'alimentation `IN`, par l'axe AD | 16 AWG | 170 + 45 | MR30, femelle côté pied |
| Retour pour la base | carte d'alimentation `MOUNT +` | porte-fusible du pied, par l'axe AD | 22 AWG rouge, isolant fin | 45 + 170 | le contact du milieu d'INPUT |
| SADDLE | carte d'alimentation `SADDLE` | carte 12 V de la platine, par l'axe DEC | 16 AWG | 45 + 150 | XT30, femelle côté carte d'alimentation |
| Monture | carte d'alimentation `MOUNT` | ERB, contacts 1 et 2 sous la prise verte | 22 AWG, isolant fin | 115 + 92 | PA 2 côté carte d'alimentation, PAL 2 côté ERB |
| Bouton-poussoir | carte d'alimentation `BUTTON` | plaque arrière | 26 AWG, 4 fils | 120 + 40 | PA 4 côté carte d'alimentation, PAL 4 côté bouton |
| USB | carte USB de la platine | `J8` de l'ERB, par l'axe DEC | USB 2.0 blindé, 3,5 mm de diamètre au plus, puis 26 AWG | 180 + 106 | PA 5 côté câble, PAL 5 côté ERB, puis 4 contacts au pas de 2,54 mm |
| Base, données | prise GX12, 3 et 4 | broches 4 et 5 de l'ERB, par l'axe AD | 26 AWG, blanc et bleu | 200 + 125 | le même connecteur que l'USB, contacts 4 et 5 |
| Base, 12 V | + : contact du milieu d'INPUT, fusible de 2 A. Masse : XT60 du pied | prise GX12, 1 et 2 | 22 AWG | 10 à 30 | GX12-4, broches mâles |
| Moteur AD | moteur | ERB `GEAR MOTOR` | ses 4 fils | 65 + 53 | PAL 4 côté moteur, PA 4 côté ERB, puis XH 4 |
| Moteur DEC | moteur | ERB `SELECTOR MOTOR` | ses 4 fils | 50 + 47 | PA 4 côté moteur, PAL 4 côté ERB, puis XH 4 |
| Frein | frein | module D4184, `OUT` | ses 2 fils, puis 26 AWG | 60 + 95 | PAL 3 côté frein, PA 3 côté module, celui du milieu reste vide |
| Capteur AD | capteur | ERB `ENDSTOP` | cordon tout fait, coupé | 50 | SH 4, XH 3 |
| Capteur DEC | capteur | ERB `SENSOR` | cordon tout fait, coupé | 65 | SH 4, XH 3 |
| 24 V du frein | les deux mêmes points sous la prise verte | MT3608 `IN` | 24 AWG | 53 | soudés |
| | MT3608 `OUT` | D4184 `IN` | 24 AWG | 20 | soudés, vis |
| Commande du frein | ERB `SERVO` | D4184 `TRIG` et `GND` | 26 AWG, 2 fils | 50 | XH 3, le + reste vide |
| Mémoire | module FRAM | broches de l'ERB | 28 AWG, 4 fils | 33 à 43 | barrettes au pas de 2,54 mm |
| Module Wi-Fi | module | broches de l'ERB | 28 AWG, 4 fils | 40 à 55 | barrettes au pas de 2,54 mm |
| Antenne Wi-Fi | plaque arrière | module Wi-Fi | coaxial fin | **100** | SMA, U.FL |

- **La Polar Base est alimentée après le bouton.** Son + revient de la carte d'alimentation : un seul fil de plus dans l'axe AD, et aucun connecteur de plus. Mesuré dans le modèle 3D : les fils prennent 14 % du passage de Ø 13,2 mm. Le trou `MOUNT +` de la carte fait 1,5 mm : les deux fils rouges de 22 AWG y entrent torsadés ensemble.
- Câble d'alimentation avec le fil de la liste : 1 m sans raccord (un jeu suffit), ou 1,5 m avec un raccord soudé et isolé dans chaque fil.
- Les moteurs et le frein ont un connecteur au milieu de leur câble : la plaque arrière se retire sans fer à souder.
- Les deux moteurs ont des connecteurs opposés : impossible de les échanger.
- **Bouton-poussoir :** le boîtier côté carte d'alimentation ne passe pas entre les moteurs. Passez ses quatre contacts nus, puis enfoncez-les dans le boîtier à la porte ouverte. Pour sortir la carte d'alimentation, libérez de nouveau ces quatre contacts.
- Sur la carte, `GEAR MOTOR` et `SELECTOR MOTOR` sont identiques ; `ENDSTOP`, `SENSOR` et `SERVO` aussi. **Marquez les connecteurs : MOTEUR AD, MOTEUR DEC, CAPTEUR AD, CAPTEUR DEC, FREIN.** Un capteur branché sur `SERVO` est détruit.
- Les résistances de 1 kΩ des fils de données sont dans les fils eux-mêmes, 7 cm après le connecteur, chacune sous un bout de gaine thermorétractable.
- Le câble de la monture à la Polar Base est sur [sa page](../polar-base/build.fr.md) : 4 fils, 5 mm de diamètre au plus, 0,44 m de long.

Où va quoi sur les petites cartes, et comment les préparer : [électronique de la HEMY v2.1](boards/erb/README.md) (en anglais). Références des connecteurs : [connectors-v2.1.csv](boards/erb/connectors-v2.1.csv).

## Les contacts

**Fiez-vous aux contacts, pas aux couleurs** d'un cordon tout fait.

| 12 V | + | Masse |
|---|---|---|
| XT60, XT30 | bout carré | bout aux coins coupés |
| MR30 | le contact isolé | l'autre bout |
| MR30, contact du milieu | **+ 12 V de la Polar Base,** présent seulement quand le bouton est enfoncé | |
| Jacks de la platine, ronds, 5,5 × 2,1 mm, 4 A au plus chacun | centre | extérieur |

Les autres, par numéro de contact :

| | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **GX12-4,** prise ronde de la Polar Base | **+ 12 V** | masse | données vers la base (blanc) | données de la base (bleu) | |
| **USB et BASE,** 5 contacts | masse | D+ | D− | données vers la base | données de la base |
| **Monture,** 2 contacts | **+ 12 V** | masse | | | |
| **Bouton,** 4 contacts | contact | masse | lampe + | lampe − | |
| **Frein,** 3 contacts | jaune | vide | jaune | | |
| `GEAR MOTOR`, `SELECTOR MOTOR` | noir | vert | rouge | bleu | |
| `ENDSTOP`, `SENSOR` | signal | masse | + 3,3 V | | |
| `SERVO` | commande du frein | masse | **reste vide, 5 V** | | |
| `J8`, USB | masse | D+ | D− | **reste vide, 5 V** | |
| Connecteur SH des capteurs | masse | + | vide | signal | |

Le frein se branche dans les deux sens. Les numéros de `J8` et le bout par lequel commencer : [électronique](boards/erb/README.md#connections) (en anglais). Dans le câble USB, le fil 5 V est coupé et isolé aux deux bouts ; le blindage est soudé à la masse du côté de la platine seulement.

## Contrôles au multimètre

Alimentation débranchée. « Bip » veut dire que les deux points sont reliés.

| Entre | Attendu |
|---|---|
| **Câble d'alimentation :** + de la batterie, bout carré de la XT60 | bip. Aucun sans F0 |
| + et − de ce câble | pas de bip |
| **Pied :** + de la XT60, + d'INPUT. De même pour le − | bip |
| Contact du milieu d'INPUT, contact 1 de la prise GX12 | bip. Aucun sans le fusible de 2 A |
| Contact du milieu d'INPUT, + puis − de la XT60 | **pas de bip** |
| + de la XT60, contact 1 de la prise GX12 | **pas de bip :** sinon le bouton ne coupe pas la base |
| Contact 1 de la prise GX12, contacts 2, 3 et 4 | **pas de bip** |
| + de la XT60, puis son − et le métal nu | pas de bip |
| **Carte d'alimentation :** ses propres [contrôles](boards/power/README.md) (en anglais) | |
| **Platine :** + de la XT30, + des trois sorties. De même pour le − | bip |
| + de la XT30, chaque fil du câble USB | **pas de bip :** du 12 V entrerait dans l'USB |
| − de la XT30, masse du câble USB | pas de bip |
| **ERB et modules :** leurs propres [contrôles](boards/erb/README.md#tests-without-power) (en anglais) | |
| **Monture complète,** F1 et F2 en place : chaque fusible, puis − de la XT60 et métal nu | pas de bip qui dure. Depuis la XT60 seule, un court-circuit après la carte d'alimentation ne se voit pas |
| **Monture complète :** − de la XT60 et métal nu du boîtier (touchez un filetage : l'anodisation ne conduit pas) | notez : bip ou pas de bip |

**Première mise sous tension,** sans télescope, sur une alimentation de laboratoire réglable, achetée ou prêtée : 13 V, limitée à 0,5 A. Pas sur une batterie : elle ne limite pas le courant. Débranchez-la avant de toucher à un fusible :

1. F1 et F2 enlevés : 13 V à l'entrée des deux porte-fusibles, moins de 5 mA.
2. F2 en place, bouton enfoncé : le bouton s'allume et la carte démarre. Le tout premier démarrage dure 40 secondes.
3. F1 en place : 13 V aux trois sorties de la platine, avec la bonne polarité.
4. Polar Base débranchée, son fusible de 2 A en place. Entre les contacts 1 et 2 de la prise GX12 : 13 V bouton enfoncé, moins de 3 V bouton relevé. Entre les contacts 4 et 2, bouton enfoncé : 3,0 à 3,4 V. Sinon, ne branchez pas la base.
5. Limite à 3 A : date, heure et lieu, **La monture est au départ**, lancez le suivi, puis faites tourner chaque moteur.

## Bon à savoir

- **Un seul USB à la fois.** La prise USB-C de l'ERB et celle de la platine sont la même ligne : jamais deux ordinateurs ensemble.
- **Le cavalier JP2 de l'ERB reste retiré pour toujours,** et le fil 5 V du câble USB reste coupé.
- **Un nouveau programme se charge sans rien ouvrir :** [comment](../firmware/README.fr.md#hemy-v21).
