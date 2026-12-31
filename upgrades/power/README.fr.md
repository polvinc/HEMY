[Accueil](../../README.fr.md) · [Toutes les améliorations](../README.fr.md) · **Kit Alimentation** · [Acheter](buy.fr.md) · [Construire](build.fr.md) · [Utiliser](use.fr.md) · *[In English](README.md)*

# Kit Alimentation : une seule prise 12 V, au pied de la monture

La bride relie AD (RA en anglais, le nom gravé et imprimé), l'axe qui suit le ciel, à la plaque de votre trépied. La nouvelle porte la prise 12 V. Un seul câble alimente la monture et votre matériel.

> [!NOTE]
> <!-- same: state -->
> **Conçu, dessiné et vérifié en 3D. Personne n'en a encore construit :** attendez le premier prototype avant de commander des pièces. Une idée, une remarque ? [Écrivez-nous](https://github.com/polvinc/HEMY/issues).

<img src="pictures/base-flange.png" width="560" alt="La nouvelle bride vue de quatre côtés : la prise jaune sous son couvercle, le bras pour le câble, le boîtier blanc du fusible avec son capot bleu, le tube passe-câble au centre">

*En rouge, la bride. En jaune, la prise. En blanc et bleu, le boîtier du fusible d'entrée. Au centre, le tube passe-câble.*

## Ce qu'il apporte

- **Une seule prise, une XT60 :** un connecteur solide à deux broches, qui n'entre que dans un sens. Elle est sur la partie qui ne tourne pas : aucun câble ne s'enroule autour du trépied.
- **Un bras pour le câble :** un collier y retient le câble, et la prise ne force pas.
- **Un fusible juste derrière la prise,** qui se change de l'extérieur. Deux autres à l'intérieur : un pour la platine, un pour la monture.
- **Une protection** contre une alimentation inversée et contre les pointes de tension.
- **Jusqu'à trois fois plus de courant à la platine,** la pièce qui tient le télescope, avec le [kit Platine](../saddle/README.fr.md).
- **Des fils dans un tube fixe,** au milieu d'un arbre qui tourne 100 fois plus vite que l'axe.
- **Aucun trou à percer, rien à souder sur la carte principale.** Vous gardez l'ancienne bride, et vous pouvez revenir en arrière avec un nouveau câble 12 V.

<img src="pictures/fuse-board.png" width="480" alt="Intérieur de la monture ouverte : la carte à fusibles, verte, dans son berceau blanc, avec ses deux fusibles, derrière le moteur DEC">

*La carte à fusibles dans son berceau imprimé, derrière le moteur de DEC, l'axe qui choisit la cible.*

## Ce qu'il lui faut

| | |
|---|---|
| Votre monture | une HEMY v2.0. Aucun autre kit |
| À monter de préférence avec | le [kit Platine](../saddle/README.fr.md), le même jour : les fils s'attachent une seule fois |
| Ouvre la voie | au [kit Home](../homing/README.fr.md), qui a besoin des deux |
| Avec le [kit Silence](../quiet/README.fr.md) | changez d'abord le moteur AD. Plaques amortissantes plus petites |
| Travail | difficile : vous soudez des fils 12 V. L'établi, puis 3 heures ou plus sur la monture, à deux (estimation) |
| Prix | environ 160 EUR, première estimation, port et taxes compris. La bride seule : 49,82 EUR hors taxes, prix lu chez JLCCNC le 28 décembre 2026 |

## Les chiffres

| Calculé | v2.0 | Avec le kit Alimentation |
|---|---|---|
| Prise 12 V | jack rond, 5 A | XT60 |
| Courant de la monture | 3 A | 3 A |
| Courant de la platine | environ 2,4 A | le même avec la platine v2.0. **Avec le kit Platine : 5 A,** puis 7,5 A après l'[essai d'une heure](build.fr.md#before-the-telescope) |
| Fusibles dans la monture | 3 A sur le fil de la platine, si vous l'avez ajouté | prise 15 A, monture 5 A, platine 3 A, ou 10 A avec le kit Platine |
| Fusible sur le câble d'alimentation | 5 A | 15 A |
| Hauteur de la bride | 19 mm | 22 mm |
| Marge de résistance (à 1, la pièce cède) | – | bride 7,8, pièces imprimées 2,0 ou plus |

## Les limites

- **Avec le kit Alimentation ou le kit Platine : 11 à 15 V seulement.** Les prises de la platine donnent la tension de votre alimentation : 19 V iraient droit dans votre caméra.
- **Le fusible du câble d'alimentation reste obligatoire,** à moins de 20 cm du + de la batterie. Celui de la monture ne protège pas le câble.
- **Charge : le kit n'y change rien.** 10,7 kg au plus à 48° de latitude, 9,8 kg à 43°, télescope, caméra et accessoires compris, tant que votre propre monture n'a pas réussi l'[essai du frein](../../hemy-v2.0/assembly.fr.md#etape-18).
- **Jamais plus de 10,5 A en tout.** La carte à fusibles peut alors être 45 °C plus chaude que l'air qui l'entoure (estimation grossière) : l'essai d'une heure vous le dira.
- **Ne soulevez jamais la monture par le boîtier du fusible.**
- **Molettes de la platine : moins de 28 mm.** Plus grandes, elles pourraient toucher le kit.

**Ensuite :** [acheter les pièces](buy.fr.md), [construire](build.fr.md), [utiliser](use.fr.md). Pour modifier le kit : les [cartes](boards/README.md) et [FreeCAD](../../freecad/README.md), en anglais.
