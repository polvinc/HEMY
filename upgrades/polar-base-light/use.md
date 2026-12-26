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

You need a way to measure the error: a camera with the polar alignment of KStars/Ekos or the Three Point Polar Alignment of N.I.N.A., or any other tool that shows the error in arcmin. Telescope on, balanced in DEC, tube held when you switch the mount on.

1. **Azimuth to the middle:** the sides of the cheeks and of the lower plate are flush. You then have 6° each way. Stay near the middle and turn the tripod instead: near the ends the azimuth screw leans in its bearings, and at the east end only 3 mm of thread are left.
2. Point the base roughly north, **one tripod leg away from the pole**.
3. **Altitude:** set the gap between the nut under the bar and the top of the yoke, with a ruler.

   | Latitude | 20° | 25° | 30° | 35° | 40° | 43° | 45° | 48° | 50° | 55° | 60° | 65° |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|
   | Gap, mm | 57.8 | 52.1 | 46.3 | 40.3 | 34.2 | 30.4 | 27.9 | 24.0 | 21.4 | 14.9 | 8.2 | 1.4 |

   The gap goes from the nut to the metal of the yoke, also where the sleeve is on the rod. The ground must be level.
4. **Measure the error and turn the wheels.**

   | | One turn | One tooth | Which way |
   |---|---|---|---|
   | Altitude wheel, 46 teeth | 44 to 54 arcmin | about 1 arcmin | Clockwise, seen from above: the pole end goes **down** |
   | Azimuth knob, 48 teeth | 86 arcmin | about 1.8 arcmin | Clockwise, seen from the knob: the pole end goes **west** |

   The azimuth figures are angles round the vertical axis. On the sky, multiply by the cosine of your latitude: 58 arcmin for one turn at 48°.

5. **Altitude:** from any side. Its springs take out the play.
6. **Azimuth: always finish in the same direction,** best clockwise. If you go too far, turn back by **half a turn** and come again: about 16 arcmin of the knob are lost at each change of direction, 31 at worst.
7. Measure again. There is nothing to tighten.

**Measure with the telescope on the side of the sky that you will photograph.** The mount has no counterweight, so the base bends a little when the telescope changes sides: with 10.7 kg at 48°, the pole end moves by 1 to 2 arcmin to each side (calculated). Do not look for a smaller error than that. It is slow, and the autoguiding corrects it.

**You reach the altitude wheel better** when RA is turned by 30 to 60° away from the home position. The hand comes from the south, from below or from the side.

Do not adjust in strong wind. The calculation goes up to gusts of 30 km/h.

## Another latitude

One rod covers about 15°. For the next range you need another rod, and another sleeve or none: see [Work at home](build.md#work-at-home).

1. Telescope off, mount and base off the tripod, on a table. **Look at the end of the rod first:** it must be flush with the top of the bar PL-B06.
2. A second person holds the mount **until step 11 of the guide is finished.** Take the clip PL-P04 off and turn the second nut down until the springs are loose. Take out the two cone screws of the bar, then the nut on the tip of the rod.
3. Turn the rod out of the wheel. **The springs and washers are then loose in the window:** hold them. Take the bar PL-B06 and its nut off the old rod: they go on the new one.
4. Go on with steps 7 to 9 and 11 of the [guide](build.md#altitude-steps-6-to-9).

## Care

After the first night, after a long drive, then once per season, telescope off:

- [ ] **Every paint line** is still straight: six cone screws, bar, six mount screws, three hold-down screws, the rod end screw PL-H02
- [ ] The end of the threaded rod is still **flush with the top of the bar PL-B06.** If it sits lower, stop: the rod is coming out
- [ ] A feeler gauge of 0.05 mm does not go under the feet of the cheeks, on their inner side. The six foot screws are hidden: this is the only way to check them
- [ ] The free end of the tilt plate has no play
- [ ] Both wheels turn as on the first day
- [ ] The clip PL-P04 and its two screws are there, and not cracked
- [ ] A thin film of grease on the threaded rod and on the azimuth screw. None on the PTFE cloth

Keep the base dry: steel screws in aluminium corrode with dew. Do not leave it outside without a cover.

**After a shock** (tripod down, somebody ran into the telescope): telescope and mount off. Look at the threaded rod, the azimuth screw, the six cone seats, the yoke round the hole of the rod, and the screws of the cheeks. A bent screw, a crack or a loose cheek means: do not use the base.

## What to report after you have built one

The first base is the test of this design. Please open an [issue](https://github.com/polvinc/HEMY/issues) with:

- what the shop said: which parts it refused, at which price, and the total that you paid;
- the **friction** of the azimuth plate that you measured;
- the **play** of the azimuth: come from one side, reverse, and count the angle of the knob until the image moves;
- how far the aim moves when you push the tube lightly, and the drift over one night;
- the parts that did not fit, with the measured size;
- photos, and every step of these pages that was wrong or not clear.
