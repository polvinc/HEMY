# Order 1 of 4: machined parts

[Before you order](README.md) · **1. Machining** · [2. Printing](2-printing.md) · [3. Boards](3-boards.md) · [4. Shops](4-shopping.md)

**12 models, 16 pieces, about $313.** Aluminium 6061-T6. **[Download the zip](../downloads/HEMY-v2.0_1-machining.zip?raw=true)**

Any CNC machining service will do. The prices are the author's estimates for [jlccnc.com](https://jlccnc.com/), from March to June 2025, without shipping or tax.

## Do this

1. Download the zip and unpack it: 12 STEP files and 2 PDF drawings.
2. Upload the files, not the zip. JLCCNC takes 10 files at a time: first A01 to A08, then A09 to A12 with the two drawings.
3. Choose **aluminium 6061-T6**. At JLCCNC it is the default, under the name `Aluminum 6061`. For the finish, take what you like: the project asks for none. Anodising: the plain one, not *Hardcoat*, whose layer is thicker. JLC's dark gray comes out light.
4. Type the quantities. `QTY2` in the name of a file means 2 pieces: **2 for A07, A08, A10 and A12**, 1 for the others.
5. For **A09** and **A11**, set *Threads* to *Yes* and check that the PDF drawing is attached. Only the drawings show the threads, and the choices on the web page count more than the drawing.
6. Copy the [remark](#remark-for-each-part) of each part into its box `CNC Remark`.
7. Before you pay, check: 12 lines, 16 pieces.

## Parts to order

<!-- zip: 1-machining -->
| | Ref | Qty | Part | Material | Size, mm | Each | Files |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <img src="../pictures/parts/A01.png" width="110" alt="Main frame A"> | A01 | 1 | Main frame A | 6061-T6 | 100 x 100 x 9 | $19 | [STEP](../step/A01%20Main%20frame%20A.step?raw=true) |
| <img src="../pictures/parts/A02.png" width="110" alt="Main frame B"> | A02 | 1 | Main frame B | 6061-T6 | 120 x 100 x 9 | $21 | [STEP](../step/A02%20Main%20frame%20B.step?raw=true) |
| <img src="../pictures/parts/A03.png" width="110" alt="Lateral plate A"> | A03 | 1 | Lateral plate A | 6061-T6 | 122 x 106 x 3 | $10 | [STEP](../step/A03%20Lateral%20plate%20A.step?raw=true) |
| <img src="../pictures/parts/A04.png" width="110" alt="Lateral plate B"> | A04 | 1 | Lateral plate B | 6061-T6 | 122 x 106 x 3 | $10 | [STEP](../step/A04%20Lateral%20plate%20B.step?raw=true) |
| <img src="../pictures/parts/A05.png" width="110" alt="Top plate"> | A05 | 1 | Top plate | 6061-T6 | 100 x 100 x 3 | $10 | [STEP](../step/A05%20Top%20plate.step?raw=true) |
| <img src="../pictures/parts/A06.png" width="110" alt="Bottom plate"> | A06 | 1 | Bottom plate | 6061-T6 | 114 x 100 x 2 | $10 | [STEP](../step/A06%20Bottom%20plate.step?raw=true) |
| <img src="../pictures/parts/A07.png" width="110" alt="Brake support"> | A07 | **2** | Brake support | 6061-T6 | 31 x 31 x 5 | $10 | [STEP](../step/A07%20Brake%20support.step?raw=true) |
| <img src="../pictures/parts/A08.png" width="110" alt="Motor support"> | A08 | **2** | Motor support | 6061-T6 | 59 x 58 x 5 | $17 | [STEP](../step/A08%20Motor%20support.step?raw=true) |
| <img src="../pictures/parts/A09.png" width="110" alt="Saddle"> | A09 | 1 | Saddle | 6061-T6 | 100 x 100 x 31 | $54 | [STEP](../step/A09%20Saddle.step?raw=true), [drawing](../drawings/A09%20Saddle.pdf) |
| <img src="../pictures/parts/A10.png" width="110" alt="Saddle clamp"> | A10 | **2** | Saddle clamp | 6061-T6 | 34 x 23 x 23 | $17 | [STEP](../step/A10%20Saddle%20clamp.step?raw=true) |
| <img src="../pictures/parts/A11.png" width="110" alt="Output flange"> | A11 | 1 | Output flange | 6061-T6 | 67 x 64 x 19 | $31 | [STEP](../step/A11%20Output%20flange.step?raw=true), [drawing](../drawings/A11%20Output%20flange.pdf) |
| <img src="../pictures/parts/A12.png" width="110" alt="Main pulley 70 teeth"> | A12 | **2** | Main pulley 70 teeth | 6061-T6 | 44 x 44 x 9 | $30 | [STEP](../step/A12%20Main%20pulley%2070%20teeth.step?raw=true) |

**New on 30 December 2026: A01, A02, A11 and A12,** after the [remarks of a builder](https://github.com/polvinc/HEMY/discussions/59). Relief in the seats of the corner cubes, square end for the pocket of the board PCB08, round edges in the pulley. No more filing. They take the place of the old ones. Nobody has machined them in this shape yet.

> [!WARNING]
> **Never print these parts in plastic.** They carry the load. A09 holds the telescope, and A11 holds the whole mount.

## Remark for each part

The screw holes of the STEP files have the exact size of the screw. These remarks ask for larger holes, so that the screws go in. Each one is short enough for the box `CNC Remark` of JLCCNC, which takes 500 characters.

<!-- remarks: 1-machining -->
| Ref | Copy this into the remark of the part |
|---|---|
| A01 | Please open these plain holes, the file shows them at the size of the screw: 10 holes from 3.0 to 3.2 mm, 6 holes from 4.0 to 4.3 mm. Another part must go by hand into the 80.5 mm seat. The 3 mm relief in the inside corners of the square seats is wanted: a cube with sharp corners sits there. Break sharp edges, no burrs. |
| A02 | Please open these plain holes, the file shows them at the size of the screw: 10 holes from 3.0 to 3.2 mm, 6 holes from 4.0 to 4.3 mm. Another part must go by hand into the 80.5 mm seat. The 3 mm relief in the inside corners of the square seats is wanted: a cube with sharp corners sits there. Break sharp edges, no burrs. |
| A03 | Please open these plain holes, the file shows them at the size of the screw: 4 holes from 5.0 to 5.3 mm (no thread), 3 holes from 4.0 to 4.3 mm, 1 hole from 3.0 to 3.2 mm. Break sharp edges, no burrs. |
| A04 | Please open these plain holes, the file shows them at the size of the screw: 3 holes from 4.0 to 4.3 mm, 1 hole from 3.0 to 3.2 mm. Break sharp edges, no burrs. |
| A05 | Please open these plain holes, the file shows them at the size of the screw: 4 holes from 3.0 to 3.2 mm, 4 holes from 4.0 to 4.3 mm. Break sharp edges, no burrs. |
| A06 | Please open these plain holes, the file shows them at the size of the screw: 2 holes from 3.0 to 3.2 mm, 2 holes from 4.0 to 4.3 mm. Break sharp edges, no burrs. |
| A07 | Please open these plain holes, the file shows them at the size of the screw: 3 holes from 2.0 to 2.2 mm, 5 holes from 3.0 to 3.2 mm. Another part must go by hand into the 16 mm seat. Break sharp edges, no burrs. |
| A08 | Please open these plain holes, the file shows them at the size of the screw: 4 holes from 3.0 to 3.2 mm. Break sharp edges, no burrs. |
| A09 | 13 threads: follow the PDF drawing, the STEP file shows them as plain holes. Please open 11 plain holes from 3.0 to 3.2 mm: this remark replaces the drawing here. Do not touch the holes of 2.5, 4.2 and 5.0 mm. Another part must go by hand into the two 23.1 mm bores. Break sharp edges, no burrs. |
| A10 | Please open 1 hole from 6.0 to 6.4 mm (no thread), the file shows it at the size of the screw. Break sharp edges, no burrs. |
| A11 | 10 threads: follow the PDF drawing, the STEP file shows them as plain holes. Please open 12 plain holes from 3.0 to 3.2 mm: this remark replaces the drawing here. Do not touch the holes of 2.5 and 4.2 mm. Break sharp edges, no burrs. |
| A12 | GT2 belt teeth, 2 mm pitch: please confirm that you can cut them. No hole to open. Another part must go by hand into the 25.1 mm bore. The R0.5 on both edges of the 19 mm centre hole is wanted: cables pass there. Break sharp edges, no burrs. |

**Another workshop, by e-mail?** Send the 14 files, and copy the whole table into your message. Begin it with: "Aluminium 6061-T6. 2 pieces of A07, A08, A10 and A12. 1 piece of each other part."

## When it arrives

1. Count 16 pieces, and write the Ref on each bag.
2. Look at the threads: A09 has 8 M5, 2 M6 and 3 M3. A11 has 8 M5 and 2 M3.
3. Try one screw of each size in the plain holes. The shop may have followed the file and not the text. Then open the tight holes with a drill: 2.2 mm (M2), 3.2 mm (M3), 4.3 mm (M4), 5.3 mm (M5), 6.4 mm (M6, only the clamps A10). **Never drill a threaded hole.**
4. Try by hand: a clamp A10 in A09, the M6 screw of a knob C20 in A10, a bearing C05 in A07, a reducer C06 in A01 and in A02.

## Options

**A top plate without antenna openings,** in place of A05. Never both. Price not known.

<!-- links: 1-machining -->
| | Ref | Qty | Part | Material | Size, mm | Files |
|---|---|---|---|---|---|---|
| <img src="../pictures/parts/A05b.png" width="110" alt="Top plate without antennas"> | A05b | 1 | Top plate without antennas | 6061-T6 | 100 x 100 x 3 | [STEP](../step/A05b%20Top%20plate%20without%20antennas.step?raw=true) |

It is not in the zip. Its remark is the one of A05, with **2** holes from 3.0 to 3.2 mm in place of 4.

**A coupling for the brake shaft, A13.** You do not need it, and it has not been tested: see [Brake shaft and coupling](4-shopping.md#brake-shaft-and-coupling). Not in the zip: [STEP](../step/A13%20Brake%20shaft%20coupling.step?raw=true). Price not known.

## Details

- **What is what.** RA is the axis that follows the sky, DEC the one that chooses the target. A01 is the RA side, A02 the DEC side. A03 has the holes of the viewfinder, A04 is on the side of the brake. A07 holds the brake, A08 the motors. A11 goes under the mount.
- **Alloy.** 6061-T6, confirmed by the author. The calculations of this project use it too.
- **Colours of the author's mount.** Grey: main frames, pulleys. Black: lateral plates, saddle. Red: top and bottom plates, output flange, clamps. Green: brake and motor supports. The STEP files show about the same colours, to give you an idea. Three are different: A07, A08 and A12 are red, because [HEMY v2.1](../../hemy-v2.1/buy.md#metal) orders them in red.
- **Saddle.** Some photos show an older one, with 6 screw holes for the reducer in place of 11.
- **Names on the 2025 drawing.** A09 is "Dovetail", A10 "Dovetail Fix", A11 "Output DC base".
- **The whole mount in one file:** [STEP, zipped](../step/HEMY%20v2.0%20mount%20complete.step.zip?raw=true).

Next: [Order 2 of 4: printed parts](2-printing.md)
