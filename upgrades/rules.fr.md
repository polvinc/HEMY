[Accueil](../README.fr.md) · [Toutes les améliorations](README.fr.md) · **Règles** · [Câblage](wiring/README.md) · [Firmware](../firmware/README.fr.md) · *[In English](rules.md)*

# Règles pour tous les kits

<a name="which-fuses-which-current"></a>

## Quels fusibles, quel courant

**Avec le kit Alimentation ou le kit Platine : 11 à 15 V seulement.** Les prises de la platine donnent la tension de votre alimentation : 19 V iraient droit dans votre caméra.

| Votre monture | F0, câble d'alimentation | F3, prise | F1, platine | F2, monture | Courant pour la platine |
|---|---|---|---|---|---|
| v2.0 | 5 A | aucun | 3 A sur le fil | aucun | environ 2,4 A |
| Kit Alimentation | 15 A | 15 A | **3 A** | 5 A | 2,4 A |
| Kit Platine | **5 A** | aucun | **3 A sur le fil** | aucun | 2,4 A |
| Alimentation + Platine | 15 A | 15 A | 10 A | 5 A | 5 A, puis 7,5 A après l'[essai d'une heure](power/build.fr.md#before-the-telescope) |

- **F0 est toujours obligatoire,** à moins de 20 cm du + de la batterie.
- **Jamais de pack de batterie directement sur la monture :** quatre éléments chargés donnent 16,8 V.
- Sans le kit Alimentation, restez sous 5 A en tout.

## Quels kits vont ensemble

Tous. Alimentation et Platine : de préférence le même jour. Le kit Home a besoin des deux. Dans l'ordre : Silence (réglages, puis moteur), Alimentation et Platine, Home. Pour chaque kit, réglez les [options du firmware](../firmware/settings.md#options-of-your-mount), en anglais.

## Avant d'ouvrir la monture

1. Télescope retiré. Amenez la monture à sa position de départ avec les moteurs : platine (la pièce qui tient le télescope) en haut, sa rainure parallèle à AD (RA en anglais, le nom gravé et imprimé), l'axe qui suit le ciel.
2. **Débranchez l'alimentation et les câbles USB.** L'interrupteur ne coupe pas la platine.
3. Photographiez les fils. Repérez le + de la fiche sur `IN1`, l'entrée 12 V de la carte principale.
4. **Ne retirez jamais les 4 vis noyées de la couronne de sortie d'un réducteur :** elles le tiennent fermé. Pas de M3 de plus de 30 mm dans cette couronne.
5. Refermez aux [bons couples](../hemy-v2.0/assembly.fr.md#vis-du-chassis). Plaque supérieure : 0,7 N·m, pas 1,0.
6. Courroie AD touchée ? Refaites l'[essai du frein](../hemy-v2.0/assembly.fr.md#etape-18).

**L'axe DEC n'a pas de frein.** Équilibrez le tube. Tenez-le de l'allumage jusqu'à ce que la monture suive, et au moment d'éteindre.

## Souder et sertir

1. Fil en cuivre, gaine silicone, 200 °C dans la monture.
2. **Avant** de souder : fil dans son tube, gaine thermorétractable enfilée.
3. Branchez l'autre moitié : elle garde les contacts droits.
4. Le rouge est le +. XT60 et XT30 : + au **bout carré**.
5. La moitié femelle est toujours côté batterie.
6. Isolez chaque soudure : aucun métal nu.
7. Sertissez avec la pince prévue pour le contact. Puis tirez : le fil ne bouge pas.
8. Pas de frein-filet sur les pièces imprimées : il attaque l'ASA.
9. Avant la mise sous tension : aucun bip entre + et −.
10. Pour tester le métal, touchez un filetage ou une entretoise en laiton : l'anodisation ne conduit pas.

<a name="tools-for-any-work-inside-the-mount"></a>

## Les outils

Clés six pans de 1,5 à 3 mm. Tournevis dynamométrique de 0,3 à 1,0 N·m. Clé dynamométrique pour 1,8 N·m, embout de 2,5 mm, Ø 6 mm au plus sur ses 10 derniers millimètres. Clé plate de 5,5 mm. Multimètre. Frein-filet moyen, marqueur peinture, lampe, petit miroir, bâtonnet en bois. Pour souder : fer de 60 W ou plus, alimentation de labo à courant réglable.

<a name="check-the-cables-before-you-close"></a>

## Contrôler les câbles avant de fermer

Alimentation débranchée. À refaire après la première nuit, puis chaque année.

1. Aucun collier cassé ou jauni, aucun ruban ni embase décollés. Câble de l'antenne Wi-Fi attaché, à 8 mm au moins de la courroie DEC.
2. Poussez chaque câble avec le bâtonnet vers la courroie la plus proche : il ne doit pas l'atteindre.
3. Tournez chaque grande poulie à la main, un tour par sens : rien ne frotte, aucun câble ne bouge.
4. Comptez les bouts de colliers coupés : aucun ne reste à l'intérieur.
