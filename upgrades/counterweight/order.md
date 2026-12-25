# Order the Counterweight kit

[All upgrades](../README.md) · [Counterweight kit](README.md) · **Order** · [Build](build.md) · [Use](use.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

**In this order:** the five checks of section 0 first. Then the shops, and the metal last. All the quantities are for **one mount**.

| | You get | File to send |
|---|---|---|
| [1. Machining](#1-machining) | 1 aluminium part, the counterweight plate | [zip](downloads/HEMY-Counterweight-kit_NOT-TESTED_1-machining.zip?raw=true) |
| 2. Printing | nothing to print, except a trial of the plate if you can: see section 0 | - |
| 3. Boards | none | - |
| [4. Shops](#4-shops) | bar, collars, weight, screws | - |

No quote yet for any of them. First guess for the whole kit: 150 EUR, with the weight, shipping and tax. Some [tools](build.md#tools) are special: read their list too.

## 0. Measure first

**Order nothing before these five checks.**

1. Your telescope meets the [three conditions](README.md#three-conditions-first), and you know the weight you need and its position.
2. There is room for the bar and the weight: see [Volume to keep free](use.md#volume-to-keep-free).
3. With no telescope on the mount, look at the twelve M4 screws of the two main frames. Take out one screw at a time, measure it and put it back: 1.0 N·m at most for an M4x10.
   - The six under main frame A must be **M4x10, each with a 0.8 mm M4 washer under its head**, as in [step 2 of the assembly guide](../../mount/assembly.md#step-2-mount-the-ra-reducer-on-main-frame-a). Without this washer, the tip of the screw touches the other screws in the cube.
   - The six of main frame B must be **M4x10 without a washer**: [how to reach them](build.md#check-the-six-screws-of-main-frame-b).
   - An M4x8 has only 2 to 3 mm of thread in its cube: put it back by hand, without force. Buy a new M4x10 for each M4x8, and the washers that are missing. Fit them before you put a telescope back on.
4. Measure your plugs. The window accepts, according to the 3D model:

   | Plug | Largest size | Remark |
   |---|---|---|
   | USB-C, straight | 12.35 × 6.5 mm | an angled plug probably does not fit |
   | Hand controller, 3.5 mm jack | 11 mm in diameter | an 11 mm plug passes only 0.3 mm from the USB-C plug: a thinner one is better |
   | Power, 5.5 × 2.1 mm jack | 14 mm in diameter | beside a 10 mm plug, 21.4 mm are free for your finger on the switch. Beside a 14 mm plug, 19.4 mm, and this plug passes less than 1 mm from the switch |

5. If you can, print the plate in plastic first, from its [STEP file](step/CW-01%20Counterweight%20plate.step?raw=true). Hold it against the bottom plate, then try your plugs and the switch. **The printed plate must never carry a weight.**

<img src="pictures/window.png" width="640" alt="Front view of the yellow plate without the bar. In the window, from left to right: USB-C plug in white, 3.5 mm plug in blue, power plug in green, and the switch. Below: the round boss with its threaded hole, then the engraved text">

*The window with plugs of the largest size. White: USB-C. Blue: hand controller. Green: power. The switch is on the right.*

## 1. Machining

1 model, 1 piece. No quote yet. [Download the zip](downloads/HEMY-Counterweight-kit_NOT-TESTED_1-machining.zip?raw=true)

<!-- zip: 1-machining -->
| | Ref | Qty | Part | Material | Size, mm | Files | Text for the shop |
|---|---|---|---|---|---|---|---|
| <img src="pictures/parts/CW-01.png" width="110" alt="Counterweight plate"> | CW-01 | 1 | Counterweight plate | 6061-T6, about 450 g. As machined, or anodised with its M12 thread plugged | 116 × 117 × 18 | [STEP](step/CW-01%20Counterweight%20plate.step?raw=true), [drawing](drawings/CW-01%20Counterweight%20plate.pdf) | **One thread only, M12 × 1.75, with a flat bottom: see the drawing.** The other four holes are plain |

**Text to paste for the workshop:**

<!-- text: 1-machining -->
```text
CW-01 Counterweight plate: aluminium 6061-T6. Quantity 1. As machined, or anodised with the M12 thread plugged.
The STEP file does not say which hole is threaded: follow the drawing. Both describe the same part.
Please confirm these five points:
1. Only ONE hole is threaded, the one in the middle: M12 x 1.75, milled after the entry chamfer, with at least 13.5 mm of full thread.
2. The bottom of this hole is FLAT, 15.2 mm below the boss face (+0/-0.2 mm). An ordinary pointed drill would go too deep: at least 1.8 mm of metal must remain.
3. The other four holes are plain. Their screw heads rest at 6.4 mm (M4) and 7.0 mm (M3) from the face of the pads, +/-0.1 mm.
4. The four pads on the back lie in one plane, within 0.05 mm, with a fillet of 0.7 mm at their foot. Not smaller.
5. The text is engraved 0.4 mm deep, or marked with a laser. For laser marking, ask me for the STEP file without text.
```

- **Always send the drawing with the STEP file:** only the drawing says which hole is threaded.
- **Ask the workshop to confirm the five points of the text.** The two depths of point 3 set how far the screws go into the mount. Do not accept a smaller fillet than the one of point 4.
- For laser marking, send the [STEP file without text](step/CW-01%20Counterweight%20plate,%20without%20text.step?raw=true).
- The [complete kit](step/Counterweight%20kit,%20complete.step?raw=true) is also there, with every part in place. Do not send it to the workshop.

**What is engraved on the plate,** in English for builders of all countries:

| On the plate | Meaning |
|---|---|
| `MAX 5 kg` | never a heavier weight |
| `CENTRE 180 mm FROM BOSS` | middle of the weight at 180 mm at most from the boss, the round raised face under the bar |
| `BAR M12 x 1.75, STUD 10-14 mm` | the only thread that fits, and the length of the threaded end |
| `OUTER COLLAR ALWAYS` | never without the outer collar |
| `DO NOT LIFT OR LEAN` | do not lift the mount by the bar, do not lean on it |
| `TELESCOPE LAST ON, FIRST OFF` | the telescope goes on last and comes off first |

## 4. Shops

One line is one thing in the cart. "Need" is for one mount, "Buy" counts the spares. **Most of these parts have no shop page yet, and none has a price:** search for the exact name. The two AliExpress pages are those of the mount. They date from 2025 and were not checked again.

| Buy | Need | What | Select this | Link |
|---|---|---|---|---|
| 1 | 1 | Counterweight bar, 20 mm in diameter, 230 mm long without its threaded end | **M12 × 1.75** thread, flat shoulder, threaded end of **10 to 14 mm**. Bars in M12 × 1.25 and M12 × 1.5 also exist: they do not fit | search for: counterweight bar 20 mm, 230 mm, M12 x 1.75 |
| 1 | 1 | Counterweight sold as 5 kg or less: [which one for you?](README.md#the-rule) | **real 20 mm bore**: the same models also exist in 18 and 25 mm. 150 mm in diameter at most, 30 to 80 mm wide, with a clamping knob | search for: telescope counterweight, 20 mm bore |
| 2 | 2 | Shaft collar DIN 705 A20: 20 × 32 × 14 mm, with an M6x8 set screw | one on each side of the weight | search for: shaft collar DIN 705 A20 |
| 1 | 0 or 1 | End cap for the bar | if your bar takes one | search for: end cap, counterweight bar 20 mm |
| 1 | 0 or 1 | M12 washer, steel, 2.5 mm thick | only if the threaded end measures more than 14 mm, up to 16 mm | search for: steel washer M12, 2.5 mm thick |
| about 10 | 2 | Socket head screw **M4x12**, ISO 4762, class 8.8 or higher | you choose by measuring | search for: socket head screw M4x12 ISO 4762 class 8.8 |
| about 10 | 2 | Socket head screw **M3x12**, ISO 4762, class 8.8 or higher | same | search for: socket head screw M3x12 ISO 4762 class 8.8 |
| up to 12 | up to 12 | Button head screw **M4x10** | only in place of the M4x8 of the two main frames: see [check 3](#0-measure-first) | search for: button head screw M4x10 |
| up to 6 | up to 6 | M4 washer, **0.8 mm** thick | only those missing under the heads of the six M4x10 of main frame A | search for: washer M4, 0.8 mm thick |
| 1 | 1 | Corner cube C10, 12 mm, M4 | spare, to test the threads. Same seller as those of the mount | [1005007257652761](https://fr.aliexpress.com/item/1005007257652761.html) |
| 1 | 1 | Corner cube C09, 10 × 10 × 6 mm, M3 | same | [1005005387777809](https://fr.aliexpress.com/item/1005005387777809.html) |
| 1 | - | Medium threadlocker | for the four screws of the plate | search for: medium threadlocker |
| 1 | - | Grease | a little, for the thread of the bar | search for: grease |
| 1 | - | Paint marker | for the line across the bar and the boss | search for: paint marker |
| 1 | 1 | Label for the top plate (A05, the side with the handle) | same lines as on the plate, plus `PAYLOAD NOT INCREASED`. In the home position, the plate faces down and nobody sees its text | - |

The ZWO BC230 bar has the right diameter and the right length. One owner measured 12 mm on its threaded end. The maker does not give this value: **measure yours.** A bar with one M12 end and one M16 end may also fit. For the TS-Optics G25M12, the text and the photo of the shop do not agree about the threaded end: ask before you buy.

A "5 kg" weight often weighs 5.1 kg. This is accepted, up to **5.2 kg** on your scale.

**Next:** [Build the Counterweight kit](build.md).
