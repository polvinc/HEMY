# Smart Web Server, version for HEMY

This program runs on the Wi-Fi module of HEMY, a LilyGO T-01 C3 (ESP32-C3). It gives the mount a web page and four network ports for astronomy programs. How to flash it and use it: [firmware guide](../README.md#wi-fi-module).

It comes from the [Smart Web Server](https://github.com/hjd1964/SmartWebServer) 2.08r of Howard Dutton, for OnStep.

## What HEMY changed (December 2026)

- **The web page is new,** made for this mount. It replaces all the old pages.
- **The program that serves it is new:** [`src/web`](src/web). It keeps a copy of the state of the mount and sends only what changes, through one permanent link (WebSocket). STOP goes before all other commands.
- **The tab "Base"** drives the motorized Polar Base of a HEMY v2.1, through the mount. The module finds out by itself if the mount has one: otherwise the tab stays hidden. STOP stops the mount and the base. While the computer uses the base, only STOP works. The motor currents, the direction of a motor and the bench mode are not there: they are set from the USB port of the base.
- **Removed,** because HEMY does not use them: pages for focusers, rotators, encoders and auxiliary outputs, Bluetooth gamepad, languages other than English and French. The motor settings are not on the page: they are in `Config.h` of OnStepX.
- **Kept:** the four command ports (9996 to 9999), the link with OnStepX, the pin maps.
- It compiles for the ESP32-C3 only. For another module or a cable network, use the original program.

## Change the page

The page is in the folder [`web`](web): plain HTML, CSS and JavaScript, no library. After each change:

```
python3 web/build.py
```

This puts the page into `src/web/assets`, as compressed files. Then compile as usual. Python 3 is enough. `web/make_sky.py` makes the list of stars and objects again: you need it only to change this list.

## Data

- Stars: Hipparcos and Tycho-2 (ESA), as packed by KStars.
- Objects: [OpenNGC](https://github.com/mattiaverga/OpenNGC) by Mattia Verga, licence CC BY-SA 4.0. The file `web/sky.bin` holds a selection of it, under the same licence.
- Planets: VSOP87 (Bretagnon and Francou). Moon: ELP-2000/82 (Chapront). Method of J. Meeus.
- Lines of the constellations: drawn for HEMY.

## Licence

Free software under the GPL version 3, like the original: see [LICENSE](LICENSE). Primary author: [Howard Dutton](http://www.stellarjourney.com).
