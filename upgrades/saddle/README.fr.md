[Accueil](../../README.fr.md) · [Toutes les améliorations](../README.fr.md) · **Kit Platine** · [Acheter](buy.fr.md) · [Construire](build.fr.md) · [Utiliser](use.fr.md) · *[In English](README.md)*

# Kit Platine : le 12 V et l'USB-C à côté du télescope

La platine est la pièce qui tient votre télescope sur la monture. Celle-ci prend la place de la platine de votre HEMY v2.0. Caméra, résistance chauffante et ordinateur se branchent juste à côté du télescope, avec des câbles courts.

> [!NOTE]
> <!-- same: state -->
> **Conçu, dessiné et vérifié en 3D. Personne n'en a encore construit :** attendez le premier prototype avant de commander des pièces. Une idée, une remarque ? [Écrivez-nous](https://github.com/polvinc/HEMY/issues).

<img src="pictures/saddle.png" width="520" alt="La nouvelle platine en 3D : à gauche les deux mâchoires et leurs molettes, une plaque d'arrêt à chaque bout de l'assise, au milieu les vis du réducteur, à droite le tiroir avec ses prises et son échelle gravée, derrière le tube passe-câble">

*En vert, sur le tiroir : deux prises jack 12 V, la prise USB-C et la XT60. Derrière : le tube qui protège les câbles dans l'axe.*

## Ce qu'il apporte

- **Trois sorties 12 V :** une XT60, connecteur solide à deux broches, et deux prises jack 5,5 × 2,1 mm, chacune avec son fusible.
- **Une prise USB-C** dans un tiroir. Elle accepte les câbles qui se verrouillent par deux vis.
- **Des câbles protégés :** ils passent dans un tube fixé à la platine. Sur la platine v2.0, d'après le calcul, ils frottent contre une poulie.
- **Queues d'aronde Vixen et Losmandy,** comme avant. La queue d'aronde est le rail sous le télescope.
- **Deux butées** qui retiennent une queue d'aronde Losmandy si les molettes se desserrent, avec une vis sous chaque bout de la queue d'aronde.
- **Un équilibrage facile :** une échelle gravée sur le tiroir montre où était le tube la dernière fois.
- **Quatre taraudages M5** pour vos accessoires.

Vous gardez vos deux mâchoires, leurs ressorts et leurs molettes.

## Ce qu'il lui faut

| | |
|---|---|
| Votre monture | une HEMY v2.0. Aucun autre kit |
| Au mieux avec | le [kit Alimentation](../power/README.fr.md), le même jour : jusqu'à trois fois plus de courant, et les fils s'attachent une seule fois |
| Ouvre la voie | au [kit Home](../homing/README.fr.md), qui a besoin de cette platine |
| Travail | difficile : vous soudez des fils 12 V et USB. Du travail d'établi, puis environ une demi-journée sur la monture, à deux (estimation) |
| Prix | environ 220 EUR, première estimation, port et taxes compris |

## Les chiffres

| Calculé | Platine v2.0 | Nouvelle platine |
|---|---|---|
| Sorties 12 V | une prise jack | une XT60 et deux prises jack |
| Courant, toutes sorties ensemble | environ 2,4 A | **5 A,** puis 7,5 A après l'[essai d'une heure](build.fr.md#4-avant-le-télescope). Sans le kit Alimentation : environ 2,4 A |
| Courant d'une prise jack | environ 2,4 A | 4 A |
| Vis sur le réducteur, la boîte d'engrenages de l'axe | 9 | 12 |
| Distance entre les mâchoires | 60 mm | 72 mm |
| Longueur, hauteur de l'assise | 100 mm, 16 mm | 120 mm, 18 mm |
| Queue d'aronde Vixen | à partir de 41 mm de large à la base | pareil |
| Queue d'aronde Losmandy | à partir de 71,5 mm de large | pareil |
| Marge de résistance autour des mâchoires, molettes à 2 N·m | – | 2,9 ou plus, 1,8 dans le pire cas (objectif : 2) |

## Les limites

- **Avec le kit Alimentation ou le kit Platine : 11 à 15 V seulement.** Les prises de la platine donnent la tension de votre alimentation : 19 V iraient droit dans votre caméra.
- **Charge : le kit n'y change rien.** 10,7 kg au plus à 48° de latitude, 9,8 kg à 43°, télescope, caméra et accessoires compris, tant que votre propre monture n'a pas réussi l'[essai du frein](../../hemy-v2.0/assembly.fr.md#etape-18).
- **Serrez les molettes à la main seulement,** jamais avec un outil.
- **Mesurez d'abord votre queue d'aronde.** Si une Vixen fait moins de 15 mm d'épaisseur, gardez les colliers du tube à plus de 60 mm du centre de la platine.
- **USB : un seul ordinateur à la fois,** sur la platine ou sur la carte principale. En option, la [carte de liaison](link-board.fr.md) simplifie l'usage des deux prises.

**Ensuite :** [acheter les pièces](buy.fr.md), [construire](build.fr.md), [utiliser](use.fr.md). Pour modifier le kit : les [cartes](boards/README.md) et [FreeCAD](../../freecad/README.md), en anglais.
