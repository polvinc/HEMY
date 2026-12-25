# Audit de l'électronique de HEMY

Fait le 24/12/2026 sur la branche `dev` (f36736a). **Tout est lu dans les fichiers ou calculé. Rien n'a été mesuré sur une carte.** Les numéros S1 à S11 et K1 à K5 sont ceux des [améliorations proposées](improvements.fr.md).

## 1. Conclusion

- **La carte principale et la carte frein marchent sur le papier, mais trois points touchent à la sécurité ou à la fiabilité :** la mémoire sans masse, le frein AD qui s'ouvre quand sa commande manque, et l'entrée 12 V non protégée. Tous les trois étaient déjà connus. Aucune carte corrigée n'existe.
- **Un défaut nouveau dépend de la version des drivers TMC5160.** La liste des pièces ne dit pas laquelle acheter.
- **Quatre cartes manquaient pour les kits.** Deux sont réunies dans la [carte de liaison](../upgrades/saddle/boards/linkboard/README.md), dessinée le 25/12/2026, jamais fabriquée : l'adaptateur USB du kit Platine et le raccordement des capteurs du kit Home. **Il en manque encore deux :** la commande de la base polaire et une petite carte d'entrée pour le kit Alimentation.
- **Les cinq cartes KiCad des kits passent le contrôle des règles de dessin sans erreur,** mais aucune n'a de schéma.

## 2. Ce qui a été contrôlé

| Contrôle | Résultat |
|---|---|
| Schémas v2.6.5M et frein 1.1, comparés à l'œil aux netlists des PCB EasyEDA | Aucune différence vue : les défauts du schéma sont aussi dans la carte |
| Gerbers publiés, continuité recalculée couche par couche : carte principale (juin 2025), frein, PCB2_1, PCB5_1, PCB5_2 | Conformes à leur netlist, **sauf PCB2_1 d'avril : masse coupée**. Outil maison, essayé avec des défauts ajoutés exprès : 12 ponts sur 12 vus ; 9 coupures de pistes fines sur 12 vues, les 3 autres sans effet réel (deux sur la masse, doublée par le plan, une dans une large pastille) |
| Carte principale, juin contre avril 2025 | Même netlist. Seule la référence de C78 et C79 change |
| Listes de composants contre fichiers de positions | Cohérentes. Les pièces à souder soi-même sont celles que le BOM annonce |
| Cartes des kits (fuse, inlet, saddle12v, saddleusb, homesensor), contrôle KiCad refait | 0 erreur, 0 liaison manquante |
| Broches du firmware (`Config.h`) contre le schéma | Conformes, y compris Serial2/Serial4, propres au Teensy MicroMod, et les capteurs home sur les broches 2 et 33 |
| Datasheets DPS1135, DRV103, AP63203/5, MB85RC64TA, brochage TMC5160 SilentStepStick | Lues. Voir les sources |

## 3. Erreurs de l'électronique existante

### 3.1 À corriger sur toutes les montures

| # | Erreur | Conséquence | Réparation | Statut |
|---|---|---|---|---|
| E1 | **Mémoire FRAM U11 : la broche 4 (VSS, la masse) n'est reliée à rien** | Une mauvaise lecture au démarrage peut effacer les réglages | Pont de soudure entre les broches 3 et 4 | Connu (S4), confirmé par la datasheet et les Gerbers |
| E2 | **Frein AD : il s'ouvre quand sa commande manque.** Sur la carte frein, R8 tire l'entrée du DRV103 vers « ouvert » dès que Q1 n'est plus commandé | Le frein s'ouvre au démarrage, avec un Teensy absent ou vierge, **et si le contact `M1_ENA` du petit connecteur se coupe** | 1,5 à 2,2 kΩ entre les broches 1 et 3 de P1, **sur la carte frein**. Jamais la broche 2. Cette place couvre aussi le contact coupé. Calculé : 2,5 à 2,7 V sur `M1_ENA`, assez pour bloquer le frein et couper le driver | Démarrage connu (S5). Contact coupé : **nouveau** |
| E3 | **Aucune protection contre l'inversion de polarité.** Le schéma s'intitule « Power reverse protection », mais le DPS1135 ne supporte pas moins de −0,3 V : il bloque un *courant* inverse, pas une *tension* inverse | Une alimentation inversée peut détruire la carte | Kit Alimentation, ou diode idéale sur le câble | Connu (S9). Titre trompeur : **nouveau** |
| E4 | **Pas de condensateur à l'entrée.** La datasheet demande au moins 10 µF | Pointe de tension au branchement | 100 µF 35 V **et** 10 µF, jamais la céramique seule | Connu (S9) |
| E5 | **Adaptateur USB PCB2_1 : le fichier d'avril 2025, sans masse, est toujours dans le dossier principal.** Le bon, de mars, est rangé dans `old/` | On commande facilement le mauvais | Échanger les deux fichiers | Masse connue. Rangement à corriger |

### 3.2 Selon les pièces achetées

**E6, nouveau : la broche 6 des drivers change de rôle selon leur version.**

| Version du SilentStepStick | Broche 6, à partir de `EN` | Ce qu'il faut |
|---|---|---|
| v1.3 | `CLK`, entrée d'horloge | **La relier à la masse**, dit Watterott |
| v1.4 et v1.5 | `DCO`, sortie | La laisser libre |

HEMY relie cette broche au Teensy (réseaux `M1_M4` et `M2_M4`, broches 32 et 26), et le firmware ne la configure jamais. Avec un module v1.3, l'horloge du driver est donc en l'air : courant ou micropas irréguliers possibles. Personne ne l'a constaté.

- **À faire :** lire la version sur vos modules. Sur un v1.3, relier la broche 6 à `GND` sur le module. Écrire « v1.4 ou v1.5 » dans le BOM.
- **À ne pas faire :** forcer ces broches à 0 dans le firmware. Sur un v1.4 ou v1.5, deux sorties se battraient.
- Pour une autre marque, lire le nom imprimé à côté de la broche.

### 3.3 Points à corriger à la prochaine révision

| # | Point | Remarque |
|---|---|---|
| E7 | **La prise SHC (jack 3,5 mm) porte le 5 V.** En enfonçant la fiche, le 5 V peut toucher les lignes série du Teensy, qui sont en 3,3 V | Ne jamais la brancher sous tension. À écrire dans le guide. Mettre un autre connecteur. **Nouveau** |
| E8 | **Seuil de surtension à 24,5 V** (R32 = 240 kΩ), alors que les kits s'arrêtent à 15 V | R32 = 150 kΩ donne 15,5 V. Incompatible avec une alimentation 19 V. Ne protège pas la platine, branchée avant l'eFuse. **Nouveau** |
| E9 | **400 µF derrière l'eFuse, pour 100 µF recommandés** | Calculé : montée en 10 ms et appel de 0,5 A, loin des 3 A de limite. Donc probablement sans effet, mais à voir à l'oscilloscope. Ne jamais réduire C33. **Nouveau** |
| E10 | **`FAULTB` et `IMON` de l'eFuse en l'air** | La datasheet met `FAULTB` à la masse si on ne s'en sert pas. Mieux : les relier au Teensy, pour connaître le courant et les défauts. **Nouveau** |
| E11 | Pas de rappel sur `M2_ENA` : l'état du moteur DEC n'est pas défini au démarrage | 10 kΩ vers 3,3 V. **Nouveau** |
| E12 | Sorties `DIAG` des drivers non reliées : un décrochage ou une surchauffe passe inaperçu, et le frein reste ouvert | À relier |
| E13 | Bouton de programmation du Teensy (broche 11) non câblé | Connu |
| E14 | Deux prises USB en parallèle, sans commutateur : la prise de la carte ne marche plus avec le faisceau de platine | Connu. Le mode 12 Mbit/s contourne le problème, jamais essayé. La [carte de liaison](../upgrades/saddle/boards/linkboard/README.md) le supprime, par calcul : jamais fabriquée |
| E15 | USB sans condensateur ni écrêteur sur le 5 V ; ancienne platine PCB5_2 sans aucune protection contre l'électricité statique | La carte USB du kit Platine corrige la platine. **Nouveau** pour la carte principale |
| E16 | IN1 : connecteur au pas de 2,54 mm, sans détrompeur ni verrou, jusqu'à 3 A. La même fiche entre dans U13 et H2, donc vers le Teensy | Connu. La [carte-fiche IN1](../upgrades/power/boards/in1-plug/README.md) le supprime, par calcul : jamais fabriquée |
| E17 | Ancienne platine et ancienne bride : pistes de 1 mm, sortie sans fusible, +12 V voisin de D+ et D− | Connu (S10), traité par les kits Alimentation et Platine |

## 4. Les cartes qui manquent pour les kits

| Kit | Cartes présentes | Ce qui manque |
|---|---|---|
| Kit Alimentation | Carte à fusibles, fusible d'entrée, et depuis le 25/12/2026 carte-fiche IN1 (C) | Rien |
| Kit Platine | 12 V, USB-C | **Adaptateur USB** (B) : le kit reprend celui de la v2.0 |
| Kit Silence | – | Rien |
| Base polaire | **aucune** | **Carte de commande** (A) |
| Kit Home | Capteur optique | **Raccordement sur H1** (B) |
| Kit Contrepoids | – | Rien |
| Toutes | – | **Carte principale et carte frein corrigées** (D) ; raquette (E) |

### A. Carte de commande de la base polaire — le plus gros manque

Aujourd'hui : une FYSETC E4 du commerce, un relais automobile, une diode, une résistance, un fusible réarmable, un bouton et une vingtaine de liaisons à la main.

- La version de la carte à acheter (V1.0 ou V1.3) n'est pas sûre, et la V1.3 n'a ni plan ni schéma trouvé.
- Rien ne protège contre une inversion, et le courant peut alors passer par l'USB du PC.
- Les trois fins de course sont en série : on ne sait pas lequel s'est ouvert.

**Carte proposée :** module ESP32, deux supports pour drivers TMC2209 du commerce, relais et circuit START sur la carte, lecture séparée des trois fins de course, protection d'inversion, fusible 3 A, sortie ventilateur, connecteurs à détrompeur. Garder les broches de l'E4 attendues par OAPA 1.3.7, pour que le firmware public reste utilisable. La coupure du 12 V doit rester matérielle, sans passer par l'ESP32.

### B. Carte de liaison, pour les kits Platine et Home

Deux besoins au même endroit : U13 (USB) et H1 (capteurs) sont à **3,8 mm** l'un de l'autre.

- Kit Platine : l'adaptateur PCB09 a une masse douteuse selon le fichier, et son câble est soudé. Pour sortir le tiroir, il faut dessouder.
- Kit Home : six fils à souder sur des pastilles au pas de 1,27 mm.

**Place vérifiée dans FreeCAD le 24/12/2026 : elle entre, mais pas dans la forme de l'adaptateur actuel.** Gabarit de 31,6 × 11,4 mm (la carte dessinée ensuite fait 31,6 × 11,9 mm), à la même hauteur que PCB09, essayé avec les modèles 3D des connecteurs JST. Tout est calculé, rien n'est mesuré sur une monture.

| Jeu avec | Adaptateur actuel | Gabarit |
|---|---|---|
| moteur DEC | 0,15 mm | 0,75 mm |
| driver DEC | **0** : 0,15 mm de recouvrement | 0,66 mm |
| support du capteur DEC (kit Home) | 1,2 mm | 1,8 mm |
| poulie et courroie DEC, qui tournent | – | 2,7 mm sous la fiche du capteur la plus proche |
| ouverture de la plaque supérieure de 6 cm | passe | passe, 0,8 mm au plus juste (la vis de fixation, comme aujourd'hui) |

**Carte proposée :** elle s'enfiche sur U13 et se visse sur C23. Dessous : un connecteur JST GH à 5 contacts pour l'USB, tourné vers la plaque latérale A, et deux JST SH à 4 contacts pour les capteurs. Il reste la place du fusible réarmable de la masse USB (K4) et d'un commutateur USB (E14).

- **Contour,** dans le repère des Gerbers de la carte principale (x ; y en mm) : (25,4 ; −9,5) (25,4 ; −2,1) (21 ; −2,1) (21 ; −3,3) (−6,2 ; −3,3) (−6,2 ; −14,0) (15,5 ; −14,0) (15,5 ; −9,5). Trou de 3,2 mm en (23 ; −5).
- **Ne pas la souder sur H1.** Elle couvre les vis du bornier MOT2 : il faut pouvoir la retirer. Aucune barrette courante au pas de 1,27 mm n'a été trouvée pour les 11 mm entre les deux cartes. Donc : quatre fils soudés une fois sur H1 (masse, 5 V, deux signaux) et une petite fiche sur le dessus de la carte.
- **Câbles à déplacer :** l'antenne GPS et l'antenne Wi-Fi passent aujourd'hui entre les deux drivers, à cet endroit. Les fils des moteurs frôlent l'encoche du coin.
- **Câble USB :** 12 mm seulement entre la fiche et la plaque latérale A. Retirer la gaine sur environ 30 mm au lieu de 10, pour que seuls les fils fins tournent.
- **À mesurer sur une monture :** la hauteur des drivers au-dessus de la carte principale. Le modèle 3D les dessine sans leurs supports femelles, 8,5 mm trop près de la carte. Le calcul prend 11 mm, d'après la nomenclature et les photos.
- **Radiateurs des drivers :** à cette hauteur, il reste 4,8 mm entre le circuit du driver et le moteur AD. Les radiateurs de 12 mm du modèle 3D n'entreraient pas. Les photos n'en montrent pas.

### C. Carte d'entrée IN1, pour le kit Alimentation

Aujourd'hui, les condensateurs de 100 µF et 10 µF sont soudés en l'air sur le câble, derrière une fiche sans détrompeur qui peut détruire la carte principale si elle est inversée.

**Carte proposée :** elle s'enfiche sur IN1 et porte les deux condensateurs et un connecteur à détrompeur et verrou. Le sens ne se contrôle alors qu'une fois, au montage.

**Dessinée le 25/12/2026 :** la [carte-fiche IN1](../upgrades/power/boards/in1-plug/README.md), 14,6 × 15,2 mm. Le connecteur est un Molex Pico-Lock de 2,6 mm de haut : les connecteurs courants, plus hauts, n'entrent pas au-dessus du moteur AD. Cinq broches de détrompage arrêtent la carte si elle est à l'envers, décalée, ou présentée sur U13 ou H2. Reste un trou : elle peut entrer dans le support vide d'un driver de moteur. Le condensateur fait 47 µF au lieu de 100 µF, faute de place. Tout est calculé, rien n'est fabriqué.

### D. Carte principale et carte frein corrigées

Les nouveaux constructeurs commandent encore des cartes avec E1 à E4. À faire en une seule révision :

- **Principale :** E1, E3, E4, E6 à E16, connecteurs verrouillés pour les capteurs home, sortie de frein séparée de `M1_ENA`. Elle rend B et C inutiles sur une monture neuve.
- **Frein :** logique inversée, fermé par défaut (E2), et retour de défaut du DRV103 vers le Teensy.
- **Composants :** quatre puces semblaient en rupture chez JLCPCB le 23/12/2026 (DPS1135, AP63203, SDB628, DRV103H). À revérifier avant de dessiner.

Les propriétaires actuels n'ont pas besoin de changer de carte : les réparations E1 et E2 et le kit Alimentation suffisent.

### E. Raquette

La carte principale a une prise SHC, mais le dépôt n'a ni carte ni programme pour la v2.0. L'ancienne (SHC Redux 1.5.2) est marquée obsolète. Facultatif : la page web et les applications la remplacent.

## 5. Lacunes générales

1. **Pas de schéma pour les cinq cartes des kits.** Elles viennent de scripts, avec une netlist écrite. KiCad ne peut donc pas faire de contrôle électrique, et un relecteur n'a rien à lire. À faire avant toute commande.
2. **Rien n'a été fabriqué ni essayé** dans l'électronique des kits.
3. **Aucune mesure sur la v2.0 :** courant total, impulsion du frein, pointe à l'entrée, température des drivers dans le boîtier fermé.
4. **Aucune protection de la platine contre une tension trop élevée** (K2). Une alimentation de 19 V arrive telle quelle à la caméra, même avec les kits.
5. **Les binaires de `mount/firmware/OnStepX/build` sont périmés :** ils associent le frein à l'autre axe. **Fait :** supprimés en décembre 2026.
6. **Il manquait un README dans `mount/boards`.** **Fait** en décembre 2026.

## 6. Ordre conseillé

1. **Tout de suite, sur votre monture :** version des drivers (E6), pont sur U11 (E1), résistance sur la carte frein (E2). Puis essai du frein sans télescope.
2. **Dans le dépôt :** ranger PCB2_1 (E5), préciser la version des drivers dans le BOM, avertir pour la prise SHC (E7), retirer les binaires périmés.
3. **Carte de liaison (B) puis carte IN1 (C) :** petites, et elles suppriment les soudures les plus délicates des kits Alimentation, Platine et Home.
4. **Schémas des cinq cartes existantes**, puis relecture par une personne qualifiée, puis une commande groupée de prototypes.
5. **Carte de commande de la base polaire (A)**, avec son firmware.
6. **Révision de la carte principale et du frein (D)**, après les mesures du point 3 de la section 5.

## 7. Ce qui n'a pas pu être vérifié

- **SDB628** (convertisseur du frein) : seule la fiche d'un équivalent a été lue. Elle donne 2,5 à 24 V en entrée et 28 V au plus en sortie. La sortie de HEMY est à 23 V (calculé).
- **M.2 du Teensy :** les pages de SparkFun étaient inaccessibles. Quelques broches sont confirmées par des extraits de recherche, le reste par le firmware, qui marche.
- **Position du 5 V sur la prise SHC :** le contact est connu dans le schéma, pas sa place sur la fiche.
- **Orientation des composants à l'assemblage :** à contrôler dans l'aperçu du fabricant.
- **AstrAlim**, projet voisin : pas audité.

## Sources

- [DPS1135, Diodes](https://www.diodes.com/datasheet/download/DPS1135.pdf) : tensions limites, condensateurs, `FAULTB`, seuils
- [DRV103, TI](https://www.ti.com/lit/ds/symlink/drv103.pdf) ; [AP63203/AP63205, Diodes](https://www.diodes.com/assets/Datasheets/AP63200-AP63201-AP63203-AP63205.pdf)
- [MB85RC64TA, RAMXEED](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/8200/865_MB85RC64TA.pdf) : broche 4 = VSS
- [TMC5160 SilentStepStick, Watterott](https://learn.watterott.com/silentstepstick/pinconfig/tmc5160/) : brochages v1.3, v1.4 et v1.5
- [MSDB628, équivalent du SDB628](https://atta.szlcsc.com/upload/public/pdf/source/20240802/6737B1C57A59CE60BB1FD07ECD1D1C3B.pdf)
