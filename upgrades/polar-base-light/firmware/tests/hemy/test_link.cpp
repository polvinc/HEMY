// The line of the computer through the mount (HEMY v2.1, HEMY_LINK=1), on the simulated board. All the tests of
// test_board.cpp are in this program, too: with this option nothing else may change.
#define main boardMain
#include "test_board.cpp"
#undef main

static std::string mount(const std::string &l, const char *end = "\n") {
  Serial2.out.clear();
  Serial2.in += l + end;
  for (int i = 0; i < 100 && Serial2.out.find('\n') == std::string::npos; ++i) spin(0.004);
  return Serial2.out;
}
static const std::string kIdle = "<Idle|MPos:0.00," + std::to_string(kLatUnits) + ".00,0.00|V:2.4.0|>\r\nok\r\n";

TEST(Link_gives_the_answers_of_the_usb_port) {
  fresh();
  CHECK_EQ_STR(mount("?"), kIdle);
  CHECK_EQ_STR(mount("?", "\r\n"), kIdle);
  for (const char *c : {"$I?", "$BASE?", "$E?", "$K?", "$L?", "$BASE=start,marks", "CX1000", "HX25", "SX16", "nonsense", "$H", "$BASE=rod,5"}) {
    std::string u = usb(c), l = mount(c);
    CHECK_EQ_STR(l, u + "\r\n");
  }
  Serial.out.clear();
  mount("?"); mount("$BASE?");
  CHECK_EQ_STR(Serial.out, "");                               // nothing goes to the wrong port
  Serial2.out.clear(); usb("?");
  CHECK_EQ_STR(Serial2.out, "");
}
TEST(Link_says_nothing_without_a_question) {
  g_flash.clear();
  startBoard(); spin(3);
  CHECK_EQ_STR(Serial2.out, "");
  CHECK(Serial.out.find("ready") != std::string::npos);
}
TEST(Link_moves_the_telescope_and_stops_it) {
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
TEST(Link_silent_or_cut_during_a_move_stops_the_motors) {
  fresh();
  mount("$J=G91G21X" + std::to_string(kFar) + "F2000");       // then the mount restarts, or the plug is pulled
  long before = g_az.motor;
  spin(4); CHECK(g_az.motor - before > 3000);
  spin(3); before = g_az.motor;
  CHECK(logged("the PC is silent"));
  spin(3); CHECK(g_az.motor == before);
}
TEST(Link_line_held_down_is_no_computer) {
  fresh();
  spin(20);                                                    // the USB port has been silent for long: the page may give orders
  g_events.clear();
  Serial2.in += std::string(5000, '\0') + "\n\n" + std::string(200, '\xF8');
  spin(1);
  CHECK(!logged("A PC is controlling"));
  CHECK_EQ_STR(Serial2.out, "");
  CHECK_EQ_STR(mount("?"), kIdle);
  // zeros must not keep a move alive when the mount is switched off
  mount("$J=G91G21X" + std::to_string(kFar) + "F2000");
  for (int i = 0; i < 80; ++i) { Serial2.in += '\0'; spin(0.1); }
  CHECK(logged("the PC is silent"));
}
TEST(Link_forgets_half_a_line) {
  fresh();
  Serial2.in += ":GVP#:GVP#";                                  // the driver of the mount on the wrong port: no end of line
  spin(2);
  CHECK_EQ_STR(Serial2.out, "");
  CHECK_EQ_STR(mount("?"), kIdle);                             // the first question of the right driver has its answer
  Serial2.in += std::string(4000, 'x') + "\n";                 // and a line that is far too long is refused, not stored
  Serial2.out.clear(); spin(1);
  CHECK(Serial2.out.rfind("error", 0) == 0 && linkLine.length() == 0);
  CHECK_EQ_STR(mount("?"), kIdle);
}
TEST(Link_and_usb_port_at_the_same_time) {
  fresh();
  for (int i = 0; i < 50; ++i) {
    Serial.out.clear(); Serial2.out.clear();
    Serial.in += "$BASE?\n"; Serial2.in += "?\n";
    spin(0.2);
    CHECK_EQ_STR(Serial2.out, kIdle);
    CHECK(Serial.out.rfind("<BASE", 0) == 0 && Serial.out.find("ok\r\n") == std::string::npos);
  }
  usb("$J=G91G21X60000F2000"); spin(2);
  CHECK_EQ_STR(mount("!"), "ok\r\n");                         // a STOP counts wherever it comes from
  spin(3); CHECK(!status().moving);
}
TEST(Link_has_pins_of_its_own) {
  for (int p : {HEMY_LINK_RX, HEMY_LINK_TX}) {
    for (int used : {1, 3, 0, 2, 12, 15, HEMY_UART_RX, HEMY_UART_TX, ENABLE_PIN, X_STEP_PIN, X_DIR_PIN, Y_STEP_PIN, Y_DIR_PIN, 34, 35, 36, 39}) CHECK(p != used);
  }
  CHECK(HEMY_LINK_RX != HEMY_LINK_TX);
}

int main(int argc, char **argv) { return boardMain(argc, argv); }
