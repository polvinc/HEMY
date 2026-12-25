// wifi IP command server
#pragma once

#include "../../../Common.h"
#include "../WifiManager.h"

#if OPERATIONAL_MODE == WIFI && COMMAND_SERVER != OFF

  class CmdServer {
    public:
      CmdServer(uint32_t port, long clientTimeoutMs, bool persist = false);
      void begin();
      void handleClient();

    private:
      WiFiServer *cmdSvr;
      WiFiClient cmdSvrClient;

      unsigned long clientTimeoutMs;
      unsigned long clientEndTimeMs = 0;
      bool persist;

      // HEMY: one buffer per port, a shared one mixed the commands of two programs connected at the same time
      char cmdBuffer[40] = "";
      int cmdBufferPos = 0;
      long port;
  };

#endif
