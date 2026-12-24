#!/bin/sh
# change dimensions in each file, one process per part
export PYTHONUTF8=1; S=/private/tmp/claude-501/s/176021941330/scratchpad
for n in "$@"; do (ONLY="$n" /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd $S/params.py > "$S/test_$n.log" 2>&1) & done; wait
for n in "$@"; do grep -vE 'FreeCAD|contrib' "$S/test_$n.log" | cut -c1-330; done
