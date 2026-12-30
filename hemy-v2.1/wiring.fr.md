# Câblage de la HEMY v2.1

[Accueil](../README.fr.md) · [HEMY v2.1](README.fr.md) · [Pièces](parts.fr.md) · [Acheter](buy.fr.md) · [Construire](build.fr.md) · **Câblage** · [Utiliser](use.fr.md) · *[In English](wiring.md)*

Soudez à l'établi. Dans la monture, il ne reste qu'à emboîter des connecteurs : le [guide de montage](build.fr.md) dit quand.

<img src="pictures/wiring.svg" width="900" alt="Tous les câbles de la monture : alimentation, pied, carte à fusibles, carte de liaison, carte principale, moteurs, capteurs, antennes et platine">

*Sur le schéma : supply = alimentation, fuse board = carte à fusibles, link board = carte de liaison, main board = carte principale, saddle = platine, brake = frein. RA = AD, l'ascension droite : c'est le nom anglais, gravé et imprimé.*

> [!CAUTION]
> - **12 V seulement, de 11 à 15 V. Contrôlez le + et le − au multimètre avant le premier branchement.** La platine donne à votre caméra la tension de votre alimentation. Une batterie LiPo de quatre éléments, pleine, donne 16,8 V : c'est trop.
> - **Une inversion du + et du − peut détruire la Polar Base.** La carte à fusibles ne protège que la monture et la platine.
> - **Débranchez l'alimentation avant d'ouvrir une porte.** Le bouton-poussoir ne coupe ni la platine, ni la Polar Base. Un moteur branché ou débranché sous tension peut détruire son circuit de commande.

## Les fusibles

Fusibles à lame, format MINI. **Jamais une valeur plus forte.** Si un fusible saute deux fois, cherchez le court-circuit.

| Fusible | Valeur | Où | Protège |
|---|---|---|---|
| **F0** | **15 A** | câble d'alimentation, à moins de 20 cm du + de la batterie. **Obligatoire** | le câble, et les fils jusqu'à la carte à fusibles |
| **F1** | **10 A** | carte à fusibles, derrière la porte du côté des prises | la platine, 7,5 A au plus en service |
| **F2** | **5 A** | à côté de F1 | la monture |
| Base | **3 A** | boîtier sous la monture, par l'extérieur | la Polar Base |

Chaque jack de la platine a aussi son fusible de 5 A, soudé sur la carte.

## Les câbles

Du fil de cuivre, jamais d'aluminium cuivré. Pour le 12 V, le rouge est le +, le noir la masse. AWG est la taille du fil : petit numéro, gros fil. XH, PA, PAL, PH, ZH et SH sont de petits connecteurs JST, avec leur nombre de contacts.

**Les longueurs viennent du modèle 3D, sans mou :** coupez 2 à 3 cm plus long, essayez, puis raccourcissez. En **gras :** la vraie longueur. « 65 + 35 » = de chaque côté du connecteur.

| Câble | De | À | Fil | Longueur, mm | Connecteurs |
|---|---|---|---|---|---|
| Alimentation | batterie | pied de la monture | 14 AWG | **1500 au plus** | XT60, femelle côté câble |
| INPUT | XT60 du pied | carte à fusibles `IN`, par l'axe AD | 16 AWG | 170 + 45 | MR30, femelle côté pied |
| SADDLE | carte à fusibles `SADDLE` | carte 12 V de la platine, par l'axe DEC | 16 AWG | 45 + 150 | XT30, femelle côté fusibles |
| Monture | carte à fusibles `IN1` | carte de liaison J7 | 22 AWG | 140 | XH 2, rouge |
| USB | carte USB de la platine | carte de liaison J4, par l'axe DEC | USB 2.0 blindé, 3,5 mm de diamètre au plus | 175 + les fils dénudés | PA 5 |
| Base, 12 V | XT60 du pied, fusible 3 A | prise GX12, 1 et 2 | 16 AWG jusqu'au fusible, puis 22 | 10 à 30 | GX12-4, broches mâles |
| Base, données | prise GX12, 3 et 4 | carte de liaison J5, par l'axe AD | 26 AWG, blanc et bleu | 240 | PA 2 |
| Moteur AD | moteur | carte principale `MOT1` | ses 4 fils | 65 + 35 | PAL 4 côté moteur, PA 4 côté carte |
| Moteur DEC | moteur | carte principale `MOT2` | ses 4 fils | 50 + 38 | PA 4 côté moteur, PAL 4 côté carte |
| Frein | frein | carte du frein `P3` | ses 2 fils | 60 + 77 | PAL 2 côté frein, PA 2 côté carte |
| Capteur AD | capteur | carte de liaison J8 | cordon tout fait | **120** | SH 4, ZH 3 |
| Capteur DEC | capteur | carte de liaison J9 | cordon tout fait | **120** | SH 4, PH 4 |
| Bouton-poussoir | plaque arrière | carte de liaison J6 | 26 AWG, 3 fils | 45 | XH 3, noir |
| Module Wi-Fi | module | carte principale `H2` | 28 AWG, 6 fils | **100** | 2 × 4 broches, 2,54 mm |
| Antenne Wi-Fi | plaque arrière | module Wi-Fi | coaxial fin | **100** | SMA, U.FL |
| Antenne GPS | plaque du dessus | carte principale `JP1` | son cordon | **100** | U.FL |

- Câble d'alimentation avec le fil de la liste : 1 m sans raccord (un jeu suffit), ou 1,5 m avec un raccord soudé et isolé dans chaque fil.
- Les moteurs et le frein ont un connecteur au milieu de leur câble. Côté carte, les fils vont dans un bornier à vis, avec des embouts sertis.
- Les deux moteurs ont des connecteurs opposés : impossible de les échanger.
- Les deux capteurs ont le même petit connecteur : **marquez les cordons AD et DEC.**
- Le câble de la monture à la Polar Base est sur [sa page](../polar-base/build.fr.md) : 4 fils, 5 mm de diamètre au plus, 0,44 m de long.

La plupart des connecteurs vont sur la [carte de liaison](boards/linkboard/README.md) (page en anglais). Références : [connectors-v2.1.csv](boards/linkboard/connectors-v2.1.csv).

## Les contacts

**Fiez-vous aux contacts, pas aux couleurs** d'un cordon tout fait.

| 12 V | + | Masse |
|---|---|---|
| XT60, XT30 | bout carré | bout aux coins coupés |
| MR30 | le contact isolé | l'autre bout. Celui du milieu reste vide |
| Jacks de la platine, ronds, 5,5 × 2,1 mm, 4 A au plus chacun | centre | extérieur |

Les autres, par numéro de contact :

| | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **GX12-4,** prise ronde de la Polar Base | **+ 12 V** | masse | données vers la base (blanc) | données de la base (bleu) | |
| **J4,** USB | + 5 V | D− | D+ | masse | blindage |
| **J5,** Polar Base | vers la base | de la base | | | |
| **J6,** bouton | masse, lampe − | lampe + | contact | | |
| **J7,** 12 V | masse | **+ 12 V** | | | |
| **J8,** capteur AD | masse | + 5 V | signal | | |
| **J9,** capteur DEC | masse | + 5 V | vide | signal | |
| Connecteur SH des capteurs | masse | + 5 V | vide | signal | |
| `MOT1`, `MOT2` | bleu | rouge | noir | vert | |
| `P3`, frein | jaune | jaune | | | |

J4 à J9 : le contact 1 a la pastille carrée. Le frein se branche dans les deux sens.

`H2`, Wi-Fi : 1 = RX, 2 = 3,3 V, 3 = IO9, 4 = reset, 7 = masse, 8 = TX, chacun vers le même contact du module. Coupez les broches 5 et 6.

## Contrôles au multimètre

Alimentation débranchée. « Bip » veut dire que les deux points sont reliés.

| Entre | Attendu |
|---|---|
| **Câble d'alimentation :** + de la batterie, bout carré de la XT60 | bip. Aucun sans F0 |
| + et − de ce câble | pas de bip |
| **Pied :** + de la XT60, + d'INPUT. De même pour le − | bip |
| + de la XT60, contact 1 de la prise GX12 | bip. Aucun sans le fusible de 3 A |
| Contact 1 de la prise GX12, contacts 2, 3 et 4 | **pas de bip** |
| + de la XT60, puis son − et le métal nu | pas de bip |
| **Carte à fusibles** sans F1 ni F2 : + de `IN`, contact de droite de F1 | pas de bip, jamais 0 Ω |
| Les mêmes en position « diode », pointe rouge sur `IN` | 0,4 à 0,7 V. Rien avec les pointes inversées |
| **Platine :** + de la XT30, + des trois sorties. De même pour le − | bip |
| + de la XT30, chaque contact du connecteur J4 | **pas de bip :** du 12 V entrerait dans l'USB |
| − de la XT30, contact 4 du connecteur J4 | pas de bip |
| **Monture complète,** F1 et F2 en place : chaque fusible, puis − de la XT60 et métal nu | pas de bip qui dure. Depuis la XT60 seule, un court-circuit après la carte à fusibles ne se voit pas |
| **Monture complète :** − de la XT60 et métal nu du boîtier (touchez un filetage : l'anodisation ne conduit pas) | notez : bip ou pas de bip |

« De droite » : carte tenue composants vers vous, ses six pastilles à gauche.

**Première mise sous tension,** sans télescope, sur une alimentation de laboratoire réglable, achetée ou prêtée : 13 V, limitée à 0,5 A. Pas sur une batterie : elle ne limite pas le courant. Débranchez-la avant de toucher à un fusible :

1. F1 et F2 enlevés : 13 V sur le contact de droite des deux porte-fusibles, moins de 5 mA.
2. F2 en place, bouton enfoncé : le bouton s'allume et la carte démarre.
3. F1 en place : 13 V aux trois sorties de la platine, avec la bonne polarité.
4. Polar Base débranchée : 3,0 à 3,4 V entre les contacts 4 et 2 de la prise GX12. Sinon, ne branchez pas la base.
5. Limite à 5 A : date, heure et lieu, **La monture est au départ**, lancez le suivi, puis faites tourner chaque moteur.

## Bon à savoir

- **Un seul USB à la fois.** Pour la prise de la carte principale, ouvrez une porte et débranchez d'abord J4.
- **L'interrupteur `PS1` de la carte principale reste toujours sur ON.**
