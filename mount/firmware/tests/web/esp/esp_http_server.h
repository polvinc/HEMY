// The part of the web server of Espressif (esp_http_server) that the page uses, on the network functions of a Mac.
// Same rules as the real one: one task serves everybody, a session that is too much closes the one that has been quiet the longest.
#pragma once
#include <stddef.h>
#include <stdint.h>
#include <string.h>
typedef int esp_err_t;
#define ESP_OK 0
#define ESP_FAIL -1
typedef void *httpd_handle_t;
typedef enum { HTTP_DELETE = 0, HTTP_GET = 1, HTTP_POST = 3 } httpd_method_t;
typedef enum { HTTPD_404_NOT_FOUND = 404 } httpd_err_code_t;
typedef enum { HTTPD_WS_TYPE_TEXT = 1, HTTPD_WS_TYPE_CLOSE = 8, HTTPD_WS_TYPE_PING = 9, HTTPD_WS_TYPE_PONG = 10 } httpd_ws_type_t;
typedef enum { HTTPD_WS_CLIENT_INVALID, HTTPD_WS_CLIENT_HTTP, HTTPD_WS_CLIENT_WEBSOCKET } httpd_ws_client_info_t;
#define HTTPD_RESP_USE_STRLEN -1
#define HTTPD_SOCK_ERR_TIMEOUT -3
struct httpd_req_t { httpd_handle_t handle; int method; const char *uri; size_t content_len; void *aux; void *user_ctx; };
struct httpd_uri_t { const char *uri; httpd_method_t method; esp_err_t (*handler)(httpd_req_t *); void *user_ctx; bool is_websocket; };
struct httpd_ws_frame_t { bool final, fragmented; httpd_ws_type_t type; uint8_t *payload; size_t len; };
struct httpd_config_t { int server_port, stack_size, max_open_sockets, recv_wait_timeout, send_wait_timeout; bool lru_purge_enable; void (*close_fn)(httpd_handle_t, int); };
#define HTTPD_DEFAULT_CONFIG() {80, 4096, 7, 5, 5, false, nullptr}
typedef esp_err_t (*httpd_err_handler_func_t)(httpd_req_t *, httpd_err_code_t);
typedef void (*httpd_work_fn_t)(void *);
esp_err_t httpd_start(httpd_handle_t *, const httpd_config_t *);
esp_err_t httpd_register_uri_handler(httpd_handle_t, const httpd_uri_t *);
esp_err_t httpd_register_err_handler(httpd_handle_t, httpd_err_code_t, httpd_err_handler_func_t);
esp_err_t httpd_queue_work(httpd_handle_t, httpd_work_fn_t, void *);
esp_err_t httpd_sess_trigger_close(httpd_handle_t, int);
esp_err_t httpd_req_get_hdr_value_str(httpd_req_t *, const char *, char *, size_t);
int httpd_req_to_sockfd(httpd_req_t *);
int httpd_req_recv(httpd_req_t *, char *, size_t);
esp_err_t httpd_resp_set_hdr(httpd_req_t *, const char *, const char *);
esp_err_t httpd_resp_set_status(httpd_req_t *, const char *);
esp_err_t httpd_resp_set_type(httpd_req_t *, const char *);
esp_err_t httpd_resp_send(httpd_req_t *, const char *, long);
inline esp_err_t httpd_resp_sendstr(httpd_req_t *r, const char *s) { return httpd_resp_send(r, s, HTTPD_RESP_USE_STRLEN); }
esp_err_t httpd_resp_send_err(httpd_req_t *, httpd_err_code_t, const char *);
esp_err_t httpd_ws_recv_frame(httpd_req_t *, httpd_ws_frame_t *, size_t);
esp_err_t httpd_ws_send_frame_async(httpd_handle_t, int, httpd_ws_frame_t *);
httpd_ws_client_info_t httpd_ws_get_fd_info(httpd_handle_t, int);
