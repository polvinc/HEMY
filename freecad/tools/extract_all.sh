#!/bin/sh
cd "$(dirname "$0")"; mkdir -p json
while read k e b; do echo "$k $e $b"; done <<L | grep -E "${ONLY:-.}" | xargs -P 4 -L 1 sh -c 'python3 extract.py $1 json/$0.json $2 2>&1 | tail -3'
bottom ef0d939f32d1ebc55661c41c JHD
brake 1227d642f819e1fedf5026d1 JHD
dovefix 64404508eaee86e568e10a36 JHD
antenna de99a1d96867c7cdb1ca4389 JHD
dove 6620a041d8e33bbd6bfc911a JHD
gps 7806d7b31694907e688a2832 JHD
latB 53a09e3fd84139b8901df5c8 JID
latA 53a09e3fd84139b8901df5c8 JHD
frameB aabc7e66333e92ae851d4da8 JHD
frameA bdd5e533d08ceabc19f18f98 JHD
motor 77e284f009a5b6ea3a2cdd6b JHD
output a7052db1df35db31f619aec6 JHD
coupling 63f8a984556b9f60d400ce11 JHD
top 878f365a23d70f60b53c7e9d JHD
L
python3 extract.py 6620a041d8e33bbd6bfc911a json/cover.json RXBD
