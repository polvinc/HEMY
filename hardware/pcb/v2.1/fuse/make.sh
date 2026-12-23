#!/bin/sh
# Rebuilds everything from build.py: board, DRC report, pictures, Gerbers, STEP, parts list, netlist, current check, cradle check.
# PROTOTYPE: nothing has been made or tested. Needs KiCad 10 on a Mac; the current check needs numpy, scipy and Pillow.
cd "$(dirname "$0")" || exit 1
K=/Applications/KiCad/KiCad.app/Contents; KPY="$K/Frameworks/Python.framework/Versions/Current/bin/python3"; CLI="$K/MacOS/kicad-cli"
WORK=$(mktemp -d); export WORK KICAD_CONFIG_HOME="$WORK/config" LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8; mkdir -p "$KICAD_CONFIG_HOME"   # the user's own KiCad settings are not touched
set -e
"$KPY" build.py 2>/dev/null
# The Gerbers are made from the copper stored in the file, so that copper is what drc.txt checks; then once more after a refill.
"$CLI" pcb drc --severity-all --exit-code-violations --units mm -o drc.txt fuse.kicad_pcb
"$CLI" pcb drc --refill-zones --severity-all --exit-code-violations --units mm -o "$WORK/drc-refill.txt" fuse.kicad_pcb
"$KPY" readback.py 2>/dev/null
"$KPY" check_cradle.py > cradle.txt 2>/dev/null; cat cradle.txt
python3 check_current.py > current.txt; cat current.txt
mkdir "$WORK/g"
"$CLI" pcb export gerbers -l F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,F.Paste,Edge.Cuts --subtract-soldermask -o "$WORK/g/" fuse.kicad_pcb >/dev/null
"$CLI" pcb export drill --excellon-separate-th --excellon-units mm -o "$WORK/g/" fuse.kicad_pcb >/dev/null
rm -f fuse-gerbers.zip; (cd "$WORK/g" && zip -q -X "$OLDPWD/fuse-gerbers.zip" *)
"$CLI" pcb export step --force --subst-models --drill-origin -o fuse.step fuse.kicad_pcb >/dev/null
"$CLI" pcb render --side top    --quality high --background opaque -w 1800 --height 1700 -o render-top.png fuse.kicad_pcb >/dev/null
"$CLI" pcb render --side bottom --quality high --background opaque -w 1800 --height 1700 -o render-bottom.png fuse.kicad_pcb >/dev/null
"$CLI" pcb render --side top --rotate "-55,0,25" --quality high --background opaque -w 1800 --height 1300 -o render-3d.png fuse.kicad_pcb >/dev/null
"$CLI" pcb render --side front --background opaque -w 1800 --height 500 --zoom 1.0 -o "$WORK/side.png" fuse.kicad_pcb >/dev/null
rm -rf fuse.kicad_prl "~fuse.kicad_pro.lck" __pycache__;   # the lock file would hold the name of the computer and of its user
echo "work folder: $WORK"
