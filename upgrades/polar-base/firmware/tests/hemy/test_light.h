// Tests of the Polar Base Light alone. Included by test_board.cpp, which has the helpers.
#pragma once

static bool says(const char *field) { return usb("$BASE?").find(field) != std::string::npos; }
static bool refused(const std::string &order, const char *reason) {
  std::string r = usb(order);
  if (r.rfind("error: ", 0) == 0 && r.find(reason) != std::string::npos) return true;
  printf("  %s -> %s\n", order.c_str(), r.c_str());
  return false;
}

// A base on another rod. Back to the usual one at the end of the test.
struct OnRod {
  explicit OnRod(int mm) { g_rod = mm; }
  ~OnRod() { g_rod = kRodInUse; }
};

TEST(Light_plus_is_clockwise_on_the_azimuth_shaft_and_anticlockwise_on_the_altitude_shaft) {
  CHECK(angleFromShaft(hemy::AxisId::Az, 1) == 1 && angleFromShaft(hemy::AxisId::Alt, 1) == -1);
  fresh();                                        // nothing inverted, motors as described in geometry_light.h
  long x = g_az.motor, y = g_alt.motor;
  usb("$BASE=service,on"); usb("$BASE=motor,x,1"); spin(9); usb("$BASE=motor,y,1"); spin(9);
  CHECK(g_pin[g_az.dirPin] == 1 && g_pin[g_alt.dirPin] == 0);
  CHECK(g_az.motor - x == 3200 && g_alt.motor - y == 3200);
  CHECK(g_az.degrees() > 0.1 && g_alt.degrees() > kLat + 0.1);
  fresh(); usb("$BASE=invert,y,1"); usb("$BASE=service,on"); usb("$BASE=motor,y,1"); spin(9);  // the setting of the owner turns it over
  CHECK(g_pin[g_alt.dirPin] == 1 && g_alt.motor - y == -3200);
}
TEST(Light_an_order_that_waits_at_the_start_goes_the_right_way) {
  fresh(); CHECK(indiMove(300, 300) == "OK"); spin(1);
  double h = g_alt.degrees();
  Serial.in += "$J=G91G21Y3000F2000\n"; startBoard(); spin(1); waitIdle();   // already there when the board starts again
  CHECK(!status().moving && g_alt.degrees() >= h - 1e-6);
}
TEST(Light_the_rod_must_be_told_first) {
  OnRod none(0);
  fresh(0, 43, false);
  CHECK(says("|rod:unknown|") && says("|limits:-6.00,6.00,none,none|") && says("blocked:rod not known"));
  for (const char *c : {"$J=G91G21X300F2000", "$J=G91G21Y300F2000", "X300", "$BASE=middle,43", "$BASE=middle", "$BASE=set,0,43", "$BASE=gap,30.4", "$BASE=gap,30.4,middle", "$BASE=latitude,43"}) CHECK(refused(c, "rod not known"));
  for (const char *c : {"$BASE=rod", "$BASE=rod,", "$BASE=rod,86", "$BASE=rod,90", "$BASE=rod,104.5", "$BASE=rod,-104", "$BASE=rod,1e30"}) CHECK(usb(c).rfind("error", 0) == 0);
  CHECK_EQ_STR(usb("$BASE=service,on"), "ok");    // motors on the table, before anything else
  long y = g_alt.motor;
  CHECK_EQ_STR(usb("$BASE=motor,y,1"), "ok"); spin(9); CHECK(g_alt.motor - y == 3200);
  usb("$BASE=service,off"); g_alt.place(43);
  CHECK_EQ_STR(usb("$BASE=rod,104"), "ok");
  CHECK(refused("$J=G91G21X300F2000", "position unknown"));
  CHECK_EQ_STR(usb("$BASE=middle,43"), "ok");
  CHECK(indiMove(300, 300) == "OK"); spin(1);
  startBoard();                                   // saved
  CHECK(says("|rod:104|") && says("pos:known"));
  CHECK_EQ_STR(usb("$BASE=rod,104"), "ok"); CHECK(says("pos:known"));  // the same rod changes nothing
  usb("$BASE=start,marks"); CHECK(says("start:marks"));
  CHECK_EQ_STR(usb("$BASE=rod,124"), "ok");       // another rod: nothing of the old one is left
  CHECK(says("pos:unknown") && says("start:ask") && says("marks:0.000") && says("|rod:124|"));
  for (const char *c : {"$BASE=middle", "$BASE=start,marks"}) CHECK(refused(c, "send gap,MM,middle first"));  // no example of a latitude: it may be impossible with this rod
  CHECK(refused("$BASE=confirm", "no saved position"));
  startBoard(); CHECK(says("pos:unknown") && says("|rod:124|"));
  powerOff(); powerOn(); startBoard(); CHECK(says("pos:unknown"));
}
TEST(Light_a_known_position_without_a_rod_is_not_taken) {
  fresh(); CHECK(indiMove(300, 300) == "OK"); spin(1);
  g_flash.erase(kFlash + "/rod"); startBoard();   // damaged memory
  CHECK(says("pos:unknown") && refused("$J=G91G21X300F2000", "rod not known"));
}
TEST(Light_limits_of_the_altitude) {
  struct { int rod; double low, high, stopLow, stopHigh; const char *text; } t[] = {
      {87, 49.4, 65.1, 48.501, 65.500, "|limits:-6.00,6.00,none,none|"}, {104, 36.1, 50.9, 35.259, 51.213, "|limits:-6.00,6.00,36.10,50.90|"}, {124, 20.0, 38.2, 18.396, 38.527, "|limits:none,none,none,none|"}};
  for (auto &c : t) {
    OnRod rod(c.rod);
    hemy::Range stops = hemy::altStops(c.rod);
    CHECK_NEAR(stops.lo, c.stopLow, 0.001); CHECK_NEAR(stops.hi, c.stopHigh, 0.001);
    CHECK_NEAR(hemy::rodOf(c.rod)->from, c.low, 1e-9); CHECK_NEAR(hemy::rodOf(c.rod)->to, c.high, 1e-9);
    fresh(0, (c.low + c.high) / 2);
    CHECK(says(c.text));
    // A declared place outside the metal stops is a mistake: wrong rod, or wrong measure.
    CHECK(refused("$BASE=set,0," + number(c.stopHigh + 0.1), "with the rod of") && refused("$BASE=gap," + number(hemy::gapStops(c.rod).hi + 0.1), "with the rod of") && says("pos:known"));
    if (c.rod != 104) continue;                   // the others have no motor
    // As near to the limits as the PC can ask.
    for (bool up : {true, false}) {
      hemy::Limits h = limitsOf(hemy::AxisId::Alt);
      long to = hemy::unitsFromRaw(hemy::AxisId::Alt, up ? h.hi - 30 : h.lo + kApproachAlt + 30);
      CHECK(refused("$J=G53Y" + std::to_string(up ? hemy::unitsFromRaw(hemy::AxisId::Alt, h.hi) + 40 : hemy::unitsFromRaw(hemy::AxisId::Alt, h.lo) - 40) + "F3000", "altitude: beyond the soft limits"));
      CHECK_EQ_STR(usb("$J=G53Y" + std::to_string(to) + "F3000"), "ok"); waitIdle(300); spin(1);
      double room = std::fabs(hemy::altRaw(up ? stops.hi : stops.lo) - (up ? g_highAlt : g_lowAlt)) / kTurnAlt;  // turns of the wheel before the metal
      CHECK(room >= (up ? 0.41 : 1.04) && room < (up ? 0.43 : 1.07));
    }
    CHECK(g_alt.slipped == 0 && g_alt.degrees() < 50.9);
  }
  OnRod rod(104); fresh();
  CHECK_EQ_STR(usb("$J=G53Y1080000F2000"), "error: altitude: beyond the soft limits (36.1 to 50.9 degrees)");
  CHECK_EQ_STR(usb("$J=G53X110000F2000"), "error: azimuth: beyond the soft limits (-6 to 6 degrees)");
  CHECK_EQ_STR(usb("$BASE=set,0,52"), "error: with the rod of 104 mm the latitude is 35.3 to 51.2 degrees");
}
TEST(Light_azimuth_motor_only_from_40_degrees) {
  fresh(0, 41); CHECK(says("|limits:-6.00,6.00,36.10,50.90|") && indiMove(3000, 300) == "OK");
  CHECK(indiMove(0, -36000) == "OK"); spin(1);     // 2 degrees down, by the altitude motor alone
  CHECK(says("|limits:none,none,36.10,50.90|") && says("blocked:no"));
  long x = g_az.motor, y = g_alt.motor;
  for (const char *c : {"$J=G91G21X300F2000", "$J=G91G21X-300Y300F2000", "$J=G53X0F2000", "X300"}) CHECK(refused(c, "azimuth: by hand only below 40 degrees"));
  spin(2); CHECK(!status().moving && g_az.motor == x && g_alt.motor == y);
  startBoard(); CHECK(says("pos:known") && refused("$J=G91G21X300F2000", "by hand only below 40"));   // also after a restart
  usb("$M=30"); usb("$E=14,-11");                  // the board aligns by itself: it ends with the reason
  std::string l; for (int i = 0; i < 20 && l.find("phase:ended") == std::string::npos; ++i) { usb("$E=14,-11"); spin(3); l = usb("$L?"); }
  if (l.find("by hand only") == std::string::npos) printf("  %s\n", l.c_str());
  CHECK(l.find("phase:ended") != std::string::npos && l.find("by hand only below 40") != std::string::npos && g_az.motor == x);
  CHECK(indiMove(0, 36000) == "OK"); spin(1);      // up again: the azimuth is back
  CHECK(says("|limits:-6.00,6.00,") && indiMove(300, 0) == "OK");
  fresh(0, 40); CHECK(indiMove(300, 0) == "OK");
  fresh(0, 39.99); CHECK(refused("$J=G91G21X300F2000", "below 40"));
  CHECK_EQ_STR(usb("$BASE=set,0,43"), "ok"); CHECK(indiMove(300, 0) == "OK");
}
TEST(Light_rods_of_87_and_124_mm_leave_the_altitude_to_the_hand) {
  { OnRod low(124); fresh(0, 30); for (const char *c : {"$J=G91G21Y300F2000", "$J=G91G21X300F2000", "$BASE=turn,y,0.5"}) CHECK(refused(c, "by hand only")); CHECK_EQ_STR(usb("$J=G91G21X0Y0F2000"), "ok"); }
  OnRod rod(87);
  fresh(0, 55);
  CHECK(says("|rod:87|") && says("|limits:-6.00,6.00,none,none|") && says("blocked:no"));
  for (const char *c : {"$J=G91G21Y300F2000", "$J=G53Y900000F2000", "$J=G91G21X300Y300F2000", "$J=G91G21X300Y-3F2000", "Y-300", "$BASE=turn,y,0.5", "$BASE=motor,y,1"}) CHECK(refused(c, "altitude: by hand only with this rod"));
  usb("$BASE=service,on"); CHECK(refused("$BASE=motor,y,1", "by hand only")); usb("$BASE=service,off");
  spin(3); CHECK(!status().moving && g_lowAz == g_highAz && g_lowAlt == g_highAlt);
  CHECK(indiMove(3000, 0) == "OK" && indiMove(-600, 0) == "OK");
  CHECK_EQ_STR(usb("$J=G91G21X300Y0F2000"), "ok"); waitIdle();  // no altitude asked: nothing to refuse
  CHECK_EQ_STR(usb("$R=2,0"), "ok"); for (int i = 0; i < 12; ++i) { spin(1); usb("$R?"); } CHECK(usb("$R?").find("state:done") != std::string::npos);
  CHECK_EQ_STR(usb("$R=0,2"), "ok"); spin(3); CHECK(usb("$R?").find("by hand only") != std::string::npos);
  CHECK(g_lowAlt == g_highAlt && g_alt.lost == 0);
  CHECK_EQ_STR(usb("$BASE=gap,14.4"), "ok"); CHECK(says("alt:54.9") || says("alt:55.0"));
  // An alignment by the board: a small move of the azimuth, then the end with the reason (README.md).
  fresh(0, 55); usb("$F=195,367"); usb("$T=1"); usb("$M=30");
  double a0 = g_az.degrees();
  std::string l;
  for (int i = 0; i < 40 && l.find("phase:ended") == std::string::npos; ++i) {
    char c[60]; snprintf(c, sizeof c, "$E=%.3f,-11", 14 - arcmin(g_az, a0)); usb(c); spin(4); l = usb("$L?");
  }
  if (l.find("by hand only") == std::string::npos) printf("  %s\n", l.c_str());
  CHECK(l.find("phase:ended") != std::string::npos && l.find("by hand only") != std::string::npos);
  CHECK(fabs(arcmin(g_az, a0)) < 10 && g_lowAlt == g_highAlt && !status().moving);
}
TEST(Light_gap_measured_with_a_caliper) {
  // From the geometry: tests/check_geometry.py compares the same numbers with the table of upgrades/polar-base-light/use.md
  struct { double lat, gap; } t[] = {{20, 58.3}, {25, 52.5}, {30, 46.6}, {35, 40.4}, {40, 34.1}, {43, 30.3}, {45, 27.7}, {48, 23.8}, {50, 21.1}, {55, 14.4}, {60, 7.6}, {65, 0.7}};
  for (auto &c : t) {
    OnRod rod(c.lat < 36 ? 124 : c.lat <= 50 ? 104 : 87);
    fresh(0, c.lat, false);
    CHECK_EQ_STR(usb("$BASE=gap," + number(c.gap) + ",middle"), "ok");
    CHECK_NEAR(hemy::altDegrees(stepY.rawPosition()), c.lat, 0.05);
    CHECK(status().x == 0 && says(("|gap:" + number(c.gap)).c_str()));
  }
  fresh(0, 48, false);
  CHECK(refused("$BASE=gap,24", "azimuth not known"));                    // never guessed
  CHECK(refused("$BASE=gap,19.4,middle", "the gap is 19.5 to 40.1 mm") && refused("$BASE=gap,40.2,middle", "the gap is 19.5 to 40.1 mm"));
  for (const char *c : {"$BASE=gap", "$BASE=gap,", "$BASE=gap,-1", "$BASE=gap,2x", "$BASE=gap,24,center", "$BASE=gap,24,middle,1", "$BASE=gap,nan"}) CHECK(usb(c).rfind("error", 0) == 0);
  CHECK_EQ_STR(usb("$BASE=gap,23.8,middle"), "ok"); CHECK_EQ_STR(usb("$BASE=start,marks"), "ok");
  CHECK(indiMove(18000, 0) == "OK");
  CHECK_EQ_STR(usb("$BASE=gap,27.7"), "ok");                              // measured again: the azimuth is kept
  CHECK_NEAR(status().x, 18000, 1); CHECK_NEAR(status().y / 18000, 45, 0.05);
  spin(1); powerOff(); powerOn(); startBoard();                           // the marks are those of "gap,23.8,middle": 3 degrees away
  CHECK(says("pos:to-confirm") && refused("$BASE=gap,27.7", "azimuth not known"));
  CHECK_EQ_STR(usb("$BASE=confirm"), "ok");
}
TEST(Light_every_gap_of_a_rod_can_be_the_place_at_power_up) {
  // Also the last degree before a metal stop, below 20 and above 65 degrees.
  struct { int rod; double gap, lat; } t[] = {{87, 0, 65.50}, {87, 0.5, 65.14}, {87, 23.1, 48.50}, {104, 19.5, 51.21}, {104, 40.1, 35.26}, {124, 36, 38.53}, {124, 60.0, 18.48}, {124, 60.1, 18.40}};
  for (auto &c : t) {
    OnRod rod(c.rod);
    fresh(0, c.lat, false);
    CHECK_EQ_STR(usb("$BASE=gap," + number(c.gap) + ",middle"), "ok");
    CHECK_EQ_STR(usb("$BASE=start,marks"), "ok"); CHECK_EQ_STR(usb("$BASE=middle"), "ok");
    CHECK_NEAR(hemy::altDegrees(stepY.rawPosition()), c.lat, 0.01);
    spin(1); powerOff(); powerOn(); startBoard();
    CHECK(says("pos:known") && says("start:marks"));
    CHECK_NEAR(hemy::altDegrees(stepY.rawPosition()), c.lat, 0.01);
    if (c.rod != 104) continue;
    bool top = c.lat > (hemy::altRange(c.rod).lo + hemy::altRange(c.rod).hi) / 2;  // outside the soft limits: only the way back is open
    CHECK(refused(top ? "$J=G91G21Y300F2000" : "$J=G91G21Y-300F2000", "altitude: beyond the soft limits"));
    CHECK(indiMove(0, top ? -45000 : 45000) == "OK" && g_alt.slipped == 0);
  }
}
TEST(Light_a_small_error_of_the_gap_does_not_reach_a_metal_stop) {
  for (double error : {-0.3, 0.3}) {              // mm. More than 0.4 does: there is not more room at the high stop
    double real = 43;
    fresh(error > 0 ? 0.5 : -0.5, real, false);                           // and the two plates were not quite flush
    char c[60]; snprintf(c, sizeof c, "$BASE=gap,%.2f,middle", hemy::gapFromLatitude(real) + error); CHECK_EQ_STR(usb(c), "ok");
    hemy::Limits a = limitsOf(hemy::AxisId::Az), h = limitsOf(hemy::AxisId::Alt);
    for (long y : {h.hi - 20, h.lo + kApproachAlt + 20, hemy::rawFromUnits(hemy::AxisId::Alt, kLatUnits)}) { CHECK_EQ_STR(usb("$J=G53Y" + std::to_string(hemy::unitsFromRaw(hemy::AxisId::Alt, y)) + "F3000"), "ok"); waitIdle(300); }
    for (long x : {a.hi - kReliefAz - 20, a.lo + kApproachAz - kReliefAz + 20}) { CHECK_EQ_STR(usb("$J=G53X" + std::to_string(hemy::unitsFromRaw(hemy::AxisId::Az, x)) + "F3000"), "ok"); waitIdle(300); }
    CHECK(g_alt.slipped == 0 && g_az.slipped == 0);
  }
}
TEST(Light_a_motor_that_slips_at_a_metal_stop) {
  // No end switches and no stall detection: the firmware does not notice, and says so nowhere. What must
  // hold: the motor stops asking after the way it was told, its current goes off, and the caliper puts it right.
  struct { double real, told, by; } t[] = {{49, 43, 5}, {37, 45, -6}};    // sleeve on the yoke, then nut on the tip of the rod
  for (auto &c : t) {
    fresh(0, c.real, false);
    CHECK_EQ_STR(usb("$BASE=middle," + number(c.told)), "ok");
    std::string r = indiMove(0, lround(c.by * 18000));
    CHECK(r == "OK" && g_alt.slipped > kTurnAlt);
    CHECK_NEAR(status().y / 18000, c.told + c.by, 0.001);                 // what it believes
    hemy::Range stops = hemy::altStops(kRodInUse);
    CHECK_NEAR(hemy::altDegrees(g_alt.motor), c.by > 0 ? stops.hi : stops.lo, 0.04);  // where it is
    spin(6); CHECK(g_pin[kEnable] == 1);
    long slipped = g_alt.slipped;
    char gap[60]; snprintf(gap, sizeof gap, "$BASE=gap,%.1f", hemy::gapFromLatitude(hemy::altDegrees(g_alt.motor))); CHECK_EQ_STR(usb(gap), "ok");
    CHECK(refused("$J=G91G21Y" + std::to_string(c.by > 0 ? 600 : -600) + "F2000", "altitude: beyond"));  // the limit holds again
    CHECK(indiMove(0, c.by > 0 ? -36000 : 36000) == "OK" && g_alt.slipped == slipped);
    CHECK_NEAR(status().y / 18000, hemy::altDegrees(g_alt.motor), 0.08);
  }
  for (int way : {1, -1}) {                       // azimuth: the slot on a hold-down screw
    fresh(4 * way, kLat, false);
    CHECK_EQ_STR(usb(kMiddle), "ok");             // but it was not in its middle
    CHECK(indiMove(way * 81000, 0) == "OK" && g_az.slipped > 9600);
    CHECK_NEAR(hemy::azDegrees(g_az.motor), way * 6.56, 0.6);             // the way back up at the end goes away from the low stop
    spin(6); CHECK(g_pin[kEnable] == 1);
    g_az.place(0); long slipped = g_az.slipped;   // switched off, turned back by hand, told again
    CHECK_EQ_STR(usb(kMiddle), "ok");
    CHECK(indiMove(way * 18000, 0) == "OK" && g_az.slipped == slipped);
  }
  fresh(0, 49, false); usb(kMiddle);              // STOP while it buzzes
  usb("$J=G91G21Y90000F2000"); for (int i = 0; i < 60 && g_alt.slipped == 0; ++i) { spin(0.5); usb("?"); }
  CHECK(g_alt.slipped > 0 && status().moving);
  usb("!"); long n = g_alt.slipped; spin(2); CHECK(g_alt.slipped - n < 1300 && !status().moving);
}
TEST(Light_azimuth_with_the_play_that_was_calculated) {   // 7 to 13 arcminutes, 10 of it wind-up; 26 when the second nut is loose
  double per = (hemy::azRaw(0.01) - hemy::azRaw(-0.01)) / 1.2, all = 0, slowest = 0, t = 0;
  for (double play : {0., 1., 3., 18.}) for (double wind : {1.5, 5.}) for (double alt : {0.2, 0.5}) {
    fresh();
    g_az.deadZone = (play + 2 * wind) * per; g_alt.deadZone = alt * 258;
    CHECK(indiMove(300, 300) == "OK");
    double worst = 0;
    for (auto m : {std::pair<double, double>{5, 5}, {-1.5, -1.2}, {-0.5, 0.4}, {0.5, -0.4}, {-30, 20}, {0.3, 0.3}, {-0.3, -0.3}, {25, -21}}) {
      double a0 = g_az.degrees(), h0 = g_alt.degrees();
      CHECK(indiMove(lround(m.first * 300), lround(m.second * 300), 2000, &t) == "OK");
      if (std::max(fabs(m.first), fabs(m.second)) <= 5) slowest = std::max(slowest, t);
      worst = std::max({worst, fabs(arcmin(g_az, a0) - m.first), fabs(arcmin(g_alt, h0) - m.second)});
    }
    if (worst > 0.03) printf("  play %.0f', wind-up 2 x %.1f': worst error %.3f arcmin\n", play, wind, worst);
    CHECK(worst <= 0.03);
    all = std::max(all, worst);
  }
  printf("  worst error %.3f arcmin, slowest correction of 5 arcmin or less: %.0f s\n", all, slowest);
}
// The board finds out by a small probe which way the base goes. With the screw anywhere in its play, the
// probe would lie: the play must be taken up before.
TEST(Light_alignment_by_the_board_with_the_largest_play) {
  double longest = 0;
  for (double side : {-1., 0., 1.}) for (int sign : {1, -1}) {
    fresh();
    g_az.deadZone = kDeadAzWorst; g_az.loaded = g_az.motor + side * kDeadAzWorst / 2; g_alt.loaded = g_alt.motor + side * kDeadAlt / 2;
    usb("$F=195,367"); usb("$T=1"); usb("$M=30");
    double ea = 14 * sign, eh = -11, a0 = g_az.degrees(), h0 = g_alt.degrees(), t0 = g_us / 1e6, left = 99;
    std::string l;
    for (int i = 0; i < 60 && l.find("phase:ended") == std::string::npos; ++i) {
      double az = ea - arcmin(g_az, a0), alt = eh - arcmin(g_alt, h0);
      char c[60]; snprintf(c, sizeof c, "$E=%.3f,%.3f", az, alt); usb(c); spin(2); usb("$L?"); spin(2); l = usb("$L?");
      left = hypot(ea - arcmin(g_az, a0), eh - arcmin(g_alt, h0));
    }
    longest = std::max(longest, g_us / 1e6 - t0);
    if (left > 1) printf("  side %.0f, sign %d: %.2f arcmin left, %s\n", side, sign, left, l.c_str());
    CHECK(left <= 1 && l.find("outcome:finished|") != std::string::npos && logged("play of the screws") && g_togetherS == 0);
  }
  printf("  longest: %.0f s with an image every 4 s\n", longest);
  // STOP and a silent PC end it too, and a place without room for it is refused with the reason.
  fresh(); usb("$M=30"); usb("$E=14,-11"); spin(1); CHECK(status().moving); usb("!"); spin(3); long m = steps(); spin(10); CHECK(steps() == m);
  fresh(); usb("$M=30"); usb("$E=14,-11"); spin(20); CHECK(logged("play of the screws") && !status().moving);
  fresh(-5.9, kLat); usb("$M=30"); usb("$E=14,-11"); spin(5);
  CHECK(usb("$L?").find("azimuth: beyond the soft limits") != std::string::npos && g_lowAz == g_highAz && g_lowAlt == g_highAlt);
}
TEST(Light_currents_have_a_fixed_maximum) {
  fresh();
  CHECK(says("|ma:1000,1200|max:1100,1350|") && !says("load:"));
  for (const char *c : {"$BASE=current,1101,1200", "$BASE=current,1000,1351", "$BASE=current,1200,1000", "$BASE=current,399,1200"}) CHECK(refused(c, "azimuth 400 to 1100 mA, altitude 400 to 1350 mA"));
  CHECK(refused("$BASE=service,on,1101", "400 to 1100 mA") && refused("$BASE=load,heavy", "no load setting") && refused("$BASE=load,light", "no load setting"));
  CHECK_EQ_STR(usb("CX600"), "ok"); CHECK_EQ_STR(usb("CX1101"), "error: more than 1100 mA is refused"); CHECK_EQ_STR(usb("CY1351"), "error: more than 1350 mA is refused");
  CHECK_EQ_STR(usb("$BASE=current,1100,1350"), "ok"); CHECK(indiMove(300, 300) == "OK" && g_driver[1].ma == 1100 && g_driver[3].ma == 1350);
  int big = 1400;                                 // a value from somewhere else in the memory is not used
  g_flash[kFlash + "/max"] = g_flash[kFlash + "/may"] = std::string((const char *)&big, sizeof big);
  startBoard(); CHECK(says("|ma:1000,1200|"));
}
TEST(Light_nothing_of_the_large_base_is_taken_over) {
  g_flash.clear();                                // a board that was used on the large base, position known and at rest
  Preferences p; p.begin("hemybase", false);
  hemy::RestRecord r = hemy::makeRecord(1000, 2000, true, hemy::Place::Known);
  r.magic = 0x48454D33; r.check = hemy::recordCheck(r);
  p.putBytes("rest", &r, sizeof r); p.putInt("max", 1400); p.putInt("may", 1400); p.putBool("heavy", true); p.putDouble("lat", 48); p.putBool("marks", true);
  auto kept = g_flash;
  startBoard();
  CHECK(says("pos:unknown") && says("rod:unknown") && says("|ma:1000,1200|") && says("marks:0.000|start:ask"));
  for (auto &k : kept) CHECK(g_flash[k.first] == k.second);               // and the large base finds its own again
  fresh(); spin(1);                               // the same record under our own name: its magic number is wrong
  g_flash[kFlash + "/rest"] = std::string((const char *)&r, sizeof r);
  startBoard(); CHECK(says("pos:unknown"));
}
TEST(Light_speed) {
  for (int f : {2000, 3000}) for (bool az : {true, false}) {
    fresh(); double t = 0;
    CHECK(indiMove(az ? 18000 : 0, az ? 0 : 18000, f, &t) == "OK");
    long top = 0;
    fresh(); usb(std::string("$J=G91G21") + (az ? "X" : "Y") + "36000F" + std::to_string(f)); spin(2.5);
    long at = az ? g_az.motor : g_alt.motor; spin(1); top = (az ? g_az.motor : g_alt.motor) - at;
    printf("  %s, F%d: %ld raw steps/s, %.2f turn/s of the wheel, 1 degree in %.0f s\n", az ? "azimuth" : "altitude", f, top, top / (az ? 9600. : 12000.), t);
    CHECK(top <= 3010);
  }
}
