#!/usr/bin/env python3
"""Optional: the simulated HEMY driven by the real INDI driver, as Ekos does it. Not part of run_tests.py, because it needs a copy of INDI.

  indi_check.py FOLDER [erb]    FOLDER holds indiserver and indi_lx200_OnStep. erb: the mount with the board FYSETC ERB V2.0

Run run_tests.py first: it builds the simulator. The INDI server runs with a private HOME, so ~/.indi is not touched."""
import os, re, shutil, socket, subprocess, sys, tempfile, threading, time
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run_tests import BUILD, LAT, LON, Failed, Mount, check, signed
DEV = "LX200 OnStep"


class Indi:
    """a very small INDI client"""
    def __init__(self, port, dev=DEV, talk=True):
        self.dev, self.talk = dev, talk
        self.s = socket.create_connection(("127.0.0.1", port), 5)
        self.s.settimeout(None)                                # a driver may say nothing for a long time
        self.p = {}
        self.messages = []
        self.new = threading.Condition()
        threading.Thread(target=self.receive, daemon=True).start()
        self.s.sendall(b'<getProperties version="1.7"/>')
    def receive(self):
        x = ET.XMLPullParser(["start", "end"])
        x.feed("<r>")
        depth = 0
        while True:
            try: b = self.s.recv(65536)
            except OSError: return
            if not b: return
            x.feed(b)
            for ev, e in x.read_events():
                if e.tag == "r": continue
                depth += 1 if ev == "start" else -1
                if ev == "end" and depth == 0: self.element(e)
    def element(self, e):
        if e.get("device", self.dev) != self.dev: return
        with self.new:
            if e.get("message"):
                self.messages.append(e.get("message"))
                if self.talk or "[ERROR]" in e.get("message"): print("      INDI:", re.sub(r"^\S+: ", "", e.get("message")))
            if e.tag[:3] in ("def", "set") and e.get("name"):
                d = self.p.setdefault(e.get("name"), {"el": {}})
                d["state"] = e.get("state", d.get("state"))
                if e.tag[:3] == "def": d["type"] = e.tag[3:].replace("Vector", "")
                for c in e: d["el"][c.get("name")] = (c.text or "").strip()
            elif e.tag == "delProperty" and e.get("name"): self.p.pop(e.get("name"), None)
            self.new.notify_all()
    def state(self, prop): return self.p.get(prop, {}).get("state")
    def get(self, prop, el): return self.p.get(prop, {}).get("el", {}).get(el)
    def until(self, true, t):
        end = time.time() + t
        with self.new:
            while not true():
                if time.time() > end: return False
                self.new.wait(0.1)
        return True
    def set(self, prop, **v):
        check(self.until(lambda: prop in self.p, 10), "the driver has no %s" % prop)
        t = self.p[prop]["type"]
        self.s.sendall(("<new%sVector device='%s' name='%s'>%s</new%sVector>" % (t, self.dev, prop, "".join("<one%s name='%s'>%s</one%s>" % (t, k, x, t) for k, x in v.items()), t)).encode())
    def on(self, prop, el): return self.get(prop, el) == "On"


def session(i, m):
    i.set("CONNECTION_MODE", CONNECTION_TCP="On")
    i.set("DEVICE_ADDRESS", ADDRESS="127.0.0.1", PORT=m.port["Serial1"])
    time.sleep(0.5)
    i.set("CONNECTION", CONNECT="On")
    check(i.until(lambda: i.on("CONNECTION", "CONNECT") and i.state("CONNECTION") == "Ok" and "EQUATORIAL_EOD_COORD" in i.p, 20), "no connection")
    time.sleep(3)
    print("  time and place")
    u = time.gmtime()
    i.set("TIME_UTC", UTC=time.strftime("%Y-%m-%dT%H:%M:%S", u), OFFSET="1")
    time.sleep(1.5)
    i.set("GEOGRAPHIC_COORD", LAT=LAT, LONG=LON, ELEV=50)
    time.sleep(2)
    check(m.num(":GX89#") == "0" and m.ask(":Gt#") == "+48*50", "the mount has no time or place")

    print("  tracking")
    i.set("TELESCOPE_TRACK_STATE", TRACK_ON="On")
    time.sleep(3)
    check(m.tracking() and i.on("TELESCOPE_TRACK_STATE", "TRACK_ON"), "tracking is off")
    def goto(ha, dec, wait=True):
        ra = ((m.lst() - ha)/15) % 24
        i.set("ON_COORD_SET", TRACK="On")
        time.sleep(0.3)
        i.set("EQUATORIAL_EOD_COORD", RA=ra, DEC=dec)
        check(i.until(lambda: i.state("EQUATORIAL_EOD_COORD") == "Busy", 5), "goto not started")
        if wait:
            check(i.until(lambda: i.state("EQUATORIAL_EOD_COORD") != "Busy", 60) and i.state("EQUATORIAL_EOD_COORD") == "Ok", "goto ended as %s" % i.state("EQUATORIAL_EOD_COORD"))
            time.sleep(2)
            check(abs(signed(m.ha() - ha)) < 2 and abs(m.dec() - dec) < 0.1, "goto to %g %g ended at %.2f %.2f" % (ha, dec, m.ha(), m.dec()))
    side = lambda: "west" if i.on("TELESCOPE_PIER_SIDE", "PIER_WEST") else "east" if i.on("TELESCOPE_PIER_SIDE", "PIER_EAST") else "none"
    print("  goto")
    goto(-20, 30)
    print("      side", side(), "in INDI and", m.side(), "in the mount")
    check(side() == m.side() == "west", "wrong side")
    print("  meridian flip")
    m.sync(2, 30)
    time.sleep(3)
    check(side() == "west", "test setup")
    goto(2, 30)
    check(side() == m.side() == "east" and i.on("TELESCOPE_TRACK_STATE", "TRACK_ON"), "no flip: side %s" % side())
    print("  pulses")
    m.set_speed(1)
    for prop, el in (("TELESCOPE_TIMED_GUIDE_NS", "TIMED_GUIDE_N"), ("TELESCOPE_TIMED_GUIDE_WE", "TIMED_GUIDE_W")):
        i.set(prop, **{el: 500})
        check(i.until(lambda: i.state(prop) == "Busy", 2) and i.until(lambda: i.state(prop) != "Busy", 5), "%s without end" % el)
    m.set_speed(4)
    print("  park during a goto")
    i.set("TELESCOPE_PARK_OPTION", PARK_CURRENT="On") if "TELESCOPE_PARK_OPTION" in i.p else None
    time.sleep(1)
    goto(60, 50, False)
    time.sleep(2)
    i.set("TELESCOPE_PARK", PARK="On")
    time.sleep(2)
    check(i.state("TELESCOPE_PARK") == "Busy", "park is %s" % i.state("TELESCOPE_PARK"))
    check(i.until(lambda: i.state("TELESCOPE_PARK") != "Busy", 60) and i.on("TELESCOPE_PARK", "PARK") and "P" in m.status(), "not parked: %s, %s" % (i.state("TELESCOPE_PARK"), m.status()))
    print("  unpark, then stop during a park")
    i.set("TELESCOPE_PARK", UNPARK="On")
    time.sleep(3)
    check("p" in m.status() and not i.on("TELESCOPE_PARK", "PARK"), "still parked")
    goto(50, 50)
    i.set("TELESCOPE_PARK", PARK="On")
    time.sleep(2.5)
    i.set("TELESCOPE_ABORT_MOTION", ABORT="On")
    time.sleep(5)
    check(not m.tracking() and not m.slewing() and not i.on("TELESCOPE_TRACK_STATE", "TRACK_ON") and not i.on("TELESCOPE_PARK", "PARK"), "after the stop: %s, park %s" % (m.status(), i.p["TELESCOPE_PARK"]))
    print("  goto after the stop")
    goto(40, 40)
    check(m.tracking() and i.on("TELESCOPE_TRACK_STATE", "TRACK_ON"), "no tracking")


def main():
    erb = sys.argv[2:] == ["erb"]
    if len(sys.argv) != 2 + erb:
        print(__doc__)
        return 2
    sim = os.path.join(BUILD, "new", "erb" if erb else "default")
    check(os.path.exists(sim), "run run_tests.py first")
    home = tempfile.mkdtemp(prefix="hemy-indi-")
    server = None
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    with Mount(sim, "--wifi" if erb else "--remote", "-1", speed=4, nv=sim + ".fram", now=True) as m:
        try:
            server = subprocess.Popen([os.path.join(sys.argv[1], "indiserver"), "-p", str(port), os.path.join(os.path.abspath(sys.argv[1]), "indi_lx200_OnStep")], env=dict(os.environ, HOME=home), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            time.sleep(2)
            session(Indi(port), m)
            print("pass")
            return 0
        except Failed as e:
            print("FAIL:", e)
            return 1
        finally:
            if server:
                server.terminate()
                server.wait()
            shutil.rmtree(home, ignore_errors=True)
if __name__ == "__main__": sys.exit(main())
