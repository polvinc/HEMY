# Calculations of the author

*[Home](../README.md)*

**The notes in this folder are in French, except the one on standard parts. A builder needs nothing from them:** what matters is already in the English guides. They are about HEMY v2.0, except the same one. The figures come from the 3D files, the schematics, the firmware and data sheets, or are assumptions. Measured on a real mount so far: the torques held by the two axes (first line below) and the [guiding](../firmware/guiding.md).

## The six results that matter

| Result (calculated, except the first one) | Where you use it |
|---|---|
| **Measured on the v2.0 of the author:** the RA brake holds at least 59 N·m. The motors now set the limit. 25 N·m on the RA axis, so 15 kg at most at 48° of latitude | [How much it can carry](../hemy-v2.0/order/README.md#how-much-it-can-carry) |
| The saddle has 11 holes, but only 9 can take a screw. Never remove a screw of the reducer to make room | [Step 12](../hemy-v2.0/assembly.md#step-12-bolt-the-saddle-to-the-dec-reducer) |
| The ratio of the reducers is very probably 101, not 100. With the wrong value, the stars drift by 8.9 arcmin per hour. Each builder counts the turns | [Step 5](../hemy-v2.0/assembly.md#step-5-check-the-dec-reducer) |
| The RA brake opens for about 1.5 s at switch-on. For a part of this time, the motor has no power | [First night](../hemy-v2.0/first-night.md) |
| Under 12 V, the motors give 28.9 N·m at 2° per second, but 23.6 at 2.5° and about 39 at 1.33°. Since January 2027 the speed is 1.33° per second, 1.25 on v2.1 | [Firmware](../firmware/README.md) |
| The memory chip U11 of the main board has no ground: one bridge of solder repairs it | [Boards](../hemy-v2.0/order/3-boards.md) |

## The files

| File | What it is |
|---|---|
| [`notes.fr.md`](notes.fr.md) | The model of the mount, its results and its limits |
| [`improvements.fr.md`](improvements.fr.md) | Ideas: safety, cost, performance |
| [`electronics-audit.fr.md`](electronics-audit.fr.md) | Check of all the boards of v2.0 and its upgrades |
| [`hemy_model.py`](hemy_model.py), [`out/`](out) | The model in Python, and its curves |
| [`standard-parts.md`](standard-parts.md) | Fewer different screws, fewer shops, metal prices for one, two or five: v2.1 and Polar Base, in English |
| [`kstars-patches/`](kstars-patches/README.md) | Corrections for INDI and KStars, in English, for developers. HEMY works without them |

To run the model with your own values (Python 3 with numpy and matplotlib). It writes its curves in `out/`:

```bash
python3 engineering/hemy_model.py --set latitude=43
```
