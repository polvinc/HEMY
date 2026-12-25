# HEMY Polar Base: CAD sources

> [!IMPORTANT]
> **Designed and calculated only, never built or tested.** This base carries a telescope above people and equipment. A qualified person must check the load-bearing design before anybody makes it or uses it.

> [!WARNING]
> **The base does not raise the payload of the mount.** The mount keeps its own limits: 10.7 kg at 48° of latitude, 9.8 kg at 43°, 8.7 kg at 35°, 8.2 kg at 30°, 7.5 kg at 20°, until your own mount has passed the brake test.

These files make every part of the base, the STEP and STL files, and two sheets on paper: the latitude scale and the cutting pattern of the PTFE sheet. You need them only if you want to change something. To build the base, take the files that are already exported.

## The files

| File | What it is |
|---|---|
| `params.py` | Every dimension, plus the calculations: angles, forces, springs, friction, belts, price. It checks itself |
| `model.py` | The shape of all parts of the base and of the motor kit, and the assembly |
| `adapters.py` | Side parts, with their own dimensions at the top: adapter for EQ5 / EQ6 tripods, Vixen option |
| `home_made.py` | Option: nut B08 and pin B07 made at home from bar, and three printed guides. It has its own checks and writes its own files: `python home_made.py`. `export.py` does not run it |
| `end_switches.py` | End switches of the motor kit: the bought switch, seat on P05, block P15, nut bar P16, pad P17, cam P18. Its own dimensions are at the top, and it checks itself |
| `controller_box.py` | Printed box and lid of the motor controller, with their own dimensions at the top |
| `latitude_scale.py` | The latitude scale on paper, 1:1, PDF and SVG |
| `sliding_sheet.py` | The cutting pattern of the PTFE sheet H03 on paper, 1:1, PDF and SVG |
| `export.py` | One command that writes all STEP and STL files and the two paper sheets |
| `drawings.py` | The 2D drawings (PDF) of the machined parts. `export.py` does not run it. Its first lines say what it needs |

## What you need

- `params.py` and `latitude_scale.py`: Python 3 only.
- `model.py`, `adapters.py`, `end_switches.py`, `controller_box.py`, `sliding_sheet.py` and `export.py`: Python and [build123d](https://github.com/gumyr/build123d). Made and tested with **Python 3.12 and build123d 0.13.0**. Other versions were not tried.

```bash
python3.12 -m venv .venv
.venv/bin/pip install build123d==0.13.0
```

## Export

```bash
.venv/bin/python export.py                 # into this repository
.venv/bin/python export.py /tmp/try        # into another folder, to try
```

It takes about one minute. It writes to:

- `upgrades/polar-base/step`: 36 STEP files
- `upgrades/polar-base/stl`: 17 STL files, one for each printed part or set
- `upgrades/polar-base/pictures`: `latitude-scale` and `sliding-sheet`, each as `.pdf` and `.svg`

A few lines start with `NOTE`. They are normal: three very short edges of B02 stay without a chamfer, and one inside corner of B04 has a radius of 3.96 mm in place of 6 mm.

## Check the numbers

```bash
python3 params.py
```

It prints the tables, then 52 checks. **47 pass. Five fail on purpose:** they are goals that this design does not meet. We leave them in, so that nobody forgets them.

| Check that fails | Result | Goal |
|---|---|---|
| Slow slip in one night, 15 kg, 65° of latitude | 1.12 arcmin | 1.0. So 15 kg is only for latitudes up to about 55° |
| Torque at the altitude wheel, 15 kg, worst case, with a gust | 0.81 N.m | 0.8 |
| Price by hand, without shipping | about 546 EUR (about 630 with shipping) | 300 |
| Lost motion when you reverse, altitude, arc brake open | 1.8 arcmin | 1.5 |
| Lost motion when you reverse, azimuth | 1.9 to 2.3 arcmin | 1.5 |

The slip and the lost motion are calculated with an assumed friction of 0.06. Nobody has measured it. The prices are estimates. Only the machined parts start from a real basket, of an earlier version of this design. Because of these five checks, the script ends with exit code 1.

With the motor kit and its end switches the base costs about 810 EUR (estimate, with shipping). **The firmware for the two motors does not exist yet.**

### End switches

```bash
.venv/bin/python end_switches.py
```

It prints the four trip points, the errors that stay after the setting, and how far each roller is pressed at the metal stop. **All 16 checks pass.** This is a calculation on the model: nobody has built or tested the switches.

> [!IMPORTANT]
> **Measure one real switch before you print P05, P15, P16 and P18.** The place of the lever hinge and the height of the lever sheet are not in the data sheet: they were measured on its picture. All sizes of the switch are in the first block of `end_switches.py`. The [base guide](../README.md#printed-parts) has a table: how to measure them, and which difference still works. If yours is outside, change it there and export again: the seats, the slots and the cam follow.

Tighten the two clamp screws of P15 by hand until the pad touches, **then half a turn, not more**. A full 0.1 N·m on both screws would probably break the inner lip of the block (calculated: about 50 MPa across the print layers).

If you change a dimension, run `params.py` first. It checks many things, but **it does not look for parts that touch each other**. Look at the assembly at 20°, 48° and 65°, with the azimuth turned to both ends:

```python
import build123d as bd, model
bd.export_step(model.assembly(lat=65, az=8, kit=True), "try.step")
```

## About the STEP files

- **Threads are plain holes** of the tap-drill diameter. The outside thread of B06 is a plain cylinder. The STEP file alone is not enough for an order: always send the drawing of the part with it.
- **B06 and B08 have two files each.** The plain file is for a shop that only turns the part; you make the saw cuts at home. The other file (`with saw cuts`, `with slit`) shows the finished part.
- **In the two assemblies, belts and belt teeth are plain cylinders and smooth bands.** This keeps each file at 4 MB or less. The files of the single wheels (`Altitude wheel`, `Azimuth pulley (kit)`) have the real teeth. Never print a wheel taken out of an assembly.
- Bought parts are simplified. The mount and the telescope are not drawn.
- **The assembly with the motor kit shows the end switches**, without their cables. There the cam P18 replaces the pointer P11.
- The side parts have no assembly file. The tripod heads and the bought saddle are known only from shop pages, so a drawing of them would look more certain than it is. Measure yours first.
- `Sliding sheet (cutting pattern)` is not a machined part: it is the outline for cutting the PTFE sheet. For cutting by hand, print [`sliding-sheet.pdf`](../pictures/sliding-sheet.pdf).

## About the STL files

- Each part lies the way it should be printed, on z = 0. The altitude wheel lies with its teeth down.
- **`Latitude scale` is a plain plate.** Engraved figures of this size (lines of 0.25 to 0.7 mm) do not print well. Print the plate, then glue on the paper scale, which has the same outline. The paper sheet explains how to place it.
- Printed belt teeth were never tested. Print a short piece of the wheel first and try the belt on it.
- `Azimuth switch block (kit)` lies on its south face. No support: the longest bridge is 19 mm, over the pocket of the nut bar.
- Measure your controller board before you print the box.
