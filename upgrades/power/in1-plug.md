[Home](../../README.md) · [All upgrades](../README.md) · [Power kit](README.md) · [Buy](buy.md) · [Build](build.md) · [Use](use.md) · **IN1 plug board** · *[En français](in1-plug.fr.md)*

# IN1 plug board: the 12 V cannot go in backwards

An option for the [Power kit](README.md). `IN1` is the 12 V input of the main board. Its plug has no key: reversed, it can destroy the board. This small board stays in `IN1`, and the lead plugs into it, one way only.

- It cannot go into `IN1` the wrong way round, nor into `U13` (USB) or `H2` (Wi-Fi) by mistake: extra pins stop it (checked in 3D).
- You check the + once, on the bench.
- It carries the two capacitors.

<img src="pictures/in1-plug-mounted.png" width="900" alt="The green board seated in IN1, between the brake terminal P3, the DC jack DC1 and the power switch PS1, seen from the motors and in perspective">

*J2: plug of the lead. P3: brake. DC1: jack. PS1: switch.*

## Measure first

Supply unplugged, mount open as in [step 26](build.md#prepare-the-wires-inside-the-mount). If yours is different, do not order it.

| What | Good |
|---|---|
| `IN1` | a socket with two holes, 8.0 to 9.0 mm high |
| Power switch | lower than this socket |
| From the main board to the top of the RA motor, mount closed (modelling clay) | 16 mm at least |

## Buy

The bare board PW-IN1 is on [Buy](buy.md#3-boards). The lead: Molex **219657-2022**, 150 mm, one plug and two bare wires. Not 219656-2022.

| Buy | Part | Select this | Shop |
|---|---|---|---|
| 1 | C1 | Panasonic EEEFT1V470AR, 47 µF 35 V | [LCSC](https://www.lcsc.com/product-detail/C193627.html), or [DigiKey](https://www.digikey.fr/en/products/detail/panasonic-industry/EEE-FT1V470AR/2652045) |
| 1 | C2 | TDK CGA5L1X7R1H106KT0Y0N, 10 µF 50 V | [LCSC](https://www.lcsc.com/product-detail/C531431.html) |
| 1 | D1 | SS54, SMA | [LCSC](https://www.lcsc.com/product-detail/C22452.html) |
| 1 | J1 | Samtec TSW-102-07-G-S | [LCSC](https://www.lcsc.com/product-detail/C7402729.html) |
| 1 | J2 | Molex 205338-0002 | [LCSC](https://www.lcsc.com/product-detail/C17575002.html) |
| 2 | K2, K3 | XFCN PZ254V-11-02P | [LCSC](https://www.lcsc.com/product-detail/C492401.html) |
| 1 | K1 | XFCN PZ254V-11-01P | [LCSC](https://www.lcsc.com/product-detail/C492400.html) |

No other length for J1 and K1 to K3, no other height for C1.

## On the bench

In place of the `IN1` pair in [step 14](build.md#fuse-board).

1. Solder and check the board: [its notes](boards/in1-plug/README.md#solder-it-by-hand).
2. Push the lead into J2. **Find the + with the multimeter, not by the colour:** it beeps with contact 2 of J1, the pins that go into `IN1`. Mark it red.
3. Cut the lead at 110 mm. Solder it to `IN1` of the fuse board, **+ on the rounded pad**.
4. **Compulsory:** board in the air, F2 in place, 13 V on `IN`, limited to **0.5 A**. Contact 2 of J1 must read +13 V. If the supply goes into limitation, unplug it and look for the fault.
5. Supply off, F2 out, pins wrapped in tape.

## In the mount

In [step 35](build.md#close-the-top), F2 out. Brake wires first, on the side of the opening: **none between this board and the RA motor**, only 2 mm are left there. Polyimide tape on the DEC motor, facing the board. Push the board straight into `IN1`, word HEMY towards the motors. It stops 3 to 6 mm too high? Wrong place: do not force it. Clip the lead under the screw of the Teensy.

With the power on, turn the switch off once: **the mount must go off.**

> [!CAUTION]
> **Unplug the supply before you pull the board out:** its pins are bare. **Take F2 out before you remove a motor driver:** the board also fits its empty socket.
