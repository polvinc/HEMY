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
| `realistic.py` | Play, stiffness and torque of the wheels with friction, clearances and joints that vary: 5 %, median, 95 % |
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
for f in "check_design.py" "check_collision.py 30.5 6.5" "check_collision.py 48 -6.5" "check_collision.py 60.5 -6.5" "check_collision.py 50.9 6.5 104" "check_envelope.py 48 -6.5" "check_envelope.py 60.5 0" "check_motors.py 30.5 0" "check_motors.py 40 0" "check_motors.py 47.8 6.5" "check_motors.py 50.9 -6.5" "check_motors.py 60.5 -6.5" "calc.py" "realistic.py" "calc_motors.py" "mass.py" "export.py" "drawings.py"; do sh -c "python $f" || break; done
cd ../../.. && python3 tools/step_names.py && python3 tools/make_downloads.py && python3 tools/make_downloads.py --check
```

**The drawings are the fourth issue.** Change the issue in `sheet.py` when a sheet changes. The machined parts PL-B01 to PL-B05 have another shape than in the issues before, and the same numbers. Old files and old parts do not fit: [old and new numbers](PARTS.md#old-number-new-number).

**The two M5 threads of PL-B05 for the altitude motor are cut at home,** so they are not in its STEP file. The complete base with motors shows them.

## The rules behind the shapes

The machined parts follow the [published rules](https://jlccnc.com/help/article/special-deal-design-guidelines) of the low-price offer of JLCCNC, read on 25 December 2026. If you change a part, keep them:

- aluminium 6061, tolerance ISO 2768-m, no tight fit. Bearings and bushes are loose, or a slit and a screw clamp them. No glue;
- 100 × 90 × 55 mm at most with holes in the sides, 200 × 200 × 15 mm without;
- coarse metric threads only, never in a part thicker than 14 mm. **PL-B01 breaks this rule:** a thread 3/8-16 UNC in a boss 16.4 mm high;
- pockets on one face only, inside corners of 0.75 mm or more;
- **no plain hole with the size of a tap drill:** the shop reads the threads from the hole size. A plain 6.8 mm hole would become M8. Three sizes are close to one, all for bushes: 10.1 mm in PL-B03 (M12: 10.2), 12.1 mm in PL-B03 (M14: 12.0) and 14.1 mm in PL-B01 (M16: 14.0). After the upload, the shop must show no thread there.

And our own rule: **buy a part before you machine it.** Wheels, nuts, bearings, rings and motor brackets are bought.

## The numbers

Calculated in December 2026. Nothing is measured.

### Realistic figures

`realistic.py` draws 20 000 bases. The ranges are **assumptions** from general practice: friction of the PTFE sheet 0.05 to 0.13 and of the greased threads 0.11 to 0.19, stiffness of each thread, bearing, cone and bush 60 to 250 N/µm. These are the figures of all pages.

| | 5 % | Middle | 95 % |
|---|---|---|---|
| Azimuth: lost when the wheel turns back, arcmin | 11 | 15 | 20 |
| ... of which the thread / the bending | 4 / 4 | 7 / 7 | 11 / 10 |
| Azimuth wheel, N·m | 0.31 | 0.43 | 0.57 |
| Azimuth: smallest jump, arcmin | 0.2 | 0.5 | 0.9 |
| Altitude wheel, no gust, N·m | 0.45 | 0.58 | 0.75 |
| Altitude: play of the cones if they are badly set, arcmin | 0.3 | 1.6 | 2.9 |
| Altitude: play of the pivot if its clamps stay open, arcmin | 0.8 | 2.4 | 3.9 |
| Stiffness with joints, v2.0 flange, 48°, altitude, N·m/rad | 32 700 | 34 600 | 36 000 |
| ... to the side | 28 300 | 31 300 | 33 100 |
| Stiffness with joints, flange of the Power kit, altitude | 33 800 | 35 800 | 37 300 |
| ... to the side | 43 700 | 51 400 | 56 600 |
| Aim, telescope of 10.7 kg at 20 cm on one side, arcmin on the sky | 2.3 | 2.5 | 2.7 |
| ... of 11 kg at 12 cm | 1.7 | 1.8 | 2.0 |

With cones at their torque and closed clamps, no play is left in altitude by calculation. We say 0 to 0.5 arcmin.

### Stiffness of the parts alone

| Finite elements, N·m/rad, without joints | In altitude | To the side | Twist |
|---|---|---|---|
| Flange of v2.0, 30° | 41 000 | 39 000 | |
| Flange of v2.0, 48° | 45 000 | 41 000 | 80 000 |
| Flange of v2.0, 60° | 47 000 | 41 000 | |
| Flange of the Power kit with its two rim screws PL-H35, 48° | 47 000 | 84 000 | 94 000 |

Finite elements, linear, tripod held. PL-B02 rests only on its four pads, and the mount touches only round its screws. Threads, needle bearings, the play in the bushes and the real contact of the cones are not in it: they make the base softer: [by about a quarter](#realistic-figures). For the shape before this one, another finite element program gave 4 to 16 % less. At the start we had aimed at 50 000 in each direction. The contact of the flange matters most: rub the faces flat. To do this study again: `fe_study.py`.

| With a moment of 70 N·m on the flange, worst of 30, 48 and 60° | Highest stress, MPa | Limit |
|---|---|---|
| Tripod plate PL-B01, 6061-T6 | 228, at one point | 276, or 240 for the lowest quality allowed |
| Azimuth plate PL-B02 | 129 | the same |
| Cheeks PL-B03 | 111 | the same |
| Tilt plate PL-B04 | 98 | the same |
| Yoke PL-B05, bar PL-B06 | 44 and 46 | the same |
| Pivot screws PL-H44 | 208, rough: a plain pin in the model | 1080 for class 12.9 |

**In use,** the largest moment at the flange is 38 N·m: weight of mount and telescope, and a gust of 7 N·m. Five cases were solved with the whole load, at 30, 48 and 60°: 10.7 kg at 20 cm or 13 kg at 12 cm, mount turned to the side or upright. The highest stress is **105 MPa, in PL-B02** at the edge of a pad, at 48°. PL-B01 gets 68 at most, PL-B04 51, PL-B03 42, the others less than 15. For all positions of the mount and all directions of the gust there is an upper limit, not a real case: the stresses of all the loads added up, 158 MPa, in PL-B01.

| Latitude | Force in the rod with a gust, N (+ = pushed) | Springs 503 N / largest pull | Altitude wheel, N·m | One turn of the wheel |
|---|---|---|---|---|
| 30° | −311 to +138 | 1.6 | 0.50 to 0.61 | 50 arcmin |
| 35° | −302 to +177 | 1.7 | 0.52 to 0.63 | 48 |
| 43° | −284 to +246 | 1.8 | 0.56 to 0.68 | 47 |
| 48° | −266 to +297 | 1.9 | 0.58 to 0.71 | 46 |
| 60° | −223 to +371 | 2.3 | 0.63 to 0.76 | 44 |

Each line is the worst of four telescopes, from 6 to 13 kg. Nearer to the equator, the heavy ones are lighter, as in the [table of the mount](../../hemy-v2.0/order/README.md#how-much-it-can-carry): 10.7 kg at 20 cm from 48° on, 8.7 kg at 35°, 8.2 kg at 30°; 13 kg at 12 cm from 43° on, 12.1 kg at 35°. The torque of the wheel is for a friction of 0.12 and of 0.15 in the thread. While the wheel turns, the friction of the pivot adds to the pull: the springs then hold 1.5 times the largest one at 30°, and more further north.

The springs must be stronger than the largest pull. Else the wheel lifts from its bearing in a gust, and comes back after it.

**The rod in the bar.** The wheel and its second nut turn on the rod, and try to turn it with them. If the nut under the bar and the thread lock both failed, the rod could screw itself down out of the bar, and the altitude would move as if nothing were wrong. The self-locking nut on top of the bar stops that. It must be tight against the bar, about 4 N·m: a nut that only touches turns with the rod. The name of a rod (91, 104 or 111 mm) is its length from the top face of the bar down. The rod is 9 mm longer (`ROD_TOP`). This nut does not help if the rod breaks.

**The altitude pivot.** Each shoulder screw stands on the tilt plate with its shoulder and turns with it in a dry bush of 10 × 10 mm. The largest load on one bush is 644 N, with weight and gust: 6.4 MPa. This gives 145 MPa in the neck of the screw, where the shoulder ends. Each clamp closes the cheek round its bush, with 1000 N at most: the friction of the pivot is then 1.0 to 2.4 N·m, for a friction of 0.05 to 0.12. In the accident of 150 N·m to the side, one screw gets 2303 to 2365 N, and 520 to 534 MPa in its neck.

**The azimuth plate.** Three hold-down screws of 652 N each press PL-B02 on the four raised pads of PL-B01, 1006 mm² in all, with the PTFE sheet between. Each has three single disc springs, and its screw M6 × 20 is turned by 4 flats: half a flat too little or too much gives 578 to 725 N. The screw goes 7 mm into PL-B01. In the accident of 150 N·m, one of them gets 1844 N at most, for stiff plates; its thread in the aluminium shears at about 10 000 N. For stiff plates 99 % of the pads or more stay pressed in a gust, with 4.0 MPa at most. How much the plate bends is not calculated: the table gives both cases.

| Friction of the sheet | The plate holds | Azimuth wheel | Force in the azimuth screw |
|---|---|---|---|
| 0.06 | 9 N·m, 12 if the plate is bent | 0.27 to 0.32 N·m | 246 to 315 N |
| 0.08 | 12, 16 if bent | 0.32 to 0.39 | 317 to 409 |
| 0.12 | 18, 24 if bent | 0.42 to 0.53 | 459 to 597 |

Our design gust is 7 N·m, about a wind of 55 to 65 km/h on a refractor of 100 to 130 mm. If the sheet had no friction at all, the gust would give 161 N in the azimuth screw, and its springs hold 667. So the friction no longer holds the aim. But it decides how hard the wheel is, and if the azimuth motor is strong enough: [measure it](../build.md#measure-both-wheels).

The plate starts to lift on its springs at a moment of 56 N·m toward the pole. The telescope can already give a part of it, so 44 to 47 N·m are left for a push.

**Why not six springs on each screw?** Until 27 December 2026 there were three nested pairs, 801 N. Three single ones hold enough, need nine springs less, turn easier by about 15 %, and forgive an error twice as large.

**Side test of the [guide](../build.md#first-checks-and-load-test).** A weight hangs 0.6 m from the azimuth axis, measured horizontally, on a bar that goes through to the other side. The gauge is on the free end, 300 mm from the pivot: that end carries nothing, so it does not bend.

| Weight and side | Moment | Movement at the gauge, for 35 000 / 31 000 / 25 000 N·m/rad |
|---|---|---|
| 7.6 kg, east or west | 45 N·m | 0.38 / 0.43 / 0.54 mm |
| 7.6 kg, away from the pole | 47 N·m | 0.40 / 0.45 / 0.56 mm |
| 4.5 kg, toward the pole | 25 N·m | 0.22 / 0.24 / 0.30 mm |
| 7.6 kg, toward the pole | 43 N·m | 0.37 / 0.41 / 0.51 mm, **and 0.17 to 0.55 mm more:** the wheel lifts |

Toward the pole, 7.6 kg pull the rod with 543 to 617 N. That is about twice the largest pull in use, and more than the springs hold: the wheel lifts by 0.04 to 0.13 mm on them (0.07 at 48°, that is 0.28 at the gauge). This is a good test of the thread in PL-B06, but not of the stiffness. With 4.5 kg the pull is 322 to 365 N, and the wheel does not lift at any latitude.

**Motors.** Two motors of 0.45 N·m at 1.5 A. At 1.2 A, the altitude motor has 1.5 times the torque that it needs at 48° with the largest load and a gust, and 1.3 times with a friction of 0.15 in the thread. The azimuth motor at 1.0 A: 2.2 / 1.9 / 1.4 times for a friction of 0.06 / 0.08 / 0.12, and 1.1 with 0.12 and a bent plate. A motor that runs into a stop gives 148 MPa in the threaded rod, for a limit of 340, and 406 MPa in bending in one hold-down screw, for a limit of 640.

### Play of the azimuth screw

What is lost when the wheel changes direction. 1 mm on the arm of 43.35 mm = 79 arcmin.

| Source | mm | arcmin |
|---|---|---|
| Thread M8, 6g in 6H: nothing presses it to one side | 0.05 to 0.14 | 4 to 11 |
| Bending of screw, cheek and plates: twice the force divided by the stiffness, 7500 to 11 500 N/mm | 0.05 to 0.12 | 4 to 10 |
| Ball bearing PL-H23 in the middle, normal clearance | 0.005 to 0.020 | 0.4 to 1.6 |
| Barrel nut PL-H26 in its bush PL-H43, if you close the clamp | 0 | 0 |
| **Sum** | 0.14 to 0.25 | **11 to 20, middle 15** |

Nothing is measured. To see the sum on your base: turn the wheel back and count its teeth until the image moves, 2 arcmin for each. Expect about 7 teeth, 5 to 10. More: look at the clamp PL-H28. Always finish in the same direction, and this play does not count.

The azimuth screw goes through the axis of its nut in every position: the round nut turns in its bush in the tongue of PL-B01. So the screw leans in the cheek by 0.21° at most. `check_collision.py` measures both.

### Room round the nut on top of the bar

On the upper side of the mount flange, this nut and the end of the rod stand above the plane of the flange, by up to 8.2 mm. The distances are measured on the 3D models, with RA and DEC turning. To the knobs of the v2.0 saddle, 3.0 mm stay free at the closest place, near 48°.

**With the flange PW-01 of the Power kit,** its fuse box hangs beside this nut:

| Latitude | Flange and fuse box to the bar | To the nut, one flat parallel to the long side of the bar | To the nut at any angle |
|---|---|---|---|
| 48° | 3.0 mm | 2.6 mm | 1.8 mm |
| 55° | 3.1 | 2.0 | 1.3 |
| 60.5° | 3.0 | 1.5 | 0.8 |

These figures are for revision F of the flange. Further south, there is more room. Give this nut a flat parallel to the bar.

**The cable arm of PW-01 is close to the west cheek:** 0.6 mm at every latitude, 1.1 mm to the shim ring PL-H45 and 2.2 mm to the head of the pivot screw PL-H44. All are drawn with nominal sizes: look at the gap over the whole range.

### Room for the motors

| | |
|---|---|
| Size of the base at 48° | by hand 125 × 114 × 118 mm, with motors 169 × 163 × 128 mm |
| Mass | by hand 1.07 kg, with motors 1.72 kg |
| Altitude motor, behind the plane of the saddle face | 30 mm at 31°, 17 at 40°, 6.3 at 48°, 2.6 at 50.9°. **From about 53° on it passes this plane** |
| Azimuth motor, beyond this plane on the west side, from 40° on | 27 to 28 mm with RA within 70°, 37 at 90°, 48 to 50 at 105°. Nowhere closer than 101 mm to the middle of the saddle |
| Azimuth motor below 40° | it stands where the knobs of the saddle turn: take it off |
| Lowest point of the altitude motor, below the tripod plane | 4 mm at 31°, 7 at 40°, 9 at 48 and 50.9°, from 75 mm from the centre outward |
| Lowest point of the azimuth motor | its body stays above the plane, less than 2 mm, from 76 mm from the centre outward. Its lead goes down to 10 mm below. The place of the lead is assumed |

So the flat top of the tripod must not reach further than 73 mm from the centre on the west and south sides.

## How it was checked

All by calculation and on the 3D model, by AI agents, on 26 and 27 December 2026.

- The first shape of this base went through several separate reviews. The faults that they found are corrected: cone screws too short for their nuts, foot screws that hit the bottom of their holes, no friction counted under the three large washers, the nut on top of the bar, and others.
- The present shape came out of a review by the author of the project: a plain pivot, no glue, bought parts that are easy to find, less work at home.
- Its first model had one fault that the check for overlaps found: at 60.5° and at the west end, the nut at the tip of the rod touched the clamp screw of PL-B01. The tongue has got a notch for this screw.
- 18 runs of the two checks for overlaps, by hand and with motors, from 30.5 to 60.5° and to both ends of the azimuth: no two parts share a volume.

**All this does not replace a check by a qualified person.**
