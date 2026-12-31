#!/usr/bin/env python3
"""Puts the web page into the firmware: src/web/assets/Page.h and Sky.h.

    python3 web/build.py            after each change in this folder
    python3 web/build.py --check    says if the two files are up to date, changes nothing

The page is one HTML file: style.css and the files of js/ go inside it, in the order of SCRIPTS. They share one scope.
Only Python is needed, no other tool and no library."""
import argparse, gzip, hashlib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "../src/web/assets")
SCRIPTS = ["util", "words", "link", "mount", "astro", "catalog", "sky", "ui", "move", "objects", "align", "base", "settings", "main"]


def read(name, mode="r"):
    with open(os.path.join(HERE, name), mode, **({} if "b" in mode else {"encoding": "utf-8"})) as f:
        return f.read()


def short(text, comment):
    """without the comments that fill a line, and without the spaces in front of the lines"""
    lines = (line.strip() for line in text.splitlines())
    return "\n".join(line for line in lines if line and not (comment and line.startswith(comment)))


def page():
    sky = hashlib.sha256(read("sky.bin", "rb")).hexdigest()[:10]
    script = "\n".join(short(read("js/%s.js" % s), "//") for s in SCRIPTS)
    if "</script" in script.lower(): sys.exit("build.py: a script holds </script")
    script = '"use strict";(()=>{\n' + script.replace("__SKY__", sky) + "\n})();"
    style = short(re.sub(r"/\*.*?\*/", "", read("style.css"), flags=re.S), None)
    html = short(re.sub(r"<!--.*?-->", "", read("index.html"), flags=re.S), None)
    return html.replace("/*STYLE*/", style).replace("/*SCRIPT*/", script).encode()


def files():
    """what goes in each .h: name, content, compressed or not"""
    return {
        "Page.h": [("PAGE", page(), True), ("MANIFEST", read("manifest.webmanifest", "rb"), True), ("ICON", read("icon.png", "rb"), False)],
        "Sky.h": [("SKY", read("sky.bin", "rb"), True)],
    }


def header(parts):
    out = ["// Made by web/build.py, do not edit. The sources are in the folder web/", "#pragma once", "#include <stdint.h>"]
    for name, data, packed in parts:
        tag = hashlib.sha256(data).hexdigest()[:16]
        body = gzip.compress(data, 9, mtime=0) if packed else data
        out.append('#define %s_TAG "\\"%s\\""' % (name, tag))
        out.append("static const uint8_t %s_DATA[] = {" % name)
        out += [",".join(map(str, body[i:i + 48])) + "," for i in range(0, len(body), 48)]
        out.append("};")
        print("  %-9s %7d bytes, %6d in the module" % (name, len(data), len(body)))
    return "\n".join(out) + "\n"


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--check", action="store_true")
    check = a.parse_args().check
    for name, parts in files().items():
        path = os.path.join(OUT, name)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        # the tags tell if the content is the same: another version of Python may compress in another way
        if all('_TAG "\\"%s' % hashlib.sha256(d).hexdigest()[:16] in old for _, d, _ in parts):
            print(name, "is up to date"); continue
        if check: sys.exit("%s is not up to date: run python3 web/build.py" % name)
        os.makedirs(OUT, exist_ok=True)
        print(name)
        with open(path, "w", encoding="utf-8") as f: f.write(header(parts))


if __name__ == "__main__": main()
