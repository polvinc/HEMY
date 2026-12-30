[Home](../README.md) · [Firmware](README.md) · [Settings](settings.md) · **Guiding** · *[En français](guiding.fr.md)*

# Guide HEMY with PHD2

A small camera looks at a star, and [PHD2](https://openphdguiding.org/) corrects the mount. For HEMY v2.1, and for v2.0, which has the same drive.

These settings come from the logs of one HEMY v2.0: eight nights, 27 hours of guiding, from May 2025 to August 2026. On its best night it stayed within **0.5 arcsec in RA and 0.3 in DEC** (RMS, target at 61° of declination, guide telescope of 240 mm).

## What makes the difference

The RA reducer goes a little ahead, then a little behind, in a slow wave of **430.8 seconds.** The rest of the drive runs smoothly. So good guiding is three things:

1. PHD2 **knows this wave** and corrects before the star moves;
2. it corrects **often,** about once a second or faster;
3. its **calibration** is right.

## The settings

PHD2, brain button. Names as in version 2.6.13.

| Tab | Setting | Value |
|---|---|---|
| Main window | Exposure | **0.5 s,** 1 s at most. Never 2 s |
| Camera | Time lapse | 0 |
| Guiding | Enable mount guide output | ticked |
| Guiding | Auto restore calibration | ticked |
| Guiding | Assume Dec orthogonal to RA | **ticked** |
| Guiding | Calibration step | 1000 ms for a guide telescope of about 240 mm. Another one: the button beside it calculates |
| Algorithms, RA | Algorithm | **Predictive PEC** |
| | Predictive Weight | **60, then 80** |
| | Reactive Weight | **70** |
| | Minimum Move | 0.2 divided by your image scale: **0.08** pixel at 2.5 arcsec per pixel |
| | Period Length | **430.8.** Your reducer has a ratio of 101:1? 426.6 |
| | Auto-adjust period | **not ticked** |
| | Retain model | 40 |
| Algorithms, DEC | Algorithm | Resist Switch |
| | Aggressiveness, Minimum Move | 100, and the same minimum move as in RA |
| | Fast switch for large deflections | ticked |
| | Backlash compensation | off |
| | Dec guide mode | Auto |

- **Already used on the best night:** 0.5 s, 60, 70, a minimum move of 0.10 to 0.11 pixel, and all the DEC line.
- **Calculated, not yet tried on the sky:** 80, and 0.08 pixel. Replayed on the measured errors, the right period and 80 leave about a third less error in RA than guiding without prediction.
- **Why untick Auto-adjust period?** Left alone, PHD2 went to 523, 731, 1198 and even 1460 seconds on some nights. We know the right value: it comes from the gears.

**Faster still.** With an exposure of 0.5 s, the camera and the computer often need as much time again. In the log, column `Time`, look at the time between two lines: 1.1 s in our logs. Closer to 0.6 s, the error in RA falls by another fifth (calculated). A better USB cable or port, or binning 2, may help. `Use subframes` (Camera tab) is the fastest, but then PHD2 follows only one star: try both, keep the better night. Below 0.7 s, set Reactive Weight to 50.

## Calibrate once, and well

The slow wave also disturbs the calibration. By calculation, **about one in two comes out right.** So look at the result, and start again if needed.

1. Aim the axis at the pole first: 2 arcmin or better, with the [Polar Base](../polar-base/use.md) or by hand.
2. **Tools > Calibration Assistant:** it goes near the celestial equator and the meridian. Calibrate there.
3. **Tools > Review Calibration Data.** Look at the two rates:

| RA rate and Dec rate | What to do |
|---|---|
| 6.7 to 8.3 arcsec/s | good: the true value is **7.5** |
| anything else | wait two minutes, hold Shift and click the guide button to calibrate again |

4. Keep it. The same calibration serves for every target and every night, as long as you do not turn the guide camera.

Three attempts and still wrong? Take the angles of the best one, then **Tools > Modify Calibration > Enter Calibration Data:** declination 0, and for both rates 7.52 divided by your image scale (3.02 pixels per second at 2.49 arcsec per pixel). This is the exact speed of the motors.

## Every night

1. Polar alignment: **2 arcmin or better.** Guiding does not repair a bad one: the picture turns slowly round the guide star, and the stars of the corners stretch.
2. Go to the target and start guiding.
3. **Wait 15 minutes before the first long exposure.** PHD2 needs two waves to learn. A long move to another target makes it start again. A dither does not.
4. Read the RMS in arcsec, over 10 minutes at least:

| Exposures of 5 minutes, usual seeing (calculated) | Total RMS to aim for |
|---|---|
| Telescope of 550 mm | 0.7 arcsec |
| Telescope of 2000 mm | 0.6 arcsec |

## Something is wrong

| You see | Probable reason | What to do |
|---|---|---|
| RA still makes a wave of about 7 minutes, or twice as fast | PHD2 has not learned yet, or its period is wrong | wait 15 minutes, check 430.8 and the box Auto-adjust |
| RA jumps from one side to the other at each correction | it corrects too much | look at the calibration, then Reactive Weight 60, then 50 |
| DEC corrects always toward the same side | the axis is not at the pole | polar alignment again |
| Good figures, round stars in the middle, long ones in the corners | the same, or the optics | polar alignment again |
| Good figures, but long stars everywhere | the guide telescope bends beside the main one | fix it better, or use an off-axis guider |
| Everything gets worse at the same time | cloud, wind, a cable that pulls | look outside before you change a setting |

**Change one setting at a time,** and compare on 30 minutes.

## Send us your log

We only know one RA reducer well. Yours would help every builder.

1. No wind, target near the celestial equator. Untick **Enable mount guide output,** then start guiding: PHD2 looks, but corrects nothing.
2. Leave it for **45 minutes:** three turns of the reducer.
3. **Tick the box again.** Send the file `PHD2_GuideLog_...txt` on [Discord](https://discord.gg/SYYkTSaXZt), with the weight of your telescope.
