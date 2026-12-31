// Start of the page

const theme = {
  name: store.get("theme", "night"),
  set(name) {
    this.name = name; store.set("theme", name); document.documentElement.dataset.theme = name;
    $("meta[name=theme-color]").content = getComputedStyle(document.documentElement).getPropertyValue("--paper").trim();
    readColors();
  }
};

tabs.sky = { title: T("Sky", "Ciel"), icon: "sky", make: () => h("div"), update() {} };
const ORDER = ["move", "sky", "objects", "align", "base", "settings"];

messages = h("div.messages", { role: "status", "aria-live": "polite" });
warnings = h("div.warnings");
card = h("aside.card", { hidden: true, "aria-label": T("Chosen object", "Objet choisi") });
const content = h("div.tab-content"), nav = h("nav.tabs", { role: "tablist" });
const mapBox = makeMap(); mapBox.append(card);
for (const name of ORDER) {
  const t = tabs[name];
  t.box = h("div.tab", { role: "tabpanel", hidden: true, "aria-label": t.title }, t.make());
  t.button = h("button", { role: "tab", onclick: () => openTab(name) }, icon(t.icon), h("span", t.title));
  t.button.dataset.name = name;
  nav.append(t.button); content.append(t.box);
}
document.body.append(makeStrip(), warnings, mapBox, h("main", content), nav, messages);

theme.set(theme.name);
openTab(tabs[store.get("tab")] ? store.get("tab") : "move");
wideScreen.addEventListener("change", () => openTab(current));

watchers.push(names => {
  show(tabs.base.button, V._base === "1");
  if (current === "base" && V._base === "0") openTab("move");      // this phone was on a mount with a base before
  updateStrip(); updateWarnings(); updateCard();
  if (tabs[current].update) tabs[current].update(names);
  if (names.has("sky") || names.has("GtH") || names.has("GgH") || names.has("GX89") || names.has("Gh") || names.has("Go") || names.has("Gr") || names.has("Gd") || names.has("GU")) dirty = true;
  document.body.toggleAttribute("data-offline", !M.known);
});
// the clock and the heights go on without news of the mount
setInterval(() => refresh(), 1000);
addEventListener("keydown", e => { if (e.key === "Escape" && !$("dialog[open]") && !/INPUT|SELECT/.test(document.activeElement?.tagName)) stopAll(); });

loadSky(); connect(); redraw("start");
