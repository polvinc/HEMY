// -----------------------------------------------------------------------------------
// HEMY: the Wi-Fi module itself, see Device.h
#include "Device.h"

#include <Update.h>
#include <esp_ota_ops.h>
#include <esp_app_format.h>

#include "MountLink.h"
#include "../lib/nv/Nv.h"
#include "../libApp/cmd/Cmd.h"
#include "../lib/wifi/WifiManager.h"

Version firmwareVersion;

// The settings as stored. wifiManager.settings can differ: when the network of the house does not answer, it switches to its own network
static WifiSettings stored;

// After an update by Wi-Fi, the new program must run for 30 seconds. If it stops before, the module goes back to the old one by itself.
// Without this, a bad program could only be replaced with the module in a programmer
extern "C" bool verifyRollbackLater() { return true; }

void Device::init() {
  wifiManager.readSettings();
  stored = wifiManager.settings;
}

void Device::poll() {
  if (saveWanted) {
    saveWanted = false;
    nv.writeBytes(NV_WIFI_SETTINGS_BASE, &stored, sizeof(WifiSettings));
    nv.write(NV_TIMEOUT_CMD, (int16_t)cmdTimeout);
    nv.wait();
  }
  if (restartAt && (long)(millis() - restartAt) >= 0) { nv.wait(); ESP.restart(); }
  if (!confirmed && millis() > 30000) { confirmed = true; esp_ota_mark_app_valid_cancel_rollback(); }

  if (millis() - facts < 2000) return;
  facts = millis();
  char s[40];
  bool station = WiFi.status() == WL_CONNECTED;
  snprintf(s, sizeof(s), "%d", station ? (int)WiFi.RSSI() : 0); mountLink.setValue("_rssi", s);
  snprintf(s, sizeof(s), "%u", (unsigned)(ESP.getFreeHeap()/1024)); mountLink.setValue("_heap", s);
  snprintf(s, sizeof(s), "%lu", millis()/60000); mountLink.setValue("_up", s);
  mountLink.setValue("_net", station ? "sta" : "ap");
  mountLink.setValue("_ip", (station ? WiFi.localIP() : WiFi.softAPIP()).toString().c_str());
  mountLink.setValue("_mac", station ? WiFi.macAddress().c_str() : WiFi.softAPmacAddress().c_str());
  mountLink.setValue("_sws", firmwareVersion.str);
  // tells the page to ask for a better password
  mountLink.setValue("_pw", !strcmp(stored.masterPassword, "password") || !strcmp(stored.ap.pwd, "password") ? "default" : "own");
}

bool Device::allowed(const char *password) {
  if (wrongAt && millis() - wrongAt < 1000) return false;
  size_t n = strlen(stored.masterPassword);
  bool good = strlen(password) == n;
  for (size_t i = 0; i < n && password[i]; i++) good &= password[i] == stored.masterPassword[i];
  wrongAt = good ? 0 : (millis() - 1) | 1;  // never 0, and never ahead of the clock: the difference above would be huge
  return good;
}

static void addText(char *out, size_t size, const char *name, const char *value) {
  size_t n = strlen(out);
  n += snprintf(out + n, size - n, "%s\"%s\":\"", n > 1 ? "," : "", name);
  for (; *value && n + 8 < size; value++) {
    uint8_t c = (uint8_t)*value;
    if (c == '"' || c == '\\') out[n++] = '\\';
    if (c < 32) n += snprintf(out + n, 7, "\\u%04x", c); else out[n++] = (char)c;       // the other letters are UTF-8 already
  }
  snprintf(out + n, size - n, "\"");
}
static void addAddress(char *out, size_t size, const char *name, const uint8_t *ip) {
  char s[16]; snprintf(s, sizeof(s), "%d.%d.%d.%d", ip[0], ip[1], ip[2], ip[3]); addText(out, size, name, s);
}

void Device::describe(char *json, size_t size) {
  const StationSettings &sta = stored.station[0];
  char s[8];
  strcpy(json, "{");
  addText(json, size, "mode", stored.stationEnabled ? "sta" : "ap");
  addText(json, size, "ap_ssid", stored.ap.ssid);
  snprintf(s, sizeof(s), "%d", stored.ap.channel); addText(json, size, "ap_channel", s);
  addAddress(json, size, "ap_ip", stored.ap.ip);
  addAddress(json, size, "ap_sn", stored.ap.sn);
  addText(json, size, "sta_ssid", sta.ssid);
  addText(json, size, "sta_dhcp", sta.dhcpEnabled ? "1" : "0");
  addAddress(json, size, "sta_ip", sta.ip);
  addAddress(json, size, "sta_gw", sta.gw);
  addAddress(json, size, "sta_sn", sta.sn);
  snprintf(s, sizeof(s), "%d", cmdTimeout); addText(json, size, "timeout", s);
  size_t n = strlen(json); snprintf(json + n, size - n, "}");
}

static const char *setText(char *to, size_t size, const char *value, size_t shortest) {
  size_t n = strlen(value);
  if (n < shortest) return "too_short";
  if (n >= size) return "too_long";
  memset(to, 0, size); memcpy(to, value, n);
  return nullptr;
}
static const char *setAddress(uint8_t *to, const char *value) {
  IPAddress ip;
  if (!ip.fromString(value)) return "bad_address";
  for (int i = 0; i < 4; i++) to[i] = ip[i];
  return nullptr;
}

const char *Device::change(const char *name, const char *value) {
  StationSettings &sta = stored.station[0];
  #define IS(x) (!strcmp(name, x))
  if (IS("mode")) {
    if (strcmp(value, "ap") && strcmp(value, "sta")) return "bad_value";
    stored.stationEnabled = value[0] == 's'; stored.accessPointEnabled = !stored.stationEnabled;
    stored.stationApFallback = true;                           // never without a network: the module cannot be reached otherwise
    return nullptr;
  }
  if (IS("ap_ssid")) return setText(stored.ap.ssid, sizeof(stored.ap.ssid), value, 1);
  if (IS("ap_password")) return setText(stored.ap.pwd, sizeof(stored.ap.pwd), value, 8);
  if (IS("ap_channel")) { int c = atoi(value); if (c < 1 || c > 13) return "bad_value"; stored.ap.channel = c; return nullptr; }
  if (IS("ap_ip")) { const char *e = setAddress(stored.ap.ip, value); if (!e) memcpy(stored.ap.gw, stored.ap.ip, 4); return e; }
  if (IS("ap_sn")) return setAddress(stored.ap.sn, value);
  if (IS("sta_ssid")) return setText(sta.ssid, sizeof(sta.ssid), value, 1);
  if (IS("sta_password")) return value[0] ? setText(sta.pwd, sizeof(sta.pwd), value, 8) : setText(sta.pwd, sizeof(sta.pwd), value, 0);
  if (IS("sta_dhcp")) { sta.dhcpEnabled = value[0] == '1'; return nullptr; }
  if (IS("sta_ip")) return setAddress(sta.ip, value);
  if (IS("sta_gw")) return setAddress(sta.gw, value);
  if (IS("sta_sn")) return setAddress(sta.sn, value);
  if (IS("password")) return setText(stored.masterPassword, sizeof(stored.masterPassword), value, 8);
  if (IS("timeout")) { int t = atoi(value); if (t < 50 || t > 2000) return "bad_value"; cmdTimeout = t; return nullptr; }
  return "unknown_setting";
}

void Device::save() { saveWanted = true; }
void Device::restart() { restartAt = (millis() + 700) | 1; }

bool Device::isOwnAddress(const char *host) {
  char name[48]; size_t n = 0;
  while (host[n] && host[n] != ':' && n < sizeof(name) - 1) { name[n] = tolower((uint8_t)host[n]); n++; }
  name[n] = 0;
  IPAddress ip;
  if (ip.fromString(name)) return true;
  char *dot = strchr(name, '.'); if (dot) *dot = 0;
  // "hemy-sws" for the router, "hemysws.local" for mDNS: the hyphens do not count
  const char *a = name, *b = WiFi.getHostname();
  while (b && (*a || *b)) {
    if (*a == '-') { a++; continue; }
    if (*b == '-') { b++; continue; }
    if (*a++ != tolower((uint8_t)*b++)) return false;
  }
  return b && a != name;
}

// ---- update -------------------------------------------------------------------------

static bool started = false;

const char *Device::updateBegin(size_t size) {
  if (mountLink.isMoving()) return "moving";
  if (started) Update.abort();
  started = Update.begin(size, U_FLASH);
  return started ? nullptr : "no_room";
}

const char *Device::updateWrite(const uint8_t *data, size_t length) {
  if (!started) return "not_started";
  if (Update.progress() == 0) {
    // the start of the file says for which processor it is
    const esp_image_header_t *h = (const esp_image_header_t *)data;
    if (length < sizeof(esp_image_header_t) || h->magic != ESP_IMAGE_HEADER_MAGIC) return "not_a_program";
    if (h->chip_id != CONFIG_IDF_FIRMWARE_CHIP_ID) return "other_chip";
  }
  return Update.write((uint8_t *)data, length) == length ? nullptr : "write_failed";
}

const char *Device::updateEnd(bool complete) {
  if (!started) return "not_started";
  started = false;
  if (!complete) { Update.abort(); return "incomplete"; }
  return Update.end(true) ? nullptr : "damaged";
}

Device device;
