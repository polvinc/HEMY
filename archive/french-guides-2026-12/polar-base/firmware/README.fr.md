# Firmware de la base polaire motorisée

*[In English](../../../../upgrades/polar-base/firmware/README.md) · [Guide du boîtier de commande](../controller.fr.md) · [Guide KStars](../../kstars/README.fr.md)*

Ce firmware fait tourner les deux moteurs de la [base polaire](../README.fr.md). Il va dans une carte FYSETC E4 (ESP32, deux drivers TMC2209). KStars et N.I.N.A. lui parlent par USB ou par Wi-Fi.

> [!IMPORTANT]
> **Compilé et simulé, jamais lancé sur une vraie carte.** Il a été essayé sur un ordinateur, avec le vrai pilote de KStars 3.8.6. Faites la [première mise sous tension](../controller.fr.md#premiere-mise-sous-tension) avec les moteurs sur la table.

C'est une version modifiée du [firmware OAPA](https://github.com/michelebergo/oapa-firmware) 1.3.7 de Michele Bergo, sous licence MIT ([LICENSE-OAPA](../../../../upgrades/polar-base/firmware/LICENSE-OAPA)). La bibliothèque AccelStepper, compilée avec lui, est sous GPL version 3. Le programme compilé suit donc la GPL version 3.

## Compiler et charger

Il faut [PlatformIO](https://platformio.org/install/cli) et un câble USB-B. **Lisez d'abord la version imprimée sur votre carte : V1.3 ou V1.0.**

1. Interrupteur général du boîtier sur OFF, moteurs débranchés.
2. Ouvrez un terminal dans le dossier `polar-base/firmware`.
3. Compilez et chargez, avec la ligne de **votre** carte :

   ```bash
   pio run -e hemy_base_e4_v13 -t upload
   ```

   ```bash
   pio run -e hemy_base_e4_v10 -t upload
   ```

4. Ouvrez le terminal série à 115200 bauds (`pio device monitor`). Après un redémarrage, la carte écrit son nom, la version 2.4.0, et une ligne avec le nom de son réseau Wi-Fi. Tapez `$BASE?wifi` pour lire la clé.

Si les petites résistances à côté des prises moteur sont marquées R220, changez `HEMY_R_SENSE=0.11f` en `0.22f` dans `platformio.ini` avant de compiler.

## La page de la base

Rejoignez le réseau `hemy-base-…` avec sa clé, puis ouvrez `http://192.168.4.1/base`. Là, ou sur la première page, vous pouvez aussi donner le nom et le mot de passe d'un réseau à vous. La base quitte alors son propre réseau, et sa page est `http://hemy-base-….local`. Si elle ne trouve pas votre réseau pendant 30 s, elle rouvre le sien.

La page est en anglais :

| Onglet | Usage |
|---|---|
| **Base** | position, « On the marks » (sur les repères), charge du télescope, sens des moteurs, mode atelier (« Bench mode ») |
| **Move** | flèches, avec les limites logicielles |
| **ASIAIR** | correction avec un ASIAIR, reprise d'OAPA. Nous ne l'avons pas essayée, même pas dans le simulateur |
| **System** | plus grande correction, mise à jour par Wi-Fi, liste des événements, réseau |

**STOP** est sur chaque onglet. La page le renvoie jusqu'à ce que la base réponde. Si elle affiche « STOP NOT RECEIVED » (pas reçu), coupez l'interrupteur général.

Une mise à jour par Wi-Fi n'accepte qu'un fichier fait pour votre carte : le `firmware.bin` de `hemy_base_e4_v13` ou celui de `hemy_base_e4_v10`.

## Le petit programme

[`tools/hemy_base.py`](../../../../upgrades/polar-base/firmware/tools/hemy_base.py) fait la même chose depuis un ordinateur avec Python 3. Fermez d'abord KStars et N.I.N.A.

```bash
python3 tools/hemy_base.py --port /dev/cu.usbserial-10 status
```

```bash
python3 tools/hemy_base.py --host 192.168.4.1 middle 48.5
```

Sous Windows, le port est par exemple `COM5`, et l'USB demande une fois `python -m pip install pyserial`. `--help` donne la liste des commandes. Celles dont vous avez besoin :

| Commande | Sens |
|---|---|
| `status` | position, limites logicielles, charge, état des drivers, et pourquoi elle refuse de bouger |
| `middle 48.5` | « les deux volants sont sur les repères », avec la latitude de l'échelle |
| `confirm` | « personne n'a touché aux volants » : garder la position en mémoire |
| `start marks`, `start ask` | à chaque mise sous tension : tenir les repères pour vrais, ou demander |
| `load light`, `load heavy` | jusqu'à 10 kg, ou de 10 à 15 kg |
| `invert x 1` | tourner le moteur d'azimut dans l'autre sens (`y` : altitude). Redonnez ensuite les repères |
| `service on`, puis `motor x 1` ou `turn y -0.5` | mode atelier : tours de moteur ou de volant, **sans limites logicielles**. Il s'arrête après 10 minutes |
| `wifi`, `wifi off`, `wifi-join "réseau"` | Wi-Fi, par USB seulement |

## Ce qui change par rapport à OAPA

- **Une seule échelle fixe :** 300 unités par minute d'arc sur les deux axes, à toutes les latitudes. La carte calcule les pas de moteur avec la géométrie de la base.
- **Limites logicielles** de ± 7° et de 21 à 64°. Un mouvement refusé répond `error: …`, et KStars affiche la raison.
- **Les mouvements finissent toujours du même côté,** avec un petit retour à la fin. La compensation des programmes est ignorée.
- Un moteur à la fois. Pas de courant à la mise sous tension, ni 5 s après chaque mouvement.
- Elle refuse de bouger quand elle ne connaît pas la position : après une coupure, ou si le 12 V est tombé pendant un mouvement.
- Elle garde ses propres valeurs de courant et de maintien. Elle lit la chaleur des drivers si la carte le permet.
- Elle s'arrête si le PC se tait 5 s pendant un mouvement, ou 20 s quand la carte s'étalonne avec les images de N.I.N.A. Elle s'arrête aussi quand une liaison réseau se ferme. Après un STOP, un alignement calculé par la carte (N.I.N.A., « Controller aligns ») ne repart que lorsque N.I.N.A. se reconnecte.
- Elle répond `error: unknown command` à ce qu'elle ne connaît pas. Le mot `stop` arrête la base.
- Son réseau Wi-Fi a une clé. La page et le port 2323 refusent les ordres venus d'une autre page web.
- Enlevé : recherche d'origine avec des entrées de fin de course, étalonnage des pas, simulation, recherche de mises à jour en ligne.

Les commandes du protocole OAPA sont dans [PROTOCOL-OAPA.md](../../../../upgrades/polar-base/firmware/PROTOCOL-OAPA.md) (en anglais). Les nôtres commencent par `$BASE` : `$BASE?` pour l'état, `$BASE=middle,48.5` pour un ordre, avec des virgules à la place des espaces.

## Essais

Pas besoin de carte : un compilateur C++ et Python 3 suffisent.

```bash
pio pkg install -e hemy_base_e4_v13
```

```bash
./tests/run_tests.sh
```

Il lance les 225 essais d'OAPA, les essais de nos règles, une comparaison avec le [modèle 3D](../../../../upgrades/polar-base/cad/params.py), et le **firmware entier sur une carte simulée** : moteurs, zone morte, drivers, fins de course, coupures, réseau.

Avec KStars installé, celui-ci ajoute son vrai pilote. Il ne touche pas à vos réglages :

```bash
python3 tests/check_kstars_driver.py /Applications/kstars.app/Contents/MacOS
```

`tests/build/base-sim` est la base simulée seule : KStars peut s'y connecter à `localhost`, port 2323.

**Ce que ces essais ne montrent pas :** le vrai frottement, la chaleur, les parasites sur les fils, la vraie liaison série des drivers, et tout ce qui concerne une carte V1.3.
