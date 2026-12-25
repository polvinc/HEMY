# Before you order

*[Home](../../README.md) · **Step 2 of 6** · Before: [how HEMY works](../how-it-works.md) · Next: [assemble](../assembly.md)*

**Read this page before you pay anything.** Then open one page per supplier.

**[1. Machining](1-machining.md)** · **[2. Printing](2-printing.md)** · **[3. Boards](3-boards.md)** · **[4. Shops](4-shopping.md)**

## How much it can carry

<!-- same: payload -->
**Weight: 10.7 kg at most at 48° of latitude, 9.8 kg at 43°,** telescope, camera and accessories together, until your own mount has passed the brake test. Calculated.

The brake feels two things: the weight of the telescope, and the distance from the saddle to its **centre of gravity**. This is the point where the whole weight balances, about the middle of the tube. **After a passed test, a telescope may be heavier if this distance is short: up to 13 kg.**

| Your latitude, north or south | 48° | 43° | 35° | 30° | 20° | 0° |
|---|---|---|---|---|---|---|
| **Before the brake test,** centre of gravity at 20 cm at most | 10.7 kg | 9.8 kg | 8.7 kg | 8.2 kg | 7.5 kg | 7.0 kg |
| **After a passed test,** centre of gravity at 12 cm at most | 13 kg | 13 kg | 12.1 kg | 11.5 kg | 10.5 kg | 9.9 kg |
| **After a passed test,** centre of gravity at 15 cm at most | 13 kg | 11.8 kg | 10.5 kg | 9.9 kg | 9.1 kg | 8.6 kg |
| **After a passed test,** centre of gravity at 20 cm at most | 10.7 kg | 9.8 kg | 8.7 kg | 8.2 kg | 7.5 kg | 7.0 kg |

- **The brake test** is [step 18](../assembly.md#step-18-test-the-brake-without-a-telescope) of the assembly guide. Passed means: RA holds at 87 N in both directions. It slips between 67 N and 87 N: keep the first line. **It slips below 67 N: no telescope at all.** Repair the brake first.
- **Measure the distance** with the camera, the finder, the rings and the bar on. Start from the face of the saddle on which the bar rests. Measure at a right angle to this face, up to the centre of gravity. On most telescopes, it is about the centre line of the tube, a little further out with equipment on top. **Then add 1 cm, for safety.**
- **Between two lines or two columns,** take the smaller weight. Further from the equator than 48°, keep the 48° column.
- **More than 20 cm: do not mount this telescope.** The table does not cover it.
- **Never more than 13 kg,** even where the calculation gives more. The 15 kg of older documents are only a design target.

All these weights are calculated, for 20 N·m on the RA axis. **On a real mount:** the author's v2.0 has carried a 100 mm refractor of about 11 kg, equipped. This is one mount, and the force of its brake was not measured.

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
