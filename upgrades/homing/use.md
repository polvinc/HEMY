# Use the Homing kit

[All upgrades](../README.md) · [Homing kit](README.md) · [Order](order.md) · [Build](build.md) · **Use**

> [!IMPORTANT]
> <!-- same: untested -->
> **Designed and calculated, never built or tested.** Have the parts that hold the telescope and the 12 V wiring checked by a qualified person before you use them.

[Every night](#every-night) · [If homing stops before the end](#if-homing-stops-before-the-end) · [If something goes wrong](#if-something-goes-wrong)

> [!WARNING]
> **Homing turns both axes at the same time, and the firmware ignores the limits while it does so.** Before each homing, look at the path of the tube, and keep a finger on **Stop!**.

## Every night

1. Balance the telescope, free the cables, clear the path. **Hold the tube and switch on:** DEC has no brake, and the RA brake opens for about 1.5 s. Keep holding it until tracking has started, or until **Un-Park**: the motors are off until then.
2. Wait for the date and time. If the page shows **Parked**, click **Un-Park**.
3. Start tracking, then click **Find Home** and watch. Wait for **At Home**.
4. Start tracking again: homing stops it. Go to a target, plate solve and synchronise. Homing erases the last synchronisation.
5. At the end, **Park**, and wait until the page shows **Parked**. Wait about 10 s more: the memory is written little by little. **Hold the tube,** then switch off.

- Before a homing with a telescope, the tube must be above the horizon and RA less than about 60° from home. Otherwise, come closer with the direction buttons.
- After a power cut, run a homing before any goto. The mount accepts a goto from the position in its memory, even if somebody has moved it.
- You do not need a homing after a meridian flip. If you use the periodic error correction (PEC), run one at the start of each session.
- With this kit, **Un-Park** works only on a parked mount. To switch the motors on, start tracking. Keep the park position at home.

### With N.I.N.A.

N.I.N.A. does nothing if the mount already believes that it is at home. Put these instructions at the start of the sequence, in this order: *Unpark Scope*, *Set Tracking* sidereal, *Wait* 5 seconds, *Find Home*, *Set Tracking* sidereal, *Slew and Center*. If the homing fails, the mount refuses the goto that follows.

### With KStars

Ekos has no button for this. In the INDI control panel, tab **Main Control**, choose **Home > Go**, and wait until the status says `At Home`. Then do a plate solve before the first target. More in the [KStars guide](../../mount/kstars.md).

### From far away

You need a camera that shows the whole mount, and a tube that is well balanced in DEC. Look before and during each homing. **At Home** also shows after a power-up and after **Home (Reset)**, because the mount believes its memory. So start tracking first, and check that **At Home** disappears. Then click **Find Home**: the **At Home** that comes back after the movement means that both sensors were found. Then check with a plate solve.

Do not click **Home (Reset)** from far away: it switches the motors off, and nobody holds the tube.

## If homing stops before the end

**At Home** does not appear, and the web page shows **Limit sense**. The mount goes back to the position that it believed before. This position is wrong if somebody turned an axis by hand. That is why **Find Home, gotos and Park are refused until Home (Reset)**. Only the direction buttons still move the mount. Switching the mount off, or starting an alignment, also lifts this refusal, but the position is no better: do the three steps below to the end before any goto.

**If you stopped the homing yourself**, with **Stop!** or a second click, the page shows no error and nothing is refused. If you had clicked **Home (Reset)** just before, the position is wrong until a homing has ended: start no goto and no Park, bring the axes near home, then start again from **Home (Reset)**.

After a homing that failed or was refused:

1. **Do not click again.** With the direction buttons, bring both axes back near home.
2. Send [`:hD#`](build.md#6-check-the-flags) in the Serial Monitor and turn each axis from one side of home to the other. A figure that never changes shows the broken sensor. Repair it.
3. Set the mount near home by eye. **Hold the tube:** **Home (Reset)** switches the motors off, and DEC has no brake. Click **Home (Reset)**, start tracking, let go only when tracking has started, then click **Find Home**.

The web page does not give the reason of a refusal. To know it, send `:hC#` in the Serial Monitor, then `:GE#` as the very next command. Watch the mount: this `:hC#` can start a homing. After a click on the web page, `:GE#` only answers `00`.

| Answer to `:GE#` | Meaning | What to do |
|---|---|---|
| `17` | date or time unknown | wait for the GPS, or set them |
| `18` | the mount is parked | **Un-Park** |
| `20` | the mount believes that it is more than 135° from home | come closer with the direction buttons |
| `21` | a sensor and the memory disagree, or the last homing failed. Gotos give this answer too | the three steps above |
| `22` | the mount was already moving. This click stops a homing, **but not a goto, a Park or a move with the buttons** | for those, click **Stop!**. Wait, then click once |

A refusal leaves tracking as it was. After a homing that failed or was stopped, tracking is off: look at the page.

**Somebody turned an axis by hand, or the memory is lost:** look at the wires first, and untwist them if needed. **Hold the tube until tracking has started**, because this click switches the motors off: **Home (Reset)**, then tracking, then **Find Home**, with a finger on **Stop!**. The mount now searches over 160°.

## If something goes wrong

`:hD#` gives the state of the two sensors, RA first. "The table" is the one of [Check the flags](build.md#6-check-the-flags).

| What you see | Likely cause |
|---|---|
| LED always off, even with the flag in the slot | sun or halogen light on the sensor, flag that lets infrared through, or no 5 V |
| LED always on, even with an empty slot | dust or a wire in the slot, or sensor soldered half a turn wrong. Look with a magnifier: the side of the sensor whose middle contact is wider must be on the edge of the board with the solder tails of `J1` |
| LED correct, but the figure of `:hD#` never changes | signal wire broken, or RA and DEC cables swapped on H1 |
| The figure of `:hD#` is the opposite of the table, on DEC | flag on the wrong notch. Cut the glue with a knife, take the flag off and turn it by half a turn |
| The figure of `:hD#` is the opposite of the table, on RA | home position wrong by half a turn, or flange fitted the wrong way round. At home, its side engraved `DOWN` must be opposite the saddle |
| `:hD#` answers a single `0`, without a comma | the option is not `ON`, or another firmware was flashed |
| An axis passes home by more than 5° in the normal case | stop: slipping flag or loose bracket |
| The position changes by more than 0.2° from one homing to the next | loose flag or bracket, or cables that push on a tube |
