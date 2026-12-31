[Accueil](../../README.fr.md) · [Toutes les améliorations](../README.fr.md) · **Kit Home** · [Acheter](buy.fr.md) · [Construire](build.fr.md) · [Utiliser](use.fr.md) · *[In English](README.md)*

# Kit Home : la monture trouve seule sa position de départ

Vous cliquez sur **Chercher le départ**, sur la page web. La monture tourne, trouve sa position de départ (« home ») et s'y arrête, même après une coupure de courant. Le départ, c'est : platine en haut, sa rainure parallèle à l'axe AD (RA en anglais, le nom gravé et imprimé).

> [!NOTE]
> <!-- same: state -->
> **Conçu, dessiné et vérifié en 3D. Personne n'en a encore construit :** attendez le premier prototype avant de commander des pièces. Une idée, une remarque ? [Écrivez-nous](https://github.com/polvinc/HEMY/issues).

<img src="pictures/homing.png" width="760" alt="Le kit Home en 3D, sur l'axe AD à gauche et sur l'axe DEC à droite. Un demi-disque noir est posé au bout du tube passe-câble orange. Un support blanc, serré sur une entretoise en laiton, tient la carte verte du capteur au bord de ce disque">

*À gauche : AD, l'axe qui suit le ciel. À droite : DEC, l'axe qui choisit la cible. 1 : tube passe-câble. 2 : demi-disque, appelé « drapeau ». 3 : carte du capteur. 4 : support. 5 : contre-mâchoire.*

## Ce qu'il apporte

- **Plus de réglage à l'œil** en début de nuit.
- **Une coupure de courant n'est plus un souci :** un clic, et la monture sait de nouveau où elle est.
- **L'usage à distance :** avec une caméra qui montre la monture, vous lancez la nuit depuis la maison.
- **Des câbles qui ne se tordent pas :** la monture revient dans le bon sens, jusqu'à 135° du départ.
- **Un contrôle automatique :** si un capteur et la mémoire de la monture ne sont pas d'accord, rien ne bouge.

La recherche du départ amène la cible près du centre de la caméra. L'astrométrie (« plate solving »), qui trouve la position d'après une photo des étoiles, fait le reste. La précision des pointages et du guidage ne change pas.

## Ce qu'il lui faut

| | |
|---|---|
| Votre monture | une HEMY v2.0 avec le [kit Alimentation](../power/README.fr.md) **et** le [kit Platine](../saddle/README.fr.md) : les drapeaux se posent sur leurs tubes passe-câble |
| Va avec | le [kit Silence](../quiet/README.fr.md). Changez un moteur ou une courroie avant ce kit, pas après |
| Vous perdez | les entrées pour codeurs de la carte principale (pastilles `H1`) |
| Travail | expert : six fils fins à souder, à 1,27 mm l'un de l'autre, et de petits jeux à régler avec deux jauges imprimées |
| Prix | 60 à 90 EUR (première estimation), en plus des deux autres kits |

## Les chiffres

| Calculé | |
|---|---|
| Précision, d'une recherche à l'autre | environ 0,1° (estimation). Environ 0,1° de plus entre l'été et l'hiver |
| Durée pour un axe | environ 25 s depuis 20°, 1 minute depuis 90° |
| Recherche après **La monture est au départ** | AD, puis DEC, 30° au plus chacun |
| Pièces dans la monture | 6 petites pièces imprimées, 2 cartes, 2 câbles |
| Alimentation des capteurs | 5 V depuis la carte principale, 15 mA chacun |

## Comment ça marche

D'un côté du départ, le demi-disque coupe la lumière du capteur. De l'autre, la lumière passe. La monture sait donc toujours dans quel sens tourner. Elle passe trois fois sur le bord, de plus en plus lentement.

> [!WARNING]
> **Pendant la recherche du départ, la monture ignore ses limites, et les deux axes peuvent tourner ensemble.** Regardez le trajet du tube avant chaque recherche, et gardez un doigt sur **STOP**.

La charge ne change pas : 10,7 kg au plus à 48° de latitude, 9,8 kg à 43°, télescope, caméra et accessoires compris, tant que votre propre monture n'a pas réussi l'[essai du frein](../../hemy-v2.0/assembly.fr.md#etape-18).

**Ensuite :** [acheter les pièces](buy.fr.md), [construire](build.fr.md), [utiliser](use.fr.md). Pour modifier le kit : les [cartes](boards/README.md) et [FreeCAD](../../freecad/README.md), en anglais.
