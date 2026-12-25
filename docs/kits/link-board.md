# Link board – both USB sockets and the sensors

*[En français](link-board.fr.md) · [All the kits](README.md)*

> [!IMPORTANT]
> **Prototype: never made, never fitted.** Everything is calculated or checked on the 3D model. The cable lengths are first values, to be tried. Do the [bench tests](../../hardware/pcb/v2.2/linkboard/README.md#bench-tests) first.

This small board replaces the USB adapter `PCB09`. It is for kits [v2.2](v2.2-saddle.md) and [v2.5](v2.5-homing.md), together or separately.

- **The USB socket of the main board works again with the saddle connected.** Without this board, the cable of the saddle silences it.
- The USB cable of the saddle unplugs: nothing to unsolder when you take the drawer out.
- The two sensors of kit v2.5 have plugs. Four wires are left to solder on `H1`, instead of six.

<img src="pictures/link-board-mounted.png" width="820" alt="3D view from below: the link board is plugged under the main board, between the motor drivers and the DEC motor. J3 and J4 look at the DEC pulley, J2 looks away from the DEC motor, J5 is on the other side of the board">

*3D view from below, motors hidden. 1: terminals of the RA motor. 2: terminals of the DEC motor. 3: large DEC pulley.*

## Using both USB sockets

| Computers connected | Who controls the mount |
|---|---|
| main board only | that one |
| saddle only | that one |
| both | **always the one on the main board.** The other one sees nothing |
| the one on the main board is unplugged | the one on the saddle takes over by itself, in a second or two. Reconnect your software |

> [!WARNING]
> **Before you plug a computer into the main board, unplug the USB cable of the saddle.** Leave the mount switched on. Wait until this computer sees the mount. Then plug the saddle back in.
>
> With a USB-C to USB-C cable, a computer does not connect if it already finds 5 V on the socket. Both computers then lose the mount, without damage. If that happens: unplug both, then plug the main board side first.

- When you have finished, unplug the cable **at the main board**, not at the computer. A cable left there with its other end free disturbs the saddle.
- Do not leave a computer that is switched off on the socket of the main board.
- A hub on the main board must have its own power supply.
- Leave the option `HEMY_USB_FULL_SPEED` on `OFF`.

## Parts

| Part | Quantity | Use |
|---|---|---|
| [Link board](../../hardware/pcb/v2.2/linkboard/README.md) | 1 | Plugs into `U13` |
| JST GH housing, 5 contacts, GHR-05V-S | 1 | USB cable of the saddle |
| 28 AWG wires already crimped for JST GH | 5 | Same use. Do not crimp them yourself without the right tool |
| Cable with a JST SH 4-pin plug, 100 mm ("Qwiic") | 1 | Wires to `H1` |
| Cables with **two** JST SH 4-pin plugs, 300 and 200 mm | 1 of each | RA and DEC sensors of kit v2.5. They replace the two one-plug cables of that kit |

Keep the 11 mm spacer and its M3x6 screw.

## On the bench

### USB board of the saddle

1. Close **JP1** with a drop of solder. **With the old PCB09 adapter, JP1 must stay open:** otherwise the 5 V of two computers can be joined.
   Check, nothing plugged in: **red** probe on P5, **black** probe on the end of R3 nearest R2. It must beep.

### USB cable

These steps replace steps 20 to 24 of the bench part of the [v2.2 guide](v2.2-saddle.md#usb-cable-and-adapter).

2. Measure **110 mm from the end of the DEC tube to the back of the GH plug**. This is a first value. Cut the cable so that its jacket ends 28 mm before the plug.
3. Cut the crimped wires to 20 mm. Solder them end to end to the wires of the cable, with a thin heat-shrink sleeve on each. Push them into the housing:

   | Contact | Signal | Wire of the USB cable |
   |---|---|---|
   | 1 | +5 V | red |
   | 2 | D− | white |
   | 3 | D+ | green |
   | 4 | ground | black |
   | 5 | shield | drain wire or braid, with a short insulated wire |

   > [!CAUTION]
   > - **Never join the shield (5) and the ground (4):** the fuse of the board would be useless.
   > - Trust the contacts, not the colours of the wires that you bought.

4. Put a strip of tape round the jacket of the cable, its middle **34 mm** from the back of the plug. This mark goes under the upper tie.

### Wires to H1

The main board must be on the table: take the top plate off with its board, as in [chapter 1 of the v2.5 guide](v2.5-homing.md).

5. Cut one plug off the 100 mm cable. Keep 60 to 70 mm of wire on the other plug. Solder to `H1`:

   | Contact of the plug | Usual colour | H1 pin |
   |---|---|---|
   | 1 | black | **1**, the square pad |
   | 2 | red | **7** |
   | 3 | blue | **3**, RA sensor |
   | 4 | yellow | **4**, DEC sensor |

   **Do not cut the blue wire:** here it is used. Solder these four wires even without kit v2.5. They tell the board when the mount is switched off, so that it sends no 5 V to the Teensy.

### Multimeter checks

Nothing is plugged in. Pull the drawer out by 25 mm to reach the pads of the USB board.

6. **GH plug out of the board.** These must beep, one to one: P5 with contact 1, P4 with 2, P3 with 3, P2 with 4, P1 with 5. **No** other beep, above all between 4 and 5. **Do not skip this check:** a +5 V and a ground that are swapped can destroy your computer.
7. **No** beep between + of the XT60 socket and any contact of the GH plug. No beep between − of the XT60 socket and contact 4.
8. Do steps 26 to 28 of the bench part of the v2.2 guide. In step 28, the shell of the USB-C socket must beep with contact 4 of the GH plug.
9. On `H1`, these pairs must **not** beep: 1-3, 1-7, 2-4, 3-4, 3-5, 4-6, 5-7.

## In the mount

Supply and USB cables unplugged. Follow the guide of your kit. At the step where it plugs the USB adapter in, do this:

1. **Move the cables of the GPS and Wi-Fi antennas aside** and tie them. Today they go through the place of the board, between the two drivers.
2. Screw in the wires of the DEC motor and tighten them: the board will hide their screws.
3. Put a piece of polyimide tape on **F1**, on the back of the board. In a fault, it reaches 125 °C. Lead the `H1` wires beside it, not over it.
4. Plug the `H1` plug into **J5**, on the back of the board.
5. Plug the board fully into `U13`, then tighten its M3x6 screw gently. If the hole does not face the spacer, the board is in the wrong place: take it out. Never use the board without its screw.
6. Kit v2.5: plug the **RA sensor into J3** and the **DEC sensor into J4**. Put a dot of a different colour on each plug and beside its socket.

   > [!CAUTION]
   > The DEC pulley and belt turn just below these two plugs: 2.6 mm are left (calculated).
   > - Right where the wires leave the plugs, bend them **up**, away from the pulley, and hold them on the edge of the board with polyimide tape.
   > - Lead them towards the spacer **between the two boards**, beside the terminals of the DEC motor, never over them. The slack goes above the RA motor, with the other wires.
   > - Nothing may hang lower than the plugs, and no wire may go under the board.

7. Close the top plate. Leave lateral plate A off.
8. Do the 12 V checks of the v2.2 guide, GH plug **out of J2** and wrapped in tape. Then unplug the supply.
9. Push the GH plug into **J2**, through the opening of lateral plate A.
10. Set the loop as in step 32 of the v2.2 guide, but with these values: from the upper tie to the back of the plug, **32 to 36 mm**. The jacket ends about 6 mm after this tie. The slack goes into the lower loop, about 52 mm.
11. Turn the large DEC pulley by hand, one full turn. **2 mm** must be left everywhere, to the USB cable and to the sensor wires.
12. Put lateral plate A back.

## Tests

Without a telescope, 12 V supply limited to 1 A for the first power-up.

- [ ] Kit v2.5: 5 V between contacts 2 (+) and 1 (−) of J5
- [ ] RA sensor unplugged: about 0.5 V on pin 3 of `H1`. This is normal
- [ ] A computer on the main board only: it sees the mount
- [ ] A computer on the saddle only: it sees the mount
- [ ] Saddle connected, then the main board with the [rule above](#using-both-usb-sockets): the one on the main board takes over
- [ ] Unplug the one on the main board: the saddle takes over again
- [ ] Flash the firmware once through each socket, 12 V on
- [ ] Kit v2.5: check of the flags of the [v2.5 guide](v2.5-homing.md)

## If something is wrong

| What you see | What to check |
|---|---|
| Neither computer sees the mount | Unplug both. Plug the main board first. No hub without its own supply |
| The saddle socket does not work | Is a cable still in the main board? Is the mount switched on? Is the plug in J5? Are the `OFF` pads free? |
| **The saddle has neither USB nor 12 V** | **Switch the supply off. The thick ground wire of the saddle may be broken:** check it before you switch on again |
| The RA or DEC figure of `:hD#` never changes | Plugs J3 and J4 swapped, or the `H1` plug in the wrong socket |

## Limits

- **Still check both ground wires once a year:** the one of the saddle and the one of the main board (`IN1`). The fuse of the board limits the damage, it does not replace this check.
- A laptop **on its battery**, connected to the saddle: mount supply of **14 V at most**.
- 12 V lead of the computer on the saddle: 1 m at most, 20 AWG or thicker. Plug its 12 V first, its USB after.
- A **v2.0** saddle with this board has not been studied.

## Going back to the PCB09 adapter

**Open JP1 again** on the USB board of the saddle. Then cut the GH plug off and solder the cable to the adapter, as in steps 20 to 24 of the v2.2 guide. The cable will be too short for the lengths of that guide: plan a new one.
