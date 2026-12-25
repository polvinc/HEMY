# HEMY v2 : améliorations, coûts, robustesse

> **Ce qui est devenu un kit :** la nouvelle bride de base et ses fusibles ([kit Alimentation](../upgrades/power/README.md)), la nouvelle platine ([kit Platine](../upgrades/saddle/README.md)) et la monture plus silencieuse ([kit Silence](../upgrades/quiet/README.md)). Ces kits sont calculés, ni fabriqués ni essayés.

Étude du 23/12/2026, à partir de la CAO, des schémas, des fichiers de fabrication, du code et de pages web lues le même jour. Chaque proposition a été recalculée par un second relecteur ; seuls les chiffres corrigés figurent ici. **Rien n'a été mesuré sur une monture.** Les propositions sur la structure, le frein ou l'alimentation sont à faire valider par une personne qualifiée, puis à essayer en charge sans télescope.

## 1. À faire d'abord : sécurité et fiabilité

| # | Problème | Correction | Coût |
|---|---|---|---|
| S1 | **Accouplement de frein A13 sans blocage axial.** Il peut glisser vers le roulement : le recouvrement avec le disque passe de 2,65 à 0,15 mm et le frein ne tient plus. Possible d'après la CAO, pas constaté. | Moyeu d'origine avec sa vis de pression, sur un axe bien meulé. Sinon entretoise de 2,5 mm (jamais plus de 3) entre roulement et A13, et frein-filet. | ~10-15 $ |
| S2 | **Tenue du frein : aucune valeur publiée.** L'auteur a essayé le frein de sa monture, autrement que ci-contre : il fonctionne. Le calcul donne au mieux 26 N·m, alors que 15 kg en demandent 26 à 30. | Essai courant coupé : 87 N à 0,30 m de l'axe AD. Tant qu'il n'est pas passé, se limiter à 20 N·m, soit 10,7 kg à 48° et 9,8 kg à 43° (centre de gravité à 20 cm de la platine). Une fois l'essai réussi : [tableau selon la distance](../mount/order/README.md#how-much-it-can-carry), toujours pour 20 N·m, et 13 kg au plus. | 0 |
| S3 | **L'axe DEC n'a pas de frein.** Moteur coupé, seul le frottement retient le tube. | Équilibrer le tube en DEC avant chaque session, courant coupé. | 0 |
| S4 | **La mémoire FRAM n'a pas de masse** : la broche 4 de U11 n'est reliée à rien dans les fichiers de fabrication. Une seule mauvaise lecture au démarrage peut effacer tous les réglages. | Pont de soudure entre les broches 4 et 3, plus une relecture dans le firmware. | 0 |
| S5 | **Le frein AD s'ouvre à la mise sous tension**, moteur non alimenté (0,3-0,5 s), puis environ 1 s pendant la calibration du driver. | Rappel de 1,5 kΩ sur `M1_ENA`. Mieux : une commande de frein séparée (1 fil, 1 patte de R8 levée, firmware à écrire). | ~0 |
| S6 | **Vis M3 de la platine et de la bride** : ni classe ni couple indiqués. | 21 vis M3x30 (9 sur la platine, 12 sur la bride : voir [README](notes.fr.md)), classe 12.9, 1,8 N·m, frein-filet, repère de peinture. | ~3 € (boîte ~27 €) |
| S7 | **Liaison des deux châssis :** la CAO met des M4x8, avec 3 mm de prise. | M4x10 sur tout le châssis A : il en faut 12 au total et plus aucune M4x8. Ne jamais charger la monture sans ses deux plaques latérales : l'effort sur ces vis serait environ 11 fois plus grand. | ~1-2 € |
| S8 | **Rien ne retient le télescope si les molettes se desserrent.** Une seule bride peu serrée tient environ 140 N, moins que le poids d'un tube de 15 kg. | Vis d'arrêt à chaque bout de la queue d'aronde du télescope. | < 1 € |
| S9 | **Entrée d'alimentation :** pas de protection contre l'inversion de polarité ni de condensateur avant l'eFuse. | Sur le câble : fusible 5 A et diode idéale. À l'entrée : 100 µF / 35 V **avec** 10 µF. La céramique seule est à éviter sous 19 V (pic calculé à 34 V, limite 30 V). **Traité par le kit Alimentation.** | ~8 $ |
| S10 | **Câbles de la platine :** ils passent dans l'arbre creux DEC, qui tourne 100 fois plus vite que l'axe, et le 12 V n'y est pas protégé. | Gaine tressée et fusible 3 A, ou supprimer ce passage de câbles. **Traité par les kits Alimentation et Platine**, avec un tube fixe dans chaque arbre. | quelques € |
| S11 | **Le guide renvoyait vers OnStepX officiel**, dont la version actuelle refuse le `Config.h` de HEMY. | **Fait** : les guides renvoient vers `mount/firmware/OnStepX`. Décider plus tard d'un portage vers une version récente et figée, qui gère un frein séparé. | 0 |

## 2. Réduire le coût

Les prix du BOM sont **par pièce** : le total réel est de **819 à 847 $** par monture, hors port, TVA, visserie et A13. Il manque aussi pour 25 à 40 $ environ de composants (interrupteur, jack, borniers, supports).

| # | Action | Gain par monture |
|---|---|---|
| C1 | Commander A01 à A08 (10 pièces) avec l'[offre mensuelle JLCCNC à 2-7 $](https://jlccnc.com/events/monthly-cnc-prototyping-subsidy) | 60 à 85 $ si les pièces sont acceptées, 0 sinon ; le devis tranche |
| C2 | Commande groupée de A09, A10, A11, A12 pour 5 montures | 35 à 75 $ net (règle générale, pas un devis) |
| C3 | Moteurs 17HM15-1684S (9,79 € chez le fabricant) au lieu de 20 $ | environ 18 $ avant port, et plus de couple (voir P1) |
| C4 | Antennes GPS (17 $) et WiFi (10 $) à moins de 3 $ | 3 à 18 $ net, à faire. **Prise corrigée :** l'antenne WiFi du BOM d'origine (RS 124-8672) était en RP-SMA, alors que le câble est en SMA. La liste nomme maintenant la Taoglas GW.26.0112, en SMA |
| C5 | Frein SWB-003 commandé avec les moteurs | ~8 $ avant port |
| C6 | Support de chercheur et poignée en option | 16 à 31 $, mais on retire une fonction |
| C7 | Grouper les PCB par 10 jeux | ~11 $ ; à 5 jeux, le prix du BOM est déjà à peu près atteint |

**Total réaliste à fonctions égales :** environ **730 $** seul (677 à 829) et **655 $** à cinq (576 à 729).

- **Un constructeur isolé paie plus que le BOM.** JLCPCB assemble au moins 2 cartes : compter environ 166 $ de cartes assemblées au lieu de 41 $. Partager une commande rapporte plus que la plupart des changements de pièces.
- **Stock :** DPS1135, AP63203, SDB628 et DRV103H semblaient à zéro chez JLCPCB le 23/12/2026. À vérifier avant toute commande de cartes.
- **Ne pas grouper trop tôt :** figer d'abord les plans, et corriger la masse de U11 et l'entrée d'alimentation.

## 3. Améliorer

| # | Action | Effet selon le modèle | Coût |
|---|---|---|---|
| P1 | Moteur AD 17HM15-1684S, même encombrement et même pas de 0,9° | 32,5 N·m à 2,5°/s sous 12 V au lieu de 23,6, avec l'inductance de 4,6 mH donnée par le fabricant (±20 %). `IRUN` et `IGOTO` à 1680, **flashés avant de charger la monture** : avec l'ancien réglage, il tiendrait moins bien que l'actuel | ~11 $ + port |
| P2 | Sans changer de moteur : 2°/s et `IRUN` 800 | 28,9 N·m en pointage, 34,2 en suivi. Pour 15 kg dans le sud de la France, 1,8°/s | 0 |
| P3 | Contrepoids de 5 kg au plus : une plaque de 14 mm vissée par-dessus A06, et une barre de 20 mm à bout M12 | Avec 5 kg à 25 cm de l'axe AD, un tube de 13 kg (centre de gravité à 12 cm de la platine) passe de 18,4 à 8,7 N·m à 45°. Soulage le moteur, le frein et le réducteur en AD, rien en DEC. **Ne relève pas la charge permise :** le télescope seul doit rester sous 20 N·m, et un tube de 15 kg (centre de gravité à 18 cm) en demande déjà 27,4. **Étudié :** [kit Contrepoids](../archive/french-guides-2026-12/kits/counterweight/README.fr.md), jamais construit ni essayé | ~45-60 $ + poids (estimé pour l'ancienne idée d'une plaque de 8 mm, sans devis) |
| P4 | Chien de garde matériel, lié au contrôle des limites | Redémarrage après 4 s de blocage. Seulement **après** S5, sinon le frein s'ouvre à chaque redémarrage | 0 |
| P5 | Capteurs de home sur les deux axes | Retour au home. Les limites sont ignorées pendant la recherche : réduire la distance maximale et essayer sans tube. **Étudié :** [kit Home](../archive/french-guides-2026-12/kits/homing/README.fr.md), distance limitée à 135°, jamais essayé | ~60-90 € (estimé, sans devis) |
| P6 | Prochaine série : poulies 80 dents | Rapport 4:1, PEC sur un tour, frein à 30 N·m. Jeux serrés (1 mm) | ~0 en neuf |
| P7 | V3 : réducteur AD taille 20 | 40 N·m nominaux au lieu de 24 ; nouveau châssis | non chiffré |

## 4. À écarter

- **Frein SWB-004 sur la poulie 16 dents** (je l'avais suggéré) : 140 N·m en sortie, au-delà des 108 N·m de choc d'un réducteur équivalent, et 30 pièces minimum.
- **Poulie DEC imprimée, plaques latérales plus fines, brides ou châssis imprimés :** ces pièces portent la charge.
- **Supprimer le circuit DRV103 ou le frein pour économiser.**
- **`AXISn_DRIVER_STATUS ON` avec le code actuel :** une simple préalerte coupe les deux moteurs, et DEC n'a pas de frein.
- **24 V**, et 19 V tant que la sortie de la platine n'est pas protégée.
- **Châssis +3 mm seuls :** en AD, la torsion du réducteur domine. À réserver à une V3.
- **Codeur de sortie pour l'autoguidage :** gain simulé faible (0,64 à 0,62″), pour plus de 220 € de capteur.

## 5. Ordre conseillé

1. **Tout de suite, gratuit :** S2 (limite de 20 N·m), **Déjà fait dans le dépôt :** limites AD à ±180° sur toutes les montures, S3 et S8 (consignes dans les guides), S11, P2, mouvements aux boutons limités à 60° et 120 s (`GUIDE_ANGLE_LIMIT`, `GUIDE_TIME_LIMIT`) ; à flasher sur chaque monture.
2. **Une séance d'essais sans télescope :** rapport 100 ou 101, tenue du frein, frottement frein ouvert, couple de décrochage. Elle dit s'il faut le moteur et le contrepoids.
3. **Une seule ouverture du côté AD :** S1, S6, S7, et P1 si l'essai le justifie. Puis refaire l'essai du frein.
4. **Une séance électronique :** S4, S5, S9, S10.
5. **BOM à jour**, puis firmware (P4, commande de frein), puis une révision unique des deux cartes.

## 6. Kits Alimentation et Platine : changements faits et changements à décider

Un contrôle des risques des deux kits, fait par calcul le 23/12/2026, a relevé ces points. Les guides portent déjà les consignes correspondantes. **K1 est fait. K2 est fait en partie. K4 est dessiné, pas essayé. K3 et K5 restent à décider.** Comme le reste des kits, ces changements sont calculés, ni fabriqués ni essayés.

| # | Risque | Consigne actuelle | Changement |
|---|---|---|---|
| K1 | **Fusible de la platine contourné.** Les fiches `INPUT` et `SADDLE` étaient identiques : reliées par erreur, elles laissaient la platine sans F1 et sans protection contre l'inversion | Repères de couleur, essai sans alimentation, une seule paire de XT30 à acheter pour les deux kits | **Fait :** `INPUT` est une Amass MR30 à trois contacts, celui du milieu vide. `SADDLE` reste une XT30U à deux contacts. La MR30 passe dans le tube de 13,2 mm. Reste un risque : mettre quand même une XT30 sur `INPUT` |
| K2 | **Batterie branchée sans fusible.** Une batterie de modélisme à fiche XT60 entre directement dans la prise de base | **Toujours interdit.** F0 reste obligatoire sur le câble. « Fusible 15 A à la batterie » à écrire à côté de la prise | **Fait en partie :** un fusible de 15 A, F3, juste derrière la prise, dans un petit boîtier sur le côté de la bride. Il limite les dégâts, mais il n'arrête pas les 16,8 V d'un pack de quatre éléments, et il ne coupe que 1000 A. Autoriser un pack branché directement demanderait un fusible qui coupe plus, ou une autre prise, et une protection contre une tension trop élevée |
| K3 | **Torsion des fils dans l'axe AD.** Sans capteur de home, les limites se décalent si l'axe est tourné à la main. De plus, les limites de ±180° se comptent en angle horaire et home est à +90° : elles laissent 270° d'un côté si quelqu'un élargit la limite de méridien (15° d'origine, arrêt vers 105°) | Repère peint « fils non tordus », limite de méridien laissée à 15° | **À décider :** une butée mécanique. Le capteur de home (P5, kit Home) ramène l'axe au bon endroit, mais il ne compte pas les tours : après plus d'un demi-tour à la main, les fils restent tordus d'un tour |
| K4 | **Retour du courant par la masse USB** si le gros fil de masse de la platine se coupe : aucun fusible ne s'ouvre | Essai du fil de masse chaque année | **Dessiné, à confirmer :** la [carte de liaison](../upgrades/saddle/boards/linkboard/README.md) porte un fusible réarmable de 0,5 A sur la masse USB, et un circuit qui coupe l'USB. Jamais fabriquée ni essayée. Elle ne remplace pas l'essai de chaque année |
| K5 | **Module Pololu soudé à l'envers :** il ne protège plus rien | Repères sur la carte, essai avant de poser les fusibles | **À décider :** un détrompeur sur la carte |

## 7. Ce qui reste incertain

- Frottement et caractéristiques réelles du ZXK17-100, centre de gravité des tubes, coefficients de vissage : supposés.
- Prix du BOM datant de mars 2025 ; prix AliExpress illisibles ; port supposé. Moteur, frein et barre M12 : prix vus dans des extraits de recherche seulement.
- Inductance du nouveau moteur : 4,6 mH selon la page du fabricant, avec ±20 % de tolérance. À 5,5 mH, le couple tombe à 27,6 N·m. Acheter un moteur avant d'en acheter deux.
- Le pied (plaque Vixen sur quatre M5 en ligne) n'a jamais été mesuré : le faire avant de dépenser en rigidité.

## Sources

- Usinage : [offre mensuelle](https://jlccnc.com/events/monthly-cnc-prototyping-subsidy), [règles de l'offre](https://jlccnc.com/help/article/special-deal-design-guidelines), [effet des quantités](https://www.hubs.com/knowledge-base/reducing-cnc-machining-costs-13-design-tips/)
- Antennes : [WiFi SMA mâle, 1,49 $](https://www.waveshare.com/sma-2.4g-2db-antenna.htm), [GPS 25x25, 2,23 $](https://jlcpcb.com/partdetail/C784385), [référence WiFi actuelle, en SMA](https://fr.rs-online.com/web/p/antennes-wifi/0736629), [ancienne référence, en RP-SMA](https://uk.rs-online.com/web/p/wifi-antennas/1248672)
- Protection d'entrée : [fiche DPS1135](https://diodes.com/datasheet/download/DPS1135.pdf), [page Pololu #5381](https://www.pololu.com/product/5381), qui renvoie vers la diode idéale #5383 (4,95 $)
- Frein : [fiche DRV103](https://www.ti.com/lit/ds/symlink/drv103.pdf)
- Réducteur taille 17 : [catalogue Hiwin Datorker 2025](https://s3.amazonaws.com/www.motionusa.com/hiwin/2025/Datorker-Strain-Wave-Gear-Catalog_2025.pdf)
- Firmware officiel : [`Validate.h` d'OnStepX](https://github.com/hjd1964/OnStepX/blob/main/src/Validate.h), où `LIMIT_STRICT` est refusé
