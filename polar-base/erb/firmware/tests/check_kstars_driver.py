#!/usr/bin/env python3
"""The real driver of KStars (indi_oapa) on the simulated base (build/base-sim).

  python3 tests/check_kstars_driver.py /Applications/kstars.app/Contents/MacOS   [usb | link]
usb: KStars on the USB port. link: KStars on the network port of the mount, which carries the characters to the base.

The folder must hold indiserver and indi_oapa. Everything runs on free local ports and in a home
folder of its own: your KStars settings are not touched. Real time: about one minute.
"""
import json, os, re, socket, subprocess, sys, tempfile, threading, time
import xml.etree.ElementTree as ET
here = os.path.dirname(os.path.abspath(__file__))
D = "OAPA"


def free():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p


class Indi:
    """The few lines of the INDI protocol that are needed here."""
    def __init__(self, port):
        self.s = socket.create_connection(("127.0.0.1", port), 5); self.p = {}; self.log = []; self.c = threading.Condition()
        threading.Thread(target=self.listen, daemon=True).start()
        self.s.sendall(b'<getProperties version="1.7"/>')

    def listen(self):
        x = ET.XMLPullParser(["start", "end"]); x.feed("<r>"); depth = 0
        while True:
            b = self.s.recv(65536)
            if not b: return
            x.feed(b)
            for ev, e in x.read_events():
                if e.tag == "r": continue
                depth += 1 if ev == "start" else -1
                if ev == "end" and depth == 0:
                    with self.c:
                        if e.get("message"): self.log.append(e.get("message"))
                        if e.tag[:3] in ("def", "set"):
                            p = self.p.setdefault(e.get("name"), {"type": e.tag[3:-6], "el": {}})
                            if e.get("state"): p["state"] = e.get("state")
                            for k in e: p["el"][k.get("name")] = (k.text or "").strip()
                        elif e.tag == "delProperty": self.p.pop(e.get("name"), None)
                        self.c.notify_all()

    def wait(self, f, t):
        with self.c: return self.c.wait_for(f, t)

    def set(self, prop, **kv):
        t = self.p[prop]["type"]
        with self.c: self.p[prop]["state"] = "sent"
        self.s.sendall(("<new%sVector device='%s' name='%s'>%s</new%sVector>" % (t, D, prop, "".join("<one%s name='%s'>%s</one%s>" % (t, k, v, t) for k, v in kv.items()), t)).encode())


def main():
    drivers, serial = sys.argv[1], "link" not in sys.argv[2:]
    other = "mount " if serial else "usb "        # the port that KStars does not use: a web page is there
    tcp, control, port = free(), free(), free()
    bad = 0
    home = tempfile.TemporaryDirectory(); os.mkdir(home.name + "/.indi")
    env = {"HOME": home.name, "PATH": "/usr/bin:/bin", "TMPDIR": home.name}
    sim = subprocess.Popen([here + "/build/base-sim", str(tcp), str(control)], stdout=subprocess.PIPE, text=True)
    server = None
    try:
        for line in sim.stdout:
            m = re.match(r"base-sim ready, serial port (\S+)", line)
            if m: break
        threading.Thread(target=lambda: [None for _ in sim.stdout], daemon=True).start()
        server = subprocess.Popen([drivers + "/indiserver", "-p", str(port), drivers + "/indi_oapa"], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        c = socket.create_connection(("127.0.0.1", control)); f = c.makefile("rw")

        def ctl(text): f.write(text + "\n"); f.flush(); return json.loads(f.readline())

        def check(name, ok, more=""):
            nonlocal bad
            if not ok: bad += 1
            print("%s  %s %s" % ("ok  " if ok else "FAIL", name, more), flush=True)

        for _ in range(100):
            try: i = Indi(port); break
            except OSError: time.sleep(0.1)
        i.wait(lambda: "CONNECTION_MODE" in i.p, 8)
        if serial:
            i.set("CONNECTION_MODE", CONNECTION_SERIAL="On"); i.wait(lambda: "DEVICE_PORT" in i.p, 5); i.set("DEVICE_PORT", PORT=m.group(1))
        else:
            i.set("CONNECTION_MODE", CONNECTION_TCP="On"); i.wait(lambda: "DEVICE_ADDRESS" in i.p, 5); i.set("DEVICE_ADDRESS", ADDRESS="127.0.0.1", PORT=str(tcp))
        time.sleep(0.3); i.set("CONNECTION", CONNECT="On")
        check("connects", i.wait(lambda: "PAC_MANUAL_ADJUSTMENT" in i.p and i.p.get("FIRMWARE_INFO", {}).get("el", {}).get("VERSION", "").startswith("3."), 20), str(i.p.get("FIRMWARE_INFO", {}).get("el")))
        i.set("OAPA_STEPS_PER_ARCMIN", STEPS_AZ="300", STEPS_ALT="300"); i.set("OAPA_SPEED", X_SPEED="2000", Y_SPEED="2000"); time.sleep(0.5)

        def move(az, alt, seconds=90):
            """Asked in arcminutes; gives back the state, the true move of the telescope and the new messages."""
            a, n, t = ctl("pos"), len(i.log), time.time()
            i.set("PAC_MANUAL_ADJUSTMENT", MANUAL_AZ_STEP=str(az / 60), MANUAL_ALT_STEP=str(alt / 60))
            i.wait(lambda: i.p["PAC_MANUAL_ADJUSTMENT"].get("state") not in ("sent", "Busy"), seconds)
            b = ctl("pos")
            return i.p["PAC_MANUAL_ADJUSTMENT"]["state"], (b["az"] - a["az"]) * 60, (b["alt"] - a["alt"]) * 60, " / ".join(i.log[n:]), time.time() - t

        r = move(3, 0)
        check("rod unknown: refused, with the reason", r[0] == "Alert" and "rod not known" in r[3] and r[1] == 0, r[3])
        ctl(other + "$BASE=rod,104"); time.sleep(0.5)
        r = move(3, 0)
        check("position unknown: refused, with the reason", r[0] == "Alert" and "position unknown" in r[3] and r[1] == 0, r[3])
        ctl(other + "$BASE=middle,48"); time.sleep(0.5)
        r = move(2, 2)
        check("first move", r[0] == "Ok", "%.2f %.2f arcmin in %.0f s" % (r[1], r[2], r[4]))
        for az, alt in ((5, -3), (-0.5, 0.3), (0.2, 0), (-4, -4)):
            r = move(az, alt)
            check("move %+.1f %+.1f" % (az, alt), r[0] == "Ok" and abs(r[1] - az) < 0.03 and abs(r[2] - alt) < 0.03, "done %+.3f %+.3f in %.0f s" % (r[1], r[2], r[4]))
        r = move(9 * 60, 0)
        check("soft limit: refused, with the reason", r[0] == "Alert" and "limit" in r[3] and abs(r[1]) < 0.01, r[3])
        i.set("PAC_MANUAL_ADJUSTMENT", MANUAL_AZ_STEP="1", MANUAL_ALT_STEP="1"); time.sleep(3); n = len(i.log)
        i.set("PAC_ABORT_MOTION", ABORT="On"); time.sleep(2.5); a = ctl("pos"); time.sleep(1); b = ctl("pos")
        check("abort", a["motorAz"] == b["motorAz"] and a["motorAlt"] == b["motorAlt"] and a["az"] < 0.9, "at %.2f degrees" % a["az"])
        i.wait(lambda: i.p["PAC_MANUAL_ADJUSTMENT"].get("state") not in ("sent", "Busy"), 10)
        r = move(1, 1); check("goes on after the abort", r[0] == "Ok")
        i.set("PAC_MANUAL_ADJUSTMENT", MANUAL_AZ_STEP="1", MANUAL_ALT_STEP="0"); time.sleep(2); n = len(i.log); ctl("power off")
        ok = i.wait(lambda: i.p["PAC_MANUAL_ADJUSTMENT"].get("state") == "Alert", 20)
        check("12 V cut during a move: KStars is told", ok, " / ".join(i.log[n:]))
        ctl("power on"); time.sleep(8)
        r = move(1, 0); check("then the position is unknown", r[0] == "Alert" and "position unknown" in r[3])
        ctl(other + "$BASE=middle,48"); time.sleep(0.5); r = move(1, 0); check("and MIDDLE puts it right", r[0] == "Ok")
        i.set("PAC_MANUAL_ADJUSTMENT", MANUAL_AZ_STEP="1", MANUAL_ALT_STEP="1"); time.sleep(3); ctl(other + "!"); time.sleep(1.5); a = ctl("pos"); time.sleep(3); b = ctl("pos")
        check("STOP from the other port", a["motorAz"] == b["motorAz"] and a["motorAlt"] == b["motorAlt"] and not i.wait(lambda: i.p["PAC_MANUAL_ADJUSTMENT"].get("state") == "Ok", 0.1), i.p["PAC_MANUAL_ADJUSTMENT"].get("state"))
        i.wait(lambda: i.p["PAC_MANUAL_ADJUSTMENT"].get("state") not in ("sent", "Busy"), 10)
        r = move(-1, -1); check("goes on after it", r[0] == "Ok")
        e = ctl("pos"); check("never both motors with current, no writing of the flash in a move, no step without current", (e["together"], e["flash"], e["slipped"]) == (0, 0, 0))
    finally:
        for p in (server, sim):
            if p: p.kill(); p.wait()
    print("driver: %d failed checks" % bad)
    sys.exit(1 if bad else 0)


main()
