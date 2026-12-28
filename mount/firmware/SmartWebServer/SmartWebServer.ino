/*
 * Title       OnStep Smart Web Server
 * by          Howard Dutton
 *
 * Copyright (C) 2016 to 2024 Howard Dutton
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program.  If not, see <http://www.gnu.org/licenses/>.
 *
 * Revision History, see GitHub
 *
 * Author: Howard Dutton
 * http://www.stellarjourney.com
 * hjd1964@gmail.com
 *
 * Description
 *
 * Web and IP Servers for OnStep and OnStepX
 *
 * HEMY, December 2026: this program was changed for the HEMY mount and its ESP32-C3 module.
 * The web pages were replaced by one new page (src/web and web), see README.md for the list of the changes.
 */

#define Product "Smart Web Server"
#define FirmwareVersionMajor  "2"
#define FirmwareVersionMinor  "08"
#define FirmwareVersionPatch  "r"
#define HemyVersion           "HEMY 1.0"

// Use Config.h to configure the SWS to your requirements

#include "src/Common.h"

#if !defined(ESP32) || OPERATIONAL_MODE != WIFI
  #error "The HEMY web page needs an ESP32 with Wi-Fi. Board: ESP32C3 Dev Module, see mount/firmware/README.md"
#endif

#include "src/lib/tasks/OnTask.h"
#include "src/lib/nv/Nv.h"
#include "src/lib/wifi/WifiManager.h"
#include "src/lib/wifi/cmdServer/CmdServer.h"

#include "src/libApp/cmd/Cmd.h"
#include "src/web/Device.h"
#include "src/web/HttpServer.h"
#include "src/web/MountLink.h"

// ports for KStars, SkySafari, Stellarium... 9996 to 9998 stay open, 9999 closes after one second
#if COMMAND_SERVER == PERSISTENT || COMMAND_SERVER == BOTH
  CmdServer persistentCmdSvr1(9996, 10L*1000L, true);
  CmdServer persistentCmdSvr2(9997, 10L*1000L, true);
  CmdServer persistentCmdSvr3(9998, 10L*1000L, true);
#endif

#if COMMAND_SERVER == STANDARD || COMMAND_SERVER == BOTH
  CmdServer cmdSvr(9999, 1L*1000L);
#endif

void systemServices() {
  nv.poll();
}

void pollCmdSvr() {
  #if COMMAND_SERVER == PERSISTENT || COMMAND_SERVER == BOTH
    persistentCmdSvr1.handleClient(); Y;
    persistentCmdSvr2.handleClient(); Y;
    persistentCmdSvr3.handleClient(); Y;
  #endif

  #if COMMAND_SERVER == STANDARD || COMMAND_SERVER == BOTH
    cmdSvr.handleClient(); Y;
  #endif
}

void setup(void) {
  WiFi.disconnect();
  WiFi.softAPdisconnect(true);

  strcpy(firmwareVersion.str, HemyVersion ", SWS " FirmwareVersionMajor "." FirmwareVersionMinor FirmwareVersionPatch);

  // start debug serial port
  if (DEBUG == ON || DEBUG == VERBOSE || DEBUG == PROFILER) { SERIAL_DEBUG.begin(SERIAL_DEBUG_BAUD); delay(2000); }

  VF("MSG: SmartWebServer "); VL(firmwareVersion.str);
  VF("MSG: MCU = "); VF(MCU_STR); V(", "); VF("Pinmap = "); VLF(PINMAP_STR);

  // call hardware specific initialization
  VLF("MSG: Init HAL");
  HAL_INIT();
  nv.init();

  #if LED_STATUS != OFF
    pinMode(LED_STATUS_PIN, OUTPUT);
    digitalWrite(LED_STATUS_PIN, LED_STATUS_OFF_STATE);
  #endif

  // System services
  // add task for system services, runs at 10ms intervals so commiting 1KB of NV takes about 10 seconds
  VF("MSG: Setup, starting system services");
  VF(" task (rate 10ms priority 7)... ");
  if (tasks.add(10, 0, true, 7, systemServices, "SysSvcs")) { VL("success"); } else { VL("FAILED!"); }

  // get NV ready
  if (!nv.isKeyValid(INIT_NV_KEY)) {
    VF("MSG: NV, invalid key wipe "); V(nv.size); VLF(" bytes");
    if (nv.verify()) { VLF("MSG: NV, ready for reset to defaults"); }
  } else { VLF("MSG: NV, correct key found"); }

  // get the command timeout
  if (!nv.hasValidKey()) nv.write(NV_TIMEOUT_CMD, (int16_t)cmdTimeout);
  cmdTimeout = nv.readUI(NV_TIMEOUT_CMD);

  // the network first: the page opens even if the mount does not answer, and says so
  VLF("MSG: Init WiFi");
  device.init();
  wifiManager.init();
  WiFi.setSleep(false);                                        // the direction buttons need a quick network

  // init is done, write the NV key if necessary
  if (!nv.hasValidKey()) {
    nv.writeKey((uint32_t)INIT_NV_KEY);
    nv.wait();
    if (!nv.isKeyValid(INIT_NV_KEY)) { DLF("ERR: NV, failed to read back key!"); } else { VLF("MSG: NV, reset complete"); }
  }

  VLF("MSG: Starting port 80 web server");
  httpServer.begin();

  #if COMMAND_SERVER == PERSISTENT || COMMAND_SERVER == BOTH
    VLF("MSG: Starting ports 9996 to 9998 cmd servers");
    persistentCmdSvr1.begin();
    persistentCmdSvr2.begin();
    persistentCmdSvr3.begin();
  #endif

  #if COMMAND_SERVER == STANDARD || COMMAND_SERVER == BOTH
    VLF("MSG: Starting port 9999 cmd server");
    cmdSvr.begin();
  #endif

  VF("MSG: Setup, starting cmd channel polling");
  VF(" task (rate 5ms priority 2)... ");
  if (tasks.add(5, 0, true, 2, pollCmdSvr, "cmdPoll")) { VL("success"); } else { VL("FAILED!"); }

  VLF("MSG: SmartWebServer ready");
}

void loop(void) {
  tasks.yield();
  mountLink.poll();
  device.poll();
}
