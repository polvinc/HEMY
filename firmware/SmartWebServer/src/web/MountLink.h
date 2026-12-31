// -----------------------------------------------------------------------------------
// HEMY: the link between the web page and the mount
//
// The page talks to this class through a web socket (see HttpServer.cpp), this class talks to OnStepX through the serial port.
//   - It keeps a copy of the state of the mount and sends the page only what has changed.
//   - It runs the commands of the page. The commands of one request run together: a program on ports 9996 to 9999 cannot
//     put another target between "set the target" and "go".
//   - It holds the direction buttons. The page must repeat a direction several times per second. When it stops doing so
//     (Wi-Fi lost, phone asleep, page closed), the mount stops.
//   - STOP goes before everything else, and empties the waiting list. It also stops the Polar Base behind the mount, if there is one.
//   - The page drives the Polar Base with the commands :XB of the mount (BaseLink.h of OnStepX). Only the orders of its tab "Base" pass.
#pragma once

#include "../Common.h"

#define WEB_CLIENTS_MAX        4     // pages open at the same time
#define MOVE_TIMEOUT_MS        900   // a direction that is not repeated for this time is released
#define REQUEST_MAX            900   // longest request of a page, in characters
#define REQUESTS_WAITING_MAX   12

// errors of the link, sent to the page in place of an error number of OnStepX (which are all positive)
#define LINK_OK                0
#define LINK_LOST              -1    // no answer, the command may or may not have run
#define LINK_STOPPED           -3    // STOP was pressed
#define LINK_REFUSED           -4    // this command would break the link
#define LINK_BUSY              -5    // too many requests

// how the web server sends a text to a page, false if it cannot take it now
typedef bool (*WebSend)(int client, const char *text, size_t length);

class MountLink {
  public:
    void init(WebSend send);

    // to call often, from loop() only
    void poll();

    // these are called by the web server, from its own task
    bool join(int client);
    void leave(int client);
    void stop();
    void move(int client, char northSouth, char eastWest);
    void request(int client, const char *text, size_t length);

    // facts about the module itself, they travel with the state of the mount. The name starts with "_"
    void setValue(const char *name, const char *value);

    bool isConnected() { return connected; }
    bool isMoving() { return moving; }

  private:
    struct Client { int id; bool used; uint32_t seen; };
    struct Request { int client; Request *next; char text[1]; };

    bool connect();
    bool hello(long baud);
    int exchange(const char *command, char *reply, unsigned long timeout);
    int exchangeOnce(const char *command, char *reply, unsigned long timeout);
    void findBase();

    bool serveStop();
    bool serveMove();
    bool serveRequest();
    bool serveState();
    void sendChanges();
    void sendText(int client, const char *text, size_t length);
    void answer(int client, const char *id, int error);
    void changed(int item, const char *value);
    void lost();

    WebSend send = nullptr;
    Client clients[WEB_CLIENTS_MAX] = {};
    int clientCount = 0;

    volatile bool stopWanted = false;
    Request *first = nullptr, *last = nullptr;
    int waiting = 0;

    // direction buttons: what the page wants, and what the mount was told, for DEC [0] and RA [1]
    int moveClient = -1;
    char wanted[2] = {0, 0}, told[2] = {0, 0};
    unsigned long movedAt = 0;
    bool released = true;

    bool connected = false, moving = false;
    bool baseAsked = false, base = false;                      // does this mount have the socket of a Polar Base (HEMY v2.1)?
    int failures = 0;
    unsigned long connectAt = 0, sentAt = 0;
    uint32_t version = 1;
    char sequence = 'A';
};

extern MountLink mountLink;
