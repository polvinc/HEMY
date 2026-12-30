[Accueil](../README.fr.md) · **Firmware** · [Réglages](settings.md) (en anglais) · [Autoguidage](guiding.fr.md) · *[In English](README.md)*

# Le firmware de HEMY

Le firmware est le programme de la monture. HEMY utilise **[OnStepX](https://github.com/hjd1964/OnStepX)**, le contrôleur de télescope libre de **Howard Dutton**. Un grand merci à lui et au [groupe OnStep](https://groups.io/g/onstep) !

## Qui fait quoi

| Carte | Programme | Rôle |
|---|---|---|
| Teensy MicroMod, le processeur de la monture | **OnStepX** 10.25i, réglé pour HEMY | fait tourner les deux axes, suit le ciel, lit le GPS, surveille les limites |
| LilyGO T-01 C3, le module Wi-Fi (ESP32-C3) | **Smart Web Server** 2.08r, aussi de Howard Dutton, avec une page faite pour HEMY | Wi-Fi et page web |
| Carte de la [Polar Base](../polar-base/README.fr.md) | son propre firmware, issu d'[OAPA](https://github.com/michelebergo/oapa-firmware) de Michele Bergo. La version pour la carte ERB est en cours | oriente la monture vers le pôle céleste |

HEMY règle ou ajoute dans OnStepX :

- moteurs, réductions et broches : rien à calculer ;
- rien ne bouge sans la date et l'heure ;
- un pointage automatique change le télescope de côté quand la cible a passé la ligne nord-sud, comme Ekos l'attend ;
- sur la v2.1 : deux capteurs trouvent la position de départ, et le câble USB de la monture commande aussi la Polar Base.

Essayé avec une [monture simulée](tests/README.md), pas encore avec une vraie : faites le premier essai sans télescope.

## La page web

Votre téléphone sert de raquette, sans application ni Internet : 2049 étoiles et 1743 objets sont dans le module.

| <img src="../media/web-page-2026-12/3-sky-object.png" width="185" alt="Carte du ciel autour d'Orion, fiche de M 42 avec sa hauteur pendant la nuit et un bouton jaune Pointer"> | <img src="../media/web-page-2026-12/2-objects.png" width="185" alt="Liste des objets bien placés en ce moment, avec un champ de recherche"> | <img src="../media/web-page-2026-12/1-move.png" width="185" alt="Quatre touches de direction en cercle, vitesse, suivi, parking et départ"> | <img src="../media/web-page-2026-12/8-sky-red.png" width="185" alt="La carte du ciel, toute en rouge sur fond noir"> |
|---|---|---|---|
| **Ciel.** Touchez un objet, voyez sa hauteur cette nuit, pointez-le | **Objets.** Cherchez, ou voyez ce qui est bien placé | **Bouger.** Directions, vitesse, suivi, parking, départ | **Couleurs rouges** pour l'obscurité |

En français et en anglais. Deux autres onglets : **Réglages**, et **Aligner** sur 1 à 9 étoiles, qui mesure aussi l'erreur de l'axe polaire.

**STOP est toujours à l'écran.** Une touche de direction n'agit que tant que vous appuyez. Si le téléphone perd le Wi-Fi, ce mouvement s'arrête en une seconde environ.

1. Allumez la monture et attendez 30 secondes.
2. Rejoignez le réseau Wi-Fi `HEMY-SWS` avec votre mot de passe. « Pas d'Internet » est normal : restez connecté.
3. Ouvrez `http://192.168.0.1`.
4. La première fois, remplissez **Réglages > Lieu et heure**. Dehors, le GPS s'en charge.

## Avec quels logiciels

| Logiciel | Comment | État |
|---|---|---|
| KStars et Ekos | pilote INDI LX200 OnStep : [guide](../hemy-v2.0/kstars.md) (en anglais) | essayé avec la monture simulée |
| N.I.N.A. et d'autres sous Windows | pilote ASCOM d'OnStep : [wiki](https://groups.io/g/onstep/wiki/home) | à essayer |
| Stellarium, SkySafari | protocole LX200 | à essayer |

- **USB :** 9600 bauds. La v2.1 montre deux ports : d'abord la monture, puis la Polar Base.
- **Wi-Fi :** `192.168.0.1`, port 9998, ou 9999 si la connexion échoue. La page web peut rester ouverte.

## Mettre le firmware dans la monture

**Flasher**, c'est copier un programme dans une carte. Il vous faut un ordinateur, un câble USB-C de **données** et votre alimentation 12 V. Les menus sont cités en anglais.

> [!WARNING]
> **Enlevez le télescope. 12 V seulement, jamais 24 V, polarité vérifiée, fusible sur le câble.** Prise XT60 (v2.1, kit Alimentation) : 11 à 15 V, fusible de 15 A. Fiche ronde (v2.0) : plus au centre, fusible de 5 A. Une alimentation inversée peut détruire l'électronique.

1. Installez l'[Arduino IDE](https://www.arduino.cc/en/software) (2.3.8 vérifiée).
2. Ouvrez **File > Preferences** (macOS : **Arduino IDE > Settings**). Collez ceci dans **Additional boards manager URLs** :

   ```text
   https://www.pjrc.com/teensy/package_teensy_index.json,https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
   ```

3. Dans **Tools > Board > Boards Manager**, installez `Teensy` 1.59.0 et `esp32` (Espressif) 3.3.0.
4. Dans **Tools > Manage Libraries**, installez `TMCStepper` 0.7.3 et `TinyGPSPlus` 1.0.3. Sous Linux, ajoutez les [règles Teensy](https://www.pjrc.com/teensy/td_download.html).
5. [Téléchargez le firmware](../hemy-v2.0/downloads/HEMY-v2.0_5-firmware.zip?raw=true), le même pour toutes les montures, et décompressez-le. Ne renommez pas les dossiers. Ouvrez `OnStepX/OnStepX.ino`.
6. Choisissez **Tools > Board > Teensy (…) > Teensy MicroMod**, puis réglez votre monture :

   | Votre monture | Onglet `Config.h` | Tools > USB Type |
   |---|---|---|
   | v2.1 | `HEMY_V21` sur `ON` | Dual Serial |
   | v2.0 | rien à changer | Serial |
   | v2.0 avec des kits | [les lignes de vos kits](settings.md#options-of-your-mount) | Serial |

   Si vous avez compté 101 tours sur un réducteur, et non 100, changez aussi [deux valeurs](settings.md#options-of-your-mount).

7. Allumez le 12 V : l'USB seul n'alimente pas la carte. Branchez un seul câble USB : sur la platine si elle a une prise USB, sinon sur la carte principale.
8. Dans **Tools > Port**, choisissez le Teensy. Cliquez sur **Upload**, la flèche : plusieurs minutes la première fois.
9. Ouvrez **Tools > Serial Monitor**, choisissez **No Line Ending** et 9600 bauds, envoyez `:GVP#`. La monture répond `On-Step#` : ça marche. Reprenez votre guide : [v2.1](../hemy-v2.1/build.fr.md), [v2.0](../hemy-v2.0/assembly.fr.md#etape-15).

### Module Wi-Fi

Flashez-le une fois, **avant de le monter**, avec un adaptateur USB pour modules ESP-01 **en 3,3 V : 5 V détruit le module**.

1. Ouvrez `SmartWebServer/SmartWebServer.ino`. Dans l'onglet `Extended.config.h`, remplacez `password` aux lignes `AP_PASSWORD` (Wi-Fi) et `PASSWORD_DEFAULT` (réglages), par 8 caractères ou plus.
2. Mettez le module sur l'adaptateur. Tenez le bouton **BOOT** de l'adaptateur pendant que vous le branchez. Pas de bouton ? Reliez la broche IO9 du module à GND.
3. Choisissez **Tools > Board > esp32 > ESP32C3 Dev Module**, le port, puis **Upload**.
4. Débranchez, puis montez le module : [v2.1](../hemy-v2.1/wiring.fr.md), [v2.0](../hemy-v2.0/wiring.md#fit-the-modules) (en anglais).

Un souci ? [Dépannage](settings.md#troubleshooting).

## Mettre à jour une monture qui marche déjà

- **Monture :** refaites les étapes 5 à 9, avec vos propres changements de `Config.h`, puis les [quatre contrôles](settings.md#after-an-update). Firmware d'avant décembre 2026 : le suivi ne démarre plus tout seul. D'avant novembre 2025 : AD et DEC peuvent être échangés, [moteur AD sur MOT1](../hemy-v2.0/older-mounts.fr.md#4-firmware).
- **Module Wi-Fi, ancienne page web :** encore une fois l'adaptateur, comme ci-dessus. Le module est sous la plaque supérieure : alimentation débranchée, [ouvrez la monture](../hemy-v2.0/older-mounts.fr.md#3-la-prochaine-fois-que-le-boîtier-est-ouvert).
- **Module Wi-Fi, cette page web :** sans adaptateur. Choisissez la carte comme à l'étape 3, puis **Sketch > Export Compiled Binary**. Dans **Réglages > Mise à jour du module**, prenez `SmartWebServer.ino.bin` dans le dossier `build`. Gardez le 12 V. Si le nouveau programme ne démarre pas, l'ancien revient.

## Pour modifier quelque chose

[Réglages](settings.md) : commandes, limites, courants, broches. Les deux programmes sont libres (GPL version 3).
