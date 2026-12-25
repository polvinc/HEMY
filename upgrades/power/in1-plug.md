# IN1 plug board – a plug that cannot go in the wrong way

[All upgrades](../README.md) · [Power kit](README.md) · [Order](order.md) · [Build](build.md) · [Use](use.md) · **Option: IN1 plug board**

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

This small board is an option for the [Power kit](README.md). Everything is calculated or checked on the 3D model. [Measure your mount](#measure-first) before you order it.

It plugs into `IN1`, the 12 V input of the main board, and the lead from the fuse board plugs into it.

- **It cannot go into `IN1` the wrong way round.** The old plug has no key: reversed, it can destroy the main board.
- **It cannot send 12 V into `U13` (USB) or `H2` (Wi-Fi) by mistake:** extra pins stop it before its + pin goes in.
- You check the + once, on the bench.
- The two capacitors are on the board. They no longer hang on the lead.

> [!CAUTION]
> - **Unplug the supply before you take the board out of `IN1`:** its two pins are bare.
> - **Unplug the supply and take F2 out before you remove a motor driver, the Wi-Fi module or the USB adapter.** Put F2 back last. The board can go into the empty socket of a motor driver, and nothing stops it there.

<img src="pictures/in1-plug-mounted.png" width="960" alt="Two 3D views. Left, seen from the motors: the board sits between the brake terminal P3, the DC jack DC1 and the power switch PS1; the lead leaves it towards the Teensy, the red wire on the side of P3. Right, in perspective: the pins of the board go into IN1, the connector J2 is on the outside">

*3D views, motors hidden. J2: connector for the lead. P3: brake terminal. DC1: DC jack. PS1: power switch.*

## Measure first

Open the mount as in step 15 of [Build the Power kit](build.md#prepare-the-wires-inside-the-mount), supply unplugged. If you find something else, do not order: [write to us](https://github.com/polvinc/HEMY/issues).

1. `IN1` must be a **socket** with two holes. If it has pins, this board does not fit.
2. Height of this socket above the main board: **8.5 mm** (8.0 to 9.0). It was measured on one mount only, and lower sockets exist, of 5 mm.
3. Height of the power switch above the main board: 7.8 mm in the 3D model. It must be lower than the socket.
4. Room between the main board and the top of the RA motor, mount closed: **16 mm at least** (17.4 mm in the 3D model). Put a lump of modelling clay beside `IN1`, close the top plate, open it again and measure the clay.

## Parts

| Buy | What | Use |
|---|---|---|
| 1 | [IN1 plug board](boards/in1-plug/README.md), bare. Files and settings: [order page](order.md#option-in1-plug-board) | Plugs into `IN1` |
| 1 | Ready-made lead Molex **219657-2022** (2196572022): Pico-Lock 2.00 mm plug at one end, two bare wires at the other, 20 AWG, 150 mm. No link known: search for this number | To the fuse board. **Not 219656-2022:** it has a plug at both ends |
| a few cm | Red and black heat-shrink tubing | Marks on the wires |
| a few cm | Polyimide tape | Over the solder joints of the board |

**To solder on the board:**

| Buy | What | Select this | Link |
|---|---|---|---|
| 1 | C1, electrolytic capacitor 47 µF 35 V | Panasonic EEEFT1V470AR, 5.8 mm high, 6.1 mm at most. No other height | [C193627](https://www.lcsc.com/product-detail/C193627.html) |
| 1 | C2, ceramic capacitor 10 µF 50 V, 1206 | TDK CGA5L1X7R1H106KT0Y0N | [C531431](https://www.lcsc.com/product-detail/C531431.html) |
| 1 | D1, Schottky diode | SS54, SMA | [C22452](https://www.lcsc.com/product-detail/C22452.html) |
| 1 | J1, the pins that go into `IN1` | Samtec TSW-102-07-G-S. The length matters | [C7402729](https://www.lcsc.com/product-detail/C7402729.html) |
| 1 | J2, connector of the lead | Molex Pico-Lock 205338-0002 | [C17575002](https://www.lcsc.com/product-detail/C17575002.html) |
| 2 | K2 and K3, key pins, 2 ways | XFCN PZ254V-11-02P. The length matters, and one pin of K2 is cut to 3 mm: see [its notes](boards/in1-plug/README.md#key-pins) | [C492401](https://www.lcsc.com/product-detail/C492401.html) |
| 1 | K1, key pin, 1 way | XFCN PZ254V-11-01P. The length matters | [C492400](https://www.lcsc.com/product-detail/C492400.html) |

The links go to the shop LCSC. They were opened on 25 December 2026. The stock was not checked.

You no longer need the 2-pin plug for `IN1`, the two loose capacitors or the 18 AWG wire of the Power kit. You still need the insulated clip and its M3x6 screw.

## On the bench

These steps replace the `IN1` line of step 32 and step 34 of [Build the Power kit](build.md#fuse-board).

1. Solder and check the board as in [its notes](boards/in1-plug/README.md#solder-it-by-hand).
2. Plug the lead into J2. Push both sides at the same time, straight, until it stops. Both locks must hold.
3. **Find the + wire with the multimeter, not by its colour.** It is the wire that beeps with contact 2 of J1, marked + on the board. Put a red sleeve on it, **close to the plug**, and a black one on the other.
4. Unplug the lead: pinch the two side locks between two fingers and pull straight, by both wires. Cut it to **110 mm** from the back of the plug (105 to 115 mm).
5. Solder it to the pads `IN1` of the fuse board: **red on the rounded pad (+), black on the square pad (−)**. Plug it into J2 again: it now stays there.
6. Go on with steps 33 and 35 to 46 of [Build the Power kit](build.md#fuse-board). In step 46, the left-hand contact of F2 must beep with contact 2 of J1.
7. **Check the polarity under power. This check is compulsory:** the diode of the board does not replace it. Board out of `IN1`, on something that does not conduct. Bench supply, 13 V limited to **0.5 A**, on `IN`, F2 in place. Between contacts 1 and 2 of J1, you must read **+13 V on contact 2**.
    - If the supply stays in limitation, unplug it. Check again that the left-hand contact of F2 beeps with contact 2 of J1. **No beep:** the two wires are swapped. Change them over on the fuse board, then start again from [bench step 46](build.md#check-the-fuse-board-without-f1-and-f2) of the Power kit. **Beep: do not touch the wires.** D1 or C1 is the wrong way round, or there is a solder bridge: do the [checks of the board](boards/in1-plug/README.md#check-the-board-alone) again.
    - If your supply has no current limit, put a **2 A** fuse in F2 for this check. In a fault, it blows within a few seconds. If it blows, look for the cause in the same way, before you change anything.
8. Unplug the supply, take F2 out, and wait until less than 1 V is left. Wrap the pins of the board in tape until you fit it.

## In the mount

These steps replace steps 42 and 43 of [Close the top](build.md#close-the-top). Supply unplugged, F2 out.

1. **Screw the brake wires into P3 first** (step 41). They leave P3 on the side away from the board, go round the board on the side of the opening, then down between the two motors. **None may pass between the board and the RA motor:** under J2, only 2 mm are left (calculated). This way is a first idea, to be tried.
2. Stick a piece of polyimide tape on the DEC motor, where it faces the edge of the board.
3. Take the tape off the pins. Leave the lead in J2. Hold the board by its edges, the word HEMY on the side of the motors, J2 on the side of the brake terminal, and push it straight into `IN1`. It stops when its plastic touches the socket. **If it stops 3 to 6 mm too high, it is in the wrong place, or a key pin touches a leg of the power switch: do not force it.**
4. Look from the side: the board is parallel to the main board, and none of its pins touches a leg of the power switch.
5. Hold the lead with the insulated clip, under the head of the Teensy screw: the M3x6 goes there, in place of the M3x5. **This clip is compulsory:** it keeps the lead away from the brake disc, and the lead must never pull on the board. No loop may hang between the two motors.
6. Go on with step 44 of [Close the top](build.md#close-the-top). In step 45, the lead must lie flat above the RA motor, like the other wires.
7. During the [checks with power](build.md#check-before-you-put-a-telescope-on-it), put the switch of the mount on OFF once: **the mount must go off.** If it stays on, a key pin joins two legs of the switch: unplug the supply and look at K2.

## Afterwards

- **With the lead in place, the top plate opens by 60 mm at most.** To open it more, unplug the supply, free the lead from its clip, then pull the board straight out of `IN1`, by its edges, with its lead. Never pull on the lead. Wrap the pins in tape.
- Where a guide says "unplug IN1", do the same.
- You can also unplug the lead from J2, but the brake terminal is very close to one of its two locks. Do it with the board in your hand.
- Each time you open the mount, look at the board: is it still right down in its socket?
- **To go back to v2.0,** take the board out and keep it with its lead.
