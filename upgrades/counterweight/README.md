# Counterweight kit – half the torque on RA

[All upgrades](../README.md) · **Counterweight kit** · [Order](order.md) · [Build](build.md) · [Use](use.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.
>
> A plate, four small screws and a bar hold 5 kg in the air, close to your hands and your feet. Before you use this kit, have the design and your work checked too.

This kit puts a weight of 5 kg at most on the side opposite the telescope. RA, the axis that follows the sky, then needs about half the torque (the turning force, in N·m).

You bolt one machined plate from outside over the bottom plate (A06), which stays in place. A 20 mm bar that you buy screws into this plate. Two collars and a knob hold the weight on the bar.

<img src="pictures/counterweight.png" width="760" alt="3D view of the mount with the counterweight kit: a yellow plate on the bottom plate, a grey bar screwed into its centre, a black round weight with its knob, and a collar against the outer face of the weight">

*Yellow: the new plate. Grey and black: bar, collars and weight, which you buy. Blue and red: the Saddle and Power kits. This kit does not need them.*

## Is it for me?

| | |
|---|---|
| **You get** | Less work for the RA motor, brake and reducer. A tripod that is more stable when the tube is on one side, because the weight is on the other side |
| **It does not** | raise the payload. **It changes nothing in DEC,** the other axis: you still balance the tube, and there is still no brake. No promise for guiding: nothing has been measured |
| **You take off** | Only four short screws. Keep them, to go back |
| **You add** | 1 machined plate, 1 bar, 2 collars, 1 weight, 4 screws: about 1.2 kg, plus the weight itself. Check what your tripod and your wedge (the tilted base under the mount) can carry |
| **Needs** | No other kit |
| **Fits with** | All the others. Fit it after those that open the mount: its plate goes on last and comes off first. With the [Polar Base Light](../../polar-base/README.md): not checked |
| **Work** | Medium, then a fixed order every night. Only the bottom plate comes off, but you check the 28 screws of the frame, and you choose four screws by measuring |
| **Price** | No quote yet. First guess: about 150 EUR, with the weight, shipping and tax |
| **Limits** | Weight on the bar: 5 kg at most. Telescope: the box below, never more than 13 kg, and a torque below 20 N·m that you calculate |

**Next:** [check that your telescope is allowed](#is-it-for-my-telescope). Then [order the parts](order.md), [build it](build.md) and [use it](use.md).

> [!WARNING]
> <!-- same: payload -->
> **Weight: 10.7 kg at most at 48° of latitude, 9.8 kg at 43°,** telescope, camera and accessories together, until your own mount has passed the brake test. Calculated.
>
> **This kit does not raise this limit.** If the weight is missing or falls off, the RA brake must still hold the telescope alone: see the [brake test](../../hemy-v2.0/assembly.md#step-18-test-the-brake-without-a-telescope).

## What changes

| | v2.0 mount | With the Counterweight kit |
|---|---|---|
| Bottom plate A06 | held by 2 M4x6 and 2 M3x5 screws | stays in place, under the new plate. 2 **M4x12** and 2 **M3x12** screws hold both |
| Connectors and switch | in the openings of A06 | same place, at the bottom of a window 66.5 × 18 mm and 14 mm deep. The lever of the switch is about 13 mm below the surface |
| Drilling in the mount | – | none. You may have to open the four holes of A06 a little |
| Untwisted mark of the Power kit | – | still visible: the plate stops 5 mm above the underside of main frame A |
| Behind the mount | nothing | a bar of 230 mm and a weight that turn with RA. They sweep a circle with a radius of **33 cm** |

## Is it for my telescope?

### Three conditions first

The telescope must meet all three **without** the counterweight.

1. **The weight limit of the box above,** until your mount has passed the brake test.
   - Between 43 and 48°, use 9.8 kg. Above 48°, keep 10.7 kg. Closer to the equator, use less: the same calculation gives 9.3 kg at 40° and 8.2 kg at 30°.
   - Passed means that RA holds at 87 N in both directions. Do this test **without the counterweight and without the bar**: they would give a false result. Do it again after any work on the RA belt: this belt also carries the brake.
2. **The telescope alone stays below 20 N·m.** You calculate it below. A passed brake test removes condition 1. **It never removes this one.** The [table of the mount](../../hemy-v2.0/order/README.md#how-much-it-can-carry) uses the same 20 N·m, in round steps.
3. **Never more than 13 kg,** whatever the calculation says. It is the [limit of the mount](../../hemy-v2.0/order/README.md#how-much-it-can-carry).

### The rule

Weights in kg, distances in cm.

1. [Balance the tube in DEC](../../hemy-v2.0/first-night.md#before-every-session-balance-the-tube-in-dec).
2. Weigh the telescope as you use it: camera, finder, rings and dovetail bar included.
3. Measure the height of its centre of gravity above the face of the saddle on which the dovetail bar rests. On a refractor, it is about the centre line of the tube, a little higher with equipment on top. **Then add 1 cm, for safety.** The example and the table below already include it.
4. Calculate **T = weight of the telescope × (height + 7.85) + 7**. With the new saddle (Saddle kit), use 8.05 instead of 7.85.
5. Multiply T by the factor of your latitude: this is the torque of the telescope alone, in N·m. It must stay below 20, so T must not go above the last column. If your latitude is between two lines, use the line closer to the equator.

   | Latitude, north or south | Factor | Largest T allowed |
   |---|---|---|
   | 0° | 0.0981 | 203 |
   | 30° | 0.0850 | 235 |
   | 40° | 0.0751 | 266 |
   | 43° | 0.0717 | 278 |
   | 45° | 0.0694 | 288 |
   | 48° | 0.0656 | 304 |
   | 60° | 0.0491 | 407 |

6. Calculate **C = counterweight × distance + 14**. The distance goes from the RA axis to the middle of the weight. **Aim for C = half of T. Never let C go above T:** the weight would then be the heavy side.
7. On the mount, you cannot measure from the RA axis. Measure from the **boss**, the round raised face of the plate on which the bar rests, 7 cm from the RA axis. So: distance from the boss = (T ÷ 2 − 14) ÷ counterweight − 7.
8. Multiply T − C by the same factor: this is the torque that is left with the weight.

### Example: 9 kg, 12 cm, 45° of latitude

| Step | Calculation | Result |
|---|---|---|
| Weight limit | 9 kg, for 9.8 kg allowed | allowed |
| T | 9 × (12 + 7.85) + 7 | 186 |
| Telescope alone | 186 × 0.0694 | 12.9 N·m, below 20: allowed |
| Goal for C | 186 ÷ 2 | 93 |
| Distance to the RA axis, with 3.5 kg | (93 − 14) ÷ 3.5 | 22.6 cm |
| Distance from the boss | 22.6 − 7 | **15.6 cm**, to the middle of the weight |
| Torque with the weight | C = 3.5 × 22.6 + 14 = 93.1, then (186 − 93.1) × 0.0694 | 6.4 N·m, half as much |

### Where the weight may sit

Always measure from the boss:

- near face of the weight: **42 mm at least**. Closer, it would crush the plugs;
- middle of the weight: **180 mm at most**;
- with a wide weight, also leave room for the outer collar. On a 230 mm bar, the middle may be at 215 mm minus half the width of the weight, at most.

**Light telescopes:** if T is below 160, a 5 kg weight is too heavy, even as close as it can go. Take 2 to 3 kg, or no counterweight at all.

### Positions for a few telescopes

Calculated for the v2.0 saddle and a weight 40 mm wide, rounded to 0.5 cm. The heights are examples: measure yours. The torques of the telescope alone agree with the [model of the mount](../../engineering/hemy_model.py).

| Telescope, equipped | Height of the centre of gravity | T | Telescope alone at 43° / 45° / 48° | Allowed? | Counterweight, and its middle from the boss | With the weight, at 45° |
|---|---|---|---|---|---|---|
| Small refractor, 5 kg | 8 cm | 86 | 6.2 / 6.0 / 5.7 N·m | Yes, but the kit brings little | 2 kg at 7.5 cm, or none | 3.0 N·m |
| 80 mm refractor, 7 kg | 10 cm | 132 | 9.5 / 9.2 / 8.7 N·m | Yes, but the kit brings little | 3 kg at 10.5 cm, or none | 4.5 N·m |
| 100 mm refractor, 9 kg | 12 cm | 186 | 13.3 / 12.9 / 12.2 N·m | Yes | 3.5 kg at 15.5 cm, or 5 kg at 9 cm | 6.4 N·m |
| 100 mm refractor, 9 kg | 15 cm | 213 | 15.3 / 14.8 / 14.0 N·m | Yes | 5 kg at 11.5 cm | 7.4 N·m |
| 100 mm refractor, 10 kg | 12 cm | 206 | 14.7 / 14.3 / 13.5 N·m | At 48°: yes. At 43 and 45°: **only after a passed brake test** | 5 kg at 11 cm | 7.0 N·m |
| 100 mm refractor, 11 kg | 12 cm | 225 | 16.2 / 15.6 / 14.8 N·m | **Only after a passed brake test** | 5 kg at 12.5 cm | 7.9 N·m |
| 100 mm refractor, 12 kg | 12 cm | 245 | 17.6 / 17.0 / 16.1 N·m | **Only after a passed brake test** | 5 kg at 14.5 cm | 8.6 N·m |
| 100 mm refractor, 13 kg | 12 cm | 265 | 19.0 / 18.4 / 17.4 N·m | **Only after a passed brake test**, and close to the limit | 5 kg at 16.5 cm | 9.3 N·m |
| 100 mm refractor, 13 kg | 15 cm | 304 | **21.8 / 21.1 / 20.0 N·m** | **NO** | – | – |
| 100 mm refractor, 13 kg | 18 cm | 343 | **24.6 / 23.8 / 22.5 N·m** | **NO** | – | – |
| Any telescope, 15 kg | 18 cm | 395 | **28.3 / 27.4 / 25.9 N·m** | **NO** | – | – |

> [!WARNING]
> **Do not be misled by the torque with the weight.** For the last three lines, 5 kg at 18 cm would bring it down to between 11 and 18 N·m at 45°. This is still **not allowed**: the telescope alone is too much for the brake.
>
> - 13 kg at 15 cm, at 48°: right at the limit of 20 N·m, with no room left. Count it as not allowed: here, this kit is stricter than the table of the mount.
> - 13 kg at 12 cm, at 30°: 22.5 N·m, not allowed. Closer to the equator, the torque is higher.

## Calculated margins

A margin of 2 means that the metal would start to bend under twice this load. This table is for the plate only.

| Load | Margin of the plate | Goal |
|---|---|---|
| Normal use: 5 kg, its middle 18 cm from the boss | 15.1 | 4 |
| Normal use, one M4 screw lost | 7.9 | 4 |
| Push of 300 N (about 30 kg) at the end of the bar: somebody leans on it | 2.0 | 2 |
| Same push, one M4 screw lost | **about 1: the plate may start to bend** | – |

The plate is not the weakest part. These values are calculated too:

- **The bar is the first part that bends.** In annealed 304 stainless steel, its neck, the thin part next to the thread, starts to bend under a push of about 210 to 245 N at its end. Somebody who leans on the bar can bend it.
- **But the screwed joints of the frame can slip before that,** from about 100 to 170 N (10 to 17 kg) at the end of the bar, and earlier if screws are not tight. By calculation, nothing breaks, but the frame can stay shifted, and you must do the polar alignment again. The friction is assumed: the real values can be about half or twice as high. If somebody pushes sideways, the RA axis can turn first, from about 87 N.
- **Bearing of the RA reducer.** With a 10.7 kg telescope, the 5 kg counterweight reduces the moment that tilts this bearing, from about 28 to 20 N·m, but increases the total force, from about 140 to 200 N. This moment is not the torque on the RA axis, whose limit is [given above](#three-conditions-first). Somebody who pushes with 300 N at the end of the bar, along the RA axis, adds about 90 N·m. The limit of this reducer is not known: 124 N·m is the value of a similar model. Almost no margin would be left.
- **Screws.** In the 300 N push, the most loaded M4 screw is pulled with 652 N, and the most loaded M3 with 601 N. In corner cubes of soft aluminium, the threads then have a margin of about 3.2 (M4) and 2.2 (M3) with the shortest screws that this guide accepts.
- **Tightening loads the threads more than leaning.** At the torques of this guide, the margin of the same threads is only about 1.2 to 1.8 (M4) and 1.2 to 1.7 (M3). It depends on the friction and on the length of the screw. Never go above these torques.
- **Setting the mount down hard is worse than leaning.** With the weight on, a drop of only 1.3 cm on hard ground can load the bar with up to about 800 N.

So: **never lift the mount by the bar, never lean on it, and take the weight off before you move the tripod.**

**Do you need thicker lateral plates?** No. In two calculations, 5 mm instead of 3 mm would reduce the bending of the frame by only 3 to 16 %, and would not take load off the screws. But these plates must always be there: without them, the frame would bend at least 8 times more. If a lateral plate, or even one of the [28 screws of the frame](../../hemy-v2.0/assembly.md#the-28-screws-of-the-frame), is missing, fit **neither a telescope nor a counterweight**.

## Not known yet

- The friction in the joints of the frame, and the limit of the RA reducer.
- The room for the bar and the weight above a motorised base, or above the [Polar Base Light](../../polar-base/README.md).
- The side on which RA goes on to about 105°: see [First turn](build.md#first-turn).
- The price, and the threaded end of the bars on sale.
