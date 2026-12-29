# HEMY avec KStars et Ekos

*[In English](../../../hemy-v2.0/kstars.md) · [Firmware de la monture](../../../firmware/README.fr.md) · [Firmware de la base polaire](../../../polar-base/firmware/README.md)*

KStars n'a besoin d'aucun programme en plus pour HEMY. Ses propres pilotes font le travail : **LX200 OnStep** pour la monture, **OAPA** pour la [base polaire motorisée](../../../polar-base/README.fr.md).

> [!IMPORTANT]
> **Essayé dans un simulateur seulement.** Le firmware de la monture a tourné sur un ordinateur, avec le vrai pilote de KStars 3.8.6. Aucune monture n'a servi. Faites les premiers essais de jour, sans télescope.

## Versions

| Quoi | Version | Pourquoi |
|---|---|---|
| KStars | **3.8.6 ou plus récent** | les versions 3.8.2 à 3.8.5 envoient les corrections de la base **à l'envers**. Les plus anciennes ne connaissent pas les bases motorisées |
| INDI, sous Linux | **2.2.6 ou plus récent** | sous macOS et Windows, KStars l'apporte avec lui |
| Firmware de la monture | celui de ce dépôt | les précédents ne faisaient jamais le retournement au méridien demandé par Ekos |

## Préparer les deux pilotes, une seule fois

Les noms des menus sont donnés en anglais. Votre KStars peut les afficher en français.

1. Dans KStars, ouvrez **Tools > Devices > Custom Drivers…**
2. Choisissez le pilote `LX200 OnStep`. Changez **seulement le label** : `HEMY`. Appuyez sur **Add New**.
3. Faites pareil avec le pilote `OAPA` et le label `HEMY Polar Base`. Sautez cette étape si vous n'avez pas de base motorisée.
4. **Fermez KStars et relancez-le.** Les noms apparaissent alors dans les listes de pilotes.

Vous pouvez vous en passer et utiliser `LX200 OnStep` et `OAPA` directement : seuls les noms changent.

5. Réglez votre lieu dans KStars : **Settings > Geographic…** Il est envoyé à la monture.
6. Dans Ekos, faites un profil : monture `HEMY`, appareil auxiliaire `HEMY Polar Base`, et vos caméras.

## Connecter

Dans le panneau de contrôle INDI, onglet **Connection** de chaque appareil :

| | USB | Wi-Fi |
|---|---|---|
| **Monture** | le port qui porte le nom du Teensy, 9600 bauds | `192.168.0.1`, port 9998, sur le réseau `HEMY-SWS` |
| **Base** | l'autre port, 115200 bauds | non |

- **Choisissez chaque port à la main et coupez `Auto Search`.** Sinon, un pilote essaie tous les ports, même celui de l'autre appareil.
- Enregistrez avec **Options > Save** de chaque appareil.

## Réglages de la monture dans Ekos

| Où | Réglage | Valeur |
|---|---|---|
| Mount, Sources | Time, Location | **KStars** pour les deux. La monture bouge alors sans attendre le GPS |
| Mount, Meridian Flip | Flip if HA > | coché, **2 deg**. À 15 deg, la monture s'arrête d'elle-même |
| Mount, Limits | Max. Alt | **79**. La monture s'arrête à 80. Voir plus bas |
| Align | Settling time (temps de repos) | 3000 ms |
| Align, alignement polaire | Speed | `Max`, rotation 30 deg |
| Guide | Impulsions, calibration | les valeurs de KStars vont bien pour HEMY |
| Mount control | Vitesse pour centrer une étoile | 2x ou plus |
| Guidage par IA, si vous l'utilisez | Type de la monture | **Harmonic Drive**, quand il le demande |
| Planificateur ou liste d'arrêt | Temps laissé pour le parking | **240 s** |

**La limite de 80°.** À 48° de latitude, les cibles de déclinaison 39 à 59° environ passent au-dessus de 80° près du méridien : M31 et M51, par exemple. La monture arrête alors le suivi. Si votre tube et votre caméra passent librement au-dessus du trépied, **des deux côtés, vérifié à la main**, envoyez `:So90#` pour couper cette limite. Coupez alors aussi **Max. Alt** dans Ekos.

### En début de nuit

| La monture est | Faites ceci |
|---|---|
| parquée | **UnPark** |
| en position home, pas parquée | rien : un goto met les moteurs en marche |
| ailleurs, par exemple après une coupure de courant | **Tracking ON**, un pointage, puis **Capture & Solve** avec **Sync** |

Avec le [kit Home](../../../upgrades/homing/README.fr.md) : Ekos n'a pas de bouton pour les capteurs home. Passez par le panneau de contrôle INDI, onglet **Main Control**, **Home > Go**. Attendez que l'état affiche `At Home`.

### Le retournement au méridien

Ekos envoie une deuxième fois la même cible quand elle a passé le méridien, et attend que la monture change de côté. Le firmware le fait maintenant : **un goto vers une cible qui a passé le méridien va de l'autre côté de la monture.** Avant, elle restait de son côté et s'arrêtait une heure plus tard. Surveillez le premier retournement, la main sur l'interrupteur d'alimentation.

## Alignement polaire avec la base motorisée

Voir [utiliser la Polar Base](../../../polar-base/use.fr.md).

## Les pièges des pilotes actuels

Ces défauts sont dans les pilotes d'INDI 2.2.6, pour toutes les montures OnStep et toutes les bases OAPA. Nous les avons vus dans le simulateur.

| Vous voyez | Ce qui est vrai | Faites ceci |
|---|---|---|
| « Parking » pendant des minutes, rien ne bouge | la monture a refusé de se parquer | regardez `OnStep Status`. **Ne coupez le courant que s'il affiche `Parked`** |
| Un goto lancé pendant un autre goto finit au mauvais endroit | le deuxième a été refusé | attendez la fin, ou appuyez sur **Abort** et attendez 2 s |
| **Home > Go** reste jaune | le pilote ne voit pas la fin | `OnStep Status` affiche `At Home` quand elle y est |
| **Home > Set** | cela coupe aussi les moteurs. Un axe mal équilibré peut tourner | tenez le télescope |
| **Tracking ON** revient sur arrêt, `Goto Below Horizon` | la date et l'heure manquent | mettez les sources sur KStars, reconnectez |
| Base, panneau **Main Control** : un pas de plus de 10 degrés, ou un seul axe rempli | **le pilote refait le mouvement d'avant** | restez sous 10 degrés et remplissez toujours les deux axes, avec 0 pour celui qui ne doit pas bouger |

Le dossier [indi](../../../engineering/kstars-patches/README.md) (en anglais) contient des corrections pour ces défauts, et le nom HEMY pour les listes. **Elles n'ont pas été envoyées aux deux projets, et vous n'en avez pas besoin** si vous connaissez les pièges.
