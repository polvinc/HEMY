#!/usr/bin/env python3
"""Optional: HEMY v2.1 as KStars sees it. One simulated mount with HEMY_V21, the simulated Polar Base behind it,
and the two real INDI drivers on the two serial ports of the mount. Not part of run_tests.py, because it needs a copy of INDI.

  indi_base_link.py FOLDER [erb]    FOLDER holds indiserver, indi_lx200_OnStep and indi_oapa
                                    erb: the mount and the base with the board FYSETC ERB V2.0 each

Run run_tests.py first, and tests/run_tests.sh of polar-base/firmware: they build the two simulators. For erb, tests/run_tests.sh of polar-base/erb/firmware.
The INDI server runs with a private HOME, so ~/.indi is not touched. True time: about two minutes."""
import json, os, shutil, socket, subprocess, sys, tempfile, threading, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from indi_check import DEV, Indi
from run_tests import BUILD, HERE, LAT, LON, Failed, Mount, check, signed
BASE = "OAPA"
ERB = sys.argv[2:] == ["erb"]
BASE_SIM = os.path.join(HERE, "../../polar-base/erb/firmware/tests/build/base-sim" if ERB else "../../polar-base/firmware/tests/build/base-sim-link")


def free():
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    p = s.getsockname()[1]
    s.close()
    return p
class Base:
    """the simulated Polar Base, on the wire that comes out of the mount"""
    def __init__(self, m):
        tcp, control = free(), free()
        self.p = subprocess.Popen([BASE_SIM, str(tcp), str(control), "known", "link", str(m.port["Serial7"])], stdout=subprocess.PIPE, text=True)
        for line in self.p.stdout:
            if "base-sim ready" in line: break
        threading.Thread(target=lambda: [None for _ in self.p.stdout], daemon=True).start()
        self.f = socket.create_connection(("127.0.0.1", control)).makefile("rw")
    def ask(self, text):
        self.f.write(text + "\n")
        self.f.flush()
        return json.loads(self.f.readline())
    def close(self):
        self.p.kill()
        self.p.wait()
def port(i, name, baud="115200"):
    i.set("CONNECTION_MODE", CONNECTION_SERIAL="On")
    check(i.until(lambda: "DEVICE_PORT" in i.p, 5), "no serial port in the driver")
    i.set("DEVICE_AUTO_SEARCH", INDI_DISABLED="On")
    i.set("DEVICE_PORT", PORT=name)
    i.set("DEVICE_BAUD_RATE", **{baud: "On"})
    time.sleep(0.3)
def connect(i, prop, seconds=30):
    i.set("CONNECTION", CONNECT="On")
    return i.until(lambda: i.on("CONNECTION", "CONNECT") and i.state("CONNECTION") == "Ok" and prop in i.p, seconds)
def correction(i, b, az, alt, during=lambda: None):
    """what the automatic correction of Ekos sends, in arcminutes: gives what the telescope really did"""
    p = "PAC_MANUAL_ADJUSTMENT"
    x = b.ask("pos")
    i.p[p]["state"] = "sent"
    i.set(p, MANUAL_AZ_STEP=az/60, MANUAL_ALT_STEP=alt/60)
    during()
    check(i.until(lambda: i.state(p) not in ("sent", "Busy"), 90), "correction without end")
    y = b.ask("pos")
    return i.state(p), (y["az"] - x["az"])*60, (y["alt"] - x["alt"])*60


def session(m, b, mount, base, one, two):
    print("  ports exchanged: no driver connects, nothing moves")
    port(mount, two, "9600")
    port(base, one)
    x, a = b.ask("pos"), m.axes()
    check(not connect(base, "PAC_MANUAL_ADJUSTMENT", 12), "the driver of the base accepted the mount")
    check(not connect(mount, "EQUATORIAL_EOD_COORD", 20), "the driver of the mount accepted the base")
    y = b.ask("pos")
    check(x["motorAz"] == y["motorAz"] and x["motorAlt"] == y["motorAlt"] and a == m.axes(), "something moved")
    for i in (mount, base): i.set("CONNECTION", DISCONNECT="On")
    time.sleep(2)
    print("  the right ports")
    port(mount, one, "9600")
    port(base, two)
    ok = connect(mount, "EQUATORIAL_EOD_COORD") or connect(mount, "EQUATORIAL_EOD_COORD")
    check(ok, "no connection to the mount")
    check(connect(base, "PAC_MANUAL_ADJUSTMENT"), "no connection to the base")
    print("     ", base.p.get("FIRMWARE_INFO", {}).get("el"))
    base.set("OAPA_STEPS_PER_ARCMIN", STEPS_AZ=300, STEPS_ALT=300)
    base.set("OAPA_SPEED", X_SPEED=2000, Y_SPEED=2000)
    time.sleep(3)
    print("  time, place, tracking")
    mount.set("TIME_UTC", UTC=time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime()), OFFSET="1")
    time.sleep(1.5)
    mount.set("GEOGRAPHIC_COORD", LAT=LAT, LONG=LON, ELEV=50)
    time.sleep(2)
    mount.set("TELESCOPE_TRACK_STATE", TRACK_ON="On")
    check(mount.until(lambda: mount.on("TELESCOPE_TRACK_STATE", "TRACK_ON"), 10), "no tracking")
    print("  corrections of the pole while the mount tracks")
    correction(base, b, 3, 3)                                  # the first one can be wrong by the play
    for az, alt in ((5, -3), (-4, 4)):
        r = correction(base, b, az, alt)
        print("      asked %+.1f %+.1f, done %+.2f %+.2f, %s" % (az, alt, r[1], r[2], r[0]))
        check(r[0] == "Ok" and abs(r[1] - az) < 0.05 and abs(r[2] - alt) < 0.05, "wrong correction")
    print("  a correction during a goto of the mount: " + ("the base waits for the end of the goto" if ERB else "the base with the E4 board does not wait"))
    def goto():
        lst = 280.46062 + 360.98564737*(time.time()/86400 - 10957.5) + LON
        ra = ((lst + 20)/15) % 24                              # 20 degrees before the meridian
        mount.set("ON_COORD_SET", TRACK="On")
        time.sleep(0.3)
        mount.set("EQUATORIAL_EOD_COORD", RA=ra, DEC=60)
        check(mount.until(lambda: mount.state("EQUATORIAL_EOD_COORD") == "Busy", 5), "goto not started")
    if ERB:
        goto()                                                 # the base refuses while the mount moves
        r = correction(base, b, 2, 2)
        print("      asked during the goto, done %+.2f %+.2f, %s" % (r[1], r[2], r[0]))
        check(r[0] == "Alert" and abs(r[1]) < 0.01 and abs(r[2]) < 0.01, "correction %s %.2f %.2f" % r)
    else:
        r = correction(base, b, 2, 2, goto)
        check(r[0] == "Ok" and abs(r[1] - 2) < 0.05 and abs(r[2] - 2) < 0.05, "correction %s %.2f %.2f" % r)
    check(mount.until(lambda: mount.state("EQUATORIAL_EOD_COORD") != "Busy", 90) and mount.state("EQUATORIAL_EOD_COORD") == "Ok", "goto ended as %s" % mount.state("EQUATORIAL_EOD_COORD"))
    if ERB:
        time.sleep(1)
        r = correction(base, b, 2, 2)
        check(r[0] == "Ok" and abs(r[1] - 2) < 0.05 and abs(r[2] - 2) < 0.05, "after the goto: correction %s %.2f %.2f" % r)
        r = correction(base, b, 8, 0, goto)                    # the goto comes first: the base stops on its way
        print("      goto asked during a correction of +8.0, done %+.2f, %s" % (r[1], r[0]))
        check(r[1] < 7.5, "the base went on during the goto: %s %.2f %.2f" % r)
        check(mount.until(lambda: mount.state("EQUATORIAL_EOD_COORD") != "Busy", 90) and mount.state("EQUATORIAL_EOD_COORD") == "Ok", "second goto ended as %s" % mount.state("EQUATORIAL_EOD_COORD"))
    p = m.pos()
    check(p["link_waits"] == 0 and p["axis1"]["lost"] == p["axis2"]["lost"] == 0, "the relay held the mount up, or steps are lost")
    print("  the base is unplugged during a correction")
    base.p["PAC_MANUAL_ADJUSTMENT"]["state"] = "sent"
    base.set("PAC_MANUAL_ADJUSTMENT", MANUAL_AZ_STEP=1, MANUAL_ALT_STEP=0)
    time.sleep(2)
    b.close()
    check(base.until(lambda: base.state("PAC_MANUAL_ADJUSTMENT") == "Alert" or not base.on("CONNECTION", "CONNECT"), 60), "KStars is not told: %s" % base.state("PAC_MANUAL_ADJUSTMENT"))
    check(mount.on("TELESCOPE_TRACK_STATE", "TRACK_ON") and mount.state("CONNECTION") == "Ok", "the mount was disturbed")


def main():
    if len(sys.argv) != 2 + ERB:
        print(__doc__)
        return 2
    sim = os.path.join(BUILD, "new", "erb" if ERB else "link")
    for f in (sim, BASE_SIM): check(os.path.exists(f), "missing: %s. Run the tests of the two firmwares first" % f)
    home = tempfile.mkdtemp(prefix="hemy-indi-")
    one, two = home + "/mount-port", home + "/base-port"
    server, at = None, free()
    with Mount(sim, *(["--log", os.environ["SIMLOG"]] if "SIMLOG" in os.environ else []), "--usb-pty", one, "--usb2-pty", two, "--base", "-1", speed=1, nv=sim + ".fram", now=True) as m:
        b = Base(m)
        try:
            folder = os.path.abspath(sys.argv[1])
            server = subprocess.Popen([folder + "/indiserver", "-p", str(at), folder + "/indi_lx200_OnStep", folder + "/indi_oapa"], env=dict(os.environ, HOME=home), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            time.sleep(3)
            session(m, b, Indi(at, DEV, False), Indi(at, BASE, False), one, two)
            print("pass")
            return 0
        except Failed as e:
            print("FAIL:", e)
            return 1
        finally:
            b.close()
            if server:
                server.terminate()
                server.wait()
            shutil.rmtree(home, ignore_errors=True)
if __name__ == "__main__": sys.exit(main())
