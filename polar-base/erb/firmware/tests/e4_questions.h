// One list of questions for two firmwares: the one of the E4 board writes its answers in e4_answers.txt, the one of the ERB board
// must give the same. In the file: "> question", then its answer. "@" is not a question: idle = wait for the end of the moves.
#pragma once
#include <functional>
#include <istream>
#include <string>
#include <vector>

struct Talk { std::string question, answer; };
inline std::vector<Talk> readTalks(std::istream &in) {
  std::vector<Talk> all;
  for (std::string line; std::getline(in, line);) {
    if (line.rfind("//", 0) == 0) continue;
    if (line[0] == '>' || line[0] == '@') all.push_back({line, ""});
    else if (!all.empty()) all.back().answer += line + "\n";
  }
  return all;
}
struct Player {
  std::function<std::string(const std::string &)> ask;  // the whole answer, with \n only
  std::function<void(double)> spin;
  std::function<void()> cutAndRestart;
  std::string play(const std::string &question) {
    if (question[0] == '>') return ask(question.size() > 2 ? question.substr(2) : "");
    if (question == "@restart after a power cut") cutAndRestart();
    if (question == "@idle") for (int i = 0; i < 400 && ask("?").rfind("<Idle", 0) != 0; ++i) spin(0.5);
    spin(1);
    return "";
  }
};
