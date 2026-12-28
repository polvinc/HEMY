# Use the Polar Base Light

[All upgrades](../upgrades/README.md) · [Polar Base Light](README.md) · [Order](order.md) · [Build](build.md) · **Use** · [Motors](motors/README.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

<!-- same: dec -->
**The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.

> [!WARNING]
> **Telescope off, and mount and base off the tripod, on a table, before you loosen a cone screw, a pivot screw or the threaded rod. A second person holds the mount all the time.** Both stops of the altitude are on this rod. Without it, nothing holds the mount.

<img src="pictures/overview.png" width="760" alt="The base with the names of the altitude wheel, the azimuth wheel, the altitude pivot and the place of the mount">

## Polar alignment

You need a way to measure the error: a camera with the polar alignment of KStars/Ekos or the Three Point Polar Alignment of N.I.N.A., or any other tool that shows the error in arcmin.

> [!WARNING]
> **Never turn, lift or drag the tripod with the telescope on it:** it tips over before it slides (calculated). Do steps 1 to 3 without the telescope.

1. **Azimuth to the middle:** the sides of the cheeks and of the lower plate are flush. You then have 6° each way.
2. Turn the tripod until the base points roughly north, **one tripod leg away from the pole**. The tripod head must be level.
3. **Altitude:** set the gap between the nut under the bar and the top of the yoke, with a caliper or a ruler.

   | Latitude | 31° | 33° | 35° | 38° | 40° | 43° | 45° | 48° | 50° | 55° | 60° |
   |---|---|---|---|---|---|---|---|---|---|---|---|
   | Gap, mm | 39.2 | 36.8 | 34.3 | 30.6 | 28.0 | 24.2 | 21.6 | 17.7 | 15.0 | 8.3 | 1.5 |

   The gap goes from the nut to the metal of the yoke, also where the sleeve is on the rod.
4. **Telescope on,** balanced in DEC, tube held when you switch the mount on. Measure the error. More than 5° in azimuth? Telescope down first, then turn the tripod.
5. **Turn the wheels.**

   | | One turn | One tooth | Which way |
   |---|---|---|---|
   | Altitude wheel, 60 teeth | 44 to 50 arcmin, 45.5 at 48° | less than 1 arcmin | Clockwise, seen from above: the pole end goes **down** |
   | Azimuth wheel, 48 teeth | 99 arcmin | about 2 arcmin | Clockwise, seen from the wheel: the pole end goes **west** |

   The azimuth figures are angles round the vertical axis. On the sky, multiply by the cosine of your latitude: 66 arcmin for one turn at 48°.

6. **Altitude:** from any side. Its springs take out the play.
7. **Azimuth: always finish in the same direction,** best clockwise. If you go too far, turn back by **a third of a turn** and come again: we expect about 15 arcmin of play at each change of direction, 11 to 20 (calculated). In the last direction there is no play left.
8. Measure again. There is nothing to tighten. Look at the line across PL-B01 and the tripod head: if it has moved, the base has turned on the tripod. [Tighten it again](build.md#on-the-tripod).

**Measure with the telescope on the side of the sky that you will photograph.** The mount has no counterweight, so the base bends a little when the telescope changes sides: with 10.7 kg at 48°, the pole end moves by about 2.5 arcmin to each side; with 11 kg at 12 cm, such as a refractor of 100 mm, 1.8 (calculated). Do not look for a smaller error than that. It is slow, and the autoguiding corrects it.

**You reach the altitude wheel better** when RA is turned by 30 to 60° away from the home position. The hand comes from the south, from below or from the side.

Do not adjust in strong wind. The base is calculated for 7 N·m: our design gust, about a wind of 55 to 65 km/h on a refractor of 100 to 130 mm. A light tripod can tip over earlier, at 40 to 50 km/h: see the [tipping check](build.md#tipping-check).

## Another latitude

**The weight that you may put on falls nearer to the equator:** see the [table of the mount](../hemy-v2.0/order/README.md#how-much-it-can-carry).

**One rod covers 14 to 17°.** Outside, you need the other rod, with its sleeve or without: see [the rod for your latitude](build.md#the-rod-for-your-latitude). Take two new nuts PL-H16.

1. Telescope off, mount and base off the tripod, on a table. With the motor kit, take the [altitude motor](motors/build.md#take-the-motors-off) off. **Look at the top of the rod first:** the nut PL-H16 is tight on the bar PL-B06, and 1 to 2 mm of the rod show above it.
2. A second person holds the mount **until step 5 is finished.** Take out the two cone screws of the bar. Swing the bar toward the south, out of the fork and clear of the mount. Above 55° of latitude, the second person also lets the mount lean toward the pole. Then take out the two cone screws of the yoke, and lift the whole unit out: yoke, wheel, rod and bar.
3. On the bench: take the clip PL-P04 off and turn the thin nut down until the springs are loose. Take the nut PL-H16 off the tip, and turn the rod out of the wheel. **The springs and bearings are then loose:** hold them. With the motors, the belt stays round the wheel.
4. Take the two nuts and the washer off the bar PL-B06, and turn the old rod out. Clean the old thread lock out of the bar.
5. Go on with steps 7 to 11 of the [guide](build.md#altitude), then the [bar in the fork](build.md#the-bar-in-the-fork). Wait 24 hours after the last thread lock before the telescope goes on.

## Care

After the first night, after a long drive, then once per season, telescope off:

- [ ] **Every paint line** is still straight: four cone screws of yoke and bar, the three clamp screws PL-H28, the top of the rod, six mount screws, three hold-down screws, and the line across PL-B01 and the tripod head. **The line on the head of each pivot screw PL-H44 points to the bar PL-B06**
- [ ] **The nut PL-H16 on top of the bar PL-B06** is tight, and 1 to 2 mm of the rod show above it. If it has moved, stop: take the rod out and lock it again, as in [step 7](build.md#altitude)
- [ ] A feeler gauge of 0.05 mm does not go under the feet of the cheeks, on their inner side. It finds only a cheek that is very loose
- [ ] Push and pull the tilt plate at the pivot, then at its free end: no play. Play at the pivot: close the two clamps PL-H28 [a little more](build.md#the-altitude-pivot). **If the play stays, the hidden foot screws PL-H06 may be loose:** take the base apart
- [ ] Both wheels turn as on the first day
- [ ] **Play of the azimuth** as on the first day. More: the clamp PL-H28 of PL-B01 is loose: [set it again](build.md#azimuth), step 6
- [ ] The clip PL-P04 and its two screws are there, and not cracked
- [ ] A thin film of grease on the threaded rod and on the azimuth screw. None on the PTFE sheet or in the bushes
- [ ] The safety cable is on, and its loops are not worn

Keep the base dry: steel screws in aluminium corrode with dew, and black screws rust. Do not leave it outside without a cover.

**After a shock** (tripod down, somebody ran into the telescope): telescope and mount off, and take the base apart. Look at the threaded rod, the two pivot screws, the azimuth screw, the four cone screws and their seats, the yoke round the hole of the rod, and the screws of the cheeks. A bent screw, a crack or a loose cheek means: do not use the base.

## What to report after you have built one

The first base is the test of this design. Please open an [issue](https://github.com/polvinc/HEMY/issues) with:

- what the shop said: which parts it refused, at which price, and the total that you paid;
- the **real sizes** of the bought wheels, bearings, bushes and pivot screws;
- the **torque of both wheels** that you measured;
- the **play** of the azimuth: come from one side, reverse, and count the teeth of the wheel until the image moves;
- how far the aim moves when you push the tube lightly, and the drift over one night;
- the parts that did not fit, with the measured size;
- photos, and every step of these pages that was wrong or not clear.
