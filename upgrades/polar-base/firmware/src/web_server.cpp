#include "web_server.h"

#include <Arduino.h>
#include <ESPAsyncWebServer.h>
#include <Update.h>
#include <esp_ota_ops.h>

#include <cmath>

#include "loop/loop_status_json.h"

#include <cstring>

#include "asiair/asiair_status.h"
#include "asiair_client.h"
#include "device_config.h"
#include "device_state.h"
#include "loop/calibration_status.h"
#include "page_json.h"

#include "hemy/base_service.h"
#include "net.h"
#include "net_rules.h"
#include "ota_rules.h"
#include "shared_state.h"
#include "status_json.h"
#include "web_assets.h"
#include "web_bridge.h"

namespace webserver {
namespace {

AsyncWebServer server(80);
const char *firmwareVersion = "";
const char *firmwareBoard = "";
const char *firmwareMark = "";

void sendPage(AsyncWebServerRequest *req, const uint8_t *gz, size_t len) {
  AsyncWebServerResponse *res = req->beginResponse(200, "text/html", gz, len);
  res->addHeader("Content-Encoding", "gzip");
  res->addHeader("Cache-Control", "no-store");
  req->send(res);
}

String formField(AsyncWebServerRequest *req, const char *name) {
  return req->hasParam(name, true) ? req->getParam(name, true)->value() : String();
}

double numberField(AsyncWebServerRequest *req, const char *name, double fallback) {
  String value = formField(req, name);
  return value.length() ? value.toDouble() : fallback;
}

uint32_t sinceParam(AsyncWebServerRequest *req) {
  return req->hasParam("since") ? static_cast<uint32_t>(req->getParam("since")->value().toInt()) : 0;
}

bool loopRunning() {
  LoopStatusSnapshot s = shared::readLoop();
  return std::strcmp(s.phase, "idle") != 0 && std::strcmp(s.phase, "ended") != 0;
}

bool calibrating() {
  CalibrationSnapshot c = shared::readCalibration();
  for (const char *state : {"preloading", "baseline", "probing", "measuring", "restoring"}) {
    if (std::strcmp(c.state, state) == 0) return true;
  }
  return false;
}

// Firmware update state. Every handler runs on the single AsyncTCP task, so plain statics are safe.
ota::Lockout otaLockout;
ota::UploadGate otaGate;
uint32_t otaNextId = 1;
enum class OtaResult : uint8_t { Rejected, Writing, Done };

// One per upload request, kept in req->_tempObject (the server frees it with the request),
// so a second upload's outcome never overwrites the first one's.
struct OtaUpload {
  uint32_t id;
  OtaResult result;
  int code;
  char message[80];
  size_t bytes;
  size_t markSeen;  // HEMY
};

void otaReject(OtaUpload *u, int code, const char *message) {
  u->result = OtaResult::Rejected;
  u->code = code;
  std::snprintf(u->message, sizeof u->message, "%s", message);
}

const char *otaBusyReason() {
  StatusSnapshot s = shared::read();
  if (s.ninaActive) return "A PC is controlling OAPA";
  if (loopRunning()) return "automatic alignment is running";
  if (calibrating()) return "calibration is running";
  if (s.running) return "motors are moving";
  return nullptr;
}

// Checked on the first chunk, before a single byte is written.
bool otaAuthorized(AsyncWebServerRequest *req, OtaUpload *u) {
  uint32_t now = millis();
  if (!device::otaPasswordSet()) {
    otaReject(u, 403, "set an update password in System first");
    return false;
  }
  if (otaLockout.locked(now)) {
    otaReject(u, 429, "too many wrong passwords, wait a minute");
    return false;
  }
  String password = req->hasHeader("X-OTA-Password") ? req->header("X-OTA-Password") : String();
  if (!device::checkOtaPassword(password.c_str())) {
    otaLockout.fail(now);
    otaReject(u, 401, "wrong password");
    return false;
  }
  otaLockout.succeed();
  return true;
}

void sendSettings(AsyncWebServerRequest *req, const devset::LoopConfig &c) {
  char host[16];
  device::asiairHost(host, sizeof host);
  char body[320];
  formatSettingsJson(c, host, body, sizeof body);
  req->send(200, "application/json", body);
}

}  // namespace

void begin(const char *fwVersion, const char *board, const char *imageMark) {
  firmwareVersion = fwVersion;
  firmwareBoard = board;
  firmwareMark = imageMark;

  // HEMY: a page of another site, open on the same phone, could send commands here. It cannot add
  // this header, so only our own page can give orders. The firmware upload has its own password.
  server.addMiddleware([](AsyncWebServerRequest *req, ArMiddlewareNext next) {
    if (req->method() != HTTP_GET && !req->hasHeader("X-HEMY") && !req->hasHeader("X-OTA-Password")) {
      req->send(403, "text/plain", "use the page of the base");
      return;
    }
    // Saving in flash stops the processor for some milliseconds: not while a motor turns.
    bool stop = req->url() == "/api/stop" || req->url() == "/api/loop/stop";
    if (req->method() != HTTP_GET && !stop && !netrules::ownHost(req->host().c_str(), net::hostname())) {
      char text[120];
      std::snprintf(text, sizeof text, "open the page at http://%s.local or by the address of the base (192.168.4.1 on its own network)", net::hostname());
      req->send(403, "text/plain", text);
      return;
    }
    if (req->method() != HTTP_GET && !stop && shared::read().running) {
      req->send(409, "text/plain", "wait until the motors stand still, or press STOP");
      return;
    }
    next();
  });

  // HEMY: position, load and settings of the base.
  server.on("/api/base", HTTP_GET, [](AsyncWebServerRequest *req) {
    char body[hemy::kBaseJsonSize];
    if (hemy::formatBaseJson(base::snapshot(), body, sizeof body) < 0) {
      req->send(500, "text/plain", "base status too long");
      return;
    }
    req->send(200, "application/json", body);
  });
  server.on("/api/base", HTTP_POST, [](AsyncWebServerRequest *req) {
    String cmd = String("$BASE=") + formField(req, "cmd");
    if (!web::isBaseCommand(cmd.c_str())) {
      req->send(400, "text/plain", "invalid command");
      return;
    }
    hemy::BaseCommand parsed = hemy::parseBaseCommand(cmd.c_str() + 6);
    if (parsed.verb == hemy::BaseVerb::Invalid) {
      req->send(400, "text/plain", parsed.error);
      return;
    }
    if (!shared::enqueueCommand(cmd.c_str())) {
      req->send(503, "text/plain", "busy, try again");
      return;
    }
    req->send(202, "text/plain", "ok");
  });

  server.on("/base", HTTP_GET, [](AsyncWebServerRequest *req) { sendPage(req, INDEX_HTML_GZ, INDEX_HTML_GZ_LEN); });

  server.on("/", HTTP_GET, [](AsyncWebServerRequest *req) {
    if (net::inSetupMode()) sendPage(req, SETUP_HTML_GZ, SETUP_HTML_GZ_LEN);
    else sendPage(req, INDEX_HTML_GZ, INDEX_HTML_GZ_LEN);
  });

  server.on("/setup", HTTP_GET, [](AsyncWebServerRequest *req) {
    sendPage(req, SETUP_HTML_GZ, SETUP_HTML_GZ_LEN);
  });

  server.on("/api/status", HTTP_GET, [](AsyncWebServerRequest *req) {
    StatusSnapshot s = shared::read();
    s.stationConnected = net::stationConnected();
    s.rssi = net::rssi();
    s.uptimeS = millis() / 1000;
    s.bootCount = net::bootCount();
    s.resetReason = net::resetReasonName();
    s.fwVersion = firmwareVersion;
    s.board = firmwareBoard;
    s.host = net::hostname();
    char body[288];
    if (formatStatusJson(s, body, sizeof body) < 0) {
      req->send(500, "text/plain", "status too long");
      return;
    }
    req->send(200, "application/json", body);
  });

  server.on("/api/jog", HTTP_POST, [](AsyncWebServerRequest *req) {
    if (shared::read().ninaActive) {
      req->send(409, "text/plain", "A PC is controlling OAPA");
      return;
    }
    String axis = formField(req, "axis");
    String feed = formField(req, "feed");
    char cmd[web::kCommandLen];
    bool valid = axis.length() == 1 &&
                 web::buildJogCommand(axis.charAt(0), formField(req, "steps").toInt(),
                                      feed.length() ? feed.toInt() : web::kDefaultFeed, cmd, sizeof cmd);
    if (!valid) {
      req->send(400, "text/plain", "invalid jog");
      return;
    }
    if (!shared::enqueueCommand(cmd)) {
      req->send(503, "text/plain", "busy, try again");
      return;
    }
    req->send(202, "text/plain", cmd);
  });

  // STOP is accepted even while N.I.N.A. is active: stopping is always safe.
  server.on("/api/stop", HTTP_POST, [](AsyncWebServerRequest *req) {
    shared::requestStop();
    shared::requestLoopStop();
    req->send(202, "text/plain", "stopping");
  });

  // HEMY: before "/api/wifi", because the server gives a request to the first address it begins with.
  server.on("/api/wifi/reset", HTTP_POST, [](AsyncWebServerRequest *req) {
    net::clearCredentials();
    device::clearOtaPassword();  // the recovery path for a forgotten update password
    device::logEvent("wifi", "network and update password forgotten, restarting into the setup network");
    req->send(200, "text/plain", "restarting into the setup network");
    net::requestRestart();
  });

  server.on("/api/wifi", HTTP_POST, [](AsyncWebServerRequest *req) {
    String ssid = formField(req, "ssid");
    String password = formField(req, "password");
    if (!net::saveCredentials(ssid.c_str(), password.c_str())) {
      req->send(400, "text/plain", "SSID 1-32 characters; password empty or 8-63 characters");
      return;
    }
    req->send(200, "text/plain", "saved");
    net::requestRestart();
  });

  server.on("/api/loop", HTTP_GET, [](AsyncWebServerRequest *req) {
    char body[512];
    if (formatLoopJson(shared::readLoop(), body, sizeof body) < 0) {
      req->send(500, "text/plain", "loop status too long");
      return;
    }
    req->send(200, "application/json", body);
  });

  server.on("/api/loop/start", HTTP_POST, [](AsyncWebServerRequest *req) {
    if (shared::read().ninaActive) {
      req->send(409, "text/plain", "A PC is controlling OAPA");
      return;
    }
    if (calibrating()) {
      req->send(409, "text/plain", "calibration is running");
      return;
    }
    if (!shared::readLoop().sourceReady) {
      req->send(409, "text/plain", "no error source: start the PA on ASIAIR or enable the simulator");
      return;
    }
    shared::requestLoopStart();
    req->send(202, "text/plain", "starting");
  });

  server.on("/api/loop/stop", HTTP_POST, [](AsyncWebServerRequest *req) {
    shared::requestLoopStop();
    req->send(202, "text/plain", "stopping");
  });

  server.on("/api/settings", HTTP_GET, [](AsyncWebServerRequest *req) { sendSettings(req, device::loopConfig()); });

  server.on("/api/settings", HTTP_POST, [](AsyncWebServerRequest *req) {
    devset::LoopConfig c = device::loopConfig();
    c.toleranceArcmin = numberField(req, "tolerance", c.toleranceArcmin);
    c.userCapArcmin = numberField(req, "cap", c.userCapArcmin);
    double settle = numberField(req, "settleMs", c.settleMs);
    c.settleMs = settle < 0 ? 999999u : static_cast<uint32_t>(settle);
    c.feed = static_cast<int>(numberField(req, "feed", c.feed));
    c.calThresholdArcmin = numberField(req, "calThresholdArcmin", c.calThresholdArcmin);
    if (const char *error = devset::validateLoop(c)) {
      req->send(400, "text/plain", error);
      return;
    }
    bool hostGiven = req->hasParam("asiairHost", true);
    String host = formField(req, "asiairHost");
    if (hostGiven) {
      if (const char *error = devset::validateHost(host.c_str())) {
        req->send(400, "text/plain", error);
        return;
      }
    }
    device::saveLoopConfig(c);
    if (hostGiven) {
      device::saveAsiairHost(host.c_str());
      device::logEvent("settings", "ASIAIR address %s", host.length() ? host.c_str() : "automatic");
      asiairclient::reconnect();
    }
    device::logEvent("settings", "tolerance %.2f', cap %.0f'", c.toleranceArcmin, c.userCapArcmin);
    sendSettings(req, c);
  });

  server.on("/api/direction", HTTP_GET, [](AsyncWebServerRequest *req) {
    char body[48];
    std::snprintf(body, sizeof body, "{\"invertX\":%s,\"invertY\":%s}", device::motorInverted('X') ? "true" : "false",
                  device::motorInverted('Y') ? "true" : "false");
    req->send(200, "application/json", body);
  });

  server.on("/api/move", HTTP_POST, [](AsyncWebServerRequest *req) {
    if (shared::read().ninaActive) {
      req->send(409, "text/plain", "A PC is controlling OAPA");
      return;
    }
    if (loopRunning()) {
      req->send(409, "text/plain", "automatic alignment is running");
      return;
    }
    if (calibrating()) {
      req->send(409, "text/plain", "calibration is running");
      return;
    }
    devset::LoopConfig config = device::loopConfig();
    String axisField = formField(req, "axis");
    char axis = axisField.length() == 1 ? axisField.charAt(0) : '?';
    double factor = axis == 'Y' ? config.factorY : config.factorX;
    char cmd[web::kCommandLen];
    if (!devset::moveCommand(axis, numberField(req, "arcmin", 0), factor,
                             static_cast<int>(numberField(req, "feed", config.feed)), cmd, sizeof cmd)) {
      req->send(400, "text/plain", "invalid move");
      return;
    }
    if (!shared::enqueueCommand(cmd)) {
      req->send(503, "text/plain", "busy, try again");
      return;
    }
    req->send(202, "text/plain", cmd);
  });

  server.on("/api/events", HTTP_GET, [](AsyncWebServerRequest *req) {
    // Static buffers are safe: every handler runs on the single AsyncTCP task.
    static EventLog::Item items[25];
    static char body[4096];
    uint32_t last = 0;
    size_t n = device::readEvents(sinceParam(req), items, 25, last);
    if (formatEventsJson(items, n, last, body, sizeof body) < 0) {
      req->send(500, "text/plain", "events too long");
      return;
    }
    req->send(200, "application/json", body);
  });

  server.on("/api/history", HTTP_GET, [](AsyncWebServerRequest *req) {
    static HistoryLog::Item items[100];
    static char body[4096];
    uint32_t last = 0;
    size_t n = device::readHistory(sinceParam(req), items, 100, last);
    if (formatHistoryJson(items, n, last, body, sizeof body) < 0) {
      req->send(500, "text/plain", "history too long");
      return;
    }
    req->send(200, "application/json", body);
  });

  server.on("/api/asiair", HTTP_GET, [](AsyncWebServerRequest *req) {
    AsiairSnapshot s = shared::readAsiair();
    asiairclient::Status link = asiairclient::status();
    s.connected = link.connected;
    std::snprintf(s.host, sizeof s.host, "%s", link.host);
    s.lines = link.lines;
    s.badLines = link.badLines;
    char body[512];
    if (formatAsiairJson(s, body, sizeof body) < 0) {
      req->send(500, "text/plain", "asiair status too long");
      return;
    }
    req->send(200, "application/json", body);
  });

  server.on("/api/ota", HTTP_GET, [](AsyncWebServerRequest *req) {
    const esp_partition_t *running = esp_ota_get_running_partition();
    char body[128];
    std::snprintf(body, sizeof body, "{\"passwordSet\":%s,\"lockedMs\":%lu,\"partition\":\"%s\"}",
                  device::otaPasswordSet() ? "true" : "false",
                  static_cast<unsigned long>(otaLockout.remainingMs(millis())), running ? running->label : "");
    req->send(200, "application/json", body);
  });

  server.on("/api/ota/password", HTTP_POST, [](AsyncWebServerRequest *req) {
    uint32_t now = millis();
    if (otaLockout.locked(now)) {
      req->send(429, "text/plain", "too many wrong passwords, wait a minute");
      return;
    }
    if (device::otaPasswordSet() && !device::checkOtaPassword(formField(req, "current").c_str())) {
      otaLockout.fail(now);
      req->send(401, "text/plain", "current password is wrong");
      return;
    }
    String password = formField(req, "password");
    if (const char *error = ota::validatePassword(password.c_str())) {
      req->send(400, "text/plain", error);
      return;
    }
    otaLockout.succeed();
    device::setOtaPassword(password.c_str());
    device::logEvent("ota", "update password set");
    req->send(200, "text/plain", "saved");
  });

  server.on(
      "/api/ota", HTTP_POST,
      [](AsyncWebServerRequest *req) {
        auto *u = static_cast<OtaUpload *>(req->_tempObject);
        if (!u) {
          req->send(400, "text/plain", "no firmware file received");
          return;
        }
        if (u->result == OtaResult::Done) {
          device::logEvent("ota", "firmware written (%lu bytes), restarting", static_cast<unsigned long>(u->bytes));
          req->send(200, "text/plain", "updated, restarting");
          net::requestRestart();  // the gate stays claimed until the restart
        } else if (u->result == OtaResult::Writing) {
          if (otaGate.owns(u->id, millis())) {  // the body ended without its last chunk
            Update.abort();
            otaGate.release(u->id);
          }
          req->send(400, "text/plain", "incomplete firmware file");
        } else {
          req->send(u->code, "text/plain", u->message);
        }
      },
      [](AsyncWebServerRequest *req, const String &, size_t index, uint8_t *data, size_t len, bool final) {
        uint32_t now = millis();
        OtaUpload *u = static_cast<OtaUpload *>(req->_tempObject);
        if (index == 0) {
          u = static_cast<OtaUpload *>(std::calloc(1, sizeof(OtaUpload)));
          if (!u) return;
          req->_tempObject = u;
          u->id = otaNextId++;
          if (const char *busy = otaBusyReason()) {
            otaReject(u, 409, busy);
            return;
          }
          if (!otaGate.claim(u->id, now)) {
            otaReject(u, 409, "update already in progress");
            return;
          }
          if (!otaAuthorized(req, u)) {
            otaGate.release(u->id);
            return;
          }
          if (!ota::looksLikeEsp32Image(data, len)) {
            otaGate.release(u->id);
            otaReject(u, 400, "not an ESP32 firmware image");
            return;
          }
          if (Update.isRunning()) Update.abort();  // an abandoned upload the gate has let go
          if (!Update.begin(UPDATE_SIZE_UNKNOWN, U_FLASH)) {
            otaGate.release(u->id);
            otaReject(u, 500, Update.errorString());
            return;
          }
          u->result = OtaResult::Writing;
          device::logEvent("ota", "update started");
        }
        if (!u || u->result != OtaResult::Writing) return;
        if (!otaGate.owns(u->id, now)) {  // abandoned for 15 s and taken by another upload
          otaReject(u, 409, "update taken over by another upload");
          return;
        }
        if (Update.write(data, len) != len) {
          otaReject(u, 500, Update.errorString());
          Update.abort();
          otaGate.release(u->id);
          return;
        }
        u->bytes += len;
        ota::lookForMark(firmwareMark, data, len, u->markSeen);
        if (final && firmwareMark[u->markSeen] != 0) {
          char why[80];
          std::snprintf(why, sizeof why, "not the firmware of this board (%s)", firmwareBoard);
          otaReject(u, 400, why);
          Update.abort();
          otaGate.release(u->id);
          return;
        }
        if (final) {
          if (Update.end(true)) {
            u->result = OtaResult::Done;
          } else {
            otaReject(u, 400, Update.errorString());  // checksum or size check failed: the old firmware stays
            otaGate.release(u->id);
          }
        }
      });

  // Captive portal: phones probe random URLs when joining the setup network.
  server.onNotFound([](AsyncWebServerRequest *req) {
    if (net::inSetupMode()) req->redirect("http://192.168.4.1/");
    else req->send(404, "text/plain", "not found");
  });

  server.begin();
}

}  // namespace webserver
