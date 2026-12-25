#!/bin/zsh
# Full render on three processes, then sound, texts and encoding. Result: ../HEMY-teaser.mp4
cd ${0:A:h}; export FS=12; rm -rf out/final; mkdir -p out look
(./dr.sh final v24 v22 v23 title > look/f1.txt) & (./dr.sh final finale v25 wiring calc > look/f2.txt) & (./dr.sh final v21 byhand explode v26 docs > look/f3.txt) & wait
python3 comp.py final ../HEMY-teaser.mp4
