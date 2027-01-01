# Drawings and checks of the Polar Base

[Home](../../README.md) · [Polar Base](../README.md) · [Parts](PARTS.md) · **Drawings and checks**

You need this folder only to change or check the base. To build it, take the files of the [buy page](../buy.md).

All figures are calculated, none is measured. Before a telescope goes above people, let a qualified person check design and work.

<img src="../pictures/section.png" width="800" alt="Section of the base with the name of each part">

## The files

| File | What it does |
|---|---|
| [`PARTS.md`](PARTS.md) | every part: number, quantity, place |
| `params.py` | every dimension, and how the base moves. Start here |
| `model.py`, `motors.py`, `electronics_box.py`, `hood.py` | the shapes: base, motors, drawer of the board, hood of the motors |
| `export.py`, `drawings.py` | write `step/`, `stl/` and `drawings/` |
| `check_design.py` | threads, springs, stops, metal round the holes |
| `check_collision.py LAT AZ` | base alone: does any part touch another? |
| `check_motors.py LAT AZ` | the same with motors, hood and electronics, room to the telescope, and that nothing hangs below the top of the tripod |
| `check_envelope.py LAT AZ [motors]` | room to the turning mount and to the flange of the Power kit |
| `calc.py`, `calc_motors.py` | forces, torque of wheels and motors, accident |
| `realistic.py` | play and stiffness of 20 000 bases, each with other clearances |
| `mass.py [motors]` | mass and size |
| `fe_study.py` | finite elements, solved with CalculiX |
| `riser_study.py FOLDER` | what the four columns and the riser plate cost in stiffness |
| `box_tools.py`, `sheet.py` | helpers |

## Run the checks

Python 3.12, build123d 0.13.0, numpy. A few seconds a line, half a minute with the motors:

```bash
python check_design.py
python calc.py
python calc_motors.py
python mass.py motors
python electronics_box.py
python check_collision.py 48 -6.5
python check_motors.py 60.5 0
```

After a change: the same at 30.5, 40, 48 and 60.5° and at both ends of the azimuth, then `export.py`, `drawings.py`, `tools/step_names.py`, `tools/step_colors.py` and `tools/make_downloads.py`. The [FreeCAD](../../freecad/README.md) and [SolidCraft](../../solidcraft/README.md) files do not follow.

## Results of 30 December 2026

| Check | Result |
|---|---|
| Threads, springs, stops, edges, metal round every upright hole and every slot | all good |
| Altitude bar: metal between the threads, and the thread M6 in an accident | 1.3 mm at least; it holds 6 times the pull |
| Overlaps, base by hand: 30.5, 48 and 60.5°, azimuth at one end | none |
| Overlaps, with motors, hood, crowns, scale and electronics: 30.5, 36.1, 48, 52.5 and 60.5°, azimuth in the middle or at an end | none |
| Cover and drawer with board, plugs and cables | all good |
| Hood beyond the face of the saddle, HEMY v2.1 | 0.4 mm at 30.5°, 4.4 at 48°, 14.6 at 57°, 19.0 at 60.5° |
| The same, HEMY v2.0 | 8.9 mm at 30.5°, 12.9 at 48°, 23.1 at 57°, 27.5 at 60.5° |
| Lowest point, with motors and electronics | the riser plate, on the tripod: any head passes |
| Lowest point by hand | the azimuth wheel, 1.7 mm below the tripod plate, 66 mm from the azimuth axis: a head 130 mm across at most |
| Counter nut and its clip, also when the clip leans by 15° | nothing touches: 0.5 mm to the lock nut at one end of the azimuth, 0.6 to the yoke |
| Mass | by hand 1.11 kg. With motors, columns, hood, printed cover and drawer 2.17 kg, plus the board and its cables. The base then stands 41.2 mm higher |

### Loads

Worst of five telescopes, 6 to 15 kg, in all positions, up to the largest weight of each latitude, with a gust of 7 N·m: wind of 55 to 65 km/h on a refractor of 100 to 130 mm. Calculated with the saddle of v2.0. Same loads under v2.1, whose weight table already adds 1 cm to the distance; the counterweight lowers them.

| | 30° | 48° | 60° | Limit |
|---|---|---|---|---|
| Pull in the threaded rod, N | 354 | 300 | 254 | springs: 503 |
| Push in the threaded rod, N | 156 | 352 | 443 | |
| Altitude wheel, N·m | 0.51 to 0.62 | 0.62 to 0.74 | 0.67 to 0.80 | |
| Altitude motor at 1.2 A: reserve | 1.4 to 1.8 | 1.2 to 1.5 | 1.1 to 1.4 | 1.0: it stalls |

- **Altitude motor and grease:** at 30 N on the cord of the [checks](../build.md#checks-before-the-telescope), the heaviest telescope and a gust leave a reserve of 1.04 at 48° and 0.96 at 60°: above 50°, set 1.35 A, which gives 1.08 at 60° (calculated). A motor that stalls here only loses its steps: the thread holds the telescope. Measure it on the first base.
- **Azimuth wheel:** 0.37 to 0.63 N·m, by the friction of the PTFE sheet, with 0.1 for the counter nut. Motor at 1.0 A: reserve 2.0 to 1.2. More than 30 N on a cord round the wheel: look for the reason.
- **By hand on the crowns, motors in place without current:** 22 to 34 N in altitude without wind, depending on the grease (calculated), 34 at most in azimuth: the push of one finger. One push moves the altitude by about 0.15°, the azimuth by 0.25°.
- **Gust without any friction in the sheet:** 161 N in the azimuth screw. Its springs hold 667.
- **A motor runs into a stop:** 148 MPa in the rod (limit 340), 511 MPa in one hold-down screw with 1.0 A in azimuth, 564 with 1.1 A (limit 640). Never set more than 1.35 A in altitude, 1.1 A in azimuth.
- **Thin nut PL-H21:** it carries the springs only, 503 N, never the telescope: the wheel does, on 17 mm of thread. Its own thread would shear at 3220 N, the thinnest nut allowed and both chamfers left out: 6.4 times more.
- **Accident, 200 N at the end of the tube (150 N·m):** 118 MPa in the rod, 534 MPa in the neck of a pivot screw (limit 1080, class 12.9).

### Stiffness and play

| `realistic.py`, at 48° | 5 % | middle | 95 % |
|---|---|---|---|
| Altitude, mount with eight screws, N·m/rad | 33 800 | 35 800 | 37 300 |
| To the side, eight screws | 43 700 | 51 400 | 56 600 |
| To the side, flange of v2.0, six screws | 28 300 | 31 300 | 33 100 |
| Azimuth, lost when the wheel turns back, arcmin | 7 | 11 | 15 |
| The same without the counter nut | 11 | 15 | 20 |
| Aim, 13.4 kg at 20 cm on one side, six screws, arcmin | 2.9 | 3.1 | 3.4 |

**The counter nut of the azimuth.** Two springs, one inside the other, push it away from the barrel nut with 60 to 150 N, set by hand. They are stiff on purpose, 8 N for 1 µm: the friction of the plate, 265 to 550 N in the screw, is larger than their force, so they give way a little when the wheel turns back. That costs 1.5 to 4 arcmin, against 4 to 11 for the free thread. More force would take that away too, but the motor would stall: 600 N ask for 1.2 N·m at the wheel. The rest, 4 to 10 arcmin, is the metal that bends. The clip needs its third set screw: without it, the nut could turn by 2 to 4° in its pocket, 100 to 200 N more one way than the other.

**On its four columns, with the motors** (`riser_study.py`, 48°): 1 N·m moves the aim by 6.3″ in altitude and 4.9″ to the side, against 5.8″ and 4.0″ on the tripod itself. A simplified study: the columns are glued to the plates.

**Finite elements,** run again on 29 December 2026 with today's plates (`fe_study.py`, 48°). In use, telescope of 10.7 kg at 20 cm and gust: 106 MPa at most, in PL-B02; about 127 with the 13.4 kg allowed since January 2027 (in proportion to the moment, not run again). With 70 N·m, 1.4 times the largest moment in use: 228 MPa at one point of PL-B01. Limit of the alloy: 240. In this study PL-B01 lies on the tripod head. On the four columns, 70 N·m give at most 112 MPa in a column and 31 in the riser plate (`riser_study.py`).

## What we assume

- Friction: threads 0.11 to 0.19, PTFE sheet 0.05 to 0.13.
- Each thread, bearing, cone and bush gives way by 1 µm for 60 to 250 N.
- Tripod rigid, faces of the flange rubbed flat, screws at the torque of the [build guide](../build.md).
- Motors of 0.45 N·m at 1.5 A (data of the seller).
- Alloy 6061-T6, rod counted as class 4.8 (the list buys class 8.8).
- Sizes of the L bracket, of the plugs and of the switch: marked "assumed", `[M]` or `[H]` in the scripts. **Measure yours before you make or print the parts round them.**

## If you change a part

- Aluminium 6061, ISO 2768-m, no tight fit, no glue. Clamps and springs take out the play.
- Metric coarse threads, in 14 mm of metal at most. Only PL-B01 and PL-B08 have a thread 3/8-16 UNC.
- Pockets on one face only, inside corners of 0.75 mm or more.
- **No plain hole of the size of a tap drill:** a shop can take 6.8 mm for a thread M8.
- The two threads M5 of PL-B05 are made at home, never deeper than 7 mm.
- Buy a part before you machine the hole for it.
