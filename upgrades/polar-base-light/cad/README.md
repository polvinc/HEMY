# HEMY Polar Base Light: CAD sources

> [!IMPORTANT]
> **Designed and calculated only, never built or tested.** This base carries a telescope above people and equipment. A qualified person must check the load-bearing design before anybody makes it or uses it.

These files make every part, the STEP and STL files, and the drawings. You need them only to change something. To build the base, take the files of the [order page](../order.md).

| File | What it is |
|---|---|
| `params.py` | Every dimension, and the kinematics. Its first lines explain the frames and the rules for the parts |
| `model.py` | The shape of all parts, and the assembly at any latitude and azimuth |
| `calc.py` | Loads of the mount, force in the threaded rod, cones, azimuth ring, torque of the wheels, accident, side test of the guide |
| `check_design.py` | Threads, stops, springs, distances to an edge. Stops with an error if one is wrong |
| `check_collision.py LAT AZ` | Volume shared by two parts, for one position |
| `check_envelope.py LAT AZ` | Parts that come too close to the turning mount, to the knobs of its saddle or to the fuse box of the Power kit |
| `motors.py` | The motor kit: shape of all parts, and their place on the base |
| `controller_box.py` | The box of the controller board |
| `fe_study.py` | The finite element study of the stiffness: writes the model and its loads, reads the results. The program that solves it is named in its first lines |
| `calc_motors.py` | Torque in hand, speed, and what happens when a motor runs into a stop |
| `calc_teeth.py` | Bending of the printed teeth |
| `check_motors.py LAT AZ` | The motor kit on the base: overlaps, room for the telescope. `check_motors.py teeth` looks at the real teeth, flat and as whole parts |
| `mass.py` | Mass and size, without motors |
| `export.py` | Writes `step/` and `stl/` |
| `drawings.py`, `sheet.py` | Writes `drawings/`. `sheet.py` is the drawing engine of the Polar Base |

Python 3.12 with build123d 0.13.0 and numpy. After a change, in this order:

```bash
for f in "check_design.py" "check_collision.py 20 6" "check_collision.py 48 -6" "check_collision.py 65.5 0" "check_envelope.py 20 6" "check_envelope.py 48 -6" "check_envelope.py 65.5 0" "check_motors.py 48 0" "check_motors.py 20 -6" "check_motors.py 51.5 6" "check_motors.py 55 0" "check_motors.py 65 0" "check_motors.py teeth" "calc.py" "calc_motors.py" "export.py" "drawings.py"; do sh -c "python $f" || break; done
cd ../../.. && python3 tools/step_names.py && python3 tools/make_downloads.py && python3 tools/make_downloads.py --check
```

**The drawings are the second issue.** Change the issue in `sheet.py` when a sheet changes. The STEP files of PL-B02, PL-B04 and PL-B06 are the same as with the first issue. Three have changed, and their names have not:

| Part | How to know the new one |
|---|---|
| PL-B01 | The hole in the tongue is 11.2 mm from the centre line, not 12.0 |
| PL-B03 | The leg reaches 9.3 mm below the long lower face, not 9.7 |
| PL-B05 | Two holes of 4.5 mm under the window |

## The rules behind the shapes

The machined parts follow the [published rules](https://jlccnc.com/help/article/special-deal-design-guidelines) of the low-price offer of JLCCNC, read on 25 December 2026. If you change a part, keep them:

- aluminium 6061, tolerance ISO 2768-m, no tight fit;
- 100 × 90 × 55 mm at most with holes in the sides, 200 × 200 × 15 mm without;
- coarse metric threads only, never in a part thicker than 14 mm;
- pockets on one face only, inside corners of 0.75 mm or more;
- **no plain hole with the size of a tap drill:** the shop reads the threads from the hole size. A plain 6.8 mm hole would become M8. One size breaks this rule: the two pockets of 14 mm in PL-B02 have the tap drill of M16. They are only 3 mm deep, too shallow for a thread. After the upload, PL-B02 must show no thread at all.

## The numbers

Calculated in December 2026. Nothing is measured.

| Stiffness at the flange, N·m/rad | 20° | 48° | 65° |
|---|---|---|---|
| Altitude, all parts glued (upper limit) | 46 500 | 60 100 | 66 800 |
| Altitude, mount touching only round its six screws | 37 600 | 45 800 | 49 600 |
| To the side, all parts glued | 85 600 | 110 000 | 121 000 |
| To the side, mount touching only round its six screws | 36 700 | 40 700 | 42 100 |

Finite elements, linear, tripod held. Threads, needle bearing and cone points are not in it: they take another 10 to 15 % (estimated by hand). So count on about 40 000 in altitude and 35 000 to 37 000 to the side at 48°, and 30 000 to 37 000 in altitude at 20°. Our goal was 50 000 in each direction. To do this study again: `fe_study.py`.

**What bends.** In altitude at 48°: the tilt plate 43 %, the two cheeks 14 %, the yoke 11 %, the threaded rod 9 %. To the side: the tilt plate 63 %, the contact of the mount flange 18 %, the cheeks 12 %. So a thicker tilt plate would help first, not a thicker rod. The two lines of the table show how much the contact of the flange matters: rub the faces flat.

| With a moment of 70 N·m on the flange, worst of 20, 48 and 65° | Highest stress, MPa | Limit |
|---|---|---|
| Machined parts, 6061-T6 | 143 (tilt plate, 20°), at the edge of the pivot hole, where the model has a glued pin in place of the cone. Below about 60 elsewhere in this plate | 276, or 240 for the lowest quality allowed |
| Cone screws, class 45H | about 340 (pivot, 20°), rough: the model has a glued pin in place of the cone | far above |
| Threaded rod, class 8.8 | 119 (65°, moment to the side) | 640 |

With 10.7 kg at 20 cm and RA turned to the side, at 48°, the tilt plate has 58 MPa at the same place, and about 70 with our design gust. With an accident of 150 N·m to the side in place of the gust: 315 MPa. This is above the limit: the metal can give way there. The model is linear and does not show what follows.

**The rod in the bar.** The wheel turns two nuts on the rod, and tries to turn the rod with them, with about 0.5 N·m. If the nut under the bar and the thread lock both failed, the rod could screw itself down out of the bar, and the altitude would move as if nothing were wrong. The self-locking nut on top of the bar stops that. It must be tight against the bar, about 4 N·m: a nut that only touches turns with the rod. The length of a rod (86, 104 or 122 mm) counts from the top face of the bar down. The rod is sawn 9 mm longer (`ROD_TOP`). This nut does not help if the rod breaks.

The friction of the two bar cones also bends the rod when you change the latitude: about 120 MPa, by hand. With the load, count on about 150 MPa in use, and 250 to 350 MPa in the accident of 200 N at the end of the tube.

| Latitude | Force in the rod with a gust, N (+ = pushed) | Springs, N | Wheel, N·m |
|---|---|---|---|
| 20° | −339 to +67 | 503 (4 flats) | 0.61 |
| 35° | −313 to +177 | 503 (4 flats) | 0.67 |
| 43° | −295 to +247 | 386 (3 flats) | 0.58 |
| 48° | −276 to +298 | 386 (3 flats) | 0.61 |
| 65° | −217 to +401 | 386 (3 flats) | 0.66 |

Each line is the worst of four telescopes, from 6 to 13 kg. Nearer to the equator, the heavy ones are lighter, as in the [table of the mount](../../../mount/order/README.md#how-much-it-can-carry): 10.7 kg at 20 cm from 48° on, 8.7 kg at 35°, 7.5 kg at 20°; 13 kg at 12 cm from 43° on, 12.1 kg at 35°, 10.5 kg at 20°. The torque of the wheel is for a friction of 0.12 in the thread and 0.08 on the cloth. With 0.15 and 0.12 (ordinary grease, dirty cloth) it is 0.74 to 0.87 N·m. At 48° the pull of 276 N comes from 13 kg at 12 cm; 10.7 kg at 20 cm, the case of the [review film](../../../media/polar-base-light-review/script.fr.md), gives 271 N.

The springs must be stronger than the largest pull. Else the wheel lifts from its bearing in a gust, and comes back after it.

**Side test of the [guide](../build.md#first-checks-and-load-test).** A weight hangs 0.6 m from the azimuth axis, measured horizontally, on a bar that goes through to the other side. The gauge is on the free end, 300 mm from the pivot: that end carries nothing, so it does not bend.

| Weight and side | Moment | Movement at the gauge, for 40 000 / 35 000 / 30 000 N·m/rad |
|---|---|---|
| 7.6 kg, east or west | 45 N·m | 0.34 / 0.38 / 0.45 mm |
| 7.6 kg, away from the pole | 47 N·m | 0.35 / 0.40 / 0.47 mm |
| 4.5 kg, toward the pole | 25 N·m | 0.19 / 0.22 / 0.25 mm |
| 7.6 kg, toward the pole | 43 N·m | 0.32 / 0.37 / 0.43 mm, **and 0.7 to 1.2 mm more:** the wheel lifts |

Toward the pole, 7.6 kg pull the rod with 548 to 671 N. That is about twice the largest pull in use, and more than the springs hold: the wheel lifts by 0.16 to 0.30 mm on them. This is a good test of the thread in PL-B06, but not of the stiffness. With 4.5 kg the pull is 324 to 398 N, and the wheel does not lift at any latitude.

**Azimuth.** Three hold-down screws of about 800 N. For stiff plates, at least 78 % of the contact stays in the worst position. In fact the cone screws bend PL-B02 a little, and it rests mostly under its two cheeks. PTFE cloth rubs on both faces: under the plate, and under the three large washers, which do not turn with it. Together they hold 9 to 18 N·m, for a friction of 0.06 to 0.12, and up to 23 with the plate bent. 7 N·m is our design gust, about a wind of 55 to 65 km/h on a refractor of 100 to 130 mm. That is why the [friction must be measured](../build.md#measure-the-friction).

The plate starts to lift on its springs at a moment of about 75 N·m toward the pole. The telescope can already give up to 13 N·m of it, so about 63 N·m are left for a push.

The azimuth knob needs 0.15 to 0.28 N·m for this friction, 0.36 in the worst case. With steel washers in place of the two needle bearings it would be about four times more.

The printed ring PL-P03 is the only printed part in the path of a force: it takes the push of the azimuth screw, 230 to 590 N while you turn the knob. That is about 4 MPa on the ring.

**Cones.** The largest load on one pivot cone is 718 N, with weight and gust, for a preload of about 1000 N. The torque of 1.5 N·m gives 800 N with a friction of 0.20 and 1250 N with 0.12: grease the tips. If each tip settles by 0.01 mm, 5 to 20 % of this force is lost, depending on the model. The cone comes off its seat only when the load is as large as the preload. But it touches all round only up to half of the preload, about 500 N, and the telescope on the side gives 470 to 570 N without wind: then one side of the cone carries more, or all of it. A point leaves its seat after 2 turns of its screw.

**Feet of the cheeks.** The cone screws push the cheeks apart all the time, by 0.05 to 0.2 mm at each pivot, depending on the model: 39 N·m on the three foot screws of each cheek. The joint starts to open at 40 to 47 N·m and turns over at about 120. So these six screws matter most. A feeler gauge of 0.05 mm under the foot finds only a cheek that is very loose: with 30 % of the force left in the three screws, the gap is about 0.01 mm (two models).

### Play of the azimuth screw

What is lost when the knob changes direction. 1 mm on the arm of 40 mm = 86 arcmin.

| Source | mm | arcmin |
|---|---|---|
| Thread M6, 6g in 6H | 0.015 to 0.166 | 1 to 14 |
| Bending of screw, cheek and plates: twice the force divided by the stiffness, 9 to 18 N·m of friction | 0.03 to 0.10 | 3 to 8 |
| Ball of the rod end, by the makers (Schaeffler, Rollon) | 0 to 0.035 | 0 to 3 |
| Centre ring PL-P03, if its play is 0.05 mm at most | 0 to 0.05 | 0 to 4 |
| Rod end that rolls round the screw: 10° each way until it touches a washer. With the ring PL-P15 | 0.056. With the ring about 0.01 | 5. With the ring about 1 |
| **Sum with the ring** | typical 0.18, worst 0.36 | **typical 16, worst 31** |

Two separate calculations gave the same figures, nothing is measured. To see the sum on your base: turn the knob back and count its teeth until the image moves, 1.8 arcmin for each. Expect about 9 teeth. More than 15: look at PL-H02 and PL-P03 first.

The azimuth screw, the hole in the cheek and the rod end stay on one axis: the screw leans in the cheek, by up to 1.5° at the stops. `check_collision.py` measures it, and also that PL-H02 is in the middle of the ball. The ring PL-P15 is as high as its two washers + 0.9 mm: 4.1 mm for washers of 1.6, 3.9 for washers of 1.5. The rod end is then about 0.2 mm above it. A second nut on springs would remove the play of the thread. There is no room for it here (0.4 mm at the west stop), and the knob would become twice as hard.

### Room round the nut on top of the bar

On the upper side of the mount flange, this nut and the end of the rod are the only parts that stand above the plane of the flange, by up to 7.8 mm. The distances are measured on the 3D models, at every latitude, with RA and DEC turning.

| Neighbour | Smallest distance |
|---|---|
| Cone screws of the bar | 6.3 mm |
| Body of the mount | 13 mm |
| Knobs of the v2.0 saddle | 13 mm. Knobs open by 8 mm: 6 mm |
| Saddle of the Saddle kit, knobs open by 8 mm | 3.8 mm, estimated |
| Fuse box of the Power kit, to the bar and the washer | 1.5 mm |
| The same, to the nut, one flat parallel to the long side of the bar | 3.7 mm at 20°, 1.7 at 48°, 1.1 at 55°, 0.6 at 60°, **0.1 at 65°** |
| The same, to the nut at any angle | 2.9 mm at 20°, 0.9 at 48°, 0.3 at 55°, **it touches from about 58° on** |

So **with the Power kit** this nut needs a flat parallel to the bar. **Above 60° it is too close:** a thin nut M6 of 3.2 mm alone, without the washer, has 0.5 mm there at any angle and 0.8 with a flat parallel to the bar. A thin nut has no plastic ring: thread lock and the torque hold it.

## How it was checked

Four separate reviews (mechanics, making, assembly, parts and price) and a check of their findings, all by AI agents, on 26 December 2026. They found four faults that would have stopped the build: cone screws too short for their nuts, a tripod hole through the edge of the plate, foot screws that hit the bottom of their holes, and a spring stack too high for its window. All four are corrected, and `check_design.py` now looks at them.

Later that day, six more agents calculated the base again, each on its own, without the first results. They confirmed the forces, the kinematics and the stops, and found two more faults, now corrected: no friction counted (and no cloth) under the three large washers, and an altitude wheel that almost touched the corners of its window. They also found that the cone screws of the yoke get loose when those of the pivot are tightened: the guide now sets them again each time.

A third review, before the first order, looked at the files, the fits, the assembly, the pages and the motors, and two more agents tried to prove its findings wrong. What they confirmed is corrected: the nut on top of the bar, a hexagon head on PL-H02 for a spanner, more room under the leg of PL-B03 and under the rim of the altitude wheel, and the view from below in the drawing of PL-B03. The finite element study at 48° was then done again with the new cheek: the same stiffness within 1 %.

**All this does not replace a check by a qualified person.**
