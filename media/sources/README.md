# How the guides, the pictures and the film were made

*[Home](../../README.md) · [Films and pictures](../README.md)*

You do not need this folder to build a mount. It is for whoever changes a step of a guide or a scene of the film.

| Folder | Contents |
|---|---|
| `guide/` | The steps of both build guides, in English and French: `steps-mount.json`, `steps-base.json`, and the text around them. `pages.py mount --write` or `pages.py base --write` makes the pages `build.md` and `build.fr.md` again: **change a step there, not in the page.** `guide.py` draws the pictures in Blender, `label.py` puts the numbers on them |
| `film/` | The film of HEMY v2.1: text of the voice, times, scenes in Blender (`film.py`), flat scenes (`flat.py`), joining (`join.py`) |
| `pictures/` | The pictures and diagrams of the pages, and the scripts that read the shapes from FreeCAD. `design.py` draws the six pictures of the design, with real sections and hatching, `design_titles.py` writes their titles |

`pages.py` works as it is. In the other scripts, first write your own folders in place of the two words `HEMY_REPO` (this repository) and `HEMY_WORK` (a work folder). The shapes read from FreeCAD, 70 MB, are not here: `mesh_from_freecad.py` makes them again. The voice was made with Kyutai TTS.
