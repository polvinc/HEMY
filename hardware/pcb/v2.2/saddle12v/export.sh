#!/bin/bash
# Rebuilds every output from build.py. Headless. Stops at the first error.
set -e
cd "$(dirname "$0")"
KI=/Applications/KiCad/KiCad.app/Contents
PY=$KI/Frameworks/Python.framework/Versions/Current/bin/python3; CLI=$KI/MacOS/kicad-cli
export KICAD_CONFIG_HOME=$(mktemp -d)          # leaves the user's KiCad settings alone
B=saddle12v
$PY build.py
$CLI pcb drc --severity-all --all-track-errors --exit-code-violations --units mm -o $B-drc.rpt $B.kicad_pcb
rm -rf gerbers; mkdir -p gerbers render
$CLI pcb export gerbers -o gerbers/ -l F.Cu,B.Cu,F.Paste,B.Paste,F.SilkS,B.SilkS,F.Mask,B.Mask,Edge.Cuts --use-drill-file-origin --subtract-soldermask --no-protel-ext $B.kicad_pcb
$CLI pcb export drill -o gerbers/ --format excellon --drill-origin plot --excellon-separate-th --excellon-oval-format alternate --generate-map --map-format gerberx2 $B.kicad_pcb
$CLI pcb export pos -o $B-pos.csv --format csv --units mm --side both --use-drill-file-origin $B.kicad_pcb
$CLI pcb export step -f -o $B.step --drill-origin --subst-models $B.kicad_pcb
rm -f $B-gerbers.zip; (cd gerbers && zip -q ../$B-gerbers.zip *)
$CLI pcb render -o render/$B-top.png --side top -w 1800 -h 900 --zoom 1.85 --background opaque --quality high $B.kicad_pcb
$CLI pcb render -o render/$B-bottom.png --side bottom -w 1800 -h 900 --zoom 1.85 --background opaque --quality high $B.kicad_pcb
$CLI pcb render -o render/$B-front.png --side front -w 1800 -h 600 --zoom 2.0 --background opaque --quality high $B.kicad_pcb
$CLI pcb render -o render/$B-from-below.png --side bottom -w 1800 -h 1000 --zoom 1.0 --perspective --rotate "'-45,0,0'" --background opaque --quality high $B.kicad_pcb
$PY check_board.py
rm -f $B.kicad_prl fp-info-cache
