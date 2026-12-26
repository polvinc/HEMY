// The pure rules of src/hemy, one by one. Compiled once for each base.
#include "../../src/hemy/base_rules.h"
#include "../../src/hemy/base_status.h"
#include "../../src/hemy/tmc_link.h"
#include "../../src/net_rules.h"
#include "../../src/ota_rules.h"
#include "../oapa/tinytest.h"

using namespace hemy;

TEST(Geometry_steps_per_arcminute_of_the_guide) {
#if HEMY_BASE_LIGHT
  struct { double lat, steps; } t[] = {{20, 227.2}, {36.1, 249.9}, {43, 258.2}, {48, 263.6}, {50.9, 266.5}};
  const double az = 97.2;
#else
  struct { double lat, steps; } t[] = {{20, 322.4}, {30, 340.8}, {43, 360.9}, {48, 367.3}, {55, 375.1}, {65, 383.7}};
  const double az = 195.5;
#endif
  for (auto &c : t) CHECK_NEAR((altRaw(c.lat + 0.01) - altRaw(c.lat - 0.01)) / 1.2, c.steps, 0.15);
  CHECK_NEAR((azRaw(0.01) - azRaw(-0.01)) / 1.2, az, 0.1);
}
TEST(Geometry_goes_there_and_back) {
  CHECK(azRaw(1) > 0 && azRaw(-1) < 0 && std::fabs(azRaw(0)) < 1e-6);               // + is clockwise from above
  for (double d = -8.2; d <= 8.2; d += 0.1) CHECK_NEAR(azDegrees(azRaw(d)), d, 1e-9);
  for (double d = 19.7; d <= 65.3; d += 0.1) CHECK_NEAR(altDegrees(altRaw(d)), d, 1e-9);
  CHECK(altRaw(49) > 0 && altRaw(47) < 0 && std::fabs(altRaw(48)) < 1e-6);  // + raises the pole
  CHECK(std::isfinite(altDegrees(1e7)) && std::isfinite(altDegrees(-1e7)) && std::isfinite(azDegrees(1e8)));
}
TEST(Geometry_soft_limits_of_the_guide) {
#if HEMY_BASE_LIGHT
  Limits az = softLimits(AxisId::Az, 0), alt = softLimits(AxisId::Alt, 0, 104);
  CHECK_NEAR(altDegrees(alt.lo), 36.1, 1e-4); CHECK_NEAR(altDegrees(alt.hi), 50.9, 1e-4);
  // Room to the metal: the stops are at 84.0 and 63.4 mm between the pivots, and it is 67.661 mm at 48 degrees
  CHECK((67.661 - 84.0) * 12000 <= alt.lo - 1.0 * 12000); CHECK((67.661 - 63.4) * 12000 >= alt.hi + kStopRoomMm * 12000);
  CHECK_NEAR(azDegrees(az.lo), -6, 1e-4); CHECK_NEAR(azDegrees(az.hi), 6, 1e-4);
  Limits narrow = softLimits(AxisId::Alt, 1, 104);
  for (int rod : {0, 87, 90, 91, 124}) { Limits none = softLimits(AxisId::Alt, 0, rod); CHECK(none.lo == 0 && none.hi == 0); }  // no motor there
  for (const Rod &rod : kRods) CHECK(altRange(rod.mm).hi <= 50.9);
#else
  Limits az = softLimits(AxisId::Az, 0), alt = softLimits(AxisId::Alt, 0);
  CHECK_NEAR(alt.lo, -562902, 2); CHECK_NEAR(alt.hi, 360778, 2);
  CHECK_NEAR(az.lo, -82396, 2); CHECK_NEAR(az.hi, 82627, 2);
  Limits narrow = softLimits(AxisId::Alt, 1);
#endif
  CHECK(narrow.lo > alt.lo && narrow.hi < alt.hi);
}
#if HEMY_BASE_LIGHT
TEST(Rods_and_gaps) {
  struct { int rod; double lo, hi, gapLo, gapHi; } t[] = {{91, 45.45, 61.09, 0, 21}, {104, 35.26, 51.21, 13.4, 34}, {111, 29.55, 48.12, 17.5, 41}};
  for (auto &c : t) {
    CHECK_NEAR(altStops(c.rod).lo, c.lo, 0.01); CHECK_NEAR(altStops(c.rod).hi, c.hi, 0.01);
    CHECK_NEAR(gapStops(c.rod).lo, c.gapLo, 1e-9); CHECK_NEAR(gapStops(c.rod).hi, c.gapHi, 1e-9);
    CHECK_NEAR(latitudeFromGap(c.gapLo), altStops(c.rod).hi, 1e-9); CHECK_NEAR(latitudeFromGap(c.gapHi), altStops(c.rod).lo, 1e-9);
    CHECK(rodOf(c.rod)->from > c.lo + 0.3 && rodOf(c.rod)->to < c.hi - 0.3);
    CHECK(altStops(c.rod).lo >= kMarksLatitudeMin && altStops(c.rod).hi <= kMarksLatitudeMax);  // a gap that is accepted is good at power-up, too
  }
  for (double d = 19; d < 66; d += 0.5) CHECK_NEAR(latitudeFromGap(gapFromLatitude(d)), d, 1e-9);
  CHECK(rodOf(90) == nullptr && !altMotorAllowed(0) && !altMotorAllowed(91) && altMotorAllowed(104) && altMotorAllowed(111));
  CHECK(kAzMotorFromUnits > 39.998 * 18000 && kAzMotorFromUnits < 40 * 18000);
}
#endif
TEST(Path_always_ends_by_coming_up) {
  Tuning t{1400, 320};
  for (long now : {-5000L, 0L, 77L, 5000L}) for (long to : {-9000L, -100L, 0L, 50L, 1000L, 30000L}) for (bool flank : {false, true}) {
    Path p = planPath(now, to, flank, t);
    CHECK(p.leg[p.legs - 1] == to);
    CHECK(p.leg[p.legs - 2] == to + t.relief);
    long from = p.legs == 3 ? p.leg[0] : now;
    CHECK(from < p.leg[p.legs - 2]);
    if (!(flank && to >= now)) CHECK(p.leg[p.legs - 2] - from >= t.approach);  // more than the dead zone
    CHECK(p.lowest <= p.highest && p.lowest <= to && p.highest >= to + t.relief);
  }
  CHECK(planPath(0, 500, true, t).legs == 2);   // same side: straight on
  CHECK(planPath(0, -500, true, t).legs == 3);  // back: goes below, then comes up
  CHECK(planPath(0, 500, false, {900, 0}).legs == 2);  // no relief: no last leg
}
TEST(Shown_position_goes_forward_and_waits_for_the_end) {
  for (long span : {15L, 30L, 300L, 100000L}) for (int sign : {1, -1}) {
    long last = 1000;
    for (long d = 0; d <= 3000; d += 10) {
      long s = shownUnits(1000, 1000 + sign * span, d, 3000);
      CHECK(sign * (s - last) >= 0);
      last = s;
    }
    CHECK(std::labs(1000 + sign * span - last) >= 4);  // N.I.N.A. takes 3 units for arrived
    CHECK(std::labs(last - 1000) >= 2);
  }
}
TEST(Tmc_messages) {
  uint8_t q[4];
  tmcReadRequest(1, 0x00, q);
  uint8_t example[4] = {0x05, 0x00, 0x00, 0};      // example of the TMC2209 data sheet: 05 00 00 48
  CHECK(tmcCrc(example, 3) == 0x48);
  uint8_t in[12] = {0};
  tmcReadRequest(3, kRegDrvStatus, in);            // echo of our question, then the answer
  uint8_t *r = in + 4;
  r[0] = 5; r[1] = 0xFF; r[2] = kRegDrvStatus; r[3] = 0xC0; r[4] = 0x11; r[5] = 0; r[6] = 1; r[7] = tmcCrc(r, 7);
  uint32_t v = 0;
  CHECK(tmcParseReply(in, 12, kRegDrvStatus, v) && v == 0xC0110001);
  CHECK(decodeDrvStatus(v).hotWarning && !decodeDrvStatus(v).offByItself);
  CHECK(decodeDrvStatus(2).offByItself && decodeDrvStatus(8).offByItself && !decodeDrvStatus(0xC0000040).offByItself);
  r[5] ^= 1;
  CHECK(!tmcParseReply(in, 12, kRegDrvStatus, v));  // one wrong bit
  CHECK(!tmcParseReply(in, 4, kRegDrvStatus, v) && !tmcParseReply(in, 0, kRegDrvStatus, v));
}
TEST(Boot_position) {
  BootInputs in;
  CHECK(decideBoot(in).place == Place::Unknown);                                   // first start ever
  in.record = makeRecord(1000, -2000, true, Place::Known);
  BootPosition p = decideBoot(in);
  CHECK(p.place == Place::ToConfirm && p.rawAz == 1000 && p.rawAlt == -2000);      // power-up
  in.driversAnswer = in.powerKept = true;
  CHECK(decideBoot(in).place == Place::Known && decideBoot(in).marginAlt == 0);    // only the board restarted
  in.record = makeRecord(1000, -2000, true, Place::ToConfirm);
  CHECK(decideBoot(in).place == Place::ToConfirm);                                 // the question is still open
  in.record.rawAz++;
  CHECK(decideBoot(in).place == Place::Unknown);                                   // damaged memory
  in.record = makeRecord(1000, -2000, true, Place::Known);
  in.record.magic = kLight ? 0x48454D33 : 0x484C5431; in.record.check = recordCheck(in.record);
  CHECK(!recordValid(in.record) && decideBoot(in).place == Place::Unknown);        // written by the other base
  in.startOnMarks = true; in.marksLatitude = 48;
  CHECK(decideBoot(in).place == Place::Unknown);                                   // no power-up: the promise is not for this
  for (bool kept : {false, true}) {
    in.powerKept = kept;
    in.record = makeRecord(1000, -2000, false, Place::Known);
    CHECK(decideBoot(in).place == Place::Unknown);                                 // cut during a move: never guess
    in.record = makeRecord(1000, -2000, true, Place::Unknown);
    CHECK(decideBoot(in).place == Place::Unknown);
  }
}
TEST(Boot_on_the_marks) {
  BootInputs in;
  in.startOnMarks = true; in.marksLatitude = 43.5;
  BootPosition p = decideBoot(in);
  CHECK(p.place == Place::Known && p.rawAz == 0 && std::fabs(altDegrees(p.rawAlt) - 43.5) < 1e-4 && p.marginAlt == 0);
  in.record = makeRecord(std::lround(azRaw(0.8)), std::lround(altRaw(44.4)), true, Place::Known);
  p = decideBoot(in);                                                              // either on the marks or where it was
  CHECK(p.place == Place::Known && std::fabs(p.marginAz - 0.8) < 1e-3 && std::fabs(p.marginAlt - 0.9) < 1e-3);
  in.record = makeRecord(std::lround(azRaw(0.8)), std::lround(altRaw(43.5)), true, Place::Known, p.marginAz, p.marginAlt);
  p = decideBoot(in);                                                              // the doubts add up
  CHECK(p.place == Place::Known && std::fabs(p.marginAz - 1.6) < 0.011 && std::fabs(p.marginAlt - 0.9) < 0.011);
  for (int i = 0; i < 400; ++i) {                                                  // power-ups without a move add nothing
    in.record = makeRecord(0, std::lround(altRaw(43.5)), true, Place::Known, p.marginAz, p.marginAlt);
    p = decideBoot(in);
  }
  CHECK(p.place == Place::Known && std::fabs(p.marginAz - 1.6) < 0.011 && std::fabs(p.marginAlt - 0.9) < 0.011);
  int evenings = 0;                                                                // until the board asks
  for (; p.place == Place::Known && evenings < 99; ++evenings) {
    in.record = makeRecord(std::lround(azRaw(0.5)), std::lround(altRaw(43.5)), true, Place::Known, p.marginAz, p.marginAlt);
    p = decideBoot(in);
  }
  CHECK(evenings == 5 && std::strstr(p.why, "several") != nullptr);
  in.record = makeRecord(0, std::lround(altRaw(43.5)), true, Place::Known, 1.6, 0);
  in.driversAnswer = in.powerKept = true;
  CHECK(decideBoot(in).place == Place::Known && decideBoot(in).marginAz >= 0.8);   // board restarted: the narrow limits stay
  in.powerKept = false;
  in.record = makeRecord(0, std::lround(altRaw(46)), true, Place::Known);
  CHECK(decideBoot(in).place == Place::ToConfirm);                                 // 2.5 degrees apart: ask
  in.marksLatitude = 0;
  in.record = RestRecord();
  CHECK(decideBoot(in).place == Place::Unknown);
  CHECK(packMargin(0) == 0 && packMargin(0.001) == 0 && packMargin(1.5) == 150 && packMargin(4) == 400 && packMargin(9999) == 65535);
}
TEST(Host_motor_settings_are_acknowledged_only) {
  CHECK_EQ_STR(hostDriverReply("CX600"), "ok"); CHECK_EQ_STR(hostDriverReply("HY25"), "ok"); CHECK_EQ_STR(hostDriverReply("SX8"), "ok");
  CHECK(std::string(hostDriverReply("CX1600")).rfind("error", 0) == 0 && std::string(hostDriverReply("CXabc")).rfind("error", 0) == 0);
  CHECK(hostDriverReply("X800") == nullptr && hostDriverReply("$J=G91G21X1F1") == nullptr && hostDriverReply("?") == nullptr && hostDriverReply("") == nullptr);
}
TEST(Link_guard) {
  LinkGuard g;
  CHECK(!g.mustStop(100000, true));  // a move nobody asked by the link
  g.heard(1000); g.moveAsked(); g.heard(3000);
  CHECK(!g.mustStop(7999, true) && g.mustStop(8000, true) && !g.mustStop(9000, true));
  g.heard(1000); g.moveAsked();
  CHECK(!g.mustStop(2000, false) && !g.mustStop(90000, true));  // that move has ended
  g.heard(4294967290u); g.moveAsked();
  CHECK(!g.mustStop(100, true) && g.mustStop(5000, true));      // the clock starts again at 0
  g.heard(0); g.moveAsked(20000);                               // an alignment: the PC is quiet between two images
  CHECK(!g.mustStop(19999, true) && g.mustStop(20000, true));
  g.moveAsked();
  CHECK(g.closed(true) && !g.closed(true));
}
TEST(Page_only_under_its_own_address) {
  auto own = [](const char *h) { return netrules::ownHost(h, "hemy-base-a1b2c3"); };
  for (const char *h : {"192.168.1.20", "192.168.4.1:80", "hemy-base-a1b2c3", "HEMY-base-a1b2c3.local", "hemy-base-a1b2c3.local:80", "hemy-base-a1b2c3.lan", "hemy-base-a1b2c3.fritz.box"}) CHECK(own(h));
  for (const char *h : {"", ":80", "evil.example", "hemy-base-a1b2c3.evil.example", "hemy-base-a1b2c3.local.evil.example", "hemy-base-a1b2c", "192.168.1.20.evil.example", "192.168.1.20:8080", "hemy-base-a1b2c3x"}) CHECK(!own(h));
  CHECK(!own(nullptr));
}
TEST(Update_file_of_this_board) {
  const char *mark = "HEMY-IMAGE:hemy_base_e4_v13";
  auto found = [&mark](const std::string &file, size_t piece) {
    size_t seen = 0;
    for (size_t i = 0; i < file.size(); i += piece) ota::lookForMark(mark, reinterpret_cast<const uint8_t *>(file.data()) + i, std::min(piece, file.size() - i), seen);
    return mark[seen] == 0;
  };
  for (size_t piece : {1u, 7u, 1000u}) {
    CHECK(found("\xE9 xx HHEMY-IMAGE:hemy_base_e4_v13 yy", piece) && found("HEMY-IMHEMY-IMAGE:hemy_base_e4_v13", piece));
    CHECK(!found("\xE9 HEMY-IMAGE:hemy_base_e4_v10 ", piece) && !found("OAPA fysetc_e4", piece) && !found("HEMY-IMAGE:hemy_base_e4_v1", piece));
  }
  for (const char *board : {"hemy_base_e4_v13", "hemy_base_e4_v10", "hemy_light_e4_v13", "hemy_light_e4_v10"}) for (const char *file : {"hemy_base_e4_v13", "hemy_base_e4_v10", "hemy_light_e4_v13", "hemy_light_e4_v10"}) {
    std::string own = std::string("HEMY-IMAGE:") + board;
    mark = own.c_str();
    CHECK(found("\xE9 xx HEMY-IMAGE:" + std::string(file) + " yy", 7) == (std::string(board) == file));  // the other base too
  }
}
TEST(Only_real_orders_pass) {
  for (const char *l : {"$J=G91G21X1F1", "$BASE?", "?", "X800", "y-60000", "$X"}) CHECK(lineKind(l) == LineKind::Order);
  for (const char *l : {"!", "stop", "STOP", "Stop", "halt", "ABORT"}) CHECK(lineKind(l) == LineKind::Stop);
  for (const char *l : {"", "s", "sto", "stop it", "CZ2500", "S 2", "Host: 192.168.1.20:2323", "Connection: keep-alive", "Sec-Fetch-Site: none", "POST / HTTP/1.1", "XCx", "X", "hello", "\x16\x03\x01"}) CHECK(lineKind(l) == LineKind::Unknown);
}
TEST(Commands) {
  auto v = [](const char *t) { return parseBaseCommand(t).verb; };
  CHECK(v("middle") == BaseVerb::Middle && v("middle,48.5") == BaseVerb::Middle && v("latitude,43") == BaseVerb::Latitude);
  CHECK_NEAR(parseBaseCommand("middle,48.5").a, 48.5, 1e-12);
  for (const char *bad : {"", "middle,", "middle,18", "middle,-48", "middle,48,1", "middle,nan", "middle,4x", "set,9,48", "set,0,70", "load", "load,big", "start,", "current,1000",
                          "current,1000,1501", "current,399,1000", "rod", "rod,90", "gap", "gap,-1", "gap,24,center", "deadzone,x,900,850", "deadzone,z,900,190", "deadzone,x,1e30,1", "invert,x,2", "invert,,1", "service", "service,on,2000",
                          "turn,x,0", "turn,x,3.1", "turn,y,-3.1", "motor,x,11", "wifi,maybe", "wifi-join,", "wifi-join,net,short", "nothing", "middle,48.5 ;x",
                          "0123456789012345678901234567890123456789012345678901234567890123456789"}) {
    if (v(bad) != BaseVerb::Invalid) std::printf("  accepted: %s\n", bad);
    CHECK(v(bad) == BaseVerb::Invalid && parseBaseCommand(bad).error != nullptr);
  }
  CHECK(v("set,-1.5,44") == BaseVerb::Set && v("confirm") == BaseVerb::Confirm && v("forget") == BaseVerb::Forget);
#if HEMY_BASE_LIGHT
  CHECK(v("rod,91") == BaseVerb::Rod && v("rod,104") == BaseVerb::Rod && v("rod,111") == BaseVerb::Rod && parseBaseCommand("rod,111").a == 111);
  CHECK(v("gap,24.0") == BaseVerb::Gap && !parseBaseCommand("gap,24.0").on && parseBaseCommand("gap,24.0,middle").on && v("gap,0") == BaseVerb::Gap);
  for (const char *bad : {"load,heavy", "load,light", "current,1101,1200", "current,1000,1351", "service,on,1101", "set,6.6,48", "rod,104,1", "rod,87", "rod,124", "rod,1e30"}) CHECK(v(bad) == BaseVerb::Invalid);
  CHECK(v("middle,29.5") == BaseVerb::Middle && v("latitude,61.2") == BaseVerb::Latitude && v("middle,61.3") == BaseVerb::Invalid);
  CHECK(v("current,1100,1350") == BaseVerb::Current && v("service,on,1100") == BaseVerb::Service && v("set,6.5,48") == BaseVerb::Set);
#else
  CHECK(v("middle,19") == BaseVerb::Invalid && v("middle,66") == BaseVerb::Invalid && v("middle,20") == BaseVerb::Middle && v("latitude,65") == BaseVerb::Latitude);
  CHECK(v("load,heavy") == BaseVerb::Load && parseBaseCommand("load,heavy").on && !parseBaseCommand("load,light").on);
  CHECK(v("service,on,1000") == BaseVerb::Service && parseBaseCommand("service,on,1000").a == 1000);
  for (const char *bad : {"rod,104", "gap,24.0", "gap,24.0,middle"}) { CHECK(v(bad) == BaseVerb::Invalid); CHECK_EQ_STR(parseBaseCommand(bad).error, "unknown command of the base"); }
#endif
  CHECK(v("deadzone,alt,1500,300") == BaseVerb::Tuning && parseBaseCommand("deadzone,alt,1500,300").axis == 'Y');
  CHECK(v("service,on") == BaseVerb::Service && parseBaseCommand("service,on").a == 600);
  CHECK(v("turn,x,-0.5") == BaseVerb::Turn && v("motor,y,1") == BaseVerb::Motor);
  BaseCommand w = parseBaseCommand("wifi-join,My net,pass,with,commas");
  CHECK(w.verb == BaseVerb::WifiJoin); CHECK_EQ_STR(w.ssid, "My net"); CHECK_EQ_STR(w.password, "pass,with,commas");
  CHECK(v("wifi-join,Open net") == BaseVerb::WifiJoin);
}
TEST(Texts_of_refusals_follow_the_numbers) {
  auto e = [](const char *t) { return std::string(parseBaseCommand(t).error); };
  CHECK_EQ_STR(e("deadzone,x,1,1"), std::string("deadzone,<axis>,<approach 200 to ") + (kLight ? "4000" : "3000") + ">,<relief 0 to 1000>, approach at least 100 above relief");
  CHECK_EQ_STR(e("turn,x,9"), "turn,<axis>,<turns of the wheel>, 3 at most");
#if HEMY_BASE_LIGHT
  CHECK_EQ_STR(e("middle,95"), "latitude from 29.5 to 61.2 degrees, without sign");
  CHECK_EQ_STR(e("set,9,48"), "azimuth -6.5 to 6.5 and altitude 29.5 to 61.2 degrees");
  CHECK_EQ_STR(e("current,1,1"), "current: azimuth 400 to 1100 mA, altitude 400 to 1350 mA");
  CHECK_EQ_STR(e("service,on,1"), "current from 400 to 1100 mA");
  CHECK_EQ_STR(e("rod,1"), "rod is 91, 104 or 111 (the rod is 9 mm longer)");
  CHECK_EQ_STR(hostDriverReply("CX1101"), "error: more than 1100 mA is refused"); CHECK_EQ_STR(hostDriverReply("cy1351"), "error: more than 1350 mA is refused");
  CHECK_EQ_STR(hostDriverReply("CX1100"), "ok"); CHECK_EQ_STR(hostDriverReply("CY1350"), "ok");
#else
  CHECK_EQ_STR(e("middle,95"), "latitude from 20 to 65 degrees, without sign");
  CHECK_EQ_STR(e("set,9,48"), "azimuth -8 to 8 and altitude 20 to 65 degrees");
  CHECK_EQ_STR(e("current,1,1"), "current from 400 to 1500 mA");
  CHECK_EQ_STR(e("service,on,1"), "current from 400 to 1500 mA");
  CHECK_EQ_STR(hostDriverReply("CX1501"), "error: more than 1500 mA is refused"); CHECK_EQ_STR(hostDriverReply("CY1501"), "error: more than 1500 mA is refused");
  CHECK_EQ_STR(kPositionUnknown.s, "position unknown: put the base on its marks, then send MIDDLE");
  CHECK_EQ_STR(kPositionToConfirm.s, "position to confirm after a power-up: send MIDDLE or CONFIRM");
  CHECK_EQ_STR(kNoMarksMiddle.s, "say the latitude once: middle,48.5"); CHECK_EQ_STR(kNoMarksStart.s, "say the latitude first: latitude,48.5");
#endif
}
#if HEMY_BASE_LIGHT
TEST(Dead_zones_and_currents_of_the_light_base) {
  MotorSettings d = motorDefaults();
  CHECK(d.maX == 1000 && d.maY == 1200 && kMaxAzMa == 1100 && kMaxAltMa == 1350);
  CHECK(validTuning(d.az.approach, d.az.relief) && validTuning(d.alt.approach, d.alt.relief));
  CHECK_NEAR(d.az.approach, 30 * 97.18, 1); CHECK_NEAR(d.az.relief, 0.8 * 97.18, 1);
  CHECK_NEAR(d.alt.approach, 1.6 * 263.6, 1); CHECK(d.alt.relief == 0);
  // The way up is longer than the largest calculated dead zone, 28 arcminutes, everywhere.
  for (double az : {-6., 0., 6.}) CHECK(d.az.approach > 28 * 300 * rawPerUnit(AxisId::Az, std::lround(az * 18000)));
  // And the move back is not longer than the smallest wind-up.
  for (double az : {-6., 0., 6.}) CHECK(d.az.relief < 0.9 * 300 * rawPerUnit(AxisId::Az, std::lround(az * 18000)));
}
#else
TEST(Loads) {
  for (bool heavy : {false, true}) {
    LoadSetting l = loadSetting(heavy);
    CHECK(l.runMa <= kMaxRunMa && validTuning(l.az.approach, l.az.relief) && validTuning(l.alt.approach, l.alt.relief));
    // The way up is longer than the largest calculated dead zone of that load (friction 0.10).
    CHECK(l.az.approach >= 750 && l.alt.approach >= (heavy ? 1640 : 1210));
  }
}
#endif
TEST(Status_texts_fit) {
  BaseSnapshot s;
  s.why = "the last position is too far from the marks"; s.blocked = "position unknown: put the base on its marks, then send MIDDLE";
  s.azLo = s.azHi = s.altLo = s.altHi = -100.55; s.azDeg = s.altDeg = -100.5555; s.approachX = s.reliefX = s.approachY = s.reliefY = 4000; s.maX = s.maY = 1500; s.marksLatitude = 48.123;
  s.proposal = true; s.rodMm = 104; s.drivers = DriverLink::Lost;
  char line[kBaseLineSize], json[kBaseJsonSize];
#if HEMY_BASE_LIGHT
  for (const Text *t : {&kRodUnknown, &kRodByHand, &kAzByHand, &kPositionUnknown, &kPositionToConfirm}) CHECK(std::strlen(t->s) + 7 <= 80);  // with "error: ", in the list of events
#else
  CHECK(sizeof line == 480 && sizeof json == 640);
#endif
  CHECK(formatBaseLine(s, line, sizeof line) > 0 && formatBaseJson(s, json, sizeof json) > 0);
}

int main() { return ttRunAll(); }
