# Use the Polar Base

[All upgrades](../README.md) · [Polar Base](README.md) · [Order](order.md) · [Build](build.md) · **Use** · [Motors, an option](motors/README.md) · [Other options](options.md) · [KStars](kstars.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

For the base turned by hand. With the motors, see [Use the motors](motors/use.md). The figures up to 15 kg are for the base alone: [the mount carries less](README.md#is-it-for-me).

<!-- same: dec -->
**The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.

## Polar alignment by hand

You need a way to measure the error: a camera with the polar alignment of KStars/Ekos or the Three Point Polar Alignment of N.I.N.A., or any other tool that shows the error in arcmin. Telescope on, balanced in DEC, tube held when you switch the mount on.

<img src="pictures/brake-arrow.png" width="820" alt="Arc brake closed: the red arrow points at the pivot screw. Arc brake open: the stop arm touches the pivot screw">

The picture leaves PB- out: `P03` is PB-P03.

**The arc brake and its red arrow.** The brake is on the east side.

- **Closed:** the arrow points at the pivot screw.
- **Open:** the stop arm touches the pivot screw. Do not turn further: the arm is only printed.
- An open brake does not let the telescope fall: the altitude screw holds it. But if you forget it, a 15 kg telescope can slip by 1.5 to 1.9 arcmin in a night, a 9.5 kg one by 0.25 to 0.5.
- **Never take the brake screw out with the telescope on.** It is also the altitude stop.

**Light or heavy setting?** Light up to 10 kg, heavy from 10 to 15 kg. With the light setting, you may leave the brake closed all the time: opening it gains only about 0.3 arcmin, and you cannot forget to close it. With the heavy setting, open it for the fine part.

### Coarse

1. Point the base roughly north, one leg toward the pole. Set the latitude on the scale.
2. Brake closed. Turn both wheels until the error is below about 10 arcmin.

### Fine

3. Heavy setting: **open the arc brake.** 6 mm key, turn back until the stop arm touches the pivot screw, 0.83 turn. A quarter turn is not enough: the arrow is already square, but the springs still press.
4. **Altitude: come to the target by raising the pole.** Seen from below, turn the wheel clockwise. If you go too far, turn back by **at least half a turn**, then come up again. One finger groove is about 2 arcmin.
5. **Azimuth: the same.** Choose one direction and always finish in it.
6. **Let the screws relax.** Turn the altitude wheel back by about 8° and the azimuth wheel by 8 to 10°, until they feel light. The telescope does not move: this is half of the lost motion.
7. **Close the brake**, if you opened it: one slow pull to the hard stop, **10 N·m** heavy, 7 N·m light. The arrow must point at the pivot screw again, within 5°. While you pull, the pole goes down by up to 0.8 arcmin, and up to 0.6 may stay.
8. Measure again. If the error is more than you accept, write it down, open the brake, aim that much higher, and close it again. **Do not correct with the brake closed:** the lost motion is larger there.

If the arrow stops more than 5° away, the brake is **not** closed. Clean the thread and put a thin film of grease on it. Do not pull harder.

Do not adjust in strong wind. The calculation goes up to gusts of 30 km/h.

**Change from light to heavy, or back:** telescope off. Go to the 65° end and support the cradle. Take the brake screw out, add or remove one 0.5 mm shim, close it with its torque. Look at the arrow. If it has moved, take PB-P03 off and glue it again.

## Care

Once per season, telescope off:

- [ ] Both wheels have the same light drag as on the first day. If not, close the collar PB-H19 or the pinch screw of PB-B08 a little
- [ ] Set screws of PB-P01, cone screws PB-H15 and their nuts, clamps of the bushes
- [ ] Ring screws: the springs still press
- [ ] PB-P01 runs true, no crack in a printed part
- [ ] **Arc brake screw:** clean it, a new thin film of grease on the thread and under the head. The arrow comes back within 5°. The stop arm is not cracked
- [ ] A thin film of grease on the two M6 screws and on the V-way. None on PB-H03 and PB-H04

With the motors, there is [a second list](motors/use.md#care-of-the-motors).

**Once a year,** take the brake screw out (telescope off, cradle supported) and look at the thread in the cradle: it is aluminium, and you use it every night.

Keep the base dry. Do not leave it outside without a cover.

## After a shock

If the tripod fell, or somebody ran into the telescope: telescope off first, then look at these places.

- the altitude screw PB-H16 and the brake screw PB-H11: straight, no damaged thread;
- the V-way under PB-B08, and the cone of PB-B08: dents. **After a hard push from the side, change PB-B08**;
- the bearings PB-H10 of the azimuth screw: they must turn without catching;
- the cone seats in the ends of the yoke PB-B05, and the cone screws PB-H15;
- the four ring springs and the pivot springs;
- with the motors, the end switches: [test all four ends](motors/build.md#test-them-with-power) again.

Small dents at these places are expected after a real accident, by calculation. A bent screw, a crack or a loose foot means: do not use the base.

**Then check the aim again.** After a push from the side, the nut PB-B08 can climb out of its V-way for a moment, and the aim can jump by up to about 14 arcmin.

## What to report after you have built one

The first base is the test of this design. Please open an [issue](https://github.com/polvinc/HEMY/issues) with:

- the **friction** that you measured, with the setting and the values of the scale;
- the **lost motion** of both axes: come from one side, reverse, and count the angle of the wheel until the image moves. One degree of the wheel is about 0.11 arcmin;
- the drift of the aim over one night, with your telescope weight and your latitude;
- the shift of the aim when you close the brake;
- with the motors, the **end switches**: the sizes of a real switch, the angle at which each contact opens, and how many turns are left to the metal after a stop with the motor;
- the parts that did not fit, with the measured size, and what the shop said about the fits;
- the price that you really paid;
- photos, and every step of these pages that was wrong or not clear.

**Before anybody orders five sets, one base must be built and measured.**
