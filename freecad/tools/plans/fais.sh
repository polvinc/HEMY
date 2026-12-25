#!/bin/zsh
# makes drawings without showing a window: fais.sh v20:A01,A02   (several lots at once: fais.sh v20:A01 kits:2.1-02)
H=${0:a:h}; export HEMY_DATE=${HEMY_DATE:-2026-12-25} HEMY_PLANS=$H QT_QPA_PLATFORM=offscreen PYTHONDONTWRITEBYTECODE=1 QT_LOGGING_RULES='*=false'; J=$(mktemp -d); i=0
lot() { PLAN=$1 JOURNAL=$J/$2.txt T=${T:-110} $H/../gui.sh $H/fais.py > $J/$2.gui 2>&1 }
for l in "$@"; do i=$((i+1)); (sleep $((i*0.4)); lot $l $i; [ -s $J/$i.txt ] || { sleep 1; lot $l $i }   # FreeCAD sometimes stops while starting: once more
  [ -s $J/$i.txt ] && cat $J/$i.txt || { echo "RIEN $l"; tail -3 $J/$i.gui }) & done; wait
# joins only the sheets made by this call: another call may still be writing its own
grep -ho '/[^|]*~1\.pdf' $J/*.txt | sed 's#.*\.FCStd ##' | sort -u | while read -r p; do python3 $H/fusion.py "$p"; done; rm -r $J
