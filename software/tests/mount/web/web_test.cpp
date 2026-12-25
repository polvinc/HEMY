// Two programs (for example KStars and a phone) use two ports of the Smart Web Server at the same time.
#include "CmdServer.h"
#include <stdio.h>
FakeServer *FakeServer::last; FakeTasks tasks; FakeOnStep onStep; long cmdTimeout = 200;
static std::shared_ptr<Link> join(FakeServer *s) { auto l = std::make_shared<Link>(); s->waiting.push_back(l); return l; }
static void say(std::shared_ptr<Link> l, const char *s) { l->in.insert(l->in.end(), s, s + strlen(s)); }
static bool expect(const char *what, std::vector<std::string> want) {
  bool ok = onStep.got == want; printf("%s %s, the mount got", ok ? "ok:" : "WRONG:", what);
  for (auto &s : onStep.got) printf(" [%s]", s.c_str());
  printf("\n"); onStep.got.clear(); return ok;
}
int main() {
  CmdServer a(9999, 1000); a.begin(); FakeServer *sa = FakeServer::last;
  CmdServer b(9998, 1000, true); b.begin(); FakeServer *sb = FakeServer::last;
  auto k = join(sa), p = join(sb);
  say(k, ":GR"); a.handleClient(); say(p, ":GD#"); b.handleClient(); say(k, "#"); a.handleClient();
  bool ok = expect("a command arrives in two parts, with another one of the other port in between", {":GD#", ":GR#"});
  say(k, ":G"); a.handleClient(); k->open = false; a.handleClient(); k = join(sa); say(k, ":Q#"); a.handleClient();
  ok = expect("a program leaves in the middle of a command, the next one sends a stop", {":Q#"}) && ok;
  return ok ? 0 : 1;
}
