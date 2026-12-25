# Kit Home – la monture retrouve seule sa position home

*[In English](../../../../upgrades/homing/README.md) · [Tous les kits](../README.fr.md)*

Deux petits capteurs optiques, un par axe. Quand vous cliquez sur **Find Home**, la monture va seule en position home et s'y arrête, même après une coupure de courant.

<img src="../../../../upgrades/homing/pictures/homing.png" width="900" alt="Vue 3D du kit homing. À gauche l'axe AD, à droite l'axe DEC. Sur chaque axe : le bout orange du tube passe-câble avec son encoche, le drapeau noir, la carte capteur verte, le support blanc et sa contre-mâchoire sur une entretoise en laiton">

*À gauche : AD. À droite : DEC. 1 : tube passe-câble du kit Alimentation ou Platine. 2 : demi-disque, le « drapeau ». 3 : carte capteur. 4 : support. 5 : contre-mâchoire.*

> [!IMPORTANT]
> **Conçu et calculé, jamais construit ni essayé.** Les jeux sont lus dans le modèle 3D et la précision est une estimation. Le firmware a été essayé dans un simulateur sur ordinateur, pas sur une monture. Faites tous les contrôles ci-dessous sans télescope.

> [!WARNING]
> **Pendant le homing, les deux axes tournent en même temps et le firmware ignore les limites.** Avant chaque homing, regardez le trajet du tube, et gardez un doigt sur **Stop!**.

## Ce que ce kit fait, et ce qu'il ne fait pas

| | v2.0 | Avec le kit Home |
|---|---|---|
| Position home | vous la réglez à l'œil, puis **Home (Reset)** | la monture la trouve |
| Après une coupure de courant en pleine séance | la monture se fie à sa mémoire | un homing, environ 1 minute, et vous êtes sûr |
| Usage à distance | quelqu'un doit régler la monture | possible, avec une caméra qui montre la monture |
| Torsion des câbles | vous devez vous souvenir du sens où vous avez tourné | le homing repart dans le bon sens, si l'axe est à moins de 160° environ de home |
| Répétabilité | votre œil | **environ 0,1°** (estimation) |

- **Il ne rend pas les gotos plus précis.** La monture compte déjà les pas de ses moteurs, ce qui est bien plus fin. Le homing amène la cible près du centre de la caméra ; l'astrométrie (plate solving) fait le reste.
- **Il n'améliore pas l'autoguidage.** Les capteurs ne sont lus que pendant le homing.
- **Il ne compte pas les tours.** Si quelqu'un a tourné un axe à la main de plus d'un demi-tour, le homing s'arrête au bon endroit, mais avec les câbles tordus d'un tour complet. Dans le doute, regardez les fils.

Les 0,1° valent d'un homing au suivant, à la même température. Entre une nuit d'été et une nuit d'hiver, comptez environ 0,1° de plus.

<a name="principe"></a>

## Comment ça marche

Un demi-disque est posé au bout de chaque tube passe-câble. Il ne tourne pas avec les moteurs. Le capteur tourne autour de lui avec la monture. D'un côté de home, le disque coupe la lumière ; de l'autre, non. La monture sait donc toujours dans quel sens tourner. Elle passe ensuite trois fois sur le bord du disque, de plus en plus lentement.

Avant de bouger, le firmware compare les capteurs avec sa mémoire :

- **Ils sont d'accord :** la monture va en position home. Si un axe ne trouve pas home 20° après l'endroit prévu, il s'arrête et le signale.
- **Ils ne sont pas d'accord :** rien ne bouge. Un capteur est en panne, ou quelqu'un a tourné un axe à la main.
- **La mémoire dit que la monture est à moins de 10° de home**, par exemple après un parking à home : il n'y a rien à comparer. Avec un capteur en panne, un axe peut alors tourner de 20 à 30° avant de renoncer, et s'arrêter jusqu'à 40° de home.
- **Vous venez de cliquer sur Home (Reset) :** la monture oublie sa mémoire et ne se fie qu'aux capteurs. Elle peut alors tourner jusqu'à 160° pour trouver home.

Après un homing raté, ou refusé parce que les capteurs et la mémoire ne sont pas d'accord, la monture n'est plus sûre de sa position. Elle refuse alors les homings, les gotos et les parkings, jusqu'à ce que vous cliquiez sur **Home (Reset)**.

## Avant de commencer

- **Les kits [Alimentation](../power/README.fr.md) et [Platine](../saddle/README.fr.md) sont obligatoires.** Les drapeaux se posent sur leurs tubes passe-câble. Regardez le bout intérieur de chaque tube : **une encoche sur AD, deux sur DEC**. Un tube sans encoche vient d'un ancien fichier. La bride, la platine et les tubes doivent venir de la même version des fichiers.
- Vous devrez souder six fils fins sur des pastilles espacées de 1,27 mm. Si vous ne l'avez jamais fait, demandez à quelqu'un qui en a l'habitude.
- Les moteurs et les courroies doivent déjà être en place et tendus. Pour changer plus tard un moteur ou une courroie, retirez d'abord les supports.
- Si vous avez collé la plaque amortissante n° 1 du [kit Silence](../quiet/README.fr.md) dans la plaque latérale B, coupez-la à **40 mm de haut** et ne gardez que le bas (de 20 à 40 mm) : le support AD passe à 0,5 mm de cette plaque latérale.
- Avec le [kit Contrepoids](../counterweight/README.fr.md), retirez le télescope, puis la masse, la barre et la plaque, avant d'ouvrir la monture. Faites les premiers homings sans eux.
- Mesurez les entretoises hexagonales en laiton du frein et du moteur DEC, sur plats. Les pinces sont dessinées pour **5 mm**. Avec une autre taille, n'allez pas plus loin.

## Commander les pièces

### Pièces imprimées

| Pièce | Quantité | Matière | Fichier |
|---|---|---|---|
| Drapeau AD, celui qui a le **plus petit trou** | 1 | **PA12 MJF, noir ou gris** | [STEP](../../../../upgrades/homing/step/HM-01%20RA%20flag.step) |
| Drapeau DEC | 1 | **PA12 MJF, noir ou gris** | [STEP](../../../../upgrades/homing/step/HM-02%20DEC%20flag.step) |
| Support de capteur AD | 1 | PA12 (SLS ou MJF) | [STEP](../../../../upgrades/homing/step/HM-03%20RA%20sensor%20bracket.step) |
| Support de capteur DEC | 1 | PA12 (SLS ou MJF) | [STEP](../../../../upgrades/homing/step/HM-04%20DEC%20sensor%20bracket.step) |
| Contre-mâchoire | 2 | PA12 (SLS ou MJF) | [STEP](../../../../upgrades/homing/step/HM-05%20Clamp%20bar.step) |
| Jauge, 0,6 mm à un bout et 1,6 mm à l'autre | 2 | au choix | [STEP](../../../../upgrades/homing/step/HM-06%20Gauge.step) |

> [!CAUTION]
> **Les drapeaux doivent arrêter la lumière infrarouge.** Un plastique blanc, ou seulement teint en noir, peut la laisser passer. La poudre MJF contient du carbone : elle devrait l'arrêter. Avec tout autre plastique, collez du ruban aluminium sur une face du demi-disque, jusqu'aux bords.

Le [kit complet](../../../../upgrades/homing/step/Homing%20kit,%20complete.step) est aussi disponible, avec chaque pièce à sa place, ainsi que le [script](../../../../upgrades/homing/cad/homing_kit.py) qui dessine les pièces.

### Cartes

Deux cartes identiques, réunies en **un petit panneau que vous cassez en deux**. Un panneau suffit pour une monture. JLCPCB les fabrique et soude tous les composants : voir [kits/homing/boards](../../../../upgrades/homing/boards/README.md) (en anglais). La plus petite commande est de 5 panneaux, dont 2 avec leurs composants.

### Autres pièces

| Pièce | Quantité | Usage |
|---|---|---|
| Vis à tête cylindrique M2x10 | 4 | Pinces |
| Écrou M2 | 4 | Pinces |
| Vis à tête cylindrique M2x5 | 4 | Cartes. Elles taillent leur filet dans le plastique |
| Câble avec une fiche JST SH 4 broches au pas de 1,0 mm, 300 mm ou plus (« Qwiic » ou « STEMMA QT ») | 2 | Des capteurs à la carte mère |
| Gaine thermorétractable de 1 mm | – | Câbles |
| Colliers plastiques neufs : 2,5 × 150 mm, 2,5 × 100 mm, 3,6 × 300 mm | 2, 4 et 2, plus 2 de rechange de chaque | À la place de ceux que vous coupez pour ouvrir la monture |
| Ruban polyimide (« Kapton »), 10 mm de large | environ 10 cm | Câble AD, sous le moteur DEC ; câble DEC, sur le bras de son support |
| Colle : cyanoacrylate épaisse, ou époxy | quelques gouttes | Écrous, puis drapeaux |

Outils : clé Allen de 1,5 mm en L, brucelles, un bâtonnet de bois plat, un fer à souder fin avec de l'étain de 0,5 mm et du flux, une loupe, un multimètre, une alimentation 12 V dont la limite de courant se règle, une bande de carton de 0,5 mm, du ruban adhésif, une lampe, un petit miroir, et ceux des [règles pour tous les kits](../README.fr.md#regles).

Budget approximatif : 60 à 90 €, surtout pour l'impression, l'assemblage des cartes et le port. Aucun devis n'a été demandé.

## 1. Mettre la monture dans la bonne position, puis l'ouvrir

1. Avec les moteurs, amenez la monture en position home : platine en haut, sa rainure parallèle à l'axe AD. Retirez le télescope et le contrepoids.
2. Placez-vous **derrière la monture**, du côté de son pied. Avec les boutons de direction, tournez **les deux axes de 45 à 55° vers la droite** : la platine penche à droite, puis l'avant de la platine pointe à droite. Dans cette position, le côté ouvert de chaque drapeau sera en face de son capteur. À moins de 45°, la jauge de l'étape 11 toucherait le drapeau. Tout près de home, le connecteur de la carte AD le toucherait aussi.
3. Débranchez l'alimentation et les câbles USB. Suivez les [règles pour tous les kits](../README.fr.md#regles), mais **laissez les axes où ils sont** : ne les ramenez pas en position home.
4. Couchez la monture sur le côté platine, ouverture vers le haut, et retirez la plaque inférieure A06.
5. Ouvrez la plaque supérieure A05 comme à l'étape 15 du [guide du kit Alimentation](../power/README.fr.md#préparer-les-fils-dans-la-monture), jusqu'au moment où elle est posée à côté de la monture. La plaque latérale A se retire d'abord, et la plaque s'ouvre **comme une porte, de 6 cm au plus**, tenue par une deuxième personne. Prenez une photo avant de débrancher quoi que ce soit, et repérez le fil + de `IN1`.
6. Repérez les fiches des deux moteurs, puis débranchez-les de la carte mère. Emportez la plaque supérieure avec sa carte. Entourez l'adaptateur USB de ruban isolant.
7. Sortez le berceau de la carte à fusibles : étapes 3 à 5 de [Sortir le berceau](../power/README.fr.md#sortir-le-berceau), dans le guide du kit Alimentation. Ce guide demande la position home, mais l'angle de l'étape 2 ne gêne pas ici.
8. Remettez la plaque latérale A avec ses 3 vis M4x6, puis retirez la plaque latérale B A04, celle du côté du frein. Le bâti garde ainsi toujours une de ces deux plaques.

<a name="cablage"></a>

## 2. Souder les câbles sur la carte mère

Les pastilles `H1` sont entre les deux bornes des moteurs : deux rangées de quatre trous. **La broche 1 est la seule pastille carrée.** Ce sont les entrées codeur de la carte : avec ce kit, vous ne pourrez pas brancher de codeur.

<img src="pictures/wiring.fr.svg" width="820" alt="En haut : pastilles H1 de la carte mère. Câble AD : noir sur la broche 1, jaune sur la 3, rouge sur la 7. Câble DEC : noir sur la broche 2, jaune sur la 4, rouge sur la 8. En bas : carte capteur avec les contacts 1 à 4 de son connecteur J1, le contact 1 près du bout de la carte">

> **Avec la [carte de liaison](../saddle/link-board.fr.md) (prototype), ne soudez pas ces deux câbles :** les capteurs s'y branchent, et quatre fils seulement vont à `H1`. Suivez [sa page](../saddle/link-board.fr.md#fils-vers-h1) : étapes 5, 9 et 10. L'étape 10 branche la carte pour le chapitre 3.

Coupez la fiche à un bout de chaque câble. Gardez **250 mm pour AD et 200 mm pour DEC**. Soudez ensuite :

| Fil, couleur habituelle | Signal | AD : broche H1 | DEC : broche H1 |
|---|---|---|---|
| 1, noir | masse | **1** | **2** |
| 2, rouge | 5 V | **7** | **8** |
| 3, bleu | inutilisé : coupez-le court et isolez-le | – | – |
| 4, jaune | signal du capteur | **3** | **4** |

> [!CAUTION]
> - **Fiez-vous aux contacts, pas aux couleurs :** certains câbles ont d'autres couleurs.
> - Ces deux câbles portent du **5 V**. N'y branchez jamais un module « Qwiic » en 3,3 V.
> - Il n'y a presque pas de vernis entre les pastilles : les ponts de soudure se forment facilement. Mettez peu d'étain et regardez à la loupe.

Marquez les câbles `AD` et `DEC`. Branchez chacun sur une carte capteur et contrôlez au multimètre, alimentation débranchée. Touchez les queues de soudure de `J1`, sur la carte capteur :

| Queue de J1 | Doit biper avec, câble AD | Doit biper avec, câble DEC |
|---|---|---|
| 1 | broche 1 de H1 | broche 2 de H1 |
| 2 | broche 7 de H1 | broche 8 de H1 |
| 3 | rien | rien |
| 4 | broche 3 de H1 | broche 4 de H1 |

Ensuite, sur H1, ces paires ne doivent **pas** biper : 1-7, 1-3, 3-4, 3-5, 2-4, 4-6, 5-7, 6-8. Les broches 1 et 2 bipent ensemble : ce sont deux masses. Les broches 7 et 8 aussi : ce sont deux 5 V.

## 3. Essayer les cartes sur la table

Faites-le avec la carte mère **hors de la monture**, sur une surface qui ne conduit pas l'électricité. Seuls les capteurs sont branchés : ni moteur, ni frein, ni `IN1`.

1. Débranchez les deux cartes capteurs. Alimentez la carte mère par sa prise ronde en 12 V, **limités à 1 A**. Avec le kit Alimentation, c'est la seule fois où vous utilisez cette prise.
2. Sur la fiche de chaque câble de capteur, mesurez 5 V entre le contact 2 (+) et le contact 1 (−). Si le signe est faux, arrêtez et corrigez les fils.
3. Éteignez. Branchez les cartes capteurs. Allumez.
4. La petite LED rouge de chaque carte doit être **éteinte** quand la fente du capteur est vide. Restez loin du soleil et des lampes halogènes : leur lumière infrarouge peut tromper le capteur.
   Si une LED reste allumée alors que la fente est vide et propre, ne montez pas cette carte : voir [le tableau des pannes](#pannes).
5. Mettez le bord du **drapeau imprimé** dans la fente : la LED doit s'allumer. N'essayez pas avec un doigt ou du papier. Si la LED reste éteinte, le drapeau laisse passer l'infrarouge : ajoutez du ruban aluminium.
6. Mesurez entre la broche 3 (AD) ou 4 (DEC) et la masse : moins de 0,3 V LED éteinte, 4,5 à 5,2 V LED allumée.
7. Éteignez et débranchez tout.

<a name="montage"></a>

## 4. Monter les pièces

<img src="../../../../upgrades/homing/pictures/fit.png" width="900" alt="Deux vues avec des flèches numérotées. À gauche, AD : 1, le support glisse vers l'axe ; 2, il se décale sur son entretoise en laiton ; 3, la contre-mâchoire le ferme de l'autre côté. À droite, DEC : 1, le support descend ; 2, il se décale sur son entretoise ; 3, la contre-mâchoire descend du côté du moteur">

*À gauche : AD, vu du côté de la plaque inférieure ; l'ouverture de la plaque latérale B est à droite. À droite : DEC. Les flèches donnent l'ordre. Les deux vis longues de chaque pince se mettent en dernier.*

### Sur la table

1. Vissez chaque carte sur son support avec deux vis M2x5, capteur du côté de l'axe, LED rouge en bas. Serrez très doucement : le plastique s'arrache facilement. **Ne branchez pas encore le câble AD :** voir l'étape 7. Branchez et attachez le câble **DEC** dès maintenant :
    - une goutte de colle sur le côté de la fiche la retient ;
    - pliez ses quatre fils à plat, juste à la sortie de la fiche, et menez-les devant la carte vers le capteur, pas par-dessus le bord de la carte : le moteur ne sera qu'à 2 mm de la fiche ;
    - couchez-les sur la face plate du bras, celle qui sera en face du moteur DEC : les fils sortent de la fiche de ce côté. Ils sont côte à côte, jamais croisés, sur la moitié du bras la plus éloignée de la contre-mâchoire ;
    - tenez-les là avec **un tour de ruban polyimide de 10 mm de large** autour du bras, juste avant la pince. Le ruban ne couvre ni la pince ni ses vis. De la fiche au ruban : **25 à 30 mm** de câble, sans boucle vers la poulie. S'il y a du mou, décollez le ruban et mettez-en un neuf ;
    - faites un repère sur le câble à **42 mm** (40 à 45) après ce ruban : le collier de l'étape 21 ira là.
2. Mettez deux écrous M2 dans chaque contre-mâchoire. Vissez une M2x10 à travers la pièce dans chaque écrou pour le centrer, puis mettez une petite goutte de colle sur le côté de l'écrou, pas dans le filet. Retirez les vis quand la colle est sèche. Si un écrou n'entre pas, grattez un peu son logement.
3. Essayez chaque drapeau sur le **second tube imprimé** de son kit, celui qui a les encoches. Le tube d'essai du kit Platine n'en a pas. La languette du moyeu entre dans l'encoche, et trois petites nervures serrent le tube. Il doit entrer en poussant légèrement. Languette trop large : limez-la. Nervures trop serrées : grattez-les au couteau. Trop libre : la colle tiendra le drapeau plus tard. Passez légèrement un papier de verre fin sur les bords ronds, pour qu'ils n'usent pas un fil. Laissez vif le bord droit du demi-disque : c'est lui que le capteur lit.

### AD, par l'ouverture de la plaque latérale B

4. **Faites une dernière fois l'essai au carton sur les deux tubes,** comme à l'étape 12 du [guide du kit Alimentation](../power/README.fr.md#monter-la-bride) et à l'étape 16 du [guide du kit Platine](../saddle/README.fr.md#essai-au-carton) : les drapeaux cacheront cet espace. Sortez ensuite les fils `ENTRÉE` par l'ouverture de la plaque latérale B, et écartez les fils `PLATINE` du tube AD.
5. Enfilez le **drapeau AD** sur les fils. Amenez-le au-dessus du tube, demi-disque vers la plaque inférieure. Il n'y a là que quelques millimètres : gardez-le à plat. Tournez-le jusqu'à ce que la languette soit au-dessus de l'encoche, puis poussez le moyeu vers le bas avec le bâtonnet, d'un côté puis de l'autre.
6. Le drapeau est bien placé quand le **bout mince** de la jauge glisse tout juste entre le drapeau et la poulie, sur tout le tour.
7. Mettez d'abord le **câble AD** en place. Tenez la plaque supérieure à environ 5 cm de sa place. Passez la fiche libre par ce côté, entre le moteur AD et la grande poulie DEC : elle ne passe pas là où les deux moteurs se font face. Menez-la sous le moteur DEC, puis dehors par l'ouverture de la plaque latérale B. Branchez-la sur la carte AD, avec une goutte de colle sur le côté de la fiche. Posez la plaque supérieure à côté de la monture, à moins de 5 cm d'elle, sur une surface qui ne conduit pas. Ne tirez pas sur le câble.
8. Tenez le support à plat, capteur en avant. Glissez-le tout droit vers l'axe, **3 mm à côté** de l'entretoise en laiton, du côté de la platine. Deux entretoises du frein sont près de la plaque latérale B : prenez celle qui est **libre, du côté de la platine**. L'autre, près de la plaque inférieure, tient le berceau de la carte à fusibles. À la fin, décalez le support jusqu'à ce que son creux prenne l'entretoise.
9. Glissez la contre-mâchoire par la même ouverture, de l'autre côté de l'entretoise, écrous à l'opposé du support.
10. Engagez les deux vis M2x10, par le côté de la platine. Le grand bras de la clé sort par l'ouverture. Ne serrez pas encore.
11. Réglez le support avec **deux jauges en même temps** : le **bout mince** de l'une est à plat entre le support et la poulie, le **bout épais** de l'autre est debout entre les pointes du capteur et le moyeu du drapeau. Elles entrent par l'ouverture de la plaque inférieure. Les deux doivent glisser sans jeu. Laissez-les en place pendant le serrage.
12. Serrez les deux vis à tour de rôle, avec deux doigts sur la clé, jusqu'à ce que le support ne bouge plus. **Un espace d'environ 1 mm doit rester entre les deux moitiés.** S'il se ferme, l'entretoise n'est pas tenue. Retirez les deux jauges.

### DEC, par le dessus

13. Sortez les fils du tube DEC et l'adaptateur USB par le dessus.
14. Enfilez le **drapeau DEC** sur les fils et l'adaptateur USB, puis sur son tube. Deux positions sont possibles. La bonne : demi-disque du côté **du moteur AD**, à l'opposé du moteur DEC. Contrôlez avec le bout mince de la jauge.
15. La bonne entretoise est une de celles du moteur DEC, près de la plaque supérieure, **au milieu de la monture** : celle qui est à côté de la vis autour de laquelle le moteur pivote. Descendez le support environ 12 mm à côté de sa place, du côté du moteur AD. Quand la carte est à la hauteur du bord du drapeau, descendez-le en le décalant en même temps, jusqu'à ce que son creux prenne l'entretoise. Le câble collé sur le bras est alors en face du moteur DEC.
16. Descendez la contre-mâchoire de l'autre côté de l'entretoise, sans y prendre le câble. Refaites ensuite les étapes 10 à 12. Ici, les vis entrent par le côté du moteur AD. La jauge à plat vient du dessus, la jauge debout par l'ouverture de la plaque latérale B.

> [!NOTE]
> **N'utilisez pas une autre entretoise du moteur DEC.** Les autres bougent de 3 mm au plus quand vous tendez la courroie, et le capteur toucherait le drapeau. Si vous changez la tension de la courroie DEC, refaites les étapes 11 et 12.

### Les deux axes

17. Contrôlez les drapeaux à la main, puis collez-les. **Il faut 100 tours de la grande poulie pour un tour de l'axe.** AD résiste : son frein est fermé.
    - **AD seulement :** éloignez-le d'abord encore de home, d'environ 12 tours. La courroie de l'axe DEC passe alors au-dessus du drapeau, à 0,8 mm seulement (calculé). Regardez avec la lampe par l'ouverture de la plaque latérale B. Si la courroie touche, enfoncez mieux le drapeau et refaites les étapes 6, 11 et 12 ;
    - ramenez chaque axe en position home et un peu au-delà : environ 32 tours pour AD, 20 pour DEC. **La fente du capteur doit être vide avant home, et contenir le demi-disque après home.** Si c'est l'inverse sur DEC, le drapeau est sur la mauvaise encoche : tournez-le d'un demi-tour. Le demi-disque ne doit pas toucher le capteur, et son bord doit entrer d'environ 2 mm dans la fente ;
    - mettez une goutte de colle entre le moyeu de chaque drapeau et son tube. Pas de colle sur le disque, dans la fente ni sur les fils : ils doivent rester libres dans le tube. Laissez sécher ;
    - ramenez les deux axes en position home à l'œil, avant d'attacher les fils.
18. Mettez le **câble du capteur AD** à sa place **avant de remettre le berceau**. Depuis sa fiche, il va vers la platine jusqu'à la hauteur du capteur, puis il monte, passe à plat contre le dessous du moteur DEC, et monte dans l'espace entre les deux moteurs. Tenez-le sous le moteur avec un morceau de ruban polyimide, sans boucle. Faites un repère sur le câble à **68 mm** (65 à 70) après le bord de ce ruban, là où il commence à monter : le collier de l'étape 21 ira là. Le bout intérieur de l'écran des fils viendra à environ 3 mm à côté de lui, et les fils `PLATINE` doivent passer **sous** lui, car ils bougent quand DEC tourne. L'espace entre les moteurs ne fait que 2 mm : posez les fils côte à côte. Ne laissez jamais le câble entre le moteur DEC et la plaque latérale B, où il n'y a que 1,3 mm.
19. Remettez le berceau :
    - remettez la plaque latérale B avec ses 3 vis M4x6. Elle ne doit pas toucher le support AD : le calcul ne donne que 0,3 mm à cet endroit. Retirez ensuite de nouveau la plaque latérale A ;
    - rebranchez les deux moteurs sur la carte mère, qui reste à côté de la monture ;
    - passez deux colliers longs neufs et posez le câble USB, comme aux étapes 19 et 20 du [guide du kit Platine](../saddle/README.fr.md#poser-le-câble-usb-sous-ses-deux-colliers). Une fois le berceau en place, vous ne pouvez plus le faire ;
    - enfilez deux colliers neufs B et C dans l'écran des fils, puis faites les étapes 17 à 38 du [guide du kit Alimentation](../power/README.fr.md#attacher-les-fils-et-pousser-le-berceau). Son étape 23 est déjà faite ;
    - **le drapeau AD tourne maintenant 4 mm au-dessus de la poulie.** Gardez environ 2 mm libres entre chaque drapeau et tous les fils, au-dessus comme à côté. Un fil sous gaine peut frôler un drapeau noir, mais pas appuyer dessus. Aucun fil ne doit passer devant un capteur ;
    - **le carton de l'étape 37 ne passe plus.** À la place, vérifiez du doigt qu'aucun fil n'est tendu entre chaque tube et son collier. Un tube ne touche la poulie que si quelque chose le tire avec environ 20 N, le poids de 2 kg (estimation). Regardez ensuite avec la lampe et le miroir, partout où vous le pouvez. Du côté sans demi-disque, le bord du moyeu doit être juste au-dessus du bord du trou de la poulie : 18,8 mm contre 19 mm. S'il est décalé d'environ 1 mm, un fil tire : coupez le collier et refaites-le sans tirer.
20. Faites monter le câble du capteur DEC, du ruban de son bras jusqu'à l'entretoise de l'adaptateur USB, sans boucle, loin des courroies et des poulies.
21. Refermez le haut : étapes 39 à 46 du [guide du kit Alimentation](../power/README.fr.md#refermer-le-haut), dans leur ordre, l'adaptateur USB en dernier. Pour ce kit :
    - à l'étape 40, attachez les deux câbles des capteurs avec les câbles des moteurs, **leurs deux repères sous le collier**. Plus longs, ils s'approchent de la poulie DEC : à 75 mm, le câble AD peut la toucher (calculé). La plaque supérieure est alors ouverte comme une porte : aucun câble ne doit être tendu. Si le câble AD se tend, ouvrez-la de 5 cm seulement. Ne les attachez pas au câble USB, qui doit rester libre pour former sa boucle ;
    - s'il reste du mou entre un ruban et ce collier, coupez le collier, faites glisser le mou vers la carte mère et fermez un collier neuf sur les repères. Ne tirez pas sur les rubans ;
    - à l'étape 45, pliez à plat ce qui reste des câbles des capteurs avec les autres fils en trop, au-dessus du moteur AD, sous le Teensy, loin de la courroie DEC. Le collier des câbles des moteurs repliés les tient aussi. Le support DEC ne doit toucher ni la plaque ni la carte ;
    - à l'étape 46, vous réglez la boucle USB avec le guide du kit Platine. Son essai au carton n'est plus possible non plus : regardez le moyeu du drapeau DEC, comme à l'étape 19.

## 5. Firmware

L'USB n'alimente pas la carte : il faut l'alimentation 12 V pour flasher. **Faites d'abord les contrôles « Avant toute mise sous tension » du [guide du kit Alimentation](../power/README.fr.md#controles) :** vous avez débranché les deux paires et `IN1`. **Avant d'allumer, lisez l'avertissement du [chapitre 6](#drapeaux) :** la monture est ouverte, la carte à fusibles est sous tension et nue, et l'alimentation doit être limitée à **1 A**.

1. Dans [`Config.h`](../../../../mount/firmware/OnStepX/Config.h), mettez `HEMY_KIT_HOMING` à `ON`, puis flashez comme dans le [guide du firmware](../../../../mount/firmware/README.md) (en anglais). Utilisez le firmware de ce dépôt : OnStepX 10.25i d'origine peut afficher « At Home » sans avoir trouvé home.
2. Envoyez `:h?#`. La réponse doit être `1,0,0#`. Si elle commence par `0`, l'option n'est pas active. Si les deux derniers nombres ne sont pas 0, envoyez `:hC1,0#`, puis `:hC2,0#`.
3. Sur la page web, laissez **Automatically home at startup** sur **Off**, ou envoyez `:hA0#`. Sur `On`, les deux axes partent seuls dès que le GPS donne l'heure, et personne ne surveille le tube.

> [!CAUTION]
> **Ne mettez jamais `ON` sans les deux capteurs.** Après **Home (Reset)**, un axe dont le capteur manque peut tourner de 160° avant de renoncer.

<a name="drapeaux"></a>

## 6. Contrôler les drapeaux

Sans télescope ni contrepoids, plaque inférieure toujours retirée. Les deux plaques latérales sont remises.

> [!WARNING]
> La monture est maintenant sous tension et ouverte. La carte à fusibles du kit Alimentation est sous tension et **nue** : sa feuille isolante est sur la plaque inférieure, qui est retirée. N'en approchez ni outils, ni manches, ni doigts. Gardez-les aussi loin des poulies, qui tournent vite.
>
> Allumez avec l'alimentation limitée à **1 A**. Si rien ne chauffe, montez la limite à **5 A** avant de lancer le suivi : les deux moteurs ensemble peuvent demander plus de 1 A, et la carte pourrait redémarrer en plein homing.

1. Alimentation débranchée, mettez la monture debout, fixez-la par sa plaque Vixen et **tenez le berceau avec du ruban adhésif**, comme dans les [contrôles du guide du kit Alimentation](../power/README.fr.md#controles), « Sous tension, plaque inférieure encore ouverte ». Sans la plaque inférieure, rien d'autre ne retient le berceau.
2. Mettez la monture en position home à l'œil, avec les poulies. Allumez et attendez la date et l'heure. Cliquez sur **Home (Reset)**, puis lancez le suivi : c'est lui qui alimente les moteurs. **Vous devez entendre le frein AD se libérer :** vous avez débranché ses fils. Sinon, ne déplacez pas l'axe AD : débranchez l'alimentation et contrôlez les deux fils sur P3.
3. Envoyez `:hD#`. Cette commande donne l'état des deux capteurs, AD d'abord : `1` = drapeau dans le capteur, LED allumée ; `0` = pas de drapeau. Vous n'avez donc pas besoin de voir les LED.
4. Tournez chaque axe d'environ 20° avec les boutons, puis envoyez encore `:hD#` :

<img src="pictures/flags.fr.svg" width="820" alt="La monture vue de derrière. AD penché à droite : LED éteinte, 0. AD penché à gauche : LED allumée, 1. Avant de la platine tourné à droite : LED éteinte, 0. Avant de la platine tourné à gauche : LED allumée, 1">

| Vu de derrière la monture | AD, premier chiffre | DEC, second chiffre |
|---|---|---|
| Axe tourné vers la **droite** | `0` | `0` |
| Axe tourné vers la **gauche** | `1` | `1` |

Ce tableau est le même dans les deux hémisphères. Si un chiffre est l'inverse, ou s'il ne change jamais, arrêtez et lisez [le tableau des pannes](#pannes).

5. Avec l'avant-dernière vitesse des boutons, tournez AD jusqu'à environ 90° de chaque côté de home, puis DEC. Écoutez, et regardez avec la lampe par l'ouverture de la plaque inférieure. Rien ne doit frotter : la courroie de l'axe DEC ne passe qu'à 0,8 mm au-dessus du drapeau AD (calculé). Si quelque chose frotte, arrêtez et débranchez l'alimentation. Il faut alors retirer le drapeau de son tube et le remettre bien droit, comme aux étapes 5 et 6 du [chapitre 4](#montage).
6. Ramenez les deux axes en position home.

## 7. Premier homing

Sans télescope ni contrepoids, limite de l'alimentation à 5 A, une main sur l'interrupteur.

1. Cliquez sur **Home (Reset)** avec la monture réglée à l'œil, puis lancez le suivi. Prenez la plus grande vitesse des boutons : chaque appui s'arrête au bout de 30 s, appuyez de nouveau si besoin. Si un second appui ramène DEC vers home, c'est normal : une fois le pôle passé, les boutons DEC agissent en sens inverse. Prenez l'autre bouton DEC pour aller plus loin.
2. Tournez chaque axe d'environ 20°.
3. Sur la page web, ouvrez **Mount**. Dans le pavé *Homing and Parking*, cliquez une fois sur **Find Home**, ou envoyez `:hC#`. **Le mouvement part tout de suite, sans question.** Un second clic l'arrête. **Chaque axe doit revenir vers home.** Si l'un d'eux s'en éloigne, cliquez sur **Stop!** dans le pavé *Goto*.
4. Chaque axe passe sur le bord, revient lentement, puis très lentement, et s'arrête. La page affiche **At Home**. Il faut environ 25 s depuis 20° et 1 minute depuis 90°, un peu plus avec le kit Silence.
5. Recommencez en partant de l'autre côté, puis avec AD et DEC de côtés opposés. La monture doit toujours s'arrêter au même endroit.
6. Tournez les deux axes d'environ 90° et recommencez. Surveillez les fils pendant tout le mouvement : rien ne doit frotter.
7. **Vérifiez que la monture refuse une mémoire fausse.** Avec les boutons, tournez AD d'environ 20° vers la droite, puis débranchez l'alimentation. Tournez AD à la main jusqu'à environ 20° du côté gauche : 11 tours de sa grande poulie. Rebranchez l'alimentation, attendez la date et l'heure, lancez le suivi et cliquez sur **Find Home**. **Rien ne doit bouger**, et la page affiche **Limit sense**. Cliquez ensuite sur **Home (Reset)**, lancez le suivi et cliquez sur **Find Home** : cette fois, la monture trouve home.
8. Monture en position home, débranchez l'alimentation. Couchez la monture sur le côté platine, ouverture vers le haut, et retirez le ruban adhésif du berceau. Faites les étapes 52 et 53 du [guide du kit Alimentation](../power/README.fr.md#fusibles-plaque-vixen-et-plaque-inférieure), puis fermez la plaque inférieure avec ses quatre vis. Ne chargez jamais la monture sans sa plaque inférieure et ses deux plaques latérales.

## Corriger le reste (facultatif)

Le bord du drapeau peut être à quelques degrés de la vraie position home. Si vous faites toujours une astrométrie, vous pouvez vous en passer. Sinon, le firmware peut ajouter un décalage à chaque axe, en secondes d'arc (3600 = 1°). Vous le réglez une seule fois.

1. Alignez la monture sur le pôle. Faites un homing, puis lancez le suivi.
2. Allez sur une étoile **à l'ouest**, pas trop loin du méridien ni de l'équateur céleste. Ne synchronisez pas.
3. Faites une astrométrie et comparez la vraie position avec celle que la monture affiche :
   - décalage AD = 15 × (AD de la monture − vraie AD, en **secondes de temps**). Dans l'hémisphère sud, changez son signe ;
   - décalage DEC = vraie déclinaison − déclinaison de la monture, en secondes d'arc.
   - Prenez les **coordonnées du jour** (JNow) des deux côtés. Mélanger J2000 et JNow donne une fausse erreur de 0,35°.
4. Envoyez `:hC1,n#` pour AD et `:hC2,n#` pour DEC, avec ces nombres à la place de `n`. `:h?#` les relit. La monture les garde une fois éteinte. La page web accepte 7200 au plus, les commandes davantage.
5. Refaites un homing et mesurez de nouveau. Si l'erreur a doublé au lieu de disparaître, changez le signe de ce décalage. Si vous corrigez une seconde fois, **ajoutez** la nouvelle erreur à l'ancien décalage.

## Chaque nuit

1. Équilibrez le télescope, libérez les câbles, dégagez le passage. **Tenez le tube et allumez :** DEC n'a pas de frein, et le frein AD s'ouvre pendant environ 1,5 s. Tenez-le jusqu'au départ du suivi, ou jusqu'à **Un-Park** : les moteurs sont coupés jusque-là.
2. Attendez la date et l'heure. Si la page affiche **Parked**, cliquez sur **Un-Park**.
3. Lancez le suivi, puis cliquez sur **Find Home** et surveillez. Attendez **At Home**.
4. Relancez le suivi : le homing l'arrête. Allez sur une cible, faites une astrométrie et synchronisez. Le homing efface la dernière synchronisation.
5. À la fin, **Park**, puis éteignez.

- Avant un homing avec un télescope, le tube doit être au-dessus de l'horizon et AD à moins de 60° environ de home. Sinon, rapprochez-vous avec les boutons de direction.
- Après une coupure de courant, faites un homing avant tout goto. La monture accepte un goto depuis la position de sa mémoire, même si quelqu'un l'a bougée.
- Le homing n'est pas nécessaire après un retournement au méridien. Si vous utilisez la correction de l'erreur périodique (PEC), faites-en un au début de chaque séance.
- Avec ce kit, **Un-Park** ne marche que sur une monture parquée. Pour alimenter les moteurs, lancez le suivi. Gardez la position de parking à home.

### Avec N.I.N.A.

N.I.N.A. ne fait rien si la monture se croit déjà en position home. Mettez ces instructions au début de la séquence, dans cet ordre : *Unpark Scope*, *Set Tracking* sidereal, *Wait* 5 secondes, *Find Home*, *Set Tracking* sidereal, *Slew and Center*. Si le homing échoue, la monture refuse le goto qui suit.

### Avec KStars

Ekos n'a pas de bouton pour cela. Dans le panneau de contrôle INDI, onglet **Main Control**, choisissez **Home > Go**, et attendez que l'état affiche `At Home`. Faites ensuite une astrométrie avant la première cible. La suite est dans le [guide KStars](../../kstars/README.fr.md).

### À distance

Il faut une caméra qui montre toute la monture, et un tube bien équilibré en DEC. Regardez avant et pendant chaque homing. **At Home** s'affiche aussi après un allumage et après **Home (Reset)**, car la monture croit sa mémoire. Lancez donc d'abord le suivi, et vérifiez que **At Home** disparaît. Cliquez ensuite sur **Find Home** : le **At Home** qui revient après le mouvement veut dire que les deux capteurs ont été trouvés. Contrôlez ensuite avec une astrométrie.

Ne cliquez pas sur **Home (Reset)** à distance : ce clic coupe les moteurs, et personne ne tient le tube.

<a name="echec"></a>

## Si le homing s'arrête avant la fin

**At Home** ne s'affiche pas, et la page web affiche **Limit sense**. La monture reprend la position qu'elle croyait avoir avant. Cette position est fausse si quelqu'un a tourné un axe à la main. C'est pourquoi **Find Home, les gotos et Park sont refusés jusqu'à Home (Reset)**. Seuls les boutons de direction font encore bouger la monture. Éteindre la monture, ou lancer un alignement, lève aussi ce refus, mais la position n'est pas meilleure : faites les trois étapes ci-dessous jusqu'au bout avant tout goto.

**Si vous avez arrêté le homing vous-même**, avec **Stop!** ou un second clic, la page n'affiche pas d'erreur et rien n'est refusé. Si vous veniez de cliquer sur **Home (Reset)**, la position est fausse tant qu'un homing n'est pas allé au bout : ne lancez ni goto ni Park, ramenez les axes près de home, puis recommencez à partir de **Home (Reset)**.

Après un homing raté ou refusé :

1. **Ne recliquez pas.** Avec les boutons de direction, ramenez les deux axes près de home.
2. Envoyez `:hD#` et tournez chaque axe d'un côté puis de l'autre de home. Un chiffre qui ne change jamais désigne le capteur en panne. Réparez-le.
3. Mettez la monture près de home à l'œil. **Tenez le tube :** **Home (Reset)** coupe les moteurs, et DEC n'a pas de frein. Cliquez sur **Home (Reset)**, lancez le suivi, ne lâchez le tube qu'une fois le suivi lancé, puis cliquez sur **Find Home**.

La page web ne donne pas la raison d'un refus. Pour la connaître, envoyez `:hC#` dans le moniteur série, puis `:GE#` juste après, sans autre commande entre les deux. Surveillez la monture : ce `:hC#` peut lancer un homing. Après un clic sur la page web, `:GE#` répond seulement `00`.

| Réponse à `:GE#` | Signification | Que faire |
|---|---|---|
| `17` | date ou heure inconnue | attendez le GPS, ou réglez-les |
| `18` | la monture est parquée | **Un-Park** |
| `20` | la monture se croit à plus de 135° de home | rapprochez-vous avec les boutons de direction |
| `21` | un capteur et la mémoire ne sont pas d'accord, ou le dernier homing a échoué. Les gotos donnent aussi cette réponse | les trois étapes ci-dessus |
| `22` | la monture bougeait déjà. Ce clic arrête un homing, **mais pas un goto, un Park ni un mouvement aux boutons** | pour ceux-là, cliquez sur **Stop!**. Attendez, puis cliquez une seule fois |

Un refus laisse le suivi comme il était. Après une recherche ratée ou arrêtée, le suivi est coupé : regardez la page.

**Quelqu'un a tourné un axe à la main, ou la mémoire est perdue :** regardez d'abord les fils, et détordez-les si besoin. **Tenez le tube jusqu'au départ du suivi**, car le premier clic coupe les moteurs : **Home (Reset)**, puis le suivi, puis **Find Home**, un doigt sur **Stop!**. La monture cherche alors sur 160°.

<a name="pannes"></a>

## Si quelque chose ne va pas

| Ce que vous voyez | Cause probable |
|---|---|
| LED toujours éteinte, même avec le drapeau dans la fente | soleil ou lampe halogène sur le capteur, drapeau qui laisse passer l'infrarouge, ou pas de 5 V |
| LED toujours allumée, même avec la fente vide | poussière ou fil dans la fente, ou capteur soudé à l'envers (un demi-tour). Regardez à la loupe : le côté du capteur dont le contact du milieu est plus large doit être sur le bord de la carte où sont les queues de soudure de `J1` |
| LED correcte, mais le chiffre de `:hD#` ne change jamais | fil de signal coupé, ou câbles AD et DEC inversés sur H1 |
| Le chiffre de `:hD#` est l'inverse du tableau, sur DEC | drapeau sur la mauvaise encoche. Coupez la colle au couteau, retirez le drapeau et tournez-le d'un demi-tour |
| Le chiffre de `:hD#` est l'inverse du tableau, sur AD | position home fausse d'un demi-tour, ou bride montée à l'envers. En position home, son côté gravé `BAS` doit être à l'opposé de la platine |
| `:hD#` répond un seul `0`, sans virgule | l'option n'est pas sur `ON`, ou un autre firmware a été flashé |
| Un axe dépasse home de plus de 5° dans le cas normal | arrêtez : drapeau qui glisse ou support desserré |
| La position change de plus de 0,2° d'un homing à l'autre | drapeau ou support desserré, ou câbles qui poussent sur un tube |

## Liste de contrôle finale

- [ ] Les deux jauges sorties de la monture
- [ ] Un espace reste entre les deux moitiés de chaque pince
- [ ] Drapeaux collés, après l'essai à la main de l'étape 17
- [ ] `:hD#` donne `0,0` à droite et `1,1` à gauche
- [ ] Les deux axes sur toute leur course, deux fois : rien ne frotte, aucun fil sur un drapeau
- [ ] Dix homings de suite depuis des endroits différents, sans télescope : toujours la même position
- [ ] La monture a refusé le homing avec une mémoire fausse : étape 7 de [Premier homing](#7-premier-homing)
- [ ] Premier homing avec le télescope : doigt sur **Stop!**
- [ ] Après la première nuit, puis une fois par an : [contrôle des câbles](../README.fr.md#controle-cables), avec les rubans des deux câbles des capteurs
