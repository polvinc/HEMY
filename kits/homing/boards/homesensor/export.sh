#!/bin/bash
# Rebuild everything: board, checks, Gerbers + drill (zip), positions for JLCPCB, STEP, pictures.
# The parts list (homesensor-bom.csv) is written by hand; check.py compares it with the board.
# PROTOTYPE: this board has never been made or tested.
set -euo pipefail
cd "$(dirname "$0")"
APP=/Applications/KiCad/KiCad.app/Contents
CLI=$APP/MacOS/kicad-cli
PY=$APP/Frameworks/Python.framework/Versions/Current/bin/python3
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
export KICAD_CONFIG_HOME=$TMP/cfg; mkdir -p "$KICAD_CONFIG_HOME"      # leaves the user's KiCad settings alone
export KICAD10_FOOTPRINT_DIR=$APP/SharedSupport/footprints KICAD10_3DMODEL_DIR=$APP/SharedSupport/3dmodels PYTHONDONTWRITEBYTECODE=1
B=homesensor.kicad_pcb
"$PY" build.py
rm -f homesensor-pos.csv
"$PY" check.py
"$CLI" pcb drc --severity-all --exit-code-violations -o drc-report.txt $B
G=$TMP/g; mkdir "$G"
"$CLI" pcb export gerbers --layers F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,F.SilkS,B.SilkS,Edge.Cuts \
  --subtract-soldermask --use-drill-file-origin --no-x2 -o "$G/" $B > /dev/null
"$CLI" pcb export drill --format excellon --drill-origin plot --excellon-separate-th --excellon-units mm -o "$G/" $B > /dev/null
rm -f "$G"/*.gbrjob
cat > "$G/fabrication.txt" <<T
Home sensor boards, Homing kit, rev B. PROTOTYPE: never made, never tested.
Panel of 2 identical boards of 24.0 x 8.6 mm, held by 2 bridges with break-off holes. Panel size 24.0 x 19.2 mm.
2 layers, 1.6 mm, 35 um copper, FR-4. All parts on the top side.
Smallest track and gap 0.20 mm, smallest hole 0.30 mm.
T
rm -f homesensor-gerbers.zip; (cd "$G" && zip -q -X "$OLDPWD/homesensor-gerbers.zip" *)
"$CLI" pcb export pos --format csv --units mm --side front --exclude-dnp --use-drill-file-origin -o "$TMP/pos.csv" $B > /dev/null
"$PY" - "$TMP/pos.csv" <<'P'
import csv, sys
r = list(csv.DictReader(open(sys.argv[1])))
w = csv.writer(open("homesensor-pos.csv", "w", newline="")); w.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
TURN = {"U2": 180, "U12": 180}      # the library of JLCPCB draws the SOT-23-5 turned by half a turn (read on 24 December 2026)
for x in r: w.writerow([x["Ref"], f'{float(x["PosX"]):.3f}mm', f'{float(x["PosY"]):.3f}mm', "Top", f'{(float(x["Rot"]) + TURN.get(x["Ref"], 0)) % 360:.0f}'])
P
"$CLI" pcb export step --force --subst-models --drill-origin -o homesensor.step $B > /dev/null
"$CLI" pcb render --side top    -w 1800 --height 1500 --zoom 1.0 --background opaque --quality high -o homesensor-top.png $B > /dev/null
"$CLI" pcb render --side bottom -w 1800 --height 1500 --zoom 1.0 --background opaque --quality high -o homesensor-bottom.png $B > /dev/null
rm -f homesensor.kicad_prl fp-info-cache
"$PY" check.py | grep -E "FAIL|positions file"
unzip -l homesensor-gerbers.zip | tail -n +4; cat homesensor-pos.csv
