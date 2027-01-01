// The two ports: USB, and the line of the mount (UART1). Included by test_board.cpp, which has the helpers.
#pragma once

static const std::string kIdle = "<Idle|MPos:0.00," + std::to_string(kLatUnits) + ".00,0.00|V:3.0.0|>\r\nok\r\n";

TEST(Both_ports_give_the_same_answers_and_only_where_they_were_asked) {
  fresh();
  CHECK_EQ_STR(mount("?"), kIdle);
  CHECK_EQ_STR(mount("?", "\r\n"), kIdle);
  for (const char *c : {"$I?", "$BASE?", "$BASE?short", "$E?", "$K?", "$L?", "$P?", "$M?", "$R?", "$BASE=start,marks", "CX1000", "HX25", "SX16", "nonsense", "$H", "$BASE=rod,5", "$BASE?wifi", "$BASE=wifi,on"}) {
    std::string u = usb(c), l = mount(c);
    CHECK_EQ_STR(l, u + "\r\n");
  }
  Serial.out.clear();
  mount("?"); mount("$BASE?");
  CHECK_EQ_STR(Serial.out, "");
  Serial2.out.clear(); usb("?");
  CHECK_EQ_STR(Serial2.out, "");
}
TEST(Nothing_is_said_without_a_question) {
  g_flash.clear();
  startBoard(); spin(3);
  CHECK_EQ_STR(Serial2.out, ""); CHECK_EQ_STR(Serial.out, "");
}
TEST(The_answers_for_the_mount_are_one_short_line) {
  // The mount closes its own answers with '#', and its buffers are small.
  auto fine = [](const std::string &a) { return a.size() > 2 && a.find('#') == std::string::npos && a.find('\n') == a.size() - 1; };
  for (int round = 0; round < 6; ++round) {
    if (round == 0) fresh(0, kLat, false);
    if (round == 1) fresh(-5.99, 36.2);
    if (round == 2) powerOff();
    if (round == 3) { powerOn(); startBoard(); }
    if (round == 4) { fresh(); usb("$J=G91G21X-60000F2000"); spin(1); }
    if (round == 5) { g_flash.clear(); startBoard(); }
    spin(4);
    const std::string s = mount("$BASE?short");
    if (s.size() > 81) printf("  %zu characters: %s", s.size(), s.c_str());
    CHECK(fine(s) && s.size() <= 81 && s.rfind("<B|pos:", 0) == 0);
    for (const char *c : {"$BASE?", "$L?", "$K?", "$R?", "$I?", "$G=0?", "$BASE=middle", "$J=G91G21X999999F2000", "!", "$BASE=confirm", "$BASE=gap,99", "$BASE=set,0,20", "$BASE=current,1,1", "$BASE=service,on,1", "$BASE=deadzone,x,1,1", "$BASE=turn,x,9"}) CHECK(fine(mount(c)));
  }
}
TEST(The_short_line_says_what_a_page_needs) {
  fresh(0, kLat, false);
  CHECK_EQ_STR(usb("$BASE?short"), "<B|pos:unknown|az:0.000|alt:0.000|rod:104|gap:-|run:off|block:unknown|>");
  usb("$BASE=set,-1.5,48");
  CHECK_EQ_STR(usb("$BASE?short"), "<B|pos:known|az:-1.500|alt:48.000|rod:104|gap:17.7|run:off|block:-|>");
  usb("$J=G91G21X30000F2000"); spin(3); CHECK(usb("$BASE?short").find("|run:moving|block:-|") != std::string::npos);
  usb("!"); spin(2); CHECK(usb("$BASE?short").find("|run:on|") != std::string::npos);
  spin(5); powerOff(); powerOn(); startBoard(); CHECK(usb("$BASE?short").find("<B|pos:to-confirm|") == 0 && usb("$BASE?short").find("|block:confirm|") != std::string::npos);
  usb("$BASE=confirm"); usb("$BASE=service,on"); CHECK(usb("$BASE?short").find("|block:service|") != std::string::npos); usb("$BASE=service,off");
  powerOff(); spin(5); CHECK(usb("$BASE?short").find("|block:drivers|") != std::string::npos);
  g_flash.clear(); powerOn(); startBoard(); CHECK_EQ_STR(usb("$BASE?short"), "<B|pos:unknown|az:0.000|alt:0.000|rod:0|gap:-|run:off|block:rod|>");
}
TEST(The_mount_moves_the_telescope_and_stops_it) {
  fresh();
  CHECK(indiMove(-900, 0) == "OK"); CHECK(indiMove(900, 0) == "OK");  // the first move may be wrong by the play
  double a = g_az.degrees();
  CHECK_EQ_STR(mount("$J=G91G21X-1500F2000"), "ok\r\n");
  for (int i = 0; i < 60 && mount("?").rfind("<Idle|", 0) != 0; ++i) spin(1);
  CHECK_NEAR(arcmin(g_az, a), -5, 0.05);
  CHECK_EQ_STR(mount("$J=G91G21X60000F2000"), "ok\r\n");
  spin(2);
  CHECK_EQ_STR(mount("!"), "ok\r\n");
  spin(3);
  long at = g_az.motor; spin(2);
  CHECK(g_az.motor == at);
  std::string r = mount("$J=G91G21X600000F2000");             // soft limit
  CHECK(r.rfind("error: ", 0) == 0 && r.find("limit") != std::string::npos);
}
TEST(A_stop_from_the_other_port_stops_both_motors_at_once) {
  for (bool fromMount : {false, true}) for (const char *axes : {"X60000", "Y60000", "X60000Y60000"}) for (const char *word : {"!", "stop"}) {
    fresh();
    const std::string go = std::string("$J=G91G21") + axes + "F3000";
    CHECK_EQ_STR(fromMount ? usb(go) + "\r\n" : mount(go), "ok\r\n");
    spin(3); CHECK(steps::running());
    const long at = turned();
    const uint64_t asked = g_us;
    if (fromMount) mount(word); else usb(word);
    while (steps::running() && g_us - asked < 5000000) one();
    CHECK(g_us - asked < 800000 && std::labs(turned() - at) < 1200);   // the ramp from 3000 steps/s takes 0.7 s
    const long still = turned(); spin(10);
    CHECK(turned() == still && !status().moving);                      // the second axis does not start either
  }
}
TEST(A_line_held_down_is_no_computer) {
  fresh();
  spin(20);
  clearEvents();
  Serial2.in += std::string(5000, '\0') + "\n\n" + std::string(200, '\xF8');
  spin(1);
  CHECK_EQ_STR(Serial2.out, "");
  CHECK_EQ_STR(mount("?"), kIdle);
  // zeros must not keep a move alive when the mount is switched off
  mount("$J=G91G21X" + std::to_string(kFar) + "F2000");
  for (int i = 0; i < 80; ++i) { Serial2.in += '\0'; spin(0.1); }
  CHECK(logged("the PC is silent") && !status().moving);
}
TEST(Half_a_line_is_forgotten) {
  fresh();
  Serial2.in += ":GVP#:GVP#";                                  // the driver of the mount on the wrong port: no end of line
  spin(2);
  CHECK_EQ_STR(Serial2.out, "");
  CHECK_EQ_STR(mount("?"), kIdle);                             // the first question of the right driver has its answer
  for (Port &p : ports) {                                      // and a line that is far too long is refused, not stored
    Stream &io = p.io;
    io.in += std::string(4000, 'x') + "\n"; io.out.clear(); spin(1);
    CHECK_EQ_STR(io.out, "error: unknown command\r\n"); CHECK(p.in.empty());
  }
  CHECK_EQ_STR(mount("?"), kIdle);
}
TEST(Both_ports_at_the_same_time) {
  fresh();
  for (int i = 0; i < 50; ++i) {
    Serial.out.clear(); Serial2.out.clear();
    Serial.in += "$BASE?\n"; Serial2.in += "?\n";
    spin(0.2);
    CHECK_EQ_STR(Serial2.out, kIdle);
    CHECK(Serial.out.rfind("<BASE", 0) == 0 && Serial.out.find("ok\r\n") == std::string::npos);
  }
}
TEST(A_program_that_does_not_read_holds_nothing_up) {
  fresh();
  Serial.full = Serial2.full = true;
  for (int i = 0; i < 200; ++i) { Serial.in += "$BASE?\n"; Serial2.in += "?\n"; spin(0.01); }
  CHECK(ports[0].out.size() <= kOutMax + 600 && ports[1].out.size() <= kOutMax + 600);
  Serial.full = false; spin(0.1); Serial.out.clear(); CHECK_EQ_STR(usb("$P?"), "<P|protocol:1|>");
  Serial2.full = false; spin(1); Serial2.out.clear(); CHECK_EQ_STR(mount("?"), kIdle);
}
TEST(Wifi_orders_are_refused_with_the_reason) {
  fresh();
  for (const char *c : {"$BASE=wifi,off", "$BASE=wifi,on", "$BASE=wifi-join,Other,12345678", "$BASE?wifi"}) CHECK_EQ_STR(usb(c), "error: this board has no Wi-Fi");
}
TEST(Name_of_the_board) {
  fresh();
  CHECK_EQ_STR(usb("$I?"), "<I|mac:58:38:83:3B:2A:2C|board:hemy_base_erb_v20|fw:3.0.0|>");
}
// The questions and the answers of the E4 firmware, one after the other. What differs is only what is listed here.
TEST(The_answers_are_those_of_the_E4_firmware) {
  const std::pair<const char *, const char *> differs[] = {
      {"|V:2.4.0|", "|V:3.0.0|"}, {"|ma:1000,1200|", "|ma:1000,1350|"},                          // the version, the current of the altitude motor
      {"|dead:2915,78,422,", "|dead:2582,34,562,"}, {"|dead:2915,78,1500,", "|dead:2582,34,1500,"},  // the usual dead zones: the base of January 2027 has other screws and wheels
      {"MPos:-22500.00,", "MPos:-22499.00,"}, {"|az:-1.2500|", "|az:-1.2499|"}, {"MPos:3001.00,", "MPos:3000.00,"},  // the nearest step of the motor
      {",36.10,50.90|", ",36.10,52.50|"}, {"(36.1 to 50.9 degrees)", "(36.1 to 52.5 degrees)"},  // the stop of the rod of 104 mm is shorter
      {"gap is 13.4 to", "gap is 11.2 to"}, {"is 35.3 to 51.2 degrees", "is 35.3 to 52.8 degrees"},
      {"limits:none,none,30.50", "limits:-6.00,6.00,30.50"}};                                    // the azimuth motor works at every latitude
  std::ifstream in("e4_answers.txt");
  const std::vector<Talk> talks = readTalks(in);
  CHECK(talks.size() > 250);
  fresh(0, 43, false); g_flash.clear(); startBoard(); spin(1);
  Player p{[](const std::string &q) {
             Serial.out.clear(); Serial.in += q + "\n"; spin(q == "?" ? 0.02 : 0.1);
             std::string clean; for (char c : Serial.out) if (c != '\r') clean += c;
             return clean;
           },
           [](double s) { spin(s); }, [] { powerOff(); powerOn(); startBoard(); spin(1); }};
  // The same order, "back to the usual values": these are not the same on this base.
  const std::pair<const char *, const char *> asked[] = {{"$BASE=current,1000,1200", "$BASE=current,1000,1350"}, {"$BASE=deadzone,y,422,0", "$BASE=deadzone,y,562,0"}};
  int equal = 0;
  std::vector<int> used(sizeof differs / sizeof *differs);
  for (const Talk &t : talks) {
    std::string want = t.answer;
    for (size_t i = 0; i < used.size(); ++i) {
      const size_t at = want.find(differs[i].first);
      if (at != std::string::npos) { want.replace(at, std::strlen(differs[i].first), differs[i].second); ++used[i]; }
    }
    std::string question = t.question;
    for (const auto &a : asked) { const size_t at = question.find(a.first); if (at != std::string::npos) question.replace(at, std::strlen(a.first), a.second); }
    const std::string got = p.play(question);
    if (got == want) { ++equal; continue; }
    printf("  %s\n  E4   %s  here %s", t.question.c_str(), want.c_str(), got.c_str());
    CHECK(got == want);
  }
  for (int n : used) CHECK(n > 0);
  printf("  %d of %zu answers equal\n", equal, talks.size());
}

// --- a HEMY v2.1 mount says every 20 ms that it is there (1), or that it moves (2) ---------------------------------------
static void signs(double s, char sign) { Serial2.says(sign); spin(s); }
static bool knows() { return usb("$BASE?short").find("<B|pos:known|") == 0; }
static const std::string kLong = "$J=G91G21X60000Y60000F3000";

TEST(The_signs_of_the_mount_are_no_text_and_no_computer) {
  fresh();
  signs(1, 1);
  CHECK_EQ_STR(Serial2.out, "");
  CHECK_EQ_STR(mount("\x01?\x01"), kIdle);
  CHECK_EQ_STR(mount("$BA\x01SE?sh\x01ort"), usb("$BASE?short") + "\r\n");
  // the mount is there, but the PC behind it has gone: the move stops after 5 s, as before
  CHECK_EQ_STR(mount("$J=G91G21X" + std::to_string(kFar) + "F2000"), "ok\r\n");
  signs(4.5, 1); CHECK(status().moving);
  signs(3, 1); CHECK(logged("the PC is silent") && !status().moving);
}
TEST(A_mount_that_falls_silent_stops_the_base_after_a_tenth_of_a_second) {
  fresh();
  signs(0.5, 1);
  CHECK_EQ_STR(mount(kLong), "ok\r\n"); signs(3, 1);
  CHECK(steps::running());
  Serial2.says(0);
  const uint64_t last = g_us;
  const long at = turned();
  while (!logged("the mount is silent") && g_us - last < 5000000) one();
  const double reaction = (g_us - last) / 1e6;
  while (steps::running() && g_us - last < 5000000) one();
  const double all = (g_us - last) / 1e6;
  printf("  silence seen after %.3f s, motors still after %.3f s, %ld steps\n", reaction, all, std::labs(turned() - at));
  CHECK(reaction < 0.11 && all < 0.9);                                 // the ramp from 3000 steps/s takes 0.7 s
  const long still = turned(); spin(10);
  CHECK(turned() == still && !status().moving);
  CHECK(knows());                                                      // the place is kept
  signs(0.2, 1);                                                       // the mount is back: the base obeys again
  CHECK_EQ_STR(mount("$J=G91G21X-3000F2000"), "ok\r\n"); signs(2, 1);
  CHECK(turned() != still);
}
TEST(A_silent_mount_does_not_stop_what_the_usb_port_asked) {
  fresh();
  signs(0.5, 1);
  clearEvents();
  CHECK_EQ_STR(usb("$J=G91G21X30000F3000"), "ok"); signs(1, 1); Serial2.says(0);
  for (int i = 0; i < 400 && usb("?").rfind("<Idle|", 0) != 0; ++i) spin(0.2);
  CHECK(!logged("motors stopped") && usb("?").rfind("<Idle|MPos:30000.00,", 0) == 0);
}
TEST(The_base_stands_still_while_the_mount_moves) {
  for (bool fromMount : {false, true}) {
    fresh();
    signs(0.5, 2);
    const long at = turned();
    const std::string r = fromMount ? mount(kLong) : usb(kLong);
    CHECK(r.find("error: the mount is moving") == 0);
    signs(1, 2);
    CHECK(turned() == at && usb("$BASE?short").find("|pos:known|") != std::string::npos);
    CHECK(usb("$BASE?short").find("|block:mount|") != std::string::npos && usb("$BASE?").find("|blocked:the mount is moving|") != std::string::npos);
    signs(0.1, 1);                                                     // it has arrived: nothing to say or to confirm
    CHECK(usb("$BASE?short").find("|block:-|") != std::string::npos);
    CHECK((fromMount ? mount(kLong) : usb(kLong)).rfind("ok", 0) == 0);
    signs(3, 1); CHECK(steps::running());
    // a goto starts while the base moves: the base gives way
    const long there = turned();
    signs(0.04, 2); CHECK(logged("the mount moves: motors stopped"));
    signs(0.8, 2);
    CHECK(!steps::running() && std::labs(turned() - there) < 2500 && knows());
    const long still = turned(); signs(5, 2); signs(2, 1);
    CHECK(turned() == still && !status().moving);                      // it does not go on by itself
  }
}
TEST(A_mount_that_dies_during_a_goto_does_not_block_the_base_for_ever) {
  fresh();
  signs(0.5, 2); Serial2.says(0); spin(0.2);
  CHECK(usb("$BASE?short").find("|block:-|") != std::string::npos);
  CHECK_EQ_STR(usb("$J=G91G21X3000F2000"), "ok");
}
TEST(The_bench_orders_wait_for_the_mount_too) {
  fresh();
  usb("$BASE=service,on");
  signs(0.5, 2);
  CHECK(usb("$BASE=turn,x,1").find("error: the mount is moving") == 0);
  signs(0.1, 1); CHECK_EQ_STR(usb("$BASE=turn,x,1"), "ok"); signs(0.5, 1); CHECK(steps::running());
  signs(1, 2); CHECK(!steps::running());
}
