[Accueil](../README.fr.md) · [HEMY v2.1](README.fr.md) · [Pièces](parts.fr.md) · [Acheter](buy.fr.md) · **Construire** · [Câblage](wiring.fr.md) · [Utiliser](use.fr.md) · *[In English](build.md)*

# Construire la HEMY v2.1

34 étapes courtes, chacune avec son image. Prenez votre temps : comptez quelques soirées, et deux nuits d'attente.

**Lire les images.** <b>Bleu</b> : les pièces de l'étape. <b>Orange</b> : les vis. <b>Pâle</b> : ce qui est déjà monté. Une flèche montre où va la pièce. Un numéro renvoie à une ligne du tableau sous l'image.

*Cet ordre a été vérifié sur le modèle 3D. Personne ne l'a encore suivi avec de vraies pièces. Quelque chose ne va pas ? Arrêtez-vous, et [demandez-nous](https://discord.gg/SYYkTSaXZt).*

## Avant de commencer

- **Lisez une fois toutes les étapes.**
- **Préparez tous les fils et toutes les cartes sur votre table,** avec la liste des [câbles](wiring.fr.md#les-câbles). Rien ne se soude dans la monture.
- **Électronique :** sur la table, soudez et essayez la [carte d'alimentation](boards/power/README.md), et préparez l'[ERB avec ses modules](boards/erb/README.md) (pages en anglais). Les deux [programmes](../firmware/README.fr.md#hemy-v21) se chargent avant l'étape 13 : dans l'ERB en copiant un fichier, dans le module Wi-Fi avec son adaptateur.
- **Cartes de la platine :** [leur page](../upgrades/saddle/boards/README.md) (en anglais) a été écrite pour la v2.0. Sur la v2.1, JP1 de la carte USB reste ouvert.
- **Trois pièges :** le MT3608 ne donne 24,0 V qu'après réglage de sa petite vis, à faire avant de brancher le frein ; un capteur de départ branché sur la prise `SERVO` de l'ERB est détruit ; un moteur branché ou débranché sous 12 V tue son circuit de commande.
- **Quatre vis S15 :** vissez un écrou, sciez à 32 mm sous la tête, limez le bout, dévissez l'écrou : il nettoie le filet.
- **Deux nuits :** la pâte à joint repose après l'étape 17, le silicone sèche à l'étape 29.
- **Le 12 V reste débranché,** sauf quand un essai le demande.

**AD** (RA en anglais, le nom gravé et imprimé) est l'axe qui suit le ciel, **DEC** celui qui choisit la cible. **L'avant** est le côté de la platine, **l'arrière** la plaque rouge, **le pied** le côté de la bride, en bas. La porte **−Y** est du côté du moteur AD, la porte **+Y** du côté du frein. La **position de départ** (Home) : platine vers le pôle, fils au repos.

<details>
<summary><b>Outils et consommables</b></summary>

| | |
|---|---|
| Clés | Allen de 1,5 (bout sphérique), 2 (et une courte, 16 mm au plus), 2,5 (et un embout long), 3, 4, 5 ; Torx T10 et T20, aussi en embouts pour les outils dynamométriques ; clés plates 4, 5, 5,5, 8, et une pour le bouton-poussoir ; tournevis cruciforme et petit tournevis plat |
| Couple | un tournevis de 0,1 à 1 N·m, un autre outil de 1,5 à 4 N·m |
| Mesure | pied à coulisse de 200 mm, multimètre, peson de 10 kg, carton de 0,5 mm, les deux cales imprimées HM-06 |
| Fils | fer à souder, pince à sertir pour contacts JST, air chaud, alimentation de labo à courant limité |
| Outillage à main | brucelles, pince, taraud M3, lime douce, scie à métaux, lampe, feutre peinture, cure-dent ; une clé à sangle pour le contrepoids |
| Consommables | frein-filet moyen, colle Loctite 401 (cyanoacrylate : une toute petite goutte à l'extérieur de l'écrou, au cure-dent), pâte à joint qui ne durcit pas, silicone neutre, graisse silicone, cordon de mousse, vernis pour cartes, gaine thermo, gaine tressée, ruban polyimide, ruban d'aluminium, ruban blanc et jaune, colliers |

« À la main » dans une étape : aucun couple n'a été calculé pour cette vis. Serrez comme pour une petite pièce en aluminium, sans forcer. **Pas de frein-filet sur le plastique :** il peut le fissurer.

</details>

## A. L’axe AD

### 1. Réducteur AD : monter la grande poulie

<img src="build/01.jpg" width="760" alt="Étape 1 : Réducteur AD : monter la grande poulie">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Réducteur AD | C06 | 1 |
| **2** | Grande poulie AD, 70 dents | A12 | 1 |
| **3** | Vis sans tête M3x3, bout pointu | S07 | 3 |

1. Retirez les trois vis sans tête de l’arbre creux.
2. Mettez les trois M3x3 par l’intérieur, la pointe vers l’extérieur, sans qu’elle dépasse de l’arbre.
3. Côté large vers le réducteur, poussez la poulie à fond. Serrez les trois vis peu à peu, l’une après l’autre : elles la centrent aussi. Jamais de poulie imprimée ici : elle tournerait moins rond, et le guidage en souffrirait.
4. Faites un repère sur la poulie, un sur la couronne de sortie, un sur le corps. Comptez les tours de poulie pour un tour exact de la couronne : 100 ou 101 ? Notez-le. 101 est probable, d’après les notes de l’auteur : deux valeurs changent alors à l’étape 28, voir les [réglages](../firmware/settings.md#options-of-your-mount) (en anglais).

*Vis : 3 × vis sans tête M3x3, bout pointu : à la main, toutes autant.*

*Outils : clé Allen 1,5 à bout sphérique, pied à coulisse.*

**Vérifiez :** Les dents tournent rond à 0,2 mm près ; visez 0,1. Là où les dents dépassent le plus, desserrez cette vis et serrez les deux autres. 0,2 mm ajoute environ ±9 secondes d’arc d’erreur lente (calculé), que l’autoguidage corrige. De l’autre côté, l’arbre creux dépasse de 8,5 mm de la couronne de sortie. Plus de 8,7 : arrêtez, demandez-nous.

> [!WARNING]
> Ne touchez jamais aux quatre vis noyées de la couronne de sortie : elles tiennent le réducteur fermé.

### 2. Réducteur AD sur sa plaque SB-01

<img src="build/02.jpg" width="760" alt="Étape 2 : Réducteur AD sur sa plaque SB-01">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Plaque AD | SB-01 | 1 |
| **2** | Vis à tête bombée M3x30 | S14 | 7 |
| **3** | Rondelle M3 | S02 | 7 |
| **4** | Écrou bas M3 | S10 | 7 |
| **5** | Vis M6x8 avec sa rondelle étanche, ferme un trou d'écoulement |  | 2 |

1. Fermez les deux trous d’écoulement, par l’extérieur : une M6x8 dans chacun, sur sa rondelle étanche.
2. Essuyez le logement de la plaque. Enfoncez le réducteur à la main : le logement le centre, et il ne doit pas basculer. Ses quatre vis du corps (côté poulie) comme sur l’image.
3. Sept M3x30 par l’extérieur, rondelle et écrou dedans. Les trois trous taraudés restent vides.
4. Ensuite seulement, retirez deux vis du corps : à côté du trou du milieu arrière, et côté -Y.

*Vis : 7 × M3x30 tête bombée : 0,6 N·m, pâte à joint sous la tête ; 2 × M6x8 tête bombée : à la main, jusqu’à presser le caoutchouc de la rondelle.*

*Outils : clé Allen 2, clé Allen 4, clé plate 5,5.*

**Vérifiez :** Les trois trous vides : milieu du bord arrière et les deux suivants vers +Y. Le support moteur prend la place des deux vis du corps à l’étape 7.

> [!WARNING]
> Jamais avant d’avoir serré les M3x30, et jamais plus que ces deux : les vis du corps tiennent le réducteur fermé.

### 3. Frein : vis plus longues, gaine et prise

<img src="build/03.jpg" width="760" alt="Étape 3 : Frein : vis plus longues, gaine et prise">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Frein SWB-003 | C15 | 1 |
| **2** | Vis à tête cylindrique M2x10 | S04 | 3 |
| **3** | Câble du frein, 2 fils jaunes, prise volante |  | 1 |

1. Ouvrez le frein : trois vis cruciformes, très serrées. Gardez-le à plat, les ressorts restent dans leurs trous.
2. Remplacez les trois vis M2 prisonnières par des M2x10. Refermez.
3. Gaine thermo de 15 mm sur les deux fils, jusqu’au frein. Chauffez très peu.
4. Sertissez le connecteur en ligne : boîtier de 3 contacts, celui du milieu reste vide.

*Vis : 3 × M2x10 tête cylindrique.*

*Outils : tournevis cruciforme, air chaud, pince à sertir.*

**Vérifiez :** Ni copeau ni colle dans la fente du disque.

### 4. Frein : arbre, poulie et support du haut

<img src="build/04.jpg" width="760" alt="Étape 4 : Frein : arbre, poulie et support du haut">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Support du frein, côté frein | A07 | 1 |
| **2** | Rondelle M2 | S01 | 3 |
| **3** | Écrou bas M2 | S09 | 3 |
| **4** | Roulement 625ZZ | C05 | 1 |
| **5** | Axe du frein Ø5 x 40 | C08 | 1 |
| **6** | Rondelle M5 | S03 | 2 |
| **7** | Poulie GT2, 16 dents | C01 | 1 |

1. Meulez le méplat de l’arbre de 0,5 mm, pour le moyeu carré.
2. Roulement dans le support, arbre au travers. Poulie entre ses deux rondelles, dents à l’opposé du frein.
3. Moyeu sur le bout long, à 1 mm du support, vis de pression sur le méplat.
4. Frein sur le moyeu, fils au coin sans entretoise. Rondelles et écrous M2.

*Vis : 1 × vis de pression du moyeu : frein-filet moyen ; 3 × écrou bas M2 : à la main.*

*Outils : lime ou meule, pied à coulisse, clé plate 4, clé Allen 1,5.*

**Vérifiez :** Tournez l’arbre à la main : il résiste, sans courant le frein est fermé. La poulie reste libre dessus jusqu’à l’étape 5.

### 5. Frein : support du bas sur le réducteur

<img src="build/05.jpg" width="760" alt="Étape 5 : Frein : support du bas sur le réducteur">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Support du frein, côté plaque | A07 | 1 |
| **2** | Vis à tête cylindrique M3x10 | S05 | 3 |
| **3** | Entretoise M3x19 | C12 | 3 |
| **4** | Roulement 625ZZ | C05 | 1 |
| **5** | Rondelle M3 | S02 | 2 |
| **6** | Vis M3x35, coupée à 32 |  | 2 |

1. Sur l’établi : trois entretoises sur le support, vis par dessous. Roulement dans son logement.
2. Essayez le bloc frein dessus : l’arbre s’arrête juste dans le support et tourne librement. Serrez la poulie sur le méplat.
3. Posez le support seul sur le réducteur. Deux M3x35 coupées à 32 mm, têtes dedans, dans le taraudage de SB-01.
4. Par l’extérieur, remplissez de pâte à joint le petit creux au-dessus de chacun des deux bouts.

*Vis : 3 × M3x10 tête cylindrique : à la main ; 2 × vis sans tête de la poulie 16 dents, une sur le méplat : à la main, frein-filet moyen ; 2 × M3x35 coupée à 32 mm : 0,8 N·m, frein-filet moyen.*

*Outils : clé Allen 2,5, clé Allen 2, clé Allen 1,5, clé plate 5.*

**Vérifiez :** Les bouts restent 0,5 mm sous la face extérieure de SB-01.

### 6. Moteur AD sur son support, avec sa courroie

<img src="build/06.jpg" width="760" alt="Étape 6 : Moteur AD sur son support, avec sa courroie">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Moteur AD 17HM15-0904S | C07 | 1 |
| **2** | Câble du moteur AD, 4 fils, prise volante |  | 1 |
| **3** | Poulie du moteur AD, 20 dents | C02 | 1 |
| **4** | Entretoise M3x21 | C11 | 3 |
| **5** | Courroie GT2 AD, 200 mm | C04 | 1 |
| **6** | Support du moteur AD | A08 | 1 |
| **7** | Vis M3x35, coupée à 32 |  | 1 |
| **8** | Rondelle M3 | S02 | 1 |
| **9** | Vis à tête bombée M3x12 | S12 | 3 |

1. Poulie sur l’arbre, à 2,5 mm du moteur, dents vers le bout de l’arbre.
2. Tournez le moteur : câble du côté du trou rond et de la lumière courte.
3. Trois entretoises : le coin de la grande découpe reste libre. La courroie sort par là. Chaque entretoise doit toucher le moteur. Si elle s’arrête avant, raccourcissez son filetage à 4 mm, ne forcez pas.
4. Vis coupée et rondelle dans la lumière courte maintenant, puis le support.

*Vis : 3 × M3x12 tête bombée : à la main.*

*Outils : clé Allen 2, clé Allen 1,5.*

> [!WARNING]
> Si vous oubliez la vis coupée ou la courroie, il faut redémonter le support.

### 7. Moteur AD, courroie et frein ensemble

<img src="build/07.jpg" width="760" alt="Étape 7 : Moteur AD, courroie et frein ensemble">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **+** | Ensemble du moteur AD (assemblage déjà fait) | | 1 |
| **+** | Ensemble du frein (assemblage déjà fait) | | 1 |
| **1** | Vis à tête bombée M3x16 | S13 | 2 |
| **2** | Vis à tête cylindrique M3x10 | S05 | 3 |

1. Moteur sur le réducteur, courroie sur la grande poulie. Deux M3x16, chacune sur une rondelle S02 (pas dessinée), vis coupée, sans serrer.
2. Courroie sur la poulie du frein, frein fermé sur ses entretoises : trois M3x10.
3. Réglez la poulie du moteur à la hauteur des deux autres. Bloquez-la.
4. Écartez le moteur jusqu’à ce que la courroie soit droite. Serrez ses vis. Deux longs colliers, lâches, autour.
5. Par l’extérieur, remplissez de pâte à joint le petit creux au-dessus du bout de la vis coupée.

*Vis : 2 × M3x16 tête bombée, avec rondelle : à la main ; 3 × M3x10 tête cylindrique : à la main ; 1 × M3x35 coupée de l’étape 6 : 0,8 N·m, frein-filet moyen ; 2 × vis sans tête de la poulie du moteur, une sur le méplat : à la main, frein-filet moyen.*

*Outils : clé Allen 2 à bras court, clé Allen 2,5, clé Allen 1,5, deux colliers 3,6 x 290.*

**Vérifiez :** Tenez la poulie du moteur et tournez la grande : aucune dent ne saute. Rien ne frotte sur un tour complet.

**Tension de la courroie.** Bonne : elle ne pend pas, aucune dent ne saute, et elle n’est pas plus tendue que cela. Elle pend ou saute : desserrez le moteur, écartez-le, resserrez. Elle siffle, ou la poulie tourne dur : trop tendue, revenez un peu en arrière. Aucune valeur n’a encore été mesurée.

> [!WARNING]
> Cette courroie porte le frein. Après toute intervention dessus, refaites l’étape 33.

## B. L’axe DEC

### 8. Réducteur DEC sur sa plaque SB-02

<img src="build/08.jpg" width="760" alt="Étape 8 : Réducteur DEC sur sa plaque SB-02">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Réducteur DEC | C06 | 1 |
| **2** | Grande poulie DEC, 70 dents | A12 | 1 |
| **3** | Vis sans tête M3x3, bout pointu | S07 | 3 |
| **4** | Plaque DEC | SB-02 | 1 |
| **5** | Vis à tête bombée M3x30 | S14 | 9 |
| **6** | Rondelle M3 | S02 | 9 |
| **7** | Écrou bas M3 | S10 | 9 |

1. Montez la poulie, comptez et mesurez, comme à l’étape 1.
2. Essuyez le logement de SB-02. Enfoncez le réducteur à la main : le logement le centre, et il ne doit pas basculer. Ses quatre vis du corps comme sur l’image.
3. Neuf M3x30 par l’extérieur, rondelle et écrou dedans. Le trou taraudé, au milieu en haut, reste vide.
4. Ensuite seulement, retirez deux vis du corps : à côté du trou vide, et côté +Y.

*Vis : 3 × vis sans tête M3x3, bout pointu : à la main, toutes autant ; 9 × M3x30 tête bombée : 0,6 N·m, pâte à joint sous la tête.*

*Outils : clé Allen 1,5 à bout sphérique, clé Allen 2, clé plate 5,5, pied à coulisse.*

> [!WARNING]
> Comme à l’étape 2 : seulement ces deux, et seulement une fois les M3x30 serrées.

### 9. Moteur DEC et sa courroie

<img src="build/09.jpg" width="760" alt="Étape 9 : Moteur DEC et sa courroie">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Support du moteur DEC | A08 | 1 |
| **2** | Vis à tête bombée M3x12 | S12 | 3 |
| **3** | Rondelle M3 | S02 | 1 |
| **4** | Vis M3x35, coupée à 32 |  | 1 |
| **5** | Vis à tête bombée M3x16 | S13 | 2 |
| **6** | Courroie GT2 DEC, 166 mm | C03 | 1 |
| **7** | Poulie du moteur DEC, 20 dents | C02 | 1 |
| **8** | Entretoise M3x21 | C11 | 3 |
| **9** | Moteur DEC 17HM15-0904S | C07 | 1 |
| **10** | Câble du moteur DEC, 4 fils, prise volante |  | 1 |

1. Moteur préparé comme à l’étape 6, vis coupée comprise, courroie de 166 mm. Son câble part vers le moteur AD.
2. Courroie sur la grande poulie. Deux M3x16, chacune sur une rondelle S02 (pas dessinée), puis la vis coupée dans la plaque : sans serrer.
3. Alignez les poulies, écartez le moteur, serrez ses trois vis.
4. Ruban polyimide sur la face du moteur, là où vient le capteur.
5. Par l’extérieur, remplissez de pâte à joint le petit creux au-dessus du bout de la vis coupée.

*Vis : 3 × M3x12 tête bombée : à la main ; 2 × M3x16 tête bombée, avec rondelle : à la main ; 1 × M3x35 coupée à 32 mm : 0,8 N·m, frein-filet moyen ; 2 × vis sans tête de la poulie du moteur, une sur le méplat : à la main, frein-filet moyen.*

*Outils : clé Allen 2 à bras court, clé Allen 1,5.*

**Vérifiez :** La courroie reste centrée sur les deux poulies pendant quelques tours. Tension comme à l’étape 7.

### 10. Capteur de départ DEC

<img src="build/10.jpg" width="760" alt="Étape 10 : Capteur de départ DEC">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Support du capteur DEC | HM-04 | 1 |
| **2** | Carte du capteur DEC |  | 1 |
| **3** | Capteur optique DEC |  | 1 |
| **4** | Connecteur JST DEC |  | 1 |
| **5** | Vis M2x5 |  | 2 |
| **6** | Câble du capteur DEC, vers SENSOR |  | 1 |
| **7** | Barrette de serrage DEC | HM-05 | 1 |
| **8** | Vis M2x10 |  | 2 |

1. Collez deux écrous M2 dans chaque barrette HM-05, centrés par une M2x10. Une fois sec, retirez les vis.
2. Carte sur son support, sans forcer. Coupez son câble à 75 mm, posez son connecteur de 3 contacts ([ordre](wiring.fr.md#les-contacts)), marqué CAPTEUR DEC. Branchez le câble, collez-le à plat sur le bras.
3. Support par le côté opposé au moteur, sur l’entretoise voisine du trou rond. Barrette le long du moteur, puis contre l’entretoise. Deux M2x10.

*Vis : 2 × M2x5 : deux doigts ; 4 × écrou M2, collé dans les barrettes HM-05 (deux pour AD, étape 25) : Loctite 401, une toute petite goutte à l’extérieur de l’écrou, au cure-dent, jamais dans le filet ; 2 × M2x10, dans les écrous collés : sans serrer jusqu’à l’étape 25.*

*Outils : clé Allen 1,5, pince, pince à sertir JST.*

**Vérifiez :** La prise du fil est bien au fond : après, contre le moteur, elle n’entre plus.

## C. L’électronique, sur l’établi

### 11. Carte d'alimentation dans son berceau

<img src="build/11.jpg" width="760" alt="Étape 11 : Carte d'alimentation dans son berceau">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Berceau de la carte d’alimentation | SB-17 | 1 |
| **2** | Écrou carré M3 |  | 2 |
| **3** | Carte d'alimentation |  | 1 |
| **4** | Vis à tête bombée M3x4 |  | 2 |
| **5** | Fils de la carte d'alimentation |  | 1 |
| **6** | Connecteur INPUT, MR30 |  | 1 |
| **7** | Connecteur SADDLE, XT30U |  | 1 |
| **8** | Fils 12 V, de la carte d'alimentation à la carte ERB |  | 1 |
| **9** | Fils du bouton-poussoir (4 fils) |  | 1 |

1. Soudez la carte et [essayez-la](boards/power/README.md#solder) (en anglais) avant ses fils. Puis dix fils : `IN`, `SADDLE`, `MOUNT` et les quatre de `BUTTON`. Limez les queues au dos à 1,7 mm au plus : dessous, il ne reste que 0,3 mm. Vernissez le dos.
2. Deux écrous carrés par dessous. Glissez le bord avant sous les trois lèvres, puis deux M3x4.
3. Repérez les connecteurs : MR30 mâle INPUT, XT30 femelle SADDLE, le petit MOUNT (2 contacts). Sertissez les quatre contacts de BUTTON mais laissez leur boîtier de côté : il ne passe pas entre les moteurs. Deux colliers sur les six fils fins.

*Vis : 2 × M3x4 tête bombée : 0,1 N·m, deux doigts, à sec.*

*Outils : fer à souder, clé Allen 2, multimètre.*

**Vérifiez :** Le [premier essai sous tension](boards/power/README.md#first-power) de la carte (en anglais), 13 V limités à 0,5 A. Alimentation inversée : aucun courant.

> [!WARNING]
> F1 et F2 restent dehors jusqu’à l’étape 28, sauf F2 pour l’essai de l’étape 15.

### 12. Plaque arrière : évent, antenne et bouton

<img src="build/12.jpg" width="760" alt="Étape 12 : Plaque arrière : évent, antenne et bouton">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Plaque arrière | SB-04 | 1 |
| **2** | Évent M12 x 1,5 |  | 1 |
| **3** | Joint torique 6 x 1 |  | 1 |
| **4** | Rondelle 6,4 x 12 |  | 1 |
| **5** | Antenne Wi-Fi | C19 | 1 |
| **6** | Câble d'antenne SMA vers U.FL | C16 | 1 |
| **7** | Cordon de C16, déjà dessus |  | 1 |
| **8** | Bouton poussoir E-Switch PVA6L |  | 1 |
| **9** | Fils du bouton-poussoir (4 fils) |  | 1 |

L’évent laisse passer l’air, pas l’eau. Sans lui, l’air chaud pousserait à travers les joints.

1. Vissez l’évent à la main, avec son joint.
2. Prise d’antenne par l’intérieur. Dehors : joint torique dans son cône, rondelle plate, écrou. Puis l’antenne, vers le haut.
3. Bouton par l’extérieur, écrou dedans. Ses quatre fils sont déjà soudés et finissent dans le connecteur BUTTON.

*Vis : 1 × écrou du bouton : 0,8 N·m au plus.*

*Outils : clé plate 8, clé pour le bouton.*

**Vérifiez :** Bouton enfoncé : ses deux cosses de contact sonnent.

### 13. Plaque arrière : carte ERB, modules et Wi-Fi

<img src="build/13.jpg" width="760" alt="Étape 13 : Plaque arrière : carte ERB, modules et Wi-Fi">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Support du module Wi-Fi | SB-25 | 1 |
| **2** | Module Wi-Fi LilyGO T-01 C3 |  | 1 |
| **3** | Patte du module Wi-Fi | SB-29 | 1 |
| **4** | Vis à tête bombée M3x8 |  | 2 |
| **5** | Module élévateur MT3608 |  | 1 |
| **6** | Module MOSFET D4184 |  | 1 |
| **7** | Carte mémoire FRAM |  | 1 |
| **8** | Carte ERB V2.0 |  | 1 |
| **9** | Vis à tête bombée M3x6 | S17 | 3 |
| **10** | Barrette ERB sur J8 |  | 1 |
| **11** | Barrettes ERB sur les broches GPIO |  | 1 |
| **12** | Fils entre l'ERB et ses modules : 12 V, 24 V, commande du frein, FRAM, Wi-Fi |  | 5 |
| **13** | Demi-câbles avec leurs connecteurs : 12 V, USB et base, moteur AD, moteur DEC, frein |  | 5 |

1. Sur la table, [préparez les modules](boards/erb/README.md#prepare-the-modules) (en anglais) : 24,0 V sur le MT3608, chaque programme chargé, cavalier JP2 retiré. Soudez les fils 12 V sous la prise verte de l’ERB. Faites les [contrôles sans courant](boards/erb/README.md#tests-without-power).
2. Module Wi-Fi dans son support, broches sous les deux coins. Une vis en haut, celle du bas à travers la patte SB-29. Branchez l’antenne.
3. Nettoyez le métal à l’alcool. Adhésif mousse sous les trois petits modules : MT3608 en bas, D4184 au-dessus, FRAM en haut, sa rangée de trous vers l’ERB.
4. ERB sur ses trois plots, prise USB en bas : trois M3x6.
5. Enfoncez les deux blocs de barrettes, puis les connecteurs : AD dans `GEAR`, DEC dans `SELECTOR`, la commande du frein dans `SERVO`. Les fils du frein vont dans `OUT` du D4184. Une embase de collier adhésive dans la plaque, près du coin à côté de `ENDSTOP`, pour les fils 12 V et USB.

*Vis : 2 × M3x8 tête bombée : à la main, sans forcer, à sec ; 3 × M3x6 tête bombée, ERB : à la main, à sec.*

*Outils : clé Allen 2, petit tournevis plat.*

**Vérifiez :** Rien de métallique ne touche le dos de l’ERB : 5 mm d’air derrière elle. Les deux contacts 5 V (le dernier de `J8` et le `+` de `SERVO`) n’ont pas de fil.

> [!WARNING]
> Jamais de capteur de départ dans `SERVO` : les 5 V le détruiraient.

### 14. Plaque du dessus : poignée et fenêtre

<img src="build/14.jpg" width="760" alt="Étape 14 : Plaque du dessus : poignée et fenêtre">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Plaque du dessus | SB-03 | 1 |
| **2** | Poignée, entraxe 96 |  | 1 |
| **3** | Rondelle étanche M4 |  | 2 |
| **4** | Vis M4x12 |  | 2 |
| **5** | Film isolant |  | 1 |
| **6** | Joint torique 38 x 2 |  | 1 |
| **7** | Fenêtre du GPS | SB-09 | 1 |
| **8** | Rondelle M3 |  | 4 |
| **9** | Vis M3x8 |  | 4 |

1. Poignée : deux M4x12 par l’intérieur, une rondelle d’étanchéité sous chaque tête.
2. Joint torique dans sa gorge, fenêtre par-dessus : quatre M3x8 avec rondelle, en croix, jusqu’au contact. Elle ferme seulement l’ouverture : cette monture n’a pas de GPS.
3. Collez le film isolant sous la plaque, au-dessus de la place de la carte d’alimentation.

*Vis : 2 × M4x12 tête basse : 1,5 N·m, à sec ; 4 × M3x8 avec rondelle, fenêtre : 0,25 N·m, à sec.*

*Outils : clé Allen 2, Torx T20.*

### 15. Réunir les deux plaques, premier essai de l’électronique

<img src="build/15.jpg" width="760" alt="Étape 15 : Réunir les deux plaques, premier essai de l’électronique">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **+** | Plaque du dessus garnie (assemblage déjà fait) | | 1 |
| **1** | Vis M4x10 |  | 3 |

1. Film de pâte à joint non durcissante. Trois M4x10, aux doigts.
2. Posez la carte d’alimentation à côté, sur quelque chose qui ne conduit pas. Branchez le connecteur MOUNT. Réunissez les contacts « contact » et « masse » des fils du bouton par une pince crocodile : c’est comme un bouton enfoncé. Les deux autres ne touchent rien. F2 en place. Frein, moteurs et capteurs restent débranchés.
3. 13 V limités à 0,5 A sur INPUT : la lumière verte de l’ERB clignote après 8 secondes (40 la toute première fois).
4. Alimentation coupée, ordinateur sur la prise USB-C de l’ERB, alimentation rétablie : `:GVP#` donne `On-Step#`, et ni `:GXU1#` ni `:GXU2#` ne montre `GF`.

*Vis : 3 × M4x10 tête basse : aux doigts pour l’instant, pâte à joint.*

*Outils : clé Allen 2, Torx T20, alimentation de labo, multimètre.*

**Vérifiez :** Au multimètre : 24 V à la sortie du MT3608, 3,2 à 3,4 V entre la rangée de broches du bord et celle du milieu. Téléphone : le réseau de la monture apparaît. Débranchez ensuite l’alimentation et retirez F2.

> [!WARNING]
> Ne branchez ni ne débranchez jamais un moteur sous tension.

## D. Le corps

### 16. Monter la plaque DEC sur la plaque AD

<img src="build/16.jpg" width="760" alt="Étape 16 : Monter la plaque DEC sur la plaque AD">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **+** | Module DEC (assemblage déjà fait) | | 1 |
| **1** | Vis M4x10 |  | 4 |

1. Montage à blanc d’abord : aucune bavure, portées propres.
2. Fin film de pâte à joint non durcissante sur le chant avant de SB-01, rien sur les côtés où portent les portes.
3. SB-01 entre dans la feuillure basse de SB-02. Le moteur DEC passe au-dessus du frein.
4. Quatre M4x10, serrées aux doigts.

*Vis : 4 × M4x10 tête basse : aux doigts pour l’instant, pâte à joint.*

*Outils : Torx T20.*

**Vérifiez :** Le frein ne touche pas le moteur DEC. Son fil sort du côté +Y.

### 17. Fermer l’anneau et le mettre d’équerre

<img src="build/17.jpg" width="760" alt="Étape 17 : Fermer l’anneau et le mettre d’équerre">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **+** | Plaque arrière garnie (assemblage déjà fait) | | 1 |
| **1** | Vis M4x10 |  | 6 |

1. Pâte à joint sur les deux derniers joints. Enfilez les deux plaques bien droit, dans l’axe DEC. Six M4x10.
2. Posez le corps sur une table plane. Mesurez les deux diagonales, becs à plat sur les chanfreins : 169,3 mm, égales à 0,1 près.
3. Serrez les 13 vis en croix. Mesurez de nouveau. Essuyez les côtés.
4. Après une nuit, resserrez les 13.

*Vis : 6 × M4x10 tête basse : 1,8 N·m, les 13, pâte à joint.*

*Outils : Torx T20, tournevis dynamométrique, pied à coulisse 200 mm.*

**Vérifiez :** Toutes les prises pendent librement par les deux ouvertures : moteurs AD et DEC côté -Y ; MOUNT, BUTTON, USB, frein et capteur DEC côté +Y.

> [!WARNING]
> Les vis avant du haut doivent être serrées avant l’étape 21 : la platine les cache.

## E. La bride et la platine

### 18. Bride : tube de câbles, couronne et V-ring

<img src="build/18.jpg" width="760" alt="Étape 18 : Bride : tube de câbles, couronne et V-ring">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Bride de sortie | SB-11 | 1 |
| **2** | Tube des câbles | PW-02 | 1 |
| **3** | Vis à tête fraisée M3x6 |  | 6 |
| **4** | Couronne de la bride | SB-30 | 1 |
| **5** | Joint V-ring V-80A AD |  | 1 |

Le V-ring tourne avec la bride. Sa lèvre ne fait qu’effleurer la pièce fixe en face, et arrête la pluie.

1. Vernissez le pied du tube et laissez sécher. Film de pâte à joint dessous.
2. Tube dans le logement : une seule position possible. Six M3x6 fraisées, même jeu tout autour.
3. Taraudez à la main les cinq trous de la couronne SB-30 en M3. Posez-la sur l’épaulement du métal.
4. Enfilez le V-ring sur la portée, lèvre vers le haut, jusqu’à l’épaulement.

*Vis : 6 × M3x6 tête fraisée : 0,3 N·m, à sec.*

*Outils : Torx T10, taraud M3.*

### 19. Boîtier des prises : entrée 12 V, connecteur de la Polar Base

<img src="build/19.jpg" width="760" alt="Étape 19 : Boîtier des prises : entrée 12 V, connecteur de la Polar Base">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Embase XT60 |  | 1 |
| **2** | Porte-fusible MINI |  | 1 |
| **3** | Embase GX12-4 |  | 1 |
| **4** | Fils de la bride |  | 1 |
| **5** | Fils 12 V, du tube AD à la fiche INPUT |  | 1 |
| **6** | Fils de données de la base, du tube AD au connecteur USB |  | 1 |
| **7** | Boîtier des prises | SB-13 | 1 |
| **8** | Rondelle 9 x 0,8 |  | 3 |
| **9** | Vis à tête bombée M3x5 |  | 3 |
| **10** | Vis à tête bombée M3x10 |  | 2 |

1. Soudez tout d’abord. XT60 : côté carré = +. Prise ronde : 1 = +12 V après le fusible de 3 A.
2. Écrou de la prise ronde dans sa fente. XT60 et porte-fusible par le dessus.
3. Fils dans la rainure et le tube, mousse fendue dans le pied. Deux M3x10, puis trois M3x5 avec grandes rondelles.
4. Soudez la MR30 femelle, repérée INPUT.

*Vis : 2 × M3x10 tête bombée : à la main, sans forcer, à sec ; 3 × M3x5 tête bombée, rondelle 9 x 0,8 : à la main, sans forcer, à sec.*

*Outils : fer à souder, clé Allen 2, multimètre.*

**Vérifiez :** Sans le fusible de 3 A : aucun bip entre + et -, ni entre le métal nu et l’un des deux.

> [!WARNING]
> Rien d’imprimé ne doit dépasser sous le pied en métal : contrôlez à la règle. Si cela dépasse, limez SB-13, jamais le métal.

### 20. Bride sur le réducteur AD

<img src="build/20.jpg" width="760" alt="Étape 20 : Bride sur le réducteur AD">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **+** | Bride garnie (assemblage déjà fait) | | 1 |
| **1** | Cache du V-ring | SB-19 | 1 |
| **2** | Vis à tête fraisée M3x6 |  | 4 |
| **3** | Vis à tête cylindrique M3x30 | S06 | 12 |

1. Cache SB-19, trous d’écoulement vers la plaque arrière, quatre M3x6.
2. Lèvre du V-ring graissée, film de pâte à joint sur la face d’appui en métal. Prise et fils par l’arbre.
3. Quatre positions possibles, une seule bonne : ouverture de la XT60 vers la plaque arrière, boîtier SB-13 côté +Y. Des taraudages libres derrière les 12 trous.
4. Douze M3x30, en croix. Repères de peinture.

*Vis : 4 × M3x6 tête fraisée : à la main, sans forcer, à sec ; 12 × M3x30 tête cylindrique, classe 12.9 : 1,8 N·m, frein-filet moyen, pâte à joint sous la tête.*

*Outils : Torx T10, clé Allen 2,5, embout long, tournevis dynamométrique, bande de carton de 0,5 mm.*

**Vérifiez :** Essai au carton : une bande de carton de 0,5 mm passe tout autour, entre le tube et la grande poulie, dans quatre positions. Sinon, ne faites pas tourner le moteur.

> [!WARNING]
> Jamais plus de 30 mm, et ne retirez jamais une vis noyée de la couronne de sortie pour libérer un trou.

### 21. Platine sur le réducteur DEC

<img src="build/21.jpg" width="760" alt="Étape 21 : Platine sur le réducteur DEC">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Cache du V-ring | SB-19 | 1 |
| **2** | Vis à tête fraisée M3x6 |  | 4 |
| **3** | Joint V-ring V-80A DEC |  | 1 |
| **4** | Platine | SB-10 | 1 |
| **5** | Vis M3x25 |  | 12 |

1. Les 13 vis de l’anneau sont-elles resserrées ? La platine en cache trois.
2. Cache SB-19, trous d’écoulement vers le pied, quatre M3x6.
3. V-ring sur la portée de la platine, lèvre vers le corps, graissée. Film de pâte à joint sur la face d’appui en métal.
4. Rainure parallèle à l’axe AD, logement du tiroir côté -Y. Douze M3x25, en croix. Peinture.

*Vis : 4 × M3x6 tête fraisée : à la main, sans forcer, à sec ; 12 × M3x25 tête cylindrique, classe 12.9 : 1,8 N·m, frein-filet moyen, pâte à joint sous la tête.*

*Outils : Torx T10, clé Allen 2,5, tournevis dynamométrique.*

**Vérifiez :** Tournée à la main par la grande poulie, DEC avance sans à-coup.

> [!WARNING]
> Cette liaison porte le télescope : classe 12.9 seulement, et SB-10 en 7075-T6 seulement.

### 22. Tiroir de la platine, avec son tube de câbles

<img src="build/22.jpg" width="760" alt="Étape 22 : Tiroir de la platine, avec son tube de câbles">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Tiroir de la platine | SB-21 | 1 |
| **2** | Carte 12 V |  | 1 |
| **3** | Carte USB-C |  | 1 |
| **4** | Écrou M2 |  | 2 |
| **5** | Vis M2x8 |  | 2 |
| **6** | Fils 12 V de la platine, de la carte au tube DEC |  | 1 |
| **7** | Câble USB, de la carte au tube DEC |  | 1 |
| **8** | Tube des câbles DEC | SB-18 | 1 |
| **9** | Fils 12 V de la platine, du tube DEC à la fiche SADDLE |  | 1 |
| **10** | Câble USB, du tube DEC au connecteur USB |  | 1 |

1. Les deux cartes sont soudées à leurs câbles. Carte 12 V sous la tablette, carte USB dessus : deux M2x8, sans rondelle.
2. Attachez le câble USB seul sous la tablette. Les deux fils 12 V font une boucle souple dessous.
3. Passez le tout dans le tube. XT30 mâle sur les fils 12 V, repérée SADDLE. Laissez 300 mm de câble USB.

*Vis : 2 × M2x8 avec écrou : à la main, à sec.*

*Outils : fer à souder, clé plate 4, clé Allen 1,5, multimètre.*

**Vérifiez :** Aucun bip entre +12 V, D+, D- et la masse, dans aucune combinaison. Le pont de soudure JP1 de la carte USB reste ouvert. Le fil rouge 5 V du câble USB est coupé et isolé aux deux bouts.

### 23. Tiroir et tube dans la platine

<img src="build/23.jpg" width="760" alt="Étape 23 : Tiroir et tube dans la platine">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **+** | Tiroir garni (assemblage déjà fait) | | 1 |
| **1** | Anneau de silicone |  | 1 |
| **2** | Cache de la platine | SB-23 | 1 |
| **3** | Vis à tête fraisée M3x10 |  | 3 |

1. À blanc : câble USB, puis SADDLE par l’arbre, tube et tiroir en place. Essai au carton, comme à l’étape 20.
2. Soulevez un peu. Cordon de silicone neutre de 2 mm sur le réducteur, à 20 mm de l’axe, jamais plus près. Graisse sous le pied du tube.
3. Reposez. Le cache SB-23 et trois M3x10 tiennent le tube.

*Vis : 3 × M3x10 tête fraisée : 0,3 N·m, à sec.*

*Outils : clé Allen 2, bande de carton de 0,5 mm, silicone neutre.*

**Vérifiez :** Essayez d’abord les trois M3x10 à la main : il ne reste que 0,3 mm au fond du taraudage.

> [!WARNING]
> Pas de silicone sur l’arbre : il tourne 100 fois plus vite que l’axe.

### 24. Drapeaux des capteurs de départ

<img src="build/24.jpg" width="760" alt="Étape 24 : Drapeaux des capteurs de départ">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Drapeau AD | HM-01 | 1 |
| **2** | Drapeau DEC | HM-02 | 1 |

1. Ruban d’aluminium sur une face du demi-disque de chaque drapeau, jusqu’aux bords : le nylon seul peut laisser passer l’infrarouge.
2. Tournez chaque grande poulie d’environ 14 tours : l’axe tourne de 50°, et les drapeaux passent à côté des capteurs. AD résiste : son frein glisse.
3. Bon sens : l’ouverture de la XT60 et le haut de la rainure de la platine partent vers la porte -Y.
4. Enfilez chaque drapeau sur les fils et emboîtez-le sur son tube, languette dans l’encoche.

*Outils : bâtonnet de bois.*

**Vérifiez :** Chaque drapeau est bien au fond sur son tube, et ne frotte pas sur la grande poulie.

> [!WARNING]
> Pour déposer la bride plus tard, retirez d’abord le drapeau AD de son tube.

### 25. Capteur de départ AD, puis réglage des deux

<img src="build/25.jpg" width="760" alt="Étape 25 : Capteur de départ AD, puis réglage des deux">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Support du capteur AD | HM-03 | 1 |
| **2** | Carte du capteur AD |  | 1 |
| **3** | Capteur optique AD |  | 1 |
| **4** | Connecteur JST AD |  | 1 |
| **5** | Vis M2x5 |  | 2 |
| **6** | Câble du capteur AD, vers ENDSTOP |  | 1 |
| **7** | Barrette de serrage AD | HM-05 | 1 |
| **8** | Vis M2x10 |  | 2 |

1. Carte sur son support, sans forcer. Câble coupé à 60 mm, avec son connecteur de 3 contacts, marqué CAPTEUR AD. Il reste du côté de la porte +Y.
2. Par la porte +Y, glissez le support à 3 mm à côté de l’entretoise du frein côté platine, puis de côté dessus.
3. Barrette HM-05 en face, deux M2x10.
4. Réglez les deux capteurs aux cales HM-06, serrez. Ramenez les axes en position de départ.

*Vis : 2 × M2x5 : deux doigts ; 4 × M2x10, dans les écrous collés, AD et DEC : deux doigts.*

*Outils : clé Allen 1,5, cales HM-06, pince.*

**Vérifiez :** Bout mince de la cale à plat entre support et poulie, bout épais entre capteur et moyeu du drapeau. Il reste environ 1 mm entre support et barrette. Rien ne frotte sur un tour complet de chaque poulie.

## F. Brancher, essayer, étancher

### 26. Porte -Y : moteurs, puis la carte d’alimentation

<img src="build/26.jpg" width="760" alt="Étape 26 : Porte -Y : moteurs, puis la carte d’alimentation">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **+** | Carte d'alimentation (assemblage déjà fait) | | 1 |
| **1** | Rondelle M3 |  | 2 |
| **2** | Vis M3x10 |  | 2 |

1. Branchez le moteur DEC, puis le moteur AD. Couchez leurs fils sur le moteur AD.
2. Passez d’abord les six fils fins de la carte d’alimentation entre les moteurs, vers la porte +Y : le connecteur MOUNT, puis les quatre contacts nus de BUTTON, tenus ensemble par un bout de ruban.
3. Glissez le berceau, remontez-le, deux M3x10 avec rondelle.
4. SADDLE d’abord, puis INPUT : serrez dessus les deux longs colliers.

*Vis : 2 × M3x10 tête bombée, avec rondelle : 0,25 N·m, à sec.*

*Outils : clé Allen 2 à bras court, pince.*

**Vérifiez :** À la lampe : aucun fil n’en croise un autre entre le berceau et le moteur. Il n’y a que 1,5 mm libre pendant le passage.

### 27. Porte +Y : capteurs, 12 V, bouton, frein, USB et base

<img src="build/27.jpg" width="760" alt="Étape 27 : Porte +Y : capteurs, 12 V, bouton, frein, USB et base">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Fils 12 V, de la carte d'alimentation à la carte ERB |  | 1 |
| **2** | Fils du bouton-poussoir (4 fils) |  | 1 |
| **3** | Câble du frein, 2 fils jaunes, prise volante |  | 1 |
| **4** | Câble USB, du tube DEC au connecteur USB |  | 1 |
| **5** | Fils de l'USB et de la base, du connecteur à la carte ERB (5 fils) |  | 1 |

1. Les deux axes en position de départ. À la pince, enfoncez les capteurs : AD dans `ENDSTOP`, DEC dans `SENSOR`, **jamais dans `SERVO`.** Un collier sur ces deux câbles seulement.
2. Enfoncez les quatre contacts de BUTTON dans leur boîtier, dans [leur ordre](wiring.fr.md#les-contacts), jusqu’au clic. Branchez BUTTON, MOUNT et BRAKE : chacun a un autre nombre de contacts.
3. Posez le câble USB sans tirer, repérez, coupez. Dénudez 20 mm. Sertissez cinq contacts : masse, D+, D- de l’USB, puis les deux fils de données de la base, coupés à la bonne longueur.
4. Enfoncez-les dans le boîtier USB, dans l’ordre ci-dessous, puis branchez le connecteur. Un petit collier à côté, autour du câble USB et des deux fils de données.

*Outils : pince à sertir JST, multimètre, pince, collier 2,5 x 100.*

**Vérifiez :** 1 = noir, 2 = vert (D+), 3 = blanc (D-), 4 = blanc de la base (contact 3 de la prise ronde), 5 = bleu de la base (contact 4). Fil rouge et blindage sont coupés et isolés.

> [!WARNING]
> Contrôlez au multimètre : aucun bip entre le contact 1 de la prise ronde (+12 V) et l’un des cinq contacts.

### 28. Tourner à la main, puis première mise sous tension

<img src="build/28.jpg" width="760" alt="Étape 28 : Tourner à la main, puis première mise sous tension">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Fiche XT60 du câble |  | 1 |
| **2** | Câble d'alimentation 12 V, les 13 premiers cm |  | 1 |
| **3** | Fusible F2, MINI 3 A (monture) |  | 1 |
| **4** | Fusible F1, MINI 10 A (platine) |  | 1 |

1. Alimentation débranchée. Tournez chaque axe par sa **grande poulie** : AD 29 tours de chaque côté de la position de départ, DEC 25, jamais plus. AD résiste : son frein glisse, c’est normal. Aucun fil ne touche courroie ni drapeau. Ramenez ensuite les deux en position de départ.
2. D’abord les [contrôles au multimètre](wiring.fr.md#contrôles-au-multimètre). Puis, sans fusibles, 13 V limités à 0,5 A sur la XT60 : moins de 5 mA. Débranchez avant de poser un fusible.
3. F2 (3 A), bouton : la monture démarre, en 8 secondes. F1 (10 A) : contrôlez + et - aux prises de la platine. Ordinateur sur l’USB de la platine : deux ports série apparaissent.
4. Limite à 3 A. [Page web](../firmware/README.fr.md#la-page-web) : envoyez la date, l’heure et le lieu, touchez **La monture est au départ** (Home (Reset)), lancez le suivi. Avant cela, rien ne bouge.
5. Bougez chaque axe lentement, l’un après l’autre. Bon sens ? [Comment le voir](../firmware/settings.md#home-position-and-direction-of-the-axes) (en anglais). Mauvais sens : **La monture est au départ**, puis **Réglages > Sens des moteurs** sur la page. Faites-le avant le premier **Chercher le départ** (Find Home).
6. Tournez chaque axe d’environ 20° de chaque côté de la position de départ, et [envoyez](../firmware/settings.md#send-a-command) `:hD#` à chaque fois.

*Outils : alimentation de labo, multimètre.*

**Vérifiez :** On entend le frein s’ouvrir avant que AD ne bouge. La réponse à `:hD#` a deux chiffres, AD d’abord : seul change le chiffre de l’axe qui passe par la position de départ.

> [!WARNING]
> De 11 à 15 V seulement, + du côté carré. Le câble d’alimentation a son propre fusible de 15 A près de la batterie : jamais sans lui.

### 29. Bouchons de silicone, une nuit de repos, puis le couvercle

<img src="build/29.jpg" width="760" alt="Étape 29 : Bouchons de silicone, une nuit de repos, puis le couvercle">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Bouchon de silicone DEC |  | 1 |
| **2** | Bouchon de silicone AD |  | 1 |
| **3** | Couvercle du tiroir | SB-22 | 1 |
| **4** | Vis M3x25 |  | 2 |

1. Alimentation débranchée, les deux axes en position de départ, fils au repos. Retirez de nouveau le cache SB-23.
2. DEC : mousse fendue autour des câbles, puis silicone neutre, en retrait du bord du tube. AD : silicone par dessous, par le trou du boîtier SB-13.
3. Une nuit, portes ouvertes.
4. Le lendemain : remettez le cache, puis le couvercle et deux M3x25.

*Vis : 3 × M3x10 tête fraisée, cache SB-23 : 0,3 N·m, à sec ; 2 × M3x25 tête cylindrique, couvercle SB-22 : 0,3 N·m, à sec.*

*Outils : silicone neutre, cordon de mousse, clé Allen 2, clé Allen 2,5.*

**Vérifiez :** Aucun silicone n’a coulé sur un arbre : chaque grande poulie tourne aussi librement qu’avant.

## G. Fermer et contrôler

### 30. Les deux portes

<img src="build/30.jpg" width="760" alt="Étape 30 : Les deux portes">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Joint torique 135 x 2 |  | 1 |
| **2** | Porte, côté -Y | SB-05 | 1 |
| **3** | Vis à tête fraisée M3x8 |  | 16 |
| **4** | Joint torique 135 x 2 |  | 1 |
| **5** | Porte, côté +Y | SB-05 | 1 |
| **6** | Vis à tête fraisée M3x8 |  | 16 |

Un joint torique qui dépasse dans un coin se fait pincer sous la porte : enfoncez-le de nouveau.

1. Regardez dedans à la lampe : ni outil, ni bout de collier coupé, ni fil près d’une courroie.
2. Graissez les joints toriques et enfoncez-les dans leur gorge : commencez par les quatre coins.
3. Portes sur métal propre et sec. Seize M3x8 chacune, en croix, en deux passes.
4. Resserrez les 32 vis le lendemain, avant tout télescope.

*Vis : 32 × M3x8 tête fraisée, A2-70 : 0,8 N·m, une trace de graisse.*

*Outils : Torx T10, tournevis dynamométrique, graisse silicone.*

> [!WARNING]
> Jamais de télescope avec une porte ôtée ou desserrée : les portes portent la charge.

### 31. Le pied : plaque Vixen, ou Polar Base

<img src="build/31.jpg" width="760" alt="Étape 31 : Le pied : plaque Vixen, ou Polar Base">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Queue d'aronde Vixen, 80 mm | C18 | 1 |
| **2** | Rondelle 9 x 1 |  | 4 |
| **3** | Vis à tête bombée M5x12 | S25 | 4 |
| **4** | Fusible MINI 3 A |  | 1 |
| **5** | Fiche GX12-4 |  | 1 |

1. Tête avec une mâchoire Vixen : plaque Vixen, quatre M5x12, chacune sur sa petite rondelle 9 x 1. Avant le frein-filet, passez une vis avec sa rondelle dans la plaque : elle doit dépasser de 5,5 à 6,4 mm.
2. Polar Base : pas de plaque Vixen. D’abord le fusible de 3 A, puis vissez la prise ronde, alimentation coupée. Suivez ensuite le guide de la base.
3. Descendez le câble d’alimentation le long du pied. Un collier par les deux trous de la couronne SB-30 reprend l’effort.

*Vis : 4 × M5x12 tête bombée, rondelle 9 x 1 : 4 N·m, frein-filet moyen.*

*Outils : clé Allen 3, clé dynamométrique, collier 3,6.*

**Vérifiez :** Tenez la plaque et tirez sur la monture : aucun jeu.

**Tête Vixen :** au-dessus de 10 kg de télescope, sa mâchoire peut être le point faible ; personne ne l’a calculée. Serrez-la fermement, et tirez sur la monture à la main avant de monter le télescope. Trépied large et lourd.

> [!WARNING]
> Sans ces rondelles, les vis butent au fond du taraudage et ne serrent rien. Sans la base : bouchon sur la prise ronde, fusible de 3 A dehors.

### 32. Mâchoires et molettes

<img src="build/32.jpg" width="760" alt="Étape 32 : Mâchoires et molettes">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Ressort Ø8 x 25 | C22 | 2 |
| **2** | Mâchoire de la platine | A10 | 2 |
| **3** | Molette de serrage M6 | C20 | 2 |
| **4** | Plaque d'arrêt | SD-02 | 2 |
| **5** | Vis à tête fraisée M5x16 |  | 4 |

1. Rondelle en laiton S22 (pas dessinée) sur la vis de la molette, puis la mâchoire, puis le ressort. Mors vers la rainure.
2. Vissez les molettes à la main, jamais à l’outil.
3. Barre Losmandy seulement : les deux plaques d’arrêt, quatre M5x16.

*Vis : 4 × M5x16 tête fraisée : 3 N·m, frein-filet moyen.*

*Outils : clé Allen 3.*

**Vérifiez :** Tournez l’axe DEC à la main, un demi-tour dans un sens, puis dans l’autre. Les molettes ne touchent rien : elles passent à environ 3 mm du boîtier.

### 33. Essai du frein, avant le premier télescope

<img src="pictures/brake-test.svg" width="760" alt="Essai du frein, vu de dessus : une barre dans la platine, un peson à 0,30 m">

1. Monture bien tenue, sans courant, sans télescope ni contrepoids. Queue d’aronde rigide dans la platine. Tournez DEC : barre d’équerre avec l’axe AD.
2. Peson sur la barre, à 0,30 m du milieu de la platine. Restez à l’écart.
3. Tirez lentement, d’équerre avec la face de la platine, jusqu’à 87 N (8,9 kg), dans les deux sens.
4. AD ne doit pas glisser.

*Outils : peson 10 kg, queue d’aronde rigide.*

**Vérifiez :** Tient 67 N (6,8 kg) : 10,7 kg au plus à 48° de latitude, 9,8 kg à 43°, télescope, caméra et accessoires compris, **leur centre de gravité à 20 cm au plus de la platine.** Tient 87 N : jusqu’à 13 kg à 48°, seulement si leur centre de gravité est à 15 cm ou moins de la platine. Glisse avant 67 N : pas de télescope, contrôlez le moyeu, les vis sans tête et la courroie. Distance et autres latitudes : page [Utiliser](use.fr.md#lessai-du-frein).

> [!WARNING]
> DEC n’a pas de frein : équilibrez le télescope, et tenez-le quand vous allumez et éteignez.

### 34. En option : le contrepoids

<img src="build/34.jpg" width="760" alt="Étape 34 : En option : le contrepoids">

| | Pièce | Réf. | Qté |
|---|---|---|---|
| **1** | Support du contrepoids | SB-28 | 1 |
| **2** | Vis à tête cylindrique M6x16 |  | 4 |
| **3** | Barre de contrepoids Ø20 |  | 1 |
| **4** | Bague d'arrêt Ø20 |  | 2 |
| **5** | Contrepoids, 5 kg au plus |  | 1 |

1. Seulement si votre télescope en demande un. Monture fixée à un établi : support SB-28, quatre M6x16.
2. Barre : épaulement en appui sur le support, tout autour. 15 N·m à la clé à sangle, puis trait de peinture en travers.
3. Sur le trépied : bague intérieure, poids, molette du côté de la poignée, bague extérieure. Tenez le poids jusqu’au serrage des deux bagues.

*Vis : 4 × M6x16 tête cylindrique : 4 N·m, frein-filet moyen ; 1 × barre de contrepoids, filetage M12 : 15 N·m, 18 au plus, propre, un peu de graisse ; 2 × vis sans tête M6 des bagues : environ 4 N·m, à sec.*

*Outils : clé Allen 5, clé Allen 3, clé à sangle, peson 10 kg.*

**Vérifiez :** 15 N·m : le peson lit 7,5 kg, accroché à la clé à 20 cm du milieu de la barre. La page Utiliser dit où placer le poids.

> [!WARNING]
> 5 kg au plus, son milieu à 180 mm au plus du support, bague extérieure toujours en place. Ne serrez jamais la barre sur un trépied, ne soulevez jamais la monture par elle.


## Votre monture est fermée

1. Faites l'[essai du frein](use.fr.md#lessai-du-frein) : l'étape 33 montre la barre et le peson. **Pas de télescope avant.**
2. Puis l'[essai d'une heure](use.fr.md#lessai-dune-heure) de l'électronique.
3. Vous avez la [Polar Base](../polar-base/build.fr.md) ? La monture se pose dessus à ses étapes 18 et 19.
4. [Votre première nuit](use.fr.md#chaque-nuit).

**Montrez-nous votre monture** sur [Discord](https://discord.gg/SYYkTSaXZt) : une photo, une masse, un couple qui n'allait pas. Le prochain constructeur vous dira merci.
