# Calculations of the author

**The notes in this folder are in French. A builder needs nothing from them:** what matters is already in the English guides. The figures come from the 3D files, the schematics, the firmware and data sheets, or are assumptions. **Nothing was measured on a real mount.**

## The six results that matter

| Result (calculated) | Where you use it |
|---|---|
| The RA brake holds 26 N·m at best, and a telescope of 15 kg needs 26 to 30 N·m. So the limit is set at 20 N·m: 10.7 kg at 48° of latitude, or up to 13 kg for a telescope close to the saddle, after a passed brake test | [How much it can carry](../hemy-v2.0/order/README.md#how-much-it-can-carry), [brake test](../hemy-v2.0/assembly.md#step-18-test-the-brake-without-a-telescope) |
| The saddle has 11 holes, but only 9 can take a screw. Never remove a screw of the reducer to make room | [Step 12](../hemy-v2.0/assembly.md#step-12-bolt-the-saddle-to-the-dec-reducer) |
| The ratio of the reducers is very probably 101, not 100. With the wrong value, the stars drift by 8.9 arcmin per hour. Each builder counts the turns | [Step 5](../hemy-v2.0/assembly.md#step-5-check-the-dec-reducer) |
| The RA brake opens for about 1.5 s at switch-on. For a part of this time, the motor has no power | [First night](../hemy-v2.0/first-night.md) |
| Under 12 V, the motors give 28.9 N·m at 2° per second, but 23.6 at 2.5°. A telescope of 15 kg needs 25.9. So the speed is set at 2° per second | [Firmware](../firmware/README.md) |
| The memory chip U11 of the main board has no ground: one bridge of solder repairs it | [Boards](../hemy-v2.0/order/3-boards.md) |

## The files

| File | What it is |
|---|---|
| [`notes.fr.md`](notes.fr.md) | The model of the mount, its results and its limits |
| [`improvements.fr.md`](improvements.fr.md) | Ideas: safety, cost, performance |
| [`electronics-audit.fr.md`](electronics-audit.fr.md) | Check of all the boards |
| [`weather-kit.fr.md`](weather-kit.fr.md), [`weather-kit/`](weather-kit/README.md) | Study of a kit to leave the mount in the rain and follow satellites, and of a sealed metal body, December 2026. The reports of the folder are in English |
| [`hemy_model.py`](hemy_model.py), [`out/`](out) | The model in Python, and its curves |
| [`kstars-patches/`](kstars-patches/README.md) | Corrections for INDI and KStars, in English, for developers. HEMY works without them |

To run the model with your own values (Python 3 with numpy and matplotlib). It writes its curves in `out/`:

```bash
python3 engineering/hemy_model.py --set latitude=43
```
