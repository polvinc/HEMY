// The base as a program on the PC, in real time (build/base-sim): KStars, N.I.N.A. or a test connect to it as to the real board.
//   base-sim [port of the mount, 2323] [control port, 2324] [known] [link PORT]
// The USB port of the board is a serial port of the PC: its name is printed at the start. The line of the mount is the TCP port:
// what a mount does with it is to carry the characters both ways. "link PORT": it joins the simulated mount there instead
// (firmware/tests, --base PORT).
// Control port, one command per line: pos | power off | power on | restart | place <az> <alt> | deadzone <az> <alt> |
//   usb <line> | mount <line> (as if it came from that port) | quit
#include "firmware.h"

#include <arpa/inet.h>
#include <fcntl.h>
#include <netinet/in.h>
#include <netinet/tcp.h>
#include <signal.h>
#include <stdlib.h>
#include <sys/socket.h>
#include <termios.h>
#include <time.h>
#include <unistd.h>

static int serve(int port) {
  int s = socket(AF_INET, SOCK_STREAM, 0), on = 1;
  setsockopt(s, SOL_SOCKET, SO_REUSEADDR, &on, sizeof on);
  sockaddr_in a{};
  a.sin_family = AF_INET;
  a.sin_port = htons(port);
  a.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
  if (bind(s, (sockaddr *)&a, sizeof a) || listen(s, 2)) { perror("port"); exit(1); }
  fcntl(s, F_SETFL, O_NONBLOCK);
  return s;
}
static uint64_t hostUs() { timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1000000ull + t.tv_nsec / 1000; }

int main(int argc, char **argv) {
  signal(SIGPIPE, SIG_IGN);
  int mount = serve(argc > 1 ? atoi(argv[1]) : 2323), control = serve(argc > 2 ? atoi(argv[2]) : 2324), link = -1, ctl = -1;
  g_az.place(0); g_alt.place(48);
  for (Chip &c : g_chip) c.forget();
  startBoard();
  if (argc > 3 && !strcmp(argv[3], "known")) Serial.in += "$BASE=rod,104\n$BASE=middle,48\n";
  if (argc > 3 && !strcmp(argv[argc - 2], "link")) {
    link = socket(AF_INET, SOCK_STREAM, 0);
    int on = 1; setsockopt(link, IPPROTO_TCP, TCP_NODELAY, &on, sizeof on);
    sockaddr_in a{}; a.sin_family = AF_INET; a.sin_port = htons(atoi(argv[argc - 1])); a.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    if (connect(link, (sockaddr *)&a, sizeof a)) { perror("mount"); exit(1); }
  }
  int usbPort = posix_openpt(O_RDWR | O_NOCTTY);
  grantpt(usbPort); unlockpt(usbPort);
  int keep = open(ptsname(usbPort), O_RDWR | O_NOCTTY);  // keeps the port alive between two programs
  termios raw; tcgetattr(keep, &raw); cfmakeraw(&raw); tcsetattr(keep, TCSANOW, &raw);
  fcntl(usbPort, F_SETFL, O_NONBLOCK);
  printf("base-sim ready, serial port %s\n", ptsname(usbPort)); fflush(stdout);
  uint64_t h0 = hostUs() - g_us;
  uint64_t heard = 0;                                    // the last sign of life of the mount
  uint32_t event = 0;
  std::string line;
  for (;;) {
    uint64_t now = hostUs() - h0;
    if (now > g_us + 500000) { h0 += now - g_us; now = g_us; }  // the PC was busy: do not run after the lost time
    while (g_us < now) { loop(); tick(50); }
    EventLog::Item e;
    uint32_t last = 0;
    while (events::next(event, e, last)) { event = e.seq; printf("    [%9.3f s] %s: %s\n", e.value.uptimeMs / 1e3, e.value.code, e.value.text); fflush(stdout); }
    char b[512];
    ssize_t u = read(usbPort, b, sizeof b);
    if (u > 0) Serial.in.append(b, u);
    if (!Serial.out.empty()) { u = write(usbPort, Serial.out.data(), Serial.out.size()); if (u > 0) Serial.out.erase(0, u); }
    int c = accept(mount, nullptr, nullptr);
    if (c >= 0) { int on = 1; setsockopt(c, IPPROTO_TCP, TCP_NODELAY, &on, sizeof on); if (link >= 0) close(link); link = c; }
    if (link >= 0) {
      ssize_t n = recv(link, b, sizeof b, MSG_DONTWAIT);
      // The signs of life of a HEMY v2.1, every 20 ms, wait in the chip while it writes its memory. Here the line is not read
      // meanwhile, nor when the PC is busy: so they are given again in the time of the base, until the mount is silent for 0.3 s
      for (ssize_t i = 0; i < n; ++i) {
        if (b[i] == hemy::kMountStands || b[i] == hemy::kMountMoves) { Serial2.says(b[i]); heard = hostUs(); } else Serial2.in += b[i];
      }
      if (n == 0 || hostUs() - heard > 300000) Serial2.says(0);
      if (n == 0) { close(link); link = -1; }
      else if (!Serial2.out.empty()) { n = write(link, Serial2.out.data(), Serial2.out.size()); if (n > 0) Serial2.out.erase(0, n); }
    }
    c = accept(control, nullptr, nullptr);
    if (c >= 0) { if (ctl >= 0) close(ctl); ctl = c; line.clear(); }
    if (ctl >= 0) {
      ssize_t n = recv(ctl, b, sizeof b, MSG_DONTWAIT);
      if (n == 0) { close(ctl); ctl = -1; }
      for (ssize_t i = 0; i < n; ++i) {
        if (b[i] != '\n') { line += b[i]; continue; }
        double x = 0, y = 0;
        if (line == "power off") powerOff();
        else if (line == "power on") powerOn();
        else if (line == "restart") startBoard();
        else if (sscanf(line.c_str(), "place %lf %lf", &x, &y) == 2) { g_az.place(x); g_alt.place(y); }
        else if (sscanf(line.c_str(), "deadzone %lf %lf", &x, &y) == 2) { g_az.deadZone = x; g_alt.deadZone = y; }
        else if (line.rfind("usb ", 0) == 0) Serial.in += line.substr(4) + "\n";
        else if (line.rfind("mount ", 0) == 0) Serial2.in += line.substr(6) + "\n";
        else if (line == "quit") return 0;
        char o[400];
        int k = snprintf(o, sizeof o, "{\"az\":%.6f,\"alt\":%.6f,\"motorAz\":%ld,\"motorAlt\":%ld,\"current\":%d,\"together\":%d,\"flash\":%d,\"slipped\":%ld,\"lost\":%ld}\n", g_az.degrees(), g_alt.degrees(),
                         g_az.motor, g_alt.motor, motorHasCurrent(), g_together, g_flashWhileMoving, g_az.slipped + g_alt.slipped, g_az.lost + g_alt.lost);
        if (write(ctl, o, k) < 0) { close(ctl); ctl = -1; }
        line.clear();
      }
    }
    usleep(500);
  }
}
