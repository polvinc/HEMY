#!/bin/bash
# bought parts and cables of the FreeCAD libraries -> STEP files + colours, one FreeCAD per library:  bought.sh <folder> [v20|kits|light|all, with commas]
export HERE="$(cd "$(dirname "$0")" && pwd)" OUT="$1" SETS="${2:-v20}"; mkdir -p "$OUT"
for l in Electronics Mechanics Screws Spring Cables ${3:-}; do LIB=$l "$HERE/../../freecad/tools/fc.sh" "$HERE/fc_bought.py" & done; wait
