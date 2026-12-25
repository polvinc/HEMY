// The parts of the firmware that need a real ESP32 (Wi-Fi, web server, event memory), reduced to
// what the motor side sees of them.
#include <cstdarg>
#include <deque>

#include "Arduino.h"
#include "asiair_client.h"
#include "board.h"
#include "device_state.h"
#include "net.h"
#include "shared_state.h"
#include "web_bridge.h"
#include "web_server.h"

std::deque<std::string> g_queue, g_events;
bool g_stop, g_loopStop, g_cfgPending = true, g_talk = false;
devset::LoopConfig g_cfg;

namespace device {
void begin() {}
void logEvent(const char *code, const char *fmt, ...) {
  char t[81];  // as long as in the real firmware
  va_list a;
  va_start(a, fmt);
  vsnprintf(t, sizeof t, fmt, a);
  va_end(a);
  g_events.push_back(std::string(code) + ": " + t);
  if (g_talk) { printf("    [%9.3f s] %s: %s\n", g_us / 1e6, code, t); fflush(stdout); }
}
void addHistory(float, float, bool) {}
size_t readEvents(uint32_t, EventLog::Item *, size_t, uint32_t &) { return 0; }
devset::LoopConfig loopConfig() { return g_cfg; }
bool takeLoopConfigChange(devset::LoopConfig &o) { bool p = g_cfgPending; g_cfgPending = false; o = g_cfg; return p; }
void publishActiveDrivers(const devset::DriverConfig &, const devset::DriverConfig &) {}
static bool inverted[2];
bool motorInverted(char axis) { return inverted[axis == 'Y']; }
void saveMotorInverted(char axis, bool on) { inverted[axis == 'Y'] = on; }
}  // namespace device
namespace shared {
void begin() {}
bool enqueueCommand(const char *c) { g_queue.push_back(c); return true; }
bool popCommand(char *o) {
  if (g_queue.empty()) return false;
  snprintf(o, web::kCommandLen, "%s", g_queue.front().c_str());
  g_queue.pop_front();
  return true;
}
void requestStop() { g_stop = true; }
bool takeStopRequest() { bool s = g_stop; g_stop = false; return s; }
void publish(const StatusSnapshot &) {}
bool takeLoopStartRequest() { return false; }
void requestLoopStop() { g_loopStop = true; }
bool takeLoopStopRequest() { bool s = g_loopStop; g_loopStop = false; return s; }
bool takeSimRequest(SimRequest &) { return false; }
void publishLoop(const LoopStatusSnapshot &) {}
bool takeCalibrationStartRequest() { return false; }
void publishCalibration(const CalibrationSnapshot &) {}
void publishAsiair(const AsiairSnapshot &) {}
}  // namespace shared
namespace net {
void begin() {}
uint32_t bootCount() { return 1; }
const char *resetReasonName() { return "POWERON"; }
bool inSetupMode() { return false; }
bool enabled() { return true; }
void saveEnabled(bool) {}
bool saveCredentials(const char *, const char *) { return true; }
String describe(bool withKey) { return withKey ? "<WIFI|state:simulated|setup-key:SECRET|>" : "<WIFI|state:simulated|>"; }
}  // namespace net
namespace webserver { void begin(const char *, const char *, const char *) {} }
namespace asiairclient { void begin() {} bool popEvent(asiair::AsiairEvent &) { return false; } }
