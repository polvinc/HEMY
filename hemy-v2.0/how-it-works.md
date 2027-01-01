# How HEMY works

*[Home](../README.md) · **Step 1 of 6** · Next: [order the parts](order/README.md) · To print: [PDF](how-it-works.pdf) · [En français](how-it-works.fr.md)*

Mostly pictures. At the end you know what moves, what makes it move, and which axis has a brake.

## 1. The sky turns, the mount turns with it

<img src="pictures/how-it-works/v2-telescope.png" width="250" alt="3D view of HEMY v2.0 on its tilted foot, with a telescope on its side">

Seen from the Earth, the whole sky turns around one fixed point, the **celestial pole**. In the north, the North Star is very close to it. Every star makes one turn in a little less than 24 hours.

So the mount has one axis that points at the pole and turns at the speed of the sky. The star then stays almost still in the picture. For long exposures, a small camera corrects the last errors.

The [base under the mount](order/README.md#the-base-under-the-mount) gives the tilt: as many degrees as your latitude. It is not part of HEMY v2.0.

## 2. Three blocks, two axes

<img src="pictures/how-it-works/v2-blocks.png" width="250" alt="The same view in three colours: grey foot, orange body, purple saddle and telescope">

Each block carries the next one.

| Block | Colour | What it does |
|---|---|---|
| **Foot** | grey | Fixed to the base. It never turns |
| **Body** | orange | The box with the motors and the electronics. It turns on the foot |
| **Saddle** | purple | Holds the bar of the telescope. It turns on the body |

### The RA axis follows the star

<img src="pictures/how-it-works/v2-ra.png" width="640" alt="Three positions of the RA axis: the body, the saddle and the telescope turn together, the foot stays still">

- RA (right ascension) is the axis that points at the pole. In this picture, everything in orange turns.
- It turns by 15° per hour to follow a star, and by up to 1.33° per second (set in the firmware) to go to another one.
- Cables follow the movement, so RA must not go round and round. The firmware has limits, tried in a simulator only. There is no metal stop.

### The DEC axis chooses the target

<img src="pictures/how-it-works/v2-dec.png" width="640" alt="Three positions of the DEC axis: only the saddle and the telescope turn, the body stays still">

- DEC (declination) turns only the saddle and the telescope, in purple here.
- With both axes, the telescope can point at almost the whole sky.
- A star is highest when it crosses the **meridian**, the north-south line of the sky. One hour later, tracking stops. Ask for the target again: the telescope goes to the other side of the mount. This is the **meridian flip**, tried in a simulator only.

## 3. A small motor turns a big telescope

<img src="pictures/how-it-works/v2-drive.png" width="400" alt="One drive: red motor, black belt, yellow pulley, grey reducer, and the black brake behind">

A motor is fast but weak. A belt, then a reducer, make it slow and strong. Both axes work the same way.

| Part | What it does |
|---|---|
| **Motor** (red) | Moves by small steps, 400 for one turn. Its pulley has 20 teeth |
| **Belt** (black) | Has teeth, so it does not slip |
| **Main pulley** (yellow, the big one) | 70 teeth: it turns 3.5 times slower than the motor |
| **Reducer** (grey) | Divides by 100 |
| **Brake** (black, behind) | On RA only. It blocks the belt |

3.5 x 100 = **350 turns of the motor for one turn of the axis.** To follow a star, the motor makes one turn in about 4 minutes. On your reducers, 100 may be 101: you count it at [step 5 of the assembly guide](assembly.md#step-5-check-the-dec-reducer).

On RA, the output of the reducer is bolted to the foot, so the body turns around it. On DEC, the body stays still and the output turns the saddle.

## 4. Why harmonic reducers, and no counterweight

Inside the reducer, a thin steel ring bends and stays pressed against the teeth around it ([see it move](https://en.wikipedia.org/wiki/Strain_wave_gearing)). Many teeth work at once. So it is small and strong, with almost no play when it changes direction.

This is why the mount can hold a telescope on one side, with nothing on the other. It looks unbalanced, and it is:

- RA works against the weight of the telescope. **Respect the weight limit:** at 15 kg, the motor has almost no margin left, and the brake may not hold (calculated).
- A light tripod can tip over. Take a wide and heavy one.

## 5. One brake, on RA only

Without power, only friction holds the motors. On RA, a brake closes by itself when the power is off. It opens when the RA motor is switched on. It can also open for about 1.5 s when you switch the mount on (calculated).

> [!WARNING]
> <!-- same: dec -->
> **The DEC axis has no brake.** Balance the tube. Hold it from switch-on until the mount tracks, and when you switch off.

## 6. The electronics in one picture

```mermaid
flowchart LR
  power["12 V supply"] --> board
  you["Phone or computer<br>Wi-Fi or USB"] <--> board
  gps["GPS antenna<br>date, time, place"] --> board
  board["Main board<br>with its processor"] --> d1["RA driver"] --> m1["RA motor"]
  board --> d2["DEC driver"] --> m2["DEC motor"]
  board --> d3["Brake driver"] --> m3["RA brake"]
```

The program in the processor is OnStepX. It turns "go to this star" into steps of the motors. All the plugs and wires are in the [wiring guide](wiring.md).

## 7. Two things that surprise

- **Nothing moves until the date and the time are known.** They come from the GPS or from your app. This is a safety setting, not a fault.
- **No sensor finds the start position.** Before you start, you put the telescope above the mount, pointing at the pole, and you tell the mount that it is there: **Home (Reset)** in its web page, or the command `:hF#` over USB. The mount remembers its last position, but this memory is wrong if somebody turns an axis by hand.

## 8. All the parts

<img src="pictures/how-it-works/v2-exploded.png" width="800" alt="Exploded view of HEMY v2.0, with the number of each part">

The numbers are the same everywhere: order pages, guides, files. **A** = machined, **B** = printed, **C** = bought, **PCB** = board. The same picture with the names is on page 6 of the [PDF](how-it-works.pdf). C19, C21, PCB07 and PCB08 are options.

## 9. The figures

1 arcsec (second of arc) is 1/3600 of a degree.

| What | Value | Where it comes from |
|---|---|---|
| Weight it can carry | 15 kg at most at 48° of latitude | calculated, with the centre of gravity 15 cm at most from the saddle: [the table](order/README.md#how-much-it-can-carry) |
| Torque held with the power off | RA at least 59 N·m, DEC about 9 N·m | [measured](order/README.md#what-was-measured) by the author on one v2.0 |
| Guiding | 13 kg at less than 1 arcsec | reported by the author on HEMY **v1**. Nothing is published for v2.0 yet |
| Weight of the mount | 3.99 kg without its base | calculated, not weighed |
| Smallest step | 0.145 arcsec | calculated |
| Periodic error | about ±10 arcsec, main period 430.8 s | size: author, to be confirmed. Period: calculated |
| Alt-az use, without polar alignment | OnStepX has this mode | never tried on HEMY |

## 10. Ten words

| Word | Meaning |
|---|---|
| **RA** | The axis that points at the pole and follows the stars |
| **DEC** | The axis that turns the saddle |
| **Celestial pole**, **meridian** | The point of the sky that does not move, and the north-south line through it |
| **Latitude** | 0° at the equator, 90° at the poles |
| **Saddle** | Clamps the bar under your telescope |
| **Flange** | The round part of the foot |
| **Reducer** | Makes a rotation slower and stronger |
| **Goto** or **slew** | A fast move to another target |
| **Guiding** | Small corrections with a second camera |
| **Home** | Start position: telescope above, pointing at the pole |

**Next: [step 2, order the parts](order/README.md).**
