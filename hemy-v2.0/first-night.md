# First power-up, first night, every night

*[Home](../README.md) · **Step 6 of 6** · Before: [assembly](assembly.md) · With a computer: [KStars and Ekos](kstars.md)*

This is the page to take outside. You do the first two sections **without a telescope**. Home, goto, slew: see the [ten words](how-it-works.md#10-ten-words).

> [!WARNING]
> <!-- same: dec -->
> **The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.
>
> <!-- same: supply -->
> **12 V only, plus in the centre of the plug, with a 5 A fuse on the cable.** Never more than 19 V, never 24 V. A reversed supply can destroy the electronics.

## First power-up

Do it twice, **without a telescope**:

- at [step 15.3](assembly.md#step-15-fit-the-electronics-wire-them-and-test-them) of the assembly, with the housing open: leave out points 6 and 9, then go back to [step 16](assembly.md#step-16-close-the-housing);
- once the mount is closed and on its base: all ten points.

1. Check your supply with a multimeter: 12 V, correct polarity. Keep the wires, your sleeves and your fingers away from the belts and pulleys.
2. Switch the mount on. If you have just flashed it, switch it off, then on again. The white LED of the main board must light up.
3. Connect by Wi-Fi or by USB, one USB socket at a time. Send `:GVP#` ([how to send a command](../firmware/settings.md#send-a-command)). The mount must answer `On-Step#`.
4. Set the date, the time and your location from your application, or wait for the GPS, outside. **Nothing moves until the date and time are known.** This is a safety setting, not a fault.
5. Send `:GX97#` to read the slew speed. The answer must be `1.3#` (1.33° per second). If not, an older value is still in memory: send `:SX93,3#`, then check again.
6. Put the mount in its **home position:** saddle above the mount, its groove pointing at the celestial pole.
   - DEC turns by hand. **RA does not: its brake is closed.** If RA is not in place, start tracking (point 7) and bring it there with the direction buttons.
   - Then use **Home (Reset)** on the web page (tab **Move**, *Park and home positions*), or send `:hF#`. This also switches the motors off.
7. Start tracking: in your program, on the web page, or with `:Te#`. It does not start by itself. This switches the motors on, and you should hear the RA brake release. Before that, the direction buttons do nothing.
8. Move RA slowly in both directions, then DEC.
   - The right axis must move, and stop when you release the button.
   - **Is the direction right?** See it once the mount is on its base. Stand behind the mount and look at the pole. From the home position, the **West** button must turn the saddle to your **left**. Bring RA back. Then the **South** button must turn the front of the saddle, the end towards the pole, to your **left**. In the southern hemisphere, use West, then North: both must turn to your **right**. (Read in the firmware. The author thinks, from memory, that West is right. Nobody has checked South, nor the southern hemisphere.)
   - If the direction is wrong, change `AXIS1_REVERSE` (RA) or `AXIS2_REVERSE` (DEC) to `ON` in `Config.h` and flash again.
   - Watch both belts for several turns of the pulleys. They must stay centred and must not jump.
9. Slew each axis at full speed and watch the cables.
10. Switch the mount off. The RA brake must close: try to turn the RA output by hand, it must resist firmly. DEC has no brake: only friction holds it.

**Watch the cables.** Never set the two meridian limits above **60 minutes** (15°). With 60 minutes, RA stops about 105° from home. Without these limits, it could turn by 270° on one side and pull the cables. How to read and change them: [limits](../firmware/settings.md#limits).

**The RA brake can open for a moment when you switch on.** The calculation gives about 1.5 s: 0.3 to 0.5 s without motor power, then about 1 s while the motor driver calibrates. Without motor power, only friction holds RA: about 9 N·m, measured on DEC, which has the same reducer and motor. A level telescope of more than about 5 kg can then turn. With a telescope, always switch on in the home position and hold the tube.

## The weight allowed

<!-- same: payload -->
**Weight: 15 kg at most at 48° of latitude,** telescope, camera and accessories together, with their centre of gravity 15 cm at most from the saddle. Less if it is further out, or if you live nearer the equator. Calculated.

Other distances and latitudes: [the table](order/README.md#how-much-it-can-carry).

## First night

1. Tick every line of the [final checklist](assembly.md#final-checklist).
2. Set up the base: turn and tilt it until the RA axis points at the celestial pole, by eye.
3. Follow [Every night](#every-night).
4. Do the **polar alignment:** turn the screws of the base until the RA axis points exactly at the pole. HEMY has no polar scope. The easy way is a camera and a program, for example the polar alignment of Ekos ([settings](kstars.md#settings-of-the-mount-in-ekos)).
5. Watch the cables during the first slews, and the tube during the first [meridian flip](kstars.md#the-meridian-flip), with a hand on the power switch.
6. Look at the stars without guiding. If they drift steadily in RA, see the [last section](#something-is-wrong).
7. Then guide: the [settings of PHD2 for HEMY](../firmware/guiding.md).

## Every night

### Before every session: balance the tube in DEC

After power-up, both motors stay off until you start tracking or launch a goto. Until then, only friction holds the tube in DEC. On the v2.0 of the author, DEC begins to turn at about 9 N·m: that is a telescope of 11 kg, 8 cm off balance, or 15 kg, 6 cm off. Keep to half of it: 4 cm at most at 11 kg, 3 cm at 15 kg.

1. **Before you fit the telescope,** look at two things:
   - the saddle must be above the mount. If not, bring RA there with the motors: point 6 of the [first power-up](#first-power-up);
   - the bar of the telescope must have a stop screw at each end. Without them, the telescope can slide out of the saddle.
2. Switch the power **off**. Fit the telescope and tighten **both** knobs. Hold the tube and let DEC turn gently by hand.
3. If the tube swings to one side, bring it back upright and **hold it firmly**.
4. Loosen the knobs, slide the tube a little, then tighten **both** knobs. Never loosen the knobs without holding the tube.
5. Try again until the tube stays put in any direction.
6. Turn DEC by hand to the home position: tube above the mount, pointing at the celestial pole.
7. **Hold the tube** and switch the mount on. Wait until the date and time are known.
8. Click **Home (Reset)**, or send `:hF#`. The mount remembers its last position, which is wrong once you have turned an axis by hand.
9. Start tracking, or launch a first goto. Let go of the tube only when tracking runs.

Has the tripod moved since the last time? Then do the polar alignment again: point 4 of the [first night](#first-night).

### At the end

1. Park the mount (it goes to its rest position) and wait until it has stopped. In KStars, wait until `OnStep Status` says `Parked`.
2. Wait about 10 s more: the memory is written little by little.
3. **Hold the tube,** then switch off.
4. Hold the tube while you loosen the knobs to take it off.

### After a power cut

Hold the tube at once, and until tracking runs again. The mount starts from the position in its memory, even if an axis was turned by hand. **It does not refuse a goto,** so it can then go to a wrong place. Start tracking. Before any goto, do a plate solve and a sync: a picture of the stars tells the mount where it points.

## After the first night, then once a year

1. No telescope. Unplug the supply.
2. [Check the 28 screws](assembly.md#check-the-28-screws) of the frame.
3. Take off only the bottom plate and [check the cables](assembly.md#check-the-cables).

**After any work on the brake or on the RA belt:** no telescope, power off, turn the RA output by hand. It must resist firmly.

## Something is wrong

| You see | Probable reason | What to do |
|---|---|---|
| Nothing moves, and the mount answers | The date and time are not known: `:GX89#` answers `1` | Wait for the GPS outside, or [set them by hand](../firmware/settings.md#date-time-and-place) |
| Nothing moves, and `:GX89#` answers `0` | The motors are off, or the mount is parked | Start tracking. If it is parked, send `:hR#` |
| The GPS never finds the time | No view of the sky, or it stopped searching, 10 minutes after power-up | Go outside, switch off and on again, or set the time by hand |
| Without guiding, the stars drift steadily in RA by about 9 arcmin per hour | The true ratio of your reducers may be 101:1 | Count the turns and change two values: [step 5](assembly.md#step-5-check-the-dec-reducer) |
| Tracking stops by itself | A limit: 60 minutes (15°) past the meridian, 80° of altitude, or 10° below the horizon | Send the goto again: past the meridian, the mount changes side. See the [limits](../firmware/settings.md#limits) |
| No Wi-Fi network `HEMY-SWS` | It needs about 30 s after switch-on. Later: the module was not flashed, or is the wrong way round | See the [Wi-Fi module](../firmware/README.md#wi-fi-module) |
| A motor stalls during a slew | Too much load for the speed | Send `:SX93,4#` (about 0.9 deg/s). Check the belt tension, the balance and the load |
| You do not hear the RA brake release | It has no power | Do not move RA. Unplug the supply and check the [two brake wires](wiring.md#brake) |

More faults, and the red LED of the main board: [troubleshooting](../firmware/settings.md#troubleshooting). Still stuck? Ask on the [Discord server](https://discord.gg/SYYkTSaXZt) or in the [Discussions](https://github.com/polvinc/HEMY/discussions).
