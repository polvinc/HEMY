# Before you order

*[Home](../../README.md) · **Step 2 of 6** · Before: [how HEMY works](../how-it-works.md) · Next: [assemble](../assembly.md)*

**Read this page before you pay anything.** Then open one page per supplier.

**[1. Machining](1-machining.md)** · **[2. Printing](2-printing.md)** · **[3. Boards](3-boards.md)** · **[4. Shops](4-shopping.md)**

## How much it can carry

<!-- same: payload -->
**Weight: 15 kg at most at 48° of latitude,** telescope, camera and accessories together, with their centre of gravity 15 cm at most from the saddle. Less if it is further out, or if you live nearer the equator. Calculated.

The mount feels two things: the weight of the telescope, and the distance from the saddle to its **centre of gravity**. This is the point where the whole weight balances, about the middle of the tube.

| Your latitude, north or south | 48° | 43° | 35° | 30° | 20° | 0° |
|---|---|---|---|---|---|---|
| Centre of gravity at **12 cm** at most | 15 kg | 15 kg | 15 kg | 14.4 kg | 13.3 kg | 12.4 kg |
| Centre of gravity at **15 cm** at most | 15 kg | 14.9 kg | 13.3 kg | 12.5 kg | 11.5 kg | 10.8 kg |
| Centre of gravity at **20 cm** at most | 13.4 kg | 12.2 kg | 10.9 kg | 10.3 kg | 9.4 kg | 8.8 kg |

- **Measure the distance** with the camera, the finder, the rings and the bar on. Start from the face of the saddle on which the bar rests. Measure at a right angle to this face, up to the centre of gravity. On most telescopes, it is about the centre line of the tube, a little further out with equipment on top. **Then add 1 cm, for safety.**
- **Between two lines or two columns,** take the smaller weight. Further from the equator than 48°, keep the 48° column.
- **More than 20 cm: do not mount this telescope.** The table does not cover it.
- **Never more than 15 kg,** even where the calculation gives more. The frame was not calculated above this weight.

### What was measured

On the v2.0 of the author, on a bench, with a bar on the axis and a weight on the bar:

| Axis | Weight and distance from the axis | Torque | Result |
|---|---|---|---|
| RA, brake closed | 10 kg at 0.60 m | **59 N·m** | it did not turn. The test stopped there: the bar began to bend |
| DEC, no brake | about 3 kg at 0.30 m | **9 N·m** | it begins to turn |

This is one mount. The torques are for a level bar, and the weight of the bar is not counted.

**Where the limit comes from.** The weights of the table are calculated for 25 N·m on the RA axis. The brake holds more than twice that. **The motors now set the limit:** at 1.33° per second, the speed of the program since January 2027, they give 39 N·m at 12 V and 36 N·m at 11 V, with 30 % kept in reserve. At the former 2° per second it was 29 and 26. This is calculated, nobody has measured it. The author's v2.0 has carried a 100 mm refractor of about 11 kg, equipped.

## The base under the mount

**You also need a base, and it is not in the price.** It stands on a tripod and tilts the mount to your latitude. It must be strong enough for the mount (about 4 kg, calculated) and the telescope together. **Take a wide and heavy tripod:** the telescope hangs on one side, and a light tripod can tip over.

Choose one base:

- a commercial alt/az base with a Vixen clamp, for example Proxisky. Its maker must allow the weight of the mount and the telescope together. **Above 10 kg of telescope, the clamp may be the weak point:** nobody has calculated it for this mount. Tighten it firmly, and pull on the mount by hand before you fit the telescope;
- the HEMY v1 base, which you make: 8 parts in aluminium 6061, one of each ([STEP files](../../archive/v1/step/v1.1/parts/HEMY%20v1.1%20-%20CNC%20base%20parts.zip?raw=true), [drawing](../../archive/v1/drawings/v1.1/pdf/Drawing_HEMY_Base.pdf): its sheet 5 is the list), and [screws and knobs to buy](../../archive/v1/BOM.md#base). Its parts are called C13 to C20: do not mix them with C13 to C20 of this mount.

## The four orders

| Order | You get | About |
|---|---|---|
| [1. Machining](1-machining.md) | 12 models, 16 aluminium pieces | $313 |
| [2. Printing](2-printing.md) | 3 small plastic pieces | $3 |
| [3. Boards](3-boards.md) | 2 circuit boards, small parts already soldered | $41 |
| [4. Shops](4-shopping.md) | reducers, motors, brake, modules, small parts, screws | $464 to $492, plus screws |
| **One mount** | | **about $820 to $850** |

**If you build only one mount, add about $125:** the board maker assembles at least two copies of each board.

Prices are in US dollars. Most are the author's estimates from March to June 2025. Ask for a new quote before you decide.

## In this order

1. **Check the stock of four chips** at the board maker: [DPS1135](https://jlcpcb.com/partdetail/C2150216), [AP63203](https://jlcpcb.com/partdetail/C780769), [SDB628](https://jlcpcb.com/partdetail/C77805) and [DRV103H](https://jlcpcb.com/partdetail/C544418). On 23 December 2026, all four seemed to be out of stock. Without them, no boards: wait before you order the rest.
2. **Alone, or with others?** A shared order of boards and machined parts saves more than most changes of parts. Ask on [Discord](https://discord.gg/SYYkTSaXZt).
3. Order the [boards](3-boards.md).
4. Order the [machined](1-machining.md) and the [printed](2-printing.md) parts.
5. Fill the carts of the [shops](4-shopping.md).

## Not included

These things are not in the price:

- shipping and tax;
- screws, cables, and every part that has no price on the four pages;
- the 12 V supply and its 5 A fuse;
- the [tools](../assembly.md#tools-and-supplies);
- the base and the tripod.

## When the parcels arrive

1. Count each parcel against its page.
2. Write the **Ref** on each bag. It is the name of the part in all the guides: A machined, B printed, C bought, E to solder, PCB boards, S screws.
3. Do the checks of "When it arrives", at the end of each page.

<img src="../pictures/2025-HEMY_disassembled-01_small.jpg" width="560" alt="All the parts of an early HEMY v2 mount laid out before assembly">

*The parts of an early build. Its saddle has fewer screw holes than the current one.*

Next: [assemble the mount](../assembly.md). What is not known yet: [open points](../open-points.md).
