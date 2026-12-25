#!/bin/bash
# Rebuild everything from build.py: board, checks, Gerbers + drill (zip), positions, STEP, pictures.
# The parts list (saddleusb-bom.csv) is written by hand; check.py compares it with the board.
# PROTOTYPE: this board has never been made or tested.
set -euo pipefail
cd "$(dirname "$0")"
APP=/Applications/KiCad/KiCad.app/Contents
CLI=$APP/MacOS/kicad-cli
PY=$APP/Frameworks/Python.framework/Versions/Current/bin/python3
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
export KICAD_CONFIG_HOME=$TMP/cfg LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8; mkdir -p "$KICAD_CONFIG_HOME"      # leaves the user's KiCad settings alone
export KICAD10_FOOTPRINT_DIR=$APP/SharedSupport/footprints KICAD10_3DMODEL_DIR=$APP/SharedSupport/3dmodels
B=saddleusb.kicad_pcb
"$PY" build.py
"$PY" check.py
"$CLI" pcb drc --severity-all --exit-code-violations -o drc-report.txt $B
G=$TMP/g; mkdir "$G"
"$CLI" pcb export gerbers --layers F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,F.SilkS,B.SilkS,Edge.Cuts \
  --subtract-soldermask --use-drill-file-origin --no-x2 -o "$G/" $B > /dev/null
"$CLI" pcb export drill --format excellon --drill-origin plot --excellon-separate-th --excellon-units mm -o "$G/" $B > /dev/null
rm -f "$G"/*.gbrjob
cat > "$G/fabrication.txt" <<T
Saddle USB-C board, Saddle kit, rev A. PROTOTYPE: never made, never tested.
2 layers, finished thickness 1.0 mm (not 1.6), 35 um copper, FR-4, 24.0 x 17.6 mm over all.
Smallest track and gap 0.20 mm, smallest hole 0.30 mm. Plated slots 0.6 x 1.4 and 0.6 x 1.7 mm.
The slots end 0.58 mm from the board edge: ask the board maker to confirm. Inner corners of the outline: radius 1.0 mm.
T
rm -f saddleusb-gerbers.zip; (cd "$G" && zip -q -X "$OLDPWD/saddleusb-gerbers.zip" *)
# Positions for assembly by the board maker, in mm. Same origin as the Gerbers and the drills: without --use-drill-file-origin they do not match.
"$CLI" pcb export pos --format csv --units mm --side both --use-drill-file-origin -o saddleusb-pos.csv $B > /dev/null
perl -pi -e 's/^Ref,Val,Package,PosX,PosY,Rot,Side/Designator,Comment,Package,Mid X,Mid Y,Rotation,Layer/' saddleusb-pos.csv      # the titles that JLCPCB asks for
# STEP in saddle axes: x and y as in the specification, z = 0 on the underside of the board.
# KiCad draws the board body as bare laminate, 0.91 mm; the parts sit at z = 0.995, as on a finished 1.0 mm board.
"$CLI" pcb export step --force --subst-models --user-origin 100x50mm -o saddleusb.step $B > /dev/null
"$CLI" pcb render --side top    -w 2400 --height 1600 --zoom 1.25 --background opaque --quality high -o saddleusb-top.png $B > /dev/null
rm -f saddleusb.kicad_prl
unzip -l saddleusb-gerbers.zip
