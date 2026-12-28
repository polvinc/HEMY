# How to help, and how this project is kept

## You want to help

- **A mistake, a dead link, a part out of stock:** [open an issue](https://github.com/polvinc/HEMY/issues), or change the page and send a pull request.
- **You built a HEMY v2.0:** measure something from the [open points](hemy-v2.0/open-points.md), and tell us in the [Discussions](https://github.com/polvinc/HEMY/discussions).
- **You changed a table and you have no Python?** Send the page alone. We make the zips.

## Where does a fact live?

In one place only. Other pages link to it.

| Fact | Its page |
|---|---|
| Quantity, material, price, link, file to send | the order page: [mount](hemy-v2.0/order/README.md), or `order.md` of the upgrade |
| Tools, torques, steps | the guide: [assembly.md](hemy-v2.0/assembly.md), or `build.md` of the upgrade |
| Pins, wires, checks with the multimeter | [wiring.md](hemy-v2.0/wiring.md) |
| Settings of the firmware | [firmware/README.md](firmware/README.md) |
| What nobody knows yet | [open-points.md](hemy-v2.0/open-points.md), or "Not known yet" of the upgrade |
| Calculations | [engineering/](engineering/README.md) |

## The rules

1. `mount/` is built. `upgrades/` is not. A page of `mount/` never explains an upgrade: at most one line says where they are.
2. Every guide page of `upgrades/` starts with the sentence "Designed and calculated, never built or tested". The pages about boards and firmware give their own warning. NOT-TESTED is in the name of every upgrade zip, and NOT BUILT in the name of every complete FreeCAD file that shows an upgrade. The FreeCAD files of its parts and groups say it in their comment.
3. A value that was calculated says "calculated".
4. Simple English, short sentences. French only in `README.fr.md`, `hemy-v2.0/how-it-works.fr.md`, `hemy-v2.0/assembly.fr.md` and the author's own notes. When you change `assembly.md`, change `assembly.fr.md` too.
5. No French in a PDF, a picture, a 3D model or a file name. One exception: some scripts and their data files, in `freecad/tools/` and `engineering/`, keep their French names.
6. A file that must not be ordered goes to `archive/`. It never lies beside a good one.
7. The safety sentences have a hidden mark just above them, for example `same: dec`. If you change one, change it on every page: the script compares them.

## Change a part

1. Put the new files in `step/`, `stl/` or `drawings/`. The name is the number, then the name: `A09 Saddle.step`. **49 characters at most, and only letters, digits, spaces and `( ) _ - .`:** web shops refuse other names, a comma too. For a STEP file, run `python3 tools/step_names.py`: it writes this name inside the file too, because a workshop sees the name inside.
2. Change its row in the table of the order page.
3. Run `python3 tools/make_downloads.py`. It makes the zips and the shopping list again. It also checks the links, the files, the numbers and prices in the text, the quantities of the assembly guide, and the safety sentences. It needs Python 3 only.
4. Commit the page and the zips together.

`python3 tools/make_downloads.py --check` checks and writes nothing. GitHub runs it on each pull request, and on each push to `main` and `dev`.

**The tables of the order pages are read by this script.** Keep the names of the columns. One row is one Ref. `Qty` is a whole number and nothing else. In `Files`, the label says what the file is: `STEP`, `STL`, `drawing`, `gerber`, `parts` or `positions`. The hidden line above a table, for example `<!-- zip: 1-machining -->`, says in which zip it goes. With `links:` in place of `zip:`, the table is in no zip: options, trial parts, "choose one". The top of the script explains all the marks.

**A zip for a supplier holds only files to upload,** without folders, and the script writes their names. A text for the shop has 500 characters at most: this is the size of the box on the web page.

## Add an upgrade

1. Copy the four pages of the [Counterweight kit](upgrades/counterweight/README.md): `README.md` (is it for me?), `order.md`, `build.md`, `use.md`.
2. Give its parts two letters that nobody uses, as CW-01.
3. Add its folder to the list at the top of `tools/make_downloads.py`, and one row to [upgrades/README.md](upgrades/README.md).

## Publish a release

1. Run the script with `--check`. It must find no problem.
2. Merge `dev` into `main`, and complete the [changelog](CHANGELOG.md).
3. Create the release "HEMY v2.0 files" with all the files of `hemy-v2.0/downloads/`, and the PDF of the assembly guide. GitHub makes this PDF: tab Actions, "Build the assembly guide PDF", last run, section Artifacts.

No release for an upgrade before somebody has built it.
