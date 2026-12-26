# Use the motors of the Polar Base Light

[All upgrades](../../README.md) · [Polar Base Light](../README.md) · [Motors](README.md) · [Order](order.md) · [Build](build.md) · **Use** · [Firmware](../../polar-base/firmware/README.md#the-polar-base-light)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

> [!WARNING]
> **No end switches, and nothing sees the tripod legs.** Stay beside the base, hand on the main switch, as long as a motor can move. Read [Safety](README.md#safety) again.

## Every night

1. Main switch **OFF**. By hand: azimuth in the middle, altitude close to your latitude.
2. Turn the telescope to the places that the alignment will use. **The tube must stay clear of the tripod legs, also 6° further on each side.** On the west side, it must also stay clear of the azimuth motor: respect the [limit of your telescope](README.md#if-the-telescope-comes-too-close). **Below 40° of latitude, this motor must be off the base.**
3. Main switch ON. [Tell the base where it stands](#tell-the-base-where-it-stands).
4. Connect and align: [KStars](../../polar-base/kstars.md#each-evening), or N.I.N.A. with [these settings](../../polar-base/motors/use.md#settings-in-nina). Two differences from these pages: this kit has no START button and no evening test, and a move in azimuth can only end between 5.5° west and 6° east.
5. **Main switch OFF for the rest of the night.** The threads hold the base. Take the azimuth motor off now if your telescope needs its place.

## Tell the base where it stands

The board counts motor steps. It does not see the wheels that you turn by hand, so it moves nothing until it knows the position.

| When | Send with the small program, or use the buttons of the page |
|---|---|
| Once, and after each change of the rod | `rod 104`: the **name** of the threaded rod, 87, 104 or 124. Not its sawn length, which is 9 mm more: 96, 113 or 133 mm |
| Each evening | `gap 23.8 middle`: azimuth in the middle, and the **gap in mm** between the nut under the bar and the yoke, measured **with a caliper** |
| Nobody touched the wheels since last time | `confirm` |

- **Measure the gap to 0.3 mm.** 1 mm of it is about 0.8° of latitude, and at 50.9° only 0.4 mm are left between the soft limit and the metal.
- The firmware refuses a gap that this rod cannot have. That is a wrong rod or a wrong measure: look again, do not force it.
- With the rod of 87 mm (50 to 65°) or 124 mm (20 to 36°), the altitude motor must be **off the base**. Below 40°, the azimuth motor too. The firmware then moves the free axis only, and only when the order asks for this one alone: use the arrows of the page. The automatic correction of KStars is refused, and `Controller aligns` of N.I.N.A. stops with the reason.

## Turn the wheels by hand

Main switch OFF first. Turn slowly: you also turn the motor, 3 or 3.75 times faster. Then tell the base its new place.

## The moves look strange: this is normal

The azimuth loses about 7 arcmin when it changes direction, 13 at worst ([calculated](../cad/README.md#play-of-the-azimuth-screw)). So the firmware always comes from the same side: to go west, it first goes 30 arcmin too far, then returns. That is more than the play that we expect: it also covers a thin nut PL-H08 that got loose, 26 arcmin. **Leave the compensation of KStars and N.I.N.A. off.**

**After `gap … middle`, and after each STOP, make one move of the azimuth before you measure the error.** This first move can be wrong by the whole play, because the screw stands anywhere in it. The next ones are right.

## If a motor buzzes and does not turn

It runs against something.

1. **Main switch OFF at once.**
2. Look where: telescope or cable on the tripod or on a motor, a stop of the altitude, the end of the azimuth.
3. Turn the wheel back by hand, one turn or more.
4. Telescope off. Look at every paint line, at the plate PL-P04 and at both belts. After a stall of the azimuth, take out the hold-down screw on the side of the stop and look if it is bent. Measure the stop sleeve: more than 0.3 mm shorter than new, print another one.
5. Tell the base its place again. Find out why it went so far before you go on.

| You see | It often means |
|---|---|
| `rod not known` | Send `rod 104`, `rod 124` or `rod 87` |
| `position unknown` | Send the gap again |
| The motor shakes without turning | One wire of a coil is in the wrong place, or the current is too low |
| The wheel turns, the aim does not | Normal for up to 6 teeth: the play of the screw. More: set the [thin nut](../build.md#azimuth) again, step 6 |
| The motor turns, the wheel jerks or stands still | The belt jumps: [set it again](build.md#azimuth-motor) |
| The motor turns, its pulley does not | Set screws of the pulley |
| The altitude wheel turns, the gap does not change | **Main switch OFF, telescope off.** The round nut slips in the wheel: do its [joint and its test](../build.md#work-at-home) again |

## Care

Once per season, telescope off, with the [care of the base](../use.md#care):

- [ ] Both belts: no crack, no missing tooth, no black dust, and tight as in the [guide](build.md#altitude-motor)
- [ ] Set screws of both pulleys, paint lines of the two screws PL-K22 and the two screws PL-K19
- [ ] Push the pulley of each motor to the side: no play that you can feel in the shaft
- [ ] Leads, plugs and the fuse holder: no green or white crust from dew

**Please report** what you measured: the real torque of both wheels, the heat of the drivers, the play of the azimuth, and every step of these pages that was wrong.
