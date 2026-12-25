# HEMY avec KStars et Ekos

*[In English](../../../mount/kstars.md) · [Firmware de la monture](../../../mount/firmware/README.md) (en anglais) · [Firmware de la base polaire](../polar-base/firmware/README.fr.md)*

KStars n'a besoin d'aucun programme en plus pour HEMY. Ses propres pilotes font le travail : **LX200 OnStep** pour la monture, **OAPA** pour la [base polaire motorisée](../polar-base/controller.fr.md).

> [!IMPORTANT]
> **Essayé dans un simulateur seulement.** Les deux firmwares ont tourné sur un ordinateur, avec les vrais pilotes de KStars 3.8.6. Ni monture ni base n'ont servi. Faites les premiers essais de jour, sans télescope.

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
| **Base** | l'autre port, 115200 bauds | port 2323, adresse de la base : voir [sa page](../polar-base/firmware/README.fr.md#la-page-de-la-base) |

- **Choisissez chaque port à la main et coupez `Auto Search`.** Sinon, un pilote essaie tous les ports, même celui de l'autre appareil.
- Un ordinateur ne rejoint qu'un réseau Wi-Fi à la fois. Avec les deux appareils sur le terrain, prenez l'USB pour l'un des deux au moins, ou faites entrer la base dans le réseau de la monture.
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

Avec le [kit Home](../kits/homing/README.fr.md) : Ekos n'a pas de bouton pour les capteurs home. Passez par le panneau de contrôle INDI, onglet **Main Control**, **Home > Go**. Attendez que l'état affiche `At Home`.

### Le retournement au méridien

Ekos envoie une deuxième fois la même cible quand elle a passé le méridien, et attend que la monture change de côté. Le firmware le fait maintenant : **un goto vers une cible qui a passé le méridien va de l'autre côté de la monture.** Avant, elle restait de son côté et s'arrêtait une heure plus tard. Surveillez le premier retournement, la main sur l'interrupteur d'alimentation.

## Alignement polaire avec la base motorisée

### Une seule fois

Dans le panneau de contrôle INDI, appareil `HEMY Polar Base` :

| Réglage | Valeur |
|---|---|
| Calibration, azimut et altitude | **300** et **300** |
| Speed, les deux | **2000** |
| Courant de marche et de maintien | n'y touchez pas : la base les ignore |

Puis **Options > Save**. Gardez la période de lecture (polling) à 2000 ms ou moins.

Dans les options du module Align, pour la correction polaire automatique :

| Réglage | Valeur | Pourquoi |
|---|---|---|
| Automatic PAC Correction | coché | |
| **Auto Change Direction** | **décoché** | il peut prendre une petite erreur pour un mauvais sens, et tourner un axe à l'envers jusqu'à la fin |
| **Success Threshold** | **2 minutes d'arc** | la valeur de KStars est 30 : il annonce alors « successful » sans rien bouger |
| Correction Timeout | 300 s | |

### Chaque soir

1. Base au milieu de son azimut et à votre latitude, à la main, interrupteur général sur OFF. Faites l'[essai du soir](../polar-base/controller.fr.md#chaque-nuit). Interrupteur sur ON, START.
2. [Dites à la base où elle est](../polar-base/controller.fr.md#position), sur sa page.
3. Tournez le trépied à la main jusqu'à viser le pôle à 1° près environ.
4. Lancez Ekos. Pointez près du pôle. **Align > Polar Alignment**, méthode **Plate Solve**. Appuyez sur **Start** et attendez les trois images.
5. Lisez l'erreur. **Plus de 3° environ : tournez le trépied et recommencez.** La base n'a que ± 7° en azimut.
6. Appuyez sur **Refresh**. KStars prend une image, envoie une correction, et recommence jusqu'à passer sous 2 minutes d'arc. Une à trois corrections, c'est normal. Chacune tourne l'azimut puis l'altitude, souvent en aller-retour.
7. Après une première correction de plus de 1°, **refaites les trois images** : loin du pôle, la mesure du Refresh est moins juste.
8. Interrupteur général de la base sur OFF, puis finissez comme dans le [guide de la base](../polar-base/controller.fr.md#chaque-nuit).

**Stop** dans Ekos arrête les moteurs. **L'interrupteur général du boîtier reste l'arrêt d'urgence.**

### Quand KStars affiche « Correction failed »

La raison est dans le journal du panneau de contrôle INDI, après `not acknowledged:`.

| Message | Faites ceci |
|---|---|
| `position unknown` ou `position to confirm` | [dites à la base où elle est](../polar-base/controller.fr.md#position) |
| `beyond the soft limits` | l'erreur est trop grande pour la base : tournez le trépied |
| `the drivers do not answer` | pas de 12 V : interrupteur général, START, ou un [fin de course s'est ouvert](../polar-base/controller.fr.md#après-un-déclenchement) |
| `too hot` | attendez 30 s. Regardez le ventilateur et les radiateurs |
| `service mode is on` | coupez le mode atelier |

Si rien ne bouge et que KStars attend sans fin, appuyez sur **Stop**, puis reconnectez la base.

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
