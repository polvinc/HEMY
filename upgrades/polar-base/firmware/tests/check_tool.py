#!/usr/bin/env python3
"""tools/hemy_base.py against the simulated base (build/base-sim), by network and by serial port.

  python3 check_tool.py [large|light]
"""
import os, re, socket, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
light = "light" in sys.argv[1:]


def free():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p


tcp, control = free(), free()
sim = subprocess.Popen([os.path.join(here, "build/light/base-sim" if light else "build/base-sim"), str(tcp), str(control)], stdout=subprocess.PIPE, text=True)
bad = 0
try:
    for line in sim.stdout:
        m = re.match(r"base-sim ready, serial port (\S+)", line)
        if m: break
    links = {"network": ["--host", "127.0.0.1", "--tcp-port", str(tcp)], "serial": ["--port", m.group(1)]}

    def check(link, words, code, expected):
        global bad
        r = subprocess.run([sys.executable, "-I", os.path.join(here, "../tools/hemy_base.py")] + links[link] + words, capture_output=True, text=True, timeout=30)
        text = r.stdout + r.stderr
        ok = r.returncode == code and re.search(expected, text) is not None
        if not ok: bad += 1; print("FAIL", link, words, r.returncode, text.strip()[:200])

    check("network", ["status"], 0, r"pos: unknown")
    check("network", ["wifi"], 1, r"USB port only")     # stopped by the tool, and by the base itself
    check("network", ["raw", "$BASE?wifi"], 1, r"^error")
    check("network", ["raw", "$BASE=wifi,off"], 1, r"^error")
    check("serial", ["wifi"], 0, r"^WIFI")
    if light:
        check("network", ["status"], 0, r"(?s)base: light.*rod: unknown.*blocked: rod not known")
        check("serial", ["middle", "48.5"], 1, r"rod not known")
        check("serial", ["rod", "105"], 1, r"86, 104 or 122")
        check("network", ["rod", "104"], 0, r"^ok")
        check("network", ["gap", "24.0"], 1, r"azimuth not known")
        check("network", ["gap", "50", "middle"], 1, r"19\.5 to 41\.1 mm")
        check("network", ["gap", "24.0", "middle"], 0, r"^ok")
        check("network", ["status"], 0, r"(?s)pos: known.*alt: (47\.99|48\.0).*rod: 104.*gap: 24\.0.*limits: -5\.50,5\.50,35\.59,50\.32.*max: 800,1350")
        check("serial", ["load", "heavy"], 1, r"no load setting")
        check("serial", ["current", "900", "1200"], 1, r"azimuth 400 to 800 mA")
    else:
        for words in (["rod", "104"], ["gap", "24.0", "middle"]): check("serial", words, 1, r"^error: unknown command of the base")
        check("serial", ["load", "light"], 0, r"^ok")
    check("serial", ["middle", "48.5"], 0, r"^ok")
    check("network", ["status"], 0, r"(?s)pos: known.*alt: 48\.5")
    check("serial", ["turn", "x", "-0.25"], 1, r"^error")  # bench mode is off
    check("serial", ["service", "on"], 0, r"^ok")
    check("serial", ["turn", "x", "-0.25"], 0, r"^ok")
    check("network", ["stop"], 0, r"^ok")
    check("serial", ["turn", "z", "1"], 1, r"^error")
    check("serial", ["middle", "95"], 1, r"^error")
    check("network", ["nonsense"], 1, r"unknown command")
    print("tool: %d failed checks" % bad)
finally:
    sim.kill()
sys.exit(1 if bad else 0)
