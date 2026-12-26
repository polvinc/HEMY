# HEMY Polar Base Light: CAD sources

> [!IMPORTANT]
> **Designed and calculated only, never built or tested.** This base carries a telescope above people and equipment. A qualified person must check the load-bearing design before anybody makes it or uses it.

These files make every part, the STEP and STL files, and the drawings. You need them only to change something. To build the base, take the files of the [order page](../order.md).

| File | What it is |
|---|---|
| `params.py` | Every dimension, and the kinematics. Its first lines explain the frames and the rules for the parts |
| `model.py` | The shape of all parts, and the assembly at any latitude and azimuth |
| `calc.py` | Loads of the mount, force in the threaded rod, cones, azimuth ring, torque of the wheels, accident |
| `check_design.py` | Threads, stops, springs, distances to an edge. Stops with an error if one is wrong |
| `check_collision.py LAT AZ` | Volume shared by two parts, for one position |
| `check_envelope.py LAT AZ` | Parts that come too close to the turning mount |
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
for f in "check_design.py" "check_collision.py 20 6" "check_collision.py 48 -6" "check_collision.py 65.5 0" "check_motors.py 48 0" "check_motors.py 20 -6" "check_motors.py 51.5 6" "check_motors.py teeth" "calc.py" "calc_motors.py" "export.py" "drawings.py"; do sh -c "python $f" || break; done
cd ../../.. && python3 tools/step_names.py && python3 tools/make_downloads.py && python3 tools/make_downloads.py --check
```

## The rules behind the shapes

The machined parts follow the [published rules](https://jlccnc.com/help/article/special-deal-design-guidelines) of the low-price offer of JLCCNC, read on 25 December 2026. If you change a part, keep them:

- aluminium 6061, tolerance ISO 2768-m, no tight fit;
- 100 × 90 × 55 mm at most with holes in the sides, 200 × 200 × 15 mm without;
- coarse metric threads only, never in a part thicker than 14 mm;
- pockets on one face only, inside corners of 0.75 mm or more;
- **no plain hole with the size of a tap drill:** the shop reads the threads from the hole size. A plain 6.8 mm hole would become M8.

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

The friction of the two bar cones also bends the rod when you change the latitude: about 120 MPa, by hand. With the load, count on about 150 MPa in use, and 250 to 350 MPa in the accident of 200 N at the end of the tube.

| Latitude | Force in the rod with a gust, N (+ = pushed) | Springs, N | Wheel, N·m |
|---|---|---|---|
| 20° | −339 to +67 | 503 (4 flats) | 0.61 |
| 35° | −313 to +177 | 503 (4 flats) | 0.67 |
| 43° | −295 to +247 | 386 (3 flats) | 0.58 |
| 48° | −276 to +298 | 386 (3 flats) | 0.61 |
| 65° | −217 to +401 | 386 (3 flats) | 0.66 |

Each line is the worst of four telescopes, from 6 to 13 kg. At 48° the pull of 276 N comes from 13 kg at 12 cm; 10.7 kg at 20 cm, the case of the [review film](../../../media/polar-base-light-review/script.fr.md), gives 271 N.

The springs must be stronger than the largest pull. Else the wheel lifts from its bearing in a gust, and comes back after it.

**Azimuth.** Three hold-down screws of about 800 N. For stiff plates, at least 78 % of the contact stays in the worst position. In fact the cone screws bend PL-B02 a little, and it rests mostly under its two cheeks. PTFE cloth rubs on both faces: under the plate, and under the three large washers, which do not turn with it. Together they hold 9 to 18 N·m, for a friction of 0.06 to 0.12, and up to 23 with the plate bent. Our design gust is 7 N·m, 3.5 to 5 times the steady wind load at 30 km/h on a refractor of 100 to 130 mm. That is why the [friction must be measured](../build.md#measure-the-friction).

The azimuth knob needs 0.15 to 0.28 N·m for this friction, 0.36 in the worst case. With steel washers in place of the two needle bearings it would be about four times more.

The printed ring PL-P03 is the only printed part in the path of a force: it takes the push of the azimuth screw, 230 to 590 N while you turn the knob. That is about 4 MPa on the ring.

**Cones.** The largest load on one pivot cone is 718 N, with weight and gust, for a preload of about 1000 N. The torque of 1.5 N·m gives 800 N with a friction of 0.20 and 1250 N with 0.12: grease the tips. If each tip settles by 0.01 mm, 5 to 20 % of this force is lost, depending on the model.

**Feet of the cheeks.** The cone screws push the cheeks apart all the time: 39 N·m on the three foot screws of each cheek. The joint starts to open at 40 to 47 N·m and turns over at about 120. So these six screws matter most.

### Play of the azimuth screw

What is lost when the knob changes direction. 1 mm on the arm of 40 mm = 86 arcmin.

| Source | mm | arcmin |
|---|---|---|
| Thread M6, 6g in 6H | 0.015 to 0.166 | 1 to 14 |
| Bending of screw, cheek and plates: twice the force divided by the stiffness, 9 to 18 N·m of friction | 0.03 to 0.10 | 3 to 8 |
| Ball of the rod end, by the makers (Schaeffler, Rollon) | 0 to 0.035 | 0 to 3 |
| Centre ring PL-P03, if its play is 0.05 mm at most | 0 to 0.05 | 0 to 4 |
| Rod end that rolls round the screw: 10° each way until it touches a washer. With the ring PL-P15 | 0.056. With the ring 0.005 to 0.01 | 5. With the ring 0.5 to 1 |
| **Sum with the ring** | typical 0.18, worst 0.36 | **typical 16, worst 31** |

Two separate calculations gave the same figures, nothing is measured. To see the sum on your base: turn the knob back and count its teeth until the image moves, 1.8 arcmin for each. Expect about 9 teeth. More than 15: look at PL-H02 and PL-P03 first.

The azimuth screw, the hole in the cheek and the rod end stay on one axis: the screw leans in the cheek, by up to 1.5° at the stops. `check_collision.py` measures it, and also that PL-H02 is in the middle of the ball. A second nut on springs would remove the play of the thread. There is no room for it here (0.4 mm at the west stop), and the knob would become twice as hard.

## How it was checked

Four separate reviews (mechanics, making, assembly, parts and price) and a check of their findings, all by AI agents, on 26 December 2026. They found four faults that would have stopped the build: cone screws too short for their nuts, a tripod hole through the edge of the plate, foot screws that hit the bottom of their holes, and a spring stack too high for its window. All four are corrected, and `check_design.py` now looks at them. 

Later that day, six more agents calculated the base again, each on its own, without the first results. They confirmed the forces, the kinematics and the stops, and found two more faults, now corrected: no friction counted (and no cloth) under the three large washers, and an altitude wheel that almost touched the corners of its window. They also found that the cone screws of the yoke get loose when those of the pivot are tightened: step 11 of the guide now sets them again.

**All this does not replace a check by a qualified person.**
