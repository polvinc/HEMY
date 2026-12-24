#!/bin/zsh
# builds the cables, then every sub-assembly, then the complete mounts. FC = command that runs a script in headless FreeCAD
cd "${0:h}"; F=${FC:-./fc.sh}; L=${LOG:-/tmp}; r(){ SE=$1 $F $PWD/monter.py > $L/se_$1.txt; }
for f in "Cables v2.0" "Cables kits" Ressort; do FICHIER=$f $F $PWD/cables.py > $L/cables_${f// /_}.txt & done; wait
for g in "frein chassis fermeture dec elec platine" "ad ad23 pied pied21 ferm26 plat22" "fus21 usb butyle capt_ad capt_dec" "cables cables2k pied24" "b1 b2 b3 b3v b4 b5" "b6 b7 b4m bk1 bk2 bk3" "bk4 bk5 bk6"; do for k in ${=g}; do r $k & done; wait; done
for h in v20 kits base tout; do (HAUT=$h $F $PWD/monter.py > $L/haut_$h.txt) & done; wait
grep -h "OK\|PROB\|Error\|déplacés" $L/cables_*.txt $L/se_*.txt $L/haut_*.txt | cut -c1-200
