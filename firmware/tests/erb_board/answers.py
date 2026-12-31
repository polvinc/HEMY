#!/usr/bin/env python3
"""answers.txt: what the simulated mount says to the questions of KStars and of the web page. test_erb.js then asks the real file
the same questions: an answer that is empty or of another shape shows a fault that only the real processor has.
Run ../run_tests.py first, then: python3 answers.py"""
import os, socket, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); os.chdir(os.path.dirname(HERE))
from run_tests import Mount
QUESTIONS = """GA GC GD GG GL GM GN GO GP GR GS GT GU GVD GVN GVP GVT GZ Gc Gd Gg GgH Gh Go Gr Gt GtH Gm GAL GRH GDH GVC GE
GX02 GX03 GX42 GX43 GX80 GX81 GX89 GX90 GX92 GX93 GX94 GX95 GX96 GX97 GX98 GX9A GX9B GX9C GX9E GX9F GXE4 GXE5 GXE7 GXE8 GXE9 GXEA GXEC GXED GXEe GXEw
GXF3 GXF4 GXFA GXU1 GXU2 GXA0 GXA1 GXY0 D hD""".split()
if __name__ == "__main__":
    m = Mount("build/new/erb", "--home-sensors")
    try:
        m.client(); m.num(":Te#"); time.sleep(0.1); m.usb.settimeout(0.1)
        def ask(c):                                   # some answers have no "#" at the end
            m.usb.sendall(c.encode()); r = b""
            try:
                while not r.endswith(b"#"): r += m.usb.recv(100)
            except socket.timeout: pass
            return r.decode("latin1")
        with open(os.path.join(HERE, "answers.txt"), "w") as f:
            for q in QUESTIONS: f.write(":%s#\t%s\n" % (q, ask(":%s#" % q)))
    finally: m.close()
