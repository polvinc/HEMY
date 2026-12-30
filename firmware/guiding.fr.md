[Accueil](../README.fr.md) · [Firmware](README.fr.md) · [Réglages](settings.md) (en anglais) · **Autoguidage** · *[In English](guiding.md)*

# Guider HEMY avec PHD2

Une petite caméra regarde une étoile, et [PHD2](https://openphdguiding.org/) corrige la monture. Pour HEMY v2.1, et pour la v2.0, qui a le même entraînement.

Ces réglages viennent des journaux d'une HEMY v2.0 : huit nuits, 27 heures de guidage, de mai 2025 à août 2026. Sa meilleure nuit, elle est restée à **0,5 seconde d'arc en AD et 0,3 en DEC** (RMS, cible à 61° de déclinaison, lunette guide de 240 mm).

## Ce qui fait la différence

Le réducteur AD prend un peu d'avance, puis un peu de retard, en une vague lente de **430,8 secondes.** Le reste de l'entraînement tourne sans à-coup. Un bon guidage tient donc en trois points :

1. PHD2 **connaît cette vague** et corrige avant que l'étoile bouge ;
2. il corrige **souvent,** environ une fois par seconde ou plus vite ;
3. sa **calibration** est juste.

## Les réglages

Dans PHD2, bouton en forme de cerveau. Les noms sont ceux de la version 2.6.13 en anglais.

| Onglet | Réglage | Valeur |
|---|---|---|
| Fenêtre principale | Exposure (pose) | **0,5 s,** 1 s au plus. Jamais 2 s |
| Camera | Time lapse | 0 |
| Guiding | Enable mount guide output | coché |
| Guiding | Auto restore calibration | coché |
| Guiding | Assume Dec orthogonal to RA | **coché** |
| Guiding | Calibration step | 1000 ms pour une lunette guide de 240 mm environ. Pour une autre, le bouton à côté fait le calcul |
| Algorithms, RA | Algorithme | **Predictive PEC** |
| | Predictive Weight | **60, puis 80** |
| | Reactive Weight | **70** |
| | Minimum Move | 0,2 divisé par votre échantillonnage : **0,08** pixel à 2,5 secondes d'arc par pixel |
| | Period Length | **430,8.** Votre réducteur a un rapport de 101:1 ? 426,6 |
| | Auto-adjust period | **pas coché** |
| | Retain model | 40 |
| Algorithms, DEC | Algorithme | Resist Switch |
| | Aggressiveness, Minimum Move | 100, et le même mouvement minimum qu'en AD |
| | Fast switch for large deflections | coché |
| | Backlash compensation | désactivé |
| | Dec guide mode | Auto |

- **Déjà utilisés la meilleure nuit :** 0,5 s, 60, 70, un mouvement minimum de 0,10 à 0,11 pixel, et toute la partie DEC.
- **Calculés, pas encore essayés sur le ciel :** 80, et 0,08 pixel. Rejoués sur les erreurs mesurées, la bonne période et 80 laissent environ un tiers d'erreur AD en moins qu'un guidage sans prédiction.
- **Pourquoi décocher Auto-adjust period ?** Laissé seul, PHD2 est parti à 523, 731, 1198 et même 1460 secondes certaines nuits. Nous connaissons la bonne valeur : elle vient des engrenages.

**Encore plus vite.** Avec une pose de 0,5 s, la caméra et l'ordinateur prennent souvent autant de temps en plus. Dans le journal, colonne `Time`, regardez le temps entre deux lignes : 1,1 s dans nos journaux. Plus près de 0,6 s, l'erreur AD baisse encore d'un cinquième (calculé). Un meilleur câble ou port USB, ou le binning 2, peuvent aider. `Use subframes` (onglet Camera) est le plus rapide, mais PHD2 ne suit alors qu'une étoile : essayez les deux, gardez la meilleure nuit. Sous 0,7 s, mettez Reactive Weight à 50.

## Une seule calibration, mais bonne

La vague lente dérange aussi la calibration. D'après le calcul, **environ une sur deux sort juste.** Regardez donc le résultat, et recommencez s'il le faut.

1. Visez d'abord le pôle : 2 minutes d'arc ou mieux, avec la [Polar Base](../polar-base/use.fr.md) ou à la main.
2. **Tools > Calibration Assistant :** il va près de l'équateur céleste et du méridien. Calibrez là.
3. **Tools > Review Calibration Data.** Regardez les deux vitesses :

| RA rate et Dec rate | Que faire |
|---|---|
| de 6,7 à 8,3 secondes d'arc par seconde | bonne : la vraie valeur est **7,5** |
| autre chose | attendez deux minutes, puis Maj + clic sur le bouton de guidage pour recalibrer |

4. Gardez-la. La même calibration sert pour toutes les cibles et toutes les nuits, tant que vous ne tournez pas la caméra de guidage.

Trois essais et toujours pas bon ? Prenez les angles du meilleur, puis **Tools > Modify Calibration > Enter Calibration Data :** déclinaison 0, et pour les deux vitesses 7,52 divisé par votre échantillonnage (3,02 pixels par seconde à 2,49 secondes d'arc par pixel). C'est la vitesse exacte des moteurs.

## Chaque nuit

1. Alignement polaire : **2 minutes d'arc ou mieux.** Le guidage ne répare pas un mauvais alignement : l'image tourne lentement autour de l'étoile guide, et les étoiles des coins s'allongent.
2. Allez sur la cible et lancez le guidage.
3. **Attendez 15 minutes avant la première longue pose.** PHD2 a besoin de deux vagues pour apprendre. Un grand déplacement vers une autre cible le fait recommencer. Un dithering, non.
4. Lisez le RMS en secondes d'arc, sur 10 minutes au moins :

| Poses de 5 minutes, seeing courant (calculé) | RMS total à viser |
|---|---|
| Télescope de 550 mm | 0,7 seconde d'arc |
| Télescope de 2000 mm | 0,6 seconde d'arc |

## Quelque chose ne va pas

| Vous voyez | Raison probable | Que faire |
|---|---|---|
| AD fait encore une vague d'environ 7 minutes, ou deux fois plus rapide | PHD2 n'a pas encore appris, ou sa période est fausse | attendez 15 minutes, vérifiez 430,8 et la case Auto-adjust |
| AD saute d'un côté à l'autre à chaque correction | il corrige trop | regardez la calibration, puis Reactive Weight à 60, puis 50 |
| DEC corrige toujours du même côté | l'axe n'est pas au pôle | refaites l'alignement polaire |
| Bons chiffres, étoiles rondes au centre, allongées dans les coins | la même chose, ou l'optique | refaites l'alignement polaire |
| Bons chiffres, mais étoiles allongées partout | la lunette guide fléchit à côté du télescope | fixez-la mieux, ou prenez un diviseur optique |
| Tout se dégrade en même temps | nuage, vent, câble qui tire | regardez dehors avant de changer un réglage |

**Changez un seul réglage à la fois,** et comparez sur 30 minutes.

## Envoyez-nous votre journal

Nous ne connaissons bien qu'un seul réducteur AD. Le vôtre aiderait tous les constructeurs.

1. Pas de vent, cible près de l'équateur céleste. Décochez **Enable mount guide output,** puis lancez le guidage : PHD2 regarde, mais ne corrige rien.
2. Laissez tourner **45 minutes :** trois tours du réducteur.
3. **Recochez la case.** Envoyez le fichier `PHD2_GuideLog_...txt` sur [Discord](https://discord.gg/SYYkTSaXZt), avec le poids de votre télescope.
