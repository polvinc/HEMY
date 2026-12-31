// What is new with this board: the timer that makes the steps, the watchdog, the flash memory, the two wires.
// Included by test_board.cpp, which has the helpers.
#pragma once

// The time between two steps, from the ramp alone.
static std::vector<uint32_t> ideal(long n, float speed) {
  steps::Ramp r; r.begin(n, speed, steps::kAcceleration); r.next();
  std::vector<uint32_t> t; double at = 0; long last = 0;
  for (float w = r.next(); w > 0; w = r.next()) { at += w; t.push_back(static_cast<uint32_t>(std::lround(at) - last)); last = std::lround(at); }
  return t;
}
TEST(No_step_is_late_whatever_the_ports_and_the_drivers_do) {
  for (int noise : {0, 1, 2}) {
    fresh();
    std::vector<uint32_t> found;
    usb("$BASE=service,on"); usb("$BASE=motor,x,3");
    while (!steps::running()) one();
    g_intervals = &found;
    for (int i = 0; steps::running(); ++i) {
      if (noise > 0 && i % 20 == 0) { Serial.in += "$BASE?\n"; Serial2.in += "?\n"; }
      one(noise == 2 ? 20000 : 100);              // a loop() that takes 20 ms
    }
    g_intervals = nullptr;
    const std::vector<uint32_t> want = ideal(9600, hemy::kServiceRawSpeed);
    CHECK(found.size() == want.size());
    int worst = 0;
    for (size_t i = 0; i < std::min(found.size(), want.size()); ++i) worst = std::max(worst, std::abs(static_cast<int>(found[i]) - static_cast<int>(want[i])));
    if (worst > 2) printf("  noise %d: %d us\n", noise, worst);
    CHECK(worst <= 2);
  }
}
TEST(A_late_interrupt_never_makes_two_steps_too_close) {
  fresh();
  usb("$J=G91G21X30000F3000"); while (!steps::running()) one();
  std::vector<uint32_t> found; g_intervals = &found;
  for (int i = 0; steps::running(); ++i) { g_alarmLate = i % 7 == 0 ? 900 : i % 3 == 0 ? 15 : 0; one(50); if (i % 10000 == 0) usb("?"); }
  g_intervals = nullptr; g_alarmLate = 0;
  CHECK(found.size() > 5000 && *std::min_element(found.begin(), found.end()) >= 333 - 21);
  waitIdle(); CHECK(g_az.lost == 0 && std::fabs(status().x - 30000) <= 1);
}
TEST(When_loop_hangs_the_motor_stops_and_the_board_restarts) {
  for (const char *axes : {"X", "Y"}) {
    fresh();
    usb(std::string("$J=G91G21") + axes + "60000F3000"); spin(3); CHECK(steps::running());
    const long at = turned();
    tick(1200000);                                // loop() does not come back for 1.2 s
    CHECK(!steps::running() && std::labs(turned() - at) < 2200);
    const long still = turned();
    g_fedUs = g_us;                               // this test is not about the watchdog
    spin(3); CHECK(turned() == still && !status().moving && logged("the program was too slow"));  // it came back: no surprise
    CHECK(indiMove(axes[0] == 'X' ? 300 : 0, axes[0] == 'Y' ? 300 : 0) == "OK");                  // and no step was lost
    usb(std::string("$J=G91G21") + axes + "30000F3000"); spin(3); CHECK(steps::running());
    tick(5000000); CHECK(g_bitten && !steps::running());                                          // it never comes back: the watchdog
    startBoard(); CHECK(!motorHasCurrent() && says("pos:unknown"));                               // on its way: never guess
  }
}
TEST(A_timer_that_stops_is_not_fed) {
  fresh();
  usb("$J=G91G21X60000F2000"); spin(3); CHECK(steps::running());
  g_alarm.armed = false;                          // the interrupt never comes
  for (int i = 0; i < 60 && !g_bitten; ++i) spin(0.1);
  CHECK(g_bitten);
  startBoard(); CHECK(says("pos:unknown"));
}
TEST(The_flash_is_written_only_around_a_move_and_only_when_something_changed) {
  fresh(); CHECK(indiMove(300, 300) == "OK"); spin(1);
  int n = g_flashWrites;
  spin(600, 1000); for (int i = 0; i < 50; ++i) { usb("$BASE?"); mount("?"); usb("$J=G91G21X999999F2000"); }
  usb("$BASE=confirm"); usb("$BASE=rod,104"); usb("$BASE=current,1000,1200"); usb("$BASE=start,ask"); usb("$BASE=latitude,0");
  startBoard(); spin(3); startBoard(); spin(3);
  if (g_flashWrites != n) printf("  %d writings\n", g_flashWrites - n);
  CHECK(g_flashWrites == n);
  CHECK(indiMove(300, 300) == "OK"); spin(1);
  CHECK(g_flashWrites == n + 2);                  // "on its way" before the first step, the new place after the last one
  usb("$J=G91G21X30000F2000"); spin(1); n = g_flashWrites;
  for (int i = 0; i < 12; ++i) { usb("$BASE?"); CHECK(usb("$BASE=current,900,900").rfind("error: wait", 0) == 0); spin(0.5); }
  CHECK(steps::running() && !store::savePlace(hemy::makeRecord(1, 2, true, hemy::Place::Known)));  // even if somebody asked for it
  CHECK(g_flashWrites == n);
  usb("!"); spin(3); CHECK(g_flashWrites == n + 1);
}
TEST(A_memory_that_cannot_be_written_moves_nothing) {
  fresh(); CHECK(indiMove(300, 300) == "OK"); spin(1);
  g_flashBroken = true;                           // without the mark "on its way", a power cut would give a false place
  const long at = turned();
  usb("$J=G91G21X3000F2000"); spin(5);
  CHECK(turned() == at && says("blocked:the memory of the board cannot be written") && refused("$J=G91G21X3000F2000", "cannot be written"));
  CHECK(refused("$BASE=current,900,900", "cannot be written") && usb("$BASE?short").find("|block:memory|") != std::string::npos);
  g_flashBroken = false;
  CHECK_EQ_STR(usb("$BASE=set,0,43"), "ok"); CHECK(indiMove(300, 0) == "OK");
}
TEST(The_drivers_are_read_however_the_wire_behaves) {
  for (Wire w : {Wire::High, Wire::Low, Wire::Late, Wire::OnlyIfHeld}) {
    fresh(); g_wire = w; startBoard();
    CHECK(says("|drivers:ok|") && indiMove(300, -300) == "OK");
    spin(20); powerOff(); spin(5); powerOn(); spin(5);        // the drivers have forgotten how long to wait before an answer
    CHECK(says("|drivers:ok|") && hasCurrentOf(0, kMaAz) && hasCurrentOf(1, kMaAlt));
  }
}
TEST(Drivers_that_do_not_answer_never_get_a_step) {
  fresh(); CHECK(indiMove(300, 300) == "OK"); spin(1);
  g_wire = Wire::Dead; spin(8);
  const long at = turned();
  CHECK(says("|drivers:lost|") && refused("$J=G91G21X300F2000", "the motor drivers do not answer: is the 12 V on") && refused("$J=G91G21Y300F2000", "do not answer"));
  usb("$BASE=service,on"); CHECK(refused("$BASE=motor,x,1", "do not answer")); usb("$BASE=service,off");
  startBoard(); spin(3);
  CHECK(says("|drivers:lost|") && says("pos:to-confirm") && refused("$J=G91G21X300F2000", "do not answer"));
  CHECK(turned() == at && g_az.lost + g_alt.lost == 0 && !motorHasCurrent());
  g_wire = Wire::Low; spin(5); CHECK(says("|drivers:ok|"));
  usb("$BASE=confirm"); CHECK(indiMove(300, 0) == "OK");
  for (int deaf : {0, 1}) {                       // answers, but does not take its settings: any current is possible
    g_chip[deaf].deaf = true; const long m = turned();
    usb("$J=G91G21X300Y300F2000"); spin(8);
    CHECK(turned() == m && says("|drivers:lost|"));
    g_chip[deaf].deaf = false; spin(5); CHECK(indiMove(300, 300) == "OK");
  }
}
TEST(A_fault_that_the_driver_has_forgotten_is_noticed_after_the_move) {
  fresh(); CHECK(indiMove(300, 300) == "OK");
  usb("$J=G91G21X30000F2000"); spin(3);
  g_chip[0].reg[0x01] |= 2;                       // a short circuit for a moment: the driver has switched off, then on again
  waitIdle(); spin(1);
  CHECK(says("pos:unknown") && logged("switched its motor off"));
}
TEST(Currents_stay_under_the_maximum_that_was_asked) {
  for (int mA = hemy::kMinRunMa; mA <= hemy::kMaxAltMa; mA += 7) {
    Chip c; c.reg[0x10] = static_cast<uint32_t>(wire::currentScale(mA)) << 8;
    CHECK(c.milliamps() <= mA && c.milliamps() > mA - 56);
  }
}
