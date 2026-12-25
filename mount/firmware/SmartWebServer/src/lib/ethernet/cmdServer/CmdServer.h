// ethernet IP command server
#pragma once

#include "../../../Common.h"
#include "../EthernetManager.h"

#if OPERATIONAL_MODE >= ETHERNET_FIRST && OPERATIONAL_MODE <= ETHERNET_LAST && COMMAND_SERVER != OFF

  class CmdServer {
    public:
      CmdServer(uint32_t port, long clientTimeoutMs, bool persist = false);
      void begin();
      void handleClient();

    private:
      EthernetServer *cmdSvr;
      EthernetClient cmdSvrClient;

      unsigned long clientTimeoutMs;
      unsigned long clientEndTimeMs = 0;
      bool persist;

      // HEMY: one buffer per port, a shared one mixed the commands of two programs connected at the same time
      char cmdBuffer[40] = "";
      int cmdBufferPos = 0;
  };

#endif
