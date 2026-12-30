[Home](../../README.md) · [All upgrades](../README.md) · [Homing kit](README.md) · [Buy](buy.md) · [Build](build.md) · **Use** · *[En français](use.fr.md)*

# Use the Homing kit

> [!WARNING]
> **While it looks for home, the mount ignores its limits, and both axes can turn together.** First look at the path of the tube: above the horizon, RA less than 60° from home. Finger on **STOP**.

## Every night

1. **Hold the tube** from switch-on until tracking runs: DEC has no brake.
2. Wait for the date and time. If the page shows **Parked**, click **Un-Park**.
3. Start tracking, click **Find Home**, and watch until **At Home**.
4. Start tracking again. Go to a target, plate solve, synchronise.
5. At the end, **Park**. Wait 10 s after **Parked**, hold the tube, switch off.

After a power cut, find home before any goto. Leave **Look for home at each start** off (**Settings > Home sensors**): the mount would move with nobody beside it.

## With your programs

- **N.I.N.A.**, start of the sequence: *Unpark Scope*, *Set Tracking* sidereal, *Wait* 5 s, *Find Home*, *Set Tracking* sidereal, *Slew and Center*.
- **KStars:** in the INDI panel, **Main Control > Home > Go**. Wait for `At Home`, then plate solve.
- **From far away:** a camera must show the whole mount. Never click **Home (Reset)**: it switches the motors off, and nobody holds the tube.

## If the mount stops before home

It then refuses gotos and parking, as it doubts its position.

1. With the direction buttons, bring both axes **less than 30° from home**. If somebody turned them by hand, first untwist the cables.
2. Send `:hD#` and turn each axis from one side of home to the other. [A figure that never changes](build.md#if-a-sensor-does-not-answer) shows the faulty sensor.
3. **Hold the tube.** Click **Home (Reset)**, start tracking, click **Find Home**. RA turns first, then DEC, by 30° at most.

If the stop changes by more than 0.2°, a flag or a bracket is loose.

## Closer still (optional)

Home can be a few degrees off, always the same way. To correct it: align on the pole, find home, start tracking, go to a star in the west and plate solve in coordinates of today (JNow), **without synchronising**. Type the differences in **Settings > Home sensors**, in arcseconds:

- RA: 15 × (RA of the mount − real RA, in seconds of time). Southern hemisphere: change the sign;
- DEC: real declination − declination of the mount.

If the error doubles, change the sign. Corrections add up.

## Go back

Set `HEMY_KIT_HOMING` to `OFF` and [flash](../../firmware/README.md). Everything can stay in the mount.

To take the kit out: open as in [steps 1 to 5 of Build](build.md#1-open-the-mount), unplug and remove the boards and brackets, unsolder or insulate the `H1` wires. With the link board, unplug J3 and J4 instead: its `H1` wires stay. Each flag is glued to its cable tube: leave it if nothing rubs, or change the tube for the spare.

**Remove this kit before you take out the Power or Saddle kit:** the flags sit on their tubes.
