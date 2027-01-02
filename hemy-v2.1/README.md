# HEMY v2.1: the next mount

[Home](../README.md) · **HEMY v2.1** · [Parts](parts.md) · [Buy](buy.md) · [Build](build.md) · [Wiring](wiring.md) · [Use](use.md) · *[En français](README.fr.md)*

<img src="pictures/hero.jpg" width="900" alt="HEMY v2.1 on its Polar Base and a tripod, with a telescope, at night">

> [!NOTE]
> <!-- same: state -->
> **Designed, drawn and checked in 3D. Nobody has built one yet:** please wait for the first prototype before you order parts. An idea, a remark? [Tell us](https://github.com/polvinc/HEMY/issues).

An **equatorial mount** carries a telescope and turns it slowly round an axis parallel to that of the Earth, so a star stays in the picture. HEMY moves its two axes with **harmonic reducers**, the small and strong gearboxes of industrial robots: the mount stays light, and most telescopes need no counterweight.

The axis that follows the sky is called **RA**. The one that chooses the target is called **DEC**.

## What it does for you

- **One cable.** It brings 12 V to the foot of the mount and does not move all night. The rest goes through the hollow axes.
- **12 V and USB-C beside the telescope.** Your camera and a small computer ride on the tube and plug in there.
- **It finds its start position alone,** with one sensor on each axis.
- **It works with what you have:** a phone, through its own [web page](../firmware/README.md) and without Internet, or a computer with KStars, N.I.N.A. and other astronomy programs.
- **Simple electronics:** one small bought board of about 26 EUR, the same as in the Polar Base. No GPS: your phone or your computer gives the time and the place.
- **It aims at the pole for you,** with the [Polar Base](#the-polar-base).

<img src="pictures/overview.jpg" width="900" alt="The closed mount with nine numbers">

**1** saddle, the clamp that holds the telescope, and its two knobs · **2** sockets, 12 V and USB-C · **3** handle · **4** door · **5** rear plate with the push button · **6** Wi-Fi antenna · **7** counterweight (option) · **8** plug for the 12 V, type XT60 · **9** plug of the Polar Base

## Strong points

- **A closed metal case,** with a seal at every opening.
- **Stiff.** Under the same telescope, its frame bends about 1.5 times less than that of HEMY v2.0.
- **Easy to reach.** Behind the two doors: belts, plugs and fuses. No soldering inside the mount.
- **Protected.** Three fuses in the mount, one on the supply cable.
- **Simple to make.** You order the metal and the plastic online. Hand tools and a soldering iron do the rest.

<img src="pictures/inside.jpg" width="900" alt="The mount with its doors open on both sides, and the names of what one sees">

<img src="pictures/clear-doors-dark.jpg" width="900" alt="The closed mount with its clear doors, on a dark background">

Option: [clear doors](buy.md#clear-doors) in polycarbonate, to see the mount at work. Drawn, never made.

## Figures

| Calculated or read in the 3D model | |
|---|---|
| Weight of the mount, without telescope, base or counterweight | about 4.6 kg |
| Size of the case | 121 × 112 × 129 mm |
| Bar under the telescope | the two usual types, Vixen and Losmandy |
| Reducers | type 17, 1:100, 31 N·m rated (data of the seller) |
| Motors | NEMA 17, with toothed belts |
| Fastest movement | 1.25° per second, motors in quiet mode |
| Start position | found to about 0.1° (estimate) |
| Bending of the frame, telescope of 10.7 kg | 25 to 37 arcsec (1 arcsec = 1/3600°). HEMY v2.0: 36 to 59 |
| Supply | 12 V: **11 to 15 V only.** 10 A or more; 12 A if the saddle gives 7.5 A (calculated) |
| Current at the saddle | 5 A in all at first, 7.5 A at most after the [one-hour test](use.md#the-one-hour-test) |
| Counterweight, for heavy tubes | 5 kg at most, bar of 20 mm |
| Price of the parts, read on 29 to 31 December 2026, before shipping and tax | about 1200 EUR for the mount, about 455 EUR more for the Polar Base with its motors; [less for two or five](buy.md#one-two-or-five-mounts) |

The reducers bend more than the frame. This movement is slow and guiding corrects it.

<img src="pictures/sizes.png" width="900" alt="The mount from two sides, with its sizes in millimetres">

> [!WARNING]
> <!-- same: payload -->
> **Weight: 15 kg at most at 48° of latitude,** telescope, camera and accessories together, with their centre of gravity 15 cm at most from the saddle. Less if it is further out, or if you live nearer the equator. Calculated.
>
> <!-- same: dec -->
> **The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.

Other distances and latitudes: [the table](use.md#how-much-it-can-carry). On the v2.0 of the author, with the same reducers, motors and brake, RA held [59 N·m](../hemy-v2.0/order/README.md#what-was-measured) without slipping.

## One cable

<img src="pictures/one-cable.svg" width="900" alt="Diagram: a battery feeds the mount through one cable with a 15 A fuse. The saddle gives 12 V and USB to the camera and to the computer on the telescope. A round plug feeds and drives the Polar Base">

Through one USB cable, the computer sees two devices: the mount and the Polar Base.

## The Polar Base

Before a night of pictures, the RA axis must point exactly at the celestial pole, the point round which the sky seems to turn. The [Polar Base](../polar-base/README.md) sits between the tripod and the mount, and aims with two motors: KStars or N.I.N.A. takes pictures of the sky, then drives them. Springs hold the aim.

It weighs about 2.6 kg with its motors, and one short cable joins it to HEMY v2.1. Your computer or your phone drives it, through the mount. You prefer another base? The mount also takes a Vixen plate under its foot.

## Where to begin

| | You get |
|---|---|
| 1. [**Buy**](buy.md) | the parts, shop by shop, with the files to send and the price |
| 2. [**Build**](build.md) | the mount, step by step, in 3D pictures, with its [cables](wiring.md) and its [program](../firmware/README.md) |
| 3. [**Use**](use.md) | the tests before the telescope, then your first night |

Read [Look at these first](buy.md#look-at-these-first) before you order anything, and [the electronics](boards/erb/README.md): test them on your table before the mount.

**You also need,** not in the price: a sturdy tripod (for the Polar Base: a 3/8" screw or three M6 on a circle of 60 mm), a 12 V battery or supply of 11 to 15 V, the tools, your telescope; for photos, a guide camera and a computer.

You own a HEMY v2.0? See the [upgrades](../upgrades/README.md) that fit it.

In 3D: [FreeCAD](../freecad/README.md), [SolidCraft](../solidcraft/README.md), [STEP files](step). On paper: [drawings](drawings). A question: [Discord](https://discord.gg/SYYkTSaXZt).
