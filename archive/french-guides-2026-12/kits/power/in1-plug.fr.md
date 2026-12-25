# Carte-fiche IN1 – une fiche qui ne peut pas entrer à l'envers

*[In English](../../../../upgrades/power/in1-plug.md) · [Tous les kits](../README.fr.md)*

> [!IMPORTANT]
> **Prototype : jamais fabriqué, jamais monté.** Tout est calculé ou contrôlé sur le modèle 3D. [Mesurez votre monture](#mesurer-dabord) avant de commander.

Cette petite carte est une option du [kit Alimentation](README.fr.md). Elle s'enfiche sur `IN1`, l'entrée 12 V de la carte principale, et le câble de la carte à fusibles se branche dessus.

- **Elle ne peut pas entrer à l'envers dans `IN1`.** L'ancienne fiche n'a pas de détrompeur : inversée, elle peut détruire la carte principale.
- **Elle ne peut pas envoyer du 12 V dans `U13` (USB) ou `H2` (Wi-Fi) par erreur :** des broches en plus l'arrêtent avant que sa broche + n'entre.
- Vous contrôlez le + une seule fois, à l'établi.
- Les deux condensateurs sont sur la carte. Ils ne pendent plus sur le câble.

> [!CAUTION]
> - **Débranchez l'alimentation avant de retirer la carte de `IN1` :** ses deux broches sont nues.
> - **Débranchez l'alimentation et retirez F2 avant d'enlever un driver de moteur, le module Wi-Fi ou l'adaptateur USB.** Remettez F2 en dernier. La carte peut entrer dans le support vide d'un driver de moteur, et rien ne l'y arrête.

<img src="../../../../upgrades/power/pictures/in1-plug-mounted.png" width="960" alt="Deux vues 3D. À gauche, vue depuis les moteurs : la carte est entre le bornier du frein P3, la prise DC1 et l'interrupteur PS1 ; le câble en sort vers le Teensy, le fil rouge du côté de P3. À droite, en perspective : les broches de la carte entrent dans IN1, le connecteur J2 est à l'extérieur">

*Vues 3D, moteurs masqués. J2 : connecteur du câble. P3 : bornier du frein. DC1 : prise d'alimentation. PS1 : interrupteur.*

## Mesurer d'abord

Ouvrez la monture comme à l'étape 15 du [guide du kit Alimentation](README.fr.md#préparer-les-fils-dans-la-monture), alimentation débranchée. Si vous trouvez autre chose, ne commandez pas : [écrivez-nous](https://github.com/polvinc/HEMY/issues).

1. `IN1` doit être une **prise femelle** à deux trous. Si elle a des broches, cette carte ne va pas.
2. Hauteur de cette prise au-dessus de la carte principale : **8,5 mm** (8,0 à 9,0). Elle n'a été mesurée que sur une monture, et il existe des prises plus basses, de 5 mm.
3. Hauteur de l'interrupteur au-dessus de la carte principale : 7,8 mm dans le modèle 3D. Il doit être plus bas que la prise.
4. Place entre la carte principale et le dessus du moteur AD, monture fermée : **16 mm au moins** (17,4 mm dans le modèle 3D). Posez une boule de pâte à modeler à côté de `IN1`, fermez la plaque supérieure, rouvrez-la et mesurez la pâte.

## Pièces

| Pièce | Quantité | Usage |
|---|---|---|
| [Carte-fiche IN1](../../../../upgrades/power/boards/in1-plug/README.md) (notice en anglais) | 1 | S'enfiche sur `IN1` |
| Câble tout fait Molex **219657-2022** (2196572022) : fiche Pico-Lock 2,00 mm à un bout, deux fils nus à l'autre, 20 AWG, 150 mm | 1 | Vers la carte à fusibles. **Pas le 219656-2022 :** il a une fiche aux deux bouts |
| Gaine thermorétractable rouge et noire | quelques cm | Repères sur les fils |
| Ruban polyimide | quelques cm | Sur les soudures de la carte |

Vous n'avez plus besoin de la fiche à 2 broches pour `IN1`, des deux condensateurs séparés ni du fil 18 AWG du kit Alimentation. Il vous faut toujours l'attache isolée et sa vis M3x6.

## À l'établi

Ces étapes remplacent la ligne `IN1` de l'étape 32 et l'étape 34 du [guide du kit Alimentation](README.fr.md#carte-à-fusibles).

1. Soudez et contrôlez la carte comme dans [sa notice](../../../../upgrades/power/boards/in1-plug/README.md#solder-it-by-hand).
2. Branchez le câble dans J2. Poussez les deux côtés en même temps, bien droit, jusqu'à la butée. Les deux verrous doivent tenir.
3. **Trouvez le fil + au multimètre, pas à sa couleur.** C'est le fil qui bipe avec le contact 2 de J1, marqué + sur la carte. Mettez-lui une gaine rouge, **tout près de la fiche**, et une noire à l'autre.
4. Débranchez le câble : pincez les deux verrous des côtés entre deux doigts et tirez droit, par les deux fils. Coupez-le à **110 mm** de l'arrière de la fiche (105 à 115 mm).
5. Soudez-le aux pastilles `IN1` de la carte à fusibles : **le rouge sur la pastille arrondie (+), le noir sur la pastille carrée (−)**. Rebranchez-le dans J2 : il y reste désormais.
6. Continuez avec les étapes 33 et 35 à 46 du guide du kit Alimentation. À l'étape 46, le contact de gauche de F2 doit biper avec le contact 2 de J1.
7. **Contrôlez la polarité sous tension. Ce contrôle est obligatoire :** la diode de la carte ne le remplace pas. Carte hors de `IN1`, posée sur une matière isolante. Alimentation de labo, 13 V limités à **0,5 A**, sur `IN`, F2 en place. Entre les contacts 1 et 2 de J1, vous devez lire **+13 V sur le contact 2**.
    - Si l'alimentation reste en limitation, débranchez-la. Contrôlez de nouveau que le contact de gauche de F2 bipe avec le contact 2 de J1. **Pas de bip :** les deux fils sont inversés. Échangez-les sur la carte à fusibles, puis reprenez à l'étape 46 du guide du kit Alimentation. **Bip : ne touchez pas aux fils.** D1 ou C1 est à l'envers, ou il y a un pont de soudure : refaites les [contrôles de la carte](../../../../upgrades/power/boards/in1-plug/README.md#check-the-board-alone).
    - Si votre alimentation n'a pas de limite de courant, mettez un fusible de **2 A** dans F2 pour ce contrôle. En cas de défaut, il saute en quelques secondes. S'il saute, cherchez la cause de la même façon, avant de changer quoi que ce soit.
8. Débranchez l'alimentation, retirez F2, et attendez qu'il reste moins de 1 V. Entourez les broches de la carte de ruban jusqu'au montage.

## Dans la monture

Ces étapes remplacent les étapes 42 et 43 de [Refermer le haut](README.fr.md#refermer-le-haut). Alimentation débranchée, F2 retiré.

1. **Vissez d'abord les fils du frein sur P3** (étape 41). Ils quittent P3 du côté opposé à la carte, la contournent du côté de l'ouverture, puis descendent entre les deux moteurs. **Aucun ne doit passer entre la carte et le moteur AD :** sous J2, il ne reste que 2 mm (calculé). Ce chemin est une première idée, à essayer.
2. Collez un morceau de ruban polyimide sur le moteur DEC, en face du bord de la carte.
3. Retirez le ruban des broches. Laissez le câble dans J2. Tenez la carte par ses bords, le mot HEMY du côté des moteurs, J2 du côté du bornier du frein, et enfoncez-la bien droit dans `IN1`. Elle s'arrête quand son plastique touche la prise. **Si elle s'arrête 3 à 6 mm trop haut, elle est au mauvais endroit, ou une broche de détrompage touche une patte de l'interrupteur : ne forcez pas.**
4. Regardez de côté : la carte est parallèle à la carte principale, et aucune de ses broches ne touche une patte de l'interrupteur.
5. Tenez le câble avec l'attache isolée, sous la tête de la vis du Teensy : la M3x6 va là, à la place de la M3x5. **Cette attache est obligatoire :** elle éloigne le câble du disque du frein, et le câble ne doit jamais tirer sur la carte. Aucune boucle ne doit pendre entre les deux moteurs.
6. Continuez à l'étape 44 du guide du kit Alimentation. À l'étape 45, le câble doit être à plat au-dessus du moteur AD, comme les autres fils.
7. Pendant les [contrôles sous tension](README.fr.md#contrôles-avant-de-monter-un-télescope), mettez une fois l'interrupteur de la monture sur arrêt : **la monture doit s'éteindre.** Si elle reste allumée, une broche de détrompage relie deux pattes de l'interrupteur : débranchez l'alimentation et regardez K2.

## Ensuite

- **Câble en place, la plaque supérieure s'ouvre de 60 mm au plus.** Pour l'ouvrir davantage, débranchez l'alimentation, sortez le câble de son attache, puis retirez la carte de `IN1` bien droit, par ses bords, avec son câble. Ne tirez jamais sur le câble. Entourez les broches de ruban.
- Quand un guide dit de débrancher IN1, faites la même chose.
- Vous pouvez aussi débrancher le câble de J2, mais le bornier du frein est tout près d'un de ses deux verrous. Faites-le avec la carte dans la main.
- À chaque ouverture de la monture, regardez la carte : est-elle toujours au fond de sa prise ?
- **Pour revenir à la v2.0,** retirez la carte et gardez-la avec son câble.
