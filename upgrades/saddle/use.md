[Home](../../README.md) · [All upgrades](../README.md) · [Saddle kit](README.md) · [Buy](buy.md) · [Build](build.md) · **Use** · *[En français](use.fr.md)*

# Use the Saddle kit

## Every night

- **Before you switch on:** groove parallel to the RA axis, drawer on the side that you noted. On the other side, turn DEC back by half a turn, the way it came.
- **Hold the telescope when you switch on:** the RA brake opens for about 1.5 s, and DEC has no brake.
- **Supply: 11 to 15 V only.** The outlets stay live with the mount switched off.
- **Tie your cables to the telescope,** with some slack. Never pull on them.
- **With the Power kit,** only the 10 A fuse protects the XT60: the cable you plug into it must be 16 AWG or thicker, or have its own fuse. Thin cables go to the jacks.

| Outlet | For | Limit | Polarity |
|---|---|---|---|
| XT60 | power box, dew heaters | 5 A for all outlets together, 7.5 A after the [one-hour test](build.md#4-before-the-telescope). About 2.4 A without the Power kit | + on the square end, on the left seen from outside |
| 5.5 × 2.1 mm jacks | camera, small devices | 4 A each. Plug of 5.5 × 2.1, never 2.5, body under 11.5 mm | + in the centre |

**After the first night, then once a year:** [check the cables](../rules.md#check-the-cables-before-you-close). Once a year, open the mount and repeat the 3 A test of [step 27](build.md#lay-the-cables).

## Take the drawer out

To look at the USB board: telescope off, supply unplugged, then take the lid off (two M3x25).

For a repair, the drawer comes out by 25 mm, once its wires are free:

1. Do steps 13 and 14 of [Build](build.md#open-the-mount). **Cut the two long ties of the USB cable,** then do steps 15 to 17. Cut the ties of the 12 V wires, separate the XT30.
2. Take the lid off. Pull the drawer out, and push the wires up into the tube from inside the mount.
3. Then push the drawer back, do the [multimeter checks](build.md#2-checks-with-the-multimeter), fit the lid, and do steps 25 to 36 with new ties.

## Go back to v2.0

Keep the old saddle, its cables and its plug.

1. Free the wires as above, then take the new saddle off.
2. You moved the USB adapter? Solder it back to the old cable, by the **names**. Fit the old saddle with [9 screws of class 12.9](../../hemy-v2.0/assembly.md#step-12-bolt-the-saddle-to-the-dec-reducer), 1.8 N·m. Braided sleeve on its 12 V wires, through the whole shaft: they rub there.
3. **Fuse of the saddle: 3 A, never 10 A.** The thin tracks of the old board would overheat first.
4. Check [its cables](../../hemy-v2.0/wiring.md#saddle-harness) with the multimeter, close the mount, balance DEC. At the first start, you must hear the RA brake release.
