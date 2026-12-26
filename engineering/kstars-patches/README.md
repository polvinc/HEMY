# Patches for INDI and KStars

*[HEMY with KStars and Ekos](../../mount/kstars.md) · [Polar alignment with the motors of the Polar Base Light](../../upgrades/polar-base-light/kstars.md) · [Firmware of the mount](../../mount/firmware/README.md) · [Firmware of the Polar Base Light](../../upgrades/polar-base-light/firmware/README.md)*

> [!IMPORTANT]
> **You do not need these patches.** HEMY works with KStars as it is. The patches only correct messages and states that the drivers show, and a few rare cases.
>
> **Nothing was sent** to the INDI or KStars projects. The files are ready for the day the owner wants to propose them.
>
> **Tried in a simulator only.** No real mount and no real base was used.

While testing HEMY with KStars, we found bugs in two drivers of [INDI](https://github.com/indilib/indi), the program that KStars uses to talk to the devices. They concern every mount that runs OnStepX, some also the older OnStep, and every polar base that uses the OAPA protocol, not only HEMY.

## The three folders

| Folder | Applies to | Use |
|---|---|---|
| [`indi-2.2.6.1`](indi-2.2.6.1) | INDI, tag `v2.2.6.1` | build a corrected driver today |
| [`indi-master`](indi-master) | INDI, branch `master`, commit `f6aac5a` of 2026-12-23 | propose the changes |
| [`kstars-master`](kstars-master) | KStars, branch `master`, commit `b6c6796`, read on 2026-12-24 | propose the changes |

The two INDI folders hold the same changes, with two differences:

- `0001` of `indi-2.2.6.1` is a copy of a correction that INDI `master` already has (commit `a38a621`). Its header names the author. Do not propose it.
- `0013` of `indi-master` raises the version numbers: LX200 OnStep 1.36, OAPA 3.3. In INDI 2.2.6.1 the mount driver says 1.33 without the patches. Patch `0001` raises it to 1.34. The base driver says 3.1, with or without the patches.

## INDI: what each patch corrects

Numbers: first the file in `indi-2.2.6.1`, then the one in `indi-master`.

### Mount, driver `indi_lx200_OnStep`

| Patch | Without it | With it |
|---|---|---|
| 0001 / none | *Go Home* stays "busy" for ever, even when the mount is home | It ends when the mount says that it is home |
| 0002 / 0001 | Three error texts are wrong. A mount without date and time shows "Goto Below Horizon" | "Time or Location Not Set", "Weather Sensor Init Failed", "NV/EEPROM Init Failed" |
| 0003 / 0002 | *Meridian Auto Flip*, *Preferred Pier Side* and *Pause at Home* read the answer the wrong way round: accepted looks unfinished, refused looks accepted | Accepted is OK. Refused, or no answer at all, is an alert with a message |
| 0004 / 0003 | A park that fails after an aborted park writes outside the memory of the driver | It ends in an alert. This one is in the base class of all INDI telescopes. The next patch needs it |
| 0005 / 0004 | A refused park shows "parking" for 300 s while the mount does not move | Alert at once, with the reason |
| 0006 / 0005 | A goto or a park during a slew is refused, because the mount is still slowing down. After the goto, the driver shows OK at the wrong place | The driver waits for the stop (5 s at most), then sends the command |
| 0007 / 0006 | *Track On* goes back to *Off* without a word | Alert, with the reason |
| 0008 / 0007 | A refused or failed *Go Home* stays "busy". During a search of the home sensors the mount looks idle | Alert with the reason: at once if the mount refuses, or when it has stood still for 10 s away from home. The search is shown as a movement, and a goto or a park is refused until it ends. The small pulses of an autoguider are not taken for a search |
| 0009 / 0008 | *Home, Set* switches the motors off without a word | A warning: an axis out of balance can turn on its own |
| 0010 / 0009 | A place between 0 and 1 degree West, or 0 and 1 degree South, is read from the mount with the wrong sign: London is shown East of Greenwich | Right sign |

The mount firmware of this repository takes care of two of these cases by itself: a park during a slew is done after the stop, and a search of the home sensors is shown as a movement.

#### Other mounts that these patches touch

- **Mounts with the older OnStep**, the one before OnStepX. 0005, 0006 and 0008 (0004, 0005 and 0007 in `indi-master`) also change how the driver works with them: a park, a goto during a slew, *Go Home*. 0002, 0003, 0007 and 0009 (0001, 0002, 0006 and 0008) also change what it shows. OnStep tells why it refuses since version 3.8 (October 2019), and the driver asks for it. For *Track On* the reason is only given since 4.17. With a version before 3.8, a refused *Go Home* is reported after about 10 s, and a refused *Home, Set* is not seen.
- **All mounts that speak LX200.** 0010 (0009) is in the common part. It acts on every LX200 driver that uses the standard function of INDI to read the place from the mount.
- **All telescopes.** 0004 (0003) is in the base class of INDI.

**No firmware of the older OnStep and no other LX200 mount was tried.** For the older OnStep we only read the source (versions 3.8 to 4.24, and a part of 5.1), and imitated its answers.

### Polar base, driver `indi_oapa`

| Patch | Without it | With it |
|---|---|---|
| 0011 / 0010 | A step outside ±10 degrees **runs the previous move again**. A request for one axis also repeats the last move of the other axis | The step is refused and nothing moves. Only the axis of the request moves |
| 0012 / 0011 | When the answer to a move is lost or comes after another line, the driver reports a failure but the motor goes on | The driver sends a stop |
| 0013 / 0012 | After an abort without an answer, the move stays "busy" and nobody stops the motor | Alert, and the stop is sent again until the base confirms it |

**Without these patches:** never ask for a step of more than 10 degrees, and always fill in both axes. After an abort that turns red, press it again and look at the base.

Patch 0011 / 0010 is in the code that all polar bases share: Avalon UPAS and MLAstro RPA too.

### Name in the lists

Patch 0014 / 0014 adds `HEMY` (LX200 OnStep) and `HEMY Polar Base` (OAPA) to `drivers.xml`. They are only names for the two drivers, as INDI already does for the other mounts that run OnStep. Without the patch, make such names by hand: see the page of [the mount](../../mount/kstars.md#prepare-the-driver-once) and the one of [the Polar Base](../../upgrades/polar-base/kstars.md#prepare-the-driver-once).

### Left out on purpose

- **A Home button for the polar base.** The OAPA protocol, version 1, has one command, `$H`. It moves to an end switch if the axis has one, and otherwise sets the position to zero. The driver cannot know which of the two will happen, so a button would be a trap.
- **The reason of a refusal by the base** ("error: position unknown"). The driver already writes it in its log.

## KStars: what each patch does

| Patch | Effect |
|---|---|
| 0001 | KStars looks for the home buttons of a mount under names that INDI does not use (`HOME_GO` instead of `GO`), so it never finds them. In the parts of KStars that we read, nothing uses these functions yet: this prepares the ground |
| 0002 | Adds the two HEMY names to the list of drivers, and `HEMY` to the mounts with **harmonic drives** in `mount_types.json` |

KStars finds the type of a mount by its name. Until this patch is in KStars, Ekos does not know the type of a mount called `HEMY`. The assistant of the AI guiding then asks for it: choose **Harmonic Drive**.

## How it was tested

| What | How | Result |
|---|---|---|
| Each INDI change of ours | A test in the test programs of INDI, with a simulated device on a serial line | Each change has a test that **fails without it** and passes with it. Checked on 2.2.6.1. On `master` checked for the error texts, park, *Track On* and the home buttons (0001, 0004, 0006 to 0008). The other tests pass there too |
| *Go Home* with home sensors | The real firmware of HEMY as a program, with the sensors in place, with one sensor broken, and with a home position 30 degrees away from the sensors | The arrival is shown, also after the long last move. The broken sensor gives an alert about 10 s after the stop |
| The older OnStep: *Go Home*, *Home, Set*, park, error texts | The firmware of HEMY again, with a program in between. It changes the version number, the letters of the status and the position to what the source of 4.24, 3.16 and 3.7 shows. **This is an imitation, not the real firmware** | 4.24 and 3.16: a refusal is reported at once, with the reason. The search is shown as a movement, then the arrival. 3.7: a refused *Go Home* is reported after about 10 s, also while an autoguider works, and the next goto is accepted |
| Mount driver, both versions | The real firmware of HEMY, before and after its changes of 24 December 2026, run as a program on a computer, with the driver connected over the network | Every line of the mount table was seen before and after, except 0004: there only the crash of the test program was seen. Some refusals and two of the three error codes were forced by a program between the driver and the firmware. *Go Home*, *Home, Set*, park and goto were run again with the firmware of 25 December 2026 (commit `8d5907c`) |
| Polar base driver, both versions | A program that imitates the base | Every line of the base table was seen before and after |
| Other drivers that share the code | The INDI tests of Avalon UPAS, MLAstro RPA (`master` only), Pegasus NYX-101, Celestron, PMC8 and the telescope simulator | All pass |
| Patch files | Applied to a clean copy of each version | They apply without a change |
| KStars | Checked by reading. The driver list and the JSON file can be read | **Not compiled, not run** |

Not tested: a real mount, a real base, the older OnStep, a USB cable, Linux. The drivers were compiled on macOS only.

## Build the two drivers

On Linux, first install the packages that the [INDI page](https://github.com/indilib/indi#building) lists. Then, with the path of your copy of HEMY:

```bash
HEMY=~/HEMY
git clone --depth 1 --branch v2.2.6.1 https://github.com/indilib/indi.git
cd indi
git apply "$HEMY"/engineering/kstars-patches/indi-2.2.6.1/*.patch
cmake -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build -j4 --target indiserver indi_lx200generic indi_oapa
ln -s indi_lx200generic build/drivers/telescope/indi_lx200_OnStep
```

The last line is needed: the program finds out by its name that it must talk to an OnStep mount.

You can try them without installing anything:

```bash
cd build
./indiserver/indiserver -v "$PWD/drivers/telescope/indi_lx200_OnStep" "$PWD/drivers/auxiliary/indi_oapa"
```

In Ekos, make a profile with the mode **Remote**, host `localhost`, port `7624`, mount `LX200 OnStep` and auxiliary device `OAPA`. To go back, stop the server and use your usual profile.

To run the tests of INDI, add `-DINDI_BUILD_UNITTESTS=ON` to the first `cmake` line. This needs GoogleTest. The programs are `test_lx200_onstep`, `test_lx200_coordinates` and `test_oapa`, in `build/test/drivers`.

## Before you propose them

- **INDI wants a test on real hardware, done by a person**, for each change of what a driver sends. This concerns 0004 to 0008 and 0010 to 0012 of `indi-master`. The first five add no command that moves the mount. They read the state (`:GU#`) or the last error (`:GE#`) more often, or wait before a command. The base patches stop moves, or prevent them.
- INDI wants the version number raised in the same change as the correction. Put the lines of 0013 into the change that you propose.
- Send one subject at a time. Each patch has its own explanation in its header.
- INDI takes changes on [GitHub](https://github.com/indilib/indi), KStars on [KDE Invent](https://invent.kde.org/education/kstars).
- The patches were written with the help of an AI, and their headers say so. The author line is neutral (`HEMY project`): put your own name.

## Licence

The patches keep the licence of the project that they change, not the one of HEMY: **LGPL** for INDI, **GPL** for KStars. The exact version is at the top of each file that a patch changes.
