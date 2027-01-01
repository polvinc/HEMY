# Polar Base

[Home](../README.md) · **Polar Base** · [Parts](parts.md) · [Buy](buy.md) · [Build](build.md) · [Use](use.md) · *[En français](README.fr.md)*

**The computer aims your mount at the pole. No more nudging the tripod.**

A mount follows the sky only if its RA axis points at the celestial pole, the point round which the sky seems to turn. This is polar alignment. The Polar Base sits between the tripod and the mount. Two small motors tilt and turn the whole mount. KStars or N.I.N.A., two free programs, take a few pictures of the sky and measure the error. The base corrects it.

<img src="pictures/hero.jpg" width="900" alt="The Polar Base alone, seen from the south: the plate that carries the mount, the hood over the two motors, and the electronics under them">

> [!NOTE]
> <!-- same: state -->
> **Designed, drawn and checked in 3D. Nobody has built one yet:** please wait for the first prototype before you order parts. An idea, a remark? [Tell us](https://github.com/polvinc/HEMY/issues).
>
> **The pictures and the film still show the base as it was before 1 January 2027.** The text, the tables, the drawings and the 3D files show the new one: lower, with a needle bearing and the electronics on the side.
>
> **The [program](erb/firmware/README.md) that drives the motors is ready, but was only tried on a simulated base.** The base also works by hand: you can buy the motors and the board later.

## Why you will like it

- **Nothing to lock.** Springs hold the aim. When the pole is found, you have finished.
- **It holds without power.** Two threads carry the load, not the motors.
- **Everything is covered.** One hood over both motors, their belts and their pulleys. The electronics have their own box on the east side: one screw opens it, the base stays as it is.
- **Nothing hangs below the tripod head.** One plate lies on the tripod, with or without the motors. The mount stands 73 mm above it at 48° of latitude.
- **A wide needle bearing carries the azimuth.** 70 × 95 mm, bought ready made. Three screws with springs keep it pressed.
- **Room for a large telescope.** Both motors stand side by side on the south side. With HEMY v2.1 at 48° of latitude, wherever the mount turns, the base comes at most 7 mm beyond the face of the saddle, the clamp of the telescope.
- **One cable** from HEMY v2.1 brings the 12 V and the orders.
- **Small and light:** 1.7 kg by hand, about 2.6 kg with motors, electronics and hood.
- **Easy to make.** No glue, no tight fit, bought toothed wheels and belts. Everything comes apart again.
- **It also works by hand,** even with its motors: main switch off, one finger turns both crowns through the notches of the hood. No tool. A scale shows the latitude.
- **The motors can come later.**

<img src="pictures/clearance.jpg" width="700" alt="Seen from the south, with a large tube on the mount: the hood of the motors stays clear of the tube">

## How it works

<img src="pictures/motions.jpg" width="900" alt="The two movements with arrows: the altitude wheel tilts the mount, the azimuth wheel turns it">

- **Altitude, up and down:** the wheel is the nut of a threaded rod. It turns, the rod goes up or down, and the mount tilts.
- **Azimuth, left and right:** the wheel turns a screw that pushes the upper part round. It turns on a needle bearing, and a ball bearing keeps it centred.

Each motor turns its wheel with a toothed belt. **See the wheels, the belts and the pivots move:** [film](../media/hemy-v2.1-film/HEMY-v2.1-film-en.mp4), from 2 min 01. **By hand, with one finger:** from 3 min 07.

<img src="pictures/overview.jpg" width="900" alt="The base with numbers from 1 to 12, on the left with its hood drawn as glass">

| | | | |
|---|---|---|---|
| **1** | tripod plate | **6** | azimuth wheel |
| **2** | azimuth plate | **7** | altitude motor |
| **3** | cheeks | **8** | azimuth motor |
| **4** | tilt plate, carries the mount | **9** | electronics: now in a box on the east cheek |
| **5** | altitude wheel | **10** | springs of the hold-down screws |
| **11** | riser plate and its four spacers: no longer there | **12** | hood of the motors, drawn as glass in the left picture |

## Figures, calculated

1° = 60 arcmin, 1 arcmin = 60 arcsec.

| | |
|---|---|
| Latitude | 30.5 to 60.5°. One threaded rod does 36.1 to 52.5°, all of France; two more, sawn from the same bar, do the rest |
| Azimuth | ± 6° |
| One turn of a wheel | altitude 44 to 50 arcmin, azimuth 70 |
| One full step of a motor | altitude 2.7 arcsec, azimuth 5.6 |
| Play when you turn back | altitude 0 to 0.5 arcmin, cone screws and clamps set as in steps 9 and 17; azimuth 1.7 to 3.3, with a counter nut on springs: always finish in the same direction |
| 1 N·m on the telescope moves the aim by | 5.8 arcsec in altitude, 3.7 to the side, with or without the motors. Under HEMY v2.1 (eight screws) |
| Size at 48° | with motors 156 × 203 × 130 mm, by hand 126 × 146 × 130 |
| Parts to make | with motors 8 in aluminium and 10 printed, by hand 7 and 3 |

> [!WARNING]
> **The base carries what the mount carries: 15 kg at most at 48° of latitude,** telescope, camera and accessories together, with their centre of gravity 15 cm at most from the saddle. Other distances and latitudes: [the table of the mount](../hemy-v2.1/use.md#how-much-it-can-carry). Calculated.

## What it fits

| You have | |
|---|---|
| **HEMY v2.1** | Made for it. Its own cable, no other wire on the tripod |
| **HEMY v2.0** | Yes, in place of the Vixen plate. Orders by USB, 12 V by a separate cable with a 3 A fuse. With the flange of the [Power kit](../upgrades/power/README.md), two more screws: about 1.6 times stiffer to the side. |
| **Another mount** | If you draw the plate PL-B04 again, with the holes of its foot |
| **Tripod** | Three M6 on a circle of 60 mm, or a 3/8" screw. Any head: nothing hangs below the base |
| **A large tube** | Yes. Keep some room between the tube and the saddle: at 48° of latitude, [15 mm with HEMY v2.1, 25 mm with v2.0](use.md#a-large-telescope). More at higher latitudes |

The base is not waterproof, even with its hood: put it out for the night, not for the season.

## The electronics

<img src="pictures/wiring.svg" width="800" alt="Diagram: the ERB board, the two motors, and the cable of the mount or 12 V and USB">

One board drives both motors: a **FYSETC ERB V2.0**. Its program comes from [OAPA](https://github.com/michelebergo/oapa-firmware) by Michele Bergo: thank you! KStars and N.I.N.A. already know OAPA. [The version for this board](erb/firmware/README.md) also obeys your phone, through HEMY v2.1. First, [try your board on the table](erb/README.md).

**Option: two home sensors.** They will let the base find azimuth 0° and latitude 47° when you ask for it. They are drawn, their program is not written yet.

## Go on

**[See every part with its number](parts.md)** → **[Buy](buy.md)** → **[Build](build.md)** → **[Use](use.md)**

Look closer: [complete base in 3D, STEP](step/HEMY%20Polar%20Base%20complete%20at%2048%20deg.step?raw=true) · [FreeCAD](../freecad/README.md) · [calculations and checks](cad/README.md)
