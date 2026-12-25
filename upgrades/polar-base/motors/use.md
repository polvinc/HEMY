# Use the motors of the Polar Base

[All upgrades](../../README.md) · [Polar Base](../README.md) · [Motors](README.md) · [Order](order.md) · [Build](build.md) · **Use** · [Firmware](../firmware/README.md) · [KStars](../kstars.md)

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

Only after every test of [Build the motors](build.md). Read [Safety](README.md#safety) again: **stay near the base, with the main switch in reach.**

**On this page:** [every night](#every-night) · [N.I.N.A.](#settings-in-nina) · [tell the base where it stands](#tell-the-base-where-it-stands) · [wheels by hand](#turn-the-wheels-by-hand) · [after a trip](#after-a-trip) · [faults](#what-you-see-what-it-means) · [limits](#limits-of-travel) · [dead zone](#the-dead-zone-when-you-reverse) · [care](#care-of-the-motors)

## Every night

1. Main switch OFF, arc brake closed (its arrow points at the pivot screw). By hand: azimuth on the middle line, latitude to better than 2°.
2. **Evening test of the end switches, about 15 seconds:**

   | | Do this | The fan must |
   |---|---|---|
   | a | Main switch ON | stand still |
   | b | Push START, let go | start, and go on |
   | c | Press the lever ALT. Keep it pressed and push START | stop, and stay still |
   | d | Let go of both. Push START, then press the lever AZ+ | start, then stop |
   | e | Push START | start, and go on |

   **If one line is wrong, do not use the motors tonight.** Turn the wheels by hand, main switch OFF, and look at [the table of faults](#what-you-see-what-it-means). Keep your fingers away from the wheels and belts.

   Press the lever AZ+ with the tip of a pencil or with a 3 mm hex key, from the south, away from the plate PB-B01: a finger does not fit there. Do the same for ALT if your finger does not reach it.

   **A good evening test does not prove that all four ends are guarded.** It does not test AZ−, nor the place of the cam PB-P18 and of the block PB-P15. Look at the paint lines, do [test 2](build.md#test-them-with-power) once a month with the telescope off, and stay beside the base.
3. [Tell the base where it stands](#tell-the-base-where-it-stands).
4. Connect KStars or N.I.N.A. and align: the steps are in the [KStars guide](../kstars.md#each-evening), and [below for N.I.N.A.](#settings-in-nina) **Stay near the base, with the main switch in reach.**
5. Heavy setting: open the arc brake for the fine part. 6 mm key, turn back **until the stop arm of the red flag touches the pivot screw**. The altitude screw holds the telescope. With the light setting you may leave it closed.
6. Let the program finish. Wait until nothing moves, then **main switch OFF**.
7. Close the arc brake if you opened it: slowly to the hard stop, **10 N·m** (light setting: 7 N·m). The arrow must point at the pivot screw again, within 5°. This can move the aim by up to 0.8 arcmin while you pull, and 0.6 may stay.
8. Measure the error again, without automatic correction. If it is off, open the brake, aim higher by the amount you saw, and close it again. If it is good, **leave the box off**. The screws and the brakes hold. No more heat, no more noise.

Do not switch on again after the alignment: a motor can jump to its nearest step, up to 0.1 arcmin in altitude and 0.2 in azimuth (calculated).

### Settings in N.I.N.A.

In the OAPA panel of TPPA, once:

| Field | Value | Why |
|---|---|---|
| `Calibration Factor`, both axes | **300** | the fixed scale of this base |
| `Factor from` | `Steps/arcmin` | |
| `Speed (steps/s)` | 2000 | |
| `Backlash mode` | `Off` | the firmware does it. Another value is ignored |
| `Move cap (')` | 30 | the largest single correction |
| Run, hold, microsteps | leave them | the firmware ignores them |

Connect the mount first, then OAPA: TPPA looks for the board on all the COM ports, so it is better if the port of the mount is already taken (our advice, not tried). A refused move is only written in the log of N.I.N.A.: **if nothing moves, look at the page of the board.** `Controller aligns` works too, one axis at a time.

## Tell the base where it stands

The firmware moves nothing until it knows the position. **The marks** are the middle line of the azimuth and one latitude on the scale, the one of your site. You found them once, when you built the motors: [Find the middle](build.md#find-the-middle-once).

1. Main switch OFF. Turn both wheels by hand to the marks. Main switch ON, START.
2. On the page of the board, type the latitude and press **On the marks**. Or send `middle 48` with the small program.

Two ways to do this less often:

- **Always on its marks.** Press this button of the page, or send `start marks`. At each power-up the board then takes for granted that you did step 1, and KStars can move the base at once. **It is a promise that you make each evening:** forget it once, and the soft limits are wrong by as much. If the last position in memory is up to 2° away from the marks, the firmware makes the soft limits narrower by the difference. The differences of several evenings add up, until you press **On the marks**. If the last position is further away, or if the sum passes 4°, it asks you.
- **Nobody touched the wheels.** The board remembers its last position. After a power-up it offers it, and you confirm it on the page or with `confirm`. After a power cut in the middle of a move it does not offer anything: use the marks.

When only the USB or the PC restarts, the board keeps its position by itself, if it can read the drivers.

## Turn the wheels by hand

1. Stop any move in the program and wait until the motors stand still.
2. **Main switch OFF.** The firmware takes the current off the motors 5 s after each move, but only the main switch is sure.
3. Turn slowly, one turn in five seconds at most: the motor turns 2.4 or 4.5 times faster than your hand. You feel small steps: this is the magnet of the motor. A motor turned fast by hand makes a voltage and sends it into the driver.
4. After that, the position in the board is wrong. Put the base on its marks and [tell it](#tell-the-base-where-it-stands) before you use the motors.

## After a trip

An end switch has opened.

1. Both motors and the fan are off. The COM port may disappear. The telescope does not move: the screws and the brakes hold it.
2. Main switch **OFF**.
3. Which end? Look at the latitude pointer, and at the side to which the base is turned.
4. Turn that wheel by hand away from the stop: 1 turn, but 2 to 2 ½ turns at the high end of the altitude (calculated).
5. Main switch ON, push START, let go. If the fan does not start, turn a little further.
6. Put the base on its marks and [tell it where it stands](#tell-the-base-where-it-stands). The firmware has seen the power cut, and it refuses to move until then.
7. Find out why the motor went so far before you go on.

## What you see, what it means

| You see | It means | Do this |
|---|---|---|
| The fan runs as soon as the main switch is ON, without START | the contact of the relay is welded, or START is stuck | do not use the motors, change the part |
| The fan does not start, also while you hold START | a switch is open, a plug is out or a wire is broken | turn away from the end, look at the plugs |
| The fan runs only while you hold START | D2 is open or the wrong way round | change it |
| A lever is pressed, and the fan runs while you hold START | **D2 is a short circuit.** START then bypasses the end switches | change it, do not use the motors |
| A lever is pressed, and the fan goes on | the relay is welded, or the wires of END touch each other | do not use the motors |
| The fan does not start, and F2 is hot | a switch wire touches 0 V | find it, then wait until F2 is cold |
| The fuse blows when you push START | a short circuit behind the relay, or + and − are swapped | find it before you put a new fuse in |

> [!WARNING]
> **After a blown fuse, or when F2 was hot, do the evening test. Then, telescope and counterweight off, do [test 2](build.md#test-them-with-power) at all four ends** before you use the motors. A short circuit can destroy D2 or weld a contact, and you would not see it in normal use. If you are not sure, put a new D2 in.

## Limits of travel

The firmware refuses each move that would pass its **soft limits**, before the motor starts. KStars and N.I.N.A. show the reason. The [end switches](build.md#end-switches) come after them, then the metal.

| Axis | Metal stops | End switches open at | Soft limits of the firmware |
|---|---|---|---|
| Azimuth | ± 8.29° | about −7.6 and +7.8° | **± 7°** from the middle |
| Altitude | 19.7 and 65.3° | about 20.4 and 64.7° | **21 and 64°** |

- **By hand,** the whole range of 20 to 65° and ± 8° stays free. Past an end switch, the motors have no power.
- The soft limits lie ¾ to 1 ¼ turn of the wheel before the switches, so that a switch never opens in normal use.
- The 65° limit matters: at the metal stop of 65.3° the altitude belt reaches 0.09 mm into the free zone of the telescope.
- The board counts steps only, and **it does not see the hand wheels.** A soft limit is only as good as the position that you give it.
- In bench mode there are no soft limits.
- If an end switch fails and a motor runs into a stop, it stalls and buzzes. **It is strong enough to do damage.** Main switch OFF, turn the wheel back by hand. The stops are screws that also hold the base together: [change them after a stall](README.md#limits-of-the-motors), then start again from the middle.

## The dead zone when you reverse

When a motor changes direction, the telescope first stays still. It is the *lost motion* of the [base guide](../README.md#what-it-is-and-what-it-is-not), and the `Backlash` in the settings. This is **not** play in the belt: the belt gives 0.1 arcmin at most. The brakes hold the telescope by friction, and the screw must first wind up the springy metal the other way.

| Calculated dead zone, friction 0.06 (0.04 to 0.10) | Arcmin | Steps |
|---|---|---|
| Azimuth | **1.9 to 2.3** (1.2 to 3.8) | 370 to 450 (240 to 750) |
| Altitude at 48°, arc brake open | **1.8** (1.2 to 2.8) | 650 (450 to 1040) |
| Altitude at 48°, brake closed, light setting | 2.0 (1.4 to 3.3) | 740 (510 to 1210) |
| Altitude at 48°, brake closed, heavy setting | 2.7 (1.9 to 4.5) | 1000 (680 to 1640) |

The friction of your washers is not known, and the firmware does not need it. **It always ends a move from the same side:** clockwise in azimuth, pole rising in altitude. To go the other way, it first goes further than the largest dead zone of the table, then comes back up. So every correction starts and ends with the metal wound up the same way, and the dead zone drops out.

Then it does a **small move back**, a little less than the dead zone. The telescope does not move, but most of the force in the screw is gone.

- So one correction often makes the motor turn to and fro, for 2 to 9 s. This is normal.
- **Switch the compensation of the programs off,** or leave it: the firmware ignores it. It would be done twice.
- In the simulator, corrections arrive within 0.02 arcmin for every friction of the table. On a real base expect less: nobody has measured one.
- The very first move after you turned the wheels by hand can be wrong by up to the dead zone. The next one is right.
- If a correction in one direction always falls short, your friction is larger than calculated. Send `deadzone y 2500 320`: the first number is the way that it goes up, in motor steps (`x` for azimuth, 3000 at most), the second one the small move back.

## Care of the motors

**Telescope and counterweight off: do [test 2](build.md#test-them-with-power) again once a month, after a shock and after each blown fuse.** It goes past the end switches, and at the high end the altitude belt can come into the space of the telescope. When you have taken off PB-P05, PB-P15 or PB-P18, set that switch again and count its turns.

**Once per season,** with the [care of the base](../use.md#care), telescope off:

- [ ] Set screws of PB-P04. It runs true. Both belts whole and tight
- [ ] End switches: all four ends open the contact, and the turns to the metal are still the values that you wrote down. No paint line is broken (PB-P18, PB-P15, M2 screws), and the levers move freely. If PB-P15 is loose: open its two screws, close them until the pad touches, then half a turn, and set AZ+ and AZ− again. Look at PB-P15 also after the first weeks: plastic gives way slowly

### Change a belt

**Telescope and counterweight off, 12 V and USB unplugged.**

- Altitude: PB-P06 off, motor loose, belt down.
- Azimuth: PB-P05 off, motor loose, PB-P04 off with its belt.
- With both motors in, change the azimuth belt at 30° or more: lower, the two motors touch.
- Set the tension of the altitude belt between 20 and 30°, as in step 10 of [Fit it](build.md#fit-it). The altitude belt also needs PB-P15 off.
- **After the altitude belt (PB-P15 off), set AZ+ and AZ− again. After the azimuth belt (PB-P05 off), set both ends of the altitude again.**
- Then do tests 1 and 2 of the [test with power](build.md#test-them-with-power) again.
