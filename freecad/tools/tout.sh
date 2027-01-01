#!/bin/zsh
# builds the cables, then every sub-assembly, then the complete files, then HEMY v2.1 (its groups and its two complete files). FC = command that runs a script in headless FreeCAD
cd "${0:h}"; F=${FC:-./fc.sh}; L=${LOG:-/tmp}; Q=${QUOI:-cables se haut v21}; r(){ SE=$1 $F $PWD/monter.py > $L/se_$1.txt; }
if [[ $Q == *cables* ]]; then for f in "Cables v2.0" "Cables with the kits" Spring; do FICHIER=$f $F $PWD/cables.py > $L/cables_${f// /_}.txt & done; wait; fi
if [[ $Q == *se* ]]; then for g in "brake frame bottom ra_motor dec elec usb saddle" "ra foot foot_k vixen saddle_k pw_flange pw_fuses" "sd_saddle sd_cables qt hm_flag_ra hm_flag_dec hm_ra hm_dec hm_cables" "cables cables_k q1 q2 q3 q4 q5" "q5r q6 q7 q8 q8a q8b q8c" "qm0 qm1 qm2 qm3 qm4 qm5 qm6 qm7"; do for k in ${=g}; do r $k & done; wait; done; fi
if [[ $Q == *haut* ]]; then for h in v20 kits base; do (HAUT=$h $F $PWD/monter.py > $L/haut_$h.txt) & done; wait; fi
if [[ $Q == *v21* ]]; then v(){ ONLY=$1 T=${T:-300} $F $PWD/sealed_body_assembly.py > $L/v21_${1%%,*}.txt; }
  for g in paint,v_brake,v_ra,v_dec,v_flange,v_inlet v_foot,v_vixen,v_ring,v_top,v_power v_elec,v_door_p,v_door_m,v_clamps v_saddle,v_weight,v_cab_foot,v_cab_body,v_cab_saddle,v_cab_base; do v $g & done; wait; for g in v21 all; do v $g & done; wait; fi
cat $L/*.txt | grep "OK\|PROB\|Error\|moved" | cut -c1-200
