# Wiring of HEMY v2.1

[Home](../README.md) · [HEMY v2.1](README.md) · [Parts](parts.md) · [Buy](buy.md) · [Build](build.md) · **Wiring** · [Use](use.md) · *[En français](wiring.fr.md)*

Solder on the bench. In the mount, you only push plugs together: the [build guide](build.md) says when.

<img src="pictures/wiring.svg" width="900" alt="All the cables of the mount: supply, foot, fuse board, link board, main board, motors, sensors, antennas and saddle">

> [!CAUTION]
> - **12 V only, from 11 to 15 V. Check + and − with a multimeter before the first plug.** The saddle gives the voltage of your supply to your camera. A full LiPo pack of four cells gives 16.8 V: too much.
> - **A reversed supply can destroy the Polar Base.** The fuse board protects only the mount and the saddle.
> - **Unplug the supply before you open a door.** The push button does not cut the saddle, nor the Polar Base. A motor plugged or unplugged with the power on can destroy its driver.

## Fuses

Blade fuses, type MINI. **Never a larger one.** If one blows twice, look for the short circuit.

| Fuse | Value | Where | Protects |
|---|---|---|---|
| **F0** | **15 A** | supply cable, less than 20 cm from the + of the battery. **Compulsory** | the cable, and the wires up to the fuse board |
| **F1** | **10 A** | fuse board, behind the door on the side of the sockets | the saddle, 7.5 A at most in use |
| **F2** | **5 A** | beside F1 | the mount |
| Base | **3 A** | housing under the mount, from outside | the Polar Base |

Each jack of the saddle also has its own 5 A fuse, soldered on the board.

## The cables

Copper wire only, never copper-clad aluminium. For the 12 V, red is + and black is ground. AWG is the size of a wire: a small number is a thick wire. XH, PA, PAL, PH, ZH and SH are small JST plugs, with their number of contacts.

**The lengths come from the 3D model, without slack:** cut 2 to 3 cm more, try, then shorten. In **bold:** the real length. "65 + 35" = each side of the plug.

| Cable | From | To | Wire | Length, mm | Plugs |
|---|---|---|---|---|---|
| Supply | battery | foot of the mount | 14 AWG | **1500 at most** | XT60, female on the cable |
| INPUT | XT60 of the foot | fuse board `IN`, through the RA axis | 16 AWG | 170 + 45 | MR30, female on the side of the foot |
| SADDLE | fuse board `SADDLE` | 12 V board of the saddle, through the DEC axis | 16 AWG | 45 + 150 | XT30, female on the side of the fuse board |
| Mount | fuse board `IN1` | link board J7 | 22 AWG | 140 | XH 2, red |
| USB | USB board of the saddle | link board J4, through the DEC axis | shielded USB 2.0, 3.5 mm thick at most | 175 + the bare wires | PA 5 |
| Base, 12 V | XT60 of the foot, 3 A fuse | GX12 socket, 1 and 2 | 16 AWG up to the fuse, then 22 | 10 to 30 | GX12-4, male pins |
| Base, data | GX12 socket, 3 and 4 | link board J5, through the RA axis | 26 AWG, white and blue | 240 | PA 2 |
| RA motor | motor | main board `MOT1` | its 4 wires | 65 + 35 | PAL 4 motor side, PA 4 board side |
| DEC motor | motor | main board `MOT2` | its 4 wires | 50 + 38 | PA 4 motor side, PAL 4 board side |
| Brake | brake | brake driver `P3` | its 2 wires | 60 + 77 | PAL 2 brake side, PA 2 board side |
| RA sensor | sensor | link board J8 | ready-made lead | **120** | SH 4, ZH 3 |
| DEC sensor | sensor | link board J9 | ready-made lead | **120** | SH 4, PH 4 |
| Push button | rear plate | link board J6 | 26 AWG, 3 wires | 45 | XH 3, black |
| Wi-Fi module | module | main board `H2` | 28 AWG, 6 wires | **100** | 2 × 4 pins, 2.54 mm |
| Wi-Fi antenna | rear plate | Wi-Fi module | thin coaxial | **100** | SMA, U.FL |
| GPS antenna | top plate | main board `JP1` | its own lead | **100** | U.FL |

- Supply cable with the wire of the list: 1 m without a joint (one set is enough), or 1.5 m with one soldered and insulated joint in each wire.
- The motors and the brake have a plug in the middle of their cable. The lead on the board side ends in a screw terminal, with ferrules (small metal sleeves).
- The two motors have opposite plugs: you cannot swap them.
- The two sensors have the same small plug: **mark the leads RA and DEC.**
- The cable from the mount to the Polar Base is on [its page](../polar-base/build.md): 4 wires, 5 mm thick at most, 0.44 m long.

Most plugs go to the [link board](boards/linkboard/README.md). References: [connectors-v2.1.csv](boards/linkboard/connectors-v2.1.csv).

## Contacts

**Trust the contacts, not the colours** of a ready-made lead.

| 12 V | + | Ground |
|---|---|---|
| XT60, XT30 | square end | end with cut corners |
| MR30 | the contact that stands alone | the other end. The middle stays empty |
| Jacks of the saddle, round, 5.5 × 2.1 mm, 4 A at most each | centre | sleeve |

The others, by number of the contact:

| | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| **GX12-4,** round plug of the Polar Base | **+ 12 V** | ground | data to the base (white) | data from the base (blue) | |
| **J4,** USB | + 5 V | D− | D+ | ground | shield |
| **J5,** Polar Base | to the base | from the base | | | |
| **J6,** button | ground, lamp − | lamp + | contact | | |
| **J7,** 12 V | ground | **+ 12 V** | | | |
| **J8,** RA sensor | ground | + 5 V | signal | | |
| **J9,** DEC sensor | ground | + 5 V | empty | signal | |
| SH plug at the sensors | ground | + 5 V | empty | signal | |
| `MOT1`, `MOT2` | blue | red | black | green | |
| `P3`, brake | yellow | yellow | | | |

J4 to J9: contact 1 has the square pad. The brake goes either way round.

`H2`, Wi-Fi: 1 = RX, 2 = 3.3 V, 3 = IO9, 4 = reset, 7 = ground, 8 = TX, each to the same contact of the module. Cut pins 5 and 6.

## Tests with the multimeter

Supply unplugged. "Beep" means that the two points are joined.

| Between | Expected |
|---|---|
| **Supply cable:** + of the battery, square end of the XT60 | beep. None without F0 |
| + and − of this cable | no beep |
| **Foot:** + of the XT60, + of INPUT. The same with − | beep |
| + of the XT60, contact 1 of the GX12 socket | beep. None without the 3 A fuse |
| Contact 1 of the GX12 socket, contacts 2, 3 and 4 | **no beep** |
| + of the XT60, then its − and bare metal | no beep |
| **Fuse board** without F1 and F2: + of `IN`, right contact of F1 | no beep, never 0 Ω |
| The same on "diode", red lead on `IN` | 0.4 to 0.7 V. Nothing with the leads swapped |
| **Saddle:** + of the XT30, + of the three outlets. The same with − | beep |
| + of the XT30, each contact of the plug J4 | **no beep:** 12 V would enter the USB |
| − of the XT30, contact 4 of the plug J4 | no beep |
| **Mount complete,** F1 and F2 in: each fuse, then − of the XT60 and bare metal | no lasting beep. From the XT60 alone, a short circuit after the fuse board does not show |
| **Mount complete:** − of the XT60 and bare metal of the body (touch a thread: anodising does not conduct) | write down: beep or no beep |

"Right" = parts of the board toward you, its six pads on the left.

**First power-up,** without a telescope, on an adjustable bench supply, bought or borrowed: 13 V, limited to 0.5 A. Not on a battery: it does not limit the current. Unplug it before you touch a fuse:

1. F1 and F2 out: 13 V on the right contact of both fuse holders, less than 5 mA.
2. F2 in, button pressed: the button lights and the board starts.
3. F1 in: 13 V at the three outlets of the saddle, with the right polarity.
4. Polar Base unplugged: 3.0 to 3.4 V between contacts 4 and 2 of the GX12 socket. If not, do not plug the base in.
5. Limit at 5 A: date, time and place, **Home (Reset)**, start tracking, then move each motor.

## Good to know

- **One USB at a time.** To use the socket of the main board, open a door and unplug J4 first.
- **The switch `PS1` of the main board stays on ON for good.**
