[Accueil](../README.fr.md) · [HEMY v2.0](../hemy-v2.0/README.fr.md) · **Améliorations** · [Règles](rules.fr.md) · [Câblage](wiring/README.md) · *[In English](README.md)*

# Améliorer votre HEMY v2.0

Votre monture marche très bien sans cela. Prenez ce qui vous sert, gardez les anciennes pièces.

> [!NOTE]
> <!-- same: state -->
> **Conçu, dessiné et vérifié en 3D. Personne n'en a encore construit :** attendez le premier prototype avant de commander des pièces. Une idée, une remarque ? [Écrivez-nous](https://github.com/polvinc/HEMY/issues).

| [Silence](quiet/README.fr.md) | [Alimentation](power/README.fr.md) | [Platine](saddle/README.fr.md) | [Home](homing/README.fr.md) |
|:---:|:---:|:---:|:---:|
| <img src="pictures/kit-quiet.png" width="200" alt="HEMY v2.0 vue par transparence. En vert : un moteur et deux plaques amortissantes"> | <img src="pictures/kit-power.png" width="200" alt="En rouge : la nouvelle bride sous la monture, son tube passe-câble et la carte à fusibles"> | <img src="pictures/kit-saddle.png" width="200" alt="En bleu : la nouvelle platine, avec ses prises en vert"> | <img src="pictures/kit-homing.png" width="200" alt="En violet : les deux petits capteurs, un par axe"> |

## Qu'aimeriez-vous ?

AD (RA en anglais, le nom gravé et imprimé) est l'axe qui suit le ciel, DEC celui qui choisit la cible. Pointage : déplacement rapide vers une cible.

| J'aimerais... | Amélioration | Ce qu'elle apporte | Prix | Travail | Il lui faut |
|---|---|---|---|---|---|
| **des nuits plus simples avec KStars** | [Nouveau firmware](../firmware/README.fr.md#mettre-à-jour-une-monture-qui-marche-déjà) | Quand la cible a passé la ligne nord-sud, le pointage suivant fait passer seul le télescope de l'autre côté | **gratuit** | facile | ordinateur, câble USB-C |
| **mon téléphone comme raquette** | [Nouvelle page web](../firmware/README.fr.md#la-page-web) | Carte du ciel, recherche, alignement, couleurs de nuit, STOP toujours visible | **gratuit**, ou 18 USD si vous n'avez pas encore le module | facile, monture ouverte une fois | module Wi-Fi, adaptateur USB 3,3 V |
| **moins de bruit, tout de suite** | [Silence : le réglage](quiet/README.fr.md#1-le-réglage-gratuit) | Fini le sifflement, ronronnement plus grave. Pointages à 1,25°/s au lieu de 1,33 | **gratuit** | facile | nouveau firmware |
| **encore moins de bruit** | Silence : [amortissement](quiet/README.fr.md#2-amortir-les-plaques), [moteur plus souple](quiet/README.fr.md#3-un-moteur-plus-souple) | Plaques moins sonores. Réserve de couple sur AD | 5 EUR, moteur 10 EUR | facile à moyen ; moteur : moyen à difficile, 2 à 4 h | - |
| **une prise 12 V solide** | [Alimentation](power/README.fr.md) | Au pied, où rien ne tourne. Trois fusibles, protection contre une inversion de polarité | 160 EUR | difficile : soudure, puis 3 h ou plus, à deux | mieux avec Platine |
| **du 12 V et de l'USB-C à côté du télescope** | [Platine](saddle/README.fr.md) | Trois sorties 12 V, une USB-C, câbles protégés dans l'axe | 220 EUR | difficile : soudure, puis une demi-journée, à deux | mieux avec Alimentation : jusqu'à 3 fois plus de courant |
| **une monture qui trouve seule son départ** | [Home](homing/README.fr.md) | Un clic, même après une coupure. À 0,1° environ (estimation) | 60 à 90 EUR | expert : fils très fins | **Alimentation et Platine** |
| **le pôle, sans toucher au trépied** | [Polar Base](../polar-base/README.fr.md) | Deux molettes orientent l'axe AD. Avec les moteurs, l'ordinateur s'en charge (simulé seulement) | 255 EUR à la main, moteurs 67 de plus | moyen | moteurs : USB, 12 V avec fusible de 3 A |

*Kits : premières estimations, décembre 2026, port et taxes compris. [Polar Base](../polar-base/buy.fr.md) et [v2.1](../hemy-v2.1/buy.fr.md) : 29 décembre 2026, hors port, hors une partie des taxes et hors pièces sans prix (pour les moteurs : deux plaques en métal, quatre impressions).*

**Firmware et page web :** essayés avec une monture simulée. Premier essai sans télescope.

> [!WARNING]
> <!-- same: payload -->
> **Poids : 15 kg au plus à 48° de latitude,** télescope, caméra et accessoires compris, avec leur centre de gravité à 15 cm au plus de la platine. C'est moins s'il est plus loin, ou si vous êtes plus près de l'équateur. Valeur calculée.
>
> Aucune amélioration ne relève cette limite.

## La Polar Base vous suivra

<img src="../polar-base/pictures/hero.jpg" width="600" alt="La Polar Base, avec le capot sur ses deux moteurs">

Sous une v2.0, elle remplace la plaque Vixen. Avec la bride du kit Alimentation : environ 1,6 fois plus rigide de côté. La même base ira sous une v2.1.

## Dans quel ordre ?

**D'abord, [contrôlez votre monture](../hemy-v2.0/older-mounts.fr.md), télescope retiré.** Le guide de 2025 a été corrigé : 9 vis pour la platine, pas 2.

1. **Le gratuit :** firmware et réglage Silence en une fois, puis page web.
2. **Le moteur plus souple,** s'il vous tente, avant les kits : leurs fils gênent ensuite.
3. **Alimentation et Platine,** ensemble si possible : les fils s'attachent en une fois.
4. **Home :** il se fixe sur leurs tubes passe-câble.

La Polar Base : quand vous voulez. Avant un kit, les [règles](rules.fr.md). Après, sa [ligne dans le firmware](../firmware/settings.md#options-of-your-mount) (en anglais).

## Ou passer à la v2.1

[HEMY v2.1](../hemy-v2.1/README.fr.md) réunit tout cela dans un boîtier métallique à joints, environ 1,5 fois plus rigide (calculé). Complète, elle coûte environ 1200 EUR, hors port et hors une partie des taxes. Votre v2.0 en contient environ la moitié.

| Vous réutilisez | Vous achetez ou faites faire |
|---|---|
| réducteurs, moteurs, frein, courroies, toutes les poulies | le boîtier : quatre plaques, deux portes, joints |
| carte principale, carte du frein, Teensy, pilotes des moteurs | cartes à fusibles et de la platine, carte de liaison (pas celle du kit Platine), capteurs de départ |
| antenne GPS, module Wi-Fi | câbles et fiches, bouton-poussoir |
| supports des moteurs et du frein | platine, bride, pièces imprimées |
| mâchoires, molettes et ressorts de la platine, plaque Vixen | poignée, quelques vis |

**Vous hésitez ?** Commencez par le gratuit et la Polar Base : la v2.1 s'en sert aussi. Les quatre kits coûtent environ 470 EUR, port et taxes compris pour l'essentiel ; la v2.1 reprend les capteurs et les pièces imprimées du kit Home, mais des kits Alimentation et Platine seulement trois cartes (fusibles, 12 V, USB), le tube passe-câble AD et les plaques d'arrêt.
