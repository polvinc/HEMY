# Wiring diagram: source

**The kits on this diagram are designed and calculated, never built or tested.**

`wiring.py` holds one table with every wire, pin, length, tape mark, tie and fuse. It checks this table, then writes the drawings, the page and the PDF file of [upgrades/wiring/README.md](../README.md). Everything is in English only.

1. Change a value in the table at the top of `wiring.py`. Never edit the drawings or the page by hand. The marks and the cuts of the wires that come out of the tubes, and of the leads of the fuse board, are in `BENCH`. In `TIES`, only ties A to D have a letter, as in the Power kit guide. The guides give no letter to the others: they have a name.
2. Run `python3 upgrades/wiring/source/wiring.py --check`. It refuses:
   - a wire end without a known pin, or two nets on one pin;
   - a wire too thin for its current or its fuse, or cut too short;
   - a mark or a cut out of its accepted range, or a path that does not add up to its cut;
   - a multimeter table that would not show a likely mistake: a missing wire, two swapped wires, a wire on an empty contact. It cannot see a cut wire when another one joins the same two pads (braid 15 and wire 16);
   - texts that overlap, lie over a line or leave the drawing;
   - a length that is not the one of the length drawings: see below.
3. Run `python3 upgrades/wiring/source/wiring.py` to write everything. It needs Python 3 only, plus `rsvg-convert` for the PDF file.

The sentences in `SAME`, near the top of `wiring.py`, are the same on every page of the repository, and a script compares them. Do not change one of them here alone.

## The four length drawings

They show the shape of the wires inside the mount. `SHAPES` holds the outlines of the parts, read in the 3D models. `CURVES` holds the centre lines of the wires, from a separate calculation that is not in this folder. `SHAPES_FOR` gives the lengths used for it. If you change one of these lengths, the shapes must be calculated again: until then, `--check` refuses.

The third drawing is at true size, on its own sheet of the PDF. Print it at 100 %.

## Sensors of the Homing kit

`KIT_HOMING`, near the top of `wiring.py`, is `True`: the page has the drawing of the sensor cables of the Homing kit. Set it to `False` and run the script again to leave them out. It adds:

- one drawing, `wiring-homing`, and one section of the page;
- wires 41 to 46, with their pins and their multimeter table;
- the two discs of the kit on the first two length drawings;
- another label for H1 on the overview and on the main board, and another sentence at the head of the page.

The wires, the lengths and the fuses of the Power and Saddle kits stay the same.
