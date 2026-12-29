[Home](../../../README.md) · [Wiring](../README.md) · **Source**

# Source of the wiring page

`wiring.py` holds one table with every wire, pin, length, mark, tie and fuse. It checks this table, then writes the [page](../README.md), its drawings and the [A3 PDF](../wiring-diagram.pdf). English only.

1. Change a value in the table at the top of `wiring.py`. Never edit the page or the drawings by hand.
2. Run `python3 upgrades/wiring/source/wiring.py --check`. It refuses:
   - a wire end without a known pin, or two nets on one pin;
   - a wire too thin for its current or its fuse, or cut too short;
   - a mark or a cut out of its range, or a path that does not add up to its cut;
   - a multimeter table that would not show a likely mistake: a missing wire, two swapped wires, a wire on an empty contact;
   - texts that overlap, lie over a line or leave the drawing.
3. Run it without `--check` to write everything. It needs Python 3, and `rsvg-convert` for the PDF.

| In the script | What it is |
|---|---|
| `BENCH` | marks and cuts of the wires that come out of the tubes |
| `W`, `C`, `FUSES`, `TESTS` | wires, connectors, fuses, checks with the multimeter |
| `ROWS`, `CUTS`, `page()` | the page: short tables. The PDF has the complete ones |
| `KIT_HOMING` | `False` leaves out the sensor cables of the Homing kit |
| `SAME` | a sentence that is the same on other pages: do not change it here alone |

**Shape of the wires.** `SHAPES` and `CURVES` come from the 3D models and from a calculation that is not in this folder. `SHAPES_FOR` gives the lengths used for it. If you change one of these lengths, `--check` refuses until the shapes are calculated again.
