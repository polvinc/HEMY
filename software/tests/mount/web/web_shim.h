// Just enough of the ESP libraries to compile the command server of the Smart Web Server (CmdServer.cpp) on a Mac.
#pragma once
#include <deque>
#include <memory>
#include <string>
#include <string.h>
#include <vector>
#define OFF -1
#define WIFI 1
#define ETHERNET_FIRST 2
#define ETHERNET_LAST 3
#define COMMAND_SERVER 1
#ifndef OPERATIONAL_MODE
#define OPERATIONAL_MODE WIFI
#endif
typedef unsigned char byte;
struct Link { std::deque<char> in; std::string out; bool open = true; };
class FakeClient {
  public:
    std::shared_ptr<Link> l;
    operator bool() { return (bool)l; }
    bool connected() { return l && l->open; }
    int available() { return l ? (int)l->in.size() : 0; }
    int read() { char c = l->in.front(); l->in.pop_front(); return (byte)c; }
    void print(const char *s) { l->out += s; }
    void stop() { l.reset(); }
};
class FakeServer {
  public:
    explicit FakeServer(int) { last = this; }
    void begin() {} void setNoDelay(bool) {}
    bool hasClient() { return !waiting.empty(); }
    FakeClient available() { FakeClient c; if (hasClient()) { c.l = waiting.front(); waiting.pop_front(); } return c; }
    std::deque<std::shared_ptr<Link>> waiting; static FakeServer *last;
};
typedef FakeClient WiFiClient; typedef FakeServer WiFiServer; typedef FakeClient EthernetClient; typedef FakeServer EthernetServer;
inline unsigned long millis() { return 1000; }
inline void delay(int) {}
struct FakeTasks { void yield() {} }; extern FakeTasks tasks;
struct FakeOnStep { std::vector<std::string> got; void processCommand(const char *c, char *r, long) { got.push_back(c); strcpy(r, "ok#"); } }; extern FakeOnStep onStep;
extern long cmdTimeout;
