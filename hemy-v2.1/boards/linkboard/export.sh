#!/bin/bash
# Rebuild everything: schematic, board, checks, Gerbers + drill (zip), STEP (alone, and in the axes of the mount), pictures, PDF of the schematic.
# The parts list (linkboard-bom.csv) is written by hand; check.py compares it with the board.
# PROTOTYPE: this board has never been made or tested. Needs KiCad 10, FreeCAD (STEP in the mount) and Pillow (pictures).
set -euo pipefail
cd "$(dirname "$0")"
APP=/Applications/KiCad/KiCad.app/Contents
CLI=$APP/MacOS/kicad-cli
PY=$APP/Frameworks/Python.framework/Versions/Current/bin/python3
WORK=$(mktemp -d); trap 'rm -rf "$WORK"' EXIT; export WORK
export KICAD_CONFIG_HOME=$WORK/cfg; mkdir -p "$KICAD_CONFIG_HOME"      # leaves the user's KiCad settings alone
export KICAD10_FOOTPRINT_DIR=$APP/SharedSupport/footprints KICAD10_3DMODEL_DIR=$APP/SharedSupport/3dmodels KICAD10_SYMBOL_DIR=$APP/SharedSupport/symbols PYTHONDONTWRITEBYTECODE=1
N=linkboard; B=$N.kicad_pcb
"$PY" schematic.py 2> /dev/null
"$CLI" sch export netlist -o $N.net $N.kicad_sch > /dev/null 2>&1
sed -i '' -e '/(source "\//d' -e '/^\t\t(date /d' $N.net                   # no path and no clock time of this computer
"$PY" build.py 2> /dev/null
"$CLI" sch erc --severity-all --exit-code-violations -o erc-report.txt $N.kicad_sch 2> /dev/null
# the copper areas are filled again by the design rule check, with the clearances of the board, and saved
"$CLI" pcb drc --severity-all --schematic-parity --refill-zones --save-board --exit-code-violations -o drc-report.txt $B 2> /dev/null
"$PY" check.py 2> /dev/null
G=$WORK/g; mkdir "$G"
"$CLI" pcb export gerbers --layers F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.SilkS,B.SilkS,Edge.Cuts --subtract-soldermask --use-drill-file-origin --no-x2 -o "$G/" $B > /dev/null 2>&1
"$CLI" pcb export drill --format excellon --drill-origin plot --excellon-separate-th --excellon-units mm -o "$G/" $B > /dev/null 2>&1
rm -f "$G"/*.gbrjob
cat > "$G/fabrication.txt" <<T
Link board of HEMY v2.1, rev C. PROTOTYPE: never made, never tested.
81.6 x 60.4 mm, one piece with a cut-out. 2 layers, 1.6 mm, FR-4, 35 um copper (1 oz).
USB pair on F.Cu: 0.50 mm tracks, 0.20 mm gap, ground 0.20 mm beside: about 92 ohm differential by calculation. No impedance test needed.
Smallest track 0.20 mm, smallest gap 0.15 mm, smallest hole 0.30 mm, vias 0.60 mm, tented.
T
rm -f $N-gerbers.zip; (cd "$G" && zip -q -X "$OLDPWD/$N-gerbers.zip" *)
"$CLI" pcb export step --force --subst-models --drill-origin -o $N.step $B > /dev/null 2>&1
STEP_OUT=$PWD/$N-in-mount.step T=100 ../../../../freecad/tools/fc.sh "$PWD/in_mount.py"
"$CLI" sch export pdf -o $N-schematic.pdf $N.kicad_sch > /dev/null 2>&1
"$CLI" pcb render --side top    -w 1800 --height 1400 --zoom 0.95 --background opaque --quality high -o "$WORK/top.png" $B > /dev/null 2>&1
"$CLI" pcb render --side bottom -w 1800 --height 1400 --zoom 0.95 --background opaque --quality high -o "$WORK/bottom.png" $B > /dev/null 2>&1
python3 pictures.py
rm -f $N.kicad_prl fp-info-cache
unzip -l $N-gerbers.zip | tail -n +4
