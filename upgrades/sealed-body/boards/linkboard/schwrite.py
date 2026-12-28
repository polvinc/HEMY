# The same file is in upgrades/power/boards/in1-plug, upgrades/saddle/boards/linkboard and upgrades/sealed-body/boards/linkboard: change all of them.
"""Small writer of KiCad 10 schematics (.kicad_sch), without KiCad running.
Symbols come from the libraries of KiCad or from boxes described here; every net is drawn with wires and labels.
The result is proved by KiCad itself (ERC and netlist), never by this file."""
import copy, os, uuid

LIB = os.environ.get("KICAD10_SYMBOL_DIR", "/Applications/KiCad/KiCad.app/Contents/SharedSupport/symbols")
NS = uuid.UUID("8a3f2f0e-6f3c-4b52-9a59-7d1f0a5c2e11")


class A(str):
    """bare word of an s-expression (a plain str is written between quotes)"""


def parse(t):
    out, stack, i, n = [], [], 0, len(t)
    cur = out
    while i < n:
        c = t[i]
        if c in " \t\r\n": i += 1
        elif c == "(": new = []; cur.append(new); stack.append(cur); cur = new; i += 1
        elif c == ")": cur = stack.pop(); i += 1
        elif c == '"':
            j, b = i + 1, []
            while t[j] != '"':
                if t[j] == "\\": b.append({"n": "\n", "t": "\t"}.get(t[j + 1], t[j + 1])); j += 2
                else: b.append(t[j]); j += 1
            cur.append("".join(b)); i = j + 1
        else:
            j = i
            while t[j] not in ' \t\r\n()"': j += 1
            cur.append(A(t[i:j])); i = j
    return out[0]


def dump(x, d=0):
    if isinstance(x, list):
        s = "(" + " ".join(dump(e, d + 1) for e in x if not isinstance(e, list))
        sub = [e for e in x if isinstance(e, list)]
        if not sub: return s + ")"
        if len(x) < 5 and all(not any(isinstance(q, list) for q in e) for e in sub): return s + " " + " ".join(dump(e, d + 1) for e in sub) + ")"
        return s + "".join("\n" + "\t" * (d + 1) + dump(e, d + 1) for e in sub) + "\n" + "\t" * d + ")"
    if isinstance(x, A): return str(x)
    if isinstance(x, bool): return "yes" if x else "no"
    if isinstance(x, (int, float)): return ("%.4f" % x).rstrip("0").rstrip(".") if isinstance(x, float) else str(x)
    return '"' + x.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


def get(x, k): return next((e for e in x if isinstance(e, list) and e[0] == k), None)
def every(x, k): return [e for e in x if isinstance(e, list) and e[0] == k]


_cache = {}
def lib_symbol(lib, name, extra={}):
    if lib in extra and name in extra[lib]: return copy.deepcopy(extra[lib][name])
    if lib not in _cache: _cache[lib] = {s[1]: s for s in every(parse(open(os.path.join(LIB, lib + ".kicad_sym"), encoding="utf-8").read()), "symbol")}
    s = copy.deepcopy(_cache[lib][name]); e = get(s, "extends")
    if not e: return s
    p = lib_symbol(lib, e[1]); mine = {q[1]: q for q in every(s, "property")}
    out = [A("symbol"), name] + [q for q in p[2:] if not (isinstance(q, list) and q[0] in ("property", "symbol"))]
    out += [mine.pop(q[1], q) for q in every(p, "property")] + list(mine.values())
    for u in every(p, "symbol"): u[1] = name + u[1][len(p[1]):]; out.append(u)
    return out


def font(size=1.27, *just, hide=False, bold=False):
    f = [A("font"), [A("size"), size, size]]
    if bold: f.append([A("bold"), True])
    e = [A("effects"), f]
    if just: e.append([A("justify")] + [A(j) for j in just])
    return e


def box(name, left=(), right=(), w=20.32, ref="U", datasheet="", descr="", footprint=""):
    """symbol drawn as a box. Each side: list of (number, name, type) or None for a gap; pins 2.54 apart"""
    n = max(len(left), len(right)); h = (n + 1) * 2.54; x0, y0 = w / 2, h / 2
    x0 = round(x0 / 1.27) * 1.27; y0 = round(y0 / 1.27) * 1.27
    pins = []
    def pin(p, x, y, a):
        num, nm, ty = p
        pins.append([A("pin"), A(ty), A("line"), [A("at"), x, y, a], [A("length"), 2.54], [A("name"), nm, font()], [A("number"), str(num), font()]])
    for i, p in enumerate(left):
        if p: pin(p, -x0 - 2.54, y0 - 2.54 * (i + 1), 0)
    for i, p in enumerate(right):
        if p: pin(p, x0 + 2.54, y0 - 2.54 * (i + 1), 180)
    prop = lambda k, v, x, y, hide=False, *j: [A("property"), k, v, [A("at"), x, y, 0]] + ([[A("hide"), True]] if hide else []) + [font(1.27, *j)]
    return [A("symbol"), name, [A("pin_names"), [A("offset"), 0.762]], [A("exclude_from_sim"), False], [A("in_bom"), True], [A("on_board"), True],
            prop("Reference", ref, -x0, y0 + 1.27, False, "left"), prop("Value", name, x0, y0 + 1.27, False, "right"), prop("Footprint", footprint, 0, 0, True),
            prop("Datasheet", datasheet, 0, 0, True), prop("Description", descr, 0, 0, True),
            [A("symbol"), name + "_1_1", [A("rectangle"), [A("start"), -x0, y0], [A("end"), x0, -y0], [A("stroke"), [A("width"), 0.254], [A("type"), A("default")]], [A("fill"), [A("type"), A("background")]]]] + pins]


class Sheet:
    def __init__(s, project, title, rev, date, comments=(), paper="A4", extra=None):
        s.project, s.extra = project, extra or {}
        s.root = str(uuid.uuid5(NS, project)); s.n = 0; s.libs = {}; s.items = []; s.ends = []; s.pins = {}; s.segs = []; s.pwr = 0
        tb = [A("title_block"), [A("title"), title], [A("date"), date], [A("rev"), rev], [A("company"), "HEMY, open hardware"]]
        for i, c in enumerate(comments): tb.append([A("comment"), i + 1, c])
        s.head = [[A("paper"), paper], tb]
    def id(s): s.n += 1; return [A("uuid"), str(uuid.uuid5(NS, f"{s.project}/{s.n}"))]
    def place(s, lib, name, ref, value, x, y, rot=0, footprint="", fields=(), mirror=None, refat=None, valat=None, dnp=False, hide_value=False, just="left", bom=True):
        key = f"{lib}:{name}"
        if key not in s.libs:
            L = lib_symbol(lib, name, s.extra); L[1] = key; s.libs[key] = L
        L = s.libs[key]; pw = get(L, "power") is not None
        inst = [A("symbol"), [A("lib_id"), key], [A("at"), x, y, rot]] + ([[A("mirror"), A(mirror)]] if mirror else []) + \
               [[A("unit"), 1], [A("exclude_from_sim"), False], [A("in_bom"), bom and not pw], [A("on_board"), True], [A("dnp"), dnp], s.id()]
        a = 0 if rot in (0, 180) else 90      # texts stay horizontal
        def prop(k, v, at, hide): return [A("property"), k, v, [A("at"), at[0], at[1], a]] + ([[A("hide"), True]] if hide else []) + [font(1.27, just) if not pw else font()]
        inst += [prop("Reference", ref, refat or (x + 2.54, y - 1.27), pw), prop("Value", value, valat or (x + 2.54, y + 1.27), hide_value),
                 prop("Footprint", footprint, (x, y), True), prop("Datasheet", next((q[2] for q in every(L, "property") if q[1] == "Datasheet"), ""), (x, y), True)]
        for k, v in dict(fields).items(): inst.append(prop(k, v, (x, y), True))
        for u in every(L, "symbol"):
            if u[1].endswith("_0"): continue
            for p in every(u, "pin"):
                px, py = float(get(p, "at")[1]), float(get(p, "at")[2]); num = get(p, "number")[1]
                q = {0: (px, -py), 90: (-py, -px), 180: (-px, py), 270: (py, px)}[rot]
                if mirror == "y": q = (-q[0], q[1])
                if mirror == "x": q = (q[0], -q[1])
                s.pins[(ref, num)] = (round(x + q[0], 3), round(y + q[1], 3)); inst.append([A("pin"), num, s.id()])
        inst.append([A("instances"), [A("project"), s.project, [A("path"), "/" + s.root, [A("reference"), ref], [A("unit"), 1]]]])
        s.items.append(inst)
    def power(s, name, x, y, rot=0, lib="power"):
        s.pwr += 1; r = f"#{'FLG' if name == 'PWR_FLAG' else 'PWR'}{s.pwr:03d}"; dy = {0: 3.81, 180: -3.81}.get(rot, 0) * (-1 if name not in ("GND",) else 1)
        s.place(lib, name, r, name, x, y, rot, valat=(x, y + dy) if rot in (0, 180) else (x + 6.35, y)); return r
    def pin(s, ref, num): return s.pins[(ref, str(num))]
    def wire(s, *pts):
        P = [s.pin(*p) if isinstance(p[0], str) else p for p in pts]
        for a, b in zip(P, P[1:]):
            assert a[0] == b[0] or a[1] == b[1], ("oblique wire", a, b)
            if a == b: continue
            s.segs.append((a, b)); s.items.append([A("wire"), [A("pts"), [A("xy"), *map(float, a)], [A("xy"), *map(float, b)]], [A("stroke"), [A("width"), 0], [A("type"), A("default")]], s.id()])
    def label(s, net, at, rot=0, just=None):
        at = s.pin(*at) if isinstance(at[0], str) else at
        s.items.append([A("label"), net, [A("at"), *map(float, at), rot], font(1.27, *( [just or ("right" if rot in (180, 270) else "left")] + ["bottom"])), s.id()])
    def nc(s, ref, num): s.items.append([A("no_connect"), [A("at"), *s.pin(ref, num)], s.id()])
    def text(s, t, x, y, size=1.27, bold=False): s.items.append([A("text"), t, [A("exclude_from_sim"), False], [A("at"), x, y, 0], font(size, "left", "top", bold=bold), s.id()])
    def frame(s, x0, y0, x1, y1, title=None):
        s.items.append([A("rectangle"), [A("start"), x0, y0], [A("end"), x1, y1], [A("stroke"), [A("width"), 0], [A("type"), A("dash")]], [A("fill"), [A("type"), A("none")]], s.id()])
        if title: s.text(title, x0 + 1, y0 + 1, 1.6, True)
    def save(s, path):
        # junction wherever three wire ends or pins meet, or an end lies on the span of another wire
        pts = {}
        for a, b in s.segs:
            for q in (a, b): pts[q] = pts.get(q, 0) + 1
        for q in s.pins.values():
            if q in pts: pts[q] += 1
        for q in list(pts):
            for a, b in s.segs:
                if q not in (a, b) and min(a[0], b[0]) <= q[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= q[1] <= max(a[1], b[1]): pts[q] += 2
        J = [[A("junction"), [A("at"), *q], [A("diameter"), 0], [A("color"), 0, 0, 0, 0], s.id()] for q, n in pts.items() if n > 2]
        doc = [A("kicad_sch"), [A("version"), 20260306], [A("generator"), "eeschema"], [A("generator_version"), "10.0"], [A("uuid"), s.root]] + s.head + \
              [[A("lib_symbols")] + [s.libs[k] for k in sorted(s.libs)]] + J + s.items + [[A("sheet_instances"), [A("path"), "/", [A("page"), "1"]]], [A("embedded_fonts"), False]]
        open(path, "w", encoding="utf-8").write(dump(doc) + "\n")


def write_lib(path, symbols):
    open(path, "w", encoding="utf-8").write(dump([A("kicad_symbol_lib"), [A("version"), 20251024], [A("generator"), "kicad_symbol_editor"], [A("generator_version"), "10.0"]] + list(symbols.values())) + "\n")
