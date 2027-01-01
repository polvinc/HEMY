# Wiring of HEMY v2.1

[Home](../README.md) · [HEMY v2.1](README.md) · [Parts](parts.md) · [Buy](buy.md) · [Build](build.md) · **Wiring** · [Use](use.md) · *[En français](wiring.fr.md)*

Solder on the bench. In the mount, you only push plugs together: the [build guide](build.md) says when.

<img src="pictures/wiring.svg" width="900" alt="All the cables of the mount: supply, foot, power board, ERB board, modules, motors, sensors and saddle">

> [!CAUTION]
> - **12 V only, from 11 to 15 V. Check + and − with a multimeter before the first plug.** The saddle gives the voltage of your supply to your camera. A full LiPo pack of four cells gives 16.8 V: too much.
> - **Supply reversed:** the power board blocks it for the mount, the saddle and the Polar Base (calculated). Under a HEMY v2.0, the base has its own cable and nothing protects it.
> - **Unplug the supply before you open a door.** The push button cuts the mount and the Polar Base, not the saddle. A motor plugged or unplugged with the power on can destroy its driver.

## Fuses

Blade fuses, type MINI. **Never a larger one.** If one blows twice, look for the short circuit.

| Fuse | Value | Where | Protects |
|---|---|---|---|
| **F0** | **15 A** | supply cable, less than 20 cm from the + of the battery. **Compulsory** | the cable, and the wires up to the power board |
| **F1** | **10 A** | [power board](boards/power/README.md), behind the door on the side of the sockets | the saddle, 7.5 A at most in use |
| **F2** | **3 A** | beside F1 | the mount and the Polar Base |
| Base | **2 A** | housing under the mount, from outside | the Polar Base. It must blow before F2: no 3 A here |

Each jack of the saddle also has its own 5 A fuse, soldered on the board.

## The cables

Copper wire only, never copper-clad aluminium. For the 12 V, red is + and black is ground. AWG is the size of a wire: a small number is a thick wire. XH, PA, PAL, PH, ZH and SH are small JST plugs, with their number of contacts.

**The lengths come from the 3D model, without slack:** cut 2 to 3 cm more, try, then shorten. In **bold:** the real length. "65 + 35" = each side of the plug.

| Cable | From | To | Wire | Length, mm | Plugs |
|---|---|---|---|---|---|
| Supply | battery | foot of the mount | 14 AWG | **1500 at most** | XT60, female on the cable |
| INPUT | XT60 of the foot | power board `IN`, through the RA axis | 16 AWG | 170 + 45 | MR30, female on the side of the foot |
| Return for the base | power board `MOUNT +` | fuse holder of the foot, through the RA axis | 22 AWG red, thin insulation | 45 + 170 | the middle contact of INPUT |
| SADDLE | power board `SADDLE` | 12 V board of the saddle, through the DEC axis | 16 AWG | 45 + 150 | XT30, female on the side of the power board |
| Mount | power board `MOUNT` | ERB, contacts 1 and 2 under the green socket | 22 AWG, thin insulation | 115 + 92 | PA 2 power board side, PAL 2 ERB side |
| Push button | power board `BUTTON` | rear plate | 26 AWG, 4 wires | 120 + 40 | PA 4 power board side, PAL 4 button side |
| USB | USB board of the saddle | ERB `J8`, through the DEC axis | shielded USB 2.0, 3.5 mm thick at most, then 26 AWG | 180 + 106 | PA 5 cable side, PAL 5 ERB side, then 4 contacts of 2.54 mm |
| Base, data | GX12 socket, 3 and 4 | ERB pins 4 and 5, through the RA axis | 26 AWG, white and blue | 200 + 125 | the same plug as the USB, contacts 4 and 5 |
| Base, 12 V | +: middle contact of INPUT, 2 A fuse. Ground: XT60 of the foot | GX12 socket, 1 and 2 | 22 AWG | 10 to 30 | GX12-4, male pins |
| RA motor | motor | ERB `GEAR MOTOR` | its 4 wires | 65 + 53 | PAL 4 motor side, PA 4 ERB side, then XH 4 |
| DEC motor | motor | ERB `SELECTOR MOTOR` | its 4 wires | 50 + 47 | PA 4 motor side, PAL 4 ERB side, then XH 4 |
| Brake | brake | D4184 module, `OUT` | its 2 wires, then 26 AWG | 60 + 95 | PAL 3 brake side, PA 3 module side, the middle stays empty |
| RA sensor | sensor | ERB `ENDSTOP` | ready-made lead, cut | 50 | SH 4, XH 3 |
| DEC sensor | sensor | ERB `SENSOR` | ready-made lead, cut | 65 | SH 4, XH 3 |
| 24 V of the brake | the same two points under the green socket | MT3608 `IN` | 24 AWG | 53 | soldered |
| | MT3608 `OUT` | D4184 `IN` | 24 AWG | 20 | soldered, screws |
| Order of the brake | ERB `SERVO` | D4184 `TRIG` and `GND` | 26 AWG, 2 wires | 50 | XH 3, the + stays empty |
| Memory | FRAM module | ERB, pins | 28 AWG, 4 wires | 33 to 43 | strips of 2.54 mm |
| Wi-Fi module | module | ERB, pins | 28 AWG, 4 wires | 40 to 55 | strips of 2.54 mm |
| Wi-Fi antenna | rear plate | Wi-Fi module | thin coaxial | **100** | SMA, U.FL |

- **The Polar Base is fed after the push button.** Its + comes back from the power board: one more wire in the RA axis, no more plug. Measured in the 3D model: the wires take 14 % of the 13.2 mm bore. The hole `MOUNT +` of the board is 1.5 mm wide: the two red 22 AWG wires go in twisted together.
- Supply cable with the wire of the list: 1 m without a joint (one set is enough), or 1.5 m with one soldered and insulated joint in each wire.
- The motors and the brake have a plug in the middle of their cable, so that the rear plate comes off without a soldering iron.
- The two motors have opposite plugs: you cannot swap them.
- **Push button:** the housing on the side of the power board does not pass between the motors. Pass its four contacts bare, then push them into the housing at the open door. To take the power board out, free these four contacts again.
- `GEAR MOTOR` and `SELECTOR MOTOR` are the same on the board, `ENDSTOP`, `SENSOR` and `SERVO` too: **mark the plugs RA MOTOR, DEC MOTOR, RA SENSOR, DEC SENSOR, BRAKE.** A sensor in `SERVO` dies.
- The 1 kΩ resistors of the data wires sit in the wires themselves, 7 cm after the plug, each under a piece of heat-shrink tube.
- The cable from the mount to the Polar Base is on [its page](../polar-base/build.md): 4 wires, 5 mm thick at most, 0.44 m long.

What goes where on the small boards, and how to prepare them: [electronics of HEMY v2.1](boards/erb/README.md). References of the plugs: [connectors-v2.1.csv](boards/erb/connectors-v2.1.csv).

## Contacts

**Trust the contacts, not the colours** of a ready-made lead.

| 12 V | + | Ground |
|---|---|---|
| XT60, XT30 | square end | end with cut corners |
| MR30 | the contact that stands alone | the other end |
| MR30, middle contact | **+ 12 V of the Polar Base,** there only when the button is pressed | |
| Jacks of the saddle, round, 5.5 × 2.1 mm, 4 A at most each | centre | sleeve |

The others, by number of the contact:

| | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **GX12-4,** round plug of the Polar Base | **+ 12 V** | ground | data to the base (white) | data from the base (blue) | |
| **USB and BASE,** 5 contacts | ground | D+ | D− | data to the base | data from the base |
| **Mount,** 2 contacts | **+ 12 V** | ground | | | |
| **Button,** 4 contacts | contact | ground | lamp + | lamp − | |
| **Brake,** 3 contacts | yellow | empty | yellow | | |
| `GEAR MOTOR`, `SELECTOR MOTOR` | black | green | red | blue | |
| `ENDSTOP`, `SENSOR` | signal | ground | + 3.3 V | | |
| `SERVO` | order of the brake | ground | **stays empty, 5 V** | | |
| `J8`, USB | ground | D+ | D− | **stays empty, 5 V** | |
| SH plug at the sensors | ground | + | empty | signal | |

The brake goes either way round. The `J8` numbers and the end to start from: [electronics](boards/erb/README.md#connections). In the USB cable, the 5 V wire is cut and insulated at both ends, the shield is soldered to the ground on the side of the saddle only.

## Tests with the multimeter

Supply unplugged. "Beep" means that the two points are joined.

| Between | Expected |
|---|---|
| **Supply cable:** + of the battery, square end of the XT60 | beep. None without F0 |
| + and − of this cable | no beep |
| **Foot:** + of the XT60, + of INPUT. The same with − | beep |
| Middle contact of INPUT, contact 1 of the GX12 socket | beep. None without the 2 A fuse |
| Middle contact of INPUT, + then − of the XT60 | **no beep** |
| + of the XT60, contact 1 of the GX12 socket | **no beep:** otherwise the button does not cut the base |
| Contact 1 of the GX12 socket, contacts 2, 3 and 4 | **no beep** |
| + of the XT60, then its − and bare metal | no beep |
| **Power board:** its own [tests](boards/power/README.md) | |
| **Saddle:** + of the XT30, + of the three outlets. The same with − | beep |
| + of the XT30, each wire of the USB cable | **no beep:** 12 V would enter the USB |
| − of the XT30, ground of the USB cable | no beep |
| **ERB and modules:** their own [tests](boards/erb/README.md#tests-without-power) | |
| **Mount complete,** F1 and F2 in: each fuse, then − of the XT60 and bare metal | no lasting beep. From the XT60 alone, a short circuit after the power board does not show |
| **Mount complete:** − of the XT60 and bare metal of the body (touch a thread: anodising does not conduct) | write down: beep or no beep |

**First power-up,** without a telescope, on an adjustable bench supply, bought or borrowed: 13 V, limited to 0.5 A. Not on a battery: it does not limit the current. Unplug it before you touch a fuse:

1. F1 and F2 out: 13 V on the supply side of both fuse holders, less than 5 mA.
2. F2 in, button pressed: the button lights and the board starts. The very first start takes 40 seconds.
3. F1 in: 13 V at the three outlets of the saddle, with the right polarity.
4. Polar Base unplugged, its 2 A fuse in. Between contacts 1 and 2 of the GX12 socket: 13 V with the button pressed, less than 3 V with the button released. Between contacts 4 and 2, button pressed: 3.0 to 3.4 V. If not, do not plug the base in.
5. Limit at 3 A: date, time and place, **Home (Reset)**, start tracking, then move each motor.

## Good to know

- **One USB at a time.** The USB-C socket of the ERB and the one of the saddle are the same line: never two computers at once.
- **Jumper JP2 of the ERB stays off for good,** and the 5 V wire of the USB cable stays cut.
- **A new program needs no open door:** [how](../firmware/README.md#hemy-v21).
