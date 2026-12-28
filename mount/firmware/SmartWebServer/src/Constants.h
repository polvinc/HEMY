// -----------------------------------------------------------------------------------
// Constants
#pragma once

// misc.
#define PROD_ABV                     "SWS"

#define AUTO_ON                      -202
#define AUTO_OFF                     -203

// The settings below are for initialization only, afterward they are stored and recalled from EEPROM and must
// be changed in the web interface OR with a reset (for initialization again) as described in the Config.h comments
#define TIMEOUT_CMD                  200

// task manager
#define TASKS_MAX                    32      // up to 32 tasks
#define TASKS_SKIP_MISSED

// EEPROM contents
#define INIT_NV_KEY                  698623877UL

#define NV_TIMEOUT_CMD               5       // 2 bytes
                                             // 7, 8: were the timeout of the old web pages
#define NV_ETHERNET_SETTINGS_BASE    100     // up to 150 bytes (108)
#define NV_WIFI_SETTINGS_BASE        250     // up to 500 bytes (258)
