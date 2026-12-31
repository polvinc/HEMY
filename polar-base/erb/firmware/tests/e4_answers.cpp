// Writes the answers of the E4 firmware (polar-base/firmware, untouched) to the questions of e4_answers.txt:
//   its sources, its simulated board and the library AccelStepper 1.64 are needed, see run_tests.sh.
#include <firmware.h>  // the one of polar-base/firmware/tests/hemy

#include <fstream>
#include <iostream>

#include "e4_questions.h"

int main(int, char **argv) {
  auto spin = [](double s) { const uint64_t end = g_us + static_cast<uint64_t>(s * 1e6); while (g_us < end) { loop(); g_us += 20; } };
  g_az.place(0); g_alt.place(43);
  for (int a : {1, 3}) g_drvStatus[a] = 0xC0000000;
  startBoard(); spin(1);
  Player p{[&](const std::string &q) {
             Serial.out.clear();
             Serial.in += q + "\n";
             spin(q == "?" ? 0.02 : 0.1);
             std::string a = Serial.out, clean;
             for (char c : a) if (c != '\r') clean += c;
             return clean;
           },
           spin, [&] { powerOff(); powerOn(); startBoard(); spin(1); }};
  std::ifstream in(argv[1]);
  for (std::string line; in.peek() == '/' && std::getline(in, line);) std::cout << line << "\n";
  for (const Talk &t : readTalks(in)) { const std::string a = p.play(t.question); std::cout << t.question << "\n" << a; }
}
