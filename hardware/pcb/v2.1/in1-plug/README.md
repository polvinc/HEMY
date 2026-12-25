# IN1 plug board for kit v2.1

> [!IMPORTANT]
> **Prototype: never made, never tested.** Everything here was calculated or checked on the files and on the 3D model. Do the [measurements](../../../../docs/kits/in1-plug.md#measure-first) before you order.

This small board plugs into `IN1`, the 12 V input of the main board, and stays there. The lead that comes from the fuse board then has a real connector: it goes in one way only, and it locks.

| | Lead with a bare 2-pin plug | With this board |
|---|---|---|
| Wrong way round in `IN1` | goes in, and can destroy the main board | stopped before its pins touch the contacts |
| In `U13` (USB) or `H2` (Wi-Fi) by mistake | goes in: 12 V on the Teensy or on the Wi-Fi module | stopped before the 12 V pin goes in |
| In the empty socket of a **motor driver** | goes in | **can go in too,** see the [limits](#limits) |
| Check of the + | every time | once, when you solder the lead |
| The two capacitors | hang on the lead | on the board |

**Its pins are bare, like those of the old plug.** Unplug the supply before you pull the board out of `IN1`.

To fit it, see [its guide](../../../../docs/kits/in1-plug.md).

<img src="in1plug-front.png" width="720" alt="Front of the board, the side of the motors: J2 on the left, open to the left, the solder joints of J1 marked plus and minus, and those of the key pins K1, K2 and K3">
<img src="in1plug-back.png" width="720" alt="Back of the board, the side of the main board: pins of J1, five key pins, diode D1 on the right, capacitor C1 in the middle, ceramic capacitor C2 at the top">

## Connectors

| | Contact 1 | Contact 2 |
|---|---|---|
| **J1**, to `IN1` | ground, square pad | + 12 V |
| **J2**, lead from the fuse board, Molex Pico-Lock 2.00 mm | **+ 12 V** | ground |

The numbers of J1 are those of `IN1` on the main board. **On J2, contact 1 is the +:** the triangle on the plug of the lead shows it.

## Key pins

`K1`, `K2` and `K3` are five pins joined to nothing. When the board is in the wrong place, one of them lands on plastic and stops it.

| Where | What stops it | Distance left before home |
|---|---|---|
| `IN1`, turned round | K3 on the switch `PS1` | 5.2 mm |
| `IN1`, one contact too far, or a quarter turn | a key pin on `IN1` or on the coil of the brake board | 4.3 mm at least |
| `U13`, or `H2` with the Wi-Fi module removed: the + pin meets a contact | K1, K2 or K3 on the socket itself | 5.9 mm at least |
| The same, only the ground pin meets a contact | the same, or the parts beside it | 3 mm at least |

The pins of J1 are 5.84 mm long. Calculated on the 3D model, with 96 wrong places tried in `U13` and `H2`. **The key pins must never be shorter than the pins of J1,** with one exception: **the pin of K2 that is farthest from K3 is cut to 3 mm** (the 3D file still shows it at full length). At full length, it would pass 0.3 mm from two legs of the power switch, and could join them: the switch would no longer switch the mount off.

## Order

2 layers, 1.6 mm, 14.6 × 15.2 mm, copper 1 oz, smallest hole 0.3 mm. Send [in1plug-gerbers.zip](in1plug-gerbers.zip). Parts: [in1plug-bom.csv](in1plug-bom.csv).

**Order the bare board and solder everything by hand.** D1 and C2 are 0.2 to 0.4 mm from the edge, because there is no more room. JLCPCB asks for 0.5 mm when it fits the parts: it may refuse.

If you still want to try, ask for "Economic" assembly, bottom side only, single boards without a V-cut panel, vias "tented". Use [in1plug-pos.csv](in1plug-pos.csv), and leave J1, J2, K1, K2 and K3 out. In the preview, compare with the picture of the back above: band of D1 on the side of K3, black mark of C1 on the side of C2.

## Solder it by hand

Keep this order: afterwards, the iron no longer reaches some pads.

1. **C1** (black mark on the side of C2), then **D1** (band on the side of K3), then **C2**, by its two outer ends. With a magnifier, look for a bridge between C1 and C2.
2. **J1, K1, K2, K3**, on the side of the capacitors, soldered on the other side. Their plastic must lie flat on the board. To hold J1 square, push it into a spare 1 × 2 socket while you solder.
3. Cut the pin of K2 that is farthest from K3 to **3 mm, never more**, measured from its plastic. On the other side of the board, cut the solder tails to **1 mm** at most: the brake wires pass near them.
4. **J2**, last, on the other side: one metal tab, check that it is flat, then the other tab and the two contacts.
5. Look at the five key pins from two sides: they must be parallel to the pins of J1.
6. When the checks below are done, stick polyimide tape on the solder tails: the one marked + is at 12 V.

## Check the board alone

**First, look at the back,** even if the maker fitted the parts: black mark of C1 on the side of C2, away from the printed +. No measurement below finds a reversed C1, and it can burst. Band of D1 on the side of the white line and of K3.

Then the multimeter, nothing connected. J1 is the pair in the white frame, with the square pad.

| Between | Expected |
|---|---|
| J2 contact 1 and J1 contact 2 | beep |
| J2 contact 2 and J1 contact 1 | beep |
| + and −, **red probe on +** | no lasting beep. A short one is normal: C1 charges |
| each key pin and anything else | no beep |
| diode test, **red on −, black on +** | about 0.05 to 0.3 V, never 0.00 (estimate) |
| diode test, red on +, black on − | the value climbs until the meter shows no reading |

## Why these parts

- **C1 and C2** stop the voltage peak when you connect the supply. Never fit C2 without C1. The project asked for 100 µF: no part of this value is small enough here. With 47 µF, the peak is calculated at 15 to 18 V with a 15 V supply, and about 21 V in the cold with old capacitors. The input chip of the main board accepts 24 V in use, 30 V at most.
- **D1** conducts only if + and − are swapped on the lead. It then short-circuits the lead:
  - **with a battery or a strong supply,** F2 should blow in a few milliseconds. Meanwhile, the main board can see −1 V or more, and its input chip accepts only −0.3 V: it may still be damaged;
  - **with a supply of 5 to 7 A, F2 may take minutes to blow, or not blow at all.** D1 then overheats, and its solder can melt.

  D1 is a last resort. The real protection is the [check of the polarity](../../../../docs/kits/in1-plug.md#on-the-bench) at 0.5 A, on the bench. Never skip it.
- **J2** is 2.6 mm high. The usual connectors, 5.6 mm high and more, do not fit above the RA motor.

| Calculated at 5 A | |
|---|---|
| Voltage lost in the copper of the board | 14 mV |
| Heat made in the copper | 0.07 W |
| Warmest copper | about 13 °C above the board |

## Limits

- **An empty motor driver socket is not protected.** Turned by a quarter turn, the board can go into the sockets of the RA driver, and send 12 V to the 3.3 V or to the Teensy. Always unplug the supply and take F2 out before you remove a driver, the Wi-Fi module or the USB adapter. Put F2 back last.
- **`IN1` itself does not change.** It is a 2.54 mm socket of unknown make: count 3 A. It is about 8.5 mm high: measured on one mount only.
- Molex gives 6.5 A for this connector with 20 AWG wire, but only 3.5 A for the ready-made lead. The mount takes 3 A at most. Fuse F2 is 5 A: a lasting overload between 3.5 and 5 A is not covered by the maker of the lead. A 4 A fuse would protect it better, but nobody has tried whether it holds in normal use.
- Molex counts 30 matings for the plug.
- Only the friction of its two pins holds the board in `IN1`. Once the mount is closed, it can move by about 2 mm before it rests on the RA motor: the pins then still hold by almost 4 mm.

## Files

`schematic.py` writes the schematic, `build.py` the board, from `placement.py`. `check.py` checks the connections and the key pins, `check_current.py` the [copper](current.txt). `export.sh` rebuilds everything. The dates in some files change at each run. Change the scripts, not the board. [Schematic in PDF](in1plug-schematic.pdf). Electrical and design rule reports: zero defect ([erc](erc-report.txt), [drc](drc-report.txt)).
