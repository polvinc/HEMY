[Accueil](../../README.fr.md) · [Toutes les améliorations](../README.fr.md) · [Kit Alimentation](README.fr.md) · [Acheter](buy.fr.md) · [Construire](build.fr.md) · [Utiliser](use.fr.md) · **Carte-fiche IN1** · *[In English](in1-plug.md)*

# Carte-fiche IN1 : le 12 V n'entre plus à l'envers

Une option du [kit Alimentation](README.fr.md). `IN1` est l'entrée 12 V de la carte principale. Sa fiche n'a pas de détrompeur : à l'envers, elle peut détruire la carte. Cette petite carte reste dans `IN1`, et le câble s'y branche dans un seul sens.

- Elle n'entre pas à l'envers dans `IN1`, ni par erreur dans `U13` (USB) ou `H2` (Wi-Fi) : des broches en plus l'arrêtent (vérifié en 3D).
- Vous contrôlez le + une seule fois, à l'établi.
- Elle porte les deux condensateurs.

<img src="pictures/in1-plug-mounted.png" width="900" alt="La carte verte en place dans IN1, entre le bornier du frein P3, le jack DC1 et l'interrupteur PS1, vue du côté des moteurs et en perspective">

*J2 : fiche du câble. P3 : frein. DC1 : jack. PS1 : interrupteur.*

<a name="measure-first"></a>

## Mesurez d'abord

Alimentation débranchée, monture ouverte comme à l'[étape 26](build.fr.md#prepare-the-wires-inside-the-mount). Si la vôtre est différente, ne commandez pas cette carte.

| Quoi | Bon |
|---|---|
| `IN1` | une prise à deux trous, haute de 8,0 à 9,0 mm |
| Interrupteur | plus bas que cette prise |
| De la carte principale au haut du moteur AD (RA en anglais, le nom gravé et imprimé), monture fermée (pâte à modeler) | 16 mm au moins |

## Acheter

Le circuit nu PW-IN1 est sur la page [Acheter](buy.fr.md#3-cartes). Le câble : Molex **219657-2022**, 150 mm, une fiche et deux fils nus. Pas le 219656-2022.

| Acheter | Composant | Choisir | Magasin |
|---|---|---|---|
| 1 | C1 | Panasonic EEEFT1V470AR, 47 µF 35 V | [LCSC](https://www.lcsc.com/product-detail/C193627.html), ou [DigiKey](https://www.digikey.fr/en/products/detail/panasonic-industry/EEE-FT1V470AR/2652045) |
| 1 | C2 | TDK CGA5L1X7R1H106KT0Y0N, 10 µF 50 V | [LCSC](https://www.lcsc.com/product-detail/C531431.html) |
| 1 | D1 | SS54, SMA | [LCSC](https://www.lcsc.com/product-detail/C22452.html) |
| 1 | J1 | Samtec TSW-102-07-G-S | [LCSC](https://www.lcsc.com/product-detail/C7402729.html) |
| 1 | J2 | Molex 205338-0002 | [LCSC](https://www.lcsc.com/product-detail/C17575002.html) |
| 2 | K2, K3 | XFCN PZ254V-11-02P | [LCSC](https://www.lcsc.com/product-detail/C492401.html) |
| 1 | K1 | XFCN PZ254V-11-01P | [LCSC](https://www.lcsc.com/product-detail/C492400.html) |

Pas d'autre longueur pour J1 et K1 à K3, pas d'autre hauteur pour C1.

<a name="on-the-bench"></a>

## À l'établi

À la place de la paire `IN1` de l'[étape 14](build.fr.md#fuse-board).

1. Soudez et contrôlez la carte : [ses notes](boards/in1-plug/README.md#solder-it-by-hand), en anglais.
2. Branchez le câble dans J2. **Trouvez le + au multimètre, pas à la couleur :** il bipe avec le contact 2 de J1, les broches qui entrent dans `IN1`. Marquez-le en rouge.
3. Coupez le câble à 110 mm. Soudez-le sur `IN1` de la carte à fusibles, **le + sur la pastille ronde**.
4. **Obligatoire :** carte en l'air, F2 en place, 13 V sur `IN`, limités à **0,5 A**. Le contact 2 de J1 doit donner +13 V. Si l'alimentation passe en limitation, débranchez-la et cherchez l'erreur.
5. Alimentation coupée, F2 retiré, broches entourées de ruban.

<a name="in-the-mount"></a>

## Dans la monture

À l'[étape 35](build.fr.md#close-the-top), F2 retiré. D'abord les fils du frein, côté ouverture : **aucun entre cette carte et le moteur AD**, il ne reste que 2 mm. Du ruban polyimide sur le moteur DEC, face à la carte. Poussez la carte bien droit dans `IN1`, le mot HEMY côté moteurs. Elle s'arrête 3 à 6 mm trop haut ? Mauvais endroit : ne forcez pas. Tenez le câble sous la vis du Teensy, avec l'attache isolée.

Sous tension, coupez une fois l'interrupteur : **la monture doit s'éteindre.**

> [!CAUTION]
> **Débranchez l'alimentation avant de retirer la carte :** ses broches sont nues. **Retirez F2 avant d'enlever un driver de moteur :** la carte entre aussi dans son support vide.
