// -----------------------------------------------------------------------------------
// HEMY: the web server of the page. It is the one of Espressif, inside the ESP32 package: no library to install
//
//   GET  /            the page, compressed, in one piece
//   GET  /sky.bin     stars and objects
//   GET  /ws          web socket, see serveSocket() in HttpServer.cpp
//   POST /api/module  settings of the module   (header X-Password)
//   POST /api/update  new program              (header X-Password)
#pragma once

#include "../Common.h"

class HttpServer {
  public:
    // starts the server in its own task, on port 80
    bool begin(int port = 80);

    // true while the program is being replaced
    volatile bool updating = false;
};

extern HttpServer httpServer;
