# HEMY : une monture de télescope à construire soi-même

*[In English](README.md)*

<img src="hemy-v2.1/pictures/hero.jpg" width="100%" alt="HEMY v2.1 au crépuscule : une petite monture en métal sur un trépied, avec sa base motorisée, un télescope, une caméra et un contrepoids">

**HEMY porte un télescope, le pointe vers une étoile, puis tourne lentement pour suivre le ciel.** Vous commandez les pièces, puis vous les assemblez chez vous avec des outils à main et un fer à souder. Pas besoin de machine-outil. Tout est ouvert : plans, modèles 3D, cartes, programme.

| Je veux construire une monture | J'ai déjà une HEMY v2.0 |
|---|---|
| **[HEMY v2.1](hemy-v2.1/README.fr.md)** est la prochaine, pas encore construite. Attendez son premier prototype avant de commander. | **[Les améliorations](upgrades/README.fr.md)** : ce que vous pouvez ajouter, ce que cela apporte, ce que cela coûte. |
| [Pièces](hemy-v2.1/parts.fr.md) · [Acheter](hemy-v2.1/buy.fr.md) · [Construire](hemy-v2.1/build.fr.md) · [Utiliser](hemy-v2.1/use.fr.md) | [Votre guide avec photos](hemy-v2.0/README.fr.md) · [Nouveau programme et page web](firmware/README.fr.md) |

> [!NOTE]
> <!-- same: state -->
> **Conçu, dessiné et vérifié en 3D. Personne n'en a encore construit :** attendez le premier prototype avant de commander des pièces. Une idée, une remarque ? [Écrivez-nous](https://github.com/polvinc/HEMY/issues).

*Cela concerne la v2.1, sa base et les améliorations. HEMY v2.0, la monture de 2025, a été construite par une trentaine de personnes.*

## Ce que HEMY v2.1 fait pour vous

- **Elle suit le ciel toute la nuit.** Pour les longues poses, une petite caméra de guidage corrige le suivi ([réglages](firmware/guiding.fr.md)). Ses deux réducteurs harmoniques, petits et très robustes, sont ceux des robots industriels : elle reste compacte. La plupart des télescopes se passent de contrepoids.
- **Un seul câble, en bas.** Le 12 V et l'USB-C ressortent à côté du télescope : rien ne pend, rien ne s'enroule.
- **Elle vise le pôle à votre place.** Sa [base motorisée](polar-base/README.fr.md) incline et tourne la monture (simulée, pas encore essayée en vrai).
- **Elle retrouve seule sa position de départ** à l'allumage.
- **Vous la commandez depuis votre téléphone,** par une [page web](firmware/README.fr.md) qui marche sans Internet, ou depuis un ordinateur avec KStars, N.I.N.A. et d'autres logiciels d'astronomie.
- **Un boîtier fermé, en métal,** avec un joint à chaque ouverture, environ 1,5 fois plus rigide que la v2.0 (calculé).

<img src="hemy-v2.1/pictures/exploded.jpg" width="100%" alt="Toutes les pièces de HEMY v2.1 écartées : plaques de métal, deux portes, réducteurs, moteurs, cartes">

*Sur l'image : saddle = platine, la pince du télescope ; plate = plaque ; door = porte ; reducer = réducteur ; brake = frein ; flange = bride, le pied ; ERB board, modules = carte ERB et ses modules ; power board, fuses = carte d'alimentation, fusibles ; counterweight support = support du contrepoids, en option.*

**Quelle est cette pièce, et où va-t-elle ?** Des vues éclatées avec le numéro de chaque pièce : [HEMY v2.1](hemy-v2.1/parts.fr.md), [Polar Base](polar-base/parts.fr.md).

▶ **[Voir le film](media/hemy-v2.1-film/HEMY-v2.1-film-fr.mp4)** (4 min) : elle s'assemble pièce par pièce, puis on voit comment elle bouge. Aussi [en anglais](media/hemy-v2.1-film/HEMY-v2.1-film-en.mp4). Ou la [bande-annonce](media/hemy-v2.1-film/HEMY-v2.1-teaser.mp4) de 1 min (en anglais).

## La Polar Base

<img src="polar-base/pictures/hero.jpg" width="100%" alt="La Polar Base : une petite base inclinable, un capot sur ses deux moteurs et l'électronique dans un boîtier du côté est">

Avant une nuit de photos, la monture doit viser exactement le pôle céleste. À la main, il faut de la patience. La [Polar Base](polar-base/README.fr.md) se place entre le trépied et la monture. L'ordinateur regarde les étoiles, et deux moteurs corrigent la visée. Des ressorts la gardent : rien à bloquer. Elle pèse environ 2,6 kg avec ses moteurs et se monte aussi sous une v2.0. Il lui faut une caméra et un ordinateur. Le programme de ses moteurs est en cours d'écriture ; en attendant, elle se règle à la main.

## De la commande à la première étoile

| | Vous faites | Il vous faut |
|---|---|---|
| 1 | **[Acheter](hemy-v2.1/buy.fr.md)** | cinq boutiques et un magasin de bricolage. Environ 1200 EUR pour la monture, environ 455 EUR de plus pour la Polar Base avec ses moteurs, hors port et taxes (décembre 2026 et janvier 2027). Moins cher par deux ou par cinq. Une liste par boutique ; les fichiers pour le métal, l'impression 3D et les cartes sont prêts à envoyer |
| 2 | **[Construire](hemy-v2.1/build.fr.md)** | des clés six pans, un fer à souder, un multimètre. Une image 3D pour chaque étape |
| 3 | **[Charger le programme](firmware/README.fr.md)** | un ordinateur, un câble USB, et un petit adaptateur pour le module Wi-Fi, à programmer **avant** de le monter |
| 4 | **[Essayer, puis observer](hemy-v2.1/use.fr.md)** | un essai d'une heure sur l'établi, puis une nuit claire |

**Il vous faut aussi,** hors du prix : un trépied solide (pour la Polar Base : une vis 3/8" ou trois M6 sur un cercle de 60 mm), une batterie ou une alimentation 12 V de 11 à 15 V, les outils, votre télescope ; pour la photo, une caméra de guidage et un ordinateur.

Vous n'avez jamais rien construit de ce genre ? Lisez le [guide](hemy-v2.1/build.fr.md) une fois avant de commander. Si vous suivez ses images, vous pouvez construire HEMY. Vous soudez plusieurs petites cartes et des fils, et vous sertissez de petites prises. Outils principaux : clés six pans, fer à souder, pince à sertir, tournevis dynamométriques, pied à coulisse, multimètre, alimentation d'atelier, peson. Jamais soudé ? Entraînez-vous d'abord sur une vieille carte, ou faites-vous aider. Les questions sont les bienvenues sur [Discord](https://discord.gg/SYYkTSaXZt).

> [!WARNING]
> <!-- same: payload -->
> **Poids : 15 kg au plus à 48° de latitude,** télescope, caméra et accessoires compris, avec leur centre de gravité à 15 cm au plus de la platine. C'est moins s'il est plus loin, ou si vous êtes plus près de l'équateur. Valeur calculée.
>
> <!-- same: dec -->
> **L'axe DEC n'a pas de frein.** Équilibrez le tube. Tenez-le de la mise sous tension jusqu'au début du suivi, et quand vous coupez le courant.

## Le programme

HEMY marche avec **[OnStepX](https://github.com/hjd1964/OnStepX)** de Howard Dutton, un programme libre pour les montures de télescope, réglé pour HEMY. La [page web](firmware/README.fr.md#la-page-web) est faite pour elle : carte du ciel, recherche, alignement, couleurs rouges pour la nuit.

<p>
<img src="media/web-page-2026-12/3-sky-object.png" width="23%" alt="La page web sur un téléphone : carte du ciel et fiche de M 42">
<img src="media/web-page-2026-12/2-objects.png" width="23%" alt="Liste des objets hauts dans le ciel en ce moment">
<img src="media/web-page-2026-12/1-move.png" width="23%" alt="Boutons de direction et vitesse">
<img src="media/web-page-2026-12/8-sky-red.png" width="23%" alt="La même carte en rouge pour la nuit">
</p>

## Où trouver quoi

| | |
|---|---|
| [hemy-v2.1](hemy-v2.1/README.fr.md) | la prochaine monture, pas encore construite |
| [polar-base](polar-base/README.fr.md) | sa base motorisée |
| [firmware](firmware/README.fr.md) | programme et page web |
| [upgrades](upgrades/README.fr.md) | les améliorations d'une v2.0 |
| [hemy-v2.0](hemy-v2.0/README.fr.md) | la monture de 2025, avec son guide en photos |
| [freecad](freecad/README.md), [solidcraft](solidcraft/README.md) | les modèles 3D, pour changer la conception (en anglais) |
| [engineering](engineering/README.md), [archive](archive/README.md) | calculs, anciennes versions |

## Aide, licence, remerciements

Questions et photos : [Discord](https://discord.gg/SYYkTSaXZt), [discussions](https://github.com/polvinc/HEMY/discussions). Une erreur : [issues](https://github.com/polvinc/HEMY/issues), [comment contribuer](CONTRIBUTING.md). HEMY est gratuite ; si elle vous a aidé, vous pouvez [m'offrir un café](https://www.buymeacoffee.com/polvinc).

[GNU GPL v3.0](LICENSE) : utilisez, modifiez, partagez, et gardez ouvert. Créée par [@polvinc](https://github.com/polvinc). Merci à Howard Dutton pour OnStepX, à Michele Bergo pour [OAPA](https://github.com/michelebergo/oapa-firmware), l'origine du programme de la base, à [dgedgedge](https://github.com/dgedgedge), [nicomor2](https://github.com/nicomor2) et [danb35](https://github.com/danb35) pour les guides, les listes et les réglages, et à lordzurp pour la carte [TeenAstro Redux](https://oshwlab.com/lordzurp/teenastro-redux).
