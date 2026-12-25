// Pure decisions for the WiFi state machine, host-tested. The ESP side in
// net.cpp only applies the returned action.
#pragma once
#include <cstdint>

namespace netrules {

constexpr uint32_t kConnectTimeoutMs = 30000;
constexpr uint32_t kRetryEveryMs = 60000;

enum class Mode { Connecting, Station, Setup };
enum class Action { None, EnterStation, EnterSetup, RetryStation, BackToConnecting };

struct Inputs {
  bool hasCredentials;
  bool connected;       // station link up
  uint32_t nowMs;
  uint32_t modeSinceMs; // when the current mode was entered
  uint32_t lastRetryMs; // last station retry while in Setup
  int apClients;        // phones attached to OAPA-setup
};

Action decide(Mode mode, const Inputs &in);

// SSID 1..32 bytes; password empty (open network) or 8..63 bytes (WPA2).
bool validCredentials(const char *ssid, const char *password);

// HEMY: "hemy-base-a1b2c3" (17 bytes), and the key of the setup network.
bool baseNameFromMac(const uint8_t mac[6], char *out, unsigned long outLen);
// 10 letters and digits that cannot be mistaken for each other, from 10 random bytes.
bool setupKey(const uint8_t random[10], char *out, unsigned long outLen);

// Host and mDNS name from the MAC: "oapa-a1b2c3", the last three bytes in lower
// case hex. One fixed name would collide as soon as two boards share a network.
// Needs 12 bytes; false when out is smaller, leaving it untouched.
bool hostnameFromMac(const uint8_t mac[6], char *out, unsigned long outLen);

// HEMY: is this the "Host" that a browser sends when it shows the page of this base? A page of
// another site can give its own name the address of the base, but it cannot change this line.
bool ownHost(const char *host, const char *baseName);

}  // namespace netrules
