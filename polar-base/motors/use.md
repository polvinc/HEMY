# Use the motors of the Polar Base Light

[All upgrades](../../upgrades/README.md) · [Polar Base Light](../README.md) · [Motors](README.md) · [Order](order.md) · [Build](build.md) · **Use** · [Firmware](../firmware/README.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

> [!WARNING]
> **No end switches, and nothing sees the tripod legs.** Stay beside the base, hand on the main switch, as long as a motor can move. Read [Safety](README.md#safety) again.

## Every night

1. Main switch **OFF**. By hand: azimuth in the middle, altitude close to your latitude.
2. Turn the telescope to the places that the alignment will use. **The tube must stay clear of the tripod legs, also 6° further on each side.** On the west side, it must also stay clear of the azimuth motor: respect the [limit of your telescope](README.md#if-the-telescope-comes-too-close). **Below 40° of latitude, this motor must be off the base.**
3. Main switch ON. [Tell the base where it stands](#tell-the-base-where-it-stands).
4. Connect and align: [KStars](../kstars.md#each-evening), or N.I.N.A. with [these settings](#settings-in-nina). A move in azimuth can only end between 5.5° west and 6° east.
5. **Main switch OFF for the rest of the night.** The threads hold the base. Take the azimuth motor off now if your telescope needs its place.

### Settings in N.I.N.A.

In the OAPA panel of TPPA, once:

| Field | Value | Why |
|---|---|---|
| `Calibration Factor`, both axes | **300** | the fixed scale of this base |
| `Factor from` | `Steps/arcmin` | |
| `Speed (steps/s)` | 2000 | |
| `Backlash mode` | `Off` | the firmware does it. Another value is ignored |
| `Move cap (')` | 30 | the largest single correction |
| Run, hold, microsteps | leave them | the firmware ignores them |

Connect the mount first, then OAPA: TPPA looks for the board on all the COM ports, so it is better if the port of the mount is already taken (our advice, not tried). A refused move is only written in the log of N.I.N.A.: **if nothing moves, look at the page of the board.** `Controller aligns` works too, one axis at a time.

## Tell the base where it stands

The board counts motor steps. It does not see the wheels that you turn by hand, so it moves nothing until it knows the position.

| When | Send with the small program, or use the buttons of the page |
|---|---|
| Once, and after each change of the rod | `rod 111`: the **name** of the threaded rod, 91, 104 or 111. Not its whole length, which is 9 mm more: 100, 113 or 120 mm |
| Each evening | `gap 17.7 middle`: azimuth in the middle, and the **gap in mm** between the nut under the bar and the yoke, measured **with a caliper** |
| Nobody touched the wheels since last time | `confirm` |

- **Measure the gap to 0.3 mm.** 1 mm of it is about 0.8° of latitude, and at the upper end only 0.4 mm are left between the soft limit and the metal.
- The firmware refuses a gap that this rod cannot have. That is a wrong rod or a wrong measure: look again, do not force it.
- With the rod of 91 mm, the altitude motor must be **off the base**. Below 40° of latitude, the azimuth motor. The firmware then moves the free axis only, and only when the order asks for this one alone: use the arrows of the page. The automatic correction of KStars is refused, and `Controller aligns` of N.I.N.A. stops with the reason.

## Turn the wheels by hand

Main switch OFF first. Turn slowly: you also turn the motor, 3 or 3.75 times faster. Then tell the base its new place.

## The moves look strange: this is normal

The azimuth loses about 15 arcmin when it changes direction, 11 to 20 ([calculated](../cad/README.md#play-of-the-azimuth-screw)). So the firmware always comes from the same side: to go west, it first goes 30 arcmin too far, then returns. That is more than the largest play that we expect. **Leave the compensation of KStars and N.I.N.A. off.**

**After `gap … middle`, and after each STOP, make one move of the azimuth before you measure the error.** This first move can be wrong by the whole play, because the screw stands anywhere in it. The next ones are right.

## If a motor buzzes and does not turn

It runs against something.

1. **Main switch OFF at once.**
2. Look where: telescope or cable on the tripod or on a motor, a stop of the altitude, the end of the azimuth.
3. Turn the wheel back by hand, one turn or more.
4. Telescope off. Look at every paint line, at the clip PL-P04 and at both belts. After a stall of the azimuth, take out the hold-down screw on the side of the stop and look if it is bent. Measure the stop sleeve: more than 0.3 mm shorter than new, print another one.
5. Tell the base its place again. Find out why it went so far before you go on.

| You see | It often means |
|---|---|
| `rod not known` | Send `rod 91`, `rod 104` or `rod 111` |
| `position unknown` | Send the gap again |
| The motor shakes without turning | One wire of a coil is in the wrong place, or the current is too low |
| The wheel turns, the aim does not | Normal for up to 13 teeth: the play of the screw. More: set the [clamp](../build.md#azimuth) again, step 6 |
| The motor turns, the wheel jerks or stands still | The belt jumps: [set it again](build.md#azimuth-motor) |
| The motor turns, its pulley does not | Set screws of the pulley |
| The altitude wheel turns, the gap does not change | **Main switch OFF, telescope off.** The rod turns with the wheel: look at the two nuts and the washer at the [bar PL-B06](../build.md#altitude), step 7 |

## Care

Once per season, telescope off, with the [care of the base](../use.md#care):

- [ ] Both belts: no crack, no missing tooth, no black dust, and tight as in the [guide](build.md#altitude-motor)
- [ ] Set screws of both pulleys, paint lines of the two screws PL-K22 and the three screws PL-K19
- [ ] Push the pulley of each motor to the side: no play that you can feel in the shaft
- [ ] Leads, plugs and the fuse holder: no green or white crust from dew

**Please report** what you measured: the real torque of both wheels, the heat of the drivers, the play of the azimuth, and every step of these pages that was wrong.
