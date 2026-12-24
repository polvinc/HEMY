#include "net_rules.h"

#include <cstring>

namespace netrules {

Action decide(Mode mode, const Inputs &in) {
  if (!in.hasCredentials) return mode == Mode::Setup ? Action::None : Action::EnterSetup;
  switch (mode) {
    case Mode::Connecting:
      if (in.connected) return Action::EnterStation;
      return (uint32_t)(in.nowMs - in.modeSinceMs) >= kConnectTimeoutMs ? Action::EnterSetup : Action::None;
    case Mode::Station:
      return in.connected ? Action::None : Action::BackToConnecting;
    case Mode::Setup:
      if (in.connected) return Action::EnterStation;
      // A retry hops the radio channel and drops a phone using the setup page.
      if (in.apClients == 0 && (uint32_t)(in.nowMs - in.lastRetryMs) >= kRetryEveryMs) return Action::RetryStation;
      return Action::None;
  }
  return Action::None;
}

bool validCredentials(const char *ssid, const char *password) {
  if (ssid == nullptr || password == nullptr) return false;
  size_t s = std::strlen(ssid), p = std::strlen(password);
  return s >= 1 && s <= 32 && (p == 0 || (p >= 8 && p <= 63));
}

bool baseNameFromMac(const uint8_t mac[6], char *out, unsigned long outLen) {
  if (mac == nullptr || out == nullptr || outLen < 17) return false;
  char tail[12];
  if (!hostnameFromMac(mac, tail, sizeof tail)) return false;
  std::strcpy(out, "hemy-base-");
  std::strcat(out, tail + 5);
  return true;
}

bool setupKey(const uint8_t random[10], char *out, unsigned long outLen) {
  static const char kLetters[] = "abcdefghjkmnpqrstuvwxyz23456789";
  if (random == nullptr || out == nullptr || outLen < 11) return false;
  for (int i = 0; i < 10; ++i) out[i] = kLetters[random[i] % (sizeof kLetters - 1)];
  out[10] = 0;
  return true;
}

bool hostnameFromMac(const uint8_t mac[6], char *out, unsigned long outLen) {
  if (mac == nullptr || out == nullptr || outLen < 12) return false;
  static const char hex[] = "0123456789abcdef";
  const char *prefix = "oapa-";
  size_t at = 0;
  while (prefix[at] != '\0') {
    out[at] = prefix[at];
    at++;
  }
  for (int i = 3; i < 6; i++) {
    out[at++] = hex[(mac[i] >> 4) & 0x0f];
    out[at++] = hex[mac[i] & 0x0f];
  }
  out[at] = '\0';
  return true;
}

}  // namespace netrules
