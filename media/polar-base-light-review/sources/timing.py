#!/usr/bin/env python3
"""python timing.py SAY.json TAKES/voice.json first-reading.json OUT/voice.json

The drawings were set, word by word, on a first reading of the film. first-reading.json keeps its length (o) and the start of each word.
For the reading of today this writes, for each sentence: d its length, o the first length, w pairs [time today, first time] of the words that
both readings share. The page then shows each drawing at the right word, whatever the speed of the voice."""
import difflib
import json
import re
import sys
import unicodedata

from mux import TEMPO

say, new, first, out = *(json.load(open(a)) for a in sys.argv[1:4]), sys.argv[4]


def plain(t):
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in unicodedata.normalize("NFD", t.lower().replace("œ", "oe")) if unicodedata.category(c) != "Mn"))


def split(L):
    """[(plain word, start)]: a word with a hyphen or an apostrophe counts as several"""
    R = []
    for i, (w, t) in enumerate(L):
        end, P = L[i + 1][1] if i + 1 < len(L) else t + .3, [p for p in re.split(r"[-'’ ]", w) if plain(p)]
        R += [(plain(p), t + (end - t) * j / len(P)) for j, p in enumerate(P)]
    return R


R, few = {}, []
for k in say:
    d = round(new[k]["d"] / TEMPO + .04, 3)
    if k not in first:
        R[k] = {"d": d}
        continue
    o, A, B, W = first[k]["o"], split(new[k]["words"]), split(first[k]["words"]), []
    for q in difflib.SequenceMatcher(None, [a for a, _ in A], [b for b, _ in B], autojunk=False).get_matching_blocks():
        for i in range(q.size if q.size > 1 or q.size and len(A[q.a][0]) > 4 else 0):
            x, y = A[q.a + i][1] / TEMPO, B[q.b + i][1]
            if .15 < x < d - .15 and .15 < y < o - .15 and (not W or x - W[-1][0] > .45 and y - W[-1][1] > .3):
                W.append([round(x, 3), round(y, 3)])
    R[k] = {"d": d, "o": o, "w": W}
    if len(W) < d / 4:
        few.append(k)
json.dump(R, open(out, "w"))
print(len(R), "sentences,", round(sum(q["d"] for q in R.values())), "s, first reading", round(sum(q.get("o", 0) for q in R.values())), "s; few common words:", *few)
