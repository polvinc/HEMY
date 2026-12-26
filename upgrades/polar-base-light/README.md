# Polar Base Light – a small alt/az base for HEMY v2.0

[All upgrades](../README.md) · **Polar Base Light** · [Order](order.md) · [Build](build.md) · [Use](use.md) · [Motors](motors/README.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.
>
> This base carries the whole mount and your telescope, above people and equipment. Before anybody makes it or uses it, a qualified person must check the load-bearing design, the files and your work.

This base goes between the tripod and the mount. It tilts and turns the whole mount, so that you can point the RA axis at the celestial pole. You turn it by hand, with one wheel per axis, or with the [motor kit](motors/README.md). It takes the place of the first [Polar Base](../polar-base/README.md), which is too big for this mount: about 1 kg instead of 2.7 kg, for less money.

<img src="pictures/on-the-mount.png" width="820" alt="The same mount v2.0 on the Polar Base, left, and on the Polar Base Light, right, at the same scale and at 48 degrees of latitude">

The same mount on both bases, at the same scale.

## Light, or not?

| | Polar Base Light | [Polar Base](../polar-base/README.md) |
|---|---|---|
| Weight, without motors | **1.05 kg** | 2.7 kg |
| Size at 48°, without the mount | 120 × 123 × 116 mm | 136 × 172 × 147 mm |
| Tripod to the middle of the mount flange, at 48° | **71 mm** | 110 mm |
| Machined parts | 7, all in aluminium, no tight fit | 9, three of them in brass, with tight fits |
| Price for one set, estimated | **about 340 EUR**, or 170 to 190 EUR if a [monthly offer](#price) takes the parts | about 630 EUR |
| Latitude | 20 to 65°, with **one length of threaded rod for each 15°** | 20 to 65° |
| Azimuth | ± 6° | ± 8° |
| One turn of a wheel | altitude 44 to 54 arcmin, azimuth 86 arcmin | about 39 arcmin |
| Motors | [an option](motors/README.md): 20 to 50° only, + 0.7 kg | [an option](../polar-base/motors/README.md), 21 to 64° |
| Made for | the payload of HEMY v2.0 | up to 15 kg on the base |

**Take the Light one** for a mount v2.0. The other one is a study for a larger mount.

## Is it for me?

| | |
|---|---|
| **You get** | A wedge with two fine screws. Springs hold the aim all the time: there is no brake, and nothing to tighten when the pole is found |
| **It is not** | a way to carry more weight. Nobody has made one |
| **You take off** | The Vixen plate under the mount. Keep it. The mount stays closed |
| **You add** | 7 machined parts, 6 printed parts, screws, springs, three needle bearings and a rod end |
| **Fits with** | The v2.0 flange. The flange of the Power kit, with [one thing to check](#will-it-fit). Counterweight kit: not checked |
| **Work** | Medium (our judgement): a hacksaw, a file, a torque wrench, 12 steps, three checks |

**Next:** 1. [Order the parts](order.md). 2. [Build and check](build.md). 3. [Use](use.md). Later, if you like: [motors](motors/README.md). Nothing is machined again for them.

> [!WARNING]
> <!-- same: payload -->
> **Weight: 10.7 kg at most at 48° of latitude, 9.8 kg at 43°,** telescope, camera and accessories together, until your own mount has passed the brake test. Calculated.
>
> **This base does not raise the payload of the mount.** It is calculated for 10.7 kg with the centre of mass 20 cm from the saddle, at 48° of latitude and above, and for 13 kg at 12 cm, at 43° and above. Nearer to the equator, it is calculated only for the lower weights of the [table of the mount](../../mount/order/README.md#how-much-it-can-carry): at 20 cm, 8.7 kg at 35°, 8.2 kg at 30° and 7.5 kg at 20°. Above that, nothing is calculated.

> [!CAUTION]
> **A light tripod can tip over with the telescope on.** This mount has no counterweight, so the telescope hangs to one side, and a light base does not help. Do the [tipping check](build.md#tipping-check) before the first night, and after each change of tripod or telescope.

## How it works

<img src="pictures/section.png" width="900" alt="Section of the base with the name of each part">

- **Altitude.** The tilt plate turns on two screws with a cone point, near the ground. At the other end, it hangs on a threaded rod that does not turn. The blue wheel holds two ordinary nuts and sits in the window of the yoke, on a needle bearing. Disc springs push the upper nut down. It takes the rod with it, and the rod presses the lower nut on the bearing: the play of the thread and of the bearing is gone, in both directions.
- **Azimuth.** The azimuth plate slides on PTFE cloth. Three screws with disc springs press it down. An M6 screw with a blue knob pushes it round, through a standard rod end. A needle bearing on each side of the cheek keeps the knob light.
- **Play.** No part has a tight fit. Cone points, springs and one printed ring take out the play. So any shop can make the parts.

## How it moves, and where it stops

The pictures show the base with its [motors](motors/README.md). By hand, everything is the same: you turn the blue wheel and the blue knob.

**Altitude.** The wheel turns two nuts, and the nuts pull the rod down or push it up. The red circles show what touches at each end.

<img src="pictures/motion-altitude.png" width="1000" alt="Section of the base at 34.4, 43 and 51.5 degrees: the nut at the tip of the rod touches the yoke at the low stop, the sleeve touches it at the high stop">

**Azimuth.** The knob turns a screw in the rod end, and the rod end stays on the tripod plate. So the rest of the base turns.

<img src="pictures/motion-azimuth.png" width="1000" alt="Section seen from above, turned 6.5 degrees west, in the middle, and 6.5 degrees east: at each end, a hold-down screw touches the end of its slot">

**All the limits:**

<img src="pictures/motion-limits.png" width="860" alt="Stops and motor limits for the rods of 122, 104 and 86 mm, and for the azimuth">

## Will it fit

| Your equipment | Does it fit? |
|---|---|
| Tripod with three M6 holes or slots on a 60 mm circle (30 mm from the centre), such as the ZWO AM5 type | Yes, the holes fit: three M6 and the 3/8" centre screw. But a light carbon tripod tips over too easily without a weight under it: do the [tipping check](build.md#tipping-check) |
| Flat top of the tripod head | 125 mm wide at most, also without motors: the azimuth knob turns less than 1 mm above its plane. Measure it before you order |
| Tripod with only a 3/8"-16 centre screw | Yes, tightened **with a key**. Three M6 are better |
| Sky-Watcher EQ5, HEQ5 or EQ6 tripod | Not alone. The [adapter of the Polar Base](../polar-base/options.md#adapter-for-sky-watcher-tripods) was not checked with this base |
| Latitude below 20° or above 65° | No |
| Southern hemisphere | Point the base at the south pole: east and west then change places. Not studied in detail |
| Mount with the v2.0 flange (A11) | Yes, bolted straight on |
| Mount with the flange of the [Power kit](../power/README.md) | Yes, but only about 1 mm stays free between its cable arm and the west cheek (calculated). Put the zip tie on the inner hole of the arm, and look at the cable over the whole range. Its fuse box hangs beside the nut on top of the bar PL-B06: tighten this nut with one flat parallel to the long side of the bar. About 1.7 mm stays free at 48°, 0.6 at 60° (calculated). Above 60°, use a thin nut M6 (PL-H21) there |
| You want to take the mount off quickly | No. The base stays on the mount: you put both on the tripod together |

## Price

In EUR for **one set by hand**. The [motor kit](motors/README.md) is extra: about 137 EUR.

| | Normal price | With the monthly offer, not confirmed |
|---|---|---|
| Seven machined parts | **about 265** | about 95 to 111 |
| Bought and printed parts | about 79 | about 79 |
| **One set** | **about 340** | **about 170 to 190** |

- **Normal price: a real basket at JLCCNC,** 26 December 2026, 6061 without finish: 165.74 EUR for the seven pieces, plus 33 EUR of shipping to France. With 20 % of VAT, that is 238.50 EUR. Duty and the fee of the carrier come on top: about 25 EUR, our estimate. PL-B01, PL-B03 and PL-B05 have changed a little since then.
- **The offer** is the [monthly special of JLCCNC](https://jlccnc.com/events/monthly-cnc-prototyping-subsidy): 2 or 7 USD for a part in 6061, blasted and anodised. You must upload the files **on that page**: the normal basket does not give this price. All parts are drawn to its [published rules](https://jlccnc.com/help/article/special-deal-design-guidelines), but the shop may refuse a part after a look at the file, and nobody has tried yet. **20 pieces a month at most** (read on 26 December 2026; this number changes). This base needs 7.
- The other prices are estimates, tax and shipping included, read on 25 and 26 December 2026. **Build and test one set first.**

**Ready-made latitude bases exist** at 76 to 118 USD for 0.4 to 0.8 kg. We found no measured play, stiffness or safe load for them. If you only want the cheapest wedge, look there first.

## Main figures, calculated

| | |
|---|---|
| Latitude, from stop to stop | rod of 122 mm: 18.8 to 39.3°. Rod of 104 mm: 34.4 to 51.5°. Rod of 86 mm: 48.7 to 66.0° |
| Azimuth, stops | about ± 6.5° |
| Force on the altitude wheel | 0.5 to 0.7 N·m, with telescope. Up to 0.9 if grease and cloth rub more than we assume |
| Force on the azimuth knob | 0.15 to 0.35 N·m, about 10 to 24 N at its rim |
| How far the aim moves for 1 N·m on the telescope | in altitude, about 5 arcsec at 48° and 5.5 to 7 at 20°. To the side, about 4 to 6.5. For comparison, a reducer of the same size moves by 13 to 21, by the catalogue of another make: ours is not measured |
| How far the aim moves when the telescope changes sides | 1 to 2 arcmin to each side, with 10.7 kg at 48° |
| Push of 200 N at the end of the tube (150 N·m) | parts bend, and nothing should come off: an estimate, with little margin at the feet of the cheeks. Take the base apart and check it after that. The azimuth plate starts to lift on its springs at about 65 N·m |

## Known weak points

1. **Azimuth has a dead zone.** When the knob changes direction, the base does not follow at once: about 16 arcmin are lost, 31 at worst. The [table](cad/README.md#play-of-the-azimuth-screw) shows where they come from: the M6 thread first, then the screw that bends, the ball of the rod end and the centre ring. The rod end could also roll round its screw: the small ring PL-P15 stops that. So always finish in the same direction. After the last move, only the friction of the azimuth plate holds the aim: [measure it](build.md#measure-the-friction) once.
2. **The friction of the PTFE cloth is assumed,** not measured: 0.06 to 0.12. With it, the azimuth holds 9 to 18 N·m. Our design gust is 7 N·m: about a wind of 55 to 65 km/h on a refractor of 100 to 130 mm.
3. **One rod for each 15° of latitude.** To change it, telescope and mount must come off.
4. **The six cone screws are held by thin nuts.** If a nut gets loose, the play comes back. Paint marks show it.
5. **Less stiff than our goal** of 50 000 N·m/rad in each direction: about 40 000 in altitude and 35 000 to 37 000 to the side at 48°, 30 000 to 37 000 in altitude at 20°. Flat faces matter most: [rub them](build.md#work-at-home).
6. **The key does not reach the six mount screws** when the base is closed. The base stays on the mount. The six foot screws of the cheeks are hidden too. A feeler gauge finds only a cheek that is very loose, so you also [look for play at the pivot](use.md#care).
7. **The telescope hangs on one M6 rod.** It is screwed 11 mm into the bar, with a nut below and a self-locking nut on top. If the lower nut gets loose, the top nut still keeps the rod in the bar. Nothing takes over if the rod breaks, but the force is small: at most 401 N, that is 20 MPa, about 150 with the bending, for a limit of 640. Both nuts are on the [check list](use.md#care).
8. **The azimuth screw has no swivel in the cheek.** It leans by up to 1.5° at the ends of the range, and less than 3 mm of its thread are left in the rod end at the east stop. There this screw bends: 400 to 600 MPa by a rough hand estimate if the plate rubs a lot, for a limit of 640. So work near the middle, and turn the tripod for the rest, **before the telescope is on.** Never turn, lift or drag the tripod with the telescope on it.
9. **Azimuth is coarser than our goal** of 60 arcmin for one turn: 86.

## Files

The parts are on the [order page](order.md), one by one. The whole base in STEP, at 48°: [complete base](step/HEMY%20Polar%20Base%20Light%20complete%20at%2048%20deg.step?raw=true), [with motors](step/HEMY%20Polar%20Base%20Light%20with%20motors%20complete%20at%2048%20deg.step?raw=true). In these two, the teeth are plain cylinders. Every dimension and all the calculations: [source of the model](cad/README.md).

<img src="pictures/latitudes.png" width="700" alt="The base at 20, 48 and 65 degrees of latitude">
