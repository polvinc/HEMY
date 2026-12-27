#!/bin/zsh
# builds the cables, then every sub-assembly, then the complete files. FC = command that runs a script in headless FreeCAD
cd "${0:h}"; F=${FC:-./fc.sh}; L=${LOG:-/tmp}; Q=${QUOI:-cables se haut}; r(){ SE=$1 $F $PWD/monter.py > $L/se_$1.txt; }
if [[ $Q == *cables* ]]; then for f in "Cables v2.0" "Cables with the kits" Spring; do FICHIER=$f $F $PWD/cables.py > $L/cables_${f// /_}.txt & done; wait; fi
if [[ $Q == *se* ]]; then for g in "brake frame bottom ra_motor dec elec usb saddle" "ra foot foot_k vixen bottom_k saddle_k pw_flange pw_fuses" "sd_saddle sd_cables qt hm_flag_ra hm_flag_dec hm_ra hm_dec hm_cables" "cables cables_k cw q1 q2 q3 q4 q5" "q5r q6 q7 q8 q8a q8b q8c" "qm1 qm2 qm3"; do for k in ${=g}; do r $k & done; wait; done; fi
if [[ $Q == *haut* ]]; then for h in v20 kits light all; do (HAUT=$h $F $PWD/monter.py > $L/haut_$h.txt) & done; wait; fi
cat $L/*.txt | grep "OK\|PROB\|Error\|moved" | cut -c1-200
