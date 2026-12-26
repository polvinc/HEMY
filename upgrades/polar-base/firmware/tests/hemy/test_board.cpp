// The whole firmware on a simulated board and a fast clock. The PC side copies what the INDI
// driver indi_oapa 3.1 (KStars) and N.I.N.A. TPPA 2.2.9 do with the answers.
#include "firmware.h"

#include <random>

#include "../oapa/tinytest.h"

static long g_lowAz, g_highAz, g_lowAlt, g_highAlt;
static void one(unsigned us = 20) {
  loop();
  g_us += us;
  g_lowAz = std::min(g_lowAz, g_az.motor); g_highAz = std::max(g_highAz, g_az.motor);
  g_lowAlt = std::min(g_lowAlt, g_alt.motor); g_highAlt = std::max(g_highAlt, g_alt.motor);
}
static void spin(double s, unsigned us = 20) { uint64_t e = g_us + (uint64_t)(s * 1e6); while (g_us < e) one(us); }
static std::string usb(const std::string &l) {
  Serial.out.clear();
  Serial.in += l + "\n";
  for (int i = 0; i < 100 && Serial.out.find('\n') == std::string::npos; ++i) spin(0.004);  // some orders ask the drivers first
  return Serial.out.substr(0, Serial.out.find('\r'));
}
static std::string tcp(const std::string &l) { g_tcp.fromBoard.clear(); g_tcp.toBoard += l + "\n"; spin(0.02); return g_tcp.fromBoard; }
static bool logged(const char *t) { for (auto &e : g_events) if (e.find(t) != std::string::npos) return true; return false; }
struct Status { bool moving; double x, y; };
static Status status() {
  std::string r = usb("?");
  Status s{};
  s.moving = r.rfind("<Idle|", 0) != 0;
  const char *p = strstr(r.c_str(), "|MPos:");
  if (!p || sscanf(p + 6, "%lf,%lf", &s.x, &s.y) != 2) { printf("  bad frame: %s\n", r.c_str()); ++ttFailures(); }
  if (r.size() > 126) { printf("  frame too long for indi_oapa\n"); ++ttFailures(); }
  return s;
}
static void waitIdle(double max = 120) { uint64_t e = g_us + (uint64_t)(max * 1e6); while (status().moving && g_us < e) spin(0.1); }

// drivers/auxiliary/oapa.cpp of INDI 2.2.6: startMove() and checkMove(), one look per second.
static std::string indiMove(long x, long y, int f = 2000, double *seconds = nullptr) {
  if (!x && !y) return "OK";
  Status s0 = status();
  if (s0.moving) return "ALERT already moving";
  char c[128];
  if (x && y) snprintf(c, sizeof c, "$J=G91G21X%ldY%ldF%d", x, y, f);
  else snprintf(c, sizeof c, "$J=G91G21%c%ldF%d", x ? 'X' : 'Y', x ? x : y, f);
  std::string r = usb(c);
  if (r.rfind("ok", 0) != 0) return "ALERT refused: " + r;
  double travel = std::max(labs(x), labs(y)) / (double)f + f / 1000.0, t0 = g_us / 1e6, deadline = t0 + 2 * travel + 10, progress = t0, px = s0.x, py = s0.y;
  for (;;) {
    spin(1);
    Status s = status();
    double now = g_us / 1e6;
    if (seconds) *seconds = now - t0;
    if (s.moving) {
      if (fabs(s.x - px) >= 1 || fabs(s.y - py) >= 1) { px = s.x; py = s.y; progress = now; }
      else if (now - progress > 3) { usb("!"); return "ALERT stands still"; }
      if (now > deadline) { usb("!"); return "ALERT too slow"; }
      continue;
    }
    return fabs(s.x - (s0.x + x)) <= 1 && fabs(s.y - (s0.y + y)) <= 1 ? "OK" : "ALERT stopped short of the target";
  }
}
// UniversalPolarAlignmentBase.cs of TPPA: MoveRelative and WaitForMoveCompletion.
static std::string tppaMove(char axis, long n, int f = 2000) {
  auto pos = [&](const Status &s) { return axis == 'X' ? s.x : s.y; };
  Status s = status();
  double target = pos(s) + n, last = pos(s);
  usb(std::string("$J=G91G21") + axis + std::to_string(n) + "F" + std::to_string(f));
  int stuck = 0, idle = 0;
  while (fabs(pos(s) - target) > 3) {
    s = status();
    if (!s.moving) { if (++idle >= 2) return "stopped"; } else idle = 0;
    if (fabs(pos(s) - last) < 1) { if (++stuck > 5) return "TIMEOUT stuck"; } else stuck = 0;
    last = pos(s);
    spin(0.3);
  }
  return "OK";
}
static double arcmin(const MotorModel &m, double from) { return (m.degrees() - from) * 60; }
static std::string number(double v) { char t[24]; snprintf(t, sizeof t, "%g", v); return t; }
static const std::string kMiddle = "$BASE=middle," + number(kLat);
static hemy::Limits limitsOf(hemy::AxisId id) { return hemy::softLimits(id, 0, g_rod); }

// A new board on a base that stands at (az, alt), known to the firmware or not.
static void fresh(double az = 0, double alt = kLat, bool tell = true) {
  g_flash.clear(); g_events.clear(); g_queue.clear();
  for (MotorModel *m : {&g_az, &g_alt}) { m->wiredBackward = false; m->lost = m->slipped = 0; }
  g_az.deadZone = kDeadAz; g_alt.deadZone = kDeadAlt;
  g_az.place(az); g_alt.place(alt);
  g_vm = g_readable = g_oneWire = true; g_switches = false;
  for (int a : {1, 3}) { g_drvStatus[a] = 0xC0000000; g_gstat[a] = 1; }
  device::saveMotorInverted('X', false); device::saveMotorInverted('Y', false);
  g_togetherS = 0; g_lastAz = g_lastAlt = 0;
  startBoard();
  if (g_rod != 0 && usb("$BASE=rod," + std::to_string(g_rod)) != "ok") { printf("  rod refused\n"); ++ttFailures(); }
  if (tell) { char c[60]; snprintf(c, sizeof c, "$BASE=set,%.6f,%.6f", az, alt); if (usb(c) != "ok") { printf("  set refused\n"); ++ttFailures(); } }
  g_lowAz = g_highAz = g_az.motor; g_lowAlt = g_highAlt = g_alt.motor;
}

TEST(Motors_have_no_current_before_during_the_start_and_at_rest) {
  fresh();
  CHECK(g_pin[kEnable] == 1);
  CHECK(indiMove(3000, 0) == "OK");
  CHECK(g_pin[kEnable] == 0);
  spin(6);
  CHECK(g_pin[kEnable] == 1);
  CHECK(g_loopWatched);
}
TEST(Kstars_gets_the_answers_that_it_waits_for) {
  fresh();
  CHECK_EQ_STR(usb("CX600"), "ok"); CHECK_EQ_STR(usb("HX25"), "ok"); CHECK_EQ_STR(usb("CY600"), "ok"); CHECK_EQ_STR(usb("HY25"), "ok");
  CHECK_EQ_STR(usb("?"), "<Idle|MPos:0.00," + std::to_string(kLatUnits) + ".00,0.00|V:2.4.0|>");
  CHECK_EQ_STR(usb("$P?"), "<P|protocol:1|>");
  CHECK(indiMove(1500, -2400) == "OK");
  CHECK(g_driver[1].ma == kMaAz && g_driver[3].ma == kMaAlt && g_driver[1].micro == 16 && g_driver[3].hold == 0.10f && !g_driver[1].vref);  // not the 600 mA of the PC
  CHECK(g_togetherS == 0);
}
TEST(A_correction_moves_the_telescope_by_what_was_asked_whatever_the_dead_zone) {
  for (double az : kDeadsAz) for (double alt : kDeadsAlt) {
    fresh();
    g_az.deadZone = az; g_alt.deadZone = alt;
    CHECK(indiMove(300, 300) == "OK");  // the first one finds the side
    double worst = 0;
    for (auto m : {std::pair<double, double>{5, 5}, {-1.5, -1.2}, {-0.5, 0.4}, {0.5, -0.4}, {-30, 20}, {0.3, 0.3}, {-0.3, -0.3}, {25, -21}}) {
      double a0 = g_az.degrees(), h0 = g_alt.degrees();
      CHECK(indiMove(lround(m.first * 300), lround(m.second * 300)) == "OK");
      worst = std::max({worst, fabs(arcmin(g_az, a0) - m.first), fabs(arcmin(g_alt, h0) - m.second)});
    }
    double allowed = hemy::kLight ? 0.03 : 0.02;  // arcminutes. One step is not the same angle everywhere: a longer dead zone shows it more
    if (worst > allowed) printf("  dead zone %.0f/%.0f: worst error %.3f arcmin\n", az, alt, worst);
    CHECK(worst <= allowed);
  }
}
TEST(The_force_left_in_the_screws_is_small) {
  fresh();
  CHECK(indiMove(-3000, -3000) == "OK");
  if (!hemy::kLight) { CHECK_NEAR(g_az.motor - g_az.loaded, 0, 20); CHECK_NEAR(g_alt.motor - g_alt.loaded, 0, 55); }
  // Light base: most of its dead zone is play, which holds no force. Only the wind-up may be let out.
  else { CHECK_NEAR(g_az.motor - g_az.loaded, kDeadAz / 2 - kReliefAz, 2); CHECK_NEAR(g_alt.motor - g_alt.loaded, kDeadAlt / 2, 2); }
}
TEST(Small_and_slow_moves_pass_the_checks_of_both_programs) {
  fresh();
  double longest = 0, t = 0;
  for (int f : {50, 500, 1000, 2000, 3000}) for (long n : {-1L, 5L, -15L, 16L, -40L, 100L, -700L, 900L}) {
    std::string r = indiMove(n, -n, f, &t);
    longest = std::max(longest, t);
    if (r != "OK") printf("  %ld at %d: %s\n", n, f, r.c_str());
    CHECK(r == "OK");
    for (char axis : {'X', 'Y'}) { r = tppaMove(axis, n, f); if (r != "OK") printf("  N.I.N.A. %c %ld at %d: %s\n", axis, n, f, r.c_str()); CHECK(r == "OK"); }
    waitIdle();
  }
  printf("  longest move of both axes: %.0f s\n", longest);
}
TEST(Large_moves_end_before_the_deadline_of_kstars) {
  for (bool heavy : {false, true}) for (int f : {1000, 2000, 2500, 3000}) {
    if (heavy && hemy::kLight) continue;     // no load setting there
    long far = (f == 3000 ? 4 : 6) * 18000;  // indi_oapa expects both axes together: at 3000 not more than 4 degrees
    fresh(-3, 40);
    if (heavy) CHECK_EQ_STR(usb("$BASE=load,heavy"), "ok");
    double t = 0;
    std::string r = indiMove(far, far, f, &t);
    if (r != "OK") printf("  %s after %.0f s, F%d\n", r.c_str(), t, f);
    CHECK(r == "OK");
    r = indiMove(-far, -far, f, &t);
    if (r != "OK") printf("  back: %s after %.0f s, F%d\n", r.c_str(), t, f);
    CHECK(r == "OK");
  }
}
TEST(Soft_limits_hold_for_every_way_in) {
  fresh(kAzEnd - 0.1, kAltEnd - 0.1);
  std::string r = usb("$J=G91G21X3000Y3000F2000");
  CHECK(r.rfind("error: azimuth", 0) == 0 && r.size() < 100);
  CHECK(!status().moving);
  CHECK(usb("$J=G91G21X-300Y30000F2000").rfind("error: altitude", 0) == 0);  // azimuth alone would be fine: it must not start
  spin(3);
  CHECK(!status().moving && g_lowAz == g_az.motor);
  CHECK(usb("X90000").rfind("error", 0) == 0 && usb("Y30000").rfind("error", 0) == 0 && usb("$J=G53Y0F2000").rfind("error", 0) == 0);
  CHECK(usb("$J=G91G21X2147483647F2000").rfind("error", 0) == 0 && usb("$J=G91G21X-99999999999999999999F2000").rfind("error", 0) == 0);
  spin(11); g_events.clear();                 // the page is heard only 10 s after the last word of a PC
  g_queue.push_back("$J=G91G21Y30000F2000");
  spin(3);
  CHECK(!status().moving && logged("refused: altitude"));
  CHECK_EQ_STR(usb("$R=30,0"), "ok");          // an order in arcminutes, carried out by the board
  spin(2);
  CHECK(!status().moving && usb("$R?").find("failed") != std::string::npos);
  CHECK(usb("$H").rfind("error", 0) == 0);
}
TEST(Random_orders_never_pass_the_limits_nor_turn_both_motors) {
  std::mt19937 g(7);
  int refused = 0, asked = 0;
  for (int i = 0; i < 900; ++i) {
    if (i == 0) fresh();
    if (i == 700 || i == 800) {                   // some rounds close to the limits
      waitIdle(300); spin(1);
      hemy::Limits a = limitsOf(hemy::AxisId::Az), h = limitsOf(hemy::AxisId::Alt);
      bool up = i == 700;
      long x = hemy::unitsFromRaw(hemy::AxisId::Az, up ? a.hi : a.lo), y = hemy::unitsFromRaw(hemy::AxisId::Alt, up ? h.hi : h.lo);
      x += up ? -5000 : hemy::kLight ? 11000 : 5000; y += up ? -4000 : 5000;
      if (hemy::kLight) {                         // it may stand below 40 degrees, where the azimuth is refused; and the low round stays just above
        if (!up) y = 40 * 18000 + 600;
        CHECK_EQ_STR(usb("$J=G53Y" + std::to_string(43 * 18000) + "F3000"), "ok"); waitIdle(300); spin(1);
      }
      CHECK_EQ_STR(usb("$J=G53X" + std::to_string(x) + "Y" + std::to_string(y) + "F3000"), "ok"); waitIdle(300);
    }
    long v = (long)(g() % 1600001) - 800000;
    int f = 500 + g() % 2500;
    std::string c;
    switch (g() % 6) {
      case 0: c = "$J=G53Y" + std::to_string(kLatUnits + v / 2) + "F" + std::to_string(f); break;
      case 1: c = "$J=G53X" + std::to_string(v / 5) + "F" + std::to_string(f); break;
      case 2: c = "$J=G91G21X" + std::to_string(v / 20) + "Y" + std::to_string(-v / 9) + "F" + std::to_string(f); break;
      case 3: c = "!"; break;
      case 4: c = "$J=G91G21Y" + std::to_string(v / 300) + "F" + std::to_string(f); break;
      default: c = "$J=G91G21X" + std::to_string(v / 300) + "Y" + std::to_string(v / 200) + "F" + std::to_string(f);
    }
    ++asked;
    if (usb(c).rfind("error", 0) == 0) ++refused;
    double t = (g() % 9000) / 1000.0;
    for (double d = 0; d < t; d += 1) { spin(std::min(1.0, t - d), 60); usb("?"); }
  }
  waitIdle(300);
  hemy::Limits az = limitsOf(hemy::AxisId::Az), alt = limitsOf(hemy::AxisId::Alt);
  printf("  %d orders, %d refused, azimuth %.2f to %.2f, altitude %.2f to %.2f\n", asked, refused, hemy::azDegrees(g_lowAz), hemy::azDegrees(g_highAz), hemy::altDegrees(g_lowAlt), hemy::altDegrees(g_highAlt));
  CHECK(refused > 20 && refused < asked);
  CHECK(g_lowAz >= az.lo && g_highAz <= az.hi && g_lowAlt >= alt.lo && g_highAlt <= alt.hi);
  CHECK(g_togetherS == 0 && g_az.lost == 0 && g_alt.lost == 0 && g_az.slipped == 0 && g_alt.slipped == 0);
  Status s = status();
  CHECK_NEAR(s.x / 18000, hemy::azDegrees(g_az.motor), 0.03); CHECK_NEAR(s.y / 18000, hemy::altDegrees(g_alt.motor), 0.03);
}
TEST(Nothing_moves_while_the_position_is_not_known) {
  fresh(0, kLat, false);
  CHECK(indiMove(300, 0).rfind("ALERT refused: error: position unknown", 0) == 0);
  CHECK(usb("X300").rfind("error", 0) == 0 && usb("$R=1,1") == "ok");
  spin(3);
  CHECK(g_lowAz == g_highAz && g_lowAlt == g_highAlt);
  CHECK(usb("$BASE=middle").rfind("error", 0) == 0);  // it does not know the latitude yet
  CHECK_EQ_STR(usb(kMiddle), "ok");
  CHECK(indiMove(300, 300) == "OK");
}
TEST(Position_after_a_restart) {
  fresh();
  CHECK(indiMove(1800, 3600) == "OK");
  spin(1);
  Status s = status();
  startBoard();                                   // only the board: KStars opened the USB port
  Status t = status();
  CHECK(t.x == s.x && std::fabs(t.y - s.y) <= 1 && indiMove(300, 0) == "OK");
  spin(1);
  powerOff(); powerOn(); startBoard();            // main switch
  CHECK(usb("$BASE?").find("pos:to-confirm") != std::string::npos);
  CHECK(indiMove(300, 0).find("to confirm") != std::string::npos);
  CHECK_EQ_STR(usb("$BASE=confirm"), "ok");
  CHECK_NEAR(status().x, s.x + 300, 1);
  g_readable = false; g_flash.erase(kFlash + "/readable"); startBoard();  // a board whose drivers cannot be read must ask, too
  CHECK(usb("$BASE?").find("pos:to-confirm") != std::string::npos && usb("$BASE?").find("drivers:not-read") != std::string::npos);
  CHECK_EQ_STR(usb("$BASE=confirm"), "ok");
  CHECK(indiMove(300, 300) == "OK");
  usb("$J=G91G21X30000F2000"); spin(2);
  powerOff(); powerOn(); startBoard();            // cut during a move
  CHECK(usb("$BASE?").find("pos:unknown") != std::string::npos && usb("$BASE=confirm").rfind("error", 0) == 0);
}
TEST(Always_on_its_marks) {
  fresh(0, 45, false);
  CHECK(usb("$BASE=start,marks").rfind("error", 0) == 0);
  if (hemy::kLight) CHECK_EQ_STR(usb("$BASE=middle,45"), "ok");  // a new rod: the place must be told once
  CHECK_EQ_STR(usb("$BASE=latitude,45"), "ok"); CHECK_EQ_STR(usb("$BASE=start,marks"), "ok");
  powerOff(); powerOn(); startBoard();
  CHECK(indiMove(300, 300) == "OK");              // KStars needs nothing else
  CHECK(indiMove(18000, 0) == "OK");
  spin(1); powerOff(); powerOn(); startBoard();   // power cut, nobody touched the wheels: 1 degree off
  CHECK(usb("$BASE?").find(kAzLimitsAfterOneDegree) != std::string::npos);
  startBoard();                                   // KStars opens the USB port: the narrow limits stay
  CHECK(usb("$BASE?").find(kAzLimitsAfterOneDegree) != std::string::npos);
  CHECK_EQ_STR(usb("$BASE=middle"), "ok");
  CHECK(usb("$BASE?").find(kAzLimitsText) != std::string::npos);
  if (hemy::kLight) return;                       // no end switches there
  g_switches = true;                              // an end switch cuts the 12 V in the middle of a move
  g_az.place(7.6);
  CHECK(indiMove(18000, 0).rfind("ALERT", 0) == 0);
  powerOn(); startBoard();
  CHECK(usb("$BASE?").find("pos:unknown") != std::string::npos);
}
TEST(No_restart_makes_a_doubt_disappear) {
  fresh();                                        // the usual evening: last night ended elsewhere, the wheels were turned back
  CHECK(indiMove(54000, 90000) == "OK");          // 3 and 5 degrees
  spin(1); powerOff(); g_az.place(0); g_alt.place(kLat); powerOn();
  for (int i = 0; i < 3; ++i) { startBoard(); CHECK(usb("$BASE?").find("pos:to-confirm") != std::string::npos); }
  CHECK(indiMove(-108000, 0).find("to confirm") != std::string::npos);
  CHECK_EQ_STR(usb(kMiddle), "ok");
  startBoard();
  CHECK(usb("$BASE?").find("pos:known|az:0.0000|alt:" + number(kLat) + ".0000") != std::string::npos);
  usb("$BASE=start,marks");                       // unknown, then moved in bench mode: still unknown
  usb("$J=G91G21X30000F2000"); spin(2); powerOff(); powerOn(); startBoard();
  CHECK(usb("$BASE?").find("pos:unknown") != std::string::npos);
  usb("$BASE=service,on"); usb("$BASE=turn,x,1"); spin(20); usb("$BASE=service,off");
  startBoard(); CHECK(usb("$BASE?").find("pos:unknown") != std::string::npos);
  powerOff(); powerOn(); startBoard(); CHECK(usb("$BASE?").find("pos:unknown") != std::string::npos);
  usb("$BASE=middle"); usb("$BASE=forget"); startBoard();
  CHECK(usb("$BASE?").find("pos:unknown") != std::string::npos);
}
TEST(A_cut_at_any_moment_of_a_move_is_a_lost_position) {
  int missed = 0, tries = 0;
  for (bool alt : {false, true}) for (int n : {600, 3000}) for (double t = 0.25; t < 12; t += 0.3) {
    fresh();
    CHECK(indiMove(300, 300) == "OK"); spin(1);
    usb(std::string("$J=G91G21") + (alt ? "Y" : "X") + std::to_string(n) + "F2000");
    spin(t);
    if (!status().moving) break;
    bool blink = tries % 2; ++tries;              // the 12 V stays away, or comes back at once
    powerOff(); if (blink) powerOn();
    spin(15); powerOn(); spin(8);
    if (usb("$BASE?").find("pos:unknown") == std::string::npos || usb("$BASE=confirm") == "ok") { ++missed; printf("  cut at %.2f s of %d units, blink %d: %s\n", t, n, blink, usb("$BASE?").substr(0, 40).c_str()); }
  }
  printf("  %d cuts, %d not noticed\n", tries, missed);
  CHECK(tries > 20 && missed == 0);
}
TEST(Second_axis_does_not_start_without_12_volts) {
  fresh();
  CHECK(indiMove(300, 300) == "OK"); spin(6);
  powerOff(); spin(0.3);
  usb("$J=G91G21X30000Y30000F2000"); spin(20);
  CHECK(g_alt.lost == 0 && g_az.lost == 0 && !status().moving);
}
TEST(Marks_told_just_after_the_12_volts) {
  fresh(0, kLat, false);
  powerOff(); startBoard(); spin(2);              // the USB cable alone
  powerOn(); spin(1);
  CHECK_EQ_STR(usb(kMiddle), "ok");
  spin(12);
  CHECK(usb("$BASE?").find("pos:known") != std::string::npos && indiMove(300, 0) == "OK");
}
TEST(Drivers_without_12_volts_are_noticed) {
  fresh();
  if (!hemy::kLight) { g_switches = true; g_az.place(7.7); }  // the firmware believes 0: wrong start position
  usb("$J=G91G21X9000F2000");
  if (hemy::kLight) { spin(1); powerOff(); }      // no end switches there: somebody uses the main switch
  spin(5);
  CHECK(!g_vm && !status().moving);
  CHECK(indiMove(300, 0).find("do not answer") != std::string::npos);
  powerOn();
  spin(8);
  CHECK(indiMove(300, 0).find("position unknown") != std::string::npos);
  CHECK(logged("the drivers stopped answering during a move") && logged("the 12 V is back"));
}
TEST(Power_cut_between_two_moves) {
  fresh();
  CHECK(indiMove(300, 0) == "OK");
  spin(0.2); powerOff(); powerOn();               // too short to be seen by the watch
  CHECK(indiMove(300, 0).rfind("ALERT", 0) == 0);
  CHECK(usb("$BASE?").find("pos:to-confirm") != std::string::npos);
}
TEST(Hot_driver) {
  fresh();
  usb("$J=G91G21X30000F2000"); spin(3);
  g_drvStatus[1] = 0xC0000001;
  spin(4);
  CHECK(!status().moving && logged("azimuth driver too hot"));
  CHECK(indiMove(300, 0).find("too hot") != std::string::npos);
  g_drvStatus[1] = 0xC0000000; spin(35);
  CHECK(indiMove(300, 0) == "OK");                // it stopped by itself: the count is still good
  usb("$J=G91G21Y30000F2000"); spin(3);
  g_drvStatus[3] = 0x00000003;                    // the driver has switched off: steps were lost
  spin(4); g_drvStatus[3] = 0; spin(40);
  CHECK(indiMove(0, 300).find("position unknown") != std::string::npos);
}
TEST(Silent_pc) {
  fresh();
  usb("$J=G91G21X" + std::to_string(kFar) + "F2000");
  long before = g_az.motor;
  spin(4); CHECK(g_az.motor - before > 3000);
  spin(3);
  before = g_az.motor;
  CHECK(logged("the PC is silent"));
  spin(3); CHECK(g_az.motor == before);
  CHECK(indiMove(300, 0) == "OK");
}
TEST(Network_link) {
  fresh();
  g_tcp.open = g_tcp.pending = true; spin(0.01);
  CHECK_EQ_STR(tcp("?"), "<Idle|MPos:0.00," + std::to_string(kLatUnits) + ".00,0.00|V:2.4.0|>\r\nok\r\n");
  CHECK_EQ_STR(tcp("$J=G91G21X60000F2000"), "ok\r\n");
  CHECK(tcp("$BASE?wifi").rfind("error", 0) == 0 && usb("$BASE?wifi").rfind("<WIFI", 0) == 0);  // the key of the network stays on USB
  spin(2); g_tcp.open = false; spin(3);
  long at = g_az.motor;
  CHECK(logged("the PC closed the link")); spin(2); CHECK(g_az.motor == at);
  g_tcp.open = g_tcp.pending = true; spin(0.01);
  tcp("$J=G91G21X60000F2000"); spin(1);
  g_tcp.full = true; tcp("?"); spin(3); g_tcp.full = false;  // a network that takes nothing any more
  at = g_az.motor; spin(2); CHECK(g_az.motor == at);
}
TEST(Stop) {
  fresh();
  usb("$J=G91G21X30000Y30000F2000"); spin(3);
  long at = g_az.motor;
  CHECK_EQ_STR(usb("!"), "ok");
  waitIdle();
  CHECK(g_az.motor - at < 1300 && g_lowAlt == g_highAlt);     // slows down, and altitude never starts
  CHECK_NEAR(status().x / 18000, g_az.degrees(), kStopDoubt);
  at = g_az.motor; CHECK_EQ_STR(usb("!"), "ok"); spin(3); CHECK(g_az.motor == at);
  CHECK_EQ_STR(usb("$R=5,5"), "ok"); spin(1); g_stop = g_loopStop = true; spin(4);  // STOP of the page
  long alt = g_alt.motor; spin(4); CHECK(g_alt.motor == alt && !status().moving);
  double a0 = g_az.degrees();
  CHECK(indiMove(-900, 0) == "OK"); CHECK(indiMove(900, 0) == "OK");  // sure again after one round trip
  CHECK_NEAR(arcmin(g_az, a0), 0, kStopError);
}
TEST(Orders_that_follow_too_early_are_queued) {
  fresh();
  CHECK(indiMove(300, 300) == "OK");
  double a0 = g_az.degrees(), h0 = g_alt.degrees();
  usb("$J=G91G21X-600F2000"); spin(0.5); usb("$J=G91G21X300F2000"); usb("$J=G91G21Y-900F2000");
  waitIdle(); spin(1);
  CHECK_NEAR(arcmin(g_az, a0), -1, 0.02); CHECK_NEAR(arcmin(g_alt, h0), -3, 0.02);
}
TEST(Bench_mode) {
  fresh(0, kLat, false);
  CHECK(usb("$BASE=turn,x,0.25").rfind("error", 0) == 0);
  CHECK_EQ_STR(usb("$BASE=service,on"), "ok");
  long at = g_az.motor;
  CHECK_EQ_STR(usb("$BASE=motor,x,1"), "ok"); spin(9);
  CHECK(g_az.motor - at == 3200 && g_driver[1].ma == 600);
  at = g_alt.motor;
  CHECK_EQ_STR(usb("$BASE=turn,y,-1"), "ok"); spin(32);
  CHECK(at - g_alt.motor == kTurnAlt);
  CHECK(usb("$J=G91G21X300F2000").find("service mode") != std::string::npos);
  CHECK(status().x == 0 && status().y == 0);
  usb("$BASE=turn,x,3"); spin(4); usb("!"); spin(2); at = g_az.motor; spin(2); CHECK(g_az.motor == at);
  spin(605, 500);
  CHECK(usb("$BASE?").find("service:0") != std::string::npos);
  fresh(0, 48);                                   // known position: the count goes on
  usb("$BASE=service,on"); usb("$BASE=turn,y,1"); spin(32); usb("$BASE=service,off");
  CHECK_NEAR(status().y / 18000, hemy::altDegrees(kTurnAlt), 0.001);
  CHECK(indiMove(0, -300) == "OK" && g_driver[3].ma == kMaAlt);
}
TEST(Inverted_motor) {
  fresh();
  g_alt.wiredBackward = true;
  usb("$BASE=service,on"); long at = g_alt.motor; usb("$BASE=motor,y,1"); spin(9);
  CHECK(g_alt.motor - at == -3200);
  CHECK_EQ_STR(usb("$BASE=invert,y,1"), "ok"); spin(0.2);
  at = g_alt.motor; usb("$BASE=motor,y,1"); spin(9);
  CHECK(g_alt.motor - at == 3200);
}
TEST(Settings_survive_and_wait_for_the_motors) {
  fresh();
  usb("$J=G91G21X9000F2000"); spin(1);
  const std::string own = hemy::kLight ? "$BASE=rod,124" : "$BASE=load,heavy";
  for (std::string c : {kMiddle, own, std::string("$BASE=forget"), "$BASE=set,0," + number(kLat), std::string("$BASE=service,on")}) CHECK(usb(c).rfind("error: wait", 0) == 0);
  waitIdle(); spin(1);
  if (!hemy::kLight) usb("$BASE=load,heavy");
  usb("$BASE=current," + std::to_string(kMaAzOther) + "," + std::to_string(kMaAltOther)); usb("$BASE=deadzone,y,1900,400");
  startBoard();
  std::string s = usb("$BASE?");
  CHECK(s.find(hemy::kLight ? "|ma:1050,1300|max:1100,1350|dead:2915,78,1900,400" : "load:heavy|ma:1100,1450|dead:900,190,1900,400") != std::string::npos);
  CHECK(indiMove(300, 300) == "OK" && g_driver[1].ma == kMaAzOther && g_driver[3].ma == kMaAltOther);
}
TEST(Two_wire_board_V10) {
  fresh(); g_oneWire = false; startBoard();
  CHECK(usb("$BASE?").find("drivers:ok") != std::string::npos && indiMove(300, -300) == "OK");
}
TEST(Board_that_cannot_be_read) {
  fresh(); g_readable = false; g_flash.erase(kFlash + "/readable"); startBoard();
  usb("$BASE=confirm");
  CHECK(indiMove(3000, -3000) == "OK");
  spin(30); CHECK(!logged("do not answer") && indiMove(300, 0) == "OK");
}
TEST(Clock_starts_again_after_49_days) {
  fresh();
  g_us = 4294967296000ull - 1500000;
  CHECK(indiMove(3000, 3000) == "OK"); CHECK(indiMove(-300, 300) == "OK");
  spin(6); CHECK(g_pin[kEnable] == 1);
}
// TPPA with "Controller aligns": the PC sends the error, the board corrects.
TEST(Alignment_by_the_board_itself) {
  fresh();
  usb("$F=195,367"); usb("$B=X,F,2.0,2.0"); usb("$B=Y,F,2.0,2.0"); usb("$T=1"); usb("$M=30");
  double ea = 14, eh = -11, a0 = g_az.degrees(), h0 = g_alt.degrees(), az = 0, alt = 0;
  std::string l;
  for (int i = 0; i < 40; ++i) {
    az = ea - arcmin(g_az, a0); alt = eh - arcmin(g_alt, h0);
    char c[60]; snprintf(c, sizeof c, "$E=%.3f,%.3f", az, alt); usb(c);
    spin(4); l = usb("$L?");
    if (l.find("outcome:finished") != std::string::npos) break;
  }
  az = ea - arcmin(g_az, a0); alt = eh - arcmin(g_alt, h0);
  printf("  %s\n  true error left: %.2f %.2f arcmin\n", l.c_str(), az, alt);
  CHECK(hypot(az, alt) <= 1.0 && g_togetherS == 0);
}

// test_board <part> <parts>: the parts can run at the same time.
// --- found by the review of the links ------------------------------------------------------------
static void openTcp() { g_tcp.open = g_tcp.pending = true; spin(0.01); }
static long steps() { return g_az.motor + g_alt.motor; }

TEST(Words_that_are_no_order_change_nothing) {
  for (const char *word : {"stop", "STOP", "!"}) {
    fresh();
    usb("$J=G91G21Y60000F2000"); spin(3);
    CHECK_EQ_STR(usb(word), "ok");
    spin(3);
    CHECK(!status().moving && g_driver[3].micro == 16);
  }
  for (const char *word : {"S 2", "CZ2500", "HZ0", "hello"}) {
    fresh();
    usb("$J=G91G21Y60000F2000"); spin(1);
    CHECK_EQ_STR(usb(word), "error: unknown command");
    CHECK(status().moving && g_driver[3].micro == 16 && g_driver[3].ma == kMaAlt);
  }
}
TEST(A_web_page_cannot_give_orders_on_the_network_link) {
  std::string body = "\n$BASE=service,on\n$BASE=turn,y,-3\n";
  for (std::string first : {"POST / HTTP/1.1", "POST /" "$BASE=service,on HTTP/1.1", "\x16\x03\x01 something of TLS", "OPTIONS * HTTP/1.1"}) for (double wait : {0.0, 0.05}) {
    fresh(); openTcp();
    long at = steps();
    g_tcp.toBoard += first + "\r\nHost: 192.168.1.20:2323\r\nConnection: keep-alive\r\n\r\n"; if (wait > 0) spin(wait);
    g_tcp.toBoard += body; spin(20);
    CHECK(steps() == at && usb("$BASE?").find("service:0") != std::string::npos && !ninaTcpClient);
  }
}
TEST(No_move_outlives_the_pc) {
  for (const char *cmd : {"$J=G91G21X60000F2000", "$R=30,30", "$R=0,30"}) for (bool link : {false, true}) {
    fresh(); if (link) openTcp();
    if (link) { tcp(cmd); spin(1); g_tcp.open = false; } else usb(cmd);
    uint64_t t0 = g_us, last = g_us; long m = steps();
    while (g_us - t0 < 40000000ull) { one(); if (steps() != m) { m = steps(); last = g_us; } }
    CHECK((last - t0) / 1e6 < (link ? 1.0 : 6.0) && (logged("the PC is silent") || logged("closed the link")));
    if (cmd[1] == 'R') CHECK(usb("$R?").find("state:failed") != std::string::npos);
  }
  fresh(); openTcp();                             // an alignment fed by the PC
  double a0 = g_az.degrees(), h0 = g_alt.degrees();
  tcp("$M=120"); tcp("$T=1");
  std::string l;
  for (int i = 0; i < 40 && !(l.find("moving_x") != std::string::npos && fabs(atof(l.c_str() + l.find("plan:") + 5)) > 20); ++i) {
    char c[60]; snprintf(c, sizeof c, "$E=%.3f,%.3f", 100 - arcmin(g_az, a0), 90 - arcmin(g_alt, h0)); tcp(c); spin(3); l = tcp("$L?");
  }
  CHECK(l.find("moving_x") != std::string::npos);
  g_tcp.open = false; spin(1); long m = steps(); spin(60);
  CHECK(steps() == m && usb("$L?").find("the PC is gone") != std::string::npos);
}
TEST(Stop_lasts_until_the_pc_starts_again) {
  for (bool page : {false, true}) {
    fresh();
    usb("$B=X,O,0,0"); usb("$M=30");
    for (int i = 0; i < 3; ++i) { usb("$E=14,-11"); spin(1.2); }
    if (page) g_stop = g_loopStop = true; else usb("!");
    spin(3); long m = steps();
    for (int round = 0; round < 2; ++round) { for (int i = 0; i < 6; ++i) { usb("$E=14,-11"); spin(5); } spin(31); }
    CHECK(steps() == m && usb("$L?").find("stopped by hand") != std::string::npos);
    usb("$M=30");                                 // TPPA connects again
    for (int i = 0; i < 6; ++i) { usb("$E=14,-11"); spin(4); }
    CHECK(steps() != m);
  }
  fresh(); long m = steps();                      // the stop comes before the run has begun
  Serial.in += "$E=14,-11\n!\n"; spin(0.5);
  for (int i = 0; i < 4; ++i) { usb("$E=14,-11"); spin(4); }
  CHECK(steps() == m);
}
TEST(A_stop_of_a_hand_move_does_not_block_the_next_alignment) {
  fresh(); usb("$B=X,O,0,0"); usb("$M=30");
  usb("$J=G91G21X9000F2000"); spin(1); usb("!"); spin(3);
  long m = steps();
  for (int i = 0; i < 6; ++i) { usb("$E=14,-11"); spin(4); }
  CHECK(steps() != m);
}
TEST(An_alignment_goes_on_after_a_short_loss_of_the_network) {
  fresh(); openTcp();
  double a0 = g_az.degrees(), h0 = g_alt.degrees(), e = 99;
  tcp("$M=30"); tcp("$T=1");
  for (int i = 0; i < 70 && e > 1; ++i) {
    double x = 25 - arcmin(g_az, a0), y = -20 - arcmin(g_alt, h0);
    char c[60]; snprintf(c, sizeof c, "$E=%.3f,%.3f", x, y); tcp(c); spin(1);
    if (i == 6) { g_tcp.open = false; spin(2); openTcp(); }   // TPPA opens the link again by itself
    for (int k = 0; k < 4; ++k) { spin(1); tcp("$L?"); }       // TPPA asks for news while the board corrects: a silence of 5 s would stop a long move
    e = std::hypot(25 - arcmin(g_az, a0), -20 - arcmin(g_alt, h0));
  }
  CHECK(e <= 1 && logged("closed the link"));
}
TEST(A_relative_move_says_when_it_did_not_arrive) {
  for (const char *c : {"$R=0,10", "$R=10,0", "$R=10,10"}) for (bool back : {false, true}) {
    fresh(); spin(1); powerOff(); if (back) powerOn();
    usb(c); spin(4);
    CHECK(usb("$R?").find("state:failed") != std::string::npos);
  }
  fresh(); usb("$R=0,20"); spin(2); g_drvStatus[3] = 0xC0000001; spin(6); g_drvStatus[3] = 0;
  CHECK(usb("$R?").find("state:failed") != std::string::npos);
  fresh(); usb("$R=20,0"); spin(2); powerOff(); spin(8); powerOn();
  CHECK(usb("$R?").find("state:failed") != std::string::npos);
  fresh(); usb("$R=6,-4"); for (int i = 0; i < 20; ++i) { spin(1); usb("$R?"); }
  CHECK(usb("$R?").find("state:done|az:6.00|alt:-4.00") != std::string::npos);
  usb("$R=0.02,0"); spin(1);                      // less than the motor can place
  CHECK(usb("$R?").find("state:done") != std::string::npos);
  usb("$BASE=set," + number(kAzEnd - 0.1) + "," + number(kLat)); usb("$R=20,0"); spin(1);
  CHECK(usb("$R?").find("beyond the soft limits") != std::string::npos);
}
TEST(A_small_move_after_stop_does_not_finish_the_long_one) {
  for (double wait : {0.02, 0.3, 0.6, 1.4}) {
    fresh(); usb("$J=G91G21Y36000F3000"); spin(3); usb("!");
    double at = g_alt.degrees();
    spin(wait); usb("$J=G91G21Y-3000F3000"); waitIdle(); spin(1);
    CHECK(g_alt.degrees() < at + 0.15 && std::fabs(status().y / 18000 - g_alt.degrees()) < 0.012);
  }
}
TEST(Inverting_a_motor_asks_for_the_marks_again) {
  fresh(); g_az.wiredBackward = true;
  CHECK(indiMove(18000, 0) == "OK");
  usb("$BASE=invert,x,0"); CHECK(usb("$BASE?").find("pos:known") != std::string::npos);  // nothing changed
  CHECK_EQ_STR(usb("$BASE=invert,x,1"), "ok");
  CHECK(indiMove(-1000, 0).find("position unknown") != std::string::npos);
  g_az.place(0); usb(kMiddle); usb("$J=G91G21X9000F2000"); waitIdle(); spin(1);
  CHECK_NEAR(g_az.degrees(), 0.5, kStopDoubt);
}
TEST(No_false_position_when_the_board_started_without_12_volts) {
  fresh(); CHECK(usb("$BASE?").find("drivers:ok") != std::string::npos); spin(1);
  powerOff(); startBoard();                       // USB plugged in, START not pushed
  usb("$BASE=confirm");
  CHECK(indiMove(36000, 0).find("12 V") != std::string::npos);
  powerOn(); spin(12); usb("$BASE=confirm");
  CHECK_NEAR(status().x / 18000, g_az.degrees(), std::max(0.03, kStopDoubt));
  CHECK(indiMove(3000, 0) == "OK");
}
TEST(No_false_position_on_the_very_first_day) {
  fresh(0, kLat, false); g_flash.clear(); powerOff(); startBoard();   // new board on the USB cable, its drivers never read yet
  usb(kMiddle); indiMove(36000, 0); spin(1);
  powerOn(); spin(12);
  CHECK(usb("$BASE?").find("pos:unknown") != std::string::npos && usb("$BASE=confirm").rfind("error", 0) == 0);
}
TEST(An_alignment_of_the_board_stops_when_the_usb_cable_is_pulled) {
  fresh(); double a0 = g_az.degrees(), h0 = g_alt.degrees(); std::string l;
  usb("$M=30"); usb("$T=1");
  for (int i = 0; i < 40 && !(l.find("moving_x") != std::string::npos && fabs(atof(l.c_str() + l.find("plan:") + 5)) > 15); ++i) {
    char c[60]; snprintf(c, sizeof c, "$E=%.3f,%.3f", 60 - arcmin(g_az, a0), -60 - arcmin(g_alt, h0)); usb(c);
    for (int k = 0; k < 10 && !(l.find("moving_x") != std::string::npos && fabs(atof(l.c_str() + l.find("plan:") + 5)) > 15); ++k) { spin(0.3); l = usb("$L?"); }
  }
  CHECK(l.find("moving_x") != std::string::npos);
  spin(7); long m = steps(); spin(30);
  CHECK(steps() == m && logged("the PC is silent"));
}
TEST(Marks_forgotten_on_several_evenings) {
  fresh(); usb("$BASE=latitude," + number(kLat)); usb("$BASE=start,marks");
  CHECK(indiMove(28800, 0) == "OK"); spin(1);
  for (long m : {34200L, 34200L}) { powerOff(); powerOn(); startBoard(); indiMove(m, 0); spin(1); }
  powerOff(); powerOn(); startBoard(); g_switches = true;
  CHECK(indiMove(60000, 0).rfind("ALERT", 0) == 0 && g_az.degrees() < kAzEnd && g_az.slipped == 0);
}
TEST(The_limit_holds_for_an_order_that_follows_stop) {
  long lo = limitsOf(hemy::AxisId::Az).lo;
  // The first place is about the lowest one that a move from above can reach, because it ends by coming up; the second is lower.
  std::string near = "$J=G53X-124900F2000", low = "$J=G53X-125500F2000";
  if (hemy::kLight) {
    long units = hemy::unitsFromRaw(hemy::AxisId::Az, lo + kApproachAz - kReliefAz) + 10;
    near = "$J=G53X" + std::to_string(units) + "F2000"; low = "$J=G53X" + std::to_string(units - 600) + "F2000";
  }
  for (double gap : {0.0, 0.2, 0.4, 0.6, 0.8}) for (double t = 0.3; t < 9; t += 0.05) {
    fresh(hemy::kLight ? -5.3 : -6.5, kLat); CHECK_EQ_STR(usb(near), "ok"); spin(t); if (!status().moving) break;
    usb("!"); spin(gap); usb(low); waitIdle();
    if (g_lowAz < lo) { CHECK(false); break; }
  }
  for (double t : {2.0, 3.0, 4.0}) {              // and "ok" means that it goes there
    fresh(); usb("$J=G53X-30000F2000"); spin(t); usb("!"); while (status().moving && xAxis.stepper.speed() != 0) spin(0.05);
    spin(0.1); std::string r = usb("$J=G53X9000F2000"); waitIdle(); spin(1);
    CHECK(r != "ok" || std::fabs(status().x - 9000) < 1);
  }
}
TEST(Soft_limits_count_the_hidden_legs) {
  for (auto id : {hemy::AxisId::Az, hemy::AxisId::Alt}) {
    bool az = id == hemy::AxisId::Az; char c = az ? 'X' : 'Y'; hemy::Limits l = limitsOf(id);
    long over = !hemy::kLight ? 100 : az ? 50 : -50;  // less than the relief: the last leg would pass the limit
    auto go = [&](long raw) { return usb(std::string("$J=G53") + c + std::to_string(hemy::unitsFromRaw(id, raw)) + "F2000"); };
    double lo = hemy::degreesFromRaw(id, l.lo), hi = hemy::degreesFromRaw(id, l.hi);
    fresh(az ? lo + 0.2 : 0, az ? kLat : lo + 0.4); CHECK(go(l.lo + 200).rfind("error", 0) == 0);
    fresh(az ? hi - 0.2 : 0, az ? kLat : hi - 0.3); CHECK(go(l.hi - over).rfind("error", 0) == 0);
    CHECK(go(l.hi - 500) == "ok"); waitIdle(); CHECK((az ? g_highAz : g_highAlt) <= l.hi);
  }
}
TEST(Stop_forgets_the_order_that_waits) {
  fresh(); usb("$J=G91G21X9000F2000"); spin(1); usb("$J=G91G21X9000F2000"); usb("$J=G91G21Y9000F2000");
  usb("!"); spin(3); long a = steps(); spin(20);
  CHECK(steps() == a && !status().moving);
}
TEST(Direct_moves_stop_too_when_the_pc_is_silent) {
  fresh(); usb("X60000"); spin(8); long a = steps(); spin(3);
  CHECK(steps() == a && logged("the PC is silent"));
}
TEST(A_page_order_refused_on_one_axis_moves_nothing) {
  fresh(kAzEnd - 0.1, kLat); spin(11); g_events.clear();
  g_queue.push_back("$J=G91G21X-600Y900000F2000"); spin(3);
  CHECK(!xAxis.stepper.isRunning() && g_lowAz == g_highAz && logged("refused: altitude"));
}
TEST(Heavy_load_gives_1400_mA) {
  if (hemy::kLight) { fresh(); CHECK(usb("$BASE=load,heavy").rfind("error: this base has no load setting", 0) == 0); return; }
  fresh(); usb("$BASE=load,heavy"); CHECK(usb("$BASE?").find("ma:1400,1400") != std::string::npos);
  CHECK(indiMove(300, 300) == "OK" && g_driver[1].ma == 1400 && g_driver[3].ma == 1400 && g_driver[3].hold == 0.10f);
}
TEST(Speed_and_ramp) {
  fresh(); usb("$J=G91G21Y60000F3000"); while (g_pin[kEnable]) one();
  double on = g_us / 1e6; long at = g_alt.motor; while (g_alt.motor == at) one();
  CHECK(g_us / 1e6 - on >= 0.19);                 // the driver measures its motor first
  spin(0.5); CHECK(g_alt.motor - at < 600);
  spin(2.5); usb("?"); at = g_alt.motor; spin(1); CHECK(g_alt.motor - at <= 3010 && g_alt.motor - at > (hemy::kLight ? 2500 : 2900));  // F3000 is 2610 steps/s on the light base
  usb("!"); spin(3);
  usb("$BASE=service,on"); usb("$BASE=motor,x,1"); double t0 = g_us / 1e6;
  while (xAxis.stepper.isRunning()) spin(0.01);
  CHECK(g_us / 1e6 - t0 > 6.4);
}
TEST(A_bench_move_cancels_the_saved_position) {
  fresh(); CHECK(indiMove(300, 0) == "OK"); spin(1); powerOff(); powerOn(); startBoard();
  CHECK(usb("$BASE?").find("pos:to-confirm") != std::string::npos);
  usb("$BASE=service,on"); CHECK_EQ_STR(usb("$BASE=turn,x,0.5"), "ok"); spin(10); usb("$BASE=service,off");
  CHECK(usb("$BASE=confirm").rfind("error", 0) == 0);
}
TEST(A_hot_driver_gets_30_seconds_to_cool) {
  fresh(); g_drvStatus[1] = 0xC0000001; spin(3); g_drvStatus[1] = 0xC0000000; spin(10);
  CHECK(indiMove(300, 0).find("too hot") != std::string::npos);
  usb("$BASE=service,on"); CHECK(usb("$BASE=motor,x,1").find("too hot") != std::string::npos);
  spin(25); CHECK_EQ_STR(usb("$BASE=motor,x,1"), "ok");
}
TEST(Each_finished_move_leaves_the_screw_wound_the_same_way) {
  auto wound = [](const MotorModel &m, long relief) { return std::fabs(m.loaded - m.motor - (relief - m.deadZone / 2)) <= 2; };
  fresh(); g_az.deadZone = kDeadAzWorst; g_az.loaded = g_az.motor + kDeadAzWorst / 2; g_alt.loaded = g_alt.motor + kDeadAlt / 2;  // the owner came down with the wheels
  CHECK(indiMove(90, 90) == "OK" && wound(g_az, kReliefAz) && wound(g_alt, kReliefAlt));
  usb("$J=G91G21X-9000F2000"); spin(3); usb("!"); waitIdle();
  CHECK(indiMove(90, 0) == "OK" && wound(g_az, kReliefAz));
}
TEST(A_tenth_of_an_arcminute_moves_the_telescope) {
  fresh(); CHECK(indiMove(300, 300) == "OK"); double a = g_az.degrees(), h = g_alt.degrees();
  CHECK(indiMove(30, 30) == "OK"); CHECK_NEAR(arcmin(g_az, a), 0.1, 0.02); CHECK_NEAR(arcmin(g_alt, h), 0.1, 0.02);
}
TEST(Every_allowed_dead_zone_is_fast_enough_for_kstars) {
  double worst = 0;
  std::vector<std::string> tunings = {"900,190", "2000,430", "2600,500", "3000,600", "3000,1000"};
  if (hemy::kLight) tunings.push_back("4000,1000");
  for (const std::string &t : tunings) for (int f : {800, 1000, 2000, 3000}) {
    fresh();
    for (const char *a : {"x", "y"}) CHECK_EQ_STR(usb(std::string("$BASE=deadzone,") + a + "," + t), "ok");
    for (long n : {-15L, -60L, -300L, 300L, -900L, -9000L}) {
      double s = 0; std::string r = indiMove(n, n, f, &s);
      double allowed = 2 * (labs(n) / (double)f + f / 1000.0) + 10;
      if (allowed - s < worst || worst == 0) worst = allowed - s;
      if (r != "OK") { CHECK(false); printf("  dead zone %s F%d %ld: %s\n", t.c_str(), f, n, r.c_str()); waitIdle(); }
    }
  }
  printf("  shortest time left: %.0f s\n", worst);
  CHECK_EQ_STR(usb(hemy::kLight ? "$BASE=deadzone,x,4100,600" : "$BASE=deadzone,x,3100,600").substr(0, 5), "error");
}
TEST(The_network_link_cannot_change_the_wifi) {
  fresh(); openTcp();
  for (const char *c : {"$BASE=wifi,off", "$BASE=wifi,on", "$BASE=wifi-join,Other,12345678", "$BASE?wifi"}) CHECK(tcp(c).rfind("error: on the USB port only", 0) == 0);
  CHECK(usb("$BASE?wifi").find("SECRET") != std::string::npos);
  Serial.out.clear(); startBoard();
  CHECK(Serial.out.find("SECRET") == std::string::npos);  // KStars may write the first lines in its log
}
TEST(The_update_mark_is_the_name_of_this_build) {
  fresh();
  CHECK_EQ_STR(kImageMark, "HEMY-IMAGE:" + kName);
  CHECK(usb("$I?").find("|board:" + kName + "|") != std::string::npos);
}
#if HEMY_BASE_LIGHT
#include "test_light.h"
#endif

int main(int argc, char **argv) {
  setvbuf(stdout, nullptr, _IOLBF, 0);  // a test that hangs must leave its name
  int part = argc > 2 ? atoi(argv[1]) : 0, parts = argc > 2 ? atoi(argv[2]) : 1;
  std::vector<TtCase> mine;
  for (size_t i = 0; i < ttRegistry().size(); ++i) if ((int)(i % parts) == part) mine.push_back(ttRegistry()[i]);
  ttRegistry() = mine;
  return ttRunAll();
}
