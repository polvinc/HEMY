// -----------------------------------------------------------------------------------
// HEMY: the web server of the page, see HttpServer.h
#include "HttpServer.h"

#include <esp_http_server.h>
#include <unistd.h>

#include "Device.h"
#include "MountLink.h"
#include "assets/Page.h"
#include "assets/Sky.h"

static httpd_handle_t server = nullptr;

// ---- files ---------------------------------------------------------------------------

struct Asset { const char *type, *tag; const uint8_t *data; size_t size; bool gzip, forever; };
static const Asset assetPage = {"text/html; charset=utf-8", PAGE_TAG, PAGE_DATA, sizeof(PAGE_DATA), true, false};
static const Asset assetSky = {"application/octet-stream", SKY_TAG, SKY_DATA, sizeof(SKY_DATA), true, true};
static const Asset assetIcon = {"image/png", ICON_TAG, ICON_DATA, sizeof(ICON_DATA), false, false};
static const Asset assetManifest = {"application/manifest+json", MANIFEST_TAG, MANIFEST_DATA, sizeof(MANIFEST_DATA), true, false};

static esp_err_t serveAsset(httpd_req_t *r) {
  const Asset *a = (const Asset *)r->user_ctx;
  char seen[40] = "";
  httpd_req_get_hdr_value_str(r, "If-None-Match", seen, sizeof(seen));
  httpd_resp_set_hdr(r, "ETag", a->tag);
  // the page asks each time if it has changed (the answer is short), the sky has a name that changes with its content
  httpd_resp_set_hdr(r, "Cache-Control", a->forever ? "public, max-age=31536000, immutable" : "no-cache");
  if (!strcmp(seen, a->tag)) { httpd_resp_set_status(r, "304 Not Modified"); return httpd_resp_send(r, nullptr, 0); }
  httpd_resp_set_type(r, a->type);
  httpd_resp_set_hdr(r, "X-Content-Type-Options", "nosniff");
  httpd_resp_set_hdr(r, "Content-Security-Policy", "frame-ancestors 'none'");
  if (a->gzip) httpd_resp_set_hdr(r, "Content-Encoding", "gzip");
  return httpd_resp_send(r, (const char *)a->data, a->size);
}

// anything else, for example the bookmarks of the old pages: go to the page
static esp_err_t serveOther(httpd_req_t *r, httpd_err_code_t) {
  if (r->method != HTTP_GET) return httpd_resp_send_err(r, HTTPD_404_NOT_FOUND, "Not found");
  httpd_resp_set_status(r, "302 Found");
  httpd_resp_set_hdr(r, "Location", "/");
  return httpd_resp_send(r, nullptr, 0);
}

// ---- web socket ----------------------------------------------------------------------
// The page sends short texts:
//   m, mn, ms, me, mw, mne...  direction buttons that are held now, repeated every 250 ms. "m" alone: none
//   s                          STOP
//   q12 <commands>             request number 12, see MountLink::serveRequest()
//   h                          are you there? The answer is {"h":1}
// It receives {"v":{...}} (what has changed), {"q":12,...} (answer to a request) and {"mv":17} (a direction was refused)

static bool sendToPage(int client, const char *text, size_t length);

static esp_err_t serveSocket(httpd_req_t *r) {
  int fd = httpd_req_to_sockfd(r);

  if (r->method == HTTP_GET) {                                 // a page opens the socket
    // the browser says from which site the page comes. Another site must not drive the mount through the browser of a visitor
    char host[64] = "", origin[96] = "";
    httpd_req_get_hdr_value_str(r, "Host", host, sizeof(host));
    httpd_req_get_hdr_value_str(r, "Origin", origin, sizeof(origin));
    const char *from = strstr(origin, "://");
    if (!device.isOwnAddress(host) || (origin[0] && (!from || strcasecmp(from + 3, host)))) return ESP_FAIL;
    return mountLink.join(fd) ? ESP_OK : ESP_FAIL;
  }

  char text[REQUEST_MAX + 16];
  httpd_ws_frame_t frame = {};
  frame.payload = (uint8_t *)text;
  if (httpd_ws_recv_frame(r, &frame, 0) != ESP_OK || frame.len >= sizeof(text)) return ESP_FAIL;
  if (frame.len && httpd_ws_recv_frame(r, &frame, sizeof(text) - 1) != ESP_OK) return ESP_FAIL;
  if (frame.type != HTTPD_WS_TYPE_TEXT || !frame.len) return ESP_OK;
  text[frame.len] = 0;

  switch (text[0]) {
    case 'm': {
      char ns = 0, ew = 0;
      for (const char *c = text + 1; *c; c++) { if (*c == 'n' || *c == 's') ns = *c; if (*c == 'e' || *c == 'w') ew = *c; }
      mountLink.move(fd, ns, ew);
      break;
    }
    case 's': mountLink.stop(); break;
    case 'h': sendToPage(fd, "{\"h\":1}", 7); break;          // the page checks that the network still works
    case 'q': mountLink.request(fd, text + 1, frame.len - 1); break;
  }
  return ESP_OK;
}

// Texts for the pages leave from the task of the server, in order. The copy is freed there
struct Message { int fd; size_t length; char text[1]; };
static volatile int messagesWaiting = 0;
static portMUX_TYPE countMux = portMUX_INITIALIZER_UNLOCKED;
static void count(int n) { portENTER_CRITICAL(&countMux); messagesWaiting += n; portEXIT_CRITICAL(&countMux); }

static void sendMessage(void *arg) {
  Message *m = (Message *)arg;
  if (httpd_ws_get_fd_info(server, m->fd) == HTTPD_WS_CLIENT_WEBSOCKET) {
    httpd_ws_frame_t frame = {};
    frame.final = true; frame.type = HTTPD_WS_TYPE_TEXT; frame.payload = (uint8_t *)m->text; frame.len = m->length;
    if (httpd_ws_send_frame_async(server, m->fd, &frame) != ESP_OK) httpd_sess_trigger_close(server, m->fd);
  }
  count(-1);
  free(m);
}

static bool sendToPage(int client, const char *text, size_t length) {
  if (!server || messagesWaiting >= 8) return false;
  Message *m = (Message *)malloc(sizeof(Message) + length);
  if (!m) return false;
  m->fd = client; m->length = length; memcpy(m->text, text, length);
  count(1);
  if (httpd_queue_work(server, sendMessage, m) == ESP_OK) return true;
  count(-1); free(m);
  return false;
}

static void closed(httpd_handle_t, int fd) { mountLink.leave(fd); close(fd); }

// ---- settings and update of the module -------------------------------------------------

static esp_err_t sayError(httpd_req_t *r, const char *status, const char *what) {
  char s[64]; snprintf(s, sizeof(s), "{\"error\":\"%s\"}", what);
  httpd_resp_set_status(r, status); httpd_resp_set_type(r, "application/json");
  return httpd_resp_send(r, s, HTTPD_RESP_USE_STRLEN);
}

// The password travels in a header that no other web site can add
static bool passwordIsGood(httpd_req_t *r) {
  char coded[128] = "", password[40] = ""; size_t n = 0;
  if (httpd_req_get_hdr_value_str(r, "X-Password", coded, sizeof(coded)) != ESP_OK) return false;
  for (const char *c = coded; *c && n < sizeof(password) - 1; c++) {
    if (*c == '%' && isxdigit((uint8_t)c[1]) && isxdigit((uint8_t)c[2])) { char h[3] = {c[1], c[2], 0}; password[n++] = (char)strtol(h, nullptr, 16); c += 2; }
    else password[n++] = *c;
  }
  password[n] = 0;
  return device.allowed(password);
}

// The body holds the settings to change, one "name=value" per line. Empty: only read them. "restart=1" at the end restarts the module
static esp_err_t serveModule(httpd_req_t *r) {
  if (!passwordIsGood(r)) return sayError(r, "403 Forbidden", "password");
  char body[900];
  if (r->content_len >= sizeof(body)) return sayError(r, "413 Payload Too Large", "too_long");
  size_t n = 0;
  while (n < r->content_len) { int k = httpd_req_recv(r, body + n, r->content_len - n); if (k <= 0) return ESP_FAIL; n += k; }
  body[n] = 0;

  bool changed = false, restart = false;
  for (char *line = body; line && *line; ) {
    char *next = strchr(line, '\n'); if (next) *next++ = 0;
    char *value = strchr(line, '=');
    if (value) {
      *value++ = 0;
      if (!strcmp(line, "restart")) restart = true; else {
        const char *error = device.change(line, value);
        if (error) return sayError(r, "400 Bad Request", error);
        changed = true;
      }
    }
    line = next;
  }
  if (changed) device.save();
  if (restart) device.restart();
  char json[DEVICE_JSON_SIZE]; device.describe(json, sizeof(json));
  httpd_resp_set_type(r, "application/json");
  httpd_resp_set_hdr(r, "Cache-Control", "no-store");
  return httpd_resp_send(r, json, HTTPD_RESP_USE_STRLEN);
}

static esp_err_t serveUpdate(httpd_req_t *r) {
  if (!passwordIsGood(r)) return sayError(r, "403 Forbidden", "password");
  if (r->content_len < 100000) return sayError(r, "400 Bad Request", "not_a_program");
  const char *error = device.updateBegin(r->content_len);
  if (error) return sayError(r, "409 Conflict", error);

  httpServer.updating = true;
  static uint8_t block[2048]; size_t done = 0; int late = 0;
  while (!error && done < r->content_len) {
    size_t want = r->content_len - done; if (want > sizeof(block)) want = sizeof(block);
    int k = httpd_req_recv(r, (char *)block, want);
    if (k == HTTPD_SOCK_ERR_TIMEOUT && ++late < 5) continue;
    if (k <= 0) break;
    late = 0; error = device.updateWrite(block, k); done += k;
  }
  const char *end = device.updateEnd(!error && done == r->content_len);
  httpServer.updating = false;
  if (!error) error = end;
  if (error) { httpd_resp_set_hdr(r, "Connection", "close"); sayError(r, "400 Bad Request", error); return ESP_FAIL; }
  device.restart();
  httpd_resp_set_type(r, "application/json");
  return httpd_resp_sendstr(r, "{\"ok\":1}");
}

// ---- start ---------------------------------------------------------------------------

bool HttpServer::begin(int port) {
  mountLink.init(sendToPage);

  httpd_config_t config = HTTPD_DEFAULT_CONFIG();
  config.server_port = port;
  config.stack_size = 8192;
  config.max_open_sockets = 5;                                 // the command ports need their own
  config.lru_purge_enable = true;                              // the socket that has been quiet for the longest time makes room for a new one
  config.recv_wait_timeout = 3;
  config.send_wait_timeout = 3;
  config.close_fn = closed;
  if (httpd_start(&server, &config) != ESP_OK) { server = nullptr; DLF("ERR: HttpServer, start failed"); return false; }

  static httpd_uri_t uris[] = {
    {.uri = "/", .method = HTTP_GET, .handler = serveAsset, .user_ctx = (void *)&assetPage},
    {.uri = "/sky.bin", .method = HTTP_GET, .handler = serveAsset, .user_ctx = (void *)&assetSky},
    {.uri = "/icon.png", .method = HTTP_GET, .handler = serveAsset, .user_ctx = (void *)&assetIcon},
    {.uri = "/manifest.webmanifest", .method = HTTP_GET, .handler = serveAsset, .user_ctx = (void *)&assetManifest},
    {.uri = "/ws", .method = HTTP_GET, .handler = serveSocket, .user_ctx = nullptr, .is_websocket = true},
    {.uri = "/api/module", .method = HTTP_POST, .handler = serveModule, .user_ctx = nullptr},
    {.uri = "/api/update", .method = HTTP_POST, .handler = serveUpdate, .user_ctx = nullptr},
  };
  for (httpd_uri_t &u : uris) httpd_register_uri_handler(server, &u);
  httpd_register_err_handler(server, HTTPD_404_NOT_FOUND, serveOther);
  return true;
}

HttpServer httpServer;
