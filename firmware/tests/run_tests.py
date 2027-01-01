#!/usr/bin/env python3
"""Regression tests of the HEMY mount firmware (OnStepX) on a simulated mount. Standard library only. See README.md.

  run_tests.py                  build the firmware of this repository and run all the tests
  run_tests.py NAME ...         only the tests whose name contains NAME
  run_tests.py --compare REF    run them also on the firmware of a git revision, to show which tests fail there
  run_tests.py --list           names of the tests
The exit code is 0 only if every test gives the expected result."""
import argparse, concurrent.futures, io, json, math, os, re, shutil, signal, socket, subprocess, sys, tarfile, tempfile, threading, time

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(HERE, "build")
SOFTWARE = os.path.normpath(os.path.join(HERE, ".."))
# the firmware is built once for each of these
VARIANTS = {
    "default": [],                                             # as in the repository
    "homing": ["HEMY_KIT_HOMING=ON"],                          # Homing kit
    "flange": ["HEMY_KIT_POWER=ON"],                           # Power kit
    "link": ["HEMY_V21=ON"],                                   # HEMY v2.1: both kits, and the Polar Base behind the mount
    "erb": ["ERB=ON"],                                         # HEMY v2.1 with the board FYSETC ERB V2.0: one Polar Base link, brake and TMC2209 of its own
    "stall": ["ERB=ON", "HEMY_STALL_GUARD=50"],                # the same with a StallGuard that stops: the board is delivered with 1, that only measures
    # a limit switch, that HEMY does not have: a way to make a goto fail. And the RA limits of 360 degrees that HEMY had before
    "switch": ["AXIS2_SENSE_LIMIT_MAX=HIGH", "+AXIS2_SENSE_LIMIT_MAX_PIN=6", "AXIS1_LIMIT_MIN=-360", "AXIS1_LIMIT_MAX=360"],
}
UTC = 1798146000          # 2026-12-24 21:00:00 UTC, the simulated time at power-up
LAT, LON = 48.8333, 2.3333
SIDEREAL = 15.04107       # arcsec/s


class Failed(Exception): pass
def check(ok, text):
    if not ok: raise Failed(text)
def signed(deg): return (deg + 180.0) % 360.0 - 180.0


class Mount:
    """The simulated mount: starts one simulator, sends LX200 commands on its USB port and reads the true angles of the axes."""
    def __init__(self, binary, *options, speed=60, nv=None, later=0, now=False):
        self.tmp = tempfile.mkdtemp(prefix="hemy-")
        self.binary = binary
        self.erb = os.path.basename(binary) in ("erb", "stall")
        self.options = list(options)
        self.speed = speed
        self.nv = os.path.join(self.tmp, "fram.bin")
        if nv: shutil.copy(nv, self.nv)
        self.start(later + (time.time() - UTC if now else 0))
    def start(self, later=0, *extra):
        a = [self.binary, "--usb", "-1", "--wifi", "0", "--ctl", "-1", "--nv", self.nv, "--utc", str(UTC + later), "--speed", str(self.speed)]
        self.p = subprocess.Popen(a + self.options + list(extra), stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
        port = self.port = {}
        for line in self.p.stdout:
            m = re.search(r"sim: (Serial\d|control) on tcp 127\.0\.0\.1:(\d+)", line)
            if m: port[m[1]] = int(m[2])
            if "firmware ready" in line: break
        else: raise Failed("the simulator did not start")
        self.usb = socket.create_connection(("127.0.0.1", port["Serial0"]), 5) if "Serial0" in port else socket.socket()   # --usb-pty: another program has the port
        self.ctl = socket.create_connection(("127.0.0.1", port["control"]), 5)
        for s in (self.usb, self.ctl): s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        time.sleep(0.02)
    def power_cut(self):
        # the FRAM and the axes keep their state in a file
        self.p.send_signal(signal.SIGTERM)
        self.p.wait()
        self.p.stdout.close()
        self.usb.close()
        self.ctl.close()
    def power_on(self, later, *extra): self.start(later, *extra)
    def saved(self):
        """wait until the settings are in the FRAM. The firmware writes them little by little, always in the same order: when the name
        of site 4 has arrived there twice, all that was changed before is there too"""
        for name in "AB":
            self.num(":SP%s#" % name)
            check(self.until(lambda: self.control("nvget 149") == str(ord(name)), 200, 0.2), "settings not saved")
    def close(self):
        if self.p.poll() is None: self.power_cut()
        shutil.rmtree(self.tmp, ignore_errors=True)
    __enter__ = lambda self: self
    def __exit__(self, *a): self.close()

    # LX200 commands: without reply, with a reply that ends with #, with one character as the reply
    def send(self, *commands): self.usb.sendall("".join(commands).encode())
    def _read(self, one):
        r = b""
        self.usb.settimeout(3)
        try:
            while one and not r or not one and not r.endswith(b"#"):
                b = self.usb.recv(1)
                if not b: break
                r += b
        except socket.timeout: raise Failed("no reply")
        return r.decode("latin1")
    def ask(self, c):
        self.send(c)
        return self._read(False)[:-1]
    def num(self, c):
        self.send(c)
        return self._read(True)
    def control(self, c):
        self.ctl.sendall((c + "\n").encode())
        r = b""
        self.ctl.settimeout(5)
        while not r.endswith(b"\n"): r += self.ctl.recv(4096)
        return r.decode().strip()
    def pos(self): return json.loads(self.control("pos"))
    def axes(self):
        p = self.pos()
        return p["axis1"]["deg"], p["axis2"]["deg"]
    def now(self): return self.pos()["t"]
    def wait(self, seconds):
        end = self.now() + seconds
        if seconds > 8:                                        # fast forward, but for the end
            self.control("speed 500")
            while (left := end - 3 - self.now()) > 0: time.sleep(max(0.001, left/500))
            self.control("speed %g" % self.speed)
        while (left := end - self.now()) > 0: time.sleep(max(0.0005, left/self.speed))
    def until(self, true, seconds=300, step=0.5):
        end = self.now() + seconds
        while not true():
            if self.now() > end: return False
            self.wait(step)
        return True
    def set_speed(self, n):
        self.control("speed %g" % n)
        self.speed = n

    # the status that INDI reads twice a second
    def status(self): return self.ask(":GU#")
    def error(self): return ord(self.status()[-1]) - 48
    def tracking(self): return "n" not in self.status()
    def slewing(self): return "N" not in self.status()
    def side(self): return {"0": "none", "1": "east", "2": "west"}[self.ask(":GX94#")[0]]
    @staticmethod
    def sexa(s):
        v = [float(x) for x in re.findall(r"[\d.]+", s)]
        return (-1 if s.strip().startswith("-") else 1)*sum(x/60**i for i, x in enumerate(v))
    def lst(self): return self.sexa(self.ask(":GSH#"))*15
    def ha(self): return signed(self.lst() - self.sexa(self.ask(":GRH#"))*15)
    def dec(self): return self.sexa(self.ask(":GDH#"))
    def rates(self, seconds=1.0):
        """speed of both axes in arcsec/s"""
        a = self.pos()
        self.wait(seconds)
        b = self.pos()
        dt = b["t"] - a["t"]
        return [(b[x]["deg"] - a[x]["deg"])*3600/dt for x in ("axis1", "axis2")]

    # what a program does
    def client(self, lat=LAT, lon=LON):
        """time and place, as KStars sends them"""
        t = time.gmtime(self.pos()["utc"])
        self.num(":St%+03d*%02d#" % (int(lat), round(abs(lat) % 1*60)))
        self.num(":Sg%+04d*%02d#" % (-int(lon), round(abs(lon) % 1*60)))
        self.num(":SG+00#")
        self.num(time.strftime(":SL%H:%M:%S#", t))
        self.num(time.strftime(":SC%m/%d/%y#", t))
    def target(self, ha, dec):
        ra = ((self.lst() - ha)/15) % 24
        s = round(ra*3600, 2) % 86400
        d = round(abs(dec)*3600)
        self.num(":Sr%02d:%02d:%07.4f#" % (s//3600, s//60 % 60, s % 60))
        self.num(":Sd%s%02d*%02d:%02d#" % ("-" if dec < 0 else "+", d//3600, d//60 % 60, d % 60))
    def goto(self, ha, dec):
        self.target(ha, dec)
        return self.num(":MS#")
    def sync(self, ha, dec):
        self.target(ha, dec)
        return self.ask(":CM#")
    def place(self, ha, dec, west=None):
        """the quick way to a position, from home: a sync. Tracking is on after that"""
        if west and ha >= 0:
            self.sync(-20, dec)
            self.wait(0.2)
        self.sync(ha, dec)
        self.wait(1)
        want = "west" if west or ha < 0 else "east"
        check(self.side() == want and abs(self.ha() - ha) < 0.3 and self.tracking(), "test setup: mount not placed at %g %g (%s)" % (ha, dec, want))
    def settled(self, seconds=300): return self.until(lambda: not self.slewing(), seconds)


CASES = []
def case(item, what, variant="default", guard=False):
    """guard: this already worked before the changes, the test protects it"""
    def add(f):
        CASES.append(dict(name=f.__name__, item=item, what=what, variant=variant, guard=guard, run=f))
        return f
    return add
def still(m, text, limit=1.0, tracking=False):
    a, b = m.rates(2)
    check(abs(a - (SIDEREAL if tracking else 0)) < limit and abs(b) < limit, "%s: axes at %.1f and %.1f arcsec/s" % (text, a, b))


# ---- 1. guiding ----------------------------------------------------------------------------------------------------------
def overlap(m, first, then, stop):
    m.client()
    m.place(30, 20)
    m.send(":RS#", first)
    m.wait(0.5)
    m.send(then)
    m.wait(2.5)
    m.send(stop)
    m.wait(4)
    still(m, "after %s %s %s" % (first, then, stop), 3, True)
    m.send(":Q#")
    m.wait(3)
    still(m, "after :Q#", 3, True)
@case(1, "a move that starts during a pulse can be stopped, RA")
def pulse_then_move_ra(m): overlap(m, ":Mgw3000#", ":Mw#", ":Qw#")
@case(1, "a move that starts during a pulse can be stopped, DEC")
def pulse_then_move_dec(m): overlap(m, ":Mgn3000#", ":Mn#", ":Qn#")
@case(1, "a pulse that comes during a move does not make the axis run away, RA")
def move_then_pulse_ra(m): overlap(m, ":Mw#", ":Mgw500#", ":Qw#")
@case(1, "a pulse that comes during a move does not make the axis run away, DEC")
def move_then_pulse_dec(m): overlap(m, ":Mn#", ":Mgn500#", ":Qn#")
@case(1, "pulses on both axes at the same time have the right length", guard=True)
def pulses_together(m):
    m.set_speed(8)
    m.client()
    m.place(30, 20)
    m.wait(5)
    for cmd, x, y in ((":Mgw2000#:Mgn1000#", 1, 0.5), (":Mge1000#:Mgs2000#", -0.5, -1)):
        a = m.pos()
        m.send(cmd)
        m.wait(4)
        b = m.pos()
        dt = b["t"] - a["t"]
        ra = (b["axis1"]["deg"] - a["axis1"]["deg"])*3600 - SIDEREAL*dt
        dec = (b["axis2"]["deg"] - a["axis2"]["deg"])*3600
        check(abs(ra - x*SIDEREAL) < 1.0 and abs(abs(dec) - abs(y)*SIDEREAL) < 1.0, "%s moved RA %.2f and DEC %.2f arcsec" % (cmd, ra, dec))
@case(1, "moves on both axes at the same time, each one stops alone", guard=True)
def moves_together(m):
    m.client()
    m.place(30, 20)
    m.send(":RF#:Mw#:Mn#")
    m.wait(3)
    a, b = m.rates()
    check(abs(a) > 300 and abs(b) > 300, "both axes should move: %.0f %.0f" % (a, b))
    m.send(":Qw#")
    m.wait(3)
    a, b = m.rates()
    check(abs(a - SIDEREAL) < 3 and abs(b) > 300, "only DEC should move: %.0f %.0f" % (a, b))
    m.send(":Qn#")
    m.wait(3)
    still(m, "after :Qn#", 3, True)
@case(1, "a pulse sent during a goto does not stop it")
def pulse_during_goto(m):
    m.client()
    m.place(30, 20)
    check(m.goto(50, 30) == "0", "goto refused")
    m.wait(4)
    m.send(":Mgn500#")
    m.wait(1)
    check(m.num(":MGw500#") == "0", "a pulse during a goto must be refused")
    check(m.settled() and abs(m.ha() - 50) < 0.5 and abs(m.dec() - 30) < 0.1, "the goto ended at %.2f %.2f, not at 50 30" % (m.ha(), m.dec()))
@case(1, "a goto that starts during a pulse is not refused")
def goto_during_pulse(m):
    m.client()
    m.place(30, 20)
    m.send(":Mgw8000#")
    m.wait(1)
    r = m.goto(40, 25)
    check(r == "0", "goto refused with error %s" % r)
    check(m.settled() and abs(m.ha() - 40) < 0.5, "goto did not arrive")
@case(1, "stop during a homing with sensors, and a pulse during it changes nothing", "homing", guard=True)
def homing_stop(m):
    m.client()
    m.place(30, 40)
    m.control("mech -60 -50")
    m.wait(0.5)
    m.send(":hC#")
    m.wait(5)
    m.send(":Mgn500#")
    m.wait(1)
    a, b = m.rates()
    check(abs(a) > 3000 and abs(b) > 3000, "homing should run: %.0f %.0f" % (a, b))
    m.send(":Q#")
    m.wait(4)
    still(m, "after :Q#")
homing_stop.options = ["--home-sensors"]
@case(1, "the last move of a homing, from the sensors to home, can be stopped too", "homing")
def homing_offset_stop(m):
    m.client()
    m.send(":hC1,36000#:hC2,36000#")
    m.place(80, 80)
    m.control("mech -10 -10")
    m.wait(0.5)
    m.send(":hC#")
    m.wait(1)
    check(m.until(lambda: "h" not in m.status(), 200, 0.1), "homing without end")
    m.wait(2)
    a = m.axes()
    m.send(":Q#")
    m.wait(3)
    b = m.axes()
    m.wait(3)
    c = m.axes()
    check(0.5 < abs(a[0]) < 7, "test setup: not in the last move, axes at %.2f %.2f" % a)
    check(abs(c[0]) < 9 and abs(c[0] - b[0]) < 0.05, "it did not stop: axes at %.2f, then %.2f, then %.2f" % (a[0], b[0], c[0]))
homing_offset_stop.options = ["--home-sensors"]
@case(1, "the spiral search and the moves with a rate in degrees per second can be stopped", guard=True)
def other_moves_stop(m):
    m.client()
    m.place(30, 20)
    m.send(":RF#:Mp#")
    m.wait(5)
    m.send(":Q#")
    m.wait(4)
    still(m, "after the spiral", 3, True)
    m.send(":RA0.5#:RE0.5#:Mw#:Mn#")
    m.wait(3)
    a, b = m.rates()
    check(a > 1500 and abs(b) > 1500, "the move at 0.5 deg/s runs at %.0f %.0f arcsec/s" % (a, b))
    m.send(":Q#")
    m.wait(4)
    still(m, "after the move", 3, True)

# ---- 2. meridian flip ----------------------------------------------------------------------------------------------------
@case(1, "a button that stays pressed stops after 60 degrees at full speed, and a slow move goes on for 120 s", guard=False)
def button_held(m):
    m.client()
    m.place(30, 85)
    a = m.axes()[1]
    m.send(":R9#:Ms#")
    check(m.until(lambda: abs(m.rates(1)[1]) < 1, 60), "the move does not stop")
    turned = abs(m.axes()[1] - a)
    check(50 < turned < 62, "full speed: stopped after %.1f degrees" % turned)
    m.send(":Q#:RC#:R7#:Mn#")                                  # 48x, the speeds of a polar alignment in Ekos are 48x and more
    m.wait(100)
    check(abs(m.rates(1)[1]) > 500, "48x: stopped before 100 s")
    m.wait(25)
    still(m, "48x: after 125 s", 3, True)


@case(2, "a goto to a target past the meridian flips the mount, as Ekos expects")
def flip_past_meridian(m):
    m.client()
    m.place(2, 20, west=True)
    check(m.goto(2.1, 20) == "0", "goto refused")
    check(m.settled(), "goto without end")
    check(m.side() == "east" and m.tracking() and abs(m.ha() - 2.1) < 1, "side %s, hour angle %.2f, tracking %s" % (m.side(), m.ha(), m.tracking()))
@case(2, "before the meridian, a goto stays on the west side and a sync never flips", guard=True)
def no_flip_before_meridian(m):
    m.client()
    m.place(-6, 20)
    check(m.goto(-5, 21) == "0" and m.settled() and m.side() == "west", "a goto before the meridian flipped the mount")
    m.sync(3, 20)
    m.wait(1)
    check(m.side() == "west", "a sync past the meridian changed the side")

# ---- 3. goto that cannot start -------------------------------------------------------------------------------------------
@case(3, "a goto that fails to start does not look like a slew without end", "switch")
def goto_that_fails(m):
    m.control("pin 6 0")
    m.wait(1)
    m.client()
    m.place(30, 20)
    for i in range(8):                                         # the switch closes 20 ms before the goto: the axis knows it, the limit code (every 100 ms) mostly not yet
        m.target(40, 30)
        m.control("pinthen 6 1 20 :MS#")
        r = m._read(True)
        check(r != "0", "test setup: the goto started")
        m.wait(4)
        s = m.status()
        check("N" in s, "goto refused with %s, but the status %s shows a slew" % (r, s))
        still(m, "after a goto that failed", 3, "n" not in s)
        m.control("pin 6 0")
        m.wait(0.5 + 0.03*(i % 4))
        m.sync(30, 20)
    check(m.goto(40, 30) == "0" and m.settled() and abs(m.dec() - 30) < 0.1, "no goto any more")

# ---- 4. FRAM -------------------------------------------------------------------------------------------------------------
def saved_site(m):
    m.client()
    m.num(":SMMyPlace#")
    m.saved()
    m.power_cut()
    return open(m.nv, "rb").read()
@case(4, "a glitch on the I2C bus while the key is read does not wipe the settings")
def fram_glitch(m):
    saved_site(m)
    m.power_on(3600, "--nv-fault", "0,3,3")
    check(m.ask(":GM#") == "MyPlace" and m.ask(":Gt#") == "+48*50", "settings lost: site %s %s" % (m.ask(":GM#"), m.ask(":Gt#")))
    check(m.error() != 15, "a good memory gives an error")
@case(4, "a memory that cannot be read is not written, the mount says it and refuses a goto")
def fram_dead(m):
    before = saved_site(m)
    m.power_on(3600, "--nv-fault", "0,3,-1")
    m.client()
    m.wait(3)
    n = m.pos()["nv_writes"]
    e = m.error()
    m.sync(30, 20)
    r = m.goto(40, 20)
    m.power_cut()
    check(n == 0 and open(m.nv, "rb").read() == before, "%d bytes written over the settings" % n)
    check(e == 15 and r != "0", "error %d, goto %s" % (e, r))
@case(4, "settings that cannot be read are reported and not written back")
def fram_bad_settings(m):
    before = saved_site(m)
    m.power_on(3600, "--nv-fault", "308,360,-1")
    m.client()
    m.wait(3)
    e = m.error()
    m.power_cut()
    check(e == 15, "error %d, 15 expected" % e)
    check(open(m.nv, "rb").read() == before, "the memory was written")
@case(4, "a longer glitch while the key is read: the settings are read, and gotos work")
def fram_long_glitch(m):
    saved_site(m)
    m.power_on(3600, "--nv-fault", "0,7,5")
    m.client()
    e = m.error()
    r = m.goto(40, 20)
    check(m.ask(":GM#") == "MyPlace" and e != 15 and r == "0", "site %s, error %d, goto %s" % (m.ask(":GM#"), e, r))
def bus_stuck(m, move, rate):
    """the I2C bus gets stuck during a move at full speed: the stop command must still work, and the error is shown"""
    m.client()
    m.place(75, 0)
    move()
    m.wait(6)
    m.set_speed(1)                                             # the time that the bus takes away from the main loop is real time
    m.control("i2c 0")
    m.wait(3)
    check(abs(m.rates(0.5)[0]) > rate, "test setup: no move")
    a = m.axes()[0]
    m.send(":Q#")
    m.wait(6)
    b = m.axes()[0]
    check(abs(b - a) < 4 and abs(m.rates(0.5)[0]) < 30, "turned %.1f degrees after the stop" % abs(b - a))
    m.set_speed(20)
    m.wait(25)
    check(m.error() == 15, "the mount does not say that its memory fails, status %s" % m.status())
    m.control("i2c 1")
    m.wait(15)
    check(m.error() == 0, "the error stays, status %s" % m.status())
    check(m.goto(60, 10) == "0" and m.settled(), "no goto after the fault")
@case(4, "memory bus stuck during a move by hand: stop works, the error is shown, all works again after it")
def bus_stuck_move(m): bus_stuck(m, lambda: m.send(":R9#:Mw#"), 3000)
@case(4, "memory bus stuck during a goto: the same")
def bus_stuck_goto(m): bus_stuck(m, lambda: m.goto(-10, 0), 3000)
@case(4, "power cut some seconds after a short fault of the memory bus: the position in memory is right", guard=True)
def short_fault_power_cut(m):
    m.client()
    m.place(75, 0)
    m.wait(30)
    m.goto(-60, 0)
    m.wait(12)
    m.set_speed(1)
    m.control("i2c 0")
    m.wait(1.05)
    m.control("i2c 1")
    m.wait(6)
    a = float(m.ask(":GX42#")), float(m.ask(":GX43#"))
    m.power_cut()
    m.power_on(60)
    m.client()
    b = float(m.ask(":GX42#")), float(m.ask(":GX43#"))
    d = max(abs(b[0] - a[0]), abs(b[1] - a[1]))
    check(d < 3, "the position in memory is wrong by %.1f degrees" % d)
@case(4, "a setting that changes while the memory does not answer is written later (unpark, then power cut)")
def lost_write(m):
    park_here(m)
    check(m.num(":hP#") == "1" and m.until(lambda: parked(m)), "test setup: not parked")
    m.saved()
    m.power_cut()
    m.power_on(3600)
    m.client()
    m.wait(60)
    m.set_speed(2)
    m.control("i2c 0")
    check(m.num(":hR#") == "1", "test setup: no unpark")
    m.wait(20)
    m.control("i2c 1")
    m.wait(20)
    m.set_speed(60)
    check(m.goto(-40, 20) == "0" and m.settled(), "goto")
    m.wait(20)
    n = m.control("nvget 237")
    check(n != "2", "the memory still says parked")
    a = m.ha(), m.dec()
    m.power_cut()
    m.power_on(3700)
    m.client()
    m.wait(3)
    check("P" not in m.status() and abs(m.dec() - a[1]) < 0.5, "after the power cut: status %s, dec %.1f instead of %.1f" % (m.status(), m.dec(), a[1]))
@case(4, "the first contact with the memory fails, then all is well: gotos work")
def first_contact(m):
    saved_site(m)
    m.power_on(3600, "--i2c-down", "0,100,200")
    m.client()
    e, r = m.error(), m.goto(40, 20)
    check(m.ask(":GM#") == "MyPlace" and e != 15 and r == "0", "site %s, error %d, goto %s" % (m.ask(":GM#"), e, r))
@case(4, "a bus that fails, then gives one wrong bit of the key, does not wipe the settings")
def wrong_bit(m):
    for t in 2118, 2126, 2134:
        before = saved_site(m)
        m.power_on(3600, "--i2c-down", "1,%d,200" % t, "--corrupt", "1")
        n = m.pos()["nv_writes"]
        s = m.ask(":GM#")
        m.power_cut()
        check(n < 100 and s == "MyPlace", "%d bytes written at the start, site %s" % (n, s))
        m.power_on(3700)
@case(4, "an empty memory gets the default settings", guard=True)
def fram_empty(m):
    m.power_cut()
    os.remove(m.nv)
    m.power_on(0)
    check(m.pos()["nv_writes"] > 10000 and m.error() != 15, "no default settings")
    m.client()
    m.wait(100)
    m.power_cut()
    m.power_on(60)
    check(m.ask(":Gt#") == "+48*50", "settings not kept")

# ---- 5, 6, 7. park and stop ----------------------------------------------------------------------------------------------
def parked(m): return "P" in m.status()
def park_here(m, ha=60, dec=60):
    """a park position that is not home"""
    m.client()
    m.place(ha, dec)
    check(m.num(":hQ#") == "1", "park position refused")
@case(3, "a goto that fails to start does not start tracking after a stop", "switch")
def goto_that_fails_no_tracking(m):
    m.control("pin 6 0")
    m.wait(1)
    m.client()
    m.place(30, 20)
    for i in range(8):
        m.send(":hC#")
        m.wait(3)
        m.send(":Q#")
        check(m.settled(), "no stop")
        check(not m.tracking(), "test setup: tracking after the stop")
        m.target(40, 30)
        m.control("pinthen 6 1 20 :MS#")
        r = m._read(True)
        check(r != "0", "test setup: the goto started")
        m.wait(4)
        still(m, "after a refused goto", 3)
        m.control("pin 6 0")
        m.wait(0.5 + 0.03*(i % 4))
        m.sync(30, 20)
        m.num(":Td#")
@case(5, "a power cut during a park: the mount is not parked, and a goto works")
def park_power_cut(m):
    park_here(m)
    m.saved()
    for i in range(60):                                        # the firmware writes nothing to the FRAM during a slew: try until
        m.sync(20, -25)                                        # the new park state (byte 237) was written just before it
        check(m.num(":hP#") == "1", "park refused")
        m.wait(3)
        if m.control("nvget 237") == "1": break
        m.send(":Q#")
        check(m.settled(20), "no stop")
        m.wait(5)
    check(m.control("nvget 237") == "1" and "I" in m.status(), "test setup: no park in progress")
    m.power_cut()
    m.power_on(60)
    m.client()
    m.wait(1)
    check("p" in m.status(), "status %s after the power cut" % m.status())
    m.sync(30, 20)
    m.num(":Te#")
    check(m.goto(40, 30) == "0" and m.settled(), "goto failed")
    m.wait(2)
    check(m.tracking() and not parked(m), "the goto ended as %s" % m.status())
@case(5, "Home (Reset) of a parked mount is still valid after a power cut")
def park_reset_saved(m):
    park_here(m)
    check(m.num(":hP#") == "1" and m.until(lambda: parked(m)), "not parked")
    m.saved()
    m.send(":hF#")
    m.saved()
    check("p" in m.status(), "still parked")
    m.power_cut()
    m.power_on(60)
    m.client()
    m.wait(1)
    check("p" in m.status() and "H" in m.status(), "status %s: the old park is back" % m.status())
@case(5, "park, power cut, unpark: the position comes back", guard=True)
def park_and_unpark(m):
    park_here(m)
    check(m.num(":hP#") == "1" and m.until(lambda: parked(m)), "not parked")
    m.saved()
    check(not m.pos()["axis1"]["enabled"], "motors still on")
    m.power_cut()
    m.power_on(7200)
    m.client()
    m.wait(1)
    check(m.num(":hR#") == "1", "unpark refused")
    m.wait(1)
    check(abs(m.ha() - 60) < 1 and abs(m.dec() - 60) < 0.2 and m.tracking(), "after unpark %.2f %.2f %s" % (m.ha(), m.dec(), m.status()))
@case(6, "stop during a park: the mount stays still, the next goto tracks")
def park_stop(m):
    park_here(m)
    m.sync(10, 10)
    check(m.num(":hP#") == "1", "park refused")
    m.wait(8)
    m.send(":Q#")
    check(m.settled(20), "no stop")
    m.wait(1)
    s = m.status()
    check("n" in s and "p" in s, "status %s after the stop" % s)
    still(m, "after the stop")
    check(m.goto(40, 30) == "0" and m.settled(), "goto failed")
    m.wait(1)
    check(m.tracking(), "no tracking after the goto")
@case(6, "stop during a move to home: the mount stays still")
def home_stop(m):
    m.client()
    m.place(10, 10)
    m.send(":hC#")
    m.wait(8)
    check(m.slewing(), "no move to home")
    m.send(":Q#")
    check(m.settled(20), "no stop")
    m.wait(1)
    still(m, "after the stop")
    check(not m.tracking(), "tracking is on")
@case(7, "a park asked for during a goto (stop then park, as INDI does) is done")
def park_during_goto(m):
    park_here(m)
    m.sync(20, 10)
    check(m.goto(-60, 30) == "0", "goto refused")
    m.wait(8)
    m.send(":Q#:hP#")
    r = m._read(True)
    check(r == "1", "park refused (%s)" % r)
    seen = []
    def done():
        seen.append(m.status())
        return "P" in seen[-1]
    check(m.until(done, 200, 0.2), "never parked, status %s" % seen[-1])
    check(all("I" in s for s in seen[:-1]), "INDI would not see a park in progress: %s" % sorted(set(seen)))
@case(7, "stop also forgets a park that waits")
def park_waiting_stop(m):
    park_here(m)
    m.sync(20, 10)
    check(m.goto(60, 30) == "0", "goto refused")
    m.wait(8)
    check(m.num(":hP#") == "1", "park during a goto refused")
    m.send(":Q#")
    m.wait(6)
    s = m.status()
    check("N" in s and "p" in s, "status %s" % s)
    m.wait(5)
    check("p" in m.status() and "N" in m.status(), "it parks after a stop")
@case(7, "a park asked for during a pulse or a move is done")
def park_during_guide(m):
    park_here(m, 60, 60)
    m.sync(50, 50)
    m.send(":Mgw9000#")
    m.wait(0.5)
    check(m.num(":hP#") == "1", "park during a pulse refused")
    check(m.until(lambda: parked(m), 100), "not parked")
    check(m.num(":hR#") == "1", "unpark refused")
    m.sync(50, 50)
    m.send(":RS#:Mn#")
    m.wait(3)
    check(m.num(":hP#") == "1", "park during a move refused")
    check(m.until(lambda: parked(m), 100), "not parked after the move")

# ---- 8. GPS --------------------------------------------------------------------------------------------------------------
GPS = "48.5000,3.2500,135.0"
@case(8, "place, elevation, date and time from the GPS, and nothing of what it sends is lost")
def gps_normal(m):
    check(m.until(lambda: m.num(":GX89#") == "0", 400, 5), "no date and time from the GPS")
    m.wait(6)
    p = m.pos()
    check(m.ask(":Gt#") == "+48*30" and m.ask(":Gg#") == "-003*15", "place %s %s" % (m.ask(":Gt#"), m.ask(":Gg#")))
    e = float(m.ask(":Gv#"))
    check(abs(e - 135) < 1, "elevation %.1f m, 135 expected" % e)
gps_normal.options = ["--gps", GPS]
@case(8, "the receive buffer is large enough: no byte of the GPS is lost while the mount waits for it")
def gps_buffer(m):
    m.until(lambda: "S" in m.status())
    m.wait(2)
    n = m.pos()["gps_lost"]
    m.wait(60)
    n = m.pos()["gps_lost"] - n
    check(n == 0, "%d bytes lost in one minute" % n)
gps_buffer.options = ["--gps", GPS]
@case(8, "no fix, but Ekos gave the time: no error after 10 minutes")
def gps_no_fix(m):
    m.client()
    m.wait(660)
    e = m.error()
    check(e == 0, "error %d" % e)
gps_no_fix.options = ["--gps", GPS, "--gps-nofix"]
@case(8, "no fix and no time: error 14, cleared when Ekos gives the time", guard=True)
def gps_error_cleared(m):
    m.wait(660)
    check(m.error() == 14, "error %d, 14 expected" % m.error())
    m.client()
    m.wait(2)
    check(m.error() == 0, "error %d stays" % m.error())
gps_error_cleared.options = ["--gps", GPS, "--gps-nofix"]
@case(8, "a GPS fix that comes late does not move the place under a running session")
def gps_late_fix(m):
    m.client()
    m.place(30, 20)
    ra = m.ask(":GR#")
    m.control("gpsfix 1")
    m.wait(300)
    check(m.ask(":Gg#") == "-002*20", "longitude is now %s" % m.ask(":Gg#"))
    d = signed(15*(m.sexa(m.ask(":GR#")) - m.sexa(ra)))
    check(abs(d) < 0.1, "RA jumped by %.2f degrees" % d)
gps_late_fix.options = ["--gps", GPS, "--gps-nofix", "--gps-buffer", "4096"]   # with a perfect reception, to test only this
@case(8, "a date with a year of 4 digits")
def date_4_digits(m):
    m.client()
    m.num(":SC03/05/2027#")
    d = m.ask(":GC#")
    check(d == "03/05/27", "date %s" % d)

# ---- 9, 10, 11. answers --------------------------------------------------------------------------------------------------
@case(9, "tracking on is answered with 0 when it did not start (no date and time)")
def track_refused(m):
    r = m.num(":Te#")
    check(r == "0" and not m.tracking(), "answer %s, status %s" % (r, m.status()))
    m.client()
    r = m.num(":Te#")
    check(r == "1" and m.tracking(), "answer %s with date and time" % r)
@case(10, "a homing that is refused does not stop the tracking", "homing")
def home_refused(m):
    m.client()
    m.place(0.5, -46)
    m.send(":hC#")
    m.wait(2)
    check("h" not in m.status(), "test setup: homing was not refused")
    check(m.tracking(), "tracking stopped")
    still(m, "after the refusal", 3, True)
@case(10, "during a homing with sensors the mount does not look idle", "homing")
def homing_status(m):
    m.client()
    m.place(30, 40)
    m.control("mech -60 -50")
    m.wait(0.5)
    m.send(":hC#")
    m.wait(4)
    s = m.status()
    check("h" in s and "N" not in s, "status %s during the homing" % s)
    check(m.until(lambda: "h" not in m.status()), "homing without end")
    m.wait(3)
    s = m.status()
    a, b = m.axes()
    check("N" in s and "H" in s and abs(a) < 0.05 and abs(b) < 0.05, "status %s, axes %.3f %.3f from home" % (s, a, b))
homing_status.options = ["--home-sensors"]
@case(10, "a homing that failed is reported, also when the GPS has no fix", "homing")
def homing_failed(m):
    m.client()
    m.wait(660)
    m.place(30, 80)
    m.control("pin 2 1")
    m.control("pin 33 0")
    m.wait(0.5)
    m.send(":hC#")
    m.wait(3)
    m.until(lambda: "h" not in m.status(), 200)
    m.wait(2)
    s = m.status()
    check(ord(s[-1]) - 48 == 3, "status %s, error 3 expected" % s)
    check(m.goto(40, 60) != "0", "goto after a failed homing")
homing_failed.options = ["--gps", GPS, "--gps-nofix"]
@case(11, "a slow move rate does not change the pulse rate of the guiding program")
def pulse_rate_kept(m):
    m.client()
    m.place(30, 20)
    a = m.ask(":GX90#")
    m.send(":R2#")
    m.wait(1)
    b = m.ask(":GX90#")
    check(a == b, "pulse rate %s, then %s" % (a, b))
    m.saved()
    m.power_cut()
    m.power_on(60)
    b = m.ask(":GX90#")
    check(a == b, "pulse rate %s, then %s after a power cut" % (a, b))
@case(11, "the pulse rate can be set when the mount does not track", guard=True)
def pulse_rate_set(m):
    m.client()
    m.send(":R0#")
    m.wait(1)
    check(m.ask(":GX90#") == "0.25", "pulse rate %s" % m.ask(":GX90#"))

# ---- 12. limits ----------------------------------------------------------------------------------------------------------
def at_meridian_limit(m):
    m.client()
    m.place(14.9, 20, west=True)
    check(m.until(lambda: not m.tracking(), 120, 2), "no stop at the meridian limit")
    m.wait(2)
    check(m.error() == 7 and m.ha() < 15.4, "error %d at %.2f" % (m.error(), m.ha()))
@case(12, "after the stop at the meridian limit, a goto works and tracking comes back")
def meridian_goto(m):
    at_meridian_limit(m)
    r = m.goto(16, 20)
    check(r == "0", "goto refused, %s" % r)
    check(m.settled(), "goto without end")
    m.wait(2)
    check(m.side() == "east" and abs(m.ha() - 16) < 1 and m.tracking() and m.error() == 0, "%s side, hour angle %.2f, status %s" % (m.side(), m.ha(), m.status()))
@case(12, "after the stop at the meridian limit, a park works")
def meridian_park(m):
    park_here(m)
    m.send(":hF#")
    m.wait(1)
    at_meridian_limit(m)
    check(m.num(":hP#") == "1", "park refused")
    check(m.until(lambda: parked(m), 200), "not parked, status %s" % m.status())
@case(12, "the meridian limit still stops a move by hand and tracking", guard=True)
def meridian_protects(m):
    at_meridian_limit(m)
    m.num(":Te#")
    m.wait(20)
    check(not m.tracking() and m.ha() < 15.5, "tracks past the limit")
    a = m.axes()[0]
    m.send(":RS#:Mw#")
    m.wait(6)
    m.send(":Q#")
    m.wait(2)
    d = m.axes()[0] - a
    check(d < 2.0, "moved %.2f degrees past the limit" % d)
def at_overhead_limit(m, ha=-9, dec=49):
    m.client()
    m.place(-20, dec)
    m.send(":RS#:Mw#")
    check(m.until(lambda: m.error() == 12, 60, 0.2), "no overhead error")
    m.wait(4)
    still(m, "in the overhead zone")
    check(not m.tracking(), "tracking in the overhead zone")
@case(12, "from the overhead zone, a goto to an allowed target leaves it")
def overhead_goto(m):
    at_overhead_limit(m)
    r = m.goto(-40, 30)
    check(r == "0", "goto refused, %s" % r)
    check(m.settled(), "goto without end")
    m.wait(2)
    check(abs(m.ha() + 40) < 1 and m.tracking() and m.error() == 0, "hour angle %.2f, status %s" % (m.ha(), m.status()))
@case(12, "from the overhead zone, a park works")
def overhead_park(m):
    park_here(m)
    m.send(":hF#")
    m.wait(1)
    at_overhead_limit(m)
    check(m.num(":hP#") == "1", "park refused")
    check(m.until(lambda: parked(m), 250), "not parked, status %s" % m.status())
@case(12, "from the overhead zone, the move to home works and never goes higher")
def overhead_home(m):
    at_overhead_limit(m)
    top = altitude(m)
    m.send(":hC#")
    high = [top]
    m.wait(1)
    check(m.slewing(), "no move to home")
    check(m.until(lambda: high.append(altitude(m)) or not m.slewing(), 250, 0.5), "without end")
    m.wait(1)
    check("H" in m.status(), "not at home, status %s" % m.status())
    check(max(high) < top + 0.7, "went up from %.1f to %.1f degrees" % (top, max(high)))
def leave_zone(m, side, dec, go):
    """enter the overhead zone by tracking or by hand on one side of the pier, then leave it: never more than 1 degree higher"""
    m.client()
    h = math.degrees(math.acos((math.sin(math.radians(79.8)) - math.sin(math.radians(dec))*math.sin(math.radians(LAT)))/
        (math.cos(math.radians(dec))*math.cos(math.radians(LAT)))))
    m.sync(-40 if side == "west" else 40, dec)                 # this chooses the side
    m.wait(0.5)
    m.sync(h if side == "west" else -h, dec)
    m.wait(1)
    check(m.side() == side, "test setup: %s side" % m.side())
    m.send(":R8#" + (":Me#" if side == "west" else ":Mw#"))
    check(m.until(lambda: m.error() == 12, 30, 0.1), "test setup: no overhead error, altitude %.1f" % altitude(m))
    m.wait(4)
    top = altitude(m)
    go()
    high = [top]
    m.wait(0.3)
    check(m.slewing(), "refused, status %s" % m.status())
    check(m.until(lambda: high.append(altitude(m)) or not m.slewing(), 300, 0.4), "without end")
    m.wait(2)
    check(max(high) < top + 1, "went up from %.1f to %.1f degrees" % (top, max(high)))
    check(m.error() == 0, "status %s" % m.status())
@case(12, "from the overhead zone, east side before the meridian: the park does not pass the zenith")
def overhead_east_park(m): leave_zone(m, "east", 46, lambda: m.num(":hP#"))
@case(12, "the same for the move to home")
def overhead_east_home(m): leave_zone(m, "east", 47, lambda: m.send(":hC#"))
@case(12, "the same for a goto")
def overhead_east_goto(m): leave_zone(m, "east", 46, lambda: m.goto(30, 46))
@case(12, "the same on the west side after the meridian")
def overhead_west_goto(m): leave_zone(m, "west", 47, lambda: m.goto(-20, 47))
@case(12, "after a stop at a limit, a refused park does not keep the next goto from tracking")
def refused_park_then_goto(m):
    m.client()
    m.place(80, 5)
    check(m.num(":hQ#") == "1", "test setup: park position not saved")
    m.num(":Sh+20#")
    m.send(":hF#")
    m.wait(1)
    at_meridian_limit(m)
    check(m.num(":hP#") == "0", "test setup: the park below the horizon limit was accepted")
    check(m.goto(25, 45) == "0" and m.settled(), "goto refused or without end")
    m.wait(2)
    check(m.tracking(), "no tracking, status %s" % m.status())
@case(12, "pause at home: a way around the overhead zone does not wait for the user")
def overhead_no_pause(m):
    m.num(":SX98,1#")
    at_overhead_limit(m, dec=43)
    m.send(":hC#")
    m.wait(1)
    check(m.slewing(), "no move to home")
    check(m.until(lambda: "H" in m.status(), 200), "not at home, status %s" % m.status())
def altitude(m): return m.sexa(m.ask(":GA#").replace("*", ":"))
@case(12, "a flip near the zenith goes around the overhead zone")
def overhead_flip(m): flip_around(m, 12, 37)
@case(12, "the same for a target that goes higher when the hour angle decreases")
def overhead_flip_2(m): flip_around(m, 14, 43)
@case(12, "the same north of the zenith", guard=True)
def overhead_flip_north(m): flip_around(m, 14.5, 56)
def flip_around(m, ha, dec):
    m.client()
    m.place(ha, dec, west=True)
    m.wait(1)
    m.num(":SX96,E#")
    check(m.goto(ha + 0.2, dec) == "0", "goto refused")
    high = []
    check(m.until(lambda: high.append(altitude(m)) or not m.slewing(), 300, 0.5), "without end")
    m.wait(1)
    check(m.side() == "east" and abs(m.ha() - ha) < 1.5 and m.tracking(), "%s side, hour angle %.2f, status %s" % (m.side(), m.ha(), m.status()))
    check(max(high) < 80.5, "went up to %.1f degrees" % max(high))
@case(12, "a move by hand into the overhead zone is stopped", guard=True)
def overhead_protects(m):
    at_overhead_limit(m)
    a = altitude(m)
    check(a < 85, "stopped only at %.1f degrees" % a)
    check(m.goto(-3, 49) != "0", "goto into the zone")

def ra_way(m, go):
    """true way of RA during a goto, in degrees from the place where it starts"""
    x = m.axes()[0]
    way = [0.0]
    go()
    m.wait(0.5)
    check(m.until(lambda: way.append(m.axes()[0] - x) or not m.slewing(), 400, 0.5), "without end")
    m.wait(1)
    way.append(m.axes()[0] - x)
    return min(way), max(way), way[-1]
def sync_past_limit(m):
    """what Ekos does after the stop at the meridian limit: plate solve, sync, goto"""
    at_meridian_limit(m)
    m.num(":SX96,B#")
    r = m.sync(m.ha() + 0.1, 20)
    m.wait(1)
    check("E" not in r[:1], "sync refused, %s" % r)
    check(m.side() == "west" and m.error() == 7, "after the sync: %s side, error %d" % (m.side(), m.error()))
    a, b, end = ra_way(m, lambda: check(m.goto(20, 20) == "0", "goto refused"))
    check(b < 2 and -185 < end < -170, "RA turned between %.0f and %.0f degrees, and ended at %.0f" % (a, b, end))
    check(m.side() == "east" and m.tracking() and m.error() == 0, "%s side, status %s" % (m.side(), m.status()))
@case(12, "a sync a little past the meridian limit, then a goto: RA does not turn the wrong way round")
def sync_past_limit_goto(m): sync_past_limit(m)
@case(12, "the same with the RA limits of 360 degrees that a mount may still have in its memory", "switch")
def sync_past_limit_360(m):
    m.control("pin 6 0")
    sync_past_limit(m)
@case(12, "RA limits of 360 degrees: no turn of more than 180 degrees with a preferred side", "switch")
def preferred_side_360(m):
    m.control("pin 6 0")
    m.client()
    m.num(":Te#")
    check(m.goto(30, 60) == "0" and m.settled(), "goto")
    m.wait(2)
    m.num(":SX96,E#")
    a, b, end = ra_way(m, lambda: check(m.goto(-40, 60) == "0", "goto refused"))
    check(b - a < 185, "RA turned between %.0f and %.0f degrees" % (a, b))
@case(12, "the way from home to the target passes above the limit: the mount takes the other side")
def overhead_last_leg(m):
    m.client()
    m.sync(40, 62)
    m.wait(0.3)
    m.sync(2, 62)
    m.wait(1)
    check(m.side() == "east" and m.error() == 0, "test setup: %s side, status %s" % (m.side(), m.status()))
    r = m.goto(-14.5, 41)
    check(r == "0" and m.settled(), "goto %s" % r)
    m.wait(2)
    check(abs(m.ha() + 14.5) < 1 and abs(m.dec() - 41) < 0.5 and m.tracking() and m.error() == 0, "hour angle %.1f, dec %.1f, status %s" % (m.ha(), m.dec(), m.status()))
@case(12, "automatic flip: it works also when a sync gives a place 1 degree past the limit, and the next goto too")
def auto_flip_after_sync(m):
    m.client()
    m.num(":SX95,1#")
    m.place(14.6, 20, west=True)
    m.sync(16, 20)
    m.wait(3)
    check(m.settled(), "without end")
    m.wait(2)
    check(m.side() == "east" and abs(m.ha() - 16) < 1 and m.tracking() and m.error() == 0, "%s side, hour angle %.2f, status %s" % (m.side(), m.ha(), m.status()))
    check(m.goto(-40, 20) == "0" and m.settled() and abs(m.ha() + 40) < 1, "the next goto ends at hour angle %.1f" % m.ha())
def at_12_hours(m):
    m.client()
    m.num(":Te#")
    check(m.goto(179.5, 70) == "0" and m.settled(), "test setup: goto")
@case(12, "automatic flip: it also works 12 hours after the meridian")
def auto_flip_12_hours(m):
    m.num(":SX95,1#")
    at_12_hours(m)
    m.wait(200)
    check(m.settled(), "without end")
    m.wait(2)
    check(m.side() == "west" and m.tracking() and m.error() == 0, "%s side, status %s" % (m.side(), m.status()))
    check(m.goto(41, 0) == "0" and m.settled() and abs(m.ha() - 41) < 1, "the next goto ends at hour angle %.1f" % m.ha())
@case(12, "tracking stops 12 hours after the meridian. Then a sync a little further, and a goto, work")
def sync_past_12_hours(m):
    at_12_hours(m)
    m.wait(200)
    check(not m.tracking() and m.error() == 6, "no stop, status %s" % m.status())
    r = m.sync(-179.7, 70)
    m.wait(1)
    check("E" not in r[:1] and m.side() == "east", "sync %s, %s side" % (r, m.side()))
    a, b, end = ra_way(m, lambda: check(m.goto(-179, 70) == "0", "goto refused"))
    check(b < 2 and -185 < end < -175, "RA turned between %.0f and %.0f degrees, and ended at %.0f" % (a, b, end))
    check(m.side() == "west" and m.tracking() and m.error() == 0, "%s side, status %s" % (m.side(), m.status()))
@case(12, "a goto to a target just inside a limit arrives", guard=True)
def goto_near_limit(m):
    m.client()
    m.place(-170, 70, west=True)
    check(m.goto(-179.9, 70) == "0" and m.settled(), "goto")
    m.wait(2)
    check(m.tracking() and m.error() == 0 and m.side() == "west", "12 hours before the meridian: status %s" % m.status())
    m.num(":SX96,E#")
    check(m.goto(-14.9, 20) == "0" and m.settled(), "goto")
    m.wait(2)
    check(m.tracking() and m.error() == 0 and m.side() == "east", "east side before the meridian: status %s" % m.status())
@case(12, "pause at home: the first goto of the night, from home, does not wait")
def first_goto_no_pause(m):
    m.client()
    m.num(":SX98,1#")
    m.wait(1)
    check(m.goto(40, 20) == "0", "goto refused")
    check(m.until(lambda: not m.slewing(), 200) and abs(m.ha() - 40) < 1, "not at the target, status %s" % m.status())

# ---- 13. settings of Config.h --------------------------------------------------------------------------------------------
@case(13, "a move by hand may last more than 30 s")
def move_time(m):
    m.client()
    m.place(30, 20)
    m.send(":RC#:Mn#")
    m.wait(60)
    a, b = m.rates()
    check(abs(b) > 50, "the move stopped")
    m.wait(70)
    still(m, "after 2 minutes", 3, True)
@case(13, "a sync does not change the side of the mount")
def sync_keeps_side(m):
    m.client()
    m.place(5, 20)
    m.num(":SX96,W#")
    m.sync(-3, 20)
    m.wait(1)
    check(m.side() == "east" and abs(m.ha() + 3) < 0.5, "side %s, hour angle %.2f" % (m.side(), m.ha()))
@case(13, "at home and not parked, unpark does not bring back an old park position")
def unpark_strict(m):
    park_here(m)
    m.send(":hF#")
    m.wait(1)
    check(m.num(":hR#") == "0", "unpark accepted")
    check("H" in m.status(), "not at home any more: %s" % m.status())
    m.num(":Te#")
    m.wait(1)
    check(m.tracking(), "tracking refused")
@case(13, "a full PEC table does not damage the objects of the user library")
def pec_and_library(m):
    m.client()
    m.num(":Lo0#")
    m.num(":Sr05:35:17#")
    m.num(":Sd-05*23:28#")
    check(m.num(":LWOrion,DN#") == "1", "object refused")
    n = int(m.ask(":GXE8#"))
    for i in range(700, n): m.send(":WR%d,%d#" % (i, 5 + i % 7))
    m.send(":$QZ!#")
    m.wait(20)
    m.num(":Lo0#")
    o = m.ask(":LR#")
    check(o.startswith("Orion,DN,05:35:1") and "-05*23" in o, "the object is now %r" % o)
    m.power_cut()
    m.power_on(60)
    check(int(m.ask(":VR%d#" % (n - 1))) == 5 + (n - 1) % 7, "PEC table not kept")
@case(13, "Power kit: RA limits at 180 degrees, tracking goes on past the meridian and stops 15 degrees after it", "flange", guard=True)
def flange_meridian(m):
    m.client()
    check(m.ask(":GXEe#") == "-180" and m.ask(":GXEw#") == "180", "RA limits %s %s" % (m.ask(":GXEe#"), m.ask(":GXEw#")))
    m.place(-0.1, 20)
    m.wait(100)
    check(m.tracking() and m.side() == "west" and 0.2 < m.ha() < 0.5 and m.error() == 0, "at the meridian: status %s, hour angle %.2f" % (m.status(), m.ha()))
    m.sync(14.9, 20)
    m.wait(60)
    check(not m.tracking() and m.error() == 7 and 14.9 < m.ha() < 15.2, "status %s at %.2f" % (m.status(), m.ha()))
@case(13, "Power kit: gotos on both sides", "flange", guard=True)
def flange_gotos(m):
    m.client()
    m.place(-30, 20)
    for ha, side in ((100, "east"), (-100, "west"), (30, "east")): check(m.goto(ha, 60) == "0" and m.settled() and m.side() == side and m.tracking(), "goto to %d: side %s, status %s" % (ha, m.side(), m.status()))

def slew_speed(m):
    """the speed of a goto, in degrees per second, by the clock of the mount"""
    m.client()
    m.place(-10, 0)
    check(m.goto(-80, 60) == "0", "goto refused")
    m.wait(15)
    a = m.rates(5)
    check(m.settled(), "goto without end")
    return [abs(x)/3600 for x in a]
def speed_is(m, wanted):
    a = slew_speed(m)
    check(abs(max(a) - wanted) < 0.02, "a goto turns at %.3f and %.3f degrees per second" % tuple(a))
@case(13, "a v2.0 makes its gotos at 1.33 degrees per second. An older mount keeps its 2 degrees until :SX93,3#")
def speed_v20(m):
    speed_is(m, 1.33)
    m.send(":SX93,2#")                                         # 2 degrees: what a mount flashed before 2027 has in its memory
    m.wait(12)
    m.power_cut()
    m.power_on(60)
    check(m.ask(":GX97#") == "2.0", "the memory: %s" % m.ask(":GX97#"))
    m.send(":SX93,3#")
    m.wait(1)
    check(m.ask(":GX97#") == "1.3", "after :SX93,3#: %s" % m.ask(":GX97#"))
@case(13, "a HEMY v2.1 makes its gotos at 1.25 degrees per second in StealthChop, on both boards", "link")
def speed_v21(m): speed_is(m, 1.25)

# ---- 15. HEMY v2.1: the Polar Base on the second USB port (HEMY_V21) ------------------------------------------------
class Wire:
    """one end of a serial line: the program on the second USB port, or the base"""
    def __init__(self, m, name):
        self.s = socket.create_connection(("127.0.0.1", m.port[name]), 5)
        self.s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        self.got = b""
        self.base = name == "Serial7"
        self.signs = []                                        # what the mount says of itself to the base, every 20 ms: 1 = it stands or tracks, 2 = it moves
        time.sleep(0.03)
    def send(self, b): self.s.sendall(b)
    def read(self, n=1 << 20, quiet=0.15):
        """what has come: until n bytes are there, or nothing more comes for the time quiet (true time)"""
        self.s.settimeout(quiet)
        heard = time.monotonic()
        try:
            while len(self.got) < n and time.monotonic() - heard < quiet and (b := self.s.recv(4096)):
                if self.base: self.signs += [c for c in b if c in (1, 2)]; b = bytes(c for c in b if c not in (1, 2))
                if b: heard = time.monotonic()
                self.got += b
        except socket.timeout: pass
        r, self.got = self.got, b""
        return r
    def close(self): self.s.close()
LINK = ["--usb2", "-1", "--base", "-1"]
def link(item_text, speed=1, *options):
    def add(f):
        def go(m):
            m.set_speed(speed)
            base, pc = Wire(m, "Serial7"), Wire(m, "Serial9")
            m.wait(0.1)
            base.read(quiet=0.05)                              # the two empty lines of the start
            f(m, pc, base)
            for w in (pc, base): w.close()
        go.__name__ = f.__name__
        go.options = LINK + list(options)
        CASES.append(dict(name=f.__name__, item=15, what=item_text, variant="link", guard=True, run=go))
        return f
    return add
FRAME = b"<Idle|MPos:300.00,-1500.00,0.00|V:2.4.0|>\r\nok\r\n"
@link("the second USB port and the base: every byte arrives, both ways at once")
def link_bytes(m, pc, base):
    down = bytes(3 + i % 253 for i in range(3000))             # 1 and 2 are the signs of the mount itself
    up = bytes(255 - i % 255 for i in range(3000))
    pc.send(down)
    base.send(up)
    a, b = base.read(len(down), 1), pc.read(len(up), 1)
    check(a == down, "computer to base: %d of %d bytes, or changed" % (len(a), len(down)))
    check(b == up, "base to computer: %d of %d bytes, or changed" % (len(b), len(up)))
    p = m.pos()
    check(p["link_lost"] == 0 and p["link_waits"] == 0, "lost %d, waits %d" % (p["link_lost"], p["link_waits"]))
@link("a question of KStars to the base has its answer within 30 ms (half of them at least: this Mac is in the measure), also during a slew")
def link_answer(m, pc, base):
    m.client()
    for slew in (False, True):
        if slew: check(m.goto(-30, 20) == "0", "goto refused")
        times = []
        for _ in range(20):
            t = m.now()
            pc.send(b"?\n")
            check(base.read(2, 1) == b"?\n", "the question did not arrive")
            base.send(FRAME)
            check(pc.read(len(FRAME), 1) == FRAME, "wrong answer")
            times.append(m.now() - t)
        check(sorted(times)[10] < 0.030, "%.0f ms%s" % (sorted(times)[10]*1000, " during the slew" if slew else ""))
@link("the busiest link disturbs neither the tracking nor a goto, and loses nothing", 8, "--no-i2c-time")   # the waits of the I2C bus are sleeps of this Mac: too long when it is busy
def link_motors(m, pc, base):
    m.client()
    m.place(-30, 20)
    m.wait(3)
    a = m.pos()
    base.send(b"x"*60000)                                      # 5 s of a full line, both ways
    pc.send(b"y"*60000)
    m.wait(5)
    b = m.pos()
    drift = (b["axis1"]["deg"] - a["axis1"]["deg"])*3600 - SIDEREAL*(b["t"] - a["t"])
    check(abs(drift) < 0.5, "tracking wrong by %.2f arcsec" % drift)
    check(m.goto(-32, 24) == "0", "goto refused")
    base.send(b"x"*60000)
    pc.send(b"y"*60000)
    check(m.settled(60), "goto without end")
    m.wait(1)
    p = m.pos()
    check(m.tracking() and m.error() == 0 and abs(m.ha() + 32) < 0.1 and abs(m.dec() - 24) < 0.01, "goto ended at %.3f %.3f, status %s" % (m.ha(), m.dec(), m.status()))
    check(p["axis1"]["lost"] == p["axis2"]["lost"] == 0, "steps lost")
    check(p["link_waits"] == 0 and p["link_lost"] == 0, "the relay made the mount wait %d times, %d bytes lost" % (p["link_waits"], p["link_lost"]))
@link("base off or unplugged: the mount works, the program on the second port reads nothing")
def link_no_base(m, pc, base):
    base.close()
    pc.send(b"?\n"*200)
    m.wait(1)
    check(m.ask(":GVP#") == "On-Step" and pc.read() == b"", "the mount or the second port")
    m.client()
    m.place(-30, 20)
    still(m, "with a dead base", 1, True)
    check(m.pos()["link_waits"] == 0, "the relay waited")
    back = Wire(m, "Serial7")                                  # plugged in again: it works at once
    pc.send(b"?\n")
    check(back.read(2, 1) == b"?\n", "no question after the base came back")
    back.send(FRAME)
    check(pc.read(len(FRAME), 1) == FRAME, "no answer after the base came back")
    back.close()
@link("the zeros of a base that is switched off and on do not reach the computer")
def link_break(m, pc, base):
    pc.send(b"?\n")
    base.read(2, 1)
    base.send(b"\0\0" + FRAME[:20] + b"\0" + FRAME[20:])
    check(pc.read(len(FRAME), 1) == FRAME, "zeros in the answer")
@link("nobody reads the second port: the mount never waits, and no old answer comes out later")
def link_closed(m, pc, base):
    pc.send(b"?\n")
    base.read(2, 1)
    pc.close()
    m.wait(0.2)
    base.send(b"--- HEMY polar base light ready ---\r\n"*400)
    m.wait(3)
    check(m.pos()["link_waits"] == 0, "the relay waited %d times" % m.pos()["link_waits"])
    pc = Wire(m, "Serial9")
    m.wait(0.1)
    old = pc.read()
    check(old == b"", "old text: %r" % old[:60])
    m.control("usb2 stop")                                     # open, but the program does not read
    pc.send(b"?\n")
    for _ in range(40):
        base.send(FRAME*4)
        m.wait(0.05)
    check(m.pos()["link_waits"] == 0, "the relay waited for a program that does not read")
    m.control("usb2 go")
    pc.close()
@link("a program that opens the port without DTR gets its answers, too")
def link_no_dtr(m, pc, base):
    m.control("usb2 nodtr")
    m.wait(0.1)
    base.send(b"boot text\r\n")
    check(pc.read() == b"", "text before the first question")
    pc.send(b"?\n")
    check(base.read(2, 1) == b"?\n", "the question did not arrive")
    base.send(FRAME)
    check(pc.read(len(FRAME), 1) == FRAME, "no answer")
@link("wrong port: the orders of the base sent to the mount move nothing, and the mount still answers")
def link_wrong_port_base(m, pc, base):
    m.client()
    a = m.axes()
    m.send("?\n$I\n$E?\n$J=G91X300Y-300F2000\n!\nCX1000\n$BASE=gap,17.7,middle\n")
    m.wait(3)
    b = m.axes()
    check(abs(a[0] - b[0]) < 1e-6 and abs(a[1] - b[1]) < 1e-6, "an axis moved")
    m.send("#")                                                # OnStepX takes all this text as the beginning of the next command: that one is lost
    m.wait(0.5)
    m.usb.settimeout(0.2)
    try: m.usb.recv(100)
    except socket.timeout: pass
    check(m.ask(":GVP#") == "On-Step", "the mount does not answer any more")
    check(base.read() == b"", "the base got something")
@link("wrong port: the orders of the mount sent to the second port go to the base only, the mount does not obey")
def link_wrong_port_mount(m, pc, base):
    m.client()
    m.place(-30, 20)
    pc.send(b":Q#:Td#:hP#:GVP#")
    check(base.read(16, 1) == b":Q#:Td#:hP#:GVP#", "not all of it arrived")
    m.wait(1)
    check(m.tracking() and pc.read() == b"", "the mount obeyed")
@link("the mount restarts: the link works again after it, with the same settings")
def link_restart(m, pc, base):
    m.power_cut()
    m.power_on(60)
    base2, pc2 = Wire(m, "Serial7"), Wire(m, "Serial9")
    m.wait(0.1)
    base2.read(quiet=0.05)
    pc2.send(b"?\n")
    check(base2.read(2, 1) == b"?\n", "no question after the restart")
    base2.send(FRAME)
    check(pc2.read(len(FRAME), 1) == FRAME, "no answer after the restart")
def base_signs(m, base):
    """what the mount says of itself to the base, in 2 s: the signs, each one every 20 ms"""
    base.read(quiet=0.05)
    base.signs.clear()
    t = m.now()
    m.wait(2)
    base.read(quiet=0.05)
    n, s = len(base.signs)/(m.now() - t), set(base.signs)
    check(40 < n < 60, "%.0f signs a second" % n)
    return s
@link("the base is told every 20 ms that the mount is there, and when it moves: goto, arrows, home, park. Tracking and guiding pulses are no move", 1, "--home-sensors")
def link_signs(m, pc, base):
    m.client()
    m.control("mech 20 -15")
    m.send(":hF#")
    m.wait(1)
    m.num(":Te#")
    check(base_signs(m, base) == {1}, "tracking: %s" % set(base.signs))
    def until_end(order):
        m.send(order)
        m.wait(0.3)
        check(base_signs(m, base) == {2}, "%s: %s" % (order, set(base.signs)))
        m.set_speed(20)
        check(m.settled(), "%s without end" % order)
        m.set_speed(1)
        m.wait(1)
        check(base_signs(m, base) == {1}, "after %s: %s" % (order, set(base.signs)))
    until_end(":hC#")
    m.place(-30, 20)
    check(m.goto(-60, 45) == "0", "goto refused")
    m.wait(0.1)
    check(base_signs(m, base) == {2}, "goto: %s" % set(base.signs))
    m.set_speed(20)
    check(m.settled(), "goto without end")
    m.set_speed(1)
    m.wait(0.2)
    check(base_signs(m, base) == {1}, "after the goto: %s" % set(base.signs))
    m.send(":Mge1500#")
    check(base_signs(m, base) == {1}, "a guiding pulse: %s" % set(base.signs))
    m.send(":RS#:Me#")
    m.wait(0.1)
    check(base_signs(m, base) == {2}, "the arrows: %s" % set(base.signs))
    m.send(":Q#")
    m.wait(6)
    check(base_signs(m, base) == {1}, "after the arrows: %s" % set(base.signs))
    until_end(":hP#")
def link_homing(m):
    """the sensors of the Homing kit on their new pads, H1 pins 5 and 6"""
    m.client()
    m.control("mech 20 -15")
    m.send(":hF#")
    m.wait(1)
    m.num(":Te#")
    m.send(":hC#")
    m.wait(2)
    check(m.slewing(), "no homing, status %s" % m.status())
    check(m.settled(400), "homing without end")
    m.wait(2)
    a, b = m.axes()
    check(abs(a) < 0.3 and abs(b) < 0.3, "ended %.2f and %.2f degrees from the sensors" % (a, b))
link_homing.options = LINK + ["--home-sensors"]
case(15, "HEMY v2.1: the homing uses the sensors on their new pins, 30 and 31", "link", guard=True)(link_homing)


# ---- 17. HEMY v2.1 with the board FYSETC ERB V2.0 ----------------------------------------------------------------------
def erb(text, *options, variant="erb"):
    def add(f):
        f.options = LINK + list(options)
        case(17, "ERB: " + text, variant)(f)
        return f
    return add
def tmc(m, axis, what): check(m.control("tmc %d %s" % (axis, what)) == "ok", "test setup")
def standing(m, seconds=1):
    a = m.axes()
    m.wait(seconds)
    b = m.axes()
    return abs(a[0] - b[0]) < 1e-5 and abs(a[1] - b[1]) < 1e-5
def braked(m, text):
    p = m.pos()
    check(not p["axis1"]["enabled"] and not p["axis2"]["enabled"] and not p["brake_open"], "%s: motors on, or brake open" % text)
    check(p["falls"] == 0, "%s: the brake was open without the motor" % text)
@erb("the brake is closed at the start, opens after the motor holds, and closes before the motor lets go")
def erb_brake(m):
    m.set_speed(1)                                             # true speed: faster, the pauses of the brake are as inexact as the sleeps of this Mac
    m.client()
    braked(m, "at the start")
    t = m.now()
    check(m.num(":Te#") == "1", "tracking refused")
    check(m.now() - t < 0.05, "the answer comes after %.0f ms: KStars waits for 100" % ((m.now() - t)*1000))
    m.wait(1)
    p = m.pos()
    check(p["brake_open"] and p["axis1"]["enabled"] and 45 <= p["brake_ms"] - p["motor_ms"] < 80, "the brake opened %.0f ms after the motor was on" % (p["brake_ms"] - p["motor_ms"]))
    m.send(":hF#")
    m.wait(1)
    p = m.pos()
    braked(m, "after Home (Reset)")
    check(145 <= p["motor_ms"] - p["brake_ms"] < 250, "the motor went off %.0f ms after the brake" % (p["motor_ms"] - p["brake_ms"]))
    m.num(":Te#")
    m.wait(1)
    m.num(":hF#:Te#:hF#")                                      # off, on, off in one breath
    m.wait(1)
    p = m.pos()
    braked(m, "off, on, off")
    check(145 <= p["motor_ms"] - p["brake_ms"] < 250, "off, on, off: the motor went off %.0f ms after the brake" % (p["motor_ms"] - p["brake_ms"]))
    m.num(":Te#")                                              # a move that starts together with the motor waits for the brake, too
    m.send(":Mw#")
    m.wait(2)
    m.send(":Q#")
    m.wait(1)
    check(m.pos()["dragged"] == 0 and abs(m.axes()[0]) > 0.0001, "%d steps against the brake" % m.pos()["dragged"])
    m.num(":Td#")
    m.send(":hF#")
    m.wait(1)
    m.set_speed(60)
    m.place(-30, 20)
    check(m.goto(-60, 40) == "0" and m.settled(), "goto")
    check(m.num(":hP#") == "1" and m.until(lambda: "P" in m.status(), 300), "park, status %s" % m.status())
    m.wait(2)
    braked(m, "parked")
    check(m.pos()["dragged"] == 0, "%d steps against the brake" % m.pos()["dragged"])
@erb("short dip of the 12 V: a driver without its settings turns eight times too fast. The mount stops, closes the brake and says error 1; tracking works again after it")
def erb_dip(m):
    m.client()
    for axis in (1, 2):
        m.place(-30, 20)
        tmc(m, axis, "dip")
        check(m.until(lambda: not m.pos()["axis1"]["enabled"], 3, 0.1), "axis %d: the motors are still on after 3 s" % axis)
        braked(m, "axis %d" % axis)
        check(m.error() == 1, "axis %d: status %s, error 1 expected" % (axis, m.status()))
        m.wait(6)
        check(m.error() != 1 and m.pos()["axis%d" % axis]["microsteps"] == 64, "axis %d: the driver did not get its settings back" % axis)
        m.send(":hF#")
        m.wait(1)
        m.place(-30, 20)
        still(m, "after the dip", 1, True)
@erb("dip of the 12 V during a goto: the same")
def erb_dip_goto(m):
    m.client()
    m.place(-30, 20)
    check(m.goto(-90, 60) == "0", "goto refused")
    m.wait(8)
    check(m.slewing(), "test setup: no slew")
    tmc(m, 2, "dip")
    check(m.until(lambda: not m.pos()["axis1"]["enabled"], 12, 0.2), "the motors are still on after 12 s")
    braked(m, "after the slew")
    check(standing(m), "it still turns")
@erb("a driver that never answers (no 12 V, broken wire): error 1, no motor starts")
def erb_mute(m):
    m.client()
    for axis in (1, 2): tmc(m, axis, "mute")
    m.wait(4)
    check(m.error() == 1, "status %s, error 1 expected" % m.status())
    m.num(":Te#")
    m.wait(2)
    braked(m, "tracking asked")
    check(m.goto(40, 20) != "0", "goto accepted")
    for axis in (1, 2): tmc(m, axis, "talk")
    m.wait(5)
    check(m.error() != 1, "still an error after the drivers came back: %s" % m.status())
    m.place(-30, 20)
    still(m, "after the drivers came back", 1, True)
@erb("one lost answer of a driver does not stop the night")
def erb_lost_answer(m):
    m.client()
    m.place(-30, 20)
    for axis in (1, 2):
        tmc(m, axis, "mute")
        m.wait(0.5)
        tmc(m, axis, "talk")
        m.wait(3)
        check(m.tracking() and m.error() == 0, "axis %d: status %s" % (axis, m.status()))
    still(m, "after two lost answers", 1, True)
@erb("motor too hot, short circuit, or the error wire of the driver: stop, brake closed, error 1. A warning of heat alone changes nothing")
def erb_driver_error(m):
    m.client()
    for what in ("ot", "s2ga", "error"):
        m.place(-30, 20)
        tmc(m, 1, "otpw")
        m.wait(3)
        check(m.tracking() and m.error() == 0, "a warning stops the mount: %s" % m.status())
        tmc(m, 1, what)
        check(m.until(lambda: not m.pos()["axis1"]["enabled"] and not m.pos()["axis2"]["enabled"], 5, 0.1), "%s: the motors are still on after 5 s" % what)
        braked(m, what)
        check(m.error() == 1, "%s: status %s" % (what, m.status()))
        check(m.num(":Te#") == "0", "%s: tracking accepted with the fault still there" % what)
        tmc(m, 1, "clear")
        m.wait(5)
        m.send(":hF#")
        m.wait(1)
def cut(m, what):                                              # the driver of RA cuts its motor. How long is the brake still open?
    t = m.now()
    tmc(m, 1, "error")
    while m.pos()["brake_open"] and m.now() - t < 4: time.sleep(0.004)
    check(m.now() - t < 0.25, "%s: the brake closes %.2f s after the driver has cut the motor" % (what, m.now() - t))
@erb("the driver of RA cuts its motor by itself: the brake closes at once, in tracking, in a goto and in a move. It does not open again before the fault is gone")
def erb_cut(m):
    m.set_speed(1)
    for what in ("tracking", "goto", "move"):
        m.client()
        m.place(-30, 20)
        if what == "goto": check(m.goto(-90, 60) == "0", "goto refused")
        if what == "move": m.send(":RS#:Mw#")
        if what != "tracking":
            m.wait(5)
            a = m.axes()[0]
            m.wait(0.3)
            check(abs(m.axes()[0] - a) > 0.15, "test setup: no %s" % what)   # :RS# is half of the speed of a goto
        cut(m, what)
        check(m.until(lambda: not m.pos()["axis1"]["enabled"] and not m.pos()["axis2"]["enabled"], 5, 0.1), "%s: the motors are still on" % what)
        braked(m, what)
        for _ in range(3):
            check(m.num(":Te#") == "0", "tracking accepted")
            for _ in range(60):
                check(not m.pos()["brake_open"], "%s: :Te# opens the brake of a motor without current" % what)
                time.sleep(0.004)
        tmc(m, 1, "clear")
        check(m.until(lambda: m.error() != 1, 8, 0.2), "the error stays")
        m.send(":hF#")
        m.wait(1)
@erb("an order to a driver gets lost when the microsteps change, at the start or at the end of a goto: it is sent again, and the position is right")
def erb_lost_order(m):
    m.client()
    usual = None
    for axis in (1, 2):
        for number in (0, 1, 2):                               # none, the one to 4 microsteps, the one back to 64
            m.place(-30, 20)
            m.wait(1)
            a, h, d = m.axes(), m.ha(), m.dec()
            if number: tmc(m, axis, "dropchop %d" % number)
            check(m.goto(-60, 45) == "0" and m.settled(), "goto")
            m.wait(3)
            b = m.axes()
            now = abs(b[0] - a[0]) - abs(m.ha() - h), abs(b[1] - a[1]) - abs(m.dec() - d)
            if usual is None: usual = now                      # the refraction, and the tracking meanwhile
            wrong = max(abs(now[0] - usual[0]), abs(now[1] - usual[1]))
            check(m.error() == 0 and m.tracking() and wrong < 0.005, "axis %d, order %d: %.3f degrees wrong, status %s" % (axis, number, wrong, m.status()))
@erb("dip of the 12 V while both counters could be at 0: it is seen")
def erb_dip_zero(m):
    m.client()
    m.num(":Te#")
    m.wait(2)
    tmc(m, 1, "error")
    m.wait(3)
    tmc(m, 1, "clear")
    m.wait(6)
    m.send(":hF#")
    m.wait(1)
    m.place(-30, 20)
    m.send(":RS#:Mw#")
    m.wait(3)
    m.send(":Qw#")
    m.wait(4)
    for _ in range(150):                                       # each slow move is some orders more
        if m.control("tmc 1 dipzero") == "ok":
            check(m.until(lambda: m.error() == 1, 3, 0.1), "nobody has seen it")
            break
        m.send(":RC#:Mw#")
        m.wait(0.6)
        m.send(":Qw#")
        m.wait(1)
@erb("the direction of a motor is changed by a command, only with the motors off, and stays after a power cut")
def erb_direction(m):
    def way():                                                 # sign of both axes for west and north
        m.place(-30, 20)
        a = m.axes()
        m.send(":RC#:Mw#:Mn#")
        m.wait(3)
        m.send(":Q#")
        m.wait(1)
        b = m.axes()
        return b[0] > a[0], b[1] > a[1]
    m.client()
    check(m.ask(":XR#") == "0,0", "at the start: %r" % m.ask(":XR#"))
    was = way()
    check(m.num(":XR1,1#") == "0" and m.ask(":XR#") == "0,0", "changed with the motors on")
    for axis, want, turns in ((1, "1,0", (not was[0], was[1])), (2, "1,1", (not was[0], not was[1]))):
        m.send(":hF#")
        m.wait(1)
        check(m.num(":XR%d,1#" % axis) == "1" and m.ask(":XR#") == want, "axis %d refused" % axis)
        now = way()
        check(now == turns, "axis %d: the motors turn %s, %s expected" % (axis, now, turns))
    m.send(":hF#")
    m.saved()
    m.power_cut()
    m.power_on(60)
    m.client()
    check(m.ask(":XR#") == "1,1" and way() == (not was[0], not was[1]), "forgotten after the power cut: %s" % m.ask(":XR#"))
    m.send(":hF#")
    m.wait(1)
    check(m.num(":XR1,0#") == "1" and m.num(":XR2,0#") == "1" and way() == was, "not back to the start")
    m.send(":hF#")
    m.wait(1)
    m.num(":St-33*00:00#")                                     # south of the equator RA turns the other way by itself
    m.send(":hF#")
    m.wait(1)
    south = way()
    check(south[0] != was[0], "RA in the south: %s" % (south,))
    m.send(":hF#")
    m.wait(1)
    check(m.num(":XR1,1#") == "1" and way()[0] != south[0], "RA in the south, turned round")
    for bad in (":XR3,1#", ":XR1,2#", ":XR1#"): check(m.num(bad) == "0", bad + " accepted")
@erb("the wire of a driver may be high or low before its answer")
def erb_wire(m):
    m.client()
    m.place(-30, 20)
    for axis in (1, 2): tmc(m, axis, "high")
    m.wait(5)
    check(m.tracking() and m.error() == 0 and m.pos()["bad"] == 0, "status %s, %d bad messages" % (m.status(), m.pos()["bad"]))
@erb("the web page drives the Polar Base through the mount: state, position, orders, and the stop goes also while the computer has the base")
def erb_page_base(m):
    m.set_speed(1)
    base = Wire(m, "Serial7")
    m.wait(0.1)
    base.read(quiet=0.05)
    check(m.ask(":XBS#").startswith("-1,0,0,"), "without a base: %r" % m.ask(":XBS#"))
    state = "<BASE|base:light|az:1.25|" + "0123456789"*50 + "|end#|>"
    seen = b""
    for _ in range(12):
        m.ask(":XBS#")
        seen += base.read(quiet=0.12)
        if b"$BASE?" in seen: break
    check(b"?\n$BASE?\n" in seen, "the mount does not ask the base: %r" % seen)
    base.send(b"<Idle|MPos:300.00,-1500.00,0.00|V:3.0.0|>\r\nok\r\n" + state.encode() + b"\r\n")
    m.wait(0.3)
    age, busy, length, short = m.ask(":XBS#").split(",")
    check(int(age) < 10 and busy == "0" and int(length) == len(state), "state %s,%s,%s" % (age, busy, length))
    text = ""
    for i in range(12):
        part = m.ask(":XBR%d#" % i)
        text += part
        if len(part) < 60: break
    check(text == state.replace("#", " "), "the state is not whole: %d of %d letters" % (len(text), len(state)))
    check(m.ask(":XBP#").startswith("<Idle|MPos:300.00,-1500.00,0.00|"), "position")
    base.read(quiet=0.05)
    check(m.num(":XBT$R=5.0,0#") == "1" and b"$R=5.0,0\n" in base.read(quiet=0.2), "an order")
    base.send(b"error: not aligned\r\n")
    m.wait(0.2)
    check(m.ask(":XBS#").split(",")[3] == "error: not aligned", "the answer: %r" % m.ask(":XBS#"))
    pc = Wire(m, "Serial9")
    m.wait(0.2)
    base.read(quiet=0.05)
    check(m.num(":XBT$R=5.0,0#") == "0", "an order while the computer has the base")
    check(m.ask(":XBS#").split(",")[1] == "1", "the page does not see the computer")
    check(m.num(":XBT!#") == "1" and base.read(quiet=0.3) == b"\n!\n", "the stop, or something else with it")
    pc.close()
    base.close()
@erb("the longest order of the page fits, and an order with nothing in it is refused", *[])
def erb_page_limits(m):
    base = Wire(m, "Serial7")
    m.wait(0.1)
    base.read(quiet=0.05)
    check(m.num(":XBT#") == "0", "an empty order")
    check(m.num(":XBT$BASE=gap,17.7,middle#") == "1" and base.read(quiet=0.3).endswith(b"$BASE=gap,17.7,middle\n"), "a long order")
    base.close()
@erb("homing with the two sensors of the board, inputs 24 and 25", "--home-sensors")
def erb_homing(m): link_homing(m)
@erb("StallGuard: a motor that is about to stall stops a fast move and says error 1. In RA the brake closes at once. Tracking and slow moves never trigger it", variant="stall")
def erb_stall(m):
    m.client()
    for axis in (1, 2):
        tmc(m, axis, "load 20")                                # already below twice the threshold: nothing may happen in slow moves
        m.place(-30, 20)
        m.wait(5)
        m.send(":RC#:Mn#:Mw#")
        m.wait(5)
        m.send(":Q#")
        m.wait(2)
        check(m.tracking() and m.error() == 0, "axis %d: a slow move triggers it, %s" % (axis, m.status()))
        tmc(m, axis, "load 300")
        check(m.goto(-60, 45) == "0" and m.settled() and m.error() == 0, "axis %d: a free goto does not arrive, %s" % (axis, m.status()))
        load = m.ask(":GXU%dS#" % axis)
        check(load == "300,0", "axis %d: load %s" % (axis, load))
        check(m.goto(-20, 10) == "0", "goto refused")
        m.wait(8)
        m.set_speed(5)
        tmc(m, axis, "load 90")
        a = m.axes()[axis - 1]
        # a motor that stalls no longer holds the telescope: RA gets its brake at once, without waiting for the end of the braking
        check(axis == 2 or m.until(lambda: not m.pos()["brake_open"], 0.5, 0.02), "RA stalls and the brake stays open, %s" % m.status())
        check(m.until(lambda: not m.pos()["axis1"]["enabled"] and not m.pos()["axis2"]["enabled"], 8, 0.05), "axis %d: the motors are still on, %s" % (axis, m.status()))
        m.set_speed(60)
        way = abs(m.axes()[axis - 1] - a)
        braked(m, "axis %d" % axis)
        check(m.error() == 1 and way < (0.5 if axis == 1 else 3), "axis %d: stopped after %.1f degrees, %s" % (axis, way, m.status()))
        load = m.ask(":GXU%dS#" % axis)
        check(load.endswith(",1"), "axis %d: the reason %s" % (axis, load))
        tmc(m, axis, "load 300")
        m.wait(5)
        m.send(":hF#")
        m.wait(1)

@erb("gotos at 1.25 degrees per second")
def erb_speed(m): speed_is(m, 1.25)
@erb("as the board is delivered, StallGuard only measures: the lowest load is kept, and nothing stops a goto")
def erb_stall_measures(m):
    m.client()
    for axis in (1, 2):
        m.ask(":GXU%dS#" % axis)
        m.place(-30, 20)
        check(m.goto(-60, 45) == "0", "goto refused")
        m.wait(8)
        tmc(m, axis, "load 0")
        m.wait(2)
        tmc(m, axis, "load 300")
        check(m.settled() and m.tracking() and m.error() == 0, "axis %d: the goto was stopped, %s" % (axis, m.status()))
        load = m.ask(":GXU%dS#" % axis)
        check(load == "0,0", "axis %d: load %s" % (axis, load))

# ---- 16. guard of the homing: sensors swapped, unplugged, dead, or the wrong setting --------------------------------------
def sensor_pin(m, pin): return {30: 24, 31: 25}.get(pin, pin) if m.erb else pin   # the two inputs of the ERB
LIMIT = 31.5                                                   # degrees: HEMY_HOME_SEARCH_LIMIT and the braking
def homing_run(m, reset=True, during=None):
    """Home (Reset) if wanted, then Find Home. Returns the largest way of each axis from its start, whether both turned
    together, and the first one that turned"""
    if reset:
        m.send(":hF#")
        m.wait(1)
        check(m.num(":Te#") == "1", "tracking refused")
    start = last = m.axes()
    way, together, first = [0.0, 0.0], 0, None
    m.send(":hC#")
    m.wait(0.5)
    check("h" in m.status(), "the homing did not start: status %s" % m.status())
    for n in range(1200):
        a = m.axes()
        way = [max(way[i], abs(a[i] - start[i])) for i in (0, 1)]
        turns = [abs(a[i] - last[i]) > 0.01 for i in (0, 1)]
        if n > 1 and all(turns): together += 1
        if first is None and any(turns): first = "RA" if turns[0] else "DEC"
        last = a
        if during: during(m, a)
        if "h" not in m.status(): break
        m.wait(0.5)
    else: raise Failed("homing without end")
    m.wait(3)
    still(m, "after the homing")
    if os.environ.get("WAYS"): print("      way RA %5.1f DEC %5.1f, %s" % (*way, m.status()), flush=True)
    return way, together > 1, first                            # one step of 0.5 s can see the end of RA and the start of DEC
def not_home(m, text):
    s = m.status()
    check("H" not in s and ord(s[-1]) - 48 == 3, "%s: status %s, error 3 and not at home expected" % (text, s))
    check(m.goto(40, 60) != "0", "%s: goto after a failed homing" % text)
    a = m.axes()
    m.send(":hC#")                                             # and a second click does not go on
    m.wait(3)
    b = m.axes()
    check(abs(a[0] - b[0]) < 0.01 and abs(a[1] - b[1]) < 0.01, "%s: it turns again without Home (Reset)" % text)
def at_home(m, text):
    s, (a, b) = m.status(), m.axes()
    check("H" in s and m.error() == 0 and abs(a) < 0.05 and abs(b) < 0.05, "%s: status %s, axes %.3f and %.3f from home" % (text, s, a, b))
def guard_case(name, what, variant, places, prepare, options=(), test=None, guard=False):
    def go(m):
        m.client()
        for place in places:
            prepare(m, place)
            text = "from %g %g" % place
            way, together, first = homing_run(m)
            check(max(way) < LIMIT, "%s: RA turned by %.0f and DEC by %.0f degrees" % (text, *way))
            check(not together, "%s: both axes turned together" % text)
            (test or not_home)(m, text)
    go.__name__ = name
    go.options = list(options)
    case(16, what, variant, guard)(go)
FOUR = ((20, 15), (20, -15), (-20, 15), (-20, -15))
PLUGS = LINK + ["--home-sensors"]
def mech(m, place): m.control("mech %g %g" % place)
def pins(*values):
    def f(m, place):
        mech(m, place)
        for pin, value in values: m.control("pin %d %s" % (sensor_pin(m, pin), value))
    return f
def swapped(m, place):
    mech(m, place)
    m.control("sensors swapped")
guard_case("guard_right", "HEMY v2.1, after Home (Reset): RA goes home alone, then DEC alone", "link", FOUR, mech, PLUGS, at_home)
guard_case("guard_swapped", "HEMY v2.1, J8 and J9 swapped, after Home (Reset): RA stops after 30 degrees with an error, DEC does not start", "link", FOUR + ((110, -100), (3, -3)), swapped, PLUGS)
guard_case("guard_unplugged", "HEMY v2.1, no sensor plugged, after Home (Reset): the same", "link", FOUR + ((-100, 120),), pins((30, 0), (31, 0)), LINK)
guard_case("guard_ra_dead", "HEMY v2.1, RA sensor dead at 1, DEC sensor right, after Home (Reset): the same", "link", FOUR, pins((30, 1)), PLUGS)
guard_case("guard_dec_dead", "HEMY v2.1, DEC sensor dead at 0, RA sensor right, after Home (Reset): RA finds home, DEC stops after 30 degrees with an error", "link", FOUR, pins((31, 0)), PLUGS)
guard_case("guard_wrong_setting", "HEMY_KIT_HOMING without HEMY_V21 on a v2.1 (it reads the link of the base instead of the sensors), after Home (Reset): stops after 30 degrees with an error", "homing", FOUR, pins((2, 1), (33, 0)))
guard_case("guard_kit_swapped", "Homing kit on a v2.0, cables of the sensors swapped, after Home (Reset): the same", "homing", FOUR, swapped, ["--home-sensors"])
@case(16, "HEMY v2.1, sensors swapped, without Home (Reset): never At Home, and never more than 23 degrees past home", "link")
def guard_swapped_memory(m):
    m.client()
    # only near home and more than 6 hours from the meridian can swapped sensors agree with the memory. Equal ways are the worst case
    for ha, dec, mechanical in ((110, 70, (20, -20)), (112, 69, (22, -21)), (110, 71, (20, -19)), (-110, 70, (-20, 20)), (140, 40, (50, -50)), (85, 85, (-5, -5)), (90, 90, (0.5, -0.5))):
        m.control("sensors right")
        m.send(":hF#")
        m.wait(1)
        m.num(":Te#")
        if (ha, dec) != (90, 90): m.place(ha, dec)
        mech(m, mechanical)
        m.control("sensors swapped")
        m.wait(0.5)
        way, together, first = homing_run(m, reset=False)
        text = "at %g %g" % mechanical
        check(way[0] < abs(mechanical[0]) + (23 if abs(mechanical[0]) > 10 else LIMIT) and way[1] < 0.01, "%s: RA turned by %.1f, DEC by %.1f degrees" % (text, *way))
        not_home(m, text)
guard_swapped_memory.options = PLUGS
@case(16, "HEMY v2.1, no sensor plugged, power-up with the mount parked at home, Find Home: an error after 33 degrees at most", "link")
def guard_unplugged_at_home(m):
    m.client()
    m.num(":Te#")
    way, together, first = homing_run(m, reset=False)
    check(max(way) < 33 and not together, "RA turned by %.1f, DEC by %.1f degrees" % tuple(way))
    not_home(m, "at home")
guard_unplugged_at_home.options = LINK
@case(16, "HEMY v2.1, right sensors, far from home after Home (Reset): it stops after 30 degrees, and each new Home (Reset) brings it 25 degrees closer", "link")
def guard_far(m):
    m.client()
    mech(m, (-100, 70))
    for n in range(8):
        a = m.axes()
        way, together, first = homing_run(m)
        check(max(way) < LIMIT, "RA turned by %.0f and DEC by %.0f degrees" % tuple(way))
        if m.error() == 0: break
        b = m.axes()
        check(way[0] > 25 or way[1] > 25, "try %d: only %.0f and %.0f degrees" % (n + 1, *way))
        check(abs(b[0]) < abs(a[0]) + 0.1 and abs(b[1]) < abs(a[1]) + 0.1, "try %d: away from home" % (n + 1))
        not_home(m, "try %d" % (n + 1))
    check(3 <= n <= 6, "%d tries" % (n + 1))
    at_home(m, "after %d tries" % (n + 1))
guard_far.options = PLUGS
@case(16, "HEMY v2.1: a sensor that dies on the way home stops the axis with an error", "link")
def guard_dies(m):
    m.client()
    for pin, value, axis in ((30, 0, 0), (31, 1, 1)):          # it keeps the level that it had on the way
        for free in (30, 31): m.control("pin %d auto" % sensor_pin(m, free))
        mech(m, (-18, -18))
        def dies(m, a):
            if abs(a[axis]) < 10: m.control("pin %d %d" % (sensor_pin(m, pin), value))
        way, together, first = homing_run(m, during=dies)
        check(max(way) < LIMIT and way[axis] > 25, "RA turned by %.1f, DEC by %.1f degrees" % tuple(way))
        not_home(m, "axis %d" % (axis + 1))
guard_dies.options = PLUGS
@case(16, "HEMY v2.1: Stop during the way of RA, and during the way of DEC: nothing starts again by itself", "link")
def guard_stop(m):
    m.client()
    for leg in (0, 1):
        mech(m, (-12, -20))
        m.send(":hF#")
        m.wait(1)
        m.num(":Te#")
        m.send(":hC#")
        check(m.until(lambda: abs(m.axes()[leg] - (-12, -20)[leg]) > 4, 60), "test setup: the axis does not turn")
        m.send(":Q#")
        m.wait(4)
        a = m.axes()
        m.wait(30)
        b = m.axes()
        check(abs(a[0] - b[0]) < 0.01 and abs(a[1] - b[1]) < 0.01, "an axis turns again after the stop")
        s = m.status()
        check("h" not in s and "H" not in s and m.error() == 0, "status %s after the stop" % s)
        if leg == 0: check(abs(b[1] + 20) < 0.01, "DEC turned")
guard_stop.options = PLUGS
@case(16, "normal homing: both axes turn together, when the sensors give two levels that agree with the memory, and after a first homing", "link", guard=True)
def guard_not_longer(m):
    m.client()
    m.place(30, 40)
    mech(m, (-60, -50))                                        # two different levels
    m.wait(0.5)
    way, together, first = homing_run(m, reset=False)
    check(together, "one axis after the other from -60 -50")
    at_home(m, "from -60 -50")
    m.place(-120, 60)
    mech(m, (-30, 30))                                         # the same level, but both sensors were found before
    m.wait(0.5)
    way, together, first = homing_run(m, reset=False)
    check(together, "one axis after the other from -30 30, after a good homing")
    at_home(m, "from -30 30")
guard_not_longer.options = PLUGS
@case(16, "the first homing after a power-up, when the two sensors give the same level: one axis after the other, and it finds home", "homing")
def guard_first(m):
    m.client()
    m.place(-120, 60)
    mech(m, (-30, 30))
    m.wait(0.5)
    way, together, first = homing_run(m, reset=False)
    check(not together and first == "RA", "both axes together, or DEC first")
    at_home(m, "from -30 30")
guard_first.options = ["--home-sensors"]
def config_mixes(sources, out):
    """what the compiler says to the possible settings"""
    text = open(os.path.join(sources, "OnStepX/Config.h"), newline="").read()
    d = os.path.join(out, "config")
    shutil.rmtree(d, ignore_errors=True)
    shutil.copytree(os.path.join(sources, "OnStepX/src"), d + "/src")
    shutil.copy(os.path.join(sources, "OnStepX/Extended.config.h"), d)
    wrong = []
    def compiled(changes, dual):
        t = text
        for name, value in changes.items():
            if name.startswith("+"): t = "#define %s %s\n" % (name[1:], value) + t
            else:
                t, n = re.subn(r"(?m)^(#define %s +)\S+" % name, r"\g<1>" + value, t)
                check(n == 1, "%d lines %s in Config.h" % (n, name))
        open(d + "/Config.h", "w", newline="").write(t)
        r = subprocess.run(["clang++", "-x", "c++", "-std=gnu++17", "-w", "-E", "-dM", "-I", os.path.join(HERE, "shim"), "-I", d] + ["-DUSB_DUAL_SERIAL"]*dual + [os.path.join(d, "src/plugins/baseLink/BaseLink.cpp")], capture_output=True, text=True)
        return r.returncode, r.stderr, dict(re.findall(r"(?m)^#define (\w+) (.*?)\s*(?://.*)?$", r.stdout))
    def refused(changes, dual, words):
        code, errors, _ = compiled(changes, dual)
        if not code or words not in errors: wrong.append("%s%s: %s" % (changes, " Dual Serial" if dual else "", "compiles" if not code else errors[:200]))
    def accepted(changes, dual, **want):
        code, errors, got = compiled(changes, dual)
        bad = {k: got.get(k) for k, v in want.items() if (got.get(k) or "").split()[:1] != ([v] if v else [])}
        if code or bad: wrong.append("%s%s: %s" % (changes, " Dual Serial" if dual else "", errors[:200] or bad))
    accepted({}, False, HEMY_V21="OFF", HEMY_KIT_POWER="OFF", HEMY_KIT_HOMING="OFF", HEMY_BASE_LINK="OFF", AXIS1_SENSE_HOME="OFF", AXIS2_SENSE_HOME="OFF")
    v21 = dict(HEMY_V21="ON", HEMY_KIT_POWER="ON", HEMY_KIT_HOMING="ON", HEMY_BASE_LINK="ON", AXIS1_SENSE_HOME_PIN="30", AXIS2_SENSE_HOME_PIN="31", AXIS1_LIMIT_MIN="-180", AXIS1_LIMIT_MAX="180", HEMY_HOME_SEARCH_LIMIT="30")
    accepted({"HEMY_V21": "ON"}, True, **v21)
    accepted({"HEMY_V21": "ON", "HEMY_KIT_HOMING": "ON", "HEMY_KIT_POWER": "ON", "HEMY_KIT_QUIET": "3"}, True, **v21)
    accepted({"HEMY_KIT_HOMING": "ON", "HEMY_KIT_POWER": "ON"}, False, HEMY_BASE_LINK="OFF", AXIS1_SENSE_HOME_PIN="2", AXIS2_SENSE_HOME_PIN="33")
    refused({"HEMY_V21": "ON"}, False, "choose Tools > USB Type > Dual Serial")
    refused({}, True, "set HEMY_V21 to ON")                    # a v2.1 with its setting forgotten
    refused({"HEMY_KIT_HOMING": "ON", "HEMY_KIT_POWER": "ON"}, True, "set HEMY_V21 to ON")
    refused({"+HEMY_BASE_LINK": "ON"}, True, "remove the line HEMY_BASE_LINK")
    refused({"+HEMY_BASE_LINK": "OFF", "HEMY_V21": "ON"}, True, "remove the line HEMY_BASE_LINK")
    for value in ("1", "TRUE", "on"): refused({"HEMY_V21": value}, True, "HEMY_V21 unknown")
    refused({"HEMY_KIT_HOMING": "YES"}, False, "HEMY_KIT_HOMING unknown")
    # somebody gives the old pins to the sensors of a v2.1
    text = text.replace("#define AXIS1_SENSE_HOME_PIN       30 ", "#define AXIS1_SENSE_HOME_PIN       2  ")
    refused({"HEMY_V21": "ON"}, True, "a home sensor is on a pin of the link")
    check(not wrong, "; ".join(wrong))
CASES.append(dict(name="config_mixes", item=16, what="HEMY_V21 sets the kits, the link and the pins together, and the compiler refuses the wrong mixes with a clear message", variant=None, guard=False, run=config_mixes))


# ---- 14. Smart Web Server ------------------------------------------------------------------------------------------------
def web_ports(sources, out):
    """compiles the real CmdServer.cpp against a small imitation of the ESP libraries"""
    text = []
    for kind, mode in (("wifi", "WIFI"), ("ethernet", "ETHERNET_FIRST")):
        w = os.path.join(out, "web-" + kind)
        shutil.rmtree(w, ignore_errors=True)
        d = os.path.join(w, "src/lib", kind, "cmdServer")
        os.makedirs(d)
        for f in ("CmdServer.cpp", "CmdServer.h"): shutil.copy(os.path.join(sources, "SmartWebServer/src/lib", kind, "cmdServer", f), d)
        for f in ("src/Common.h", "src/lib/wifi/WifiManager.h", "src/lib/ethernet/EthernetManager.h", "src/lib/tasks/OnTask.h", "src/libApp/cmd/Cmd.h"):
            os.makedirs(os.path.dirname(os.path.join(w, f)), exist_ok=True)
            open(os.path.join(w, f), "w").write('#include "web_shim.h"\n')
        r = subprocess.run(["clang++", "-std=gnu++17", "-w", "-DOPERATIONAL_MODE=" + mode, "-I", os.path.join(HERE, "web"), "-I", d, os.path.join(HERE, "web/web_test.cpp"), os.path.join(d, "CmdServer.cpp"), "-o", w + "/test"], capture_output=True, text=True)
        check(r.returncode == 0, "does not compile: " + r.stderr[:300])
        r = subprocess.run([w + "/test"], capture_output=True, text=True)
        text += [l for l in r.stdout.splitlines() if not l.startswith("ok")]
    check(not text, "; ".join(text))
CASES.append(dict(name="web_two_ports", item=14, what="commands of two programs on two ports of the Smart Web Server are not mixed", variant=None, guard=False, run=web_ports))

# the web page: each test starts its own mount and its own module, in real time
sys.path.insert(0, os.path.join(HERE, "web"))
import page_tests
def web_module(sources, out):
    global MODULE
    with MODULE_LOCK:
        if sources not in MODULE: MODULE[sources] = page_tests.build(sources, out)
    return MODULE[sources]
MODULE, MODULE_LOCK = {}, threading.Lock()
def web_page(test, variant="default", *options):
    def f(sources, out):
        if not os.path.isdir(os.path.join(sources, "SmartWebServer/src/web")): raise Failed("this firmware does not have this page")
        program, b = web_module(sources, out), os.path.join(out, variant)
        port = page_tests.free_port()
        with Mount(b, "--wifi", str(port), *options, nv=b + ".fram") as m:
            m.client(); m.saved(); m.set_speed(1)
            with page_tests.Module(program, port, os.path.join(m.tmp, "module.nv")) as module:
                page = page_tests.Page(module)
                try:
                    check(page.until(lambda: page.v.get("_link") == "1" and "GU" in page.v, 15), "the module does not find the mount")
                    test(check, module, page, m)
                finally: page.close()
                check(not module.errors(), module.errors())
    return f
for _name, _test, _what in page_tests.TESTS: CASES.append(dict(name="web_" + _name, item=14, what=_what, variant=None, needs="default", guard=False, run=web_page(_test)))
# the page drives the Polar Base through both mounts that have the link: HEMY board and ERB
for _variant, _name, _test, _what in [(v, *t) for v in ("link", "erb") for t in page_tests.BASE_TESTS] + [("erb", *t) for t in page_tests.ERB_TESTS]:
    CASES.append(dict(name="web_%s%s" % ("erb_" if _variant == "erb" else "", _name), item=14, what=_what, variant=None, needs=_variant, guard=False, run=web_page(_test, _variant, "--usb2", "-1", "--base", "-1")))


# ---- build and run -------------------------------------------------------------------------------------------------------
def sources_of(ref):
    """the firmware of a git revision, in the build folder"""
    d = os.path.join(BUILD, "ref-" + re.sub(r"\W", "_", ref))
    shutil.rmtree(d, ignore_errors=True)
    top = subprocess.run(["git", "-C", HERE, "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip()
    rel = os.path.relpath(SOFTWARE, os.path.realpath(top) if os.path.realpath(top) == top else top)
    if subprocess.run(["git", "-C", top, "cat-file", "-e", ref + ":" + rel + "/OnStepX"], capture_output=True).returncode: rel = "software/v2.0"   # its place until December 2026
    tar = subprocess.run(["git", "-C", top, "archive", ref, rel + "/OnStepX", rel + "/SmartWebServer/src"], capture_output=True, check=True).stdout
    tarfile.open(fileobj=io.BytesIO(tar)).extractall(d, filter="data")
    return os.path.join(d, rel)
def has(sources, variant):
    """an old revision does not know all the settings"""
    if variant in ("erb", "stall"): return os.path.exists(os.path.join(sources, "OnStepX/src/HemyErb.h"))
    if variant != "link": return True
    return "define HEMY_V21" in (t := open(os.path.join(sources, "OnStepX/Config.h"), newline="").read()) or "define HEMY_BASE_LINK" in t
def build(sources, out, variants, jobs):
    os.makedirs(out, exist_ok=True)
    several = min(len(variants), jobs) or 1
    env = dict(os.environ, JOBS=str(max(1, jobs//several)))
    def one(v):
        r = subprocess.run([os.path.join(HERE, "build.sh"), "-o", os.path.join(out, v), "-s", os.path.join(sources, "OnStepX")] + VARIANTS[v], capture_output=True, text=True, env=env)
        if r.returncode == 0:                                  # a first start with an empty FRAM: the tests begin with the default settings in it
            with Mount(os.path.join(out, v)) as m:
                m.wait(100)
                m.saved()
                m.power_cut()
                shutil.copy(m.nv, os.path.join(out, v + ".fram"))
        return v, r
    with concurrent.futures.ThreadPoolExecutor(several) as ex:
        for v, r in ex.map(one, variants):
            if r.returncode: sys.exit("build of the variant '%s' failed:\n%s" % (v, r.stderr[-3000:]))
def run(c, sources, out):
    t = time.time()
    try:
        if c["variant"] is None: c["run"](sources, out)
        else:
            b = os.path.join(out, c["variant"])
            with Mount(b, *getattr(c["run"], "options", []), nv=b + ".fram") as m:
                c["run"](m)
        text = ""
    except Failed as e: text = str(e)
    except (OSError, ValueError, KeyError, IndexError) as e: text = "%s: %s" % (type(e).__name__, e)
    return text, time.time() - t
def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("names", nargs="*")
    a.add_argument("--compare", metavar="REF")
    a.add_argument("--list", action="store_true")
    a.add_argument("--on-erb", action="store_true", help="run the tests of the other programs on the program of the board FYSETC ERB, too")
    a.add_argument("--no-build", action="store_true", help="use the programs of the last build")
    a.add_argument("--jobs", type=int, default=max(2, (os.cpu_count() or 4) - 2), help="tests, or compilers, at the same time")
    o = a.parse_args()
    cases = [c for c in CASES if not o.names or any(n in c["name"] for n in o.names)]
    if o.on_erb:                                               # without the tests that need a GPS, a limit switch, or a mount without home sensors
        simple_home = ("home_stop", "overhead_home", "overhead_east_home", "overhead_no_pause")
        cases = [dict(c, variant="erb", name="erb/" + c["name"]) for c in cases if c["variant"] in ("default", "flange", "link") and "gps" not in c["name"] and c["name"] not in simple_home]
    if not cases: sys.exit("no test has this name, see --list")
    if o.list:
        for c in cases: print("%-26s item %-3d %-8s %s%s" % (c["name"], c["item"], c["variant"] or "web", c["what"], " (worked before too)" if c["guard"] else ""))
        return 0
    t0 = time.time()
    variants = sorted({c["variant"] or c.get("needs") for c in cases} - {None})
    sets = [("new", SOFTWARE)] + ([(o.compare, sources_of(o.compare))] if o.compare else [])
    bad = 0
    for tag, src in sets:
        out = os.path.join(BUILD, re.sub(r"\W", "_", tag))
        os.makedirs(out, exist_ok=True)
        if not o.no_build: build(src, out, [v for v in variants if has(src, v)], o.jobs)
    print("built in %.0f s" % (time.time() - t0))
    results = {}
    with concurrent.futures.ThreadPoolExecutor(o.jobs) as ex:
        jobs = {ex.submit(run, c, src, os.path.join(BUILD, re.sub(r"\W", "_", tag))): (tag, c["name"]) for tag, src in sets for c in cases if has(src, c["variant"])}
        for j in concurrent.futures.as_completed(jobs): results[jobs[j]] = j.result()
    for c in cases:
        text, dt = results["new", c["name"]]
        bad += bool(text)
        print("%s  %-24s %5.1f s  %s%s" % ("FAIL" if text else "pass", c["name"], dt, c["what"], "\n          -> " + text if text else ""))
        if o.compare and (o.compare, c["name"]) in results:
            old, dt = results[o.compare, c["name"]]
            wrong = bool(old) == c["guard"]
            bad += wrong
            print("      %s %s%s" % (o.compare, "fails, as expected: " + old if old and not wrong else "passes, as expected" if not old and not wrong else "FAILS but should pass: " + old if old else "PASSES, so this test proves nothing", ""))
    print("%d tests, %d problems, %.0f s" % (len(cases), bad, time.time() - t0))
    return 1 if bad else 0
if __name__ == "__main__": sys.exit(main())
