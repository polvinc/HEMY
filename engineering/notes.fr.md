# HEMY v2 : modèle et pistes d'amélioration

Modèle de la monture construit à partir du dépôt : STEP v2.0, schémas et routage EasyEDA, `Config.h` et code OnStepX 10.25i.

```bash
python3 engineering/hemy_model.py
python3 engineering/hemy_model.py --set pe_mesh=0.2 --set latitude=43
```

Chaque paramètre du script indique son origine : CAO, firmware, schéma, documentation, fiche constructeur ou **hypothèse**. Mesurés sur une monture réelle : les [couples tenus par les deux axes](#couples-mesurés-janvier-2027) et le [guidage](../firmware/guiding.md). Le reste est calculé.

## Ce que dit le modèle

| Grandeur | Valeur | Commentaire |
|---|---|---|
| Réduction, résolution | 350:1, 0,145″ par micropas | si le réducteur est bien un 100:1 (voir plus bas) |
| Périodes (s) | 861,6 / **430,8** / 246,2 / 196,9 / 12,3 / 2,46 | générateur d'ondes 1× et 2×, pignon moteur, galet de frein, courroie, micropas |
| Axe AD → plan d'appui de la platine | 78,5 mm | CAO |
| Couple de gravité AD, 15 kg, 48° | 25,9 N·m | centre de gravité à 258 mm de l'axe : 78,5 mesurés + 180 supposés |
| Réducteur : nominal / moyen / pointe | 24 / 39 / 54 N·m | catalogue taille 17, rapport 100 |
| Moment sur le roulement AD, 15 kg | 39 N·m pour ~124 admissibles | par analogie avec une unité SHF/DSH 17 ; valeur du ZXK17 inconnue |
| Couple utilisable à 1,33°/s (réglage depuis janvier 2027) | 39 N·m sous 12 V, 36 sous 11 V | à ±20 % ; marge de décrochage de 30 % déjà déduite. À 2°/s, le réglage d'avant : 28,9 sous 12 V ; à 2,5°/s : 23,6 |
| Couple utilisable à 1,25°/s, mode silencieux (HEMY v2.1, kit Silence) | 34 N·m sous 11 V | même marge |
| Couple utilisable en suivi, `IRUN` 800 | 34,2 N·m | même marge |
| Couple utilisable à 5°/s sous 12 V | 12,2 N·m | vitesse annoncée sur le plan v2.0 |
| Tenue de l'axe AD, frein fermé | **au moins 59 N·m, mesurés** | le calcul donnait 26,2 N·m : couple du catalogue, sans aucune perte |
| Tenue de l'axe DEC, moteur coupé | **environ 9 N·m, mesurés** | réducteur, courroie et moteur, sans frein |
| Raideur de torsion | 1 N·m de vent ≈ 13 à 21″ | le plus souple est près de l'équilibre ; réducteur seul |
| Suivi autoguidé simulé | 0,64″ RMS | amplitudes d'erreur supposées |

![Couple et vitesse](out/couple_vitesse.png)
![Charge et capacités](out/charge_vs_capacite.png)

## Couples mesurés (janvier 2027)

Essais de l'auteur sur sa v2.0 : monture sur un établi, bras de levier fixé sur l'axe, haltère sur le bras. Couples donnés pour un bras horizontal, sans compter son poids : les vraies valeurs sont donc un peu plus hautes. Une seule monture.

| Axe | Charge | Couple | Résultat |
|---|---|---|---|
| AD, frein fermé | 10 kg à 0,60 m | 58,9 N·m | ne tourne pas ; essai arrêté parce que le bras fléchissait |
| DEC, sans frein | environ 3 kg à 0,30 m | 8,8 N·m | commence à tourner |

- **Moteur DEC coupé, d'après le résultat :** sous courant à l'arrêt, il tiendrait environ 40 N·m (calculé).
- **Frottement :** les deux axes ont le même réducteur, le même moteur et le même rapport. Les 8,8 N·m de DEC donnent donc une idée du frottement AD frein ouvert. Le moteur coupé en fait environ 4,2 (supposé), le réducteur 4,6 : près de la borne basse du catalogue (2,8), loin de la haute (29).
- **Frein :** il apporte donc au moins 50 N·m en sortie, presque le double du calcul. Sur son arbre, cela fait 0,11 N·m sans pertes, ou 0,07 avec le rendement supposé du réducteur et de la courroie (0,62), pour 0,06 au catalogue. Les 26,2 N·m étaient donc une valeur basse, pas un maximum.
- **Limite permise : 25 N·m,** 2,4 fois moins que le couple tenu. Ce n'est plus le frein qui la fixe, mais le moteur : 39 N·m à 1,33°/s sous 12 V, 36 sous 11 V (28,9 et 26,2 à 2°/s, la vitesse d'avant), avec 30 % de marge, calculés à ±20 %. Un moteur qui décroche laisse le frein ouvert.
- **Réducteur :** 25 N·m restent sous les 31 N·m nominaux du vendeur, et à peine au-dessus des 24 du catalogue d'un réducteur de même taille.
- **Jamais plus de 15 kg :** les châssis ont été calculés à ce poids, pas au-dessus.
- **Reste à mesurer :** le couple de décrochage du moteur AD à 1,33 et à 2°/s, et le couple où le frein glisse vraiment, dans les deux sens.

## HEMY v2.1 à 15 kg (janvier 2027)

Le boîtier de la v2.1 avait été calculé à 10,7 kg. Refait à 15 kg, centre de gravité à 15 cm de la platine, avec la platine de la v2.1 à 87 mm de l'axe AD (78,5 mm sur la v2.0). Tout est calculé, puis recalculé à part une seconde fois. Rien n'est mesuré.

| | 10,7 kg à 20 cm | 15 kg à 15 cm | Limite |
|---|---|---|---|
| Moment sur le boîtier | 30,8 N·m | 35,6 N·m (+16 %) | |
| Contrainte dans les plaques, 6061-T6 | 3,7 MPa | 4,2 MPa | 240 MPa |
| Contrainte dans la platine, 7075-T6 | 8,6 MPa | 9,3 MPa | 460 MPa |
| Vis la plus chargée, marge contre le glissement, frottement 0,15 | 2,9 | 2,5 | 1 |
| La même, frottement 0,10 | 1,9 | 1,7 | 1 |
| Inclinaison de la platine due au boîtier | 25″ | 28″ | |

- **Le point faible est le serrage, pas le métal :** avec un frottement de 0,10 et des vis serrées 30 % trop peu, la marge tombe à environ 1,2.
- **Queue d'aronde Vixen :** marge de 1,7 à 15 kg contre le glissement dans la platine. Les deux vis d'arrêt et le cordon de sécurité restent obligatoires.
- **Le réducteur plie bien plus que le boîtier :** environ 367″ en torsion à 25 N·m.

## À vérifier en premier

### 1. Les vis de la platine sur le réducteur DEC (guide corrigé deux fois)

L'étape 12 du guide demandait **2 vis M3x30**. Le plan et le STEP de A09 ont **11 perçages**. J'avais donc écrit « une vis dans chaque trou » : **c'est impossible, et cette consigne était fausse.**

La couronne de sortie du réducteur a 20 positions, une tous les 18°, sur un cercle de 54 mm. Quatre d'entre elles, à 90°, sont occupées par les vis d'origine du réducteur (photo de l'étape 2 et CAO). Selon l'orientation de la platine, 8 ou 9 de ses 11 trous tombent en face d'un trou libre, **jamais 11**.

- **À faire :** chercher l'orientation qui laisse passer **9 vis**, et les poser toutes. Laisser vides les 2 trous restants.
- **À ne jamais faire :** retirer une des 4 vis d'origine pour faire de la place, ou forcer une vis contre elles. Elles ferment le réducteur.
- **Couple de glissement estimé :** 73 N·m avec 9 vis serrées à 1,2 N·m, 109 N·m à 1,8 N·m, contre 16 avec 2 vis (serrage et frottement supposés).
- **Bride de base A11 :** ses 12 trous passent tous, mais seulement dans 4 orientations, tous les 90°.

C'est cette liaison qui porte le télescope : à contrôler sur les montures déjà montées. La platine du kit Platine a un nouveau perçage, où chaque trou reçoit sa vis.

### 2. Le rapport est très probablement 101:1

Dans la CAO, la flexspline (柔轮) est fixée au châssis et la couronne rigide (钢轮) porte la sortie. Dans ce montage, un réducteur « 100 » donne 101:1, sauf si le fabricant a déjà compté cette configuration (200/202 dents → 101, 198/200 → 100). `Config.h` suppose 100.

- **Test :** compter les tours de la poulie 70T pour un tour de sortie.
- **Si c'est 101 :** la dérive actuelle est de 0,149″/s (8,9′ par heure) et l'erreur de 0,89° sur un goto de 90°. `AXIS1_STEPS_PER_DEGREE` et `AXIS2_STEPS_PER_DEGREE` deviennent `25137.778` ; `PEC_STEPS_PER_WORM_ROTATION` ne change pas.
- Après flashage, vérifier `:GXE4#` et `:GXE5#`. Si l'ancienne valeur persiste : `:SXAC,1#` puis `:ERESET#`.

### 3. Limites logicielles au démarrage (`Config.h` corrigé, à essayer)

Avec les anciens réglages, les limites ne s'activaient qu'au premier goto, à la première synchro ou au dé-parking, alors que le suivi partait dès la mise sous tension. L'horloge du Teensy déclarait aussi la date « prête » sans pile ni GPS (1ᵉʳ janvier 2019).

- **Changé, les trois ensemble :** `LIMIT_STRICT ON`, `TRACK_AUTOSTART OFF`, `TIME_LOCATION_SOURCE_FALLBACK OFF`. Le firmware compile ; il n'a pas été essayé sur une monture.
- **À l'usage :** aucun mouvement tant que la date et l'heure ne sont pas connues, par le GPS ou par l'application. Le suivi se lance à la main ou par un goto.
- **Attention, DEC :** les moteurs restent maintenant coupés jusqu'à la première commande. L'axe AD est tenu par son frein, l'axe DEC seulement par son frottement. Équilibrer le tube en DEC, ou le tenir jusqu'au départ du suivi.
- **Changé aussi :** `GUIDE_TIME_LIMIT` à 30 s (depuis le 25 décembre 2026 : 120 s, mais 60° au plus, voir `GUIDE_ANGLE_LIMIT`), vitesse de pointage à 2°/s (depuis le 1er janvier 2027 : 1,33°/s, et 1,25 sur la v2.1), `IRUN` à 800 mA avec `IGOTO` à 1000 mA sur les deux axes. Compilé, non essayé sur une monture.

### 4. Le frein AD s'ouvre brièvement à la mise sous tension

`M1_ENA` n'a pas de rappel au 3,3 V. Tant que la broche est en haute impédance, le frein est **ouvert** et le moteur n'est pas alimenté. Le constructeur de `Telescope` (`Telescope.cpp:88`) verrouille le frein environ 0,3 s après le départ du processeur : la fenêtre estimée est de **0,3 à 0,5 s**. Une première version de cette note annonçait 2,1 s ; c'était faux.

La rotation dépend surtout du frottement réel. Tube à l'horizontale, en négligeant le freinage du moteur :

| Tube | Frottement mesuré sur DEC (8,8 N·m) | Frottement haut du catalogue (33 N·m) |
|---|---|---|
| 6 kg | 0° | 0° |
| 9 kg | 7 à 18° | 0° |
| 15 kg | 44 à 80° | 0° |

Au-delà d'environ 5 kg, un tube à l'horizontale peut donc tourner : la mesure rend ce risque plus sérieux. La chute n'a pas été constatée. Le frein s'ouvre une seconde fois, environ 1 s, pendant la calibration du driver ; le moteur est alors alimenté.

- **Test, sans tube :** oscilloscope en déclenchement unique sur P3 et `M1_ENA`, ou écouter le clic. Un multimètre peut manquer l'impulsion.
- **Correction :** 1,5 à 2,2 kΩ entre les broches 1 (3,3 V) et 3 (`M1_ENA`) de P1, carte frein. **Jamais la broche 2, qui porte VIN.** Elle couvre aussi le mode programmation et un Teensy vierge.
- **En attendant :** mettre sous tension en position home, ou en tenant le tube.

### 5. Ne pas flasher les binaires du dépôt

Les `.hex` et `.elf` de `firmware/OnStepX/build` sont plus anciens que `Config.h` : broches AD et DEC inversées, frein associé à l'autre axe, PEC à 76800, GPS à 9600 bauds. **Fait** en décembre 2026 : ces fichiers ont été supprimés. Compilez toujours le firmware vous-même.

## Améliorations proposées

Les propositions chiffrées (sécurité, coût, performances, ordre conseillé) sont dans [les améliorations proposées](improvements.fr.md). Cette section garde le détail technique.

**15 kg sous 12 V.** À 2,5°/s, le modèle donnait 23,6 N·m pour 25,9 nécessaires : décrochage prévu près de l'horizontale. `Config.h` est passé à 2°/s (28,9 N·m), puis à 1,33°/s le 1er janvier 2027 (39 N·m), avec la même accélération. `SLEW_RATE_MEMORY` peut conserver l'ancienne vitesse : envoyer `:SX93,3#`, vérifier avec `:GX97#`. Au-delà de 2°/s sous 12 V, augmenter `IGOTO` n'apporte rien : la tension limite.

**Frein à 15 kg.** D'après le couple mesuré, marge d'au moins 2,2 à 48° de latitude et 2,0 à 43° (centre de gravité à 18 cm). Le calcul sur catalogue donnait 1,01 et 0,93.

**19 V et accessoires.** La monture renvoie son alimentation vers la platine **sans passer par l'eFuse** : sous 19 V, un accessoire 12 V branché là recevrait 19 V. Ne pas passer en 24 V : l'eFuse coupe à 24,5 V typiques.

**Entrée d'alimentation.** Aucun condensateur, écrêteur ni protection contre l'inversion de polarité en amont de l'eFuse, alors que sa fiche demande au moins 10 µF. Prévoir 100 µF / 35 V électrolytique **avec** 10 µF près de U8 : la céramique seule peut monter à 34 V au branchement sous 19 V (calculé), pour une limite de 30 V. Les pistes de renvoi font 1 mm : fusible de 5 A sur le câble et 3 A sur la branche platine.

**PEC sur 2 tours.** Le rapport 70/20 = 3,5 fait que l'erreur du pignon moteur s'inverse à chaque tour du générateur d'ondes. Une table d'un tour la double un tour sur deux ; deux tours la referment.

1. Lire `:GXE7#`, envoyer `:SXE7,179200#` (réponse 1), n'envoyer aucune commande `:$QZ` avant le redémarrage, puis `:ERESET#`.
2. Vérifier `:GXE7#` = 179200 et `:GXE8#` = 1728, puis effacer avec `:$QZZ#`.
3. Enregistrer sous autoguidage avec `:$QZ/#` (~29 min), sauver avec `:$QZ!#`, attendre 20 s. Relancer avec `:$QZ+#` à chaque session.

La table déborde alors sur la zone des catalogues utilisateur en FRAM : ne pas utiliser ces catalogues, ou passer `PEC_BUFFER_SIZE_LIMIT` à 1728 et inclure `Pec.h` dans `Library.h`. La phase se perd à toute synchro ou nouvel alignement.

![PEC sur 1 ou 2 tours](out/pec_1_vs_2_tours.png)

**PEC et autoguidage.** Dans la simulation, la PEC dégrade le suivi guidé : 0,82 à 0,89″ RMS contre 0,64″ sans. Elle rejoue aussi le bruit du seeing et l'engrènement de la courroie, avec 2 s de retard. Elle deviendrait utile pour une erreur lente supérieure à ±15-20″ environ.

**Poses d'autoguidage.** 1 à 2 s se valent (0,69 et 0,64″) ; éviter 4 s (0,72″).

**Châssis.** Essais simulés à 15 kg, en 6061-T6 (alliage confirmé par l'auteur) : flexion de 0,035 mm (A) et 0,026 mm (B) pour un objectif de 0,02 mm, avec des marges de résistance estimées à 6 et 8. Le corps du réducteur raidit l'ensemble et n'est pas compté : la réalité est entre ~0,012 mm et ces valeurs. Ces essais portaient sur chaque châssis seul.

**Châssis complet (étude du 24/12/2026).** Deux modèles, en coques et en volumes, avec les plaques et les vis. Avec 10,7 kg à 20 cm et 5 kg de contrepoids, dans la pire position, le télescope s'incline de 13 à 36″ (coques) ou de 22 à 104″ (volumes), selon la façon de représenter les assemblages. Des plaques latérales de 5 mm au lieu de 3 ne réduiraient la flexion que de 3 à 16 %. Sans ces plaques, elle serait au moins 8 fois plus grande. Ce sont les vis qui comptent : une poussée d'environ 100 à 170 N au bout de la barre du contrepoids suffit à faire glisser les assemblages, à un facteur 2 près selon le frottement. Couples des 28 vis : [guide d'assemblage](../hemy-v2.0/assembly.fr.md#vis-du-chassis). Rien n'a été mesuré.

**Codeur.** Le firmware contient `SERVO_TMC5160` et des codeurs BiSS-C, mais la boucle fermée n'est pas éprouvée ici. Il faut un émetteur-récepteur RS-422, revoir les ponts diviseurs de H1, la broche SD_MODE du module TMC, puis régler l'asservissement.

**`AXISn_DRIVER_STATUS ON`** détecte les courts-circuits et la surchauffe, pas les décrochages. Une simple préalerte arrête le suivi et coupe les deux axes : à essayer sur table d'abord.

## Électronique et documentation : points relevés

- **USB :** ne jamais brancher les deux prises à la fois, le 5 V et les données sont reliés. Les pertes de connexion viennent peut-être de la dérivation non terminée à 480 Mbit/s : essayer de forcer 12 Mbit/s (`USB1_PORTSC1 |= USB_PORTSC1_PFSC` dans `teensy4/usb.c`).
- **Pile :** ML1220 rechargeable (indiqué sur le PCB seulement), pas CR1220.
- **BOM :** manquent DC1, PS1 (Farnell 1550227, nécessaire pour activer l'eFuse), MOT1, MOT2, supports TMC, H1, H2, U13, B1, IN1.
- **WiFi T-01 C3 :** configuration non documentée ; `Pins.Esp32C3.h` / `Pins.Esp32c3.h` devrait bloquer la compilation sous Linux ; changer le mot de passe `password` avant le premier flashage.
- **`Assembly.md` :** références de vis corrigées aux étapes 2, 4, 6, 7, 8, 11, 12 et 14, d'après la CAO et les quantités du BOM. Les étapes 15 et 16 ne citent aucune vis. À l'étape 10, le guide dit M4x10 et la CAO M4x8 : non modifié. `pcb_assembly.md` est cité mais absent.
- **Valeurs contradictoires :** C08 à 40 ou 45 mm ; masse « < 4 kg » ou 5 kg (3,99 kg calculés) ; période 440 s ou 430,8 s ; 5°/s sur le plan, 1,33°/s dans le firmware ; le plan cite TeenAstro, le firmware est OnStepX.
- **Mécanique :** 5,7 dents en prise sur le pignon moteur AD et 5,1 sur le galet de frein, pour 6 recommandées. La courroie DEC est correcte, la lumière couvre l'entraxe. Le pied Vixen tient par quatre M5 en ligne ; la bride AD offre quatre autres trous M5 pour un appui plus large. Trous de passage M3 et M4 au diamètre nominal : préférer 3,2-3,4 et 4,3-4,5 mm.

## Mesures qui affineraient le plus le modèle

1. Le nombre de tours de poulie par tour de sortie.
2. Un journal PHD2 non guidé de 30 min : les périodes du tableau disent quelle pièce corriger.
3. Le couple de décrochage du moteur AD à 1,33 et à 2°/s, avec un bras et des poids. C'est lui qui fixe maintenant la charge permise.
4. L'impulsion du frein et la pointe de tension d'entrée à l'oscilloscope.

## Limites

- Les amplitudes par composante sont supposées ; seul le total d'environ ±10″ vient du README. Le classement des causes en dépend directement.
- Le ZXK17-100 n'a pas de fiche publique trouvée : les valeurs sont celles de réducteurs de même taille (CSF, SHF, Hiwin DSC/DSH).
- Le rendement supposé (0,65) est prudent face au catalogue (0,74 à 0,83), mais les joints d'une unité fermée peuvent en reprendre une partie.
- Le modèle ne couvre ni le trépied, ni la base, ni le jeu des vis, ni la flexion du tube.
- Les essais de résistance sont des estimations : faire valider toute pièce modifiée par une personne qualifiée avant d'y monter un instrument.

## Sources

- Couples taille 17, rapport 100 : [catalogue Harmonic Drive CSF/CSG](https://www.slideshare.net/Electromate/harmonic-csf-csgcatalog)
- Raideur, roulement, frottement et rapport R+1 : [catalogue Hiwin Datorker 2025](https://s3.amazonaws.com/www.motionusa.com/hiwin/2025/Datorker-Strain-Wave-Gear-Catalog_2025.pdf)
- Frein : [SWB-003](https://www.omc-stepperonline.com/dc-electromagnetic-brake-24v-0-06nm-8-5oz-in-for-nema-11-14-stepper-motor-swb-003), [SWB-004](https://www.omc-stepperonline.com/dc-electromagnetic-brake-24v-0-32nm-45-32oz-in-for-nema-14-stepper-motor-swb-004)
- Moteur 17HM15-0904S : [fiche revendeur](https://www.tindie.com/products/stepperonline/nema-17-stepper-motor-36ncm51ozin-stepperonline/)
- eFuse : [DPS1135](https://diodes.com/datasheet/download/DPS1135.pdf) ; commande du frein : [DRV103](https://www.ti.com/lit/ds/symlink/drv103.pdf)
