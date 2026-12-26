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

Finite elements, linear, tripod held. Threads, needle bearing and cone points are not in it: they take another 10 to 15 % (estimated by hand). So count on about 40 000 in altitude at 48°, and 30 000 to 37 000 at 20°. Our goal was 50 000.

| With a moment of 70 N·m on the flange, worst of 20, 48 and 65° | Highest stress, MPa | Limit |
|---|---|---|
| Machined parts, 6061-T6 | 143 (tilt plate, at the pivot, 20°) | 276 |
| Cone screws, class 45H | 338 (pivot, 20°) | far above |
| Threaded rod, class 8.8 | 119 (65°, moment to the side) | 640 |

| Latitude | Force in the rod with a gust, N (+ = pushed) | Springs, N | Wheel, N·m |
|---|---|---|---|
| 20° | −339 to +67 | 503 (4 flats) | 0.61 |
| 35° | −313 to +177 | 503 (4 flats) | 0.67 |
| 43° | −295 to +247 | 386 (3 flats) | 0.58 |
| 48° | −276 to +298 | 386 (3 flats) | 0.61 |
| 65° | −217 to +401 | 386 (3 flats) | 0.66 |

The springs must be stronger than the largest pull. Else the wheel lifts from its bearing in a gust, and comes back after it.

**Azimuth.** Three hold-down screws of about 800 N. The plate keeps at least 78 % of its contact in the worst position. Its friction holds 5 to 10 N·m, for a friction of 0.06 to 0.12. A gust of 30 km/h on a large tube gives 7 N·m. That is why the [friction must be measured](../build.md#measure-the-friction).

The azimuth knob needs 0.10 to 0.17 N·m for this friction, 0.24 in the worst case. With steel washers in place of the two needle bearings it would be about three times more.

**Cones.** The largest load on one pivot cone is 718 N, with weight and gust, for a preload of about 1000 N (1.5 N·m).

## How it was checked

Four separate reviews (mechanics, making, assembly, parts and price) and a check of their findings, all by AI agents, on 26 December 2026. They found four faults that would have stopped the build: cone screws too short for their nuts, a tripod hole through the edge of the plate, foot screws that hit the bottom of their holes, and a spring stack too high for its window. All four are corrected, and `check_design.py` now looks at them. **This does not replace a check by a qualified person.**
