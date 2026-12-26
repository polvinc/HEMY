# Use the Polar Base Light

[All upgrades](../README.md) · [Polar Base Light](README.md) · [Order](order.md) · [Build](build.md) · **Use** · [Motors](motors/README.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

<!-- same: dec -->
**The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.

> [!WARNING]
> **Telescope off, and mount and base off the tripod, on a table, before you loosen any M8 screw or the threaded rod. A second person holds the mount all the time.** Both stops of the altitude are on this rod. Without it, nothing holds the mount.

<img src="pictures/overview.png" width="760" alt="The base with the names of the altitude wheel, the azimuth knob, the altitude pivot and the place of the mount">

## Polar alignment

You need a way to measure the error: a camera with the polar alignment of KStars/Ekos or the Three Point Polar Alignment of N.I.N.A., or any other tool that shows the error in arcmin.

> [!WARNING]
> **Never turn, lift or drag the tripod with the telescope on it:** it tips over before it slides (calculated). Do steps 1 to 3 without the telescope.

1. **Azimuth to the middle:** the sides of the cheeks and of the lower plate are flush. You then have 6° each way. Stay near the middle: near the ends the azimuth screw leans in its bearings, and at the east end less than 3 mm of thread are left.
2. Turn the tripod until the base points roughly north, **one tripod leg away from the pole**. The tripod head must be level.
3. **Altitude:** set the gap between the nut under the bar and the top of the yoke, with a ruler.

   | Latitude | 20° | 25° | 30° | 35° | 40° | 43° | 45° | 48° | 50° | 55° | 60° | 65° |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|
   | Gap, mm | 57.8 | 52.1 | 46.3 | 40.3 | 34.2 | 30.4 | 27.9 | 24.0 | 21.4 | 14.9 | 8.2 | 1.4 |

   The gap goes from the nut to the metal of the yoke, also where the sleeve is on the rod.
4. **Telescope on,** balanced in DEC, tube held when you switch the mount on. Measure the error. More than 5° in azimuth? Telescope down first, then turn the tripod.
5. **Turn the wheels.**

   | | One turn | One tooth | Which way |
   |---|---|---|---|
   | Altitude wheel, 46 teeth | 44 to 54 arcmin | about 1 arcmin | Clockwise, seen from above: the pole end goes **down** |
   | Azimuth knob, 48 teeth | 86 arcmin | about 1.8 arcmin | Clockwise, seen from the knob: the pole end goes **west** |

   The azimuth figures are angles round the vertical axis. On the sky, multiply by the cosine of your latitude: 58 arcmin for one turn at 48°.

6. **Altitude:** from any side. Its springs take out the play.
7. **Azimuth: always finish in the same direction,** best clockwise. If you go too far, turn back by **half a turn** and come again: about 16 arcmin of the knob are lost at each change of direction, 31 at worst.
8. Measure again. There is nothing to tighten. Look at the line across PL-B01 and the tripod head: if it has moved, the base has turned on the tripod. [Tighten it again](build.md#on-the-tripod).

**Measure with the telescope on the side of the sky that you will photograph.** The mount has no counterweight, so the base bends a little when the telescope changes sides: with 10.7 kg at 48°, the pole end moves by 1 to 2 arcmin to each side (calculated). Do not look for a smaller error than that. It is slow, and the autoguiding corrects it.

**You reach the altitude wheel better** when RA is turned by 30 to 60° away from the home position. The hand comes from the south, from below or from the side.

Do not adjust in strong wind. The base is calculated for 7 N·m: our design gust, about a wind of 55 to 65 km/h on a refractor of 100 to 130 mm. A light tripod can tip over earlier, at 40 to 50 km/h: see the [tipping check](build.md#tipping-check).

## Another latitude

**The weight that you may put on falls nearer to the equator:** see the [table of the mount](../../mount/order/README.md#how-much-it-can-carry).

**From one side of 43° to the other, with the same rod of 104 mm,** the springs need another setting: 3 flats above 43°, 4 flats below. Telescope off. Take the clip PL-P04 off and put one paint dot on the second nut and one on the wheel. Turn this nut by one flat: up when you go below 43°, down when you go above. The wheel must not turn with it. Clip on again.

**Another range:** one rod covers about 15°. You need another rod, and another sleeve or none: see [Work at home](build.md#work-at-home). Take two new nuts PL-H16.

1. Telescope off, mount and base off the tripod, on a table. **Look at the top of the rod first:** the nut PL-H16 is tight on the bar PL-B06, and 1 to 1.5 mm of the rod show above it.
2. A second person holds the mount **until step 11 of the guide is finished.** Take out the two cone screws of the bar. Swing the bar toward the south, out of the fork and clear of the mount. Above 55° of latitude, the second person also lets the mount lean toward the pole. Then take out the two cone screws of the yoke, and lift the whole unit out: yoke, wheel, rod and bar. If you want nobody to hold the mount during the work on the bench, take out the two cone screws of the pivot too, and lay the mount on something soft. Step 11 sets all six screws again.
3. On the bench: take the clip PL-P04 off and turn the second nut down until the springs are loose. Take the nut PL-H16 off the tip, and turn the rod out of the wheel. **The springs and washers are then loose:** hold them.
4. Take the two nuts and the washer off the bar PL-B06, and turn the old rod out. Clean the old thread lock out of the bar.
5. Go on with steps 6 to 9 and 11 of the [guide](build.md#altitude-steps-6-to-9). Wait 24 hours after the last thread lock before the telescope goes on.

## Care

After the first night, after a long drive, then once per season, telescope off:

- [ ] **Every paint line** is still straight: six cone screws, bar, six mount screws, three hold-down screws, the rod end screw PL-H02, and the line across PL-B01 and the tripod head. A 10 mm spanner reaches PL-H02 from the south. With the motor kit, take the altitude motor off first
- [ ] **The nut PL-H16 on top of the bar PL-B06** is tight, and 1 to 1.5 mm of the rod show above it. If it has moved, stop: take the rod out and lock it again, as in [step 7](build.md#altitude-steps-6-to-9)
- [ ] A feeler gauge of 0.05 mm does not go under the feet of the cheeks, on their inner side. It finds only a cheek that is very loose
- [ ] Push and pull the tilt plate at the pivot, then at its free end: no play. **Play at the pivot means that the hidden foot screws PL-H06 may be loose:** take the base apart
- [ ] Both wheels turn as on the first day
- [ ] The clip PL-P04 and its two screws are there, and not cracked
- [ ] A thin film of grease on the threaded rod and on the azimuth screw. None on the PTFE cloth

Keep the base dry: steel screws in aluminium corrode with dew. Do not leave it outside without a cover.

**After a shock** (tripod down, somebody ran into the telescope): telescope and mount off, and take the base apart. Look at the threaded rod, the azimuth screw, the six cone seats, the yoke round the hole of the rod, and the screws of the cheeks. A bent screw, a crack or a loose cheek means: do not use the base.

## What to report after you have built one

The first base is the test of this design. Please open an [issue](https://github.com/polvinc/HEMY/issues) with:

- what the shop said: which parts it refused, at which price, and the total that you paid;
- the **friction** of the azimuth plate that you measured;
- the **play** of the azimuth: come from one side, reverse, and count the angle of the knob until the image moves;
- how far the aim moves when you push the tube lightly, and the drift over one night;
- the parts that did not fit, with the measured size;
- photos, and every step of these pages that was wrong or not clear.
