# How to help, and how this project is kept

*[Home](README.md)*

## You want to help

- **A mistake, a dead link, a part out of stock:** [open an issue](https://github.com/polvinc/HEMY/issues), or change the page and send a pull request.
- **You build a HEMY v2.1, a Polar Base or an upgrade:** you are among the first. Tell us what did not fit, what you measured and which step was not clear, in the [issues](https://github.com/polvinc/HEMY/issues).
- **You own a HEMY v2.0:** measure something from the [open points](hemy-v2.0/open-points.md), and tell us in the [Discussions](https://github.com/polvinc/HEMY/discussions).
- **You changed a table and you have no Python?** Send the page alone. We make the zips.

## Where does a fact live?

In one place only. Other pages link to it.

| Fact | Its page |
|---|---|
| Quantity, material, price, link, file to send | `buy.md` of the product. For v2.0, the [order pages](hemy-v2.0/order/README.md) |
| Tools, torques, steps | `build.md` of the product. For v2.0, [assembly.md](hemy-v2.0/assembly.md) |
| Pins, wires, checks with the multimeter | the wiring page: [v2.1](hemy-v2.1/wiring.md), [v2.0](hemy-v2.0/wiring.md), [upgrades](upgrades/wiring/README.md) |
| Settings of the firmware | [firmware/settings.md](firmware/settings.md) |
| What nobody has measured yet on v2.0 | [open-points.md](hemy-v2.0/open-points.md) |
| Calculations | [engineering/](engineering/README.md) |

## The rules

1. `hemy-v2.0/` is built. HEMY v2.1, the Polar Base and the upgrades are not. A page of `hemy-v2.0/` never explains an upgrade: at most one line says where they are.
2. The `README.md` of HEMY v2.1, of the Polar Base, of the upgrades and of each kit says it once, near the top, with the same sentence and the hidden mark `same: state`. NOT-TESTED is in the name of every upgrade zip, and NOT BUILT in the name of every complete 3D file that shows something nobody has built.
3. A value that was calculated says "calculated".
4. Simple words, short sentences. English in `x.md`, French beside it in `x.fr.md`. When you change one, change the other: the script compares the parts and the quantities. Some pages exist in English only, for example the settings of the firmware and the 3D models.
5. No French in a PDF, a picture, a 3D model or a file name. One exception: some scripts and their data files, in `freecad/tools/` and `engineering/`, keep their French names.
6. A file that must not be ordered goes to `archive/`. It never lies beside a good one.
7. The safety sentences have a hidden mark just above them, for example `same: dec`. If you change one, change it on every page: the script compares them.

## Change a part

1. Put the new files in `step/`, `stl/` or `drawings/`. The name is the number, then the name: `A09 Saddle.step`. **49 characters at most, and only letters, digits, spaces and `( ) _ - .`:** web shops refuse other names, a comma too. For a STEP file, run `python3 tools/step_names.py`: it writes this name inside the file too, because a workshop sees the name inside. Then run `python3 tools/step_colors.py`: it gives the part the colour of its finish, read in the table of the buying page.
2. Change its row in the table of the buying page, in both languages. Another finish? Run `step_colors.py` again.
3. Run `python3 tools/make_downloads.py`. It makes the zips and the shopping list again. It also checks the links, the files, the numbers and prices in the text, the quantities of the assembly guide, and the safety sentences. It needs Python 3 only.
4. Commit the pages and the zips together.

`python3 tools/make_downloads.py --check` checks and writes nothing. GitHub runs it on each pull request, and on each push to `main` and `dev`.

**The tables of the buying pages are read by this script,** in English. The French ones have no marks. Keep the names of the columns. One row is one Ref. `Qty` is a whole number and nothing else. In `Files`, the label says what the file is: `STEP`, `STL`, `drawing`, `gerber`, `parts` or `positions`. The hidden line above a table, for example `<!-- zip: 1-machining -->`, says in which zip it goes. With `links:` in place of `zip:`, the table is in no zip: options, trial parts, "choose one". The top of the script explains all the marks.

**A zip for a supplier holds only files to upload,** without folders, and the script writes their names. A text for the shop has 500 characters at most: this is the size of the box on the web page.

## Add an upgrade

1. Copy the four pages of the [Homing kit](upgrades/homing/README.md), in English and in French: `README` (is it for me?), `buy`, `build`, `use`.
2. Give its parts two letters that nobody uses, as HM-01.
3. Add its folder to the list at the top of `tools/make_downloads.py`, and one row to [upgrades/README.md](upgrades/README.md).

## Publish a release

1. Run the script with `--check`. It must find no problem.
2. Merge `dev` into `main`, and complete the [changelog](CHANGELOG.md).
3. Create the release "HEMY v2.0 files" with all the files of `hemy-v2.0/downloads/`, and the PDF of the assembly guide. GitHub makes this PDF: tab Actions, "Build the assembly guide PDF", last run, section Artifacts.

No release for an upgrade before somebody has built it.
