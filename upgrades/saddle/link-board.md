# Link board – both USB sockets and the sensors

[All upgrades](../README.md) · [Saddle kit](README.md) · [Order](order.md) · [Build](build.md) · [Use](use.md) · **Link board (option)**

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

**An option, still a prototype: never made, never fitted.** Everything is calculated or checked on the 3D model. The cable lengths are first values, to be tried. Do the [bench tests](boards/linkboard/README.md#bench-tests) first.

This small board replaces the USB adapter `PCB09`. It is for the [Saddle kit](README.md), with or without the [Homing kit](../homing/README.md).

- **The USB socket of the main board works again with the saddle connected.** Without this board, the cable of the saddle silences it.
- The USB cable of the saddle unplugs: no USB joint to unsolder. To take the drawer right off, the XT30 must still be unsoldered, or the tube taken out with the drawer: see [Take the drawer out](use.md#take-the-drawer-out-with-the-power-kit).
- The two sensors of the Homing kit have plugs. Four wires are left to solder on `H1`, instead of six.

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
- A hub, on either socket, must have its own power supply.
- Leave the option `HEMY_USB_FULL_SPEED` on `OFF`.

## Parts

**The board, 1 piece:** its files are in the [table of the order page](order.md#option-link-board). Read [how to order it](boards/linkboard/README.md#order): the maker solders the back, you solder the front.

"Buy" is for one mount. No price is known. The links go to the shop LCSC. They were opened on 25 December 2026. The stock was not checked.

| Buy | What | Select this | For | Link |
|---|---|---|---|---|
| 1 | Socket JST GH, 5 contacts | SM05B-GHS-TB | J2 of the board: USB cable of the saddle | [C189896](https://www.lcsc.com/product-detail/C189896.html) |
| 2 | Socket JST SH, 4 contacts | SM04B-SRSS-TB | J3 and J4 of the board: home sensors | [C160404](https://www.lcsc.com/product-detail/C160404.html) |
| 1 | Pin header 2 × 2, 2.54 mm | PZ254V-12-4P | J1 of the board: plugs into `U13` | [C492419](https://www.lcsc.com/product-detail/C492419.html) |
| 1 | JST GH housing, 5 contacts | GHR-05V-S | USB cable of the saddle | search for: JST GHR-05V-S |
| 5 | 28 AWG wires **already crimped** for JST GH | - | Same use. Do not crimp them yourself without the right tool | search for: JST GH pre-crimped wire 28 AWG |
| 1 | Cable with a JST SH 4-pin plug, 100 mm | "Qwiic" | Wires to `H1` | search for: Qwiic cable 100 mm |
| 1 of each | Cables with **two** JST SH 4-pin plugs | 300 mm and 200 mm | Only with the Homing kit: RA and DEC sensors. They replace the two one-plug cables of that kit | search for: Qwiic cable 300 mm, Qwiic cable 200 mm |

Keep the 11 mm spacer and its M3x6 screw.

## On the bench

### USB board of the saddle

1. Close **JP1** with a drop of solder. **With the old PCB09 adapter, JP1 must stay open:** otherwise the 5 V of two computers can be joined.
   Check, nothing plugged in: **red** probe on P5, **black** probe on the end of R3 nearest R2. It must beep.

### USB cable

These steps replace steps 20 to 24 of the bench part of [Build the Saddle kit](build.md#usb-cable-and-adapter). Step 6 below then replaces its step 25.

2. Measure **110 mm from the end of the DEC tube to the back of the GH plug**. This is a first value. Cut the cable **97 mm** past the end of the tube, then remove the last **15 mm** of its jacket: the jacket now ends at 82 mm.
3. Cut the crimped wires to 20 mm. Shorten the wires so that the back of the plug comes **28 mm** after the end of the jacket. Solder them end to end to the wires of the cable, with a thin heat-shrink sleeve on each. Push them into the housing:

   | Contact | Signal | Wire of the USB cable |
   |---|---|---|
   | 1 | +5 V | red |
   | 2 | D− | white |
   | 3 | D+ | green |
   | 4 | ground | black |
   | 5 | shield | drain wire or braid, with a short insulated wire |

   > **Caution.**
   > - **Never join the shield (5) and the ground (4):** the fuse of the board would be useless.
   > - Trust the contacts, not the colours of the wires that you bought.

4. Put a strip of tape round the jacket of the cable, its middle **34 mm** from the back of the plug. This mark goes under the upper tie.

### Wires to H1

The main board must be on the table:

- **with the Homing kit,** do steps 5, 9 and 10 in chapter 2 of [Build the Homing kit](../homing/build.md#2-solder-the-cables-to-the-main-board), after its chapter 1;
- **without the Homing kit,** do steps 5 and 9 when the top plate rests beside the mount: step 7 of [Build the Saddle kit](build.md#fit-it-on-the-mount) or step 15 of [Build the Power kit](../power/build.md#prepare-the-wires-inside-the-mount), in their parts on the mount. Leave both axes in the home position. Mark the plugs of both motors, unplug them and take the plate away with its board. After step 9, rest the plate beside the mount again and plug both motors in.

5. Cut one plug off the 100 mm cable. Keep 60 to 70 mm of wire on the other plug. Solder to `H1`:

   | Contact of the plug | Usual colour | H1 pin |
   |---|---|---|
   | 1 | black | **1**, the square pad |
   | 2 | red | **7** |
   | 3 | blue | **3**, RA sensor |
   | 4 | yellow | **4**, DEC sensor |

   **Do not cut the blue wire:** here it is used. Solder these four wires even without the Homing kit. They tell the board when the mount is switched off, so that it sends no 5 V to the Teensy.

### Multimeter checks

Nothing is plugged in. Take the lid of the drawer off: you see the pads of the USB board from above.

6. **GH plug out of the board.** These must beep, one to one: P5 with contact 1, P4 with 2, P3 with 3, P2 with 4, P1 with 5. **No** other beep, above all between 4 and 5. **Do not skip this check:** a +5 V and a ground that are swapped can destroy your computer.
7. **No** beep between + of the XT60 socket and any contact of the GH plug. No beep between − of the XT60 socket and contact 4.
8. Do steps 26 to 28 of the bench part of [Build the Saddle kit](build.md#checks-with-the-multimeter). In step 28, the shell of the USB-C socket must beep with contact 4 of the GH plug.
9. On `H1`, these pairs must **not** beep: 1-3, 1-7, 2-4, 3-4, 3-5, 4-6, 5-7. Then, plug of the `H1` wires out of the board, these must beep, one to one: contact 1 of the plug with pin 1 of `H1`, contact 2 with pin 7, contact 3 with pin 3, contact 4 with pin 4. **Do not skip this check, even without the Homing kit:** if black and red are swapped, the board shorts the 5 V of the main board.
10. **Homing kit only.** On each two-plug cable, contact 1 must beep with contact 1 of the other plug, and 4 with 4. Then connect the board for [chapter 3](../homing/build.md#3-test-the-boards-on-the-bench) of Build the Homing kit, supply unplugged: `H1` wires into **J5**, board on `U13` with its screw, RA cable into **J3**, DEC cable into **J4**, nothing in J2. Do chapter 3: the 5 V is measured on the free plug of each sensor cable. With the RA cable unplugged, about 0.6 V on pin 3 of `H1` is normal. Then unplug the supply, and take the board and both cables off.

## In the mount

Supply and USB cables unplugged. Follow the build page of your kit. The steps cited below are those of its part on the mount, not of its bench part.

**While the top plate rests beside the mount** (step 7 of Build the Saddle kit, step 15 of Build the Power kit, step 26 of [the RA motor of the Quiet kit](../quiet/motor.md#replace-the-ra-motor), step 19 of chapter 4 of [Build the Homing kit](../homing/build.md#both-axes)), do steps 1 to 3. With the plate open by only 6 cm, there is no room.

1. **Move the cables of the GPS and Wi-Fi antennas aside** and tie them. Today they go through the place of the board, between the two drivers.
2. Screw in the wires of the DEC motor and tighten them: the board will hide their screws.
3. Put a piece of polyimide tape on **F1**, on the back of the board. In a fault, it reaches 125 °C.

**At the step where your page plugs the USB adapter in,** do steps 4 to 12.

4. Plug the `H1` wires into **J5**, on the back of the board. Fold their slack flat between the two boards, on the side of J5, never on F1, and hold it with polyimide tape. No loop may come out past the edge of the board towards the DEC pulley.
5. Plug the board fully into `U13`, then tighten its M3x6 screw gently. If the hole does not face the spacer, the board is in the wrong place: take it out. Never use the board without its screw.
6. Homing kit: plug the **RA sensor into J3** and the **DEC sensor into J4**. Put a dot of a different colour on each plug and beside its socket.

   > **Caution.**
   > The DEC pulley and belt turn just below these two plugs: 2.6 mm are left (calculated).
   > - Right where the wires leave the plugs, bend them **up**, away from the pulley, and hold them on the edge of the board with polyimide tape.
   > - Lead them towards the spacer **between the two boards**, beside the terminals of the DEC motor, never over them. The slack goes above the RA motor, with the other wires.
   > - Nothing may hang lower than the plugs, and no wire may go under the board.

7. Close the top plate as your page says: step 31 for the Saddle kit, step 45 for the Power kit or step 28 for the Quiet kit. Leave lateral plate A off. If it is not done yet, hold the cradle of the Power kit with tape and lay the mount on lateral plate B, as in step 24 of [Build the Saddle kit](build.md#plug-the-usb-adapter-in-and-close-the-top).
8. If you did the 12 V checks at step 23 of Build the Saddle kit, go to step 9. If not, do them now ([first part](build.md#check-before-you-put-a-telescope-on-it), "Mount still open"), GH plug **out of J2** and wrapped in tape. With the Power kit: F1 in place, **F2 out**. IN1 can stay plugged in: without F2 it gets nothing. Without the Power kit: switch of the mount off. Then unplug the supply, and with the Power kit put F2 (5 A) back.
9. Supply unplugged, take the tape off the GH plug. Check once more that none of its five contacts beeps with + of the XT60 socket. Then push it into **J2**, through the opening of lateral plate A.
10. Set the loop as in step 32 of [Build the Saddle kit](build.md#set-the-usb-loop), but with these values: from the upper tie to the back of the plug, **32 to 36 mm**. The jacket ends about 6 mm after this tie. The slack goes into the lower loop, about 52 mm. Then tighten the upper tie, then the lower one, as in step 33.
11. Do steps 34 and 35 of Build the Saddle kit: DEC by hand from −180° to +180°, 20 times, then the card test (with the Homing kit, the check by eye). **2 mm** must be left everywhere between the DEC pulley and the USB cable, the sensor wires and the `H1` wires.
12. Do the check of the cables and put lateral plate A back, as in step 36 of [Build the Saddle kit](build.md#close-the-mount). Then go on with your page: step 37 for the Saddle kit, the last point of step 46 for the Power kit, or step 30 for the Quiet kit.

## Tests

Without a telescope, 12 V supply limited to 1 A for the first power-up.

- [ ] A computer on the main board only: it sees the mount
- [ ] A computer on the saddle only: it sees the mount
- [ ] Saddle connected, then the main board with the [rule above](#using-both-usb-sockets): the one on the main board takes over
- [ ] Unplug the one on the main board: the saddle takes over again
- [ ] Flash the firmware once through each socket, 12 V on
- [ ] With the Homing kit: [check of the flags](../homing/build.md#6-check-the-flags)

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

**Open JP1 again** on the USB board of the saddle. Then cut the GH plug off and solder the cable to the adapter, as in steps 20 to 28 of the bench part of [Build the Saddle kit](build.md#usb-cable-and-adapter), checks included. The cable will be too short for the lengths of that page: plan a new one.

Unsolder the four wires from `H1`: their plug would carry 5 V, loose in the mount. With the Homing kit, then solder two one-plug cables to `H1`, as in chapter 2 of [Build the Homing kit](../homing/build.md#2-solder-the-cables-to-the-main-board).
