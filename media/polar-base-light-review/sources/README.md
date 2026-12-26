# Sources of the review film

The film explains the [Polar Base Light](../../../upgrades/polar-base-light/README.md) to a mechanic, in French. Every picture is computed: the 3D model comes from `upgrades/polar-base-light/cad`, and it moves with the same equations. The page `app/index.html` is a pure function of time: `window.seek(seconds)` draws one frame, `window.scene(id, seconds)` one moment of one scene.

| File | What it does |
|---|---|
| `export_model.py` | The parts of the base, each in the frame of the body that carries it |
| `export_mount.mjs` | Mount v2.0 and telescope, from the 3D model of the slides |
| `export_fe.py` | Deformed shapes and stresses, from the results of `cad step solve` |
| `data.mjs` | Puts all this in `data.js` |
| `app/kin.js` | Kinematics, the same as `cad/params.py` |
| `app/world.js` | 3D pictures: poses, sections with hatching, exploded view, deformed shapes |
| `app/ui.js` | Texts, arrows, labels, tables, curves |
| `app/lib.js` | Chapters, frame of the page, exploded view, usual cameras |
| `app/scenes/` | One file for each chapter: the drawings |
| `build.sh`, `shot.mjs` | Builds the page, takes still pictures of it |
| `app/script.js`, `app/speak.js` | The words, and how the voice reads numbers and units |
| `say.mjs`, `voice.py` | The sentences for the voice, and the voice: Kyutai TTS 1.6B with voice 5790 of CML-TTS, both CC-BY 4.0 |
| `render.mjs` | The pictures of the film |
| `timing.py`, `first-reading.json` | Ties the drawings to the words of the voice |
| `film.mjs`, `mux.py` | The times of the scenes; then sound, subtitles and chapters |
| `text.mjs` | Writes `script.fr.md` |

## Writing a scene

The words are in `app/script.js`: one entry for each scene, with its sentences `say` and a note `vis` on the picture. The drawings are in `app/scenes/ch0.js` to `ch9.js`, one function for each scene:

```js
export default { 'scene-id'(c, W, ui) { ... } }     // called for each frame: it must set everything again, it has no memory
```

Two models to read first: `altitude` in `ch3.js` (moving section with labels) and `courbe` in `ch5.js` (3D picture with a curve).

```bash
export MODULES=/path/to/node_modules                      # a folder with esbuild and three
./build.sh PAGE_DIR ch3                                  # a page with this chapter only. PAGE_DIR holds data.js
node shot.mjs PAGE_DIR OUT_DIR altitude                  # one picture at the end of each sentence
node shot.mjs PAGE_DIR OUT_DIR altitude:4.5 altitude:9   # at these seconds. SMALL=0.5: half the size
```

**Time.** `c.t` seconds since the start of the scene, `c.T` its length, `c.at(i)` and `c.end(i)` start and end of sentence i (from 0). `c.p(i, delay, dur)` goes from 0 to 1, smoothly, when sentence i starts: for a movement. `c.on(i, j)` is the opacity of something that stays from sentence i to the end of sentence j (leave j out: to the end of the scene). `c.u(i, j)` goes from 0 to 1, evenly, during sentences i to j. All these follow the words: a drawing set on the first reading of the voice stays on the same word when the voice changes. For a movement at its real speed, use `c.now` and `c.len`: seconds of the film itself.`c.ease(x)`, `c.lerp(a, b, k)` (numbers or arrays).

**3D.** World frame in mm: X east, Y toward the pole, Z up, origin on the tripod plane, on the azimuth axis. `W.draw({...})` draws one picture:

| Key | Meaning |
|---|---|
| `lat`, `az` | latitude (default 48) and azimuth (east = +), degrees. Rod, wheel, knob and rod end follow |
| `rod` | 86, 104 or 122: by default the one of this latitude |
| `ra`, `dec` | mount turned round RA and DEC, degrees |
| `mount`, `ota` | `true`, `'ghost'` or `'grey'`: mount, telescope |
| `tripod` | `true` or `{R, H, turn}`: radius of the feet, height, turn (0 = one leg to the south) |
| `kit` | `true`: with the motor kit |
| `base` | `false`: without the base. `floor: false`: without the shadow on the ground, or a height |
| `show(p)` | which parts. `p.name` is like `PL-B04 Tilt plate`, `p.id` like `PL-B04`, `p.body` one of `fix rodend az azs tilt yoke rod wheel pinion pulley` |
| `paint(p)` | colour, or `{c, o}` with an opacity. Default `BODY`: one colour for each rigid body. `REAL`: real colours. Both from `../world.js` |
| `off(p)` | offset `[x, y, z]` of a part. `explode(p, k)` from `../lib.js` gives the exploded view, `step(p)` the step of `build.md` in which a part comes in |
| `cut` | `{n, d, on}`: section by the plane n·x = d, the side n·x < d stays. `on(p)`: which parts are cut (by default all but screws and rods). Seen from +n |
| `fe` | `{key, scale, field, max, unit, hide}`: deformed shape. `field`: `'u'` movement in mm, `'s'` stress in MPa, `max` the top of the colours, `unit` factor on the load, `scale` exaggeration. Or `mix: {key: factor, ...}` in place of `key`, only for `'u'`. Use with `base: false, floor: false` |
| `cam` | `{at, az, el, h, lens, shift}`: point looked at; side of the camera (0 south, 90 east, -90 west); height angle; height of the picture in mm; opening in degrees (6: almost no perspective); `shift` moves the picture by pixels. Presets `CAM.hero`, `CAM.side`, `CAM.top` in `../lib.js` |

After `W.draw`: `W.center('PL-P01')` middle of a part; `W.T(n, u, x)` point on the tilt plate (n across the RA axis, 0 at the pivot, 80 at the bar; u along the RA axis); `W.S(v, w, x)` point in the yoke (w along the rod, 0 on the yoke axis); `W.F(r, h, x)` point from the middle of the mount flange (r toward the saddle at the meridian, h along the RA axis); `W.project(p)` pixels.

**Drawing on top.** 1920 × 1080. Keep y from 150 to 1050: the title is above, the progress line below. `ui.text`, `ui.card`, `ui.table`, `ui.chip`, `ui.arrow`, `ui.arrow3` (between two points of the 3D picture), `ui.arc3`, `ui.tag` (label with a line to a 3D point), `ui.dot3`, `ui.axes`, `ui.ground`, `ui.group`. See `app/ui.js` for their options. In a text: `**bold**`, `{red:words}`, `_{index}`, `^{exponent}`. Text of 24 pixels at least. Numbers with `fr(value, decimals)`: a comma, and a real minus sign.

**Style.** White cards, dark text, one colour for each rigid body (`C.fix`, `C.az`, `C.tilt`, `C.yoke`, `C.rod`, `C.wheel`), red only for a force, a danger or a stop. A thing appears when the sentence names it, and stays. The picture must be clear without sound: short labels and figures, never the whole sentence again. Labels never cover each other, nor the part that they name. Margins of 60 pixels at least. Left: cards. Right: the 3D picture, moved with `shift`. A figure that is assumed says so (`ui.chip(x, y, 'Hypothèse')`). An exaggerated movement says by how much.

## Making the film again

`WORK` is any empty folder outside the repository, `PY` a Python 3.12 with build123d, numpy and meshio, `CAD` the folder `upgrades/polar-base-light/cad`. Node 22, Google Chrome and ffmpeg.

```bash
$PY export_model.py $WORK/model.json
node export_mount.mjs MODEL3D.js $WORK/mount.json                                   # mount and telescope, from the 3D model of the slides of the author
$PY export_fe.py $WORK/fe.json alt48=FOLDER side48=FOLDER ...                       # results of $CAD/fe_study.py
node data.mjs $WORK/page/data.js $WORK/model.json $WORK/mount.json $WORK/fe.json    # without the voice: lengths are estimated
./build.sh $WORK/page
node say.mjs $WORK/say.json                                                         # the voice needs a computer with an Nvidia card
MODELS=FOLDER python3 voice.py $WORK/say.json VOICE.safetensors $WORK/take              # there; then copy the folder take back
python3 timing.py $WORK/say.json $WORK/take/voice.json first-reading.json $WORK/voice.json
node data.mjs $WORK/page/data.js $WORK/model.json $WORK/mount.json $WORK/fe.json $WORK/voice.json
node render.mjs $WORK/page $WORK/picture.mp4 4                                      # 1280 x 720, 4 browsers: about 9 minutes. HEIGHT=1080 for a larger picture
node film.mjs $WORK/page $WORK/film.json
python3 mux.py film $WORK/say.json $WORK/take $WORK/film.json $WORK/picture.mp4 ../HEMY-Polar-Base-Light-review-fr.mp4
node text.mjs $WORK/film.json ../script.fr.md
```

After a change of one sentence: `say.mjs`, `voice.py` (it reads only what is new), then from `timing.py` on.
