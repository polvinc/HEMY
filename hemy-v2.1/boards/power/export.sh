#!/bin/bash
# Rebuild everything: schematic, board, checks, simulation, current and temperature, Gerbers + drill (zip), STEP, pictures, PDF of the schematic.
# The parts list (power-bom.csv) is written by hand; check.py compares it with the board.
# PROTOTYPE: this board has never been made or tested. Needs KiCad 10, ngspice, and Python with numpy, scipy and Pillow. About one minute.
set -euo pipefail
cd "$(dirname "$0")"
APP=/Applications/KiCad/KiCad.app/Contents
CLI=$APP/MacOS/kicad-cli
PY=$APP/Frameworks/Python.framework/Versions/Current/bin/python3
WORK=$(mktemp -d); trap 'rm -rf "$WORK"' EXIT; export WORK
export KICAD_CONFIG_HOME=$WORK/cfg; mkdir -p "$KICAD_CONFIG_HOME/10.0"      # leaves the user's KiCad settings alone, and the reports are in English
echo '{"system": {"language": "English"}}' > "$KICAD_CONFIG_HOME/10.0/kicad_common.json"
export KICAD10_FOOTPRINT_DIR=$APP/SharedSupport/footprints KICAD10_3DMODEL_DIR=$APP/SharedSupport/3dmodels KICAD10_SYMBOL_DIR=$APP/SharedSupport/symbols PYTHONDONTWRITEBYTECODE=1
N=power; B=$N.kicad_pcb
"$PY" schematic.py 2> /dev/null
"$CLI" sch export netlist -o $N.net $N.kicad_sch > /dev/null 2>&1
sed -i '' -e '/(source "\//d' -e '/^\t\t(date /d' $N.net                   # no path and no clock time of this computer
"$PY" build.py 2> /dev/null
"$CLI" sch erc --severity-all --exit-code-violations -o erc-report.txt $N.kicad_sch 2> /dev/null
# the copper areas are filled again by the design rule check, with the clearances of the board, and saved
"$CLI" pcb drc --severity-all --schematic-parity --refill-zones --save-board --exit-code-violations -o drc-report.txt $B 2> /dev/null
"$PY" check.py 2> /dev/null | tee check-report.txt
OLD=../../../upgrades/power/boards/fuse                                     # the present fuse board, copied and only read, for the comparison
cp $OLD/fuse.kicad_pcb $OLD/fuse.kicad_pro "$WORK/"
"$PY" geometry.py $B "$WORK/new.json" 2> /dev/null; "$PY" geometry.py "$WORK/fuse.kicad_pcb" "$WORK/old.json" 2> /dev/null
python3 check_current.py "$WORK/new.json" "$WORK/old.json" | tee current-report.txt
python3 sim/simulate.py -v | tee sim/results.txt | tail -1
G=$WORK/g; mkdir "$G"
"$CLI" pcb export gerbers --layers F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.SilkS,B.SilkS,Edge.Cuts --subtract-soldermask --use-drill-file-origin --no-x2 -o "$G/" $B > /dev/null 2>&1
"$CLI" pcb export drill --format excellon --drill-origin plot --excellon-separate-th --excellon-units mm -o "$G/" $B > /dev/null 2>&1
rm -f "$G"/*.gbrjob
cat > "$G/fabrication.txt" <<T
Power board of HEMY v2.1, rev A. PROTOTYPE: never made, never tested.
42 x 39 mm. 2 layers, 1.6 mm, FR-4, COPPER 2 oz (70 um) ON BOTH FACES.
Smallest track 0.25 mm, smallest gap 0.25 mm, smallest hole 0.40 mm, vias 0.80 mm, covered with solder mask. Some vias are in the large pads of Q1 and Q5: nothing to fill.
T
rm -f $N-gerbers.zip; (cd "$G" && zip -q -X "$OLDPWD/$N-gerbers.zip" *)
"$CLI" pcb export pos --format csv --units mm --side front --use-drill-file-origin -o "$WORK/places.csv" $B > /dev/null 2>&1
python3 jlc_files.py "$WORK/places.csv"
"$CLI" pcb export step --force --subst-models --drill-origin -o $N.step $B > /dev/null 2>&1
"$CLI" sch export pdf -o $N-schematic.pdf $N.kicad_sch > /dev/null 2>&1
"$CLI" pcb render --side top    -w 2000 --height 1500 --zoom 0.86 --background opaque --quality high -o "$WORK/top.png" $B > /dev/null 2>&1
"$CLI" pcb render --side bottom -w 2000 --height 1500 --zoom 0.86 --background opaque --quality high -o "$WORK/bottom.png" $B > /dev/null 2>&1
python3 pictures.py
rm -f $N.kicad_prl fp-info-cache
unzip -l $N-gerbers.zip | tail -n +4
