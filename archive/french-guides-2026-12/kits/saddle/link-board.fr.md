# Carte de liaison – les deux prises USB et les capteurs

*[In English](../../../../upgrades/saddle/link-board.md) · [Tous les kits](../README.fr.md)*

> [!IMPORTANT]
> **Prototype : jamais fabriquée, jamais montée.** Tout est calculé ou vérifié sur le modèle 3D. Les longueurs de câble sont des premières valeurs, à essayer. Faites d'abord les [essais sur table](../../../../upgrades/saddle/boards/linkboard/README.md#bench-tests) (en anglais).

Cette petite carte remplace l'adaptateur USB `PCB09`. Elle sert aux kits [Platine](README.fr.md) et [Home](../homing/README.fr.md), ensemble ou séparément.

- **La prise USB de la carte mère fonctionne de nouveau, platine branchée.** Sans cette carte, le câble de la platine la rend muette.
- Le câble USB de la platine se débranche : plus de soudure USB à défaire. Pour enlever tout à fait le tiroir, il faut toujours dessouder la XT30, ou retirer le tube, comme dans le guide du kit Platine.
- Les deux capteurs du kit Home se branchent par une fiche. Il reste quatre fils à souder sur `H1`, au lieu de six.

<img src="../../../../upgrades/saddle/pictures/link-board-mounted.png" width="820" alt="Vue 3D par-dessous : la carte de liaison est branchée sous la carte mère, entre les drivers des moteurs et le moteur DEC. J3 et J4 regardent la poulie DEC, J2 le côté opposé au moteur DEC, J5 est de l'autre côté de la carte">

*Vue 3D par-dessous, moteurs cachés. 1 : bornier du moteur AD. 2 : bornier du moteur DEC. 3 : grande poulie DEC.*

## Utiliser les deux prises USB

| Ordinateurs branchés | Qui commande la monture |
|---|---|
| carte mère seule | lui |
| platine seule | lui |
| les deux | **toujours celui de la carte mère.** L'autre ne voit rien |
| on débranche celui de la carte mère | celui de la platine reprend seul, en une seconde ou deux. Reconnectez votre logiciel |

> [!WARNING]
> **Avant de brancher un ordinateur sur la carte mère, débranchez le câble USB de la platine.** Laissez la monture allumée. Attendez que cet ordinateur voie la monture. Rebranchez ensuite la platine.
>
> Avec un câble USB-C vers USB-C, un ordinateur ne se connecte pas s'il trouve déjà du 5 V sur la prise. Les deux ordinateurs perdent alors la monture, sans dégât. Si cela arrive : débranchez les deux, puis branchez d'abord côté carte mère.

- Quand vous avez fini, débranchez le câble **sur la carte mère**, pas sur l'ordinateur. Un câble laissé là, l'autre bout libre, gêne la platine.
- Ne laissez pas d'ordinateur éteint sur la prise de la carte mère.
- Un hub, sur l'une ou l'autre prise, doit avoir sa propre alimentation.
- Laissez l'option `HEMY_USB_FULL_SPEED` sur `OFF`.

## Pièces

| Pièce | Quantité | Usage |
|---|---|---|
| [Carte de liaison](../../../../upgrades/saddle/boards/linkboard/README.md) (en anglais) | 1 | Se branche sur `U13` |
| Boîtier JST GH 5 contacts, GHR-05V-S | 1 | Câble USB de la platine |
| Fils 28 AWG déjà sertis pour JST GH | 5 | Même usage. Ne sertissez pas vous-même sans la bonne pince |
| Câble à fiche JST SH 4 broches, 100 mm (« Qwiic ») | 1 | Fils vers `H1` |
| Câbles à **deux** fiches JST SH 4 broches, 300 et 200 mm | 1 de chaque | Capteurs AD et DEC du kit Home. À la place des deux câbles à une fiche de ce kit |

Gardez l'entretoise de 11 mm et sa vis M3x6.

## Sur l'établi

### Carte USB de la platine

1. Fermez **JP1** avec une goutte d'étain. **Avec l'ancien adaptateur PCB09, JP1 doit rester ouvert :** sinon, le 5 V de deux ordinateurs peut se rejoindre.
   Contrôle, rien de branché : pointe **rouge** sur P5, pointe **noire** sur le bout de R3 le plus proche de R2. Il doit y avoir un bip.

### Câble USB

Ces étapes remplacent les étapes 20 à 24 de l'établi du [guide du kit Platine](README.fr.md#câble-usb-et-adaptateur).

2. Mesurez **110 mm du bout du tube DEC au dos de la fiche GH**. C'est une première valeur. Coupez le câble **97 mm** après le bout du tube, puis retirez les **15 derniers mm** de sa gaine : elle s'arrête alors à 82 mm.
3. Coupez les fils sertis à 20 mm. Raccourcissez les fils pour que le dos de la fiche arrive **28 mm** après la fin de la gaine. Soudez-les bout à bout aux fils du câble, avec une gaine thermorétractable fine sur chacun. Enfoncez-les dans le boîtier :

   | Contact | Signal | Fil du câble USB |
   |---|---|---|
   | 1 | +5 V | rouge |
   | 2 | D− | blanc |
   | 3 | D+ | vert |
   | 4 | masse | noir |
   | 5 | blindage | fil de drain ou tresse, avec un petit fil isolé |

   > [!CAUTION]
   > - **Ne reliez jamais le blindage (5) et la masse (4) :** le fusible de la carte ne servirait plus à rien.
   > - Fiez-vous aux contacts, pas aux couleurs des fils achetés.

4. Collez une bande de ruban autour de la gaine du câble, son milieu à **34 mm** du dos de la fiche. Ce repère ira sous le collier du haut.

### Fils vers H1

La carte mère doit être sur la table :

- **avec le kit Home,** faites les étapes 5, 9 et 10 au chapitre 2 de [son guide](../homing/README.fr.md), après son chapitre 1 ;
- **sans le kit Home,** faites les étapes 5 et 9 quand la plaque supérieure est posée à côté de la monture : étape 7 du guide du kit Platine ou étape 15 du guide du kit Alimentation, dans leur partie sur la monture. Laissez les deux axes en position home. Repérez les fiches des deux moteurs, débranchez-les et emportez la plaque avec sa carte. Après l'étape 9, reposez la plaque à côté de la monture et rebranchez les deux moteurs.

5. Coupez une fiche du câble de 100 mm. Gardez 60 à 70 mm de fil du côté de l'autre fiche. Soudez sur `H1` :

   | Contact de la fiche | Couleur habituelle | Broche H1 |
   |---|---|---|
   | 1 | noir | **1**, la pastille carrée |
   | 2 | rouge | **7** |
   | 3 | bleu | **3**, capteur AD |
   | 4 | jaune | **4**, capteur DEC |

   **Ne coupez pas le fil bleu :** ici, il sert. Soudez ces quatre fils même sans le kit Home. La carte sait ainsi quand la monture est éteinte, et n'envoie alors pas de 5 V au Teensy.

### Contrôles au multimètre

Rien n'est branché. Sortez le tiroir de 25 mm pour atteindre les pastilles de la carte USB.

6. **Fiche GH hors de la carte.** Il doit y avoir un bip, un à un : P5 avec le contact 1, P4 avec le 2, P3 avec le 3, P2 avec le 4, P1 avec le 5. **Aucun** autre bip, surtout entre 4 et 5. **Ne sautez pas ce contrôle :** un +5 V et une masse échangés peuvent détruire votre ordinateur.
7. **Aucun** bip entre le + de la prise XT60 et un contact de la fiche GH. Aucun bip entre le − de la prise XT60 et le contact 4.
8. Faites les étapes 26 à 28 de l'établi du guide du kit Platine. À l'étape 28, le bip doit être entre la coque de la prise USB-C et le contact 4 de la fiche GH.
9. Sur `H1`, ces paires ne doivent **pas** biper : 1-3, 1-7, 2-4, 3-4, 3-5, 4-6, 5-7. Ensuite, fiche des fils de `H1` hors de la carte, il doit y avoir un bip, un à un : contact 1 de la fiche avec la broche 1 de `H1`, contact 2 avec la broche 7, contact 3 avec la broche 3, contact 4 avec la broche 4. **Ne sautez pas ce contrôle, même sans le kit Home :** si le noir et le rouge sont échangés, la carte met le 5 V de la carte mère en court-circuit.
10. **Kit Home seulement.** Sur chaque câble à deux fiches, il doit y avoir un bip entre le contact 1 d'une fiche et le contact 1 de l'autre, et entre le 4 et le 4. Branchez ensuite la carte pour le chapitre 3 du guide du kit Home, alimentation débranchée : fils de `H1` sur **J5**, carte sur `U13` avec sa vis, câble AD sur **J3**, câble DEC sur **J4**, rien dans J2. Faites le chapitre 3 : le 5 V se mesure sur la fiche libre de chaque câble de capteur. Câble AD débranché, environ 0,6 V sur la broche 3 de `H1`, c'est normal. Débranchez ensuite l'alimentation, et retirez la carte et les deux câbles.

## Sur la monture

Alimentation et câbles USB débranchés. Suivez le guide de votre kit. Les étapes citées ci-dessous sont celles de sa partie sur la monture, pas celles de l'établi.

**Quand la plaque supérieure est posée à côté de la monture** (étape 7 du guide du kit Platine, étape 15 du guide du kit Alimentation, étape 26 du guide du kit Silence, étape 19 du chapitre 4 du guide du kit Home), faites les étapes 1 à 3. Avec la plaque ouverte de 6 cm seulement, il n'y a pas la place.

1. **Écartez les câbles des antennes GPS et Wi-Fi** et attachez-les. Ils passent aujourd'hui à la place de la carte, entre les deux drivers.
2. Vissez les fils du moteur DEC et serrez-les : la carte cachera leurs vis.
3. Collez un morceau de ruban polyimide sur **F1**, au dos de la carte. En cas de panne, il monte à 125 °C.

**À l'étape où votre guide branche l'adaptateur USB,** faites les étapes 4 à 12.

4. Branchez les fils de `H1` dans **J5**, au dos de la carte. Repliez leur mou à plat entre les deux cartes, du côté de J5, jamais sur F1, et tenez-le avec du ruban polyimide. Aucune boucle ne doit dépasser du bord de la carte vers la poulie DEC.
5. Branchez la carte sur `U13`, à fond, puis serrez doucement sa vis M3x6. Si le trou n'est pas en face de l'entretoise, la carte est mal placée : retirez-la. N'utilisez jamais la carte sans sa vis.
6. Kit Home : branchez le capteur **AD sur J3** et le capteur **DEC sur J4**. Mettez un point de couleur différente sur chaque fiche et à côté de sa prise.

   > [!CAUTION]
   > La poulie et la courroie DEC tournent juste sous ces deux fiches : il reste 2,6 mm (calculé).
   > - Dès la sortie des fiches, repliez les fils **vers le haut**, du côté opposé à la poulie, et tenez-les au bord de la carte avec du ruban polyimide.
   > - Amenez-les vers l'entretoise en passant **entre les deux cartes**, à côté du bornier du moteur DEC, jamais par-dessus. Le mou va au-dessus du moteur AD, avec les autres fils.
   > - Rien ne doit pendre plus bas que les fiches, et aucun fil ne doit passer sous la carte.

7. Refermez la plaque supérieure comme le dit votre guide : étape 31 du guide du kit Platine, étape 45 du guide du kit Alimentation ou étape 28 du guide du kit Silence. Laissez la plaque latérale A démontée. Si ce n'est pas encore fait, retenez le berceau du kit Alimentation avec du ruban et couchez la monture sur la plaque latérale B, comme à l'étape 24 du guide du kit Platine.
8. Si vous avez fait les contrôles du 12 V à l'étape 23 du guide du kit Platine, passez à l'étape 9. Sinon, faites-les maintenant (première partie, « Monture encore ouverte »), fiche GH **hors de J2** et entourée de ruban. Avec le kit Alimentation : F1 en place, **F2 retiré**. IN1 peut rester branché : sans F2, il ne reçoit rien. Sans le kit Alimentation : interrupteur de la monture éteint. Débranchez ensuite l'alimentation et, avec le kit Alimentation, remettez F2 (5 A).
9. Alimentation débranchée, retirez le ruban de la fiche GH. Vérifiez encore une fois qu'aucun de ses cinq contacts ne bipe avec le + de la prise XT60. Enfoncez-la ensuite dans **J2**, par l'ouverture de la plaque latérale A.
10. Réglez la boucle comme à l'étape 32 du guide du kit Platine, mais avec ces valeurs : du collier du haut au dos de la fiche, **32 à 36 mm**. La gaine s'arrête environ 6 mm après ce collier. Le mou va dans la boucle du bas, environ 52 mm. Serrez ensuite le collier du haut, puis celui du bas, comme à l'étape 33.
11. Faites les étapes 34 et 35 du guide du kit Platine : axe DEC à la main de −180° à +180°, 20 fois, puis l'essai au carton (avec le kit Home, le contrôle à l'œil). Il doit rester **2 mm** partout entre la poulie DEC et le câble USB, les fils des capteurs et les fils de `H1`.
12. Faites le contrôle des câbles et remettez la plaque latérale A, comme à l'étape 36 du guide du kit Platine. Continuez ensuite avec votre guide : étape 37 du guide du kit Platine, dernier point de l'étape 46 du guide du kit Alimentation, ou étape 30 du guide du kit Silence.

## Essais

Sans télescope, alimentation 12 V limitée à 1 A pour la première mise sous tension.

- [ ] Un ordinateur sur la carte mère seule : il voit la monture
- [ ] Un ordinateur sur la platine seule : il voit la monture
- [ ] Platine branchée, puis la carte mère avec la [règle ci-dessus](#utiliser-les-deux-prises-usb) : celui de la carte mère prend la main
- [ ] On débranche celui de la carte mère : la platine reprend
- [ ] Flasher le firmware une fois par chaque prise, 12 V allumé
- [ ] Kit Home : contrôle des drapeaux du [guide du kit Home](../homing/README.fr.md)

## Si quelque chose ne va pas

| Ce que vous voyez | À vérifier |
|---|---|
| Aucun des deux ordinateurs ne voit la monture | Débranchez les deux. Branchez d'abord la carte mère. Pas de hub sans alimentation |
| La prise de la platine ne marche pas | Un câble est-il resté dans la carte mère ? La monture est-elle allumée ? La fiche est-elle dans J5 ? Les pastilles `OFF` sont-elles libres ? |
| **La platine n'a plus ni USB ni 12 V** | **Coupez l'alimentation. Le gros fil de masse de la platine est peut-être cassé :** contrôlez-le avant de rallumer |
| Le chiffre AD ou DEC de `:hD#` ne change jamais | Fiches J3 et J4 inversées, ou fiche de `H1` dans la mauvaise prise |

## Limites

- **Contrôlez toujours les deux fils de masse une fois par an :** celui de la platine et celui de la carte mère (`IN1`). Le fusible de la carte limite les dégâts, il ne remplace pas ce contrôle.
- Un ordinateur portable **sur sa batterie**, branché à la platine : alimentation de la monture de **14 V au plus**.
- Câble 12 V de l'ordinateur de la platine : 1 m au plus, en 20 AWG ou plus gros. Branchez son 12 V d'abord, son USB ensuite.
- Une platine **v2.0** avec cette carte n'a pas été étudiée.

## Revenir à l'adaptateur PCB09

**Rouvrez JP1** sur la carte USB de la platine. Coupez ensuite la fiche GH et soudez le câble à l'adaptateur, comme aux étapes 20 à 28 de l'établi du guide du kit Platine, contrôles compris. Le câble sera trop court pour les longueurs de ce guide : prévoyez-en un neuf.

Dessoudez les quatre fils de `H1` : leur fiche porterait du 5 V, libre dans la monture. Avec le kit Home, soudez ensuite deux câbles à une fiche sur `H1`, comme au chapitre 2 de son guide.
