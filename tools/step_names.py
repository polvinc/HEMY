#!/usr/bin/env python3
"""Names inside the STEP files of mount/step and upgrades/*/step: what a workshop or a CAD program shows.

  python3 tools/step_names.py           writes the right names. Run it after each export of a STEP file
  python3 tools/step_names.py --check   only says what is wrong

A file with one part: the name inside is the name of the file. A complete kit: the number of each part goes in front of its name.
The numbers and the names come from freecad/tools/codes.py. Only the names change, never the shapes. Python 3 only."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "freecad", "tools")); sys.dont_write_bytecode = True
import codes
KITS = {"power": "PW", "saddle": "SD", "homing": "HM", "counterweight": "CW", "polar-base": "PB", "polar-base-light": "PL"}
OTHER = {"Cable tube, fixed": "PW-02 Cable tube, fixed", "Fuse board cradle": "PW-07 Fuse board cradle",
         "INLET pair, MR30": "INPUT pair, MR30", "Flange wires, from the RA tube to INLET": "Flange wires, from the RA tube to INPUT",
         "HEMY_Polar_Base_by_hand": "HEMY Polar Base, by hand", "HEMY_Polar_Base_with_motor_kit": "HEMY Polar Base, with motor kit"}
HEADER = re.compile(r"(FILE_NAME\s*\(\s*')((?:[^']|'')*)(')")      # the name of the file is also in its header
STEP = re.compile(r"=\s*PRODUCT\s*\(\s*'((?:[^']|'')*)'")

def decode(s):
    s = re.sub(r"\\X2\\([0-9A-F]+)\\X0\\", lambda m: bytes.fromhex(m[1]).decode("utf-16-be"), s)
    return s.replace("''", "'")
def encode(s):
    return re.sub(r"[^\x20-\x7e]+", lambda m: "\\X2\\" + m[0].encode("utf-16-be").hex().upper() + "\\X0\\", s.replace("'", "''"))

def in_kit(name, prefix):
    """the name with its number, for a part of a complete kit"""
    if name in OTHER: return OTHER[name]
    for code, label in codes.PIECES.items():
        if code.startswith(prefix + "-") and label == name: return f"{code} {name}"
    m = re.fullmatch(r"([BPHK]\d\d[A-Z]?)[_ ](.*)", name) if prefix == "PB" else None      # names of polar-base/cad/model.py
    if not m: return name
    code, rest = "PB-" + m[1], m[2].replace("_", " ")
    return f"{code} {codes.PIECES[code]}" if code in codes.PIECES and m[1][0] in "BP" and code != "PB-P12" else f"{code} {rest[0].upper()}{rest[1:]}"

def wanted(path, names):
    base = os.path.basename(path)[:-5]; folder = os.path.relpath(path, ROOT).split(os.sep)
    prefix = KITS.get(folder[1], "") if folder[0] == "upgrades" else ""
    if "complete" in base: return {n: in_kit(n, prefix) for n in names}
    if len(names) == 1 or "COMPOUND" in names: return {names[0]: base}
    return {}

def main():
    check = "--check" in sys.argv; wrong = 0
    for top in ("mount/step", *(f"upgrades/{k}/step" for k in KITS)):
        for f in sorted(os.listdir(os.path.join(ROOT, top))):
            if not f.endswith(".step"): continue
            path = os.path.join(ROOT, top, f); text = open(path, "rb").read().decode("latin1")
            names = list(dict.fromkeys(decode(m[1].replace("\n", "").replace("\r", "")) for m in STEP.finditer(text)))
            change = {a: b for a, b in wanted(path, names).items() if a != b}
            head = HEADER.search(text); same = not head or decode(head[2]) == f
            if same and not change: continue
            wrong += 1
            print(f"{top}/{f}: " + ("" if same else f"header {decode(head[2])} -> {f}; ") + ", ".join(f"{a} -> {b}" for a, b in list(change.items())[:4]) + (f" ... {len(change)} names" if len(change) > 4 else ""))
            if check: continue
            pieces = text.split("'")      # the texts of a STEP file are between quotes: every second piece
            for i in range(1, len(pieces), 2):
                if 0 < len(pieces[i]) < 200:
                    new = change.get(decode(pieces[i].replace("\n", "").replace("\r", "")))
                    if new: pieces[i] = encode(new)
            text = "'".join(pieces)
            if not same: text = HEADER.sub(lambda m: m[1] + encode(f) + m[3], text, count=1)
            open(path, "wb").write(text.encode("latin1"))
    print(f"{wrong} files " + ("with a wrong name" if check else "corrected"))
    return 1 if check and wrong else 0
if __name__ == "__main__": sys.exit(main())
