// WiFi on core 0: saved station network with an OAPA-setup access point
// fallback, captive DNS in setup mode, and mDNS in station mode under a name
// taken from the MAC, unique per board.
// HEMY: the name is "hemy-base-a1b2c3.local", the setup network has the same name and a key of
// its own, and the whole Wi-Fi can be switched off.
#pragma once
#include <Arduino.h>
#include <cstdint>

namespace net {

void begin();  // setup(): loads NVS, counts the boot, starts the net task
bool stationConnected();
const char *hostname();  // "hemy-base-a1b2c3", also the mDNS name with .local
bool enabled();                 // HEMY: false = no Wi-Fi at all, read once at the start
void saveEnabled(bool on);      // HEMY: for the next start
String describe(bool withKey = true);              // HEMY: one line for the USB port, with the key of the setup network
bool inSetupMode();
int rssi();
uint32_t bootCount();
const char *resetReasonName();
bool saveCredentials(const char *ssid, const char *password);  // validates, writes NVS
void requestRestart();  // performed by the net task ~1.5 s later
void clearCredentials();  // next boot starts the setup network

}  // namespace net
