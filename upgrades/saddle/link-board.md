[Home](../../README.md) · [All upgrades](../README.md) · [Saddle kit](README.md) · [Buy](buy.md) · [Build](build.md) · [Use](use.md) · **Link board** · *[En français](link-board.fr.md)*

# Link board: both USB sockets stay usable

An option in place of the USB adapter PCB09. The USB cable of the saddle gets a plug, and the two sensors of the [Homing kit](../homing/README.md) too. [Buy it here](buy.md#option-link-board), and do its [bench tests](boards/linkboard/README.md#bench-tests) before you fit it. The lengths are first values.

<img src="pictures/link-board-mounted.png" width="720" alt="The link board plugged under the main board, seen from below, with its sockets J2 to J5, close to the large DEC pulley">

*1: terminal of the RA motor. 2: terminal of the DEC motor. 3: large DEC pulley.*

Before you order, measure the height of the DEC driver above the main board: 11 mm expected. Higher: write to us. No tall heat sink on the drivers.

## What changes in the build

- **`JP1` of the USB board: close it** with a drop of solder. With PCB09, it stays open: if not, the 5 V of two computers can meet.
- **USB cable, in place of step 11.** Cut it 97 mm from the tube, last 15 mm without jacket. Join the crimped wires: the back of the plug is 110 mm from the tube. Mark the jacket 34 mm from the back of the plug. In step 32, leave 32 to 36 mm between the upper tie and the back of the plug.

| Contact of J2 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| USB cable | +5 V, red | D−, white | D+, green | ground, black | shield |

- **Four wires on `H1` of the main board,** 60 to 70 mm long, for J5. Solder them, board on the table, even without the Homing kit.

| Contact of J5 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Usual colour | black | red | blue | yellow |
| Pin of `H1` | 1, square pad | 7 | 3 | 4 |

- **Multimeter:** each contact beeps with its own wire only. **Never 4 with 5,** never pin 1 with pin 7 of `H1`, never J2 with + of the XT60.
- **In steps 25 to 28,** wrap and check the plug of J2 in place of the adapter.
- **Before step 30,** top plate beside the mount: tighten the DEC motor wires, move the antenna cables aside, stick polyimide tape on the `F1` of the link board: in a fault, it gets very hot.
- **In step 30:** the `H1` wires into J5, the board into `U13` with its M3x6, the RA sensor into J3, the DEC sensor into J4. Bend the sensor wires up: the DEC pulley turns 2.6 mm below. Plug J2 once the top plate is closed.

## Two computers

The one on the main board always wins. When you unplug it, the saddle takes over by itself.

> [!WARNING]
> **Before you plug a computer into the main board, unplug the USB cable of the saddle.** Wait until this computer sees the mount, then plug the saddle back in. If both lose the mount, unplug both and start with the main board.

- Leave `HEMY_USB_FULL_SPEED` on `OFF`.
- A hub needs its own supply.
- When you finish, unplug the cable at the mount, not at the computer.

## Limits

- Laptop on its battery, plugged into the saddle: supply of the mount **14 V at most**.
- **The saddle loses USB and 12 V together: switch the supply off.** Its black wire may be broken.
- Back to PCB09: open `JP1`, remove the four wires of `H1`.
