#!/bin/zsh
# runs a script in headless FreeCAD with a private copy of the settings; stops it after $T seconds (600)
export HEMY_OUTILS="${0:a:h}" PYTHONUTF8=1 LC_ALL=en_US.UTF-8; D=$(mktemp -d); cp ~/Library/Preferences/FreeCAD/v26-3/user.cfg $D/user.cfg 2>/dev/null
perl -e 'alarm shift; exec @ARGV' ${T:-600} /Applications/FreeCAD.app/Contents/Resources/bin/freecadcmd -u $D/user.cfg -s $D/system.cfg "$@" 2>&1 | grep -v "Time stamp changed\|still touched after\|Looking for thread\|^FreeCAD \|^(C) \|^$\|^FreeCAD is free\|^MbD\|^Time = \|No hasherRef\|hasher mismatch"
rm -r $D
