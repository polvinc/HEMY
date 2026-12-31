#!/usr/bin/env python3
"""Talk to the HEMY Polar Base from a PC: USB of the base, or second USB port of HEMY v2.1. Wi-Fi only with the former board. Python 3 only, nothing to install.

  python3 hemy_base.py --port /dev/cu.usbserial-10 status
  python3 hemy_base.py --host hemy-base-a1b2c3.local middle 48.5

Close KStars and N.I.N.A. first: only one program can use the port.
On Windows the USB port needs "pip install pyserial"; Wi-Fi needs nothing.
"""
import argparse, getpass, os, socket, sys, time

COMMANDS = """commands:
  status                   position, limits, state of the drivers, rod and gap
  middle [LATITUDE]        "the wheels are on the marks", with the latitude read on the scale
  latitude LATITUDE        only store the latitude of the marks
  confirm                  "nobody touched the wheels": keep the saved position
  start marks|ask          at each power-up: taken as on its marks, or ask
  rod 91|104|111           name of the threaded rod: the rod is 9 mm longer. Another rod: the position is unknown
  gap MM [middle]          distance from the nut under the bar to the yoke, measured with a caliper.
                           With "middle": and the azimuth stands in its middle
  service on|off           bench mode: slow, NO soft limits
  turn x|y TURNS           bench mode: turns of the hand wheel (x azimuth, y altitude; 3 at most)
  motor x|y TURNS          bench mode: turns of the motor (10 at most)
  invert x|y 0|1           turn a motor the other way
  stop                     stop the motors
  wifi                     name and key of the network of the base (USB only)
  wifi on|off              for the next start (USB only)
  wifi-join NETWORK        join a network, the password is asked for (USB only)
  raw TEXT                 send one line as it is"""


class Usb:
    def __init__(self, name):
        try:
            import serial
            self.s = serial.Serial(baudrate=115200, timeout=0.1)
            self.s.port = name
            self.s.dtr = self.s.rts = False  # do not restart the board
            self.s.open()
            self.read, self.write = lambda: self.s.read(256), self.s.write
        except ImportError:
            if os.name == "nt":
                sys.exit('On Windows, first run: python -m pip install pyserial')
            import termios
            self.fd = os.open(name, os.O_RDWR | os.O_NOCTTY | os.O_NONBLOCK)
            a = termios.tcgetattr(self.fd)
            a[0] = a[1] = a[3] = 0
            a[2] = termios.CS8 | termios.CREAD | termios.CLOCAL
            a[4] = a[5] = termios.B115200
            termios.tcsetattr(self.fd, termios.TCSANOW, a)
            self.write = lambda data: os.write(self.fd, data)

    def read(self):
        time.sleep(0.02)
        try:
            return os.read(self.fd, 256)
        except BlockingIOError:
            return b""


class Net:
    def __init__(self, host, port):
        self.s = socket.create_connection((host, port), 5)
        self.s.settimeout(0.1)
        self.write = self.s.sendall

    def read(self):
        try:
            data = self.s.recv(256)
        except socket.timeout:
            return b""
        if not data:
            sys.exit("the base closed the link")
        return data


def ask(link, line, seconds=2.0):
    """Send one line, return the first answer line, or None."""
    link.write((line + "\n").encode())
    end, text, state = time.monotonic() + seconds, b"", None
    while time.monotonic() < end:
        text += link.read()
        while b"\n" in text:
            one, text = text.split(b"\n", 1)
            one = one.decode("ascii", "replace").strip()
            if line == "?" and one.startswith("<"):  # its "ok" comes in a second line, later behind a mount: wait for it too
                state, end = one, min(end, time.monotonic() + 0.5)
            elif one.startswith(("<", "ok", "error")):
                return state or one
    return state


def command_line(words):
    verb, rest = words[0], words[1:]
    if verb == "status": return "$BASE?"
    if verb == "stop": return "!"
    if verb == "raw": return " ".join(rest)
    if verb == "wifi" and not rest: return "$BASE?wifi"
    if verb == "wifi-join":
        if len(rest) != 1: sys.exit("wifi-join needs the name of the network (in quotes if it has spaces)")
        password = getpass.getpass("password of %s (empty if none): " % rest[0])
        return "$BASE=wifi-join," + rest[0] + ("," + password if password else "")
    known = ("middle", "latitude", "confirm", "start", "load", "service", "turn", "motor", "invert", "wifi", "set", "forget", "current", "deadzone", "rod", "gap")
    if verb not in known: sys.exit("unknown command: %s\n\n%s" % (verb, COMMANDS))
    return "$BASE=" + ",".join([verb] + rest)


def main():
    p = argparse.ArgumentParser(description=__doc__, epilog=COMMANDS, formatter_class=argparse.RawDescriptionHelpFormatter)
    where = p.add_mutually_exclusive_group(required=True)
    where.add_argument("--port", help="USB port of the board")
    where.add_argument("--host", help="name or address of the board on the network")
    p.add_argument("--tcp-port", type=int, default=2323)
    p.add_argument("words", nargs="+", metavar="command")
    a = p.parse_args(_keep_negative(sys.argv[1:]))
    if a.host and a.words[0] in ("wifi", "wifi-join"):
        sys.exit("the Wi-Fi settings are for the USB port only: use --port")
    line = command_line(a.words)
    try:
        link = Usb(a.port) if a.port else Net(a.host, a.tcp_port)
    except OSError as e:
        sys.exit("cannot open the link: %s" % e)
    # The board may have restarted when the port was opened: wait until it answers.
    for _ in range(10):
        if (ask(link, "?", 1.0) or "").startswith("<"): break
    else:
        sys.exit("no answer: is it the right port, and is no other program using it?")
    reply = ask(link, line, 4.0)
    if reply is None: sys.exit("no answer to this command")
    if reply.startswith("<") and "|" in reply:
        for part in reply.strip("<>").split("|"):
            if part: print(part.replace(":", ": ", 1))
    else:
        print(reply)
    sys.exit(1 if reply.startswith("error") else 0)


def _keep_negative(argv):
    """argparse takes "-1" for an option: put "--" before the command words."""
    out, i = [], 0
    while i < len(argv):
        if argv[i] in ("--port", "--host", "--tcp-port"):
            out += argv[i:i + 2]; i += 2
        elif argv[i].startswith("--") or argv[i] == "-h":
            out.append(argv[i]); i += 1
        else:
            return out + ["--"] + argv[i:]
    return out


if __name__ == "__main__":
    main()
