#include "net.h"

#include <Arduino.h>
#include <DNSServer.h>
#include <ESPmDNS.h>
#include <Preferences.h>
#include <WiFi.h>
#include <atomic>
#include <cstdio>
#include <esp_system.h>

#include "device_state.h"
#include "net_rules.h"

namespace net {
namespace {

// Built from the MAC at boot: several boards on one network would fight over a single fixed name.
// HEMY: also the name of the setup network. That network has a key: the page moves a telescope.
char hostname_[20] = "hemy-base";
char setupKey_[11] = "";
bool enabled_ = true;
constexpr uint32_t kTaskPeriodMs = 50;
constexpr uint32_t kRestartDelayMs = 1500;

Preferences prefs;
DNSServer dns;
String ssid, password;
std::atomic<netrules::Mode> mode{netrules::Mode::Connecting};
uint32_t modeSinceMs = 0, lastRetryMs = 0, restartAtMs = 0;
std::atomic<bool> restartPending{false};
bool mdnsStarted = false;
uint32_t boots = 0;

// Modem sleep wakes the radio only every DTIM beacon: measured 328 ms median
// and up to 4.5 s per request, which a STOP button cannot afford.
void keepRadioAwake() { WiFi.setSleep(false); }

void enterSetup(uint32_t now) {
  WiFi.mode(WIFI_AP_STA);
  keepRadioAwake();
  WiFi.softAP(hostname_, setupKey_);
  dns.start(53, "*", WiFi.softAPIP());
  mode = netrules::Mode::Setup;
  modeSinceMs = lastRetryMs = now;
  device::logEvent("wifi", "setup mode: network %s", hostname_);
}

void enterStation(uint32_t now) {
  dns.stop();
  WiFi.softAPdisconnect(true);
  WiFi.mode(WIFI_STA);
  if (!mdnsStarted && MDNS.begin(hostname_)) {
    MDNS.addService("http", "tcp", 80);
    mdnsStarted = true;
  }
  mode = netrules::Mode::Station;
  modeSinceMs = now;
  device::logEvent("wifi", "joined %s as %s (%s.local)", ssid.c_str(), WiFi.localIP().toString().c_str(), hostname_);
}

void apply(netrules::Action action, uint32_t now) {
  switch (action) {
    case netrules::Action::EnterSetup: enterSetup(now); break;
    case netrules::Action::EnterStation: enterStation(now); break;
    case netrules::Action::RetryStation:
      WiFi.begin(ssid.c_str(), password.c_str());
      lastRetryMs = now;
      break;
    case netrules::Action::BackToConnecting:
      mode = netrules::Mode::Connecting;  // WiFi auto-reconnect keeps trying
      device::logEvent("wifi", "link lost, reconnecting");
      modeSinceMs = now;
      break;
    case netrules::Action::None: break;
  }
}

void netTask(void *) {
  for (;;) {
    uint32_t now = millis();
    if (mode == netrules::Mode::Setup) dns.processNextRequest();
    netrules::Inputs in{ssid.length() > 0, WiFi.status() == WL_CONNECTED, now,
                        modeSinceMs, lastRetryMs, WiFi.softAPgetStationNum()};
    apply(netrules::decide(mode, in), now);
    if (restartPending && (uint32_t)(now - restartAtMs) >= kRestartDelayMs) ESP.restart();
    vTaskDelay(pdMS_TO_TICKS(kTaskPeriodMs));
  }
}

}  // namespace

void begin() {
  prefs.begin("oapa", false);
  boots = prefs.getUInt("boots", 0) + 1;
  prefs.putUInt("boots", boots);
  ssid = prefs.getString("ssid", "");
  password = prefs.getString("pass", "");
  enabled_ = prefs.getBool("wifion", true);
  String key = prefs.getString("apkey", "");
  if (key.length() != 10) {
    uint8_t random[10];
    esp_fill_random(random, sizeof random);
    netrules::setupKey(random, setupKey_, sizeof setupKey_);
    prefs.putString("apkey", setupKey_);
  } else {
    std::snprintf(setupKey_, sizeof setupKey_, "%s", key.c_str());
  }

  WiFi.persistent(false);  // credentials live in our own NVS namespace
  WiFi.setAutoReconnect(true);
  // Before any mode change, so DHCP and mDNS both announce the same name.
  uint8_t mac[6] = {0};
  WiFi.macAddress(mac);
  netrules::baseNameFromMac(mac, hostname_, sizeof hostname_);
  if (!enabled_) {
    WiFi.mode(WIFI_OFF);
    return;
  }
  WiFi.setHostname(hostname_);
  // The first WiFi mode is chosen here, synchronously, for two reasons:
  // - the web server opens its socket right after begin() returns; on a TCP/IP
  //   stack that was never started lwIP asserts (tcpip_api_call: Invalid mbox)
  //   and the board reboot-loops;
  // - switching STA -> AP_STA from the net task while the STA start was still
  //   in flight left softAP() reporting success with no beacon on the air.
  uint32_t now = millis();
  if (ssid.length() > 0) {
    WiFi.mode(WIFI_STA);
    keepRadioAwake();
    WiFi.begin(ssid.c_str(), password.c_str());
    modeSinceMs = now;
  } else {
    enterSetup(now);
  }
  // Core 0 with the WiFi stack; loop() and the motors stay alone on core 1.
  xTaskCreatePinnedToCore(netTask, "net", 4096, nullptr, 1, nullptr, 0);
}

bool stationConnected() { return WiFi.status() == WL_CONNECTED; }

const char *hostname() { return hostname_; }
bool inSetupMode() { return mode == netrules::Mode::Setup; }
bool enabled() { return enabled_; }
void saveEnabled(bool on) { prefs.putBool("wifion", on); }

String describe(bool withKey) {
  const char *key = withKey ? setupKey_ : "ask with $BASE?wifi";
  char text[220];
  if (!enabled_) {
    std::snprintf(text, sizeof text, "<WIFI|state:off|>");
  } else if (stationConnected()) {
    std::snprintf(text, sizeof text, "<WIFI|state:joined|network:%s|address:%s|page:http://%s.local|setup-key:%s|>", ssid.c_str(),
                  WiFi.localIP().toString().c_str(), hostname_, key);
  } else {
    std::snprintf(text, sizeof text, "<WIFI|state:%s|setup-network:%s|setup-key:%s|page:http://192.168.4.1|>",
                  inSetupMode() ? "setup" : "joining", hostname_, key);
  }
  return String(text);
}
int rssi() { return stationConnected() ? WiFi.RSSI() : 0; }
uint32_t bootCount() { return boots; }

const char *resetReasonName() {
  switch (esp_reset_reason()) {
    case ESP_RST_POWERON: return "POWERON";
    case ESP_RST_SW: return "SW";
    case ESP_RST_PANIC: return "PANIC";
    case ESP_RST_INT_WDT: return "INT_WDT";
    case ESP_RST_TASK_WDT: return "TASK_WDT";
    case ESP_RST_WDT: return "WDT";
    case ESP_RST_BROWNOUT: return "BROWNOUT";
    case ESP_RST_EXT: return "EXT";
    default: return "OTHER";
  }
}

bool saveCredentials(const char *newSsid, const char *newPassword) {
  if (!netrules::validCredentials(newSsid, newPassword)) return false;
  prefs.putString("ssid", newSsid);
  prefs.putString("pass", newPassword);
  return true;
}

void requestRestart() {
  restartAtMs = millis();
  restartPending = true;
}

void clearCredentials() {
  prefs.remove("ssid");
  prefs.remove("pass");
}

}  // namespace net
