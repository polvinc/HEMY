# Use the Polar Base

[Home](../README.md) · [Polar Base](README.md) · [Parts](parts.md) · [Buy](buy.md) · [Build](build.md) · **Use** · *[En français](use.fr.md)*

> [!WARNING]
> <!-- same: dec -->
> **The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.
>
> **Never lift, drag or turn the tripod with the telescope on it.** On the tripod, never loosen the threaded rod, a cone screw or a pivot screw: nothing else holds the mount.

## On the tripod

<img src="pictures/tripod.jpg" width="700" alt="The base on a tripod, seen from above: one leg to the south, under the motors">

Telescope off. Mount and base stay together. **A second person holds them until the screw is tight:** they can tip over.

1. **One leg to the south,** under the motors, away from the pole. Level the head. **By hand, without the riser plate:** a head 130 mm across at most, because the azimuth wheel comes 1.7 mm lower than the base. A wider head? Add the riser plate PL-B08 and its four spacers.
2. Tighten the 3/8" screw **with a key,** 12 N·m. It goes 10 to 12 mm deep with the motors, **never more:** a longer one touches the board. By hand: 10 to 16 mm. Or, if your tripod has them, three M6: 5 N·m, 6 to 9 mm deep, never more.
3. Draw a line across the lowest plate and the tripod head: it shows if the base turns. Tie the safety cable from the mount to the tripod head.
4. **Tipping check,** with each new telescope. One person holds it, turned to the side. The other pulls it slowly outward, between two legs, with a luggage scale. A foot gets light below 3 kg? Hang a weight under the tripod. Light tripod of 6 kg, feet 45 cm from the centre: expect to hang 2 to 6 kg. Feet at 60 cm: probably nothing (calculated).

Never skip step 4: with the motors, the mount stands 41 mm higher.

## First aim

1. **Azimuth in its middle:** turn the wheel until the sides of the two plates under the cheeks, PL-B02 and PL-B01, are flush. A fingernail across the joint feels a step of 0.1 mm: that is 0.15°.
2. **Altitude:** turn the wheel until the scale PL-P21 shows your latitude. Read it straight from the south, where the top edge of the yoke PL-B05 crosses the marks: one mark on the left is one degree. Good to about half a degree, enough to start.

   **Finer, and for the board:** the gap in this table, with a caliper along the threaded rod, from the nut under the bar PL-B06 to the metal of the yoke ([section view](pictures/section.png)). The right side of the scale shows it to half a millimetre.

   | Latitude | 31° | 33° | 35° | 38° | 40° | 43° | 45° | 48° | 50° | 55° | 60° |
   |---|---|---|---|---|---|---|---|---|---|---|---|
   | Gap, mm | 39.2 | 36.8 | 34.3 | 30.6 | 28.0 | 24.2 | 21.6 | 17.7 | 15.0 | 8.3 | 1.5 |

3. **North:** turn the tripod until the RA axis points to the pole, within 1°. Then the telescope goes on.

| Rod, to change [on the bench](build.md) | Latitude |
|---|---|
| **104,** 113 mm long, with its stop of two nuts | **36.1 to 52.5°**, all of France |
| **91,** 100 mm long | 46.4 to 60.5° |
| **111,** 120 mm long, with its stop of three nuts | 30.5 to 47.8° |

**Weight at most:** 15 kg from 48° of latitude, 14.9 kg at 43°, 13.3 kg at 35°, 12.5 kg at 30°, with the centre of gravity 15 cm at most from the saddle. Other distances: [the table of the mount](../hemy-v2.1/use.md#how-much-it-can-carry).

## By hand

KStars or N.I.N.A. measures the error, you turn the wheels.

1. Start the polar alignment. KStars: module Align, Polar Alignment. N.I.N.A.: Three Point Polar Alignment.
2. After three images, read both errors.
3. Altitude first, then azimuth. The azimuth ends clockwise.
4. New image. Repeat down to 2 or 3 arcmin.
5. Measure once more from the start.

**With the motors in place, it works too, without a tool and with the hood on.** Main switch off first: belts turn behind the notches. One finger pushes the teeth of the crown, like the wheel of a combination lock:

| Setting | Notch in the hood | Push | One push |
|---|---|---|---|
| **Altitude,** crown PL-P04 | in the roof | to the right as you face north, `LAT +`: the latitude goes up. To the left: down | about 0.15° |
| **Azimuth,** crown PL-P20 | in the west side | up, `W`: the axis goes west. Down, `E`: east | about 0.25° |

A new place, 5° of latitude further? About 35 pushes. Then the board no longer knows where the base stands: [tell it again](#with-the-motors).

| Wheel | One turn | One tooth | Clockwise |
|---|---|---|---|
| **Altitude** | 44 to 49 arcmin | less than 1 | seen from above: the axis goes **down** |
| **Azimuth** | 99 arcmin | 1.6 | seen from the wheel: the axis goes **west** |

**Azimuth: always finish clockwise.** Too far? Go back a third of a turn and come again: this hides the play. Stop at 2 or 3 arcmin: the autoguiding does the rest.

## With the motors

> [!CAUTION]
> **No end switches: the base only knows what you tell it.** Keep a hand on the main switch, on the south side: it is the emergency stop. Switch it off once the pole is found. Never plug or unplug a motor with the 12 V on.
>
> **With HEMY v2.1, the base never moves at the same time as the mount:** during a goto or a move by hand it refuses, and stops if it was moving. It also stops, in less than a second, if the mount goes off. The push button of the mount cuts both: at the next switch-on, confirm where the base stands.

The program of the board was only tried on a simulated base: do its [first start](erb/firmware/README.md#first-start) with the motors on the table.

**First, tell the base where it stands.** With HEMY v2.1, on your phone: [web page of the mount](../firmware/README.md#the-web-page), tab **Base.** It also has arrows to move the base, and STOP. Without it, KStars closed, use [hemy_base.py](firmware/tools/hemy_base.py) in a terminal (needs Python 3). NAME is the USB port of the base, or the second port of the mount, `COM5` for example. On Windows, type once `python -m pip install pyserial`:

| When | `python3 hemy_base.py --port NAME` and |
|---|---|
| Once, and with a new rod | `rod 104`, `rod 91` or `rod 111` |
| Each evening | `gap 17.7 middle`, with **your** gap, to 0.3 mm |
| Wheels not touched | `confirm` |

Then the settings. Those of KStars were tried with a simulated base:

| | KStars, module Align | N.I.N.A., Three Point Polar Alignment |
|---|---|---|
| Version | **3.8.6 or later:** 3.8.2 to 3.8.5 correct the wrong way round. On Linux, INDI 2.2.6 or later | – |
| Device | auxiliary `OAPA`, 115200 baud, `Auto Search` off | panel OAPA, mount connected first |
| Calibration, speed | **300** and **300**, 2000 | **300** twice, `Steps/arcmin`, 2000 |
| Correction | automatic, `Auto Change Direction` **off**, `Success Threshold` **2**, timeout 300 s | backlash `Off`, move cap 30 |

Port: the second one of HEMY v2.1, else the USB of the base.

**In KStars:** Polar Alignment, method Plate Solve, **Start.** After the three images, **Refresh:** the base corrects down to 2 arcmin. It moved by more than 1°? Start again.

Single moves in KStars: fill in both axes, 10° at most. Else it repeats the last move.

| You see | Do |
|---|---|
| more than 3° of error, `beyond the soft limits` | telescope off, turn the tripod |
| `rod not known`, `position unknown` | tell the base where it stands |
| `the drivers do not answer` | look at the main switch and the fuse |
| **a motor buzzes** | **main switch off at once.** Turn the wheel back by hand, find what touches, measure the gap again |

## A large telescope

The hood of the motors goes a little beyond the face of the saddle, more and more at higher latitudes. Keep this room between the tube and that face:

| Latitude | HEMY v2.1 | HEMY v2.0 |
|---|---|---|
| up to 48° | **10 mm** | **20 mm** |
| 48 to 57° | **20 mm** | **30 mm** |
| above 57° | **25 mm** | **35 mm** |

5 mm of margin are counted in. The bar and the rings of a telescope often give enough. Tie the cable as in [step 21](build.md#21-the-hood-over-the-motors). By day, turn the mount slowly to both sides and look.

## Transport and care

Telescope off, 12 V off. Two people take mount and base off together, and lay them down. On arrival, measure the gap again.

Each season, and after a shock:

- [ ] paint lines straight, crown of the altitude wheel and safety cable whole
- [ ] no play when you push the tilt plate
- [ ] belts tight and whole, plugs dry
- [ ] grease on both threads, none on the PTFE sheet

**After a fall,** take the base apart. Never use a bent or cracked part again.
