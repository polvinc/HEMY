# Acheter la HEMY v2.1

[Accueil](../README.fr.md) · [HEMY v2.1](README.fr.md) · [Pièces](parts.fr.md) · **Acheter** · [Construire](build.fr.md) · [Câblage](wiring.fr.md) · [Utiliser](use.fr.md) · *[In English](buy.md)*

> [!NOTE]
> **L'électronique a changé le 31 décembre 2026.** Pour la monture, achetez la liste de la [carte ERB](boards/erb/README.md#buy) (en anglais). Elle remplace PCB01, PCB04, PCB05, PCB06, SB-link, PW-fuse, le Pololu 5388, C17, B03 et C23 des listes ci-dessous. F2 est maintenant un fusible de 3 A.

Six commandes et deux petits colis, dans cet ordre. Chaque ligne donne la quantité, le choix exact et le lien.

| Ordre | Boutique | Quoi | Lignes | Environ |
|---|---|---|---|---|
| 1 | [AliExpress](#1-aliexpress) | réducteurs, moteurs, frein, courroies, module Wi-Fi | 24 | 330 EUR + 21 USD, 16 petites lignes sans prix |
| 2 | [DigiKey](#2-digikey) | processeur, commande des moteurs, bouton-poussoir, fils | 13 | 125 EUR hors TVA |
| 3 | [JLCPCB](#3-jlcpcb-et-lcsc), et sa boutique sœur LCSC | sept cartes, petite électronique | 7 + 65 | 85 USD les cartes, 207 USD pour les assembler (calculé), 56 USD chez LCSC, le tout hors TVA |
| 4 | [Bricovis](#4-bricovis) | vis, écrous, rondelles, colle | 41 | 56 EUR |
| 5 | [123roulement](#5-123roulement) | roulements, joints | 5 | 17 EUR |
| 6, **en dernier** | [JLCCNC et JLC3DP](#6-jlccnc-et-jlc3dp-en-dernier) | pièces en métal et pièces imprimées | 12 + 17 | 325 EUR + 169 USD hors TVA, 7 pièces imprimées sans prix |
| + | [Deux petits colis](#deux-petits-colis), un [magasin près de chez vous](#près-de-chez-vous) | un module, une antenne ; poignée, silicone | 3 + 15 | 27 EUR, l'antenne et 14 petites lignes sans prix |

**En tout, environ 1420 EUR,** 1 USD compté pour 1 EUR. Non compris :

- le port, et un [contrepoids](#options) ;
- la TVA de DigiKey, LCSC et JLC : environ 190 EUR (calculé) ;
- la douane. Hors de l'UE, comptez [5 EUR de droits et de frais](https://www.douane.gouv.fr/petits-colis-ce-qui-change-pour-vos-achats-en-ligne) par sorte de marchandise dans un colis jusqu'à 150 EUR. Au-dessus, les droits ordinaires plus 2 EUR par sorte (30 déc.) ;
- les 3 USD que [LCSC ajoute](https://www.lcsc.com/help-center/faq/handling-fee) à une commande de moins de 15 USD de marchandise ;
- le surcoût des puces que JLCPCB doit [trouver ailleurs](#à-regarder-dabord) ;
- les lignes sans prix, dont l'antenne GPS.

**Prix lus le 29 décembre 2026,** pour la France. Une autre date est écrite à côté de son prix. **~** = vu seulement dans une page de recherche. Un tiret = pas lu. Toutes les petites pièces en une liste : [tableur](downloads/HEMY-v2.1_4-shopping-list.csv?raw=true) (en anglais).

**Vous construisez aussi la [Polar Base](../polar-base/buy.fr.md) ?** Les mêmes boutiques : mettez les deux listes dans les mêmes paniers.

## Acheter, mesurer, puis commander le métal

1. **Commencez par la carte principale :** deux de ses puces sont épuisées, et deux de la carte du frein. Achetez d'abord ces quatre puces, par le *Global Sourcing* de JLCPCB ([comment faire](#à-regarder-dabord)), et rien d'autre avant de savoir s'il peut les trouver. Un doute sur une puce ? [Demandez-nous](https://discord.gg/SYYkTSaXZt). Puis passez les commandes 1 à 5 et les petites. Les cartes assemblées PCB01 et PCB05 attendent que les puces soient dans votre bibliothèque de composants.
2. Mesurez ce qui arrive, avec ce tableau : le métal est dessiné autour de ces pièces.
3. Tout est bon ? Passez la commande 6. **Un seul jeu, pas cinq.**

| À mesurer | Bon | Sinon |
|---|---|---|
| Réducteurs, extérieur de la couronne de sortie | 64,0 mm | plus grand : ne commandez pas |
| Réducteurs, corps, la partie qui entre dans la plaque | 80,0 mm | plus grand : dans les remarques de SB-01 et SB-02, remplacez 80.2 par votre mesure + 0,20 |
| Réducteurs, bossage rond au centre de la couronne | 45,0 mm | plus grand : dans les remarques de SB-10 et SB-11, remplacez 45.1 par votre mesure + 0,10 |
| Réducteurs, arbre creux | 19 mm à l'intérieur. Il dépasse de 8,5 mm, 8,7 au plus | ne commandez pas |
| Réducteurs, couronne de sortie | 16 taraudages libres, 4 vis noyées. **N'enlevez jamais ces quatre vis** | ne commandez pas |
| Moteurs C07, longueur du corps | 40 mm au plus | ne commandez pas |
| Entretoises C11, filetage mâle | 4 mm | plus long, il peut toucher le fond de son trou dans le moteur : prenez-en d'autres |
| Axe du frein C08 | 5 mm, long de 40 mm, avec son méplat | prenez-en un autre |
| Courroies C03 et C04 | largeur 6 mm, 83 et 100 dents (166 et 200 mm) | prenez-en d'autres |
| Poulies C01 et C02 | 16 et 20 dents, alésage 5 mm | prenez-en d'autres |
| Molettes C20 | tête de 32,5 mm au plus, col sous la tête de 3,4 mm au moins, vis de 40 mm | prenez-en d'autres : une tête plus grande passe trop près du boîtier, un col plus court bute sur la platine |
| Bouton-poussoir | passe dans un trou de 16,2 mm, son écrou dans une poche ronde de 23 mm | donnez vos deux cotes dans la remarque de SB-04 |
| Prise XT60, ses deux oreilles | 3,8 à 4,2 mm d'épaisseur, 27 mm d'un bout à l'autre au plus | prenez une autre XT60E1-M |

Quelque chose ne va pas ? [Écrivez-nous](https://github.com/polvinc/HEMY/issues).

## À regarder d'abord

| Pièce | Ce que nous avons trouvé | Que faire |
|---|---|---|
| **Carte principale PCB01,** puces DPS1135 et AP63203WU-7 | DPS1135 : **rupture de stock** chez JLCPCB, LCSC et DigiKey. DigiKey en attend 4000 le 22 février 2027. AP63203WU-7 : 2 chez JLCPCB, qui en vend 7 au moins, aucune chez LCSC (30 déc.) | Achetez d'abord C2150216 et C780769 par le [Global Sourcing](https://jlcpcb.com/help/article/how-to-use-jlcpcb-global-sourcing-parts-service) : JLCPCB achète la puce ailleurs pour vous. Deux de chaque au moins, pour deux cartes. Attendez qu'elles soient dans votre bibliothèque de composants (*parts library*), 9 à 20 jours ouvrés, **puis** commandez l'assemblage. **Réglez ce point avant d'acheter le reste** |
| Carte du frein PCB05, puces SDB628 et DRV103H | Aucune chez JLCPCB | Même démarche, avant l'assemblage : C77805 et C544418, deux de chaque au moins. DigiKey a la [DRV103H](https://www.digikey.fr/en/products/detail/texas-instruments/DRV103H/390444), 7,65 EUR. [MT3608](https://jlcpcb.com/partdetail/C84817) semble équivalente à SDB628 : comparez les broches dans les deux fiches techniques |
| HM-sensor, puce SN74LVC1G17 | JLCPCB en a 3, deux panneaux en demandent 4 | C19829662 a le même numéro, chez un autre fabricant : comparez les fiches techniques |
| Antenne GPS C17 | RS ne l'a plus le 30 décembre 2026 et la retire de la vente. Celle de DigiKey, large de 27,2 mm, n'entre pas dans l'ouverture de 27,0 mm | La remplaçante n'est pas encore choisie. Elle doit être active, de 25 × 25 mm, avec un cordon de 100 mm ou plus et une fiche U.FL. À essayer en premier, pas encore essayée : [Quectel YFGA025E3AM](https://www.digikey.fr/en/products/detail/quectel/YFGA025E3AM/26239356) chez DigiKey, 25 × 25 × 5,5 mm, 6,17 EUR (30 déc.). Plus basse de 5 mm que l'ancienne, il lui faut une cale de 5 mm par-dessous, et elle accepte 3,3 V au plus. D'après son schéma, la carte principale alimente l'antenne par le 3,3 V du récepteur GPS : mesurez-le une fois avant de brancher l'antenne. Plus petite, pour 3 à 5 V : [Abracon AANI-AP-0200-1](https://www.digikey.fr/en/products/result?keywords=AANI-AP-0200-1), 18 × 18 × 6,6 mm, 5,92 EUR |
| Réducteurs, moteurs, entretoises C11, C12, C23 | Nous n'avons pas pu ouvrir ces pages. Celle du moteur dit 42 N·cm dans son titre : une erreur du vendeur. Son prix vient d'une page plus ancienne | Contrôlez le rapport, la référence et la longueur dans le panier. Le moteur est aussi chez [StepperOnline](https://www.omc-stepperonline.com/nema-17-bipolar-0-9deg-36ncm-51oz-in-0-9a-5-4v-42x42x40mm-4-wires-17hm15-0904s), ~10,78 USD |
| Interrupteur E01 | Celui de LCSC n'est pas l'original, 4US1R102M7RN | Comparez ses broches avec la carte, ou prenez [l'original chez Farnell](https://uk.farnell.com/multicomp/4us1r102m7rn/switch-rocker-spdt-on-on/dp/1550227) |
| Fusibles F4, F5 | Fusibles temporisés, comme il le faut : la fiche technique de Bourns le confirme. Peu de stock chez LCSC : 36 le 30 décembre | Commandez-les tôt |
| Poignée | La page ne dit ni si elle est pleine, ni son filetage | Pesez-la, essayez une vis M4. Dans le doute, prenez-en une autre |
| Câble USB de la platine | Pas de source sûre | Mesurez un câble fin tout fait, puis coupez ses fiches |
| Deux tubes d'écoulement M6 pour SB-01 | Pas de tube percé à 4 mm trouvé | Deux vis M6x8 avec des rondelles étanches ferment les trous : elles sont dans les listes. L'air passe alors par l'évent de SB-04 |
| Embouts à sertir pour fil 26 AWG | Trouvés seulement avec une collerette en plastique | Retirez les collerettes |
| Radiateurs des deux circuits de commande | Nécessaires ou non : pas décidé | Rien à acheter pour l'instant |

## 1. AliExpress

AliExpress affiche le prix le plus bas de la page : le réducteur de rapport 100 peut coûter plus cher. Une page a disparu ? Deux autres boutiques, lues le 30 décembre 2026 : le réducteur chez [Oyostepper](https://www.oyostepper.com/goods-1573-ZXK-Series-Hollow-Type-Harmonic-Drive-Ratio-30-1-160-1-Gearbox-Harmonic-Gear-Speed-Reducer-30-Arcsec.html), modèle ZXK17-84mm, rapport 100:1, 149 USD, à contrôler avec la table [Acheter, mesurer](#acheter-mesurer-puis-commander-le-métal) ; le frein SWB-003 chez [StepperOnline](https://www.omc-stepperonline.com/dc-electromagnetic-brake-24v-0-06nm-8-5oz-in-for-nema-11-14-stepper-motor-swb-003), 42,42 EUR, en stock en Allemagne. AD est l'axe qui suit le ciel (RA en anglais, le nom gravé et imprimé).

| Ref | Acheter | Besoin | Quoi | Choisir | Prix pièce | Lien |
|---|---|---|---|---|---|---|
| C06 | 2 | 2 | Réducteur harmonique | **ZXK17, rapport 100.** Pas 30, 50 ni 80 | 127,69 EUR | [1005006525104869](https://fr.aliexpress.com/item/1005006525104869.html) |
| C07 | 2 | 2 | Moteur NEMA 17 | STEPPERONLINE **17HM15-0904S**, 0,9° par pas | ~10,26 USD | [33017087864](https://fr.aliexpress.com/item/33017087864.html) |
| C15 | 1 | 1 | Frein, 24 V | STEPPERONLINE **SWB-003,** 0,06 N·m, pour NEMA 11 et 14 | 54,69 EUR | [1005010468044672](https://fr.aliexpress.com/item/1005010468044672.html) |
| C03 | 1 | 1 | Courroie fermée GT2, DEC | **166 mm,** largeur 6 mm | 8,89 EUR | [1005004811659526](https://fr.aliexpress.com/item/1005004811659526.html) |
| C04 | 1 | 1 | Courroie fermée GT2, AD | **200 mm,** largeur 6 mm | 1,51 EUR | [1005007003281579](https://fr.aliexpress.com/item/1005007003281579.html) |
| C01 | 1 | 1 | Poulie GT2, frein | **16 dents,** alésage 5 mm, courroie 6 mm | 1,10 EUR | [1005010499786326](https://fr.aliexpress.com/item/1005010499786326.html) |
| C02 | 2 | 2 | Poulie GT2, moteurs | **20 dents,** alésage 5 mm, courroie 6 mm | 1,10 EUR | [1005010499786326](https://fr.aliexpress.com/item/1005010499786326.html) |
| PCB02 | 1 | 1 | Module Wi-Fi LilyGO | **T-01 C3,** pas ESP-01S | - | [1005007250044931](https://fr.aliexpress.com/item/1005007250044931.html) |

<details>
<summary><b>Petites pièces et outils : 16 lignes</b></summary>

| Ref | Acheter | Besoin | Quoi | Choisir | Prix pièce | Lien |
|---|---|---|---|---|---|---|
| C08 | 1 | 1 | Axe du frein, avec un méplat | 5 × **40 mm.** L'annonce ne montrait que du 5 × 60 et du 5 × 30 (30 déc.) : prenez un 5 × 60, sciez-le à 40 mm et gardez son méplat | - | [1005004016804299](https://fr.aliexpress.com/item/1005004016804299.html) |
| C11 | 6 | 6 | Entretoise hexagonale M3, mâle-femelle | **21 mm,** filetage mâle de 4 mm | - | [1005005462128073](https://fr.aliexpress.com/item/1005005462128073.html) |
| C12 | 3 | 3 | Entretoise hexagonale M3, femelle-femelle | **19 mm,** 5 mm sur plats | - | [1005006049595637](https://fr.aliexpress.com/item/1005006049595637.html) |
| C23 | 2 | 2 | Entretoise hexagonale M3, mâle-femelle | **11 mm,** filetage mâle de 6 mm, 5,5 sur plats | - | chercher : M3 male female hex spacer 11 mm |
| C20 | 5 | 2 | Molette de serrage M6, en étoile, vendue par 5 | **M6 (Head 32mm)-5pcs, 40mm** | 5,59 EUR les 5 (30 déc.) | [1005012654707826](https://fr.aliexpress.com/item/1005012654707826.html) |
| C22 | 2 | 2 | Ressort, un par molette | 8 mm extérieur, fil 0,8 mm, long 25 mm | - | [1005001408406253](https://fr.aliexpress.com/item/1005001408406253.html) |
| - | 2 | 2 | Rondelle étanche M4, poignée | acier et caoutchouc, 10 mm extérieur au plus | - | chercher : M4 bonded sealing washer |
| - | 2 | 2 | Rondelle étanche M6, les deux trous d'écoulement de SB-01 | acier et caoutchouc | - | chercher : M6 bonded sealing washer |
| - | 1 | 1 | Film isolant, carte à fusibles | polyester, épaisseur 0,25 mm, 42 × 38,5 mm ou plus | - | chercher : polyester sheet 0.25 mm |
| - | 1 | 1 | Gaine tressée | PET, 6 mm, 0,2 m ou plus | - | chercher : PET braided sleeve 6 mm |
| - | 1 | 1 | Ruban polyimide | toute largeur | - | chercher : polyimide tape |
| - | 1 | 1 | Ruban auto-amalgamant, antenne Wi-Fi | toute largeur | - | chercher : self-fusing silicone tape |
| - | 1 | 1 | Bouchons pour les prises | XT60, USB-C, deux pour les jacks 5,5 × 2,1 | - | chercher : XT60 cap, USB-C cap, DC jack cap |
| - | 1 | 1 | Adaptateur USB, pour programmer une fois le module Wi-Fi | pour ESP-01, **3,3 V,** jamais 5 V | - | chercher : ESP-01 USB programmer 3.3V |
| - | 1 | 1 | Pince à sertir pour contacts JST | familles PA, XH, PH, ZH, fils 22 à 28 AWG | - | chercher : JST crimping tool 28-22 AWG |
| C18 | 1 | 1 | Option : queue d'aronde Vixen, sans la Polar Base | **80 mm,** quatre trous M5 en ligne. La plaque la plus courte de l'annonce faisait 100 mm (30 déc.) : contrôlez la place des quatre trous avant d'acheter | - | [1005008496465572](https://fr.aliexpress.com/item/1005008496465572.html) |

**Molettes C20 : prenez les grandes,** 32 mm et pas 25. Deux constructeurs d'une v2.0 n'arrivaient pas à serrer assez les leurs à la main ([le premier](https://github.com/polvinc/HEMY/discussions/59), [le second](https://github.com/polvinc/HEMY/discussions/70)). Une autre boutique ? Halder 24740.0110 et KIPP K1848.43206X40 vont aussi. [ManoMano](https://www.manomano.fr/p/poignee-etoile-avec-boulon-filete-m6-x-40-forme-l-86419976) en a une, prix pas lu.

</details>

## 2. DigiKey

| Ref | Acheter | Besoin | Quoi | Choisir | Prix pièce | Lien |
|---|---|---|---|---|---|---|
| PCB04 | 1 | 1 | Processeur MicroMod Teensy | SparkFun **DEV-16402** | 22,93 EUR | [1568-16402-ND](https://www.digikey.fr/fr/products/detail/sparkfun-electronics/16402/13282889) |
| PCB06 | 2 | 2 | Circuit de commande des moteurs TMC5160 | SilentStepStick, **version 1.4 ou 1.5,** pas 1.3 | 17,73 EUR | [505-TMC5160SILENTSTEPSTICK-ND](https://www.digikey.fr/en/products/detail/analog-devices-inc-maxim-integrated/TMC5160SILENTSTEPSTICK/9990281) |
| - | 1 | 1 | Bouton-poussoir étanche à accrochage | E-Switch **PVA6LRE21211,** anneau rouge. Le **L** compte : le PVA6 sans L ne reste pas enfoncé | ~16 USD | [EG5507-ND](https://www.digikey.fr/en/products/detail/e-switch/PVA6LRE21211/7423420) |
| C19 | 1 | 1 | Antenne Wi-Fi | Taoglas **GW.26.0112,** SMA normale | 10,68 EUR | [931-1119-ND](https://www.digikey.fr/en/products/detail/taoglas-limited/GW-26-0112/2690255) |
| C16 | 1 | 1 | Cordon de l'antenne Wi-Fi, 100 mm | Siretta **ASMG010XD113S11** | 4,53 EUR | [1679-ASMG010XD113S11-ND](https://www.digikey.fr/en/products/result?keywords=ASMG010XD113S11) |
| - | 2 | 2 | Cordon d'un capteur de départ, 200 mm | Adafruit **4424** | 0,87 EUR | [1528-4424-ND](https://www.digikey.fr/en/products/result?keywords=Adafruit%204424) |
| - | 2 | 2 | Jack 12 V de la platine | Same Sky **PJ-063AH** | 1,59 EUR | [CP-063AH-ND](https://www.digikey.fr/en/products/result?keywords=PJ-063AH) |
| E11 | 1 | 1 | Petite embase 2 × 2, pas de 2,00 mm | Würth **62100421821,** haute de 2,1 mm | 1,07 EUR | [732-62100421821-ND](https://www.digikey.fr/en/products/result?keywords=62100421821) |
| - | 2 | 2 | Porte-fusible de la carte à fusibles | Keystone **3549-2** | 1,46 EUR | [36-3549-2-ND](https://www.digikey.fr/en/products/result?keywords=36-3549-2-ND) |
| - | 1 | 1 | Porte-fusible du câble d'alimentation | Littelfuse **0FHM0001ZXJ** | 9,66 EUR | [0FHM0001ZXJ](https://www.digikey.fr/en/products/result?keywords=0FHM0001ZXJ) |
| - | 2 | 2 | Fil silicone 14 AWG, 1 m rouge + 1 m noir | DFRobot **FIT0583** | 5,62 EUR | [FIT0583](https://www.digikey.fr/en/products/result?keywords=DFRobot%20silicone%20wire%2014AWG) |
| - | 1 | 1 | Fil silicone 16 AWG, 1 m rouge + 1 m noir | DFRobot **FIT0584** | 3,11 EUR | [FIT0584](https://www.digikey.fr/en/products/detail/dfrobot/FIT0584/9559253) |
| - | 1 | 1 | Évent à membrane M12 × 1,5 : l'air passe, pas l'eau | Amphenol LTW **VENT-PS1YBK-N8001** | 3,13 EUR | [1754-1230-ND](https://www.digikey.fr/en/products/detail/amphenol-ltw/VENT-PS1YBK-N8001/7898285) |

## 3. JLCPCB et LCSC

### Les cartes

**7 modèles, 7 pièces pour une monture :** [HEMY-v2.1_3-boards.zip](downloads/HEMY-v2.1_3-boards.zip?raw=true). Commande minimale : cinq cartes, dont deux assemblées. Partagez-la avec un autre constructeur.

| Ref | Qté | Carte | Réglages | Taille, mm | À commander | Prix, USD | Fichiers |
|---|---|---|---|---|---|---|---|
| PCB01 | 1 | Carte principale | 4 couches - 1,6 mm - 1 oz | 52 x 57 | 5, dont 2 assemblées | 8,00 + environ 116 | [gerber](../hemy-v2.0/boards/PCB01-main-board/Gerber_HEMY_Redux_v2.6.5M_2025-06-23.zip?raw=true), [composants](../hemy-v2.0/boards/PCB01-main-board/BOM_HEMY_Redux_v2.6.5M_2025-06-23.xlsx?raw=true), [positions](../hemy-v2.0/boards/PCB01-main-board/PickAndPlace_HEMY_Redux_v2.6.5M_2025-06-23.xlsx?raw=true) |
| PCB05 | 1 | Carte du frein | 2 couches - **0,8 mm** - 1 oz - vert, HASL | 23 x 17,5 | 5, dont 2 assemblées | 2,10 + environ 43 | [gerber](../hemy-v2.0/boards/PCB05-brake-driver/Gerber_HEMY_Brake_Driver_1.1_2025-04-23.zip?raw=true), [composants](../hemy-v2.0/boards/PCB05-brake-driver/BOM_HEMY_Brake_Driver_1.1_2025-04-23.xlsx?raw=true), [positions](../hemy-v2.0/boards/PCB05-brake-driver/PickAndPlace_HEMY_Brake_Driver_2025-04-23.xlsx?raw=true) |
| SD-USB | 1 | Carte USB-C de la platine | 2 couches - **1,0 mm** - 1 oz - vert, HASL sans plomb | 24 x 17,6 | 5, dont 2 assemblées | 2,10 + environ 23 | [gerber](../upgrades/saddle/boards/saddleusb/saddleusb-gerbers.zip?raw=true), [composants](../upgrades/saddle/boards/saddleusb/saddleusb-bom.csv?raw=true), [positions](../upgrades/saddle/boards/saddleusb/saddleusb-pos.csv?raw=true) |
| HM-sensor | 1 | Panneau des deux capteurs de départ | 2 couches - 1,6 mm - 1 oz - vert ou noir | 24 x 19,2 | 5 panneaux, dont 2 assemblés | non lu + environ 25 | [gerber](../upgrades/homing/boards/homesensor/homesensor-gerbers.zip?raw=true), [composants](../upgrades/homing/boards/homesensor/homesensor-bom.csv?raw=true), [positions](../upgrades/homing/boards/homesensor/homesensor-pos.csv?raw=true) |
| PW-fuse | 1 | Carte à fusibles, nue | 2 couches - 1,6 mm - **2 oz** | 42 x 39 | 5 nues | 35,70 | [gerber](../upgrades/power/boards/fuse/fuse-gerbers.zip?raw=true) |
| SD-12V | 1 | Carte 12 V de la platine, nue | 2 couches - 1,6 mm - **2 oz** | 47,4 x 17,6 | 5 nues | 35,50 | [gerber](../upgrades/saddle/boards/saddle12v/saddle12v-gerbers.zip?raw=true) |
| SB-link | 1 | Carte de liaison, nue | 2 couches - 1,6 mm - 1 oz | 81,6 x 60,4 | 5 nues | 2,00 | [gerber](boards/linkboard/linkboard-gerbers.zip?raw=true) |

Chez [jlcpcb.com](https://jlcpcb.com/), un envoi par carte :

1. Décompressez notre zip, mais pas le fichier `Gerber` qu'il contient : envoyez-le tel quel. Choisissez les couches, l'épaisseur et le cuivre du tableau.
2. Pour les quatre cartes assemblées, activez l'assemblage : face du dessus (*top side*), 2 pièces, `Standard` pour PCB01, `Economic` pour les autres. PCB01 est plus petite que les 70 × 70 mm de cet assemblage : JLCPCB ajoute des bords de maintien (*edge rails*). Pour PCB01 et PCB05, choisissez les puces de votre bibliothèque de composants. Envoyez le fichier `Parts` dans la case *BOM* (les composants), puis `Positions` dans la case *CPL* (leur place).
3. Collez la remarque, et comparez l'aperçu : [ce qu'il faut regarder sur HM-sensor](../upgrades/homing/buy.fr.md#2-cartes).

**Cuivre 2 oz** (70 µm) pour PW-fuse et SD-12V : un cuivre plus mince chaufferait trop.

<details>
<summary><b>Remarque à coller pour chaque carte</b></summary>

| Ref | À coller tel quel, en anglais |
|---|---|
| PCB01 | 4 layers, 1.6 mm, copper 1 oz. 2 boards assembled, Standard assembly, top side. Edge rails and fiducials: added by JLCPCB. DPS1135FIA-13 (C2150216) and AP63203WU-7 (C780769) are in my parts library: never another chip. Leave these places empty, we solder them: PS1, DC1, MOT1, MOT2, IN1, RA_TMC, DEC_TMC, H1, H2, U13, B1. |
| PCB05 | 2 layers, 0.8 mm thick, NOT 1.6 mm, copper 1 oz, green, HASL. 2 boards assembled, top side. SDB628 (C77805) and DRV103H (C544418) are in my parts library: ask me before you fit another chip. Leave P1 empty, we solder it. FAULT is only a test point. |
| SD-USB | 2 layers, 1.0 mm thick, NOT 1.6 mm, copper 1 oz, green, HASL lead-free. Please accept plated slots 0.6 mm wide that end 0.58 mm from the edge. 2 boards assembled, top side. J1 is USB4105-GF-A-060 (C3025063), no other. Leave the solder jumper JP1 open. Please confirm the direction of U1, D1 and J1 with me before the assembly. |
| HM-sensor | One design, already in a panel of two boards, 24.0 x 19.2 mm, copper 1 oz, green or black only. 5 panels, 2 of them assembled. Economic assembly, top side. Panel by customer. Tooling holes: added by customer. Please confirm the direction of U1, U2 and D1 with me before the assembly. |
| PW-fuse | Bare board, no assembly. 2 layers, 1.6 mm, HASL. Copper: 2 oz (70 micrometres) on BOTH faces. Please confirm it. |
| SD-12V | Bare board, no assembly. 2 layers, 1.6 mm, HASL. Copper: 2 oz (70 micrometres) on BOTH faces. Please confirm it. Please accept: plated slots 0.6 mm wide, and 0.5 mm of board left between two holes of 1.6 mm and the edge. |
| SB-link | Bare board, no assembly. 2 layers, 1.6 mm, copper 1 oz, HASL. Smallest hole 0.3 mm. |

</details>

À l'arrivée, PCB01 demande une goutte de soudure avant sa première utilisation : voir les [défauts connus](../hemy-v2.0/wiring.md#known-issues-of-the-boards) (en anglais).

### LCSC

« Acheter » : la quantité minimale, ou quelques rechanges. LCSC peut joindre son colis à une commande JLCPCB.

<details>
<summary><b>Connecteurs, fusibles, fils : 19 lignes</b></summary>

| Ref | Acheter | Besoin | Quoi | Choisir | Prix pièce | Lien |
|---|---|---|---|---|---|---|
| - | 1 | 1 | Prise d'entrée 12 V XT60, mâle | XT60E1-M, référence XT60E-M.G.Y | 0,6166 USD | [C3040679](https://www.lcsc.com/product-detail/C3040679.html) |
| - | 1 | 1 | XT60 du câble d'alimentation, femelle | XT60H-F.G.Y | 0,3389 USD | [C30170202](https://www.lcsc.com/product-detail/C30170202.html) |
| - | 1 | 1 | Connecteur rond GX12-4, les deux moitiés, pour la Polar Base | KH-GX12-4P | 1,8334 USD | [C18203262](https://www.lcsc.com/product-detail/C18203262.html) |
| - | 1 | 1 | Bouchon en caoutchouc pour la prise GX12, quand la Polar Base n'est pas là | GX12.FCM.XJ.ZB. Montage sur la prise pas confirmé : essayez-le à l'arrivée | 0,475 USD (30 déc.) | [C46472717](https://www.lcsc.com/product-detail/C46472717.html) |
| SD-12V J2 | 1 | 1 | XT60 de la carte 12 V de la platine | XT60PW-F | 0,6517 USD | [C428722](https://www.lcsc.com/product-detail/C428722.html) |
| - | 2 | 1 | MR30, moitié mâle | MR30-M | 0,3585 USD | [C99873](https://www.lcsc.com/product-detail/C99873.html) |
| - | 2 | 1 | MR30, moitié femelle | MR30-FB | 0,3189 USD | [C99875](https://www.lcsc.com/product-detail/C99875.html) |
| - | 5 | 1 | XT30, moitié mâle. Rangez les autres : jamais une sur `INPUT` | XT30U-M | 0,231 USD | [C99101](https://www.lcsc.com/product-detail/C99101.html) |
| - | 5 | 1 | XT30, moitié femelle | XT30U-F | 0,208 USD | [C99102](https://www.lcsc.com/product-detail/C99102.html) |
| F0 | 2 | 1 | Fusible MINI 15 A, bleu : câble d'alimentation | Littelfuse 0997015.WXN | 0,61 USD (30 déc.) | [C207027](https://www.lcsc.com/product-detail/C207027.html) |
| F1 | 5 | 1 | Fusible MINI 10 A, rouge : platine | 0297010.WXNV | 0,0996 USD | [C151094](https://www.lcsc.com/product-detail/C151094.html) |
| F2 | 5 | 1 | Fusible MINI 5 A, beige : monture | 0297005.WXNV | 0,1011 USD | [C151093](https://www.lcsc.com/product-detail/C151093.html) |
| - | 5 | 1 | Fusible MINI 3 A, violet : Polar Base | 0297003.WXNV | 0,1136 USD | [C151092](https://www.lcsc.com/product-detail/C151092.html) |
| - | 1 | 1 | Porte-fusible du 3 A | 3568 | 1,6742 USD | [C5249699](https://www.lcsc.com/product-detail/C5249699.html) |
| SD-12V F4, F5 | 4 | 2 | Fusible temporisé 5 A, 1206, carte 12 V de la platine | SF-1206SA500M-2 | 1,5188 USD | [C3177555](https://www.lcsc.com/product-detail/C3177555.html) |
| PW-fuse D1 | 10 | 1 | Écrêteur, carte à fusibles. Pas SMBJ18CA | SMBJ18A | 0,0593 USD | [C168805](https://www.lcsc.com/product-detail/C168805.html) |
| - | 1 | 1 | Cordon 22 AWG, 0,5 m, rouge et noir : coupez la fiche | X3025T-PSN-A22RB-L500-T3 | 0,2961 USD | [C5190096](https://www.lcsc.com/product-detail/C5190096.html) |
| - | 2 | 2 | Cordon 26 AWG, 0,3 m, 11 fils : coupez la fiche | S108510010 | 0,6849 USD | [C385821](https://www.lcsc.com/product-detail/C385821.html) |
| - | 1 | 1 | Cordon 28 AWG, 0,3 m, 10 couleurs : coupez les fiches | X9821TF-PSN-A28RBYWGLPEN(YR)-L300-X9821TF-F | 0,7631 USD | [C5832271](https://www.lcsc.com/product-detail/C5832271.html) |

</details>

<details>
<summary><b>Carte principale, moteurs, frein : 11 lignes</b></summary>

| Ref | Acheter | Besoin | Quoi | Choisir | Prix pièce | Lien |
|---|---|---|---|---|---|---|
| E01 | 1 | 1 | Interrupteur PS1 | 4US1R102M2RNS | 2,103 USD | [C497117](https://www.lcsc.com/product-detail/C497117.html) |
| E03 | 2 | 2 | Borniers à vis des moteurs | DB125-2.54-4P-GN-S | 0,4625 USD | [C918122](https://www.lcsc.com/product-detail/C918122.html) |
| E04 | 20 | 1 | Embase 1 × 2 | 22850102ANG1SYA02 | 0,0432 USD | [C429966](https://www.lcsc.com/product-detail/C429966.html) |
| E05 | 5 | 4 | Embase 1 × 8, commande des moteurs | 2.54-1*8P | 0,1215 USD | [C27438](https://www.lcsc.com/product-detail/C27438.html) |
| E06 | 5 | 1 | Embase 2 × 4, Wi-Fi | DS1023-2*4SF11 | 0,115 USD | [C92271](https://www.lcsc.com/product-detail/C92271.html) |
| E07 | 10 | 1 | Embase 2 × 2, USB | 2.54-2*2 | 0,0804 USD | [C2977590](https://www.lcsc.com/product-detail/C2977590.html) |
| - | 10 | 1 | Barrette 2 × 4, fiche du module Wi-Fi | PZ254V-12-8P | 0,0497 USD | [C492421](https://www.lcsc.com/product-detail/C492421.html) |
| - | 5 | 2 | Boîtier PAL 4, moteurs | PALR-04VF | 0,0824 USD | [C268097](https://www.lcsc.com/product-detail/C268097.html) |
| - | 10 | 2 | Boîtier PA 4, moteurs | PAP-04V-S | 0,0556 USD | [C161865](https://www.lcsc.com/product-detail/C161865.html) |
| - | 10 | 1 | Boîtier PAL 2, frein | PALR-02VF | 0,092 USD | [C392068](https://www.lcsc.com/product-detail/C392068.html) |
| - | 20 | 10 | Contact pour PAL | SPAL-001T-P0.5 | 0,0231 USD | [C263993](https://www.lcsc.com/product-detail/C263993.html) |

</details>

<details>
<summary><b>Carte de liaison et ses fiches : 35 lignes. Après LB-, le nom imprimé sur la carte</b></summary>

| Ref | Acheter | Besoin | Quoi | Choisir | Prix pièce | Lien |
|---|---|---|---|---|---|---|
| LB-U1 | 1 | 1 | Circuit logique, DIP-14 | SN74AHCT125N | 0,7459 USD | [C354152](https://www.lcsc.com/product-detail/C354152.html) |
| LB-Q1 | 5 | 1 | Transistor, SO-8 | AO4485 | 0,3102 USD | [C51499](https://www.lcsc.com/product-detail/C51499.html) |
| LB-D1 | 10 | 1 | Diode Schottky | SS54 | 0,044 USD | [C22452](https://www.lcsc.com/product-detail/C22452.html) |
| LB-D2 | 50 | 1 | Diode Zener 5,1 V | BZT52C5V1 | 0,0204 USD | [C2117](https://www.lcsc.com/product-detail/C2117.html) |
| LB-RT1 | 10 | 1 | Fusible réarmable 0,5 A | BSMD1206-050-24V | 0,0535 USD | [C883125](https://www.lcsc.com/product-detail/C883125.html) |
| LB-R1, R2 | 50 | 2 | Résistance 1 kΩ | MF1/4W-1KΩ±1% T | 0,0112 USD | [C119324](https://www.lcsc.com/product-detail/C119324.html) |
| LB-R3 | 50 | 1 | Résistance 22 kΩ | MF1/4W-22KΩ±1% T | 0,0113 USD | [C119354](https://www.lcsc.com/product-detail/C119354.html) |
| LB-R4-R6 | 100 | 3 | Résistance 10 kΩ, 1206 | 1206W4F1002T5E | 0,0055 USD | [C17902](https://www.lcsc.com/product-detail/C17902.html) |
| LB-R7 | 100 | 1 | Résistance 39 kΩ, 1206 | 1206W4F3902T5E | 0,0052 USD | [C18008](https://www.lcsc.com/product-detail/C18008.html) |
| LB-C1 | 10 | 1 | Condensateur 100 µF 35 V | 35ZLH100MEFC6.3X11 | 0,0652 USD | [C109392](https://www.lcsc.com/product-detail/C109392.html) |
| LB-C2 | 1 | 1 | Condensateur 10 µF 50 V | CGA5L1X7R1H106KT0Y0N | 0,6569 USD | [C531431](https://www.lcsc.com/product-detail/C531431.html) |
| LB-C3 | 20 | 1 | Condensateur 100 nF 50 V | CL31B104KBCNNNC | 0,0153 USD | [C24497](https://www.lcsc.com/product-detail/C24497.html) |
| LB-C4 | 10 | 1 | Condensateur 1 µF 50 V | CL31B105KBHNNNE | 0,0411 USD | [C1848](https://www.lcsc.com/product-detail/C1848.html) |
| LB-J1 | 20 | 1 | Barrette 2 × 2 | PZ254V-12-4P | 0,0339 USD | [C492419](https://www.lcsc.com/product-detail/C492419.html) |
| LB-J2 | 5 | 1 | Barrette 1 × 2, dorée | TSW-102-07-G-S | 0,2677 USD | [C7402729](https://www.lcsc.com/product-detail/C7402729.html) |
| LB-K1 | 50 | 1 | Broche de détrompage | PZ254V-11-01P | 0,018 USD | [C492400](https://www.lcsc.com/product-detail/C492400.html) |
| LB-J3, H1 | 5 | 2 | Embase 2 × 4, 1,27 mm : une ici, une sur `H1` de la carte principale | PM1.27-2x4PZZ-H4.3 | 0,1385 USD | [C55099237](https://www.lcsc.com/product-detail/C55099237.html) |
| - | 10 | 1 | Barrette 2 × 4, 1,27 mm, entre les deux | PZ1.27-2x4PZZ-L7.2 | 0,0307 USD | [C55213908](https://www.lcsc.com/product-detail/C55213908.html) |
| LB-J4 | 5 | 1 | JST PA 5, USB | S05B-PASK-2(LF)(SN) | 0,2439 USD | [C489718](https://www.lcsc.com/product-detail/C489718.html) |
| LB-J5 | 5 | 1 | JST PA 2, Polar Base | S02B-PASK-2(LF)(SN) | 0,1329 USD | [C265094](https://www.lcsc.com/product-detail/C265094.html) |
| LB-J6 | 10 | 1 | JST XH 3, bouton-poussoir | S3B-XH-A(LF)(SN) | 0,0815 USD | [C157928](https://www.lcsc.com/product-detail/C157928.html) |
| LB-J7 | 10 | 1 | JST XH 2, 12 V | S2B-XH-A(LF)(SN) | 0,079 USD | [C157931](https://www.lcsc.com/product-detail/C157931.html) |
| LB-J8 | 5 | 1 | JST ZH 3, capteur AD | S3B-ZR-3.4(LF)(SN) | 0,1217 USD | [C160730](https://www.lcsc.com/product-detail/C160730.html) |
| LB-J9 | 5 | 1 | JST PH 4, capteur DEC | S4B-PH-K(LF)(SN) | 0,1246 USD | [C265452](https://www.lcsc.com/product-detail/C265452.html) |
| - | 10 | 2 | Fiche PA 2 : J5 et frein | PAP-02V-S | 0,0488 USD | [C161863](https://www.lcsc.com/product-detail/C161863.html) |
| - | 10 | 1 | Fiche PA 5 : J4 | PAP-05V-S | 0,0731 USD | [C161866](https://www.lcsc.com/product-detail/C161866.html) |
| - | 100 | 12 | Contact pour PA, 22 à 26 AWG | SPHD-001T-P0.5 | 0,0104 USD | [C246755](https://www.lcsc.com/product-detail/C246755.html) |
| - | 50 | 5 | Contact pour PA, 24 à 28 AWG | SPHD-002T-P0.5 | 0,0104 USD | [C111516](https://www.lcsc.com/product-detail/C111516.html) |
| - | 20 | 1 | Fiche XH 2, rouge : J7 | XHP-2-R | 0,0497 USD | [C493088](https://www.lcsc.com/product-detail/C493088.html) |
| - | 10 | 1 | Fiche XH 3, noire : J6 | XHP-3-BK | 0,0432 USD | [C493087](https://www.lcsc.com/product-detail/C493087.html) |
| - | 100 | 5 | Contact pour XH | SXH-001T-P0.6 | 0,0116 USD | [C140573](https://www.lcsc.com/product-detail/C140573.html) |
| - | 50 | 1 | Fiche ZH 3 : J8 | ZHR-3 | 0,0194 USD | [C160376](https://www.lcsc.com/product-detail/C160376.html) |
| - | 100 | 3 | Contact pour ZH | SZH-002T-P0.5 | 0,008 USD | [C246761](https://www.lcsc.com/product-detail/C246761.html) |
| - | 50 | 1 | Fiche PH 4 : J9 | PHR-4 | 0,0156 USD | [C111514](https://www.lcsc.com/product-detail/C111514.html) |
| - | 100 | 4 | Contact pour PH | SPH-002T-P0.5L | 0,0118 USD | [C265456](https://www.lcsc.com/product-detail/C265456.html) |

</details>

## 4. Bricovis

Inox A2, sauf si une autre matière ou une classe est écrite. Quand nous écrivons 21, le lot coûte moins cher que quelques pièces, ou seulement quelques centimes de plus. Port gratuit à partir de 60 EUR en relais Shop2Shop (France métropolitaine) : avec la liste de la Polar Base, vous passez ce seuil. Sans la Polar Base, ajoutez quelques vis de rechange.

**Ces vis tiennent le télescope et le boîtier. Ne les achetez jamais à un vendeur inconnu :**

| Ref | Acheter | Besoin | Quoi | Choisir | Prix pièce | Lien |
|---|---|---|---|---|---|---|
| S06 | 21 | 12 | CHC M3x30, **classe 12.9 :** bride | `TCHC03/030A12NOPF`, DIN 912 | 0,293 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-acier-12-9-noir-filetage-partiel-din-912-tchca12nopf/#TCHC03/030A12NOPF) |
| - | 21 | 14 | CHC M3x25, **classe 12.9 :** platine, tiroir | `TCHC03/025A12NOPF`, DIN 912 | 0,145 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-acier-12-9-noir-filetage-partiel-din-912-tchca12nopf/#TCHC03/025A12NOPF) |
| - | 21 | 13 | Tête basse M4x10, Torx T20 : cadre du boîtier | `TCZX04/010A2`, ISO 14580 | 0,088 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-torx-inox-a2-iso-14580-tcxisoa2/#TCZX04/010A2) |
| - | 2 | 2 | Tête basse M4x12, Torx T20 : poignée | `TCZX04/012A2`, ISO 14580 | 0,448 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-torx-inox-a2-iso-14580-tcxisoa2/#TCZX04/012A2) |

<details>
<summary><b>Les autres vis, écrous, rondelles, colliers, colle : 33 lignes</b></summary>

| Ref | Acheter | Besoin | Quoi | Choisir | Prix pièce | Lien |
|---|---|---|---|---|---|---|
| S14 | 21 | 16 | Tête bombée M3x30 | `TBHC03/030A2`, ISO 7380 | 0,054 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/030A2) |
| S15 | 4 | 4 | Tête bombée M3x35, à couper à 32 | `TBHC03/035A2`, ISO 7380 | 0,469 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/035A2) |
| S13 | 4 | 4 | Tête bombée M3x16 | `TBHC03/016A2`, ISO 7380 | 0,236 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/016A2) |
| S12 | 21 | 6 | Tête bombée M3x12 | `TBHC03/012A2`, ISO 7380 | 0,047 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/012A2) |
| S11 | 21 | 4 | Tête bombée M3x10 | `TBHC03/010A2`, ISO 7380 | 0,045 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/010A2) |
| - | 21 | 6 | Tête bombée M3x8 | `TBHC03/008A2`, ISO 7380 | 0,044 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/008A2) |
| S17 | 21 | 4 | Tête bombée M3x6 | `TBHC03/006A2`, ISO 7380 | 0,040 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/006A2) |
| S16 | 4 | 4 | Tête bombée M3x5 | `TBHC03/005A2`, ISO 7380 | 0,172 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/005A2) |
| - | 2 | 2 | Tête bombée M3x4 | `TBHC03/004A2`, ISO 7380 | 0,202 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC03/004A2) |
| S05 | 21 | 6 | CHC M3x10 | `TCHC03/010A2EF`, DIN 912 | 0,031 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-inox-a2-filetage-total-din-912-tchca2ef/#TCHC03/010A2EF) |
| - | 40 | 32 | Tête fraisée M3x8, Torx T10 : portes | `TFX03/008A2`, ISO 14581 | 0,024 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-fraisee-torx-inox-a2-iso-14581-tfxisoa2/#TFX03/008A2) |
| - | 21 | 14 | Tête fraisée M3x6, Torx T10 | `TFX03/006A2ISO`, ISO 14581 | 0,026 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-fraisee-torx-inox-a2-iso-14581-tfxisoa2/#TFX03/006A2ISO) |
| - | 3 | 3 | Tête fraisée M3x10 | `TFHC03/010A2EF`, DIN 7991 | 0,180 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-fraisee-hexagonale-creuse-filetage-total-inox-a2-din-7991-tfhca2/#TFHC03/010A2EF) |
| - | 2 | 2 | Tête bombée M6x8 : les deux trous d'écoulement de SB-01 | `TBHC06/008A2`, ISO 7380 | 0,408 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-inox-a2-iso-7380-tbhca2/#TBHC06/008A2) |
| S07 | 21 | 6 | Vis sans tête M3x3, **bout pointu,** acier 45H noir : grandes poulies | `STHCPTO03/003NO`, DIN 914 | 0,054 EUR (30 déc.) | [page](https://www.bricovis.fr/produit-vis-sans-tete-hexagonale-creuse-bout-pointeau-acier-14-9-noir-din-914-sthcptono/#STHCPTO03/003NO) |
| S04 | 21 | 7 | CHC M2x10 | `TCHC02/010A2EF`, DIN 912 | 0,067 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-inox-a2-filetage-total-din-912-tchca2ef/#TCHC02/010A2EF) |
| - | 2 | 2 | CHC M2x8 | `TCHC02/008A2EF`, DIN 912 | 0,262 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-inox-a2-filetage-total-din-912-tchca2ef/#TCHC02/008A2EF) |
| - | 4 | 4 | CHC M2x5 | `TCHC02/005A2EF`, DIN 912 | 0,287 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-inox-a2-filetage-total-din-912-tchca2ef/#TCHC02/005A2EF) |
| S10 | 21 | 16 | Écrou bas M3 | `ECRHM03A2`, DIN 439 | 0,028 EUR | [page](https://www.bricovis.fr/produit-ecrou-hm-inox-a2-din-439-ecrhma2/#ECRHM03A2) |
| - | 2 | 2 | Écrou carré bas M3 | `ECRCAR03/05/05A2`, DIN 562 | 0,330 EUR | [page](https://www.bricovis.fr/produit-ecrou-carre-inox-a2-din-562-ecrcar562a2/#ECRCAR03/05/05A2) |
| S09 | 3 | 3 | Écrou bas M2 | `ECRHM02A2`, DIN 439 | 0,299 EUR | [page](https://www.bricovis.fr/produit-ecrou-hm-inox-a2-din-439-ecrhma2/#ECRHM02A2) |
| - | 21 | 6 | Écrou M2 | `ECRHU02A2`, DIN 934 | 0,030 EUR | [page](https://www.bricovis.fr/produit-ecrou-hu-inox-a2-din-934-ecrhua2/#ECRHU02A2) |
| S02 | 40 | 30 | Rondelle M3, 6 × 0,5 | `RON03.2/006/0.5A2`, DIN 433 | 0,008 EUR | [page](https://www.bricovis.fr/produit-rondelle-inox-a2-din-433-ron433a2/#RON03.2/006/0.5A2) |
| - | 3 | 3 | Rondelle large M3, 9 × 0,8 | `RON03.2/009/0.8A2`, DIN 9021 | 0,068 EUR | [page](https://www.bricovis.fr/produit-rondelle-inox-a2-din-9021-ron9021a2/#RON03.2/009/0.8A2) |
| S03 | 2 | 2 | Rondelle M5 | `RON05.3/10/1INOXA2`, DIN 125A | 0,061 EUR | [page](https://www.bricovis.fr/produit-rondelle-inox-a2-din-125a-ron125aa2/#RON05.3/10/1INOXA2) |
| S01 | 3 | 3 | Rondelle M2 | `RON02/005/000.3A2`, DIN 125A | 0,095 EUR | [page](https://www.bricovis.fr/produit-rondelle-inox-a2-din-125a-ron125aa2/#RON02/005/000.3A2) |
| - | 21 | 1 | Rondelle M6, 12 mm : prise Wi-Fi | `RONZ06A2`, NFE 25513 | 0,018 EUR | [page](https://www.bricovis.fr/produit-rondelle-z-inox-a2-nfe-25513-ronza2/#RONZ06A2) |
| S22 | 2 | 2 | Rondelle laiton M6 : molettes | `RONZU06LAI`, NFE 25513 | 0,709 EUR | [page](https://www.bricovis.fr/produit-rondelle-zu-laiton-brut-nfe-25513-laironzbr/#RONZU06LAI) |
| - | 1 | 1 | Frein-filet Loctite 243, 5 ml | `LOC243/5ML` | 9,93 EUR | [page](https://www.bricovis.fr/produit-frein-filet-moyen-loctite-243-5ml-loc2435ml/#LOC243/5ML) |
| - | 1 | 1 | Colle Loctite 401, 3 g | `LOC401/3G` | 6,81 EUR | [page](https://www.bricovis.fr/produit-adhesif-instantanee-loctite-401-3g-loc4013g/#LOC401/3G) |
| - | 21 | 10 | Collier de câblage 2,5 × 98 | `COLSER02.5/98NYLNO` | 0,028 EUR | [page](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER02.5/98NYLNO) |
| - | 1 | 1 | Collier de câblage 3,6 × 140 | `COLSER03.6/140NYLN` | 0,275 EUR | [page](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER03.6/140NYLN) |
| - | 2 | 2 | Collier de câblage 3,6 × 290, autour du moteur AD | `COLSER03.6/290NYLN` | 0,431 EUR | [page](https://www.bricovis.fr/produit-collier-de-serrage-nylon-noir-colserno/#COLSER03.6/290NYLN) |

</details>

<details>
<summary><b>Seulement avec une option : 4 lignes</b></summary>

| Ref | Acheter | Besoin | Quoi | Choisir | Prix pièce | Lien |
|---|---|---|---|---|---|---|
| S25 | 4 | 4 | Option : tête bombée M5x12, classe 10.9, queue d'aronde Vixen | `TBHC05/012NO`, ISO 7380 | 0,282 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-bombee-hexagonale-creuse-acier-10-9-noir-iso-7380-tbhcno/#TBHC05/012NO) |
| - | 21 | 4 | Option : rondelle M5, 9 × 1, queue d'aronde Vixen | `RON05.3/09/01A2`, DIN 433 | 0,012 EUR | [page](https://www.bricovis.fr/produit-rondelle-inox-a2-din-433-ron433a2/#RON05.3/09/01A2) |
| - | 4 | 4 | Option : tête fraisée M5x16, classe 10.9, queue d'aronde Losmandy | `TFHC05/016A10NOEF`, DIN 7991 | 0,292 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-fraisee-hexagonale-creuse-filetage-total-acier-10-9-noir-din-7991-tfhca10noef/#TFHC05/016A10NOEF) |
| - | 4 | 4 | Option : CHC M6x16, contrepoids | `TCHC06/016A2EF`, DIN 912 | 0,386 EUR | [page](https://www.bricovis.fr/produit-vis-a-tete-cylindrique-hexagonale-creuse-inox-a2-filetage-total-din-912-tchca2ef/#TCHC06/016A2EF) |

</details>

## 5. 123roulement

| Ref | Acheter | Besoin | Quoi | Choisir | Prix pièce | Lien |
|---|---|---|---|---|---|---|
| C05 | 2 | 2 | Roulement 5 × 16 × 5, frein | 625-ZZ | 1,60 EUR (30 déc.) | [625-ZZ](https://www.123roulement.com/roulements-625-ZZ) |
| - | 2 | 2 | V-ring pour arbre de 80 : un par axe | VA80-NBR | 4,18 EUR (30 déc.) | [VA80-NBR](https://www.123roulement.com/joint-etancheite/joint/v-ring/va80-nbr) |
| - | 2 | 2 | Joint torique 135 × 2 : un par porte | OR-135X2-NBR70 | 1,48 EUR (30 déc.) | [OR-135X2-NBR70](https://www.123roulement.com/joint-etancheite/joint/joint-torique/or-135x2-nbr70) |
| - | 1 | 1 | Joint torique 38 × 2 : fenêtre du GPS | OR-38X2-NBR70 | 1,02 EUR (30 déc.) | [OR-38X2-NBR70](https://www.123roulement.com/joint-etancheite/joint/joint-torique/or-38x2-nbr70) |
| - | 1 | 1 | Joint torique 6 × 1 : prise Wi-Fi | OR-6X1-NBR70 | 1,02 EUR (30 déc.) | [OR-6X1-NBR70](https://www.123roulement.com/joint-etancheite/joint/joint-torique/or-6x1-nbr70) |

## Deux petits colis

Go Tronic :

| Ref | Acheter | Besoin | Quoi | Choisir | Prix pièce | Lien |
|---|---|---|---|---|---|---|
| - | 1 | 1 | Module contre l'inversion du + et du −, carte à fusibles | **Pololu 5388** | 6,95 EUR | [39792](https://www.gotronic.fr/art-protection-inv-polarite-50075.htm) |
| - | 1 | 1 | Gaine thermorétractable, assortiment | **GT40N,** et du 4 mm avec colle : 15 mm, pour les fils du frein | 5,90 EUR (30 déc.) | [GT40N](https://www.gotronic.fr/art-pochette-de-gaine-thermo-noire-gt40n-5175.htm) |

RS :

| Ref | Acheter | Besoin | Quoi | Choisir | Prix pièce | Lien |
|---|---|---|---|---|---|---|
| C17 | 1 | 1 | Antenne GPS **25 × 25 mm,** cordon de 100 mm, U.FL | TE **2108852-1.** RS ne l'a plus le 30 décembre 2026 et la retire de la vente : [voir plus haut](#à-regarder-dabord) | - | [235-1412](https://fr.rs-online.com/web/p/antennes-gps/2351412) |

## 6. JLCCNC et JLC3DP, en dernier

Un seul compte, un seul panier. Envoyez les fichiers, pas le zip, dix à la fois.

### Le métal, et la fenêtre

**12 modèles, 17 pièces :** [HEMY-v2.1_1-machining.zip](downloads/HEMY-v2.1_1-machining.zip?raw=true), fichiers STEP et plans.

> [!WARNING]
> **SB-10 tient le télescope : 7075-T6 seulement, jamais 6061.** JLCCNC choisit `Aluminum 6061` d'office.

| Ref | Qté | Pièce | Matière | Finition | Taille, mm | Prix pièce, EUR | Fichiers |
|---|---|---|---|---|---|---|---|
| SB-01 | 1 | Plaque AD | 6061-T6 | microbillé, anodisé gris foncé | 111 x 104 x 10 | 25,96 | [STEP](step/SB-01%20RA%20plate.step?raw=true), [plan](drawings/SB-01%20RA%20plate.pdf) |
| SB-02 | 1 | Plaque DEC | 6061-T6 | microbillé, anodisé gris foncé | 129 x 104 x 10 | 27,44 | [STEP](step/SB-02%20DEC%20plate.step?raw=true), [plan](drawings/SB-02%20DEC%20plate.pdf) |
| SB-03 | 1 | Plaque du dessus | 6061-T6 | microbillé, anodisé gris foncé | 111 x 104 x 10 | 26,25 | [STEP](step/SB-03%20Top%20plate.step?raw=true), [plan](drawings/SB-03%20Top%20plate.pdf) |
| SB-04 | 1 | Plaque arrière | 6061-T6 | microbillé, anodisé rouge | 129 x 104 x 12 | 43,67 | [STEP](step/SB-04%20Rear%20plate.step?raw=true), [plan](drawings/SB-04%20Rear%20plate.pdf) |
| SB-05 | **2** | Porte | 6061-T6 | microbillé, anodisé naturel | 129 x 121 x 4 | 25,94 | [STEP](step/SB-05%20Door.step?raw=true), [plan](drawings/SB-05%20Door.pdf) |
| SB-10 | 1 | Platine | **7075-T6 SEULEMENT** | microbillé, anodisé gris foncé | 120 x 97 x 36 | environ 85, estimation | [STEP](step/SB-10%20Saddle.step?raw=true), [plan](drawings/SB-10%20Saddle.pdf) |
| SB-11 | 1 | Bride | 6061-T6 | microbillé, anodisé gris foncé | 87 x 87 x 27,8 | 65,29 | [STEP](step/SB-11%20Output%20flange.step?raw=true), [plan](drawings/SB-11%20Output%20flange.pdf) |
| A07 | **2** | Support du frein | 6061-T6 | brut d'usinage | 31 x 31 x 5 | 10 USD (estimation, 2025) | [STEP](../hemy-v2.0/step/A07%20Brake%20support.step?raw=true) |
| A08 | **2** | Support de moteur | 6061-T6 | brut d'usinage | 59 x 58 x 5 | 17 USD (estimation, 2025) | [STEP](../hemy-v2.0/step/A08%20Motor%20support.step?raw=true) |
| A10 | **2** | Mâchoire de la platine | 6061-T6 | brut d'usinage | 34 x 23 x 23 | 17 USD (estimation, 2025) | [STEP](../hemy-v2.0/step/A10%20Saddle%20clamp.step?raw=true) |
| A12 | **2** | Grande poulie, 70 dents | 6061-T6 | brut d'usinage | 44 x 44 x 9 | 30 USD (estimation, 2025) | [STEP](../hemy-v2.0/step/A12%20Main%20pulley%2070%20teeth.step?raw=true) |
| SB-09 | 1 | Fenêtre du GPS | Polycarbonate, ou POM noir | brut d'usinage | 46 x 46 x 4 | - | [STEP](step/SB-09%20GPS%20window.step?raw=true) |

**A12 reste en aluminium : ne l'imprimez jamais.** Ces deux poulies entraînent les réducteurs. Imprimée, une poulie risque de tourner moins rond, et le télescope suivrait moins bien les étoiles. Celle en aluminium a fait ses preuves sur la v2.0 : en 27 heures de guidage, aucune erreur venant de ses dents n'est visible dans les journaux.

Prix du 28 décembre 2026, hors TVA, lus en anodisation naturelle : gris foncé et rouge peuvent changer le prix. **SB-10 : les 85 EUR sont une estimation.** Nous avons lu 71,65 EUR en 6061, et pas encore le prix en 7075. SB-03, SB-04 et SB-10 ont été rendues plus faciles à usiner le 30 décembre : leurs prix sont ceux de la forme précédente.

Chez [jlccnc.com](https://jlccnc.com/), les choix faits sur la page web comptent plus que le plan. Tolérance : ISO 2768 *medium*.

| Pièces | Matière | Taraudages | Finition |
|---|---|---|---|
| SB-01, SB-02, SB-03, SB-11 | 6061 | **Oui,** joignez le plan | microbillage + anodisation, mat, gris foncé (*dark gray*) |
| SB-04 | 6061 | **Oui,** joignez le plan | idem, rouge (*red*) |
| SB-10 | **7075** | **Oui,** joignez le plan | idem, gris foncé |
| SB-05 | 6061 | Non, mais joignez le plan | idem, naturel |
| A07, A08, A10, A12 | 6061 | Non | aucune |
| SB-09 | polycarbonate | Non | aucune |

- **Le gris foncé de JLC est clair.** L'auteur et [un constructeur](https://github.com/polvinc/HEMY/discussions/39) ont reçu un gris clair. Nos images le montrent plus foncé. Vous le voulez foncé ? Choisissez le noir (*black*) pour SB-01, SB-02, SB-03, SB-10 et SB-11, et écrivez `black` à la place de `dark gray` dans leurs remarques.
- **Anodisation simple, jamais *Hardcoat* (dure) :** sa couche est plus épaisse, et certaines pièces coulissent avec seulement 0,1 mm de jeu.

<details>
<summary><b>Remarque à coller pour chaque pièce, dans sa case <code>CNC Remark</code></b></summary>

| Ref | À coller tel quel, en anglais |
|---|---|
| SB-01 | Threads and depths as on the PDF, 6H. Whole part bead blasted, then anodised dark gray, matte. No masking. After the finish: seat 80.2 +0.1/0. Length 111, width 104, thickness 10: +-0.05. Machine the two ends with those of SB-03: equal within 0.03. Edges K sharp, see PDF. Places thinner than 1.5 are wanted: we accept the blasting there. |
| SB-02 | Threads and depths as on the PDF, 6H. Whole part bead blasted, then anodised dark gray, matte. No masking. After the finish: seat 80.2 +0.1/0. 109 between the rebates, width 104, thickness 10: +-0.05. Machine the rebates with those of SB-04: equal within 0.03. Corners of the rebates R0.5 at most. Edges K sharp, see PDF. Places thinner than 1.5 are wanted: we accept the blasting there. |
| SB-03 | Threads and depths as on the PDF, 6H. Whole part bead blasted, then anodised dark gray, matte. No masking. Length 111, width 104, thickness 10: +-0.05. Machine the two ends with those of SB-01: equal within 0.03. Round groove 2.7 +0.1/0 wide, 1.5 +0.05/0 deep. Edges K sharp, see PDF. Places thinner than 1.5 are wanted: we accept the blasting there. |
| SB-04 | Threads and depths as on the PDF, 6H. Whole part bead blasted, then anodised red, matte. No masking. Blind threads must not come through: the part must stay watertight. 109 between the rebates, width 104: +-0.05. Machine the rebates with those of SB-02: equal within 0.03, corners R0.5 at most. Edges K sharp, see PDF. Places thinner than 1.5 are wanted: we accept the blasting there. |
| SB-05 | Whole part bead blasted, then anodised natural, matte. No masking. QUANTITY 2, identical. No thread. Groove 2.7 +0.1/0 wide, 1.5 +0.05/0 deep. Inside face flat within 0.1 after the finish: blast the two faces alike. Places thinner than 1.5 are wanted: we accept the blasting there. |
| SB-10 | Threads and depths as on the PDF, 6H. Whole part bead blasted, then anodised dark gray, matte. No masking. 7075-T6 ONLY, not 6061. AFTER the finish: bore 45.1 +0.05/0 and two bores 23.1 +0.05/0, other parts slide there. End pocket E of these two bores, with its two flats: see PDF. Collar 79 +-0.1. No burr: cables pass there. Places thinner than 1.5 are wanted: we accept the blasting there. |
| SB-11 | Threads and depths as on the PDF, 6H. Whole part bead blasted, then anodised dark gray, matte. No masking. AFTER the finish: bore 45.1 +0.05/0. H2 to H5 are blind and must not come through; bottoming tap for H2 and H4. Collar 79 +-0.1. Step 83 +-0.1, 2 +-0.05 deep: a printed ring lies there. Round the edges W of the wire groove 0.5 to 0.8, no burr. Places thinner than 1.5 are wanted: we accept the blasting there. |
| A07 | Please open these plain holes, the file shows them at the size of the screw: 3 holes from 2.0 to 2.2 mm, 5 holes from 3.0 to 3.2 mm. Another part must go by hand into the 16 mm seat. No thread. As machined. Break sharp edges, no burrs. |
| A08 | Please open these plain holes, the file shows them at the size of the screw: 4 holes from 3.0 to 3.2 mm. No thread. As machined. Break sharp edges, no burrs. |
| A10 | Please open 1 hole from 6.0 to 6.4 mm (no thread), the file shows it at the size of the screw. The round body of 23.0 mm slides in a bore of 23.1 mm: never larger. As machined. Break sharp edges, no burrs. |
| A12 | GT2 belt teeth, 2 mm pitch: please confirm that you can cut them. No hole to open. Another part must go by hand into the 25.1 mm bore. Bore and teeth in one clamping if you can: the teeth must turn true with the bore. Break sharp edges, no burrs. |
| SB-09 | Plastic, never metal: a GPS antenna sits under it. Polycarbonate with UV protection, or black POM. Four plain holes of 3.4 mm, no thread. As machined. Both large faces flat and smooth: a rubber ring seals there. |

</details>

### Les pièces imprimées

**17 modèles, 19 pièces :** [STEP](downloads/HEMY-v2.1_2-printing_STEP.zip?raw=true) pour JLC3DP, [STL](downloads/HEMY-v2.1_2-printing_STL.zip?raw=true) si un autre service le demande.

Chez [jlc3dp.com](https://jlc3dp.com/), choisissez **SLS, nylon `3201PA-F`,** sans finition. SLS : un laser fait fondre de la poudre de nylon, couche par couche.

<details>
<summary><b>Les 17 modèles un par un</b></summary>

| Ref | Qté | Pièce | Matière | Taille, mm | Note | Prix pièce, USD | Fichiers |
|---|---|---|---|---|---|---|---|
| SB-13 | 1 | Boîtier des prises, sous la bride | SLS PA12 | 58,1 x 61,3 x 16,7 |  | 3,31, ancienne forme | [STEP](step/SB-13%20Inlet%20housing.step?raw=true), [STL](stl/SB-13%20Inlet%20housing.stl?raw=true) |
| SB-17 | 1 | Berceau de la carte à fusibles | SLS PA12 | 66 x 42,2 x 24,9 |  | 1,68 | [STEP](step/SB-17%20Fuse%20board%20cradle.step?raw=true), [STL](stl/SB-17%20Fuse%20board%20cradle.stl?raw=true) |
| SB-18 | 1 | Tube des câbles DEC | SLS PA12 | 61,8 x 53,2 x 69,4 | jamais en filament | 2,68 | [STEP](step/SB-18%20DEC%20cable%20tube.step?raw=true), [STL](stl/SB-18%20DEC%20cable%20tube.stl?raw=true) |
| SB-19 | **2** | Cache du V-ring | SLS PA12 | 102 x 102 x 7,5 |  | - | [STEP](step/SB-19%20V-ring%20cover.step?raw=true), [STL](stl/SB-19%20V-ring%20cover.stl?raw=true) |
| SB-21 | 1 | Tiroir de la platine | SLS PA12 | 72,4 x 24,8 x 22,8 |  | - | [STEP](step/SB-21%20Saddle%20drawer.step?raw=true), [STL](stl/SB-21%20Saddle%20drawer.stl?raw=true) |
| SB-22 | 1 | Couvercle du tiroir | SLS PA12 | 72,4 x 26,8 x 14,3 |  | - | [STEP](step/SB-22%20Saddle%20drawer%20lid.step?raw=true), [STL](stl/SB-22%20Saddle%20drawer%20lid.stl?raw=true) |
| SB-23 | 1 | Cache de la platine | SLS PA12 | 61,6 x 55,7 x 3,6 |  | - | [STEP](step/SB-23%20Saddle%20cap.step?raw=true), [STL](stl/SB-23%20Saddle%20cap.stl?raw=true) |
| SB-25 | 1 | Support du module Wi-Fi | SLS PA12 | 4,3 x 23,8 x 40,4 |  | - | [STEP](step/SB-25%20Wi-Fi%20bracket.step?raw=true), [STL](stl/SB-25%20Wi-Fi%20bracket.stl?raw=true) |
| SB-29 | 1 | Patte du module Wi-Fi | SLS PA12 | 3,4 x 23,8 x 16,6 |  | - | [STEP](step/SB-29%20Wi-Fi%20clamp.step?raw=true), [STL](stl/SB-29%20Wi-Fi%20clamp.stl?raw=true) |
| SB-30 | 1 | Couronne de la bride | SLS PA12 | 107 x 107 x 5 |  | 3,77 | [STEP](step/SB-30%20Flange%20ring.step?raw=true), [STL](stl/SB-30%20Flange%20ring.stl?raw=true) |
| PW-02 | 1 | Tube des câbles AD | SLS PA12 | 44,4 x 44,4 x 66,5 | jamais en filament | 1,73 | [STEP](../upgrades/power/step/PW-02%20Cable%20tube.step?raw=true), [STL](../upgrades/power/stl/PW-02%20Cable%20tube.stl?raw=true) |
| HM-01 | 1 | Drapeau AD | SLS PA12 | 25,8 x 22,3 x 3,5 | doit arrêter l'infrarouge | 1,05 | [STEP](../upgrades/homing/step/HM-01%20RA%20flag.step?raw=true), [STL](../upgrades/homing/stl/HM-01%20RA%20flag.stl?raw=true) |
| HM-02 | 1 | Drapeau DEC | SLS PA12 | 25,8 x 22,3 x 3,5 | doit arrêter l'infrarouge | 1,05 | [STEP](../upgrades/homing/step/HM-02%20DEC%20flag.step?raw=true), [STL](../upgrades/homing/stl/HM-02%20DEC%20flag.stl?raw=true) |
| HM-03 | 1 | Support du capteur AD | SLS PA12 | 31,4 x 25,9 x 7,4 |  | 1,05 | [STEP](../upgrades/homing/step/HM-03%20RA%20sensor%20bracket.step?raw=true), [STL](../upgrades/homing/stl/HM-03%20RA%20sensor%20bracket.stl?raw=true) |
| HM-04 | 1 | Support du capteur DEC | SLS PA12 | 32,1 x 26,6 x 7,4 |  | 1,05 | [STEP](../upgrades/homing/step/HM-04%20DEC%20sensor%20bracket.step?raw=true), [STL](../upgrades/homing/stl/HM-04%20DEC%20sensor%20bracket.stl?raw=true) |
| HM-05 | **2** | Barrette de serrage | SLS PA12 | 5,3 x 13,8 x 7,4 |  | 1,05 | [STEP](../upgrades/homing/step/HM-05%20Clamp%20bar.step?raw=true), [STL](../upgrades/homing/stl/HM-05%20Clamp%20bar.stl?raw=true) |
| B03 | 1 | Support de l'antenne GPS | SLS PA12 | 43 x 6,6 x 10 |  | 1,05 | [STEP](../hemy-v2.0/step/B03%20GPS%20antenna%20bracket.step?raw=true), [STL](../hemy-v2.0/stl/B03%20GPS%20antenna%20bracket.stl?raw=true) |

</details>

Prix du 28 décembre 2026, hors TVA. Texte à coller, en anglais :

```text
The quantity is in the name of each file: 2 pieces of SB-19 and HM-05.
All parts: nylon PA12 by SLS, 3201PA-F. No filament, no other process, no smoothing: other parts slide in.
Please remove all the powder, also from the two tubes SB-18 and PW-02 and from the small holes.
Thin places are wanted, please print them: half discs of 1.0 mm on HM-01 and HM-02, walls of 0.7 to 1.0 mm in SB-13, SB-17, SB-18, SB-21, HM-03, HM-04 and HM-05.
```

Trop minces pour cette boutique. Votre imprimante à filament suffit pour ces deux cales, mais pas pour les 17 modèles du dessus :

| Ref | Qté | Pièce | Matière | Taille, mm | Fichiers |
|---|---|---|---|---|---|
| HM-06 | **2** | Cale de réglage | n'importe quel plastique | 45 x 6 x 1,6 | [STL](../upgrades/homing/stl/HM-06%20Gauge.stl?raw=true), [STEP](../upgrades/homing/step/HM-06%20Gauge.step?raw=true) |

## Près de chez vous

| Ref | Acheter | Besoin | Quoi | Choisir | Prix pièce | Lien |
|---|---|---|---|---|---|---|
| - | 1 | 1 | Poignée, **elle porte toute la monture** | inox plein, M4, entraxe **96 mm** | 14,22 EUR | [Häfele 155.01.231](https://www.e.leclerc/fp/poignee-de-meuble-inox-mat-diametre-10mm-entraxe-96mm-155-01-231-3598647615048) |
| - | 1 | 1 | Cordelette de sécurité du télescope | cordelette de 3 mm | - | magasin de sport |
| - | 2 | 2 | Vis d'arrêt pour les deux bouts de votre queue d'aronde | le filetage de votre barre | - | quincaillerie |
| - | 1 | 1 | Fiche pour votre batterie | 15 A ou plus | - | magasin auto |
| - | 1 | 1 | Pâte à joint qui ne durcit pas | type Hylomar | - | magasin auto |
| - | 1 | 1 | Silicone **neutre** | jamais celui qui sent le vinaigre | - | magasin de bricolage |
| - | 1 | 1 | Fond de joint, mousse à cellules fermées | 15 mm, 0,1 m suffit | - | magasin de bricolage |
| - | 1 | 1 | Graisse silicone | petit tube, pour joints | - | magasin de bricolage |
| - | 1 | 1 | Fil électrique rigide, cuivre | 2,5 mm², une chute | - | magasin de bricolage |
| - | 1 | 1 | Ruban aluminium, pour les drapeaux HM-01 et HM-02 | quelques cm | - | magasin de bricolage |
| - | 1 | 1 | Vernis transparent pour circuits | n'importe lequel | - | magasin d'électronique |
| - | 1 | 1 | Taraud à main M3, pour la couronne SB-30 | M3 × 0,5 | - | magasin de bricolage |
| - | 1 | 1 | Clé Allen de 2 mm, petit bras coupé à 10 mm | n'importe laquelle | - | magasin de bricolage |
| - | 1 | 1 | Câble USB 2.0 pour la platine, 0,6 m ou plus, blindé | **3,5 mm de diamètre au plus** | - | magasin d'informatique |
| - | 10 | 10 | Embout à sertir pour fil 26 AWG (0,14 mm²) | sans collerette en plastique | - | magasin d'électronique |

## Options

| Vous voulez | Vous ajoutez |
|---|---|
| La monture sur une tête Vixen, sans la Polar Base | C18 (AliExpress), quatre S25 et quatre rondelles M5 (Bricovis) |
| Une queue d'aronde Losmandy sous le télescope | deux SD-02, quatre vis M5x16 (Bricovis) |
| Un contrepoids, pour les tubes lourds | SB-28, quatre vis M6x16 (Bricovis), et la barre, le poids et les bagues ci-dessous |

Le métal, chez JLCCNC, prix du 28 décembre 2026 :

| Ref | Qté | Pièce | Matière | Finition | Prix pièce, EUR | Remarque à coller | Fichiers |
|---|---|---|---|---|---|---|---|
| SB-28 | 1 | Support du contrepoids | 6061-T6 | microbillé, anodisé rouge | 20,54 | One thread M12 x 1.75, 6H, through: a plain hole of 10.2 in the STEP file. The four other holes are plain. The part rests on two pads 17 wide: in one plane within 0.03. Foot of the band: radius 1, not smaller. Whole part bead blasted, then anodised red, matte. No masking. | [STEP](step/SB-28%20Counterweight%20support%20without%20text.step?raw=true), [plan](drawings/SB-28%20Counterweight%20support.pdf). Avec son texte gravé : [STEP](step/SB-28%20Counterweight%20support.step?raw=true) |
| SD-02 | **2** | Plaque d'arrêt | 6061-T6 | brut d'usinage | 10,87 | Two holes of 5.5 mm, countersunk to 11 mm at 90 degrees on one face, for M5 flat head screws. No thread. As machined. | [STEP](../upgrades/saddle/step/SD-02%20Stop%20plate.step?raw=true) |

Pour le contrepoids :

| Ref | Acheter | Besoin | Quoi | Choisir | Prix pièce | Lien |
|---|---|---|---|---|---|---|
| - | 1 | 1 | Barre de contrepoids, 20 × 230 mm, M12 | ZWO **BC230** | 46,80 EUR (30 déc.) | [telescopes-et-accessoires.fr](https://www.telescopes-et-accessoires.fr/contrepoids/11104-barre-de-contrepoids-23cm-pour-monture-am5-zwo-6977641320610.html) |
| - | 1 | 1 | Contrepoids, **5 kg au plus,** alésage 20 mm | Sky-Watcher, deux poids de 1,5 et 3,5 kg, épais de 24 et 45 mm. 150 mm de diamètre au plus : la boutique ne le donne pas | 60 EUR (30 déc.) | [telescopes-et-accessoires.fr](https://www.telescopes-et-accessoires.fr/contrepoids/8346-contrepoids-5kg-sky-watcher-pour-eq5-eq3-2-15kg-35kg-3664055001657.html) |
| - | 2 | 2 | Bague d'arrêt, de chaque côté du poids | DIN 705 **A20** | - | chercher : shaft collar 20 mm DIN 705 |


## Quand les colis arrivent

- **Métal :** essayez une vis dans chaque taraudage. Un réducteur entre à la main dans les deux logements de 80,2 mm, une mâchoire A10 dans la platine.
- **A12 :** l'arbre creux d'un réducteur y entre à la main, et la courroie se pose bien dans les dents.
- **SB-13 et SB-21** entrent juste : gardez une lime fine à portée de main.
- **Circuits PCB06 :** DigiKey ne donne pas la version. 1.3 ? Voir le [guide de câblage](../hemy-v2.0/wiring.md#fit-the-modules).
- **GX12-4 :** la moitié qui reste sur la monture doit être celle avec les broches.
- **HM-01 et HM-02 :** le nylon SLS peut laisser passer l'infrarouge. Collez du ruban aluminium sur une face du demi-disque, jusqu'aux bords.

## Hors de France

- **AliExpress, DigiKey, JLC, LCSC :** les mêmes, sur le site de votre pays.
- **Bricovis :** n'importe quelle visserie, mêmes numéros DIN et ISO.
- **123roulement :** n'importe quel marchand de roulements, mêmes références.
- **Go Tronic :** [revendeurs du Pololu 5388](https://www.pololu.com/product/5388/distributors) par pays.
- **Poignée :** toute poignée M4 pleine, entraxe 96 mm.
- **Contrepoids :** une barre de 20 mm avec un bout M12 × 1,75, un poids de 5 kg au plus.
- **Hors de l'UE,** attendez-vous aux taxes d'importation de votre pays.

**Ensuite :** [construire la monture](build.fr.md).
