# Polar Base – motors, an option

[All upgrades](../../README.md) · [Polar Base](../README.md) · **Motors** · [Order](order.md) · [Build](build.md) · [Use](use.md) · [Firmware](../firmware/README.md) · [KStars](../kstars.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.
>
> The box was never printed. The wiring and the end switches were never tried.

This is the *motor kit*. Two motors turn the same two screws as the hand wheels. One belt per axis goes from the motor straight to the screw. Nothing is machined again, and no load-bearing screw comes off. The hand wheels stay in use when the power is off. By hand, the base works without any of this.

<img src="../pictures/overview-motors.png" width="820" alt="The base with the motor kit and its end switches, seen from the south-west, with the number of each part">

The pictures leave PB- out: `P04` in a picture is PB-P04 on these pages. The flange drawn on top is the one of the [Power kit](../../power/README.md). The v2.0 flange (A11) fits too.

## Is it for me?

| | |
|---|---|
| **You get** | A polar alignment driven by KStars (driver OAPA) or by N.I.N.A. (plug-in Three Point Polar Alignment, TPPA), by USB or Wi-Fi |
| **You do not get** | a smaller lost motion. The belt adds 0.13 arcmin at most and takes nothing away: the friction and the metal are the same as by hand. With motors too, you finish from the same side |
| **You take off** | Only the pointer PB-P11. Keep it |
| **You add** | Two motors with their belts, a printed box on a tripod leg with one bought board (FYSETC E4: ESP32 processor and TMC2209 drivers), three end switches. 10 printed parts in all |
| **Needs** | The [Polar Base](../README.md), built and tested by hand. A 12 V supply, with a cable and a 3 A fuse of its own |
| **Work** | Expert: you solder and test 12 V wiring with a relay, load a firmware, and set the end switches by counting turns |
| **Price** | About 177 EUR (estimate, range 120 to 335 EUR) |

**Next:** 1. [Order](order.md): **ask for the version of the board first.** 2. [Build and test](build.md). 3. [Use](use.md).

> [!WARNING]
> **The [firmware](../firmware/README.md) is written, but it has never run on a real board.** It compiles for both board versions, and it was tried in a simulator on a computer, with the real driver of KStars 3.8.6. It knows the ends of travel only if you tell it where the base stands. So three [end switches](build.md#end-switches) are meant to cut the 12 V of both motors before the metal stops. They are calculated, never tried. They do not replace the main switch, nor somebody beside the base: stay there, with a hand near the main switch.

## Safety

- **The hand wheels turn with the motors**, up to 0.4 turn per second. Keep fingers, hair, scarves and cables away from the wheels, belts and pulleys. Fit the belt covers.
- Fingers also stay out of the gap between the cradle and the cheeks: in normal use the screw pushes with up to about 1000 N (calculated).
- **Never take the arc brake screw out with the telescope on.** It is also the altitude stop. To open it, turn it back only until the stop arm touches the pivot screw.
- **The main switch is the emergency stop.** The end switches do not replace it, and START is not a stop button.
- **Never bypass the end switches:** no wire bridge in the plug END, no wedged START button.
- In normal use, stop the move first, then switch off. When the 12 V is cut with a motor turning, also by an end switch, we calculate 18 V at most on the driver, and it takes 29 V. Still, do not make it a habit.
- Never without the 3 A fuse, never more than 3 A, 11 to 15 V only. The board accepts 24 V, but this kit does not: the fan is a 12 V one.
- Never cover the grille or the slots. If the fan stops, stop using the motors.
- With the main switch ON, a motor can start at any moment, also from another PC or phone. Hands off the wheels.
- **Wi-Fi of the board.** It opens a network `hemy-base-…` with a key of its own, different on each board. Read it with `hemy_base.py … wifi` on the USB cable. Whoever has the key can move the base: the page and the port 2323 ask for no other password. If you only use USB, switch the Wi-Fi off: `wifi off`. Main switch OFF whenever your hands are on the base.
- **Outdoors, a 12 V battery is the best source.** A mains supply must be a closed, double-insulated one, 12 V, 3 A or more. Keep it and every mains plug out of dew and rain, behind a 30 mA residual current device. Never use a laboratory supply outside.

The motors do not raise the payload of the mount:

<!-- same: payload -->
**Weight: 10.7 kg at most at 48° of latitude, 9.8 kg at 43°,** telescope, camera and accessories together, until your own mount has passed the brake test. Calculated.

## Limits of the motors

> [!WARNING]
> **A motor that runs into a stop is strong enough to do damage.** The end switches are meant to stop it before, but they were never tried. At 1.4 A the altitude motor can push with 2540 to 3320 N, and the screw train is calculated for 3000 N. The azimuth motor can push with 1360 to 1770 N, and the nut PB-B08 already lifts at about 550 N. Stay next to the base, one hand on the main switch.
>
> **The stops are screws that also hold the base together:** the four ring screws in azimuth, the arc brake screw in altitude. One stall should not break them, but the margin is small and nothing is calculated for several stalls. After a stall, take the telescope off and put new screws in before you go on.

- **Up to 10 kg, light setting:** 1.0 A rms. **10 to 15 kg, heavy setting:** 1.4 A rms **and the fan**. The margins, and when to use 1.4 A for the azimuth or 1.1 A for both: [table of currents](build.md#set-the-motor-current).
- HEMY itself [never carries more than 13 kg](../../../mount/order/README.md#how-much-it-can-carry). Up to 10 kg, stay with the light setting: at 1.0 A a stall loads the stops about a third less.
- Drive the altitude with the arc brake open where you can: the belt pull is then 21 N in place of 28.
- The belt can be slack at one place of each turn, because a printed wheel is never perfectly round. This does not hurt the aim.
- **At 65°, the altitude belt is only 0.09 mm away from the space of the telescope.** **With the telescope on, never go beyond 65°.** Only the setting and the tests of the end switches go further, telescope off.

## What the firmware does

Everything is **calculated, compiled and simulated, never tried on a board**. The [page of the firmware](../firmware/README.md) lists the tests.

| It must | How |
|---|---|
| use the current of the load | 1000 or 1400 mA, 10 % hold, set again before each move. More than 1500 mA is refused |
| release the motors | no current at power-up, and 5 s after each move |
| have soft limits | 21 and 64°, ± 7°. The whole path of a move is checked before it starts |
| know when the position is not sure | after a power cut, or a cut during a move, it refuses to move and says why |
| move one axis at a time | azimuth first, then altitude |
| let out the force in the screws | small move back at the end: 190 motor steps in azimuth, 320 in altitude (430 heavy). First values, to be set by a test |
| watch the heat of the drivers | it reads them every 2 s, and stops the move when they are too hot. **Only if the board can read them:** `drivers: ok` in `status` |
| stop when the PC is lost | after 5 s without a word during a move |
| keep the OAPA protocol 1 | KStars and TPPA work without a change |

## Not confirmed

- Everything about a V1.3 board: size, pins, jumpers, resistors. Whether the maker still sells the board.
- **The end switches:** their circuit, their trip points and their printed parts are calculated only. No real switch was measured.
- **R1 and F2** are calculated only. R1 lets the relay drop faster than a plain diode, which a relay maker (TE) advises against. F2 limits the current when a switch wire touches 0 V.
- The real sizes of the relay, its socket and the START button.
- The heat of the E4 drivers at 1.0 and 1.4 A rms.
- The friction of the base, so the real dead zone, the right size of the small move back and the real motor margin.
- Whether the USB socket alone powers a V1.3. Check it: main switch OFF, USB plugged in, no light may be on. If one is on, the relay could stay in: then plug the USB in only after START.
- Whether opening the port restarts the board. The firmware is made for it: it keeps its position if it can read that the drivers never lost their 12 V.
- Whether a V1.3 can read its drivers through its single wire (GPIO 15). If not, the firmware works without the watch of heat and power.
- The protection of the 12 V input. The board allows 12 to 24 V, but whether it still works at 11 V was not found.
- The depth of the GX12 sockets, of the main switch and of the gland behind the wall: 14, 18 and 8 mm are assumed, 39 mm are free in front of the relay.
- **The altitude belt has only 0.3 mm of reserve** in the travel of its motor. This is the tolerance of a cheap belt.
- **A firmware and end switches that nobody has tried on a base.** One switch guards both ends of the altitude. The cam PB-P18 and the block PB-P15 hold by friction: if one slips, nothing reports it. At the high end only 0.22° is left after all errors (calculated). Only the [tests](build.md#test-them-with-power) show a fault.

## Sources

- Board, size, pins, voltage: https://fysetc.github.io/E4 and https://github.com/FYSETC/FYSETC-E4 (drawing and pin picture; a STEP file of the board is in its `hardware` folder, not used here).
- OAPA firmware 1.3.7, protocol, defaults, direction rule, backlash modes: https://github.com/michelebergo/oapa-firmware (read again on 24 December 2026).
- TPPA, version 2.2.9.0, names and defaults of the fields, values sent at the connection: https://github.com/isbeorn/nina.plugin.polaralignment (read again on 24 December 2026). Its change log says that automatic alignment with OAPA needs TPPA 2.2.7.0 and firmware 1.3.3 or later.
- Cooling of the TMC2209, no power cut on a turning motor: https://learn.watterott.com/silentstepstick/faq/
- Motors never plugged under power: https://www.farnell.com/datasheets/3119144.pdf
- End switches: Omron data sheet D2SW, https://omronfs.omron.com/en_US/ecb/products/pdf/en-d2sw.pdf
- Relays: data sheets Hongfa HFV4, Panasonic CB and TE F4 A. Diode across a relay coil: TE application note 13C3311.
- Pins, resistors and USB power of a V1.0: schematic "FYSETC E4_V1.0 SCH" in the `hardware` folder of the maker's page above.
- GX12: https://www.olimex.com/Products/Components/Connectors/CONNECTOR-GX12-4/ (12 mm hole, 5 A).
- Torque, ratios, limits, dead zone, prices: design calculation of the Polar Base, in [`params.py`](../cad/params.py). End switches: [`end_switches.py`](../cad/end_switches.py). Steps, currents and heat: our own calculation.
