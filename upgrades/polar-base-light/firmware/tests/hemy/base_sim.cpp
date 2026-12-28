// The base as a program on the PC, in real time (build/base-sim): KStars, N.I.N.A. or a test connect to it over TCP
// or over a serial port (its name is printed at the start), as to the real board.
//   base-sim [port of the board, 2323] [control port, 2324] [known] [link PORT]
// base-sim-link is the same with HEMY_LINK=1. "link PORT": it joins the simulated mount there (mount/firmware/tests, --base PORT)
// Control port, one command per line: pos | power off | power on | restart | place <az> <alt> |
//   deadzone <az> <alt> | switches <0|1> |
//   json (what the page reads) | page <command> (what the page sends) | quit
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
  int board = serve(argc > 1 ? atoi(argv[1]) : 2323), control = serve(argc > 2 ? atoi(argv[2]) : 2324), link = -1, ctl = -1;
  g_talk = true;
  g_az.place(0); g_alt.place(48);
  startBoard();
  int mount = -1;
  if (argc > 3 && !strcmp(argv[argc - 2], "link")) {
    mount = socket(AF_INET, SOCK_STREAM, 0);
    int on = 1; setsockopt(mount, IPPROTO_TCP, TCP_NODELAY, &on, sizeof on);
    sockaddr_in a{}; a.sin_family = AF_INET; a.sin_port = htons(atoi(argv[argc - 1])); a.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
    if (connect(mount, (sockaddr *)&a, sizeof a)) { perror("mount"); exit(1); }
  }
  if (argc > 3 && !strcmp(argv[3], "known")) { Serial.in += "$BASE=rod,104\n$BASE=middle,48\n"; }
  int usbPort = posix_openpt(O_RDWR | O_NOCTTY);
  grantpt(usbPort); unlockpt(usbPort);
  int keep = open(ptsname(usbPort), O_RDWR | O_NOCTTY);  // keeps the port alive between two programs
  termios raw; tcgetattr(keep, &raw); cfmakeraw(&raw); tcsetattr(keep, TCSANOW, &raw);
  fcntl(usbPort, F_SETFL, O_NONBLOCK);
  printf("base-sim ready, serial port %s\n", ptsname(usbPort)); fflush(stdout);
  uint64_t h0 = hostUs() - g_us;
  std::string line;
  for (;;) {
    uint64_t now = hostUs() - h0;
    if (now > g_us + 500000) { h0 += now - g_us; now = g_us; }  // the PC was busy: do not run after the lost time
    while (g_us < now) { loop(); g_us += 20; }
    int c = accept(board, nullptr, nullptr);
    if (c >= 0) { int on = 1; setsockopt(c, IPPROTO_TCP, TCP_NODELAY, &on, sizeof on); if (link >= 0) close(link); link = c; g_tcp = FakeLink(); g_tcp.open = g_tcp.pending = true; }
    char b[512];
    ssize_t u = read(usbPort, b, sizeof b);
    if (u > 0) Serial.in.append(b, u);
    if (!Serial.out.empty()) { u = write(usbPort, Serial.out.data(), Serial.out.size()); if (u > 0) Serial.out.erase(0, u); }
    if (mount >= 0) {
      ssize_t n = recv(mount, b, sizeof b, MSG_DONTWAIT);
      if (n > 0) Serial2.in.append(b, n);
      if (n == 0) { close(mount); mount = -1; }
      else if (!Serial2.out.empty()) { n = write(mount, Serial2.out.data(), Serial2.out.size()); if (n > 0) Serial2.out.erase(0, n); }
    }
    if (link >= 0) {
      ssize_t n = recv(link, b, sizeof b, MSG_DONTWAIT);
      if (n > 0) g_tcp.toBoard.append(b, n);
      if (n == 0 || !g_tcp.open) { close(link); link = -1; g_tcp.open = false; }
      else if (!g_tcp.fromBoard.empty()) { if (write(link, g_tcp.fromBoard.data(), g_tcp.fromBoard.size()) < 0) g_tcp.open = false; g_tcp.fromBoard.clear(); }
    }
    c = accept(control, nullptr, nullptr);
    if (c >= 0) { if (ctl >= 0) close(ctl); ctl = c; line.clear(); }
    if (ctl >= 0) {
      ssize_t n = recv(ctl, b, sizeof b, MSG_DONTWAIT);
      if (n == 0) { close(ctl); ctl = -1; }
      for (ssize_t i = 0; i < n; ++i) {
        if (b[i] != '\n') { line += b[i]; continue; }
        double u = 0, v = 0;
        if (line == "power off") powerOff();
        else if (line == "power on") powerOn();
        else if (line == "restart") { startBoard(); if (link >= 0) { close(link); link = -1; } }
        else if (sscanf(line.c_str(), "place %lf %lf", &u, &v) == 2) { g_az.place(u); g_alt.place(v); }
        else if (sscanf(line.c_str(), "deadzone %lf %lf", &u, &v) == 2) { g_az.deadZone = u; g_alt.deadZone = v; }
        else if (sscanf(line.c_str(), "switches %lf", &u) == 1) g_switches = u != 0;
        else if (line.rfind("page ", 0) == 0) g_queue.push_back(line.substr(5));
        else if (line == "quit") return 0;
        char o[800];
        int k;
        if (line == "json") { k = hemy::formatBaseJson(base::snapshot(), o, sizeof o - 1); o[k++] = '\n'; }
        else k = snprintf(o, sizeof o, "{\"az\":%.6f,\"alt\":%.6f,\"motorAz\":%ld,\"motorAlt\":%ld,\"current\":%d,\"together\":%.3f,\"slipped\":%ld}\n", g_az.degrees(), g_alt.degrees(), g_az.motor, g_alt.motor, !g_pin[kEnable], g_togetherS, g_az.slipped + g_alt.slipped);
        if (write(ctl, o, k) < 0) { close(ctl); ctl = -1; }
        line.clear();
      }
    }
    usleep(500);
  }
}
