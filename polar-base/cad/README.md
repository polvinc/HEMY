# Drawings and checks of the Polar Base

[Home](../../README.md) · [Polar Base](../README.md) · [Parts](PARTS.md) · **Drawings and checks**

You need this folder only to change or check the base. To build it, take the files of the [buy page](../buy.md).

All figures are calculated, none is measured. Before a telescope goes above people, let a qualified person check design and work.

<img src="../pictures/section.png" width="800" alt="Section of the base as it was before 1 January 2027, with the name of each part">

*This section still shows the base as it was before 1 January 2027.*

## The files

| File | What it does |
|---|---|
| [`PARTS.md`](PARTS.md) | every part: number, quantity, place |
| `params.py` | every dimension, and how the base moves. Start here |
| `model.py`, `motors.py`, `electronics_box.py`, `sensors.py`, `hood.py` | the shapes: base, motors, box of the board, home sensors with their flags, hood of the motors |
| `export.py`, `drawings.py` | write `step/`, `stl/` and `drawings/` |
| `check_design.py` | threads, springs, stops, metal round the holes |
| `check_collision.py LAT AZ` | base alone: does any part touch another? |
| `check_motors.py LAT AZ` | the same with motors, hood and electronics, room to the telescope, and that nothing hangs below the top of the tripod |
| `check_envelope.py LAT AZ [motors]` | room to the turning mount and to the flange of the Power kit |
| `calc.py`, `calc_motors.py` | forces, torque of wheels and motors, accident |
| `realistic.py` | play and stiffness of 20 000 bases, each with other clearances |
| `mass.py [motors]` | mass and size |
| `fe_study.py` | finite elements, solved with CalculiX |
| `box_tools.py`, `sheet.py` | helpers |

## Run the checks

Python 3.12, build123d 0.13.0, numpy. A few seconds a line, half a minute with the motors:

```bash
python check_design.py
python calc.py
python calc_motors.py
python mass.py motors
python electronics_box.py
python sensors.py
python check_collision.py 48 -6.5
python check_motors.py 60.5 0
```

After a change: the same at 30.5, 40, 48 and 60.5° and at both ends of the azimuth, then `export.py`, `drawings.py`, `tools/step_names.py`, `tools/step_colors.py` and `tools/make_downloads.py`. The [FreeCAD](../../freecad/README.md) and [SolidCraft](../../solidcraft/README.md) files do not follow.

## Results of 1 January 2027

New shape: one tripod plate in one piece, a needle bearing under the azimuth plate, an altitude wheel of 80 teeth, the electronics on the east cheek, no riser plate and no spacers.

| Check | Result |
|---|---|
| Threads, springs, stops, edges, metal round every upright hole and every slot | all good |
| Altitude bar: metal between the threads, and the thread M6 in an accident | 1.3 mm at least; it holds 5.9 times the pull |
| Overlaps, with motors, hood, crowns, scale, electronics box and sensors: 99 positions, 30.5 to 60.5°, azimuth from stop to stop | none |
| Ways in of the two motors, the hood, the box and the altitude flag, as in the [build guide](../build.md) | free. The tongue of the hood must be pushed out, by a few mm |
| Box and cover with board, plugs and cables | all good |
| Base beyond the face of the saddle, HEMY v2.1 | 8.2 mm at 30.5°, 6.5 at 48°, 10.5 at 52.5°, 15.3 at 57°, 19.1 at 60.5°: the electronics box |
| The same, HEMY v2.0 | 16.7 mm at 30.5°, 15.0 at 48°, 19.0 at 52.5°, 23.8 at 57°, 27.6 at 60.5° |
| Room to the turning mount | 5.0 mm at least |
| Lowest point, with or without motors | the tripod plate, on the tripod: any head passes. The lowest other part is 1.6 mm higher, the tip of a rod 13 |
| Counter nut and its clip | nothing touches: 1.3 mm to the lock nut at one end of the azimuth |
| Mass | by hand 1.69 kg. With motors, hood, printed box and sensors 2.48 kg, plus the board and its cables. Flange of the mount 73.1 mm above the tripod at 48° |

### Loads

Worst of five telescopes, 6 to 15 kg, in all positions, up to the largest weight of each latitude, with a gust of 7 N·m: wind of 55 to 65 km/h on a refractor of 100 to 130 mm. Calculated with the saddle of v2.0. Same loads under v2.1, whose weight table already adds 1 cm to the distance; the counterweight lowers them.

| | 30° | 48° | 60° | Limit |
|---|---|---|---|---|
| Pull in the threaded rod, N | 358 | 303 | 256 | springs: 503 |
| Push in the threaded rod, N | 153 | 348 | 440 | |
| Altitude wheel, N·m, friction of the thread 0.12 to 0.15 | 0.51 to 0.62 | 0.61 to 0.74 | 0.66 to 0.80 | |
| Altitude motor at 1.35 A: reserve | 2.2 to 2.7 | 1.8 to 2.2 | 1.7 to 2.0 | 1.0: it stalls |

- **Hold-down:** 852 N on each of three screws, 5 flats after the first touch; half a flat more or less gives 773 to 929 N. At least 90 % of the needle bearing stays pressed, 2.5 MPa at most. The plate would lift at 96 N·m.
- **Friction that holds the azimuth:** 4.5 / 6.7 / 9.1 N·m (5 % / middle / 95 %). A gust of 7 N·m moves the aim by 0 / 1 / 15 arcsec: the screw takes the rest.
- **Azimuth wheel:** 0.26 to 0.35 N·m, with 0.1 for the counter nut. Motor at 1.0 A: reserve 2.9 to 2.2, and 1.3 if the cord of the [checks](../build.md#checks-before-the-telescope) asks for 30 N.
- **Gust without any friction in the plate:** 114 N in the azimuth screw. Its springs hold 667.
- **A motor runs into a stop:** 225 MPa in the rod (limit 340). In azimuth, one hold-down screw bends under 748 MPa with 1.0 A and 825 with 1.1 A (limit 940 for class 10.9, 1080 for 12.9; class 8.8, 640, would bend for good). Never set more than 1.35 A in altitude, 1.1 A in azimuth.
- **Thin nut PL-H21:** it carries the springs only, 503 N, never the telescope: the wheel does, on 17 mm of thread. Its own thread would shear at 3220 N, the thinnest nut allowed and both chamfers left out: 6.4 times more.
- **Accident, 200 N at the end of the tube (150 N·m):** 121 MPa in the rod, 561 MPa in the neck of a pivot screw (limit 1080, class 12.9).

### Stiffness and play

| `realistic.py`, at 48° | 5 % | middle | 95 % |
|---|---|---|---|
| Altitude, mount with eight screws, N·m/rad | 33 400 | 35 500 | 37 100 |
| To the side, eight screws | 47 000 | 55 900 | 62 500 |
| To the side, flange of v2.0, six screws | 31 500 | 35 300 | 37 800 |
| Azimuth, lost when the wheel turns back, arcmin | 1.7 | 2.5 | 3.3 |
| The same without the counter nut | 5.0 | 7.5 | 10.0 |
| Smallest jump of the azimuth, arcmin | 0.05 | 0.12 | 0.20 |
| Aim, 13.4 kg at 20 cm on one side, six screws, arcmin | 2.5 | 2.7 | 3.0 |

Motors or not, the base stands on the same plate: the stiffness is the same.

**The counter nut of the azimuth.** Two springs, one inside the other, push it away from the barrel nut with 60 to 150 N, set by hand. The friction of the plate now puts only 96 to 171 N in the screw: the springs hold, and give way by 0.5 arcmin at most when the wheel turns back. The rest, 1.1 to 2.1 arcmin, is the metal that bends. The clip needs its third set screw: without it, the nut could turn by 2 to 4° in its pocket, 100 to 200 N more one way than the other.

**Finite elements** (`fe_study.py`, 30 and 48°). With 70 N·m, 1.4 times the largest moment in use: 139 MPa at most in the plates, in the cheeks. Limit of the alloy: 240. The study has simplified pins at the pivots: 184 MPa at one point of them. PL-B01 lies on the tripod head in this study.

## What we assume

- Friction: threads 0.11 to 0.19, PTFE discs and needle bearing together 0.06 to 0.12.
- Each thread, bearing, cone and bush gives way by 1 µm for 60 to 250 N.
- Tripod rigid, faces of the flange rubbed flat, screws at the torque of the [build guide](../build.md).
- Motors of 0.45 N·m at 1.5 A (data of the seller).
- Alloy 6061-T6, rod counted as class 4.8 (the list buys class 8.8).
- Sizes of the L bracket, of the plugs and of the switch: marked "assumed", `[M]` or `[H]` in the scripts. **Measure yours before you make or print the parts round them.**

## If you change a part

- Aluminium 6061, ISO 2768-m, no tight fit, no glue. Clamps and springs take out the play.
- Metric coarse threads, in 14 mm of metal at most. Only PL-B01 has a thread 3/8-16 UNC, 15 mm long.
- Pockets on one face only, inside corners of 0.75 mm or more.
- **No plain hole of the size of a tap drill:** a shop can take 6.8 mm for a thread M8.
- The two threads M5 of PL-B05 are made at home, never deeper than 7 mm.
- Buy a part before you machine the hole for it.
