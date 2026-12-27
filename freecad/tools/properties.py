#!/usr/bin/env python3
"""Licence and comment in every FreeCAD file. FreeCAD writes "All rights reserved" in a new file, and HEMY is GPL v3.

  python3 freecad/tools/properties.py           writes them. Run it last, after the colours
  python3 freecad/tools/properties.py --check   only says which files are wrong

The files of the upgrades also get a comment: never built. Only these texts change, never the shapes or the colours. Python 3 only: FreeCAD must be closed."""
import glob, os, re, sys, zipfile
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KITS = ("power", "saddle", "quiet", "homing", "counterweight", "polar-base-light")
LICENCE = {"License": "GPL-3.0", "LicenseURL": "https://www.gnu.org/licenses/gpl-3.0.html"}
NEVER = "HEMY upgrade: designed and calculated, never built or tested"

def wanted(rel):
    upgrade = set(rel.split(os.sep)) & set(KITS) or "NOT BUILT" in rel or "with the kits" in rel
    return {**LICENCE, "Comment": NEVER} if upgrade else LICENCE

def main():
    check = "--check" in sys.argv; wrong = 0
    for path in sorted(glob.glob(os.path.join(HERE, "**", "*.FCStd"), recursive=True)):
        rel = os.path.relpath(path, HERE)
        with zipfile.ZipFile(path) as z: parts = [(i, z.read(i.filename)) for i in z.infolist()]
        old = next(b for i, b in parts if i.filename == "Document.xml").decode(); head, sep, rest = old.partition("<Objects ")      # the file only, not its objects
        for name, value in wanted(rel).items():
            head = re.sub(rf'(<Property name="{name}" type="App::PropertyString"[^>]*>\s*<String value=")[^"]*', lambda m: m[1] + value, head)
        new = head + sep + rest
        if new == old: continue
        wrong += 1; print(rel)
        if check: continue
        with zipfile.ZipFile(path + ".tmp", "w", zipfile.ZIP_DEFLATED) as z:
            for i, b in parts: z.writestr(i, new.encode() if i.filename == "Document.xml" else b, compress_type=zipfile.ZIP_DEFLATED, compresslevel=6)
        os.replace(path + ".tmp", path)
    print(f"{wrong} files " + ("to correct" if check else "corrected"))
    return 1 if check and wrong else 0
if __name__ == "__main__": sys.exit(main())
