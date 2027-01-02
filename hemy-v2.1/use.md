# Use HEMY v2.1

[Home](../README.md) · [HEMY v2.1](README.md) · [Parts](parts.md) · [Buy](buy.md) · [Build](build.md) · [Wiring](wiring.md) · **Use** · *[En français](use.fr.md)*

> [!WARNING]
> <!-- same: dec -->
> **The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.

## How much it can carry

<!-- same: payload -->
**Weight: 15 kg at most at 48° of latitude,** telescope, camera and accessories together, with their centre of gravity 15 cm at most from the saddle. Less if it is further out, or if you live nearer the equator. Calculated.

Distance = from the saddle to the point where the tube balances, with its camera, **plus 1 cm.**

| Largest weight, by latitude | 48° | 43° | 35° | 30° | 0° |
|---|---|---|---|---|---|
| Distance **12 cm** at most | 15 kg | 15 kg | 15 kg | 14.4 kg | 12.4 kg |
| Distance **15 cm** at most | 15 kg | 14.9 kg | 13.3 kg | 12.5 kg | 10.8 kg |
| Distance **20 cm** at most | 13.4 kg | 12.2 kg | 10.9 kg | 10.3 kg | 8.8 kg |

Never more than 15 kg. Beyond 20 cm: do not mount it. Between two lines or two columns: the smaller weight. Beyond 48°: that of 48°.

With the power off, a brake holds RA, the axis that follows the sky. On the v2.0 of the author, which has the same one, it held [59 N·m](../hemy-v2.0/order/README.md#what-was-measured) without slipping. The table is for 25 N·m. At 1.25° per second, the RA motor gives 34 N·m at 11 V, with 30 % kept in reserve (calculated, never measured).

The body was calculated again at 15 kg, centre of gravity 15 cm from the saddle: the plates and the saddle stay far from their limit, and the most loaded screw keeps a margin of 2.5 against slipping. **This margin comes from the tightening:** keep to the torques of the build guide. [The figures](../engineering/notes.fr.md#hemy-v21-à-15-kg-janvier-2027) (in French).

**After any work on the brake or the RA belt:** no telescope, power off, turn RA by hand. It must resist firmly.

## The one-hour test

The closed case keeps its heat: how much current may the saddle give? **Until this test: 5 A in all, and not in full sun.**

1. Supply unplugged, tape an insulated thermometer probe to the power board, its wire out through the hole of the vent in the rear plate (unscrew the vent), away from the belts. Close the doors.
2. Start tracking, with a supply of 11 A or more. Load the XT60 of the saddle, with 12 V lamps for example: 2 A, then 3.5, 5 and 7.5 A (90 W). Wait each time until the temperature rises by less than 1 °C in 10 minutes.
3. **Stop at 60 °C.** For each current, note how much hotter the board is than the outside air.
4. Outside air + this figure must stay below 60 °C. In full sun, add 17 °C (calculated).

**Never more than 7.5 A.** A computer that asks for 10 A needs its own cable.

## The counterweight, for heavy tubes

It halves the work of the RA motor and brake, a little less where the table says 180 mm. It changes neither the weight allowed nor DEC. **Bar of 20 mm, weight of 5 kg at most.**

| Middle of a 5 kg weight, from its support | distance 12 cm | 15 cm | 20 cm |
|---|---|---|---|
| Telescope of 9 kg | 75 mm | 100 mm | 145 mm |
| 10.7 kg | 105 mm | 140 mm | 180 mm |
| 13 kg, if the first table allows it | 155 mm | 180 mm | 180 mm |
| 15 kg, if the first table allows it | 180 mm | 180 mm | never |

- **Never beyond 180 mm.** Telescope below 8 kg: a weight of 2 to 3 kg, or none.
- **Always a collar on each side of the weight.** At the start the bar slopes down.
- **The telescope goes on last and comes off first.** With the weight alone, a light tripod can tip over: one leg toward the pole, under the weight.
- Keep 33 cm free all round the RA axis. Never lift by the bar, never lean on it. Weight off before you move the tripod. Tighten the bar on a bench, never on the tripod.

## Connections

| Where | What |
|---|---|
| Foot, XT60 | 12 V in: **11 to 15 V,** cable with its 15 A fuse |
| Foot, round plug | the Polar Base. The push button cuts it together with the mount: plug it in with the button released. Without the base: cap on, 2 A fuse out |
| Saddle, XT60 and two jacks | 12 V for camera and computer, 4 A at most on each jack |
| Saddle, USB-C | the computer: two ports, first the mount (9600 baud), then the Polar Base (115200) |
| Phone | Wi-Fi `HEMY-SWS`, then the [web page](../firmware/README.md#the-web-page) |

The saddle gives 0.4 to 0.6 V less than the battery (calculated). If your camera needs 11 V, stop at 11.6 V at the battery. A shorter supply cable helps.

The cable you plug into the XT60 of the saddle must be 16 AWG or thicker, or have its own fuse. Thin cables go to the jacks. After a short circuit in a jack, check F1 and look at the 12 V board of the saddle before you use it again.

## Every night

**Start position:** saddle on top, its groove toward the celestial pole. RA turns only with the direction buttons, never by hand: its brake is closed.

1. Mount on a steady tripod, in the start position, power off.
2. Counterweight, if any. Then the telescope: both knobs tight by hand, a stop screw at each end of its bar, a 3 mm safety cord from the hole of the saddle to a ring of the tube. A small mark where a clamp presses is normal.
3. **Balance DEC.** Hold the tube and let it turn gently. If it swings, slide its bar in the saddle and tighten both knobs. **The balance point of the tube must lie 4 cm at most from the middle of the saddle at 11 kg, 3 cm at most at 15 kg.** Without power, DEC begins to turn at about 9 N·m (measured on a v2.0), that is 8 cm at 11 kg and 6 cm at 15 kg: keep to half of it. **Bring it back to the start position.**
4. Plug in camera and computer. **Hold the tube,** then switch on. The RA brake stays closed until the mount tracks.
5. Give the date and time: on the web page, touch **Send the time of this device.** KStars does it by itself. **Un-Park** if the page asks, then start tracking. Now let go.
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
| Doors | never a telescope with a door open: the case is 6 to 9 times softer (calculated). [Clear doors](buy.md#clear-doors): screws at 0.3 N·m, water and soap only |

## Rain and care

The seals are drawn for rain, not for a water jet nor salt air. **The Polar Base is not waterproof:** take it in.

| When | What |
|---|---|
| The mount stays outside | telescope off, RA a quarter turn from the start, sockets of the saddle down with their caps on, 12 V off. First try a shower of five minutes, dry paper inside |
| After one month | open a door. Mist is normal, drops are not |
| Twice a year | look at the rubber rings of both axes and at the vent; take off the door -Y (Torx T10): no water must lie inside. Put it back as in [step 30](build.md#30-the-two-doors) |
| Once a year | look at the cables and the black 12 V wires: a broken one sends its current through the thin USB wire. A little grease on the outside screws |
