// The grammar of the moves comes from OAPA 1.3.7 by Michele Bergo (MIT, see LICENSE-OAPA).
#include "protocol.h"

#include <Arduino.h>

#include <cmath>
#include <cstdlib>
#include <cstring>

#include "events.h"
#include "hemy/base_service.h"
#include "hemy/erb_board.h"
#include "loop_service.h"
#include "nina_bridge.h"

namespace protocol {
namespace {

constexpr float kDefaultSpeed = 2000, kSpeedMin = 50, kSpeedMax = 3000;  // units per second

bool digit(char c) { return c >= '0' && c <= '9'; }

hemy::BaseAxis *axisByLetter(char letter) {
  if (letter == 'X' || letter == 'x') return &base::azimuth;
  if (letter == 'Y' || letter == 'y') return &base::altitude;
  return nullptr;
}
bool directMove(const std::string &s) { return s.size() > 1 && axisByLetter(s[0]) != nullptr && (digit(s[1]) || s[1] == '-'); }

// The number that follows a letter: "X-42.5" out of "G91G21X-42.5F800". false: the letter is not there.
bool readAxisValue(const std::string &spec, char letter, float &value) {
  const size_t at = spec.find(letter);
  if (at == std::string::npos) return false;
  size_t end = at + 1;
  while (end < spec.size() && (digit(spec[end]) || spec[end] == '.' || spec[end] == '-')) ++end;
  value = static_cast<float>(std::atof(spec.substr(at + 1, end - at - 1).c_str()));
  return true;
}

// $J=G91G21X<n>F<f> (relative), $J=G53X<n>F<f> (absolute)
void jog(const std::string &spec) {
  const bool relative = spec.find("G91") != std::string::npos;
  if (!relative && spec.find("G53") == std::string::npos) return;
  float feed = 0, value = 0;
  float speed = kDefaultSpeed;
  if (readAxisValue(spec, 'F', feed) && feed > 0) speed = feed < kSpeedMin ? kSpeedMin : feed > kSpeedMax ? kSpeedMax : feed;
  for (char letter : {'X', 'Y'}) {
    if (!readAxisValue(spec, letter, value)) continue;
    hemy::BaseAxis &axis = *axisByLetter(letter);
    axis.setMaxSpeed(speed);
    if (relative) axis.move(std::lround(value)); else axis.moveTo(std::lround(value));
  }
}

std::string statusFrame() {
  char frame[96];
  ninabridge::formatStatusFrame(base::moving() ? "Run" : "Idle", base::azimuth.currentPosition(), base::altitude.currentPosition(), FW_VERSION, frame, sizeof frame);
  return std::string(frame) + "\r\nok";
}

// A name that never changes, in the shape of the network address that the E4 board gave: from the number of the flash chip.
std::string identity() {
  const char *id = rp2040.getChipID();
  const size_t n = std::strlen(id);
  std::string mac;
  for (size_t i = n > 12 ? n - 12 : 0; i < n; i += 2) mac += (mac.empty() ? "" : ":") + std::string(id + i, 2);
  char line[96];
  ninabridge::formatIdentity(mac.c_str(), board::kName, FW_VERSION, line, sizeof line);
  return line;
}

// The commands of N.I.N.A. false: the line is none of them.
bool bridge(const std::string &line, int port, std::string &reply) {
  using ninabridge::Kind;
  const ninabridge::Command c = ninabridge::parse(line.c_str());
  char text[400] = "ok";
  switch (c.kind) {
    case Kind::None: return false;
    case Kind::Reading: loopservice::fedBy(port); loopservice::ninaReading(c.a, c.b, millis()); break;
    case Kind::Factors: loopservice::ninaFactors(c.a, c.b); break;
    case Kind::CalibrateStart: loopservice::fedBy(port); loopservice::ninaCalibrateStart(millis()); break;
    case Kind::CalibrateOnly: loopservice::fedBy(port); loopservice::ninaCalibrateStart(millis(), false); break;
    case Kind::CalibrateStop: loopservice::ninaCalibrateStop(); break;
    case Kind::Tolerance: loopservice::ninaTolerance(c.a); break;
    case Kind::MoveCap: loopservice::ninaMoveCap(c.a); break;
    case Kind::Backlash: loopservice::ninaBacklash(); break;
    case Kind::Start: loopservice::fedBy(port); loopservice::ninaStart(); break;
    case Kind::Stop: loopservice::ninaStop(); break;
    case Kind::RelativeMove: {
      const char *refused = loopservice::ninaRelativeMove(c.a, c.b, millis());
      if (refused == nullptr) { loopservice::fedBy(port); break; }
      events::add("move", "relative move refused: %s", refused);
      reply = "error";
      return true;
    }
    case Kind::CalibrationQuery: loopservice::ninaCalibrationStatus(text, sizeof text); break;
    case Kind::StatusQuery: loopservice::ninaStatus(text, sizeof text); break;
    case Kind::RelativeQuery: loopservice::ninaRelativeStatus(text, sizeof text); break;
    case Kind::ProtocolQuery: ninabridge::formatProtocol(text, sizeof text); break;
    case Kind::MoveCapQuery: ninabridge::formatMoveCapLimit(loopservice::kMoveCapArcmin, text, sizeof text); break;
    case Kind::IdentityQuery: reply = identity(); return true;
    case Kind::EventQuery: {
      EventLog::Item item;
      uint32_t last = 0;
      const bool found = events::next(c.seq, item, last);
      ninabridge::formatEvent(found ? &item : nullptr, last, text, sizeof text);
      break;
    }
    case Kind::Invalid: reply = "error"; return true;
  }
  reply = text;
  return true;
}

void move(const std::string &line) {
  if (line.rfind("$J=", 0) == 0) { jog(line.substr(3)); return; }
  if (!directMove(line)) return;
  hemy::BaseAxis &axis = *axisByLetter(line[0]);
  axis.setMaxSpeed(kDefaultSpeed);
  axis.move(std::atol(line.c_str() + 1));
}

}  // namespace

std::string answer(const std::string &text, int port) {
  const size_t from = text.find_first_not_of(" \t"), to = text.find_last_not_of(" \t");
  const std::string line = from == std::string::npos ? "" : text.substr(from, to - from + 1);
  std::string reply;
  if (line[0] == '?') return statusFrame();
  if (base::command(line.c_str(), reply)) return reply;
  if (const char *motor = hemy::hostDriverReply(line.c_str())) return motor;
  if (line.rfind("$H", 0) == 0) return "error: use $BASE=middle";
  if (bridge(line, port, reply)) return reply;
  switch (hemy::lineKind(line.c_str())) {
    case hemy::LineKind::Unknown: return "error: unknown command";
    case hemy::LineKind::Stop:  // from either port, whoever has asked for the move
      loopservice::stoppedByPerson();
      loopservice::ninaUserMotion();
      base::stopAll();
      return "ok";
    case hemy::LineKind::Order: break;
  }
  const bool jogging = line.rfind("$J=", 0) == 0 || directMove(line);
  if (!jogging) return line.size() < 2 ? "error" : "ok";
  loopservice::ninaUserMotion();
  // A refused move answers "error: <reason>", and KStars shows the reason in its log.
  base::beginCommand();
  move(line);
  if (const char *why = base::endCommand()) return std::string("error: ") + why;
  base::hostAskedMove(port);  // from now on, silence of this port stops the move
  return "ok";
}

const char *carryOut(const char *order) {
  if (order[0] == '!') { base::stopAll(); return nullptr; }
  base::beginCommand();
  move(order);
  return base::endCommand();
}

}  // namespace protocol
