# Use the motors of the Polar Base Light

[All upgrades](../../README.md) · [Polar Base Light](../README.md) · [Motors](README.md) · [Order](order.md) · [Build](build.md) · **Use** · [Firmware](../../polar-base/firmware/README.md#the-polar-base-light)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

> [!WARNING]
> **No end switches, and nothing sees the tripod legs.** Stay beside the base, hand on the main switch, as long as a motor can move. Read [Safety](README.md#safety) again.

## Every night

1. Main switch **OFF**. By hand: azimuth in the middle, altitude close to your latitude.
2. Turn the telescope to the places that the alignment will use. **The tube must stay clear of the tripod legs, also 6° further on each side.** On the west side, it must also stay clear of the azimuth motor: respect the [limit of your telescope](README.md#if-the-telescope-comes-too-close).
3. Main switch ON. [Tell the base where it stands](#tell-the-base-where-it-stands).
4. Connect and align: [KStars](../../polar-base/kstars.md#each-evening), or N.I.N.A. with [these settings](../../polar-base/motors/use.md#settings-in-nina). Two differences from these pages: this kit has no START button and no evening test, and a move in azimuth can only end between 4.9° west and 5.5° east.
5. **Main switch OFF for the rest of the night.** The threads hold the base. Take the azimuth motor off now if your telescope needs its place.

## Tell the base where it stands

The board counts motor steps. It does not see the wheels that you turn by hand, so it moves nothing until it knows the position.

| When | Send with the small program, or use the buttons of the page |
|---|---|
| Once, and after each change of the rod | `rod 104`: the **name** of the threaded rod, 86, 104 or 122. Not its sawn length, which is 9 mm more: 95, 113 or 131 mm |
| Each evening | `gap 24.0 middle`: azimuth in the middle, and the **gap in mm** between the nut under the bar and the yoke, measured with a ruler |
| Nobody touched the wheels since last time | `confirm` |

- 1 mm of the gap is about 0.8° of latitude: measure to half a millimetre.
- The firmware refuses a gap that this rod cannot have. That is a wrong rod or a wrong measure: look again, do not force it.
- With the rod of 86 mm (50 to 65°), the altitude motor must be **off the base**. The firmware then moves the azimuth only, and only when the order asks for no altitude: use the arrows of the page. The automatic correction of KStars is refused, and `Controller aligns` of N.I.N.A. stops with the reason.

## Turn the wheels by hand

Main switch OFF first. Turn slowly: you also turn the motor, 3 or 4.6 times faster. For the altitude, the knob on the pinion is easier to reach than the wheel. Then tell the base its new place.

## The moves look strange: this is normal

The azimuth screw loses about 16 arcmin when it changes direction (31 at worst, [calculated](../cad/README.md#play-of-the-azimuth-screw)). So the firmware always comes from the same side: to go west, it first goes 34 arcmin too far, then returns. That is more than the worst play that we calculated. If your base loses more than 34, corrections to the east still arrive, but small corrections to the west need several tries: look for the [reason](../cad/README.md#play-of-the-azimuth-screw). A correction of 5 arcmin or less can take up to 7 seconds in the simulation. **Leave the compensation of KStars and N.I.N.A. off.**

**After `gap … middle`, and after each STOP, make one move of the azimuth before you measure the error.** This first move can be wrong by up to 31 arcmin, because the screw stands anywhere in its play. The next ones are right.

## If a motor buzzes and does not turn

It runs against something.

1. **Main switch OFF at once.**
2. Look where: telescope or cable on the tripod or on a motor, a stop of the altitude, the end of the azimuth.
3. Turn the wheel back by hand, one turn or more.
4. Telescope off. Look at every paint line, also the one of the rod end screw PL-H02 (10 mm spanner from the south, altitude motor off first), the clip PL-P04, the centre ring and the teeth of the pinion. Measure the stop sleeve: more than 0.3 mm shorter than new, print another one.
5. Tell the base its place again. Find out why it went so far before you go on.

| You see | It often means |
|---|---|
| `rod not known` | Send `rod 104`, `rod 122` or `rod 86` |
| `position unknown` | Send the gap again |
| The motor shakes without turning | One wire of a coil is in the wrong place, or the current is too low |
| The knob turns, the aim does not | Normal for up to a third of a turn: the play of the screw. More: the belt jumps, [set it again](build.md#azimuth-motor) |
| The motor turns, the wheel does not | Set screw of the pinion or of the pulley |

## Care

Once per season, telescope off, with the [care of the base](../use.md#care):

- [ ] Teeth of the pinion and of the wheel: no crack, no dust. No grease
- [ ] Play of the gear and tension of the belt, as in the [guide](build.md#altitude-motor)
- [ ] Push the pinion of the altitude motor to the side: no play that you can feel in the shaft. If there is, the front bearing is worn: change this motor
- [ ] Set screws of pinion and pulley, paint lines of the four screws M4
- [ ] Leads, plugs and the fuse holder: no green or white crust from dew

**Please report** what you measured: the real torque of both wheels, the heat of the drivers, the play of the gear, and every step of these pages that was wrong.
