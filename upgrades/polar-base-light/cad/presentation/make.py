#!/usr/bin/env python3
"""Writes ../../presentation.pdf from presentation.html and the pictures of the pages: python3 make.py
Needs Google Chrome (or CHROME=path) and Pillow. The pictures go in as JPEG, else the file is ten times larger."""
import os
import pathlib
import re
import subprocess
import tempfile

from PIL import Image

here = pathlib.Path(__file__).resolve().parent
chrome = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)

    def small(q):
        f = (here / q.group(1)).resolve()
        im = Image.open(f).convert("RGB")
        im.thumbnail((2000, 2000))
        im.save(tmp / (f.stem + ".jpg"), quality=88, subsampling=0)
        return f'src="{f.stem}.jpg"'

    (tmp / "page.html").write_text(re.sub(r'src="([^"]+\.png)"', small, (here / "presentation.html").read_text()))
    out = here.parent.parent / "presentation.pdf"
    subprocess.run([chrome, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--user-data-dir={tmp}/chrome", f"--print-to-pdf={out}", f"file://{tmp}/page.html"], check=True, stderr=subprocess.DEVNULL, timeout=90)
    print(out, round(out.stat().st_size / 1e6, 1), "MB")
