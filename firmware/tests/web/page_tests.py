"""The web page of the Wi-Fi module: the real web server and the real link of the Smart Web Server, compiled for this computer,
with the simulated mount at the other end of the serial line. Used by run_tests.py."""
import base64, gzip, json, os, re, shutil, socket, struct, subprocess, threading, time, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))


def build(sources, out):
    """copies what is needed, with an imitation of the ESP32 in place of its libraries"""
    src, w = os.path.join(sources, "SmartWebServer/src"), os.path.join(out, "web-module")
    shutil.rmtree(w, ignore_errors=True)
    def put(name, text):
        os.makedirs(os.path.dirname(os.path.join(w, name)), exist_ok=True)
        with open(os.path.join(w, name), "w") as f: f.write(text)
    def copy(*names):
        for n in names:
            os.makedirs(os.path.dirname(os.path.join(w, "src", n)), exist_ok=True)
            shutil.copy(os.path.join(src, n), os.path.join(w, "src", n))
    for d in ("web", "libApp/cmd"): shutil.copytree(os.path.join(src, d), os.path.join(w, "src", d))
    copy("lib/wifi/WifiManager.h", "lib/wifi/WifiManager.defaults.h", "Constants.h", "lib/Constants.h", "Config.defaults.h")
    for f in ("Config.h", "Extended.config.h"): shutil.copy(os.path.join(src, "..", f), w)
    silent = "".join("#define %s(x)\n" % m for m in ("D", "DF", "DL", "DLF", "V", "VF", "VL", "VLF"))
    put("src/Common.h", '#pragma once\n#include "esp32.h"\n#include "lib/Constants.h"\n#include "Constants.h"\n#include "../Config.h"\n#include "Config.defaults.h"\n'
        "#define SERIAL_ONSTEP Serial1\n#define SERIAL_RX 20\n#define SERIAL_TX 21\n#define LED_STATUS_PIN 3\n#define LED_STATUS_OFF_STATE 1\n" + silent + '#include "web/Version.h"\n')
    put("src/lib/nv/Nv.h", "#pragma once\n#include <stdint.h>\nstruct FakeNv { void writeBytes(uint16_t, const void *, int); void write(uint16_t, int16_t) {} void wait() {} };\nextern FakeNv nv;\n")
    for f in ("WiFi.h", "WiFiClient.h", "WiFiAP.h", "ESPmDNS.h"): put(f, '#include "esp32.h"\n')
    program = os.path.join(w, "module")
    r = subprocess.run(["clang++", "-std=gnu++20", "-O1", "-g", "-w", "-fsanitize=address,undefined", "-I", os.path.join(HERE, "esp"), "-I", w]
        + [os.path.join(w, "src", f) for f in ("web/MountLink.cpp", "web/HttpServer.cpp", "web/Device.cpp", "libApp/cmd/Cmd.cpp")]
        + [os.path.join(HERE, "module_sim.cpp"), "-o", program], capture_output=True, text=True)
    if r.returncode: raise ValueError("the module does not compile: " + r.stderr[:600])
    return program


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class Module:
    """the Wi-Fi module, connected to the serial port of a simulated mount"""
    def __init__(self, program, mount_port, memory):
        self.port, self.url = free_port(), None
        self.log = open(memory + ".log", "w")
        self.p = subprocess.Popen([program, str(self.port), str(mount_port), memory], stdout=self.log, stderr=subprocess.STDOUT)
        self.url = "http://127.0.0.1:%d" % self.port
        for _ in range(100):
            try: socket.create_connection(("127.0.0.1", self.port), 1).close(); return
            except OSError: time.sleep(.05)
        raise ValueError("the module does not start")
    def __enter__(self): return self
    def __exit__(self, *a):
        self.p.terminate(); self.p.wait(); self.log.close()
    def errors(self):
        text = open(self.log.name).read()
        return "" if "ERROR" not in text and "runtime error" not in text and self.p.poll() is None else text[-800:] or "the module has stopped"
    def http(self, path, data=None, **headers):
        r = urllib.request.Request(self.url + path, data, {k.replace("_", "-"): v for k, v in headers.items()})
        class Stay(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, *a): return None
        try: a = urllib.request.build_opener(Stay).open(r, timeout=5)
        except urllib.error.HTTPError as e: a = e
        return a.status, a.headers, a.read()


class Page:
    """an open page: the web socket, as a browser does it"""
    def __init__(self, module, origin=None, host=None):
        self.s, self.v, self.answers, self.refused, self.buffer, self.closed = socket.create_connection(("127.0.0.1", module.port), 5), {}, {}, [], b"", False
        host = host or "127.0.0.1:%d" % module.port
        self.s.sendall(("GET /ws HTTP/1.1\r\nHost: %s\r\nOrigin: %s\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Version: 13\r\nSec-WebSocket-Key: %s\r\n\r\n"
            % (host, origin or "http://" + host, base64.b64encode(os.urandom(16)).decode())).encode())
        while b"\r\n\r\n" not in self.buffer:
            b = self.s.recv(4096)
            if not b: self.closed = True; return
            self.buffer += b
        self.buffer = self.buffer.split(b"\r\n\r\n", 1)[1]
        self.number = 0
    def send(self, text):
        b, k = text.encode(), os.urandom(4)
        self.s.sendall(bytes([0x81]) + (bytes([0x80 | len(b)]) if len(b) < 126 else bytes([0xFE]) + struct.pack(">H", len(b))) + k + bytes(c ^ k[i % 4] for i, c in enumerate(b)))
    def read(self, seconds):
        """takes in what has arrived"""
        end = time.time() + seconds
        while not self.closed:
            while len(self.buffer) >= 2:
                n, at = self.buffer[1] & 127, 2
                if n == 126: n, at = struct.unpack(">H", self.buffer[2:4])[0] if len(self.buffer) >= 4 else 1 << 20, 4
                if len(self.buffer) < at + n: break
                m, self.buffer = json.loads(self.buffer[at:at + n]), self.buffer[at + n:]
                self.v.update(m.get("v", {}))
                if "q" in m: self.answers[m["q"]] = m
                if "mv" in m: self.refused.append(m["mv"])
            left = end - time.time()
            if left <= 0: return
            self.s.settimeout(left)
            try: b = self.s.recv(65536)
            except socket.timeout: return
            except OSError: b = b""
            if not b: self.closed = True
            self.buffer += b
    def until(self, true, seconds=6):
        end = time.time() + seconds
        while not true():
            if time.time() > end or self.closed: return False
            self.read(.05)
        return True
    def ask(self, *lines, wait=6):
        self.number += 1; n = self.number
        self.send("q%d %s" % (n, "\n".join(lines)))
        return self.answers.pop(n) if self.until(lambda: n in self.answers, wait) else {"ok": 0, "e": -99, "r": []}
    def close(self): self.s.close()


def test_page(check, module, page, m):
    status, head, body = module.http("/")
    text = gzip.decompress(body).decode()
    check(status == 200 and head["Content-Encoding"] == "gzip" and text.startswith("<!DOCTYPE html>") and text.rstrip().endswith("</html>"), "the page: %s" % status)
    check("http://" not in re.sub(r"http://www\.w3\.org/\S+", "", text) and "https://" not in text, "the page needs something from the Internet")
    check(module.http("/", If_None_Match=head["ETag"])[0] == 304, "the page is sent again although it has not changed")
    sky = gzip.decompress(module.http("/sky.bin?v=1")[2]); n = struct.unpack("<I", sky[:4])[0]
    check(len(json.loads(sky[4:4 + n])["messier"]) == 110, "sky.bin")
    check(module.http("/index.htm")[0] == 302 and module.http("/icon.png")[0] == 200 and module.http("/manifest.webmanifest")[0] == 200, "other addresses")
    # what the page shows is what the mount says
    check(page.until(lambda: page.v.get("_link") == "1" and len(page.v) > 60), "state not complete: %d values" % len(page.v))
    check(not [k for k in page.v if k[0] == "L"], "the state must not read the memory of the objects: it blocks STOP")
    for name in ("GVN", "GtH", "GgH", "Gh", "GXE9", "GX97", "GX89"): check(page.v[name] == m.ask(":%s#" % name).rstrip("#") if name != "GX89" else page.v[name] == "0", "%s: %s" % (name, page.v[name]))

def test_commands(check, module, page, m):
    a = page.ask("1Sr05:00:00", "1Sd+20*00:00", "*Gr", "*Gd")
    check(a["ok"] and a["r"][:2] == ["1", "1"] and a["r"][2].startswith("05:00:00") and a["r"][3].startswith("+20*00"), "request: %s" % a)
    a = page.ask("1Sr99:00:00", "1Sd+20*00:00")
    check(not a["ok"] and a["e"] in (4, 5) and len(a["r"]) == 1, "a wrong value must stop the request: %s" % a)
    a = page.ask("-R7"); check(a["ok"] and page.until(lambda: page.v["GU"][-2] == "7"), "speed: %s %s" % (a, page.v["GU"]))
    a = page.ask("*GXA1"); check(a["ok"] and len(a["r"]) == 1, "answer of an axis: %s" % a)
    for bad in ("*SB0", "*GR#:Me", "*" + "S"*90, "*"): check(page.ask(bad)["e"] == -4, "%s was not refused" % bad)
    check(page.ask("-hC9,1")["e"] in (2, 4, 5), "a command without an answer that fails must be seen")
    check(m.ask(":GVP#") == "On-Step", "USB port")
    # a page that sends too much gets an answer too
    for i in range(30): page.send("q%d *GVN" % (1000 + i))
    check(page.until(lambda: sum(k >= 1000 for k in page.answers) == 30), "answers: %d of 30" % len(page.answers))
    check(all(a["ok"] or a["e"] == -5 for a in page.answers.values()), "answers to a crowd")

def rate(m, seconds=.4):
    a = m.pos(); time.sleep(seconds); b = m.pos()
    return max(abs(b[x]["deg"] - a[x]["deg"])/(b["t"] - a["t"]) for x in ("axis1", "axis2"))

def test_buttons(check, module, page, m):
    page.ask("1Te"); page.ask("-R8")                           # half of the full speed: 1 degree per second
    check(rate(m) < .01, "it moves before the button")
    def held(p, text, seconds):
        end = time.time() + seconds
        while time.time() < end: p.send(text); p.read(.15)
    held(page, "mn", 1.6); check(rate(m, .3) > .5, "the button does not move the mount: %.3f deg/s" % rate(m, .2))
    page.send("m"); page.read(1.5); check(rate(m) < .01, "it still moves after the release")
    # the phone falls asleep: nothing comes any more, and nobody closes the socket
    held(page, "ms", 1.4); page.read(2.6); check(rate(m) < .01, "it still moves when the page is silent")
    # the page is closed while the button is held
    other = Page(module); held(other, "me", 1.4); check(rate(m, .3) > .5, "RA does not move")
    page.send("mn"); page.read(.3); d0 = m.pos()["axis2"]["deg"]; page.read(.3); check(abs(m.pos()["axis2"]["deg"] - d0) < .05, "two pages move the mount at the same time")
    page.send("m"); other.close(); page.read(1.6); check(rate(m) < .01, "it still moves after the page was closed")
    # STOP wins over a button that is held
    held(page, "mnw", 1.2); page.send("s"); held(page, "mnw", 1.6); check(rate(m, .3) < .01, "a button that is still held moves the mount after STOP")
    page.send("m"); held(page, "mw", 1.4); check(rate(m, .3) > .5, "after the release the buttons must work again"); page.send("m"); page.read(1.2)
    # a direction that is refused is told: the mount is parked or its time is not known, here a goto ends first
    check(not page.refused, "refused: %s" % page.refused)

def test_stop(check, module, page, m):
    lst = m.lst(); ra = ((lst + 60) % 360)/15
    a = page.ask("1Sr%02d:%02d:00" % (ra, ra % 1*60), "1Sd+30*00:00", "0MS"); check(a["ok"], "goto: %s" % a)
    check(page.until(lambda: "N" not in page.v["GU"] and rate(m, .2) > .5, 8), "no goto")
    page.send("q700 *GVN"); page.send("s"); page.send("q701 *GVN")
    t = time.time(); check(page.until(lambda: "N" in page.v["GU"], 5), "STOP does not stop the goto")
    page.read(.5); check(rate(m) < .02 and time.time() - t < 6, "it still moves after STOP")
    # goto again, to the end, with KStars that reads the position on another port meanwhile
    m.set_speed(20); a = page.ask("1Sr%02d:%02d:00" % (ra, ra % 1*60), "1Sd+30*00:00", "0MS"); check(a["ok"], "second goto: %s" % a)
    page.read(.5); check(page.until(lambda: "N" in page.v["GU"], 20), "the goto does not end")
    page.read(.6); m.set_speed(1); dec = m.sexa(page.v["GDH"]); check(abs(dec - 30) < .02, "declination %s" % page.v["GDH"])

def test_link(check, module, page, m):
    m.power_cut()
    check(page.until(lambda: page.v["_link"] == "0", 8), "the page does not see that the mount is gone")
    check(page.v["GU"] == "", "an old state stays on the page"); check(page.ask("*GVN")["e"] == -1, "a command without a mount must say so")
    m.power_on(30); check(page.until(lambda: page.v["_link"] == "1" and len(page.v["GU"]) > 3, 15), "the mount is not found again")

def test_module(check, module, page, m):
    for bad in (dict(origin="http://evil.example"), dict(host="evil.example", origin="http://evil.example")):
        p = Page(module, **bad); p.read(.4); check(p.closed and not p.v, "a page of another site can drive the mount: %s" % bad)
    for good in ("hemysws.local", "hemy-sws", "HEMY-SWS.home:%d" % module.port):
        p = Page(module, host=good); p.until(lambda: p.v); check(p.v, "the page does not open under the name %s" % good); p.close()
    for bad in ("hemy", "hemyswsx", "-"):
        p = Page(module, host=bad); p.read(.3); check(p.closed and not p.v, "the name %r is accepted" % bad)
    check(module.http("/api/module", b"")[0] == 403 and module.http("/api/module", b"", X_Password="wrong")[0] == 403, "password")
    check(module.http("/api/module", b"", X_Password="password")[0] == 403, "no pause after a wrong password")
    time.sleep(1.1)
    post = lambda body, password="password": (lambda r: (r[0], json.loads(r[2])))(module.http("/api/module", body.encode(), X_Password=password))
    status, s = post(""); check(status == 200 and s["mode"] == "ap" and "password" not in " ".join(s), "settings: %s" % s)
    for bad, why in (("ap_password=short", "too_short"), ("ap_ip=300.1.1.1", "bad_address"), ("ap_channel=40", "bad_value"), ("sta_ssid=" + "x"*40, "too_long"), ("zzz=1", "unknown_setting")):
        check(post(bad) == (400, {"error": why}), "%s: %s" % (bad, post(bad)))
    check(post('ap_ssid=Ma "monture" é=1\npassword=Étoile polaire\nap_password=12345678')[0] == 200, "saving")
    time.sleep(.2); check(module.http("/api/module", b"", X_Password="password")[0] == 403, "the old password still works"); time.sleep(1.1)
    new = "%C3%89toile%20polaire"
    status, s = post("restart=1", new); check(status == 200 and s["ap_ssid"] == 'Ma "monture" é=1', "name: %s" % s)
    check(page.until(lambda: page.closed, 5), "no restart"); time.sleep(.8)
    status, s = post("", new); check(status == 200 and s["ap_ssid"] == 'Ma "monture" é=1', "after the restart: %s" % s)
    # update: only a program for this processor
    program = lambda chip: bytes([0xE9, 5, 2, 0x20]) + bytes(8) + struct.pack("<H", chip) + bytes(150000)
    for body, why in ((b"x"*200000, "not_a_program"), (program(9), "other_chip"), (b"\xE9"*100, "not_a_program"), (program(5) + bytes(1300000), "no_room")):
        try: a = json.loads(module.http("/api/update", body, X_Password=new)[2])
        except (OSError, urllib.error.URLError): a = {"error": why}        # the module may close before it has read everything
        check(a == {"error": why}, "update: %s, not %s" % (a, why))
    page = Page(module); check(page.until(lambda: page.v.get("_link") == "1" and "GU" in page.v, 15), "no mount after the restart")
    a = module.http("/api/update", program(5), X_Password=new); check(a[0] == 200, "update: %s" % (a,))

# ---- the Polar Base behind the mount (HEMY v2.1) ------------------------------------------------------------------------
class PolarBase:
    """a small imitation of the Polar Base, on the wire that comes out of the simulated mount. The words are those of polar-base/firmware/PROTOCOL-OAPA.md"""
    def __init__(self, m):
        self.az, self.alt, self.goal, self.known, self.heard, self.on = 0.0, 48.0, None, True, [], True
        self.s = socket.create_connection(("127.0.0.1", m.port["Serial7"]), 5)
        threading.Thread(target=self.work, daemon=True).start()
    def state(self):
        blocked = "no" if self.known else "position unknown: azimuth to its middle, then send gap,MM,middle"
        return ("<BASE|base:light|pos:%s|az:%.4f|alt:%.4f|rod:104|gap:17.7|limits:-6.00,6.00,36.10,50.90|marks:48.000|start:ask|ma:1000,1200|max:1100,1350|dead:2430,80,1400,0|motors:%s|drivers:ok|service:0|why:%s|blocked:%s|>"
            % ("known" if self.known else "unknown", self.az, self.alt, "moving" if self.goal else "off", "altitude given by the gap" if self.known else "never told", blocked))
    def answer(self, line):
        if line == "?": return "<%s|MPos:%.2f,%.2f,0.00|V:3.0.0|>\r\nok" % ("Run" if self.goal else "Idle", self.az*18000, self.alt*18000)
        if line == "$BASE?": return self.state()
        if line == "!": self.goal = None; return "ok"
        m = re.fullmatch(r"\$R=(-?[\d.]+),(-?[\d.]+)", line)
        if m:
            if self.goal or not self.known: return "error"
            self.goal = (self.az + float(m[1])/60, self.alt + float(m[2])/60); return "ok"
        if line.startswith("$BASE=gap,99"): return "error: with the rod of 104 mm the gap is 13.4 to 34.0 mm"
        if line.startswith("$BASE="): self.known = True; return "ok"
        return "error: unknown command"
    def work(self):
        text, last = b"", time.time()
        self.s.settimeout(.02)
        while self.on:
            now, dt, last = time.time(), time.time() - last, time.time()
            if self.goal:                                       # 10 arcminutes per second
                d = [g - x for g, x in zip(self.goal, (self.az, self.alt))]; far = max(map(abs, d)); k = min(1, dt/6/far) if far > 1e-9 else 1
                self.az += d[0]*k; self.alt += d[1]*k
                if k == 1: self.goal = None
            try: b = self.s.recv(512)
            except socket.timeout: continue
            except OSError: return
            if not b: return
            *lines, text = (text + b.translate(None, b"\1\2")).split(b"\n")     # 1 and 2: the mount says every 20 ms that it is there
            for l in lines:
                l = l.decode("latin1").strip()
                if l: self.heard.append((now, l)); self.s.sendall((self.answer(l) + "\r\n").encode())
    def orders(self): return [l for _, l in self.heard if l not in ("?", "$BASE?")]
    def close(self): self.on = False; self.s.close()

def base_state(page):
    """age, used by the computer, length, last answer, and the position"""
    a = page.ask("*XBS", "*XBP"); age, used, length, *word = a["r"][0].split(",", 3)
    return int(age), used == "1", int(length), word[0], a["r"][1]
def base_line(page):
    n = base_state(page)[2]
    return "".join("".join(page.ask(*("*XBR%d" % k for k in range(i, i + 3)))["r"]) for i in range(0, (n + 59)//60, 3))

def test_base_orders(check, module, page, m):
    check(page.until(lambda: page.v.get("_base") == "1"), "the page does not know that this mount can have a base")
    check(base_state(page)[0] == -1, "no base, but it is said to answer: %s" % (base_state(page),))
    b = PolarBase(m)
    try:
        check(page.until(lambda: 0 <= base_state(page)[0] < 20 and base_state(page)[2] > 0, 8), "the base is not found")
        page.read(1.2); check(base_line(page) == b.state(), "state of the base: %s" % base_line(page))
        check(page.ask("*XBT$R=5,-1")["r"] == ["1"] and page.until(lambda: "$R=5,-1" in b.orders(), 2), "the order does not arrive: %s" % b.orders())
        check(page.until(lambda: base_state(page)[3] == "ok", 2), "the answer of the base")
        check(page.until(lambda: base_state(page)[4].startswith("<Run"), 3), "the page does not see the move")
        check(page.until(lambda: base_state(page)[4].startswith("<Idle|MPos:1500.00,863700.00"), 5), "place after the move: %s" % base_state(page)[4])
        check(page.ask("*XBT$BASE=gap,99,middle")["r"] == ["1"] and page.until(lambda: base_state(page)[3].startswith("error: with the rod"), 2), "why the base refuses: %s" % base_state(page)[3])
        # only the orders of the page pass
        before = len(b.orders())
        for bad in ("$BASE=service,on", "$BASE=turn,x,1", "$BASE=motor,y,1", "$BASE=current,1100,1350", "$BASE=invert,x,1", "$BASE=wifi,on", "$BASE=confirm2", "$J=G91G21X9000F2000", "X800", "$A=1", "$E=1,1", "$H", "!$R=1,1", "", "$BASE?"):
            check(page.ask("*XBT" + bad)["e"] == -4, "%r was not refused" % bad)
        page.read(.3); check(len(b.orders()) == before, "refused orders arrive: %s" % b.orders()[before:])
        # the base does not make the module read the whole mount again
        check(page.v["GVN"] == m.ask(":GVN#"), "the state of the mount")
    finally: b.close()

def test_base_computer(check, module, page, m):
    b = PolarBase(m)
    try:
        check(page.until(lambda: 0 <= base_state(page)[0] < 20, 8), "the base is not found")
        pc = socket.create_connection(("127.0.0.1", m.port["Serial9"]), 5); pc.settimeout(3)
        check(page.until(lambda: base_state(page)[1], 3), "the page does not see that the computer has the base")
        page.read(1.2); n = len(b.heard); page.until(lambda: base_state(page) is None, 1.5); check(len(b.heard) == n, "the mount asks the base although the computer has it")
        check(page.ask("*XBT$R=5,0")["r"] == ["0"], "an order of the page was taken")
        pc.sendall(b"$R=30,0\n"); check(pc.recv(100) == b"ok\r\n", "the computer gets no answer"); page.read(.3)
        check(b.goal and b.orders() == ["$R=30,0"], "orders: %s" % b.orders())
        page.send("s"); check(page.until(lambda: b.orders()[-1] == "!", 2) and not b.goal, "STOP does not stop the base while the computer has it")
        pc.sendall(b"$R=30,0\n"); page.read(.3); check(b.goal, "second move of the computer")
        check(page.ask("*XBT!")["r"] == ["1"] and page.until(lambda: not b.goal, 1), "the STOP of the tab does not arrive")
        pc.close(); check(page.until(lambda: not base_state(page)[1], 4), "the port is closed, the page still waits")
        check(page.ask("*XBT$R=1,0")["r"] == ["1"] and page.until(lambda: b.orders()[-1] == "$R=1,0", 2), "after the computer the page cannot drive the base")
    finally: b.close()

def test_base_stop(check, module, page, m):
    b = PolarBase(m)
    try:
        check(page.until(lambda: 0 <= base_state(page)[0] < 20, 8), "the base is not found")
        page.ask("1Te"); page.ask("-R8"); page.ask("*XBT$R=30,30"); page.send("mn"); page.read(.3); page.send("mn")
        check(page.until(lambda: b.goal and rate(m, .1) > .2, 3), "test setup: both do not move")
        for i in range(12): page.send("q%d *GVN" % (800 + i))                        # a crowd in front of it
        t = time.time(); page.send("s"); check(page.until(lambda: not b.goal, 3), "STOP does not stop the base")
        check(time.time() - t < 1, "STOP takes %.1f s" % (time.time() - t)); page.read(1.5); check(rate(m) < .01, "STOP does not stop the mount")
    finally: b.close()

def test_base_gone(check, module, page, m):
    b = PolarBase(m)
    try:
        check(page.until(lambda: 0 <= base_state(page)[0] < 20, 8), "the base is not found")
        # nobody asks any more, for example another tab is open: the mount leaves the base alone, and the base stops a move that nobody watches
        page.read(6.5); n = len(b.heard); page.read(2.5); check(len(b.heard) == n, "the mount still asks the base")
        check(page.until(lambda: 0 <= base_state(page)[0] < 20, 4), "the base is not found again")
        b.known = False; page.read(1.2); check("|pos:unknown|" in base_line(page) and "|blocked:position unknown" in base_line(page), "an unknown position is not told")
        b.close(); page.until(lambda: base_state(page)[0] > 40, 8); check(base_state(page)[0] > 40, "the page does not see that the base is gone: %s" % (base_state(page),))
        check(page.v["_link"] == "1" and page.ask("*GVN")["ok"], "the mount is disturbed")
        c = PolarBase(m); found = page.until(lambda: 0 <= base_state(page)[0] < 20, 6); c.close(); check(found, "the base is not found after its return")
    finally: b.close()

def test_direction(check, module, page, m):
    check(page.until(lambda: page.v.get("XR") == "0,0", 8), "the directions of the motors are not read: %s" % page.v.get("XR"))
    page.ask("1Te"); page.read(1); check(not page.ask("1XR2,1")["ok"], "changed with the motors on")
    page.ask("-hF"); page.read(1); check(page.ask("1XR2,1")["ok"] and page.until(lambda: page.v.get("XR") == "0,1", 8), "not changed with the motors off: %s" % page.v.get("XR"))
    check(page.ask("1XR2,0")["ok"], "not back")

def test_no_base(check, module, page, m):
    check(page.until(lambda: page.v.get("_base") == "0"), "a mount without a base shows the tab of the base: %s" % page.v.get("_base"))
    check(page.ask("*XBT!")["r"] == ["0"], "answer of a mount without a base"); page.send("s"); page.read(.3)
    check(page.ask("*GVN")["ok"] and page.v["_link"] == "1", "STOP without a base")

def texts(source):
    """the arguments of each T("English", "French") of a script"""
    for m in re.finditer(r"(?<![\w.])T\(", source):
        i, depth, quote, parts = m.end(), 0, "", [""]
        while depth >= 0:
            c = source[i]; i += 1
            if quote:
                if c == "\\": parts[-1] += c + source[i]; i += 1; continue
                if c == quote: quote = ""
            elif c in "\"'`": quote = c
            elif c in "([{": depth += 1
            elif c in ")]}": depth -= 1
            elif c == "," and not depth: parts.append(""); continue
            if depth >= 0: parts[-1] += c
        yield [p.strip() for p in parts]

def test_words(check, module, page, m):
    folder, n = os.path.join(HERE, "../../SmartWebServer/web/js"), 0
    for f in sorted(os.listdir(folder)):
        for parts in texts(open(os.path.join(folder, f), encoding="utf-8").read()):
            check(len(parts) == 2 and all(len(p) > 2 for p in parts) or parts in (["en", "fr"],), "%s: a text is not in both languages: %s" % (f, parts)); n += 1
    check(n > 300, "only %d texts found" % n)

TESTS = [("page", test_page, "the page, the stars, and the state of the mount"), ("commands", test_commands, "commands of the page: together, refused, too many"),
         ("buttons", test_buttons, "direction buttons: the mount stops when the page is silent or closed"), ("stop", test_stop, "STOP during a goto, then a goto to the end"),
         ("link", test_link, "the mount is switched off, then on again"), ("module", test_module, "network settings, passwords, other web sites, update"),
         ("no_base", test_no_base, "a mount without a Polar Base: no tab, no order"), ("words", test_words, "all the texts of the page are in English and in French")]
# only the ERB
ERB_TESTS = [("direction", test_direction, "the direction of a motor is changed on the page, with the motors off only")]
# with a HEMY v2.1 ("link") and its two more ports: --usb2 -1 --base -1
BASE_TESTS = [("base_orders", test_base_orders, "Polar Base: its state, an order, why it refuses, and the orders that do not pass"),
              ("base_computer", test_base_computer, "Polar Base used by the computer: the page waits, but its STOP arrives"),
              ("base_stop", test_base_stop, "STOP during a move of the mount and of the Polar Base: both stop"),
              ("base_gone", test_base_gone, "Polar Base: nobody asks for it, it goes away, it comes back")]
