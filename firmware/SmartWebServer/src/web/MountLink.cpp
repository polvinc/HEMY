// -----------------------------------------------------------------------------------
// HEMY: the link between the web page and the mount, see MountLink.h
#include "MountLink.h"

#include "../libApp/cmd/Cmd.h"

// ---- the copy of the state ----------------------------------------------------------
// Each item is a command that only reads. The page receives the raw answer, under the name of the command.
// Only commands that OnStepX answers at once: while it works on an answer it does not hear STOP. So never "L?", that reads the
// whole memory of the objects and takes 3 seconds the first time.
// P_FAST: position and state. P_SECOND: clock and target. P_SLOW: temperature, drivers... P_SETTING: read again after each
// command that may change something. P_MODULE: not read, set by Device.cpp
enum Pace : uint8_t { P_FAST, P_SECOND, P_SLOW, P_SETTING, P_MODULE };
static const uint16_t paceMs[] = {250, 1000, 5000, 60000};
#define QUICK_MOVING_MS 120
#define ALIVE_MS 3000                         // no page is open: only ask if the mount is there

struct Item { char name[8]; Pace pace; uint32_t version; unsigned long due; char value[48]; };
#define ITEM(name, pace) {name, pace, 0, 0, ""}
static Item items[] = {
  ITEM("GU", P_FAST), ITEM("GRH", P_FAST), ITEM("GDH", P_FAST), ITEM("GZ", P_FAST), ITEM("GA", P_FAST),

  ITEM("GX94", P_SECOND), ITEM("GS", P_SECOND), ITEM("GX80", P_SECOND), ITEM("GX81", P_SECOND), ITEM("GT", P_SECOND), ITEM("A?", P_SECOND),
  ITEM("Gr", P_SECOND), ITEM("Gd", P_SECOND), ITEM("GX42", P_SECOND), ITEM("GX43", P_SECOND), ITEM("GX89", P_SECOND),

  ITEM("$QZ?", P_SLOW), ITEM("GX9F", P_SLOW), ITEM("GXU1", P_SLOW), ITEM("GXU2", P_SLOW), ITEM("GX02", P_SLOW), ITEM("GX03", P_SLOW), ITEM("hD", P_SLOW),

  ITEM("GVN", P_SETTING), ITEM("GVD", P_SETTING), ITEM("GVC", P_SETTING), ITEM("GtH", P_SETTING), ITEM("GgH", P_SETTING), ITEM("Gv", P_SETTING), ITEM("GG", P_SETTING), ITEM("W?", P_SETTING),
  ITEM("GM", P_SETTING), ITEM("GN", P_SETTING), ITEM("GO", P_SETTING), ITEM("GP", P_SETTING), ITEM("Gh", P_SETTING), ITEM("Go", P_SETTING),
  ITEM("GXE9", P_SETTING), ITEM("GXEA", P_SETTING), ITEM("GXEe", P_SETTING), ITEM("GXEw", P_SETTING), ITEM("GXEC", P_SETTING), ITEM("GXED", P_SETTING),
  ITEM("%BR", P_SETTING), ITEM("%BD", P_SETTING), ITEM("GX90", P_SETTING), ITEM("GX92", P_SETTING), ITEM("GX93", P_SETTING), ITEM("GX97", P_SETTING), ITEM("GX96", P_SETTING),
  ITEM("h?", P_SETTING), ITEM("XR", P_SETTING), ITEM("GXE4", P_SETTING), ITEM("GXE7", P_SETTING), ITEM("GXE8", P_SETTING),

  // the module itself. "_link": 1 when the mount answers
  // "_base": 1 when the mount has a socket for a Polar Base
  ITEM("_link", P_MODULE), ITEM("_base", P_MODULE), ITEM("_move", P_MODULE), ITEM("_rssi", P_MODULE), ITEM("_heap", P_MODULE), ITEM("_up", P_MODULE), ITEM("_sws", P_MODULE), ITEM("_net", P_MODULE),
  ITEM("_ip", P_MODULE), ITEM("_mac", P_MODULE), ITEM("_pw", P_MODULE)
};
#define ITEMS ((int)(sizeof(items)/sizeof(items[0])))
#define STATE_ITEM 0                          // "GU"

// protects what both tasks use: clients, waiting list, direction, values. Never held during an exchange with the mount
static SemaphoreHandle_t guard = nullptr;
struct Guard { Guard() { xSemaphoreTake(guard, portMAX_DELAY); } ~Guard() { xSemaphoreGive(guard); } };

static inline bool passed(unsigned long due) { return (long)(millis() - due) >= 0; }

// add a text to a JSON string, the length stays below the size
static void addJson(char *out, size_t &n, size_t size, const char *s) {
  for (; *s && n + 8 < size; s++) {
    uint8_t c = (uint8_t)*s;
    if (c == '"' || c == '\\') { out[n++] = '\\'; out[n++] = (char)c; }
    else if (c < 32 || c > 126) n += snprintf(out + n, 7, "\\u%04x", c);
    else out[n++] = (char)c;
  }
  out[n] = 0;
}

void MountLink::init(WebSend send) {
  this->send = send;
  guard = xSemaphoreCreateMutex();
  onStep.init();
}

// ---- called by the web server -------------------------------------------------------

bool MountLink::join(int client) {
  Guard g;
  for (Client &c : clients) if (c.used && c.id == client) c.used = false;
  for (Client &c : clients) if (!c.used) {
    c.used = true; c.id = client; c.seen = 0;                  // 0: it has seen nothing, it will receive everything
    for (Item &i : items) if (i.pace != P_MODULE) i.due = millis();
    clientCount = 0; for (Client &k : clients) clientCount += k.used;
    return true;
  }
  return false;
}

void MountLink::leave(int client) {
  Guard g;
  for (Client &c : clients) if (c.used && c.id == client) c.used = false;
  clientCount = 0; for (Client &k : clients) clientCount += k.used;
  if (moveClient == client) { wanted[0] = wanted[1] = 0; moveClient = -1; }
}

void MountLink::stop() { stopWanted = true; }

void MountLink::move(int client, char northSouth, char eastWest) {
  Guard g;
  bool any = northSouth || eastWest;
  if (moveClient != -1 && moveClient != client) return;        // somebody else holds a button
  if (stopWanted) return;
  // after STOP, a button that is still held does nothing: it must be released first
  if (released || !any || millis() - movedAt > MOVE_TIMEOUT_MS) {
    released = true;
    wanted[0] = northSouth; wanted[1] = eastWest;
    moveClient = any ? client : -1;
  }
  movedAt = millis();
}

void MountLink::request(int client, const char *text, size_t length) {
  Request *r = length <= REQUEST_MAX && waiting < REQUESTS_WAITING_MAX ? (Request *)malloc(sizeof(Request) + length) : nullptr;
  if (!r) {
    char id[12]; size_t n = 0;
    while (n < sizeof(id) - 1 && n < length && isdigit((uint8_t)text[n])) { id[n] = text[n]; n++; }
    id[n] = 0; answer(client, id, LINK_BUSY); return;
  }
  r->client = client; r->next = nullptr;
  memcpy(r->text, text, length); r->text[length] = 0;
  Guard g;
  if (last) last->next = r; else first = r;
  last = r; waiting++;
}

void MountLink::setValue(const char *name, const char *value) {
  for (int i = 0; i < ITEMS; i++) if (!strcmp(items[i].name, name)) { changed(i, value); return; }
}

// ---- the exchange with OnStepX ------------------------------------------------------
// OnStepX has a protocol with a checksum: ";GR" + checksum + a letter + "#". Every command gets an answer, that ends with its
// own checksum and the same letter. So a lost or damaged answer is always seen, and never taken for the answer to another command.

int MountLink::exchangeOnce(const char *command, char *reply, unsigned long timeout) {
  char frame[96]; uint8_t sum = 0; size_t n = 0;
  frame[n++] = ';';
  for (const char *c = command; *c && n < sizeof(frame) - 5; c++) if (*c != ' ') { frame[n++] = *c; sum += (uint8_t)*c; }   // OnStepX drops the spaces
  sequence = sequence == 'Z' ? 'A' : sequence + 1;
  n += snprintf(frame + n, 6, "%02X%c#", sum, sequence);

  onStep.serialRecvFlush();
  SERIAL_ONSTEP.print(frame);

  n = 0; reply[0] = 0;
  for (unsigned long start = millis(); millis() - start < timeout; ) {
    if (!SERIAL_ONSTEP.available()) { delay(1); continue; }
    char c = SERIAL_ONSTEP.read();
    if (c != '#') { if (n < 84) reply[n++] = c; continue; }
    if (n == 10 && !strncmp(reply, "CK_FAIL", 7)) { reply[0] = 0; return 1; }     // the command arrived damaged and did not run
    if (n < 3 || reply[n - 1] != sequence) { n = 0; continue; }                  // a late answer to an older command
    sum = 0; for (size_t i = 0; i < n - 3; i++) sum += (uint8_t)reply[i];
    char want[3]; snprintf(want, 3, "%02X", sum);
    bool good = reply[n - 3] == want[0] && reply[n - 2] == want[1];
    reply[n - 3] = 0;
    return good ? LINK_OK : LINK_LOST;
  }
  reply[0] = 0;
  return LINK_LOST;
}

// The orders for the Polar Base that the page needs. Not its bench mode, that has no limits, nor the settings of its motors
static bool isBaseOrder(const char *text) {
  static const char *const orders[] = {"$R=", "$BASE=rod,", "$BASE=gap,", "$BASE=start,"};
  for (const char *o : orders) if (!strncmp(text, o, strlen(o))) return true;
  return !strcmp(text, "!") || !strcmp(text, "$BASE=confirm");
}

// reply must have room for 88 characters
int MountLink::exchange(const char *command, char *reply, unsigned long timeout) {
  // to read, or to stop, can be repeated. Anything else must not run twice
  bool again = strchr("GQ%V", command[0]) || strchr(command, '?') || (!strncmp(command, "XB", 2) && (command[2] != 'T' || command[3] == '!'));
  int result = LINK_LOST;
  for (int i = 0; i < 3; i++) {
    result = exchangeOnce(command, reply, timeout);
    if (result == LINK_OK || (result == LINK_LOST && !again)) break;
  }
  if (result == LINK_OK) failures = 0; else { result = LINK_LOST; failures++; }
  return result;
}

bool MountLink::hello(long baud) {
  char reply[88];
  onStep.setBaud(baud);
  SERIAL_ONSTEP.print(":#"); delay(30);
  for (int i = 0; i < 2; i++) if (exchangeOnce("GVP", reply, 150) == LINK_OK && !strcmp(reply, "On-Step")) return true;
  return false;
}

// OnStepX starts at 9600 baud, and stays at the higher speed if only this module has restarted
bool MountLink::connect() {
  if (hello(SERIAL_BAUD)) return true;
  if (SERIAL_BAUD == SERIAL_BAUD_DEFAULT || !hello(SERIAL_BAUD_DEFAULT)) return false;
  onStep.serialRecvFlush();
  SERIAL_ONSTEP.print(onStep.highSpeedCommsStr(SERIAL_BAUD));
  delay(120);
  return hello(SERIAL_BAUD);
}

// A mount without this socket does not know the command and answers 0. With it, the answer is what the base said last, or nothing
void MountLink::findBase() {
  char reply[88];
  onStep.lock();
  int error = exchange("XBP", reply, 200);
  onStep.unlock();
  if (error != LINK_OK) return;
  base = strcmp(reply, "0") != 0; baseAsked = true;
  setValue("_base", base ? "1" : "0");
}

void MountLink::lost() {
  connected = false; moving = false; failures = 0;
  baseAsked = base = false;
  told[0] = told[1] = 0;
  for (int i = 0; i < ITEMS; i++) if (items[i].pace != P_MODULE) changed(i, "");
  setValue("_link", "0");
  connectAt = millis() + 500;
}

// ---- the work, from loop() ----------------------------------------------------------

void MountLink::poll() {
  if (!connected) {
    serveStop(); serveRequest();                               // they answer "no link"
    if (passed(connectAt)) {
      onStep.lock();
      bool found = connect();
      onStep.unlock();
      connectAt = millis() + 700;
      if (found) {
        connected = true; failures = 0;
        for (Item &i : items) i.due = millis();
        setValue("_link", "1");
      } else setValue("_link", "0");
      #if LED_STATUS == ON
        digitalWrite(LED_STATUS_PIN, connected ? LED_STATUS_ON_STATE : LED_STATUS_OFF_STATE);
      #endif
    }
    sendChanges();
    delay(2);
    return;
  }

  bool busy = serveStop();
  busy |= serveMove();
  if (!baseAsked) findBase();
  if (!stopWanted) busy |= serveRequest();
  if (!stopWanted) busy |= serveState();
  sendChanges();
  if (failures > 3) lost();
  if (!busy) delay(1);
}

bool MountLink::serveStop() {
  if (!stopWanted) return false;
  Request *dropped;
  { Guard g; wanted[0] = wanted[1] = 0; moveClient = -1; released = false; dropped = first; first = last = nullptr; waiting = 0; }
  if (connected) {
    char reply[88];
    onStep.lock();
    for (int i = 0; i < 3; i++) if (exchange("Q", reply, 200) == LINK_OK) break;
    if (base) for (int i = 0; i < 3; i++) if (exchange("XBT!", reply, 200) == LINK_OK && reply[0] == '1') break;
    onStep.unlock();
    told[0] = told[1] = 0;
    items[STATE_ITEM].due = millis();
  }
  stopWanted = false;
  while (dropped) {
    Request *next = dropped->next; char *end; strtol(dropped->text, &end, 10); *end = 0;
    answer(dropped->client, dropped->text, connected ? LINK_STOPPED : LINK_LOST);
    free(dropped); dropped = next;
  }
  return true;
}

bool MountLink::serveMove() {
  char want[2]; int client;
  {
    Guard g;
    if ((wanted[0] || wanted[1]) && millis() - movedAt > MOVE_TIMEOUT_MS) { wanted[0] = wanted[1] = 0; moveClient = -1; }
    want[0] = wanted[0]; want[1] = wanted[1]; client = moveClient;
  }
  bool busy = false;
  for (int i = 0; i < 2; i++) if (want[i] != told[i]) {
    char command[4] = "Q?", reply[88];
    busy = true;
    onStep.lock();
    if (told[i]) { command[1] = told[i]; exchange(command, reply, 200); }
    if (want[i]) {
      command[0] = 'M'; command[1] = want[i];
      int error = exchange(command, reply, 200);
      if (error == LINK_OK && exchange("GE", reply, 200) == LINK_OK) error = atoi(reply);
      if (error) { char s[32]; int n = snprintf(s, sizeof(s), "{\"mv\":%d}", error); sendText(client, s, n); }
    }
    onStep.unlock();
    // after a failure the button counts as told: the next change, or its release, sends a stop in any case
    told[i] = want[i];
    items[STATE_ITEM].due = millis();
  }
  if (busy) setValue("_move", told[0] || told[1] ? "1" : "0");
  return busy;
}

void MountLink::answer(int client, const char *id, int error) {
  char s[48]; int n = snprintf(s, sizeof(s), "{\"q\":%s,\"ok\":0,\"e\":%d,\"r\":[]}", id[0] ? id : "0", error);
  sendText(client, s, n);
}

// A request is a number, a space, then one command per line. In front of each command, the answer that is expected:
//   "1" or another character: the answer must start with it     "!": anything but 0     "*": anything
//   "-": this command has no answer, ask OnStepX if it went well
// When an answer is not the expected one, the rest is not sent and the page receives the error number of OnStepX.
bool MountLink::serveRequest() {
  Request *r;
  { Guard g; r = first; if (r) { first = r->next; if (!first) last = nullptr; waiting--; } }
  if (!r) return false;

  char *line; long id = strtol(r->text, &line, 10); if (*line == ' ') line++;
  char out[1100]; size_t n = snprintf(out, sizeof(out), "{\"q\":%ld,\"r\":[", id);
  int error = connected ? LINK_OK : LINK_LOST; bool write = false, comma = false;

  if (connected) onStep.lock();
  while (error == LINK_OK && *line) {
    char *end = strchr(line, '\n'); if (end) *end = 0;
    char expected = line[0]; const char *command = line[0] ? line + 1 : line;
    char reply[88] = "";
    if (stopWanted) error = LINK_STOPPED; else
    if (!command[0] || strlen(command) > 74 || strchr(command, '#') || !strncmp(command, "SB", 2) || (!strncmp(command, "XBT", 3) && !isBaseOrder(command + 3))) error = LINK_REFUSED; else {
      // "XB" speaks to the Polar Base, it changes nothing in the mount
      if (command[0] == 'L' ? command[1] && strchr("WLD!", command[1]) : !strchr("GV%", command[0]) && strncmp(command, "XB", 2)) write = true;
      if (!strcmp(command, "ERESET")) { SERIAL_ONSTEP.print(":ERESET#"); delay(20); failures = 9; }     // it restarts at once, without an answer
      else {
        error = exchange(command, reply, command[0] == 'L' ? 8000 : 1500);      // the objects in memory are slow to read
        if (error == LINK_OK) {
          bool good = expected == '*' || (expected == '!' ? reply[0] != '0' : reply[0] == expected);
          if (!good) {
            char code[88]; int number = exchange("GE", code, 500) == LINK_OK ? atoi(code) : LINK_LOST;
            if (expected == '-') error = number == 25 ? LINK_OK : number; else error = number > 0 ? number : 1;      // 25: "yes"
          }
        }
      }
    }
    if (n < sizeof(out) - 130) { if (comma) out[n++] = ','; out[n++] = '"'; addJson(out, n, sizeof(out) - 40, reply); out[n++] = '"'; comma = true; }
    if (!end) break;
    line = end + 1;
  }
  if (connected) onStep.unlock();

  n += snprintf(out + n, sizeof(out) - n, "],\"ok\":%d,\"e\":%d}", error == LINK_OK, error);
  if (write) {
    // the page learns the new state before the answer: its buttons do not jump back
    char reply[88];
    onStep.lock(); if (connected && !stopWanted && exchange(items[STATE_ITEM].name, reply, 200) == LINK_OK) changed(STATE_ITEM, reply); onStep.unlock();
    for (Item &i : items) if (i.pace != P_MODULE) i.due = millis();
    sentAt = 0; sendChanges();
  }
  sendText(r->client, out, n);
  free(r);
  return true;
}

// reads the item that waits for the longest time. Only a few at each turn, a command of a page or of KStars never waits long
bool MountLink::serveState() {
  bool busy = false;
  for (int turn = 0; turn < 3 && !stopWanted; turn++) {
    int best = -1; long late = -1;
    for (int i = 0; i < ITEMS; i++) {
      if (items[i].pace == P_MODULE || (!clientCount && i != STATE_ITEM)) continue;
      long l = (long)(millis() - items[i].due);
      if (l < 0) continue;
      if (items[i].pace == P_FAST) l += 400;                     // first the position, then the rest
      if (l > late) { late = l; best = i; }
    }
    if (best < 0) return busy;
    Item &i = items[best]; char reply[88];
    onStep.lock();
    int error = exchange(i.name, reply, 200);
    onStep.unlock();
    busy = true;
    i.due = millis() + (!clientCount ? ALIVE_MS : i.pace == P_FAST && moving ? QUICK_MOVING_MS : paceMs[i.pace]);
    if (error != LINK_OK) return true;
    changed(best, reply);
    if (best == STATE_ITEM) moving = !strchr(reply, 'N') || strchr(reply, 'g') || strchr(reply, 'h');
  }
  return busy;
}

void MountLink::changed(int item, const char *value) {
  Guard g;
  Item &i = items[item];
  if (i.version && !strncmp(i.value, value, sizeof(i.value) - 1)) return;
  strncpy(i.value, value, sizeof(i.value) - 1); i.value[sizeof(i.value) - 1] = 0;
  i.version = ++version;
}

// each page receives what has changed since its last message: {"v":{"GU":"...","GRH":"..."}}
void MountLink::sendChanges() {
  if (!clientCount || (sentAt && millis() - sentAt < 80)) return;
  static char out[4200];
  for (int c = 0; c < WEB_CLIENTS_MAX; c++) {
    int client; size_t n = 0; uint32_t upTo;
    {
      Guard g;
      if (!clients[c].used || clients[c].seen == version) continue;
      client = clients[c].id; upTo = clients[c].seen;
      n = snprintf(out, sizeof(out), "{\"v\":{"); bool comma = false; uint32_t newest = upTo; bool full = false;
      // in the order of the changes, so that a message that is too long goes on in the next one
      for (;;) {
        int best = -1;
        for (int i = 0; i < ITEMS; i++) if (items[i].version > newest && (best < 0 || items[i].version < items[best].version)) best = i;
        if (best < 0) break;
        if (n > sizeof(out) - 400) { full = true; break; }
        if (comma) out[n++] = ',';
        out[n++] = '"'; addJson(out, n, sizeof(out), items[best].name); out[n++] = '"'; out[n++] = ':'; out[n++] = '"';
        addJson(out, n, sizeof(out), items[best].value); out[n++] = '"';
        comma = true; newest = items[best].version;
      }
      out[n++] = '}'; out[n++] = '}'; out[n] = 0;
      upTo = full ? newest : version;
    }
    if (send(client, out, n)) { Guard g; if (clients[c].used && clients[c].id == client) clients[c].seen = upTo; }
  }
  sentAt = millis();
}

// an answer must arrive: wait a little if the web server has no room
void MountLink::sendText(int client, const char *text, size_t length) {
  for (int i = 0; i < 20 && !send(client, text, length); i++) delay(5);
}

MountLink mountLink;
