# How the guides, the pictures and the film were made

*[Home](../../README.md) · [Films and pictures](../README.md)*

You do not need this folder to build a mount. It is for whoever changes a step of a guide or a scene of the film.

| Folder | Contents |
|---|---|
| `guide/` | The steps of both build guides, in English and French: `steps-mount.json`, `steps-base.json`, and the text around them. `pages.py mount --write` or `pages.py base --write` makes the pages `build.md` and `build.fr.md` again: **change a step there, not in the page.** `guide.py` draws the pictures in Blender, `label.py` puts the numbers on them |
| `film/` | The film of HEMY v2.1, in English and French from the same pictures (`FILM=en` or `FILM=fr`): text of the voice (`say-text.en.json`, `say-text.fr.json`), read by Kyutai TTS 1.6B with voice p254 of VCTK in English (a speaker from Surrey, England) and voice 5790 of CML-TTS in French, times, scenes in Blender (`film.py`), exact movements of the Polar Base from `polar-base/cad/params.py` (`mech.py`), flat scenes (`flat.py`), the soft change to see-through parts (`dissolve.py`), joining (`join.py`), and the teaser cut from the same pictures (`teaser.py`). The fast assembly reads its order from the steps of the guides |
| `pictures/` | The pictures and diagrams of the pages, and the scripts that read the shapes from FreeCAD. `rig.py` holds what `hero.py`, `rp.py` and `views.py` share: scene, lamps, camera. `design.py` draws the six pictures of the design, with real sections and hatching, `design_titles.py` writes their titles. `altitude_springs.py` draws the setting of the altitude springs, from the sizes in `polar-base/cad/params.py`. `counter_nut.py` draws the counter nut of the azimuth screw and its setting, from the same sizes. The numbered exploded views of the pages *Parts*: `views_base.py` and `views_mount.py` say what is on each picture, how far each part is moved and what it does, `views.py` draws it and looks for a visible point of each part, `views_labels.py` writes the numbers, `views_page.py views_base --write` makes the pages and checks the quantities. `part_pictures.py` draws one part alone |

`pages.py` works as it is. In the other scripts, first write your own folders in place of the two words `HEMY_REPO` (this repository) and `HEMY_WORK` (a work folder). The shapes read from FreeCAD, 70 MB, are not here: `mesh_from_freecad.py` makes them again. The voice was made with Kyutai TTS, the same one for both languages: an English sentence must fit in the time of the French one.
