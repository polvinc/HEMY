#!/bin/sh
# Rebuilds everything from build.py: board, DRC report, pictures, Gerbers, STEP, parts list, netlist, current check.
# PROTOTYPE: nothing has been made or tested. Needs KiCad 10 on a Mac; the current check needs numpy, scipy and Pillow.
cd "$(dirname "$0")" || exit 1
K=/Applications/KiCad/KiCad.app/Contents; KPY="$K/Frameworks/Python.framework/Versions/Current/bin/python3"; CLI="$K/MacOS/kicad-cli"
WORK=$(mktemp -d); export WORK KICAD_CONFIG_HOME="$WORK/config" LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8; mkdir -p "$KICAD_CONFIG_HOME"   # the user's own KiCad settings are not touched
set -e
"$KPY" build.py 2>/dev/null
# The Gerbers are made from the copper stored in the file, so that copper is what drc.txt checks; then once more after a refill.
# Tried with faults put in on purpose: on stored copper the DRC of KiCad 10 finds copper areas that overlap, copper too close to the edge and
# text on pads, but NOT two copper areas that are merely too close. readback.py measures that distance and stops if it is below 1.5 mm.
"$CLI" pcb drc --severity-all --exit-code-violations --units mm -o drc.txt inlet.kicad_pcb
"$CLI" pcb drc --refill-zones --severity-all --exit-code-violations --units mm -o "$WORK/drc-refill.txt" inlet.kicad_pcb
"$KPY" readback.py
python3 check_current.py > current.txt || { cat current.txt; exit 1; }; cat current.txt
mkdir "$WORK/g"
"$CLI" pcb export gerbers -l F.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,Edge.Cuts --subtract-soldermask -o "$WORK/g/" inlet.kicad_pcb >/dev/null
"$CLI" pcb export drill --excellon-separate-th --excellon-units mm -o "$WORK/g/" inlet.kicad_pcb >/dev/null
rm -f inlet-gerbers.zip; (cd "$WORK/g" && zip -q -X "$OLDPWD/inlet-gerbers.zip" *)
"$CLI" pcb export step --force --subst-models --drill-origin -o inlet.step inlet.kicad_pcb >/dev/null
"$CLI" pcb render --side top    --quality high --background opaque -w 1800 --height 1560 -o render-top.png inlet.kicad_pcb >/dev/null
"$CLI" pcb render --side bottom --quality high --background opaque -w 1800 --height 1560 -o render-bottom.png inlet.kicad_pcb >/dev/null
"$CLI" pcb render --side top --rotate "-55,0,25" --zoom 0.55 --pan "0,-2.2,0" --quality high --background opaque -w 1800 --height 1500 -o render-3d.png inlet.kicad_pcb >/dev/null
"$CLI" pcb render --side front --background opaque -w 1800 --height 1300 --zoom 0.8 -o "$WORK/side.png" inlet.kicad_pcb >/dev/null
rm -rf inlet.kicad_prl "~inlet.kicad_pro.lck" __pycache__   # the lock file would hold the name of the computer and of its user
echo "work folder: $WORK"
