// -----------------------------------------------------------------------------------
// Configuration defaults
#pragma once

// host name for this microcontroller, by default used for the following if enabled/supported:
// PRODUCT_DESCRIPTION    the user friendly name for this device, appears on websites etc.
// HOST_NAME              the name ESP WiFi provides to any DHCP server (Ethernet doesn't support this)
// MDNS_NAME              the name mDNS (Multicast DNS) clients see for IP address resolution
// AP_SSID                the SSID WiFi clients see when the ESP WiFi Soft Access Point is enabled
#ifndef HOST_NAME
#define HOST_NAME                      "OnStep-SWS"
#endif

// use the HAL specified default NV driver
#ifndef NV_DRIVER
#define NV_DRIVER                      NV_DEFAULT
#endif

#ifndef LED_STATUS_ON_STATE
#define LED_STATUS_ON_STATE            LOW       // use HIGH so indicator stays on when connected as needed
#endif

// enable and customize WiFi/Ethernet functionality
// for other default IP settings see the file:
// src/lib/wifi/WifiManager.defaults.h

#ifndef MDNS_SERVER
#define MDNS_SERVER                    ON
#endif

#ifndef MDNS_NAME
#define MDNS_NAME                      HOST_NAME
#endif

#ifndef COMMAND_SERVER
#define COMMAND_SERVER                 BOTH      // BOTH, for STANDARD (port 9999) and PERSISTENT (ports 9996 to 9998)
#endif                                           // or disable with OFF

#ifndef STA_AP_FALLBACK
#define STA_AP_FALLBACK                true      // activate SoftAP if station fails to connect
#endif

#ifndef STA_AUTO_RECONNECT
#define STA_AUTO_RECONNECT             true      // automatically reconnect if connection is dropped
#endif
