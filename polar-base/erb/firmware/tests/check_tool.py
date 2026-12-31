#!/usr/bin/env python3
"""The program polar-base/firmware/tools/hemy_base.py, which was written for the E4 board, on the USB port of the simulated base
(build/base-sim). Not through the mount: there the two lines of the answer to "?" can come one after the other, and this program
then takes the second one, "ok", for the answer to its next question."""
import os, re, socket, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))


def free():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p


tcp, control = free(), free()
sim = subprocess.Popen([os.path.join(here, "build/base-sim"), str(tcp), str(control)], stdout=subprocess.PIPE, text=True)
bad = 0
try:
    for line in sim.stdout:
        m = re.match(r"base-sim ready, serial port (\S+)", line)
        if m: break
    links = {"serial": ["--port", m.group(1)]}

    def check(link, words, code, expected):
        global bad
        r = subprocess.run([sys.executable, "-I", os.path.join(here, "../../../firmware/tools/hemy_base.py")] + links[link] + words, capture_output=True, text=True, timeout=30)
        text = r.stdout + r.stderr
        ok = r.returncode == code and re.search(expected, text) is not None
        if not ok: bad += 1; print("FAIL", link, words, r.returncode, text.strip()[:200])

    check("serial", ["status"], 0, r"pos: unknown")
    check("serial", ["wifi"], 1, r"no Wi-Fi")
    check("serial", ["raw", "$BASE=wifi,off"], 1, r"no Wi-Fi")
    check("serial", ["status"], 0, r"(?s)base: light.*rod: unknown.*blocked: rod not known")
    check("serial", ["middle", "48.5"], 1, r"rod not known")
    check("serial", ["rod", "105"], 1, r"91, 104 or 111")
    check("serial", ["rod", "104"], 0, r"^ok")
    check("serial", ["gap", "17.7"], 1, r"azimuth not known")
    check("serial", ["gap", "50", "middle"], 1, r"11\.0 to 34\.0 mm")
    check("serial", ["gap", "17.7", "middle"], 0, r"^ok")
    check("serial", ["status"], 0, r"(?s)pos: known.*alt: 47\.9[78].*rod: 104.*gap: 17\.7.*limits: -6\.00,6\.00,36\.10,52\.60.*max: 1100,1350")
    check("serial", ["load", "heavy"], 1, r"no load setting")
    check("serial", ["current", "1200", "1200"], 1, r"azimuth 400 to 1100 mA")
    check("serial", ["middle", "48.5"], 0, r"^ok")
    check("serial", ["status"], 0, r"(?s)pos: known.*alt: 48\.5")
    check("serial", ["turn", "x", "-0.25"], 1, r"^error")  # bench mode is off
    check("serial", ["service", "on"], 0, r"^ok")
    check("serial", ["turn", "x", "-0.25"], 0, r"^ok")
    check("serial", ["stop"], 0, r"^ok")
    check("serial", ["turn", "z", "1"], 1, r"^error")
    check("serial", ["middle", "95"], 1, r"^error")
    check("serial", ["nonsense"], 1, r"unknown command")
    check("serial", ["raw", "$BASE?short"], 0, r"(?s)B.*pos: known.*block: service")
    print("tool: %d failed checks" % bad)
finally:
    sim.kill()
sys.exit(1 if bad else 0)
