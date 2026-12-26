# The two PDF files in pictures: how to make them again

These scripts make [How it works](../../../mount/how-it-works.pdf) (the mount v2.0 alone), [Upgrades in pictures](../../../upgrades/upgrades-in-pictures.pdf) (what nobody has built yet), and the pictures of the web pages: `v2-*.png` in `mount/pictures/how-it-works/`, `kit-*.png` and `all-kits.png` in `upgrades/pictures/`. The mount and the kits come from the FreeCAD models: when a part changes, run them again. The Polar Base Light is not in FreeCAD: its page uses the pictures of `upgrades/polar-base-light/pictures/`.

You need FreeCAD (see [`fc.sh`](../fc.sh) and [`gui.sh`](../gui.sh)), and Python 3 with `pip install pymupdf pillow scipy fonttools`.

## All at once

```sh
./make.sh /tmp/hemy-pictures /tmp/hemy-results
```

It takes about 5 minutes. FreeCAD windows open and close by themselves: do not click in them. Each one stops after 110 seconds at most. Then copy the results to the folders above.

## Step by step

Add the number of a step at the end, for example `./make.sh /tmp/hemy-pictures /tmp/hemy-results 7`.

| Step | What it does | Script |
|---|---|---|
| 1 | Reads the place and the size of every part in `freecad/assemblies/` and writes `images/boxes.json`. Do it after each change in an assembly | `images/boxes.py` |
| 2 and 3 | Makes one picture for each scene, in FreeCAD windows | `images/render.py`, `images/render.sh` |
| 4 and 5 | Finds which part is seen at each point of the pictures, for the labels and the soft shadows | `images/zones.py`, `images/zones.sh` |
| 6 | Adds the soft shadows, and lays the parts of a kit over the see-through mount | `layout.py` |
| 7 | Writes the two PDF files and the web pictures | `how_it_works.py` |

To make only one picture again: `images/render.sh /tmp/hemy-pictures v2-front`, then `images/zones.sh /tmp/hemy-pictures v2-front`, then step 7.

`ONLY=how-it-works`, `ONLY=upgrades-in-pictures` or `ONLY=web` before step 7 makes one thing only.

## What to change, and where

- **A text, a colour, a label:** `how_it_works.py`, one function for each page. `DOCS`, near the end, says which page goes in which PDF.
- **What a picture shows, from where, how far the parts come apart:** `images/scenes.py`. It uses the sub-assemblies of [`monture.py`](../monture.py): each of them belongs to one product only (the mount v2.0 or one kit). So the pictures of v2.0 never show a part of a kit.
- **How the parts of an exploded view are moved:** `images/engine.py`.
- **How a page is drawn** (fonts, boxes, arrows, labels): `layout.py`.

The telescope is an example drawn in `scenes.py`. It is not a part of the model.

`HEMY_DATE=2026-12-25` sets the date at the foot of the pages.
