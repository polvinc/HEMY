[Accueil](../../README.fr.md) · [Toutes les améliorations](../README.fr.md) · [Kit Home](README.fr.md) · [Acheter](buy.fr.md) · [Construire](build.fr.md) · **Utiliser** · *[In English](use.md)*

# Utiliser le kit Home

> [!WARNING]
> **Pendant la recherche, la monture ignore ses limites, et les deux axes peuvent tourner ensemble.** D'abord, regardez le trajet du tube : au-dessus de l'horizon, AD (RA en anglais, le nom gravé et imprimé) à moins de 60° du départ. Doigt sur **STOP**.

## Chaque nuit

1. **Tenez le tube** de l'allumage au suivi : DEC n'a pas de frein.
2. Attendez la date et l'heure. Si la page affiche **Garée**, cliquez sur **Sortir du parking**.
3. Lancez le suivi, puis **Chercher le départ**. Surveillez jusqu'à **Au départ**.
4. Relancez le suivi, pointez une cible, faites une astrométrie, synchronisez.
5. À la fin, **Garer**. Attendez 10 s après **Garée**, tenez le tube, éteignez.

Après une coupure de courant, cherchez le départ avant tout pointage. Laissez **Chercher le départ à chaque allumage** coupé dans les réglages : la monture bougerait sans surveillance.

## Avec vos logiciels

- **N.I.N.A.**, en début de séquence : *Unpark Scope*, *Set Tracking* sidereal, *Wait* 5 s, *Find Home*, *Set Tracking* sidereal, *Slew and Center*.
- **KStars :** panneau INDI, **Main Control > Home > Go**. Attendez `At Home`, puis faites une astrométrie.
- **À distance :** une caméra doit montrer toute la monture. N'utilisez jamais **La monture est au départ** : cela coupe les moteurs, et personne ne tient le tube.

## Si la monture s'arrête avant le départ

Elle doute de sa position, et refuse pointages et parking.

1. Avec les touches, ramenez les axes **à moins de 30° du départ**. Tournés à la main ? Détordez d'abord les câbles.
2. Envoyez `:hD#` et tournez chaque axe d'un côté à l'autre du départ. [Un chiffre qui ne change pas](build.fr.md#si-un-capteur-ne-répond-pas) désigne le capteur fautif.
3. **Tenez le tube :** **La monture est au départ**, suivi, **Chercher le départ**. AD tourne d'abord, puis DEC, de 30° au plus.

Si l'arrêt varie de plus de 0,2°, un drapeau ou un support a du jeu.

## Encore plus près (facultatif)

Le départ peut être décalé de quelques degrés, toujours pareil. Pour le corriger : alignez sur le pôle, cherchez le départ, lancez le suivi, pointez une étoile à l'ouest, faites une astrométrie en coordonnées du jour (JNow), **sans synchroniser**. Entrez les écarts dans **Réglages > Capteurs de départ**, en secondes d'arc :

- AD : 15 × (AD de la monture − vraie AD, en secondes de temps). Hémisphère sud : changez le signe ;
- DEC : vraie déclinaison − déclinaison de la monture.

Si l'erreur double, changez le signe. Les corrections s'ajoutent.

## Revenir en arrière

Mettez `HEMY_KIT_HOMING` à `OFF` et [flashez](../../firmware/README.fr.md). Tout peut rester dans la monture.

Pour retirer le kit : ouvrez comme aux [étapes 1 à 5 de Construire](build.fr.md#1-ouvrir-la-monture), débranchez et retirez les cartes et les supports, dessoudez ou isolez les fils de `H1`. Avec la carte de liaison, débranchez plutôt J3 et J4 : ses fils de `H1` restent. Chaque drapeau est collé à son tube passe-câble : laissez-le si rien ne frotte, ou changez le tube pour celui de rechange.

**Retirez ce kit avant de sortir le kit Alimentation ou le kit Platine :** les drapeaux sont sur leurs tubes.
