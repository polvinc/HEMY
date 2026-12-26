# HEMY Polar Base Light: CAD sources

> [!IMPORTANT]
> **Designed and calculated only, never built or tested.** This base carries a telescope above people and equipment. A qualified person must check the load-bearing design before anybody makes it or uses it.

These files make every part, the STEP and STL files, and the drawings. You need them only to change something. To build the base, take the files of the [order page](../order.md).

| File | What it is |
|---|---|
| [`PARTS.md`](PARTS.md) | Every part with its number, quantity and place, and the old numbers |
| `params.py` | Every dimension, and the kinematics. Its first lines explain the frames and the rules for the parts |
| `model.py` | The shape of all parts, and the assembly at any latitude and azimuth |
| `calc.py` | Loads of the mount, force in the threaded rod, pivot, azimuth plate, torque of the wheels, accident, side test of the guide |
| `check_design.py` | Threads, stops, springs, distances to an edge. Stops with an error if one is wrong |
| `check_collision.py LAT AZ [ROD]` | Volume shared by two parts, for one position |
| `check_envelope.py LAT AZ [motors]` | Parts that come too close to the turning mount, to the knobs of its saddle or to the Power kit |
| `motors.py` | The motor kit: shape of all parts, and their place on the base |
| `controller_box.py` | The box of the controller board |
| `check_motors.py LAT AZ [ROD]` | The motor kit on the base: overlaps, room for the telescope |
| `calc_motors.py` | Torque in hand, speed, and what happens when a motor runs into a stop |
| `fe_study.py` | The finite element study of the stiffness: writes the model and its loads, reads the results. The program that solves it is named in its first lines |
| `presentation/` | Text and script of the [presentation in pictures](../presentation.pdf): `python3 presentation/make.py` |
| `mass.py` | Mass and size. `mass.py motors`: with the motor kit |
| `export.py` | Writes `step/` and `stl/` |
| `drawings.py`, `sheet.py` | Writes `drawings/`. `sheet.py` is the drawing engine of the Polar Base |

Python 3.12 with build123d 0.13.0 and numpy. After a change, in this order:

```bash
for f in "check_design.py" "check_collision.py 20 6.5" "check_collision.py 48 -6.5" "check_collision.py 50.9 6.5" "check_collision.py 65 0" "check_envelope.py 20 6.5" "check_envelope.py 48 -6.5" "check_envelope.py 65 0" "check_motors.py 20 -6.5" "check_motors.py 40 0" "check_motors.py 48 0" "check_motors.py 50.9 6.5" "check_motors.py 65 6.5" "calc.py" "calc_motors.py" "mass.py" "export.py" "drawings.py"; do sh -c "python $f" || break; done
cd ../../.. && python3 tools/step_names.py && python3 tools/make_downloads.py && python3 tools/make_downloads.py --check
```

**The drawings are the third issue.** Change the issue in `sheet.py` when a sheet changes. All six machined parts have another shape than in the first and second issue, and the same numbers. Old files and old parts do not fit: [old and new numbers](PARTS.md#old-number-new-number).

**Some cuts are made at home,** so they are not in the STEP files of the parts: the saw cut and the M4 clamp hole of PL-B01, and the two M5 threads of PL-B05 for the motor. The two complete bases show them.

## The rules behind the shapes

The machined parts follow the [published rules](https://jlccnc.com/help/article/special-deal-design-guidelines) of the low-price offer of JLCCNC, read on 25 December 2026. If you change a part, keep them:

- aluminium 6061, tolerance ISO 2768-m, no tight fit. Bearings and rings are glued or clamped;
- 100 × 90 × 55 mm at most with holes in the sides, 200 × 200 × 15 mm without;
- coarse metric threads only, never in a part thicker than 14 mm;
- pockets on one face only, inside corners of 0.75 mm or more;
- **no plain hole with the size of a tap drill:** the shop reads the threads from the hole size. A plain 6.8 mm hole would become M8. One size is close to it: the hole of 10.1 mm for the bushes in PL-B03, beside the tap drill of M12 (10.2). After the upload, the shop must show no thread there.

And our own rule: **buy a part before you machine it.** Wheels, nuts, bearings, rings and motor brackets are bought.

## The numbers

Calculated in December 2026. Nothing is measured.

| Stiffness at the flange, N·m/rad | In altitude | To the side | Twist |
|---|---|---|---|
| Flange of v2.0, 20° | 39 000 | 35 000 | |
| Flange of v2.0, 48° | 45 000 | 39 000 | 76 000 |
| Flange of v2.0, 65° | 49 000 | 41 000 | |
| Flange of the Power kit with its two rim screws PL-H35, 48° | 47 000 | 79 000 | 88 000 |

Finite elements, linear, tripod held. PL-B02 rests only on its tape, and the mount touches only round its screws. Threads, needle bearings and the real contact of the cones are not in it: they make the base softer, and we did not calculate by how much. Another finite element program gave 43 000 and 34 000 with the flange of v2.0 at 48°, and 45 000 and 66 000 with the other one. Our goal was 50 000 in each direction. The contact of the flange matters most: rub the faces flat. To do this study again: `fe_study.py`.

| With a moment of 70 N·m on the flange, worst of 20, 48 and 65° | Highest stress, MPa | Limit |
|---|---|---|
| Tilt plate PL-B04, 6061-T6 | 96 | 276, or 240 for the lowest quality allowed |
| Cheeks PL-B03 | 125 | the same |
| Azimuth plate PL-B02 | 102 | the same |
| Tripod plate PL-B01 | 170, and 263 at one point: the edge of the window, where the model holds the plate | the same |
| Cone screws | 223, rough: the model has a glued pin in place of the cone | A2 stainless: 210 for the lowest class, 450 for A2-70. PL-H07 in 45H: far above |

| Latitude | Force in the rod with a gust, N (+ = pushed) | Springs 503 N / largest pull | Altitude wheel, N·m | One turn of the wheel |
|---|---|---|---|---|
| 20° | −329 to +68 | 1.5 | 0.47 to 0.57 | 53 arcmin |
| 35° | −302 to +177 | 1.7 | 0.52 to 0.64 | 48 |
| 43° | −284 to +246 | 1.8 | 0.56 to 0.68 | 47 |
| 48° | −266 to +297 | 1.9 | 0.59 to 0.72 | 46 |
| 65° | −207 to +398 | 2.4 | 0.65 to 0.78 | 43 |

Each line is the worst of four telescopes, from 6 to 13 kg. Nearer to the equator, the heavy ones are lighter, as in the [table of the mount](../../../mount/order/README.md#how-much-it-can-carry): 10.7 kg at 20 cm from 48° on, 8.7 kg at 35°, 7.5 kg at 20°; 13 kg at 12 cm from 43° on, 12.1 kg at 35°, 10.5 kg at 20°. The torque of the wheel is for a friction of 0.12 and of 0.15 in the thread. While the wheel turns, the friction of the pivot adds to the pull: the springs then hold 1.3 times the largest one at 20°, and more further north.

The springs must be stronger than the largest pull. Else the wheel lifts from its bearing in a gust, and comes back after it.

**The rod in the bar.** The wheel turns two nuts on the rod, and tries to turn the rod with them. If the nut under the bar and the thread lock both failed, the rod could screw itself down out of the bar, and the altitude would move as if nothing were wrong. The self-locking nut on top of the bar stops that. It must be tight against the bar, about 4 N·m: a nut that only touches turns with the rod. The length of a rod (87, 104 or 124 mm) counts from the top face of the bar down. The rod is sawn 9 mm longer (`ROD_TOP`). This nut does not help if the rod breaks.

**The altitude pivot.** The six springs on the shaft PL-H34 press each cone into the plate with 2175 N. The largest load on one cone is 714 N, with weight and gust. The cone touches all round up to 1088 N, and comes off its seat at 2175 N. The shaft closes this force inside itself, so the cheeks are not pushed apart. It has 108 MPa from the springs. It is stainless A2-70: 450. The cones rub with 2.2 to 3.2 N·m. Beside the seat, the tilt plate has only 1.5 mm of metal: about 123 MPa there in a gust, a rough figure. In the accident of 150 N·m to the side, one cone gets 2609 to 2712 N, more than the springs hold: the cone lifts, the edge of the seat gives way, then the shaft carries the plate.

**The azimuth plate.** Three hold-down screws of 801 N each press PL-B02 on four pieces of tape, 1034 mm² in all. For stiff plates the whole tape stays pressed, with 3.7 MPa at most. How much the plate bends is not calculated: the table gives both cases.

| Friction of the tape | The plate holds | Azimuth wheel | Force in the azimuth screw |
|---|---|---|---|
| 0.06 | 11 N·m, 15 if the plate is bent | 0.31 to 0.37 N·m | 304 to 388 N |
| 0.08 | 15, 20 if bent | 0.37 to 0.46 | 391 to 503 |
| 0.12 | 23, 30 if bent | 0.50 to 0.62 | 564 to 732 |

Our design gust is 7 N·m, about a wind of 55 to 65 km/h on a refractor of 100 to 130 mm. If the tape had no friction at all, the gust would give 161 N in the azimuth screw, and its springs hold 667. So the friction no longer holds the aim. But it decides how hard the wheel is, and if the azimuth motor is strong enough: [measure it](../build.md#measure-both-wheels).

The plate starts to lift on its springs at a moment of 76 N·m toward the pole. The telescope can already give a part of it, so 64 to 69 N·m are left for a push.

**Side test of the [guide](../build.md#first-checks-and-load-test).** A weight hangs 0.6 m from the azimuth axis, measured horizontally, on a bar that goes through to the other side. The gauge is on the free end, 300 mm from the pivot: that end carries nothing, so it does not bend.

| Weight and side | Moment | Movement at the gauge, for 43 000 / 34 000 / 30 000 N·m/rad |
|---|---|---|
| 7.6 kg, east or west | 45 N·m | 0.31 / 0.39 / 0.45 mm |
| 7.6 kg, away from the pole | 47 N·m | 0.33 / 0.41 / 0.47 mm |
| 4.5 kg, toward the pole | 25 N·m | 0.18 / 0.22 / 0.25 mm |
| 7.6 kg, toward the pole | 43 N·m | 0.30 / 0.38 / 0.43 mm, **and 0.14 to 0.8 mm more:** the wheel lifts |

Toward the pole, 7.6 kg pull the rod with 536 to 656 N. That is about twice the largest pull in use, and more than the springs hold: the wheel lifts by 0.04 to 0.17 mm on them (0.07 at 48°, that is 0.28 at the gauge). This is a good test of the thread in PL-B06, but not of the stiffness. With 4.5 kg the pull is 317 to 389 N, and the wheel does not lift at any latitude.

**Motors.** Two motors of 0.45 N·m at 1.5 A. At 1.2 A, the altitude motor has 1.5 times the torque that it needs at 48° with the largest load and a gust, and 1.25 times with a friction of 0.15 in the thread. The azimuth motor at 1.0 A: 1.9 / 1.6 / 1.2 times for a friction of 0.06 / 0.08 / 0.12, **and 0.96 with 0.12 and a bent plate: it would stall.** A motor that runs into a stop gives 148 MPa in the threaded rod, and 406 MPa in bending in one hold-down screw, for a limit of 640.

### Play of the azimuth screw

What is lost when the wheel changes direction. 1 mm on the arm of 43.35 mm = 79 arcmin.

| Source | mm | arcmin |
|---|---|---|
| Thread M8, 6g in 6H, **with the thin nut PL-H08 set** | 0.015, our goal | 1 |
| The same thread if PL-H08 is loose | 0.016 to 0.177 | 1 to 14 |
| Bending of screw, cheek and plates: twice the force divided by the stiffness, 11 600 N/mm, for a friction of 0.06 to 0.12 | 0.05 to 0.13 | 4 to 10 |
| Ball bearing PL-H23 in the middle, normal clearance | 0.005 to 0.020 | 0.4 to 1.6 |
| Barrel nut PL-H26 in its clamp, if you close it | 0 | 0 |
| **Sum with PL-H08 set** | typical 0.09, worst 0.16 | **typical 7, worst 13** |

Nothing is measured, and the stiffness is that of an earlier version of this drive. To see the sum on your base: turn the wheel back and count its teeth until the image moves, 2 arcmin for each. Expect 3 or 4 teeth. More than 7: look at PL-H08 first, then at the clamp PL-H28.

The azimuth screw goes through the axis of its nut in every position: the round nut turns in the tongue of PL-B01. So the screw leans in the cheek by 0.21° at most. `check_collision.py` measures both.

### Room round the nut on top of the bar

On the upper side of the mount flange, this nut and the end of the rod stand above the plane of the flange, by up to 8.2 mm. The distances are measured on the 3D models, with RA and DEC turning. To the knobs of the v2.0 saddle, 3.0 mm stay free at the closest place, near 48°.

**With the flange PW-01 of the Power kit,** its fuse box hangs beside this nut:

| Latitude | Fuse box to the bar | To the nut, one flat parallel to the long side of the bar | To the nut at any angle |
|---|---|---|---|
| 20° | 2.0 mm | 3.9 mm | 3.2 mm |
| 48° | 1.2 | 2.0 | 1.2 |
| 55° | 1.2 | 1.4 | 0.7 |
| 60° | 1.3 | 1.1 | 0.3 |
| 65° | 1.4 | 0.7 | **0: it touches** |

So this nut needs a flat parallel to the bar. A thinner nut does not help.

**The cable arm of PW-01 is close to the west cheek:** 0.7 mm at every latitude. **It touches the corners of the west thin nut PL-H33.** It clears a nut up to 9.5 mm from the middle of the pivot, and the corners of this nut are at 10.4. With this flange, file the six corners of the west nut down to 18.6 mm across. That leaves 0.2 to 0.3 mm of room, and about 4.7 mm of each flat for the spanner. The nut and the arm are drawn with nominal sizes: look at the gap over the whole range.

### Room for the motors

| | |
|---|---|
| Size of the base at 48° | by hand 135 × 113 × 118 mm, with motors 179 × 163 × 128 mm |
| Mass | by hand 1.15 kg, with motors 1.79 kg |
| Altitude motor, behind the plane of the saddle face | 37 mm at 20°, 6.3 at 48°, 2.6 at 50.9°, 2.1 at the stop of 51.2°. **From about 53° on it passes this plane** |
| Azimuth motor, beyond this plane on the west side, from 40° on | 24 mm with RA within 70°, 32 at 90°, 46 at 105°. Nowhere closer than 101 mm to the middle of the saddle |
| Azimuth motor below 40° | it stands where the knobs of the saddle turn: take it off |
| Lowest point of the altitude motor, below the tripod plane | 1 mm at 20°, 6 at 36°, 9 at 48 and 50.9°, from 76 mm from the centre outward |
| Lowest point of the azimuth motor | its body stays above the plane, less than 2 mm, from 75 mm from the centre outward. Its lead goes down to 10 mm below, at 103 to 109 mm. The place of the lead is assumed |

So the flat top of the tripod must not reach further than 73 mm from the centre on the west and south sides.

## How it was checked

All by calculation and on the 3D model, by AI agents, on 26 December 2026.

- The first shape of this base went through several separate reviews. The faults that they found are corrected: cone screws too short for their nuts, foot screws that hit the bottom of their holes, no friction counted under the three large washers, the nut on top of the bar, and others.
- The present shape came out of a study of its weak points. Two more agents then tried to prove the changes wrong, one for the mechanics and one for the workshop. They changed the flats on the hollow cone screws, the place of the rim screws and the nut of the west yoke screw.
- The files here were then written again from this study. The six machined parts are the same as in the study: same volume, same holes.
- 43 runs of the two checks for overlaps, by hand and with motors, from 20 to 65° and to both ends of the azimuth: no two parts share a volume.

**All this does not replace a check by a qualified person.**
