# Use HEMY v2.1

[Home](../README.md) · [HEMY v2.1](README.md) · [Parts](parts.md) · [Buy](buy.md) · [Build](build.md) · [Wiring](wiring.md) · **Use** · *[En français](use.fr.md)*

> [!WARNING]
> <!-- same: dec -->
> **The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.

## The brake test

With the power off, a brake holds RA, the axis that follows the sky. This test tells how much your own mount may carry.

<img src="pictures/brake-test.svg" width="760" alt="The brake test seen from above: a bar in the saddle, a luggage scale 0.30 m from its middle">

1. Doors closed, mount fixed to a bench, power off. No telescope, no counterweight.
2. Clamp in the saddle a stiff dovetail bar, like the one under a telescope, that reaches more than 30 cm from the middle on one side. Turn DEC until the bar is at a right angle to the RA axis.
3. Hook a luggage scale on the bar, **0.30 m** from the middle of the saddle.
4. Stand clear. Pull slowly, square to the bar, to turn RA: up to **87 N, 8.9 kg on the scale** (26 N·m). Then the other way.

| RA | What you may do |
|---|---|
| holds at 87 N in both directions | passed: the lines "passed" below |
| slips between 67 and 87 N | the line "before the test" |
| slips below 67 N (6.8 kg) | **no telescope.** Check the brake, its set screws, the pulleys and the RA belt |

Distance = from the saddle to the point where the tube balances, with its camera, **plus 1 cm.**

| Largest weight, by latitude | 48° | 43° | 35° | 30° | 0° |
|---|---|---|---|---|---|
| **Before the test,** distance 20 cm at most | 10.7 kg | 9.8 kg | 8.7 kg | 8.2 kg | 7.0 kg |
| **Passed,** 15 cm at most | 13 kg | 11.8 kg | 10.5 kg | 9.9 kg | 8.6 kg |
| **Passed,** 12 cm at most | 13 kg | 13 kg | 12.1 kg | 11.5 kg | 9.9 kg |

From 15 to 20 cm: the first line, always. Beyond 20 cm: do not mount it. Between two columns: the smaller weight. Beyond 48°: that of 48°. Test again after any work on the brake or the RA belt.

## The one-hour test

The closed case keeps its heat: how much current may the saddle give? **Until this test: 5 A in all, and not in full sun.**

1. Supply unplugged, tape an insulated thermometer probe to the fuse board, its wire out through the hole of the vent in the rear plate (unscrew the vent), away from the belts. Close the doors.
2. Start tracking, with a supply of 11 A or more. Load the XT60 of the saddle, with 12 V lamps for example: 2 A, then 3.5, 5 and 7.5 A (90 W). Wait each time until the temperature rises by less than 1 °C in 10 minutes.
3. **Stop at 60 °C.** For each current, note how much hotter the board is than the outside air.
4. Outside air + this figure must stay below 60 °C. In full sun, add 17 °C (calculated).

**Never more than 7.5 A.** A computer that asks for 10 A needs its own cable.

## The counterweight, for heavy tubes

It halves the work of the RA motor and brake. It changes neither the weight allowed nor DEC. **Bar of 20 mm, weight of 5 kg at most.**

| Middle of a 5 kg weight, from its support | distance 12 cm | 15 cm | 20 cm |
|---|---|---|---|
| Telescope of 9 kg | 75 mm | 100 mm | 145 mm |
| 10.7 kg | 105 mm | 140 mm | 180 mm |
| 13 kg, if the first table allows it | 155 mm | 180 mm | never |

- **Never beyond 180 mm.** Telescope below 8 kg: a weight of 2 to 3 kg, or none.
- **Always a collar on each side of the weight.** At the start the bar slopes down.
- **The telescope goes on last and comes off first.** With the weight alone, a light tripod can tip over: one leg toward the pole, under the weight.
- Keep 33 cm free all round the RA axis. Never lift by the bar, never lean on it. Weight off before you move the tripod. Tighten the bar on a bench, never on the tripod.

## Connections

| Where | What |
|---|---|
| Foot, XT60 | 12 V in: **11 to 15 V,** cable with its 15 A fuse |
| Foot, round plug | the Polar Base. Plug it in with the 12 V unplugged. Without the base: cap on, 3 A fuse out |
| Saddle, XT60 and two jacks | 12 V for camera and computer, 4 A at most on each jack |
| Saddle, USB-C | the computer: two ports, first the mount (9600 baud), then the Polar Base (115200) |
| Phone | Wi-Fi `HEMY-SWS`, then the [web page](../firmware/README.md#the-web-page) |

The saddle gives 0.4 to 0.6 V less than the battery (calculated). If your camera needs 11 V, stop at 11.6 V at the battery. A shorter supply cable helps.

The cable you plug into the XT60 of the saddle must be 16 AWG or thicker, or have its own fuse. Thin cables go to the jacks. After a short circuit in a jack, check F1 and look at the 12 V board of the saddle before you use it again.

## Every night

**Start position:** saddle on top, its groove toward the celestial pole. RA turns only with the direction buttons, never by hand: its brake is closed.

1. Mount on a steady tripod, in the start position, power off.
2. Counterweight, if any. Then the telescope: both knobs tight by hand, a stop screw at each end of its bar, a 3 mm safety cord from the hole of the saddle to a ring of the tube. A small mark where a clamp presses is normal.
3. **Balance DEC.** Hold the tube and let it turn gently. If it swings, slide its bar in the saddle and tighten both knobs. **Bring it back to the start position.**
4. Plug in camera and computer. **Hold the tube,** then switch on: the RA brake opens for about 1.5 s. With a counterweight, leave the button pressed and switch on at the battery.
5. Wait for the date and time: outside, the GPS gives them. **Un-Park** if the page asks, then start tracking. Now let go.
6. Look at the path of the tube, then **Find Home,** a finger on **STOP:** no limit applies here. Start tracking again. It stops before home? See [Find Home with sensors](../firmware/settings.md#find-home-with-sensors).
7. Aim the axis at the pole with the [Polar Base](../polar-base/use.md). Choose your target.

**At the end:** park, wait 10 s, hold the tube, switch off.

**After a power cut:** hold the tube, start tracking, come back near the start position, then **Find Home**.

With a computer: [programs and ports](../firmware/README.md#works-with), [KStars](../hemy-v2.0/kstars.md), **[guiding with PHD2](../firmware/guiding.md)**. Something wrong? [Troubleshooting](../firmware/settings.md#troubleshooting).

## Limits

| | |
|---|---|
| RA | stops 15° past the meridian, the north-south line of the sky: about 105° from the start. **Never set more:** the cables would twist |
| Height of the target | −10 to 80°, see the [settings](../firmware/settings.md#limits) |
| Doors | never a telescope with a door open: the case is 6 to 9 times softer (calculated) |

## Rain and care

The seals are drawn for rain, not for a water jet nor salt air. **The Polar Base is not waterproof:** take it in.

| When | What |
|---|---|
| The mount stays outside | telescope off, RA a quarter turn from the start, sockets of the saddle down with their caps on, 12 V off. First try a shower of five minutes, dry paper inside |
| After one month | open a door. Mist is normal, drops are not |
| Twice a year | look at the rubber rings of both axes and at the vent; take off the door -Y (Torx T10): no water must lie inside. Put it back as in [step 30](build.md#30-the-two-doors) |
| Once a year | look at the cables and the black 12 V wires: a broken one sends its current through the thin USB wire. A little grease on the outside screws |
