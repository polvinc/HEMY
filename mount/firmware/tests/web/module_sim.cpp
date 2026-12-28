// The Wi-Fi module of HEMY as a program for a Mac: the real src/web and src/libApp/cmd, with an imitation of the ESP32 around them.
//   module PORT_OF_THE_PAGE PORT_OF_THE_MOUNT MEMORY_FILE        (port of the mount: the one given to --wifi of the simulated mount)
#include <arpa/inet.h>
#include <fcntl.h>
#include <netinet/tcp.h>
#include <poll.h>
#include <signal.h>
#include <sys/socket.h>
#include <unistd.h>
#include <CommonCrypto/CommonDigest.h>
#include <deque>
#include <map>
#include <vector>
#include "src/Common.h"
#include "src/lib/nv/Nv.h"
#include "src/lib/wifi/WifiManager.h"
#include "src/web/Device.h"
#include "src/web/HttpServer.h"
#include "src/web/MountLink.h"
#include "esp_http_server.h"
#include "Update.h"

static char **arguments; static int mountPort;
FakeWiFi WiFi; FakeEsp ESP; FakeSerial Serial1; FakeUpdate Update; FakeNv nv; WifiManager wifiManager;
unsigned long millis() { static auto t0 = std::chrono::steady_clock::now(); return std::chrono::duration_cast<std::chrono::milliseconds>(std::chrono::steady_clock::now() - t0).count(); }
void FakeEsp::restart() { printf("module: restart\n"); fflush(stdout); execv(arguments[0], arguments); }

// ---- memory
static std::string memory;
void FakeNv::writeBytes(uint16_t, const void *p, int n) { FILE *f = fopen(memory.c_str(), "wb"); if (f) { fwrite(p, n, 1, f); fclose(f); } }
void WifiManager::readSettings() {
  if (settingsReady) return;
  FILE *f = fopen(memory.c_str(), "rb"); if (f) { WifiSettings s; if (fread(&s, sizeof(s), 1, f) == 1) settings = s; fclose(f); }
  settingsReady = true;
}

// ---- serial port
static int line = -1;
static int serialLine() {
  if (line >= 0) return line;
  static unsigned long triedAt = 0; if (triedAt && millis() - triedAt < 200) return -1; triedAt = millis() | 1;
  int s = socket(AF_INET, SOCK_STREAM, 0); sockaddr_in a = {}; a.sin_family = AF_INET; a.sin_port = htons(mountPort); a.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
  if (connect(s, (sockaddr *)&a, sizeof(a))) { close(s); return -1; }
  fcntl(s, F_SETFL, O_NONBLOCK); fcntl(s, F_SETFD, FD_CLOEXEC); int one = 1; setsockopt(s, IPPROTO_TCP, TCP_NODELAY, &one, sizeof(one));
  return line = s;
}
static std::deque<char> incoming;
int FakeSerial::available() {
  int s = serialLine(); if (s < 0) return 0;
  char b[256]; ssize_t n = recv(s, b, sizeof(b), 0);
  if (n > 0) incoming.insert(incoming.end(), b, b + n); else if (n == 0) { close(line); line = -1; }
  return incoming.size();
}
int FakeSerial::read() { if (incoming.empty()) return -1; char c = incoming.front(); incoming.pop_front(); return (uint8_t)c; }
size_t FakeSerial::readBytes(char *to, size_t n) { size_t i = 0; while (i < n && available()) to[i++] = read(); return i; }
void FakeSerial::print(const char *s) { int l = serialLine(); if (l >= 0) send(l, s, strlen(s), 0); }

// ---- web server
struct Session { int fd; bool ws; unsigned long used; std::string in; };
struct Answer { Session *s; std::string method, uri, headers, status, type; std::vector<std::pair<std::string, std::string>> extra; size_t left; };
static httpd_config_t config; static std::vector<httpd_uri_t> uris; static httpd_err_handler_func_t otherwise; static std::vector<Session *> sessions;
static std::mutex workLock; static std::deque<std::pair<httpd_work_fn_t, void *>> work; static int wake[2], listener;

static bool fill(Session *s, size_t want) {                    // wait until this many characters are there
  while (s->in.size() < want) {
    pollfd p = {s->fd, POLLIN, 0}; if (poll(&p, 1, config.recv_wait_timeout*1000) <= 0) return false;
    char b[4096]; ssize_t n = recv(s->fd, b, sizeof(b), 0); if (n <= 0) return false; s->in.append(b, n);
  }
  return true;
}
static bool sendAll(int fd, const char *p, size_t n) {
  while (n) { ssize_t k = send(fd, p, n, 0); if (k <= 0) { if (k < 0 && errno == EAGAIN) { pollfd w = {fd, POLLOUT, 0}; if (poll(&w, 1, config.send_wait_timeout*1000) > 0) continue; } return false; } p += k; n -= k; }
  return true;
}
static void drop(Session *s) { for (size_t i = 0; i < sessions.size(); i++) if (sessions[i] == s) { sessions.erase(sessions.begin() + i); config.close_fn(nullptr, s->fd); delete s; return; } }
static bool serve(Session *s) {
  Answer a = {s}; httpd_req_t r = {}; r.aux = &a;
  if (s->ws) {
    if (!fill(s, 2)) return false;
    int type = s->in[0] & 15; if (type >= 8) {                 // close, ping: the real server answers by itself
      if (!fill(s, 6 + (s->in[1] & 127))) return false; s->in.erase(0, 6 + (s->in[1] & 127)); return type != 8;
    }
    for (httpd_uri_t &u : uris) if (u.is_websocket) return u.handler(&r) == ESP_OK;
    return false;
  }
  size_t end; while ((end = s->in.find("\r\n\r\n")) == std::string::npos) { if (s->in.size() > 8000 || !fill(s, s->in.size() + 1)) return false; }
  a.headers = s->in.substr(0, end + 2); s->in.erase(0, end + 4);
  if (a.headers.size() > 1024 + 512) { printf("module: headers of %zu characters, too long for the ESP32\n", a.headers.size()); fflush(stdout); }
  char method[8], uri[600]; if (sscanf(a.headers.c_str(), "%7s %599s", method, uri) != 2) return false;
  a.uri = uri; r.uri = a.uri.c_str(); r.method = !strcmp(method, "GET") ? HTTP_GET : !strcmp(method, "POST") ? HTTP_POST : HTTP_DELETE;
  char v[128]; if (httpd_req_get_hdr_value_str(&r, "Content-Length", v, 128) == ESP_OK) r.content_len = a.left = strtoul(v, nullptr, 10);
  std::string path = a.uri.substr(0, a.uri.find('?'));
  esp_err_t result = -2;
  for (httpd_uri_t &u : uris) if (path == u.uri && r.method == u.method) {
    r.user_ctx = u.user_ctx;
    if (u.is_websocket) {
      if (httpd_req_get_hdr_value_str(&r, "Sec-WebSocket-Key", v, 128) != ESP_OK) return false;
      std::string k = std::string(v) + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11", o; unsigned char d[21] = {}; CC_SHA1(k.data(), k.size(), d);
      const char *c = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
      for (int i = 0; i < 21; i += 3) { uint32_t x = d[i] << 16 | d[i + 1] << 8 | d[i + 2]; for (int j = 18; j >= 0; j -= 6) o += c[x >> j & 63]; } o[27] = '=';
      std::string h = "HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: " + o + "\r\n\r\n";
      if (!sendAll(s->fd, h.data(), h.size())) return false; s->ws = true;
    }
    result = u.handler(&r); break;
  }
  if (result == -2) result = otherwise(&r, HTTPD_404_NOT_FOUND);
  if (result == ESP_OK && !s->ws) { char b[512]; while (a.left) if (httpd_req_recv(&r, b, sizeof(b)) <= 0) return false; }
  return result == ESP_OK;
}
static void task() {
  for (;;) {
    std::vector<pollfd> p = {{wake[0], POLLIN, 0}, {listener, POLLIN, 0}};
    bool ready = false; for (Session *s : sessions) { p.push_back({s->fd, POLLIN, 0}); ready |= !s->in.empty(); }
    poll(p.data(), p.size(), ready ? 0 : 1000);
    std::vector<Session *> now = sessions;
    if (p[0].revents) { char b[64]; ::read(wake[0], b, 64); for (;;) { std::pair<httpd_work_fn_t, void *> w; { std::lock_guard<std::mutex> g(workLock); if (work.empty()) break; w = work.front(); work.pop_front(); } w.first(w.second); } }
    for (size_t i = 0; i < now.size(); i++) if (p[i + 2].revents || !now[i]->in.empty()) {
      bool there = false; for (Session *s : sessions) there |= s == now[i]; if (!there) continue;
      now[i]->used = millis(); char b; if (now[i]->in.empty() && recv(now[i]->fd, &b, 1, MSG_PEEK) <= 0) { drop(now[i]); continue; }
      if (!serve(now[i])) drop(now[i]);
    }
    if (p[1].revents) {
      int fd = accept(listener, nullptr, nullptr); if (fd < 0) continue; int one = 1; setsockopt(fd, IPPROTO_TCP, TCP_NODELAY, &one, sizeof(one)); fcntl(fd, F_SETFD, FD_CLOEXEC);
      if ((int)sessions.size() >= config.max_open_sockets) { Session *o = sessions[0]; for (Session *s : sessions) if (s->used < o->used) o = s; drop(o); }
      sessions.push_back(new Session{fd, false, millis(), ""});
    }
  }
}
esp_err_t httpd_start(httpd_handle_t *h, const httpd_config_t *c) {
  config = *c; pipe(wake); fcntl(wake[0], F_SETFD, FD_CLOEXEC); fcntl(wake[1], F_SETFD, FD_CLOEXEC); fcntl(wake[0], F_SETFL, O_NONBLOCK);
  listener = socket(AF_INET, SOCK_STREAM, 0); fcntl(listener, F_SETFD, FD_CLOEXEC); int one = 1; setsockopt(listener, SOL_SOCKET, SO_REUSEADDR, &one, sizeof(one));
  sockaddr_in a = {}; a.sin_family = AF_INET; a.sin_port = htons(c->server_port); a.sin_addr.s_addr = htonl(INADDR_LOOPBACK);
  if (bind(listener, (sockaddr *)&a, sizeof(a)) || listen(listener, 8)) return ESP_FAIL;
  *h = &config; return ESP_OK;
}
esp_err_t httpd_register_uri_handler(httpd_handle_t, const httpd_uri_t *u) { uris.push_back(*u); return ESP_OK; }
esp_err_t httpd_register_err_handler(httpd_handle_t, httpd_err_code_t, httpd_err_handler_func_t f) { otherwise = f; std::thread(task).detach(); return ESP_OK; }
esp_err_t httpd_queue_work(httpd_handle_t, httpd_work_fn_t f, void *p) { { std::lock_guard<std::mutex> g(workLock); work.push_back({f, p}); } write(wake[1], "w", 1); return ESP_OK; }
static void closeSession(void *p) { for (Session *s : sessions) if (s->fd == (int)(intptr_t)p) { drop(s); return; } }
esp_err_t httpd_sess_trigger_close(httpd_handle_t h, int fd) { return httpd_queue_work(h, closeSession, (void *)(intptr_t)fd); }
int httpd_req_to_sockfd(httpd_req_t *r) { return ((Answer *)r->aux)->s->fd; }
esp_err_t httpd_req_get_hdr_value_str(httpd_req_t *r, const char *name, char *to, size_t size) {
  const std::string &h = ((Answer *)r->aux)->headers;
  for (size_t p = h.find("\r\n"); p != std::string::npos && p + 2 < h.size(); p = h.find("\r\n", p + 2)) {
    size_t c = h.find(':', p); if (c == std::string::npos) break;
    if (c - p - 2 != strlen(name) || strncasecmp(h.c_str() + p + 2, name, strlen(name))) continue;
    size_t v = h.find_first_not_of(' ', c + 1), e = h.find("\r\n", c); std::string x = h.substr(v, e - v);
    if (x.size() >= size) return ESP_FAIL; strcpy(to, x.c_str()); return ESP_OK;
  }
  return ESP_FAIL;
}
int httpd_req_recv(httpd_req_t *r, char *to, size_t n) {
  Answer *a = (Answer *)r->aux; if (n > a->left) n = a->left; if (!n) return 0;
  if (a->s->in.empty() && !fill(a->s, 1)) return HTTPD_SOCK_ERR_TIMEOUT;
  if (n > a->s->in.size()) n = a->s->in.size(); memcpy(to, a->s->in.data(), n); a->s->in.erase(0, n); a->left -= n; return n;
}
esp_err_t httpd_resp_set_hdr(httpd_req_t *r, const char *n, const char *v) { ((Answer *)r->aux)->extra.push_back({n, v}); return ESP_OK; }
esp_err_t httpd_resp_set_status(httpd_req_t *r, const char *s) { ((Answer *)r->aux)->status = s; return ESP_OK; }
esp_err_t httpd_resp_set_type(httpd_req_t *r, const char *s) { ((Answer *)r->aux)->type = s; return ESP_OK; }
esp_err_t httpd_resp_send(httpd_req_t *r, const char *p, long n) {
  Answer *a = (Answer *)r->aux; if (n < 0) n = strlen(p);
  std::string h = "HTTP/1.1 " + (a->status.empty() ? "200 OK" : a->status) + "\r\nContent-Type: " + (a->type.empty() ? "text/html" : a->type) + "\r\nContent-Length: " + std::to_string(n) + "\r\n";
  for (auto &e : a->extra) h += e.first + ": " + e.second + "\r\n"; h += "\r\n";
  return sendAll(a->s->fd, h.data(), h.size()) && (!n || sendAll(a->s->fd, p, n)) ? ESP_OK : ESP_FAIL;
}
esp_err_t httpd_resp_send_err(httpd_req_t *r, httpd_err_code_t, const char *t) { httpd_resp_set_status(r, "404 Not Found"); httpd_resp_sendstr(r, t); return ESP_FAIL; }
esp_err_t httpd_ws_recv_frame(httpd_req_t *r, httpd_ws_frame_t *f, size_t most) {
  Session *s = ((Answer *)r->aux)->s; if (!fill(s, 2)) return ESP_FAIL;
  size_t n = s->in[1] & 127, head = 6; if (n == 126) { if (!fill(s, 4)) return ESP_FAIL; n = (uint8_t)s->in[2] << 8 | (uint8_t)s->in[3]; head = 8; }
  f->type = (httpd_ws_type_t)(s->in[0] & 15); f->final = s->in[0] & 128; f->len = n; if (!most) return ESP_OK;
  if (n > most || !fill(s, head + n)) return ESP_FAIL;
  for (size_t i = 0; i < n; i++) f->payload[i] = s->in[head + i] ^ s->in[head - 4 + i % 4];
  s->in.erase(0, head + n); return ESP_OK;
}
esp_err_t httpd_ws_send_frame_async(httpd_handle_t, int fd, httpd_ws_frame_t *f) {
  std::string h(1, (char)(0x80 | f->type)); if (f->len < 126) h += (char)f->len; else { h += (char)126; h += (char)(f->len >> 8); h += (char)(f->len & 255); }
  h.append((char *)f->payload, f->len); return sendAll(fd, h.data(), h.size()) ? ESP_OK : ESP_FAIL;
}
httpd_ws_client_info_t httpd_ws_get_fd_info(httpd_handle_t, int fd) { for (Session *s : sessions) if (s->fd == fd) return s->ws ? HTTPD_WS_CLIENT_WEBSOCKET : HTTPD_WS_CLIENT_HTTP; return HTTPD_WS_CLIENT_INVALID; }

int main(int n, char **v) {
  if (n != 4) { fprintf(stderr, "module PORT_OF_THE_PAGE PORT_OF_THE_MOUNT MEMORY_FILE\n"); return 2; }
  arguments = v; mountPort = atoi(v[2]); memory = v[3]; signal(SIGPIPE, SIG_IGN);
  strcpy(firmwareVersion.str, "HEMY 1.0, simulated");
  device.init();
  if (!httpServer.begin(atoi(v[1]))) { fprintf(stderr, "module: the port %s is in use\n", v[1]); return 1; }
  printf("module: page on http://127.0.0.1:%s\n", v[1]); fflush(stdout);
  for (;;) { mountLink.poll(); device.poll(); }
}
