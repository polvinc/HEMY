#!/bin/bash
# Rebuild everything: schematic, board, checks, Gerbers + drill (zip), positions, STEP, pictures, PDF of the schematic.
# The parts list (in1plug-bom.csv) is written by hand; check.py compares it with the board.
# check_current.py needs numpy, scipy and Pillow; the rest needs KiCad 10 on a Mac.
# PROTOTYPE: this board has never been made or tested.
set -euo pipefail
cd "$(dirname "$0")"
APP=/Applications/KiCad/KiCad.app/Contents
CLI=$APP/MacOS/kicad-cli
PY=$APP/Frameworks/Python.framework/Versions/Current/bin/python3
WORK=$(mktemp -d); export WORK; trap 'rm -rf "$WORK"' EXIT
export KICAD_CONFIG_HOME=$WORK/cfg; mkdir -p "$KICAD_CONFIG_HOME"      # leaves the user's KiCad settings alone
export KICAD10_FOOTPRINT_DIR=$APP/SharedSupport/footprints KICAD10_3DMODEL_DIR=$APP/SharedSupport/3dmodels KICAD10_SYMBOL_DIR=$APP/SharedSupport/symbols PYTHONDONTWRITEBYTECODE=1
N=in1plug; B=$N.kicad_pcb
"$PY" schematic.py
"$CLI" sch export netlist -o $N.net $N.kicad_sch > /dev/null 2>&1
sed -i '' -e '/(source "\//d' -e '/^\t\t(date /d' $N.net                   # no path and no clock time of this computer
"$PY" build.py
"$PY" check.py
python3 check_current.py | tee current.txt
"$CLI" sch erc --severity-all --exit-code-violations -o erc-report.txt $N.kicad_sch 2> /dev/null
"$CLI" pcb drc --severity-all --schematic-parity --exit-code-violations -o drc-report.txt $B 2> /dev/null
G=$WORK/g; mkdir "$G"
"$CLI" pcb export gerbers --layers F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.SilkS,B.SilkS,Edge.Cuts \
  --subtract-soldermask --use-drill-file-origin --no-x2 -o "$G/" $B > /dev/null 2>&1
"$CLI" pcb export drill --format excellon --drill-origin plot --excellon-separate-th --excellon-units mm -o "$G/" $B > /dev/null 2>&1
rm -f "$G"/*.gbrjob
cat > "$G/fabrication.txt" <<T
IN1 plug board, Power kit, rev A. PROTOTYPE: never made, never tested.
14.6 x 15.2 mm, not a rectangle. 2 layers, 1.6 mm, FR-4, 35 um copper (1 oz).
Smallest gap 0.30 mm, smallest hole 0.30 mm, vias 0.55 mm, tented on both sides.
T
rm -f $N-gerbers.zip; (cd "$G" && zip -q -X "$OLDPWD/$N-gerbers.zip" *)
"$CLI" pcb export pos --format csv --units mm --side back --smd-only --use-drill-file-origin -o "$WORK/pos.csv" $B > /dev/null 2>&1
"$PY" - "$WORK/pos.csv" <<'P'
import csv, sys
# Angles for JLCPCB, D1, C1 and C2 only. Back side: 180 - angle of KiCad, as in files exported by EasyEDA. OFF: parts that
# the library of JLCPCB draws turned (measured on the EasyEDA drawing of each exact LCSC part). The rule was changed more
# than once by JLCPCB: the preview of the order decides, see README.md.
# C22452: EasyEDA numbers the ANODE 1, KiCad the cathode 1. Compare the band, not the pad number: 90 is right for D1.
OFF = {}
w = csv.writer(open("in1plug-pos.csv", "w", newline="")); w.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
for x in csv.DictReader(open(sys.argv[1])):
    a = 180 - float(x["Rot"]) + OFF.get(x["Ref"], 0)
    w.writerow([x["Ref"], f'{float(x["PosX"]):.3f}mm', f'{float(x["PosY"]):.3f}mm', "Bottom", f"{a % 360:.0f}"])
P
"$CLI" pcb export step --force --subst-models --drill-origin -o $N.step $B > /dev/null 2>&1
"$CLI" sch export pdf -o $N-schematic.pdf $N.kicad_sch > /dev/null 2>&1
for s in top bottom; do "$CLI" pcb render --side $s -w 1400 --height 1400 --zoom 0.72 --background opaque -o "$WORK/$s.png" $B > /dev/null 2>&1; done
python3 pictures.py
rm -f $N.kicad_prl fp-info-cache
unzip -l $N-gerbers.zip | tail -n +4
