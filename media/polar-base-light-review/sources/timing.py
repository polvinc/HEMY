#!/usr/bin/env python3
"""python timing.py SAY.json TAKES/voice.json OUT/voice.json : the length of each sentence, for the page"""
import json
import sys

from mux import TEMPO

say, new, out = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), sys.argv[3]
R = {k: {"d": round(new[k]["d"] / TEMPO + .04, 3)} for k in say}
json.dump(R, open(out, "w"))
print(len(R), "sentences,", round(sum(q["d"] for q in R.values())), "s")
