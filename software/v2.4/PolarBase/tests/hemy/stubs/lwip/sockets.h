#pragma once
#include "../WiFi.h"
#ifndef MSG_DONTWAIT
#define MSG_DONTWAIT 0x80
#endif
inline int send(int, const char *d, size_t n, int) { if (g_tcp.full) return -1; g_tcp.fromBoard.append(d, n); return (int)n; }
