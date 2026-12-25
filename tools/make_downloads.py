#!/usr/bin/env python3
"""Makes the files of every "downloads" folder from the tables of the order pages, and checks the pages.

    python3 tools/make_downloads.py            writes the zips and the shopping list
    python3 tools/make_downloads.py --check    writes nothing, prints what is wrong and stops with an error

The check covers: the links; the files (right part, right kind); the numbers of models and pieces, the prices and the
sums written in the text; the quantities of the assembly guide; the safety sentences.

Python 3 only, nothing to install. The tables of the order pages are the only source: to change a quantity,
a material or a file, change the page, run this script, then commit the page and the zips together.

Marks in the pages (invisible for the reader):
    <!-- zip: 1-machining -->              the table below goes into the zip "1-machining"
    <!-- zip: 2-printing / SLS PA12 -->    the same, in a folder of the zip
    <!-- text: 1-machining -->             the block of text below is written at the top of "0 - ORDER TEXT.txt"
    <!-- csv: AliExpress -->               the table below goes into the shopping list, shop "AliExpress"
    <!-- same: dec -->                     the sentence that follows must be the same on every page
"""
import csv
import io
import os
import re
import subprocess
import sys
import urllib.parse
import zipfile
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = (2026, 1, 1, 0, 0, 0)  # the same date in every zip: a second run gives the same files

# folder of the product: name of its files, first line of the order text
PRODUCTS = {
    "mount": ("HEMY-v2.0", "HEMY v2.0, telescope mount."),
    "upgrades/power": ("HEMY-Power-kit_NOT-TESTED", "HEMY Power kit. Prototype, never built or tested."),
    "upgrades/saddle": ("HEMY-Saddle-kit_NOT-TESTED", "HEMY Saddle kit. Prototype, never built or tested."),
    "upgrades/homing": ("HEMY-Homing-kit_NOT-TESTED", "HEMY Homing kit. Prototype, never built or tested."),
    "upgrades/counterweight": ("HEMY-Counterweight-kit_NOT-TESTED", "HEMY Counterweight kit. Prototype, never built or tested."),
    "upgrades/polar-base": ("HEMY-Polar-Base_NOT-TESTED", "HEMY Polar Base. Prototype, never built or tested."),
}
FIRMWARE = ("mount/firmware/OnStepX", "mount/firmware/SmartWebServer")
# label of a file in the column Files: end of its name, words of which one must be in its name
KINDS = {
    "STEP": (".step",), "STL": (".stl",), "drawing": (".pdf",), "PDF": (".pdf",), "gerber": (".zip", "gerber"),
    "parts": ((".xlsx", ".csv"), "bom", "parts"), "positions": ((".xlsx", ".csv"), "pickandplace", "pos"),
}
BOARD_FILES = {"gerber": "1 Gerber", "parts": "2 Parts", "positions": "3 Positions"}

# folders of a zip that are left out when its models and pieces are counted: options, trials, and orders of their own.
# In a folder "CHOOSE ONE", only the first model counts.
NOT_COUNTED = re.compile(r"OPTION|TRIAL|motors|paper")

# part files that are on no order page, on purpose
NOT_ORDERED = re.compile(r"complete|swept volume|without text|home-made|cutting pattern|main drawing|A13 |PW-12 ")
FRENCH_PAGES = {
    "README.fr.md", "mount/how-it-works.fr.md", "mount/assembly.fr.md", "engineering/notes.fr.md",
    "engineering/improvements.fr.md", "engineering/electronics-audit.fr.md", "media/teaser-2026-12/README.fr.md",
}
SKIP = ("mount/firmware/OnStepX/", "mount/firmware/SmartWebServer/", "engineering/kstars-patches/", "archive/french-guides")
INNER = ("/boards/", "/cad/", "/source/", "/firmware/")  # pages of upgrades/ for people who work on the files

problems = []


def problem(page, line, text):
    problems.append(f"{page}{':' + str(line) if line else ''}: {text}")


def path(*parts):
    return os.path.join(ROOT, *parts)


def tracked():
    """files of the repository, new ones included"""
    out = subprocess.run(["git", "-C", ROOT, "ls-files", "-z", "-co", "--exclude-standard"], capture_output=True, text=True, check=True).stdout
    return sorted({f for f in out.split("\0") if f and os.path.exists(path(f))})


def read(page):
    with open(path(page), encoding="utf-8") as f:
        return f.read()


def plain(cell):
    """a cell of a table without Markdown"""
    cell = re.sub(r"<br\s*/?>", ". ", cell)
    cell = re.sub(r"<[^>]+>", "", cell)
    cell = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", cell)
    cell = cell.replace("**", "").replace("`", "").replace("&nbsp;", " ")
    return re.sub(r"\s+", " ", cell).strip()


def file_name(text):
    """a name that every computer accepts"""
    text = text.replace("Ø", "").replace("×", "x").replace("/", "-").replace(":", "")
    return re.sub(r'\s+', " ", re.sub(r'[<>"\\|?*]', "", text)).strip(" .")


def link_target(page, link):
    link = urllib.parse.unquote(re.sub(r"[?#].*$", "", link))
    return os.path.normpath(os.path.join(os.path.dirname(page), link))


def tables(page):
    """every marked table of a page: (kind, name, [(line, row)])"""
    mark, head, rows, out = None, None, [], []
    for n, line in enumerate(read(page).split("\n") + [""], 1):
        m = re.match(r"\s*<!--\s*(zip|csv):\s*(.*?)\s*-->\s*$", line)
        if m:
            mark, head, rows = (m[1], m[2]), None, []
        elif line.lstrip().startswith("|") and mark:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if head is None:
                head = cells
            elif set("".join(cells)) <= set("-: "):
                pass
            elif len(cells) != len(head):
                problem(page, n, f"{len(cells)} cells in this row, {len(head)} in the title of the table")
            else:
                rows.append((n, dict(zip(head, cells))))
        elif mark and head is not None:
            out.append((*mark, rows))
            mark, head = None, None
        elif mark and line.strip():
            problem(page, n, f"no table below the mark '{mark[0]}: {mark[1]}'")
            mark = None
    return out


def supplier_text(page, name):
    m = re.search(r"<!--\s*text:\s*" + re.escape(name) + r"\s*-->\s*```\w*\n(.*?)\n```", read(page), re.S)
    return m[1].strip() if m else ""


def to_number(text):
    m = re.search(r"\$\s*(\d+(?:\.\d+)?)", text)
    return float(m[1]) if m else None


class Product:
    def __init__(self, folder):
        self.folder, (self.name, self.title) = folder, PRODUCTS[folder]
        self.zips = defaultdict(dict)     # zip -> {name in the zip: bytes}
        self.lines = defaultdict(list)    # zip -> [(folder in the zip, text line)]
        self.texts = defaultdict(list)
        self.count = defaultdict(lambda: [0, 0, 0.0])   # zip -> models, pieces, dollars (see NOT_COUNTED)
        self.in_folder = defaultdict(lambda: [0, 0, 0.0])   # (zip, folder in the zip) -> the same, everything counted
        self.quantity = defaultdict(dict)               # zip -> {Ref: quantity}, the same models as in the count
        self.need = {}                                  # Ref -> quantity for one mount, zips and shops, options too
        self.shopping = []
        self.used = set()
        seen = defaultdict(set)
        for page in [f for f in FILES if f.startswith(folder + "/") and f.endswith(".md") and not f.startswith(SKIP)]:
            for kind, where, rows in tables(page):
                if kind == "csv":
                    self.shop(page, where, rows)
                    continue
                z, _, sub = (x.strip() for x in where.partition("/"))
                for n, row in rows:
                    self.part(page, n, z, sub, row, seen[z])
                text = supplier_text(page, z)
                if text and text not in self.texts[z]:
                    self.texts[z].append(text)
        for z in self.zips:
            if not self.texts[z]:
                problem(folder, 0, f"no text for the shop: '<!-- text: {z} -->', then a block of text, is on no page")

    def part(self, page, n, z, sub, row, seen):
        ref, qty, name = plain(row.get("Ref", "")), plain(row.get("Qty", "")), plain(row.get("Part", row.get("Board", "")))
        board = "Settings" in row
        stuff = plain(row.get("Settings" if board else "Material", ""))
        if not (ref and name and "Files" in row):
            return problem(page, n, "a row for a zip needs Ref, Qty, Part (or Board), Material (or Settings) and Files")
        if not re.fullmatch(r"[1-9]\d*", qty):
            return problem(page, n, f"{ref}: the quantity '{qty}' is not a whole number")
        if (sub, ref) in seen:
            problem(page, n, f"{ref} is twice in {z}")
        seen.add((sub, ref))
        self.rules(page, n, ref)
        links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", row["Files"])
        if not links:
            problem(page, n, f"{ref}: no file")
        base = f"{ref} {name}" if board else f"{ref} {name} - QTY {qty}" + (f" - {stuff.split(',')[0]}" if stuff else "")
        inside = (file_name(sub) + "/" if sub else "")
        for label, link in links:
            label, source = plain(label), link_target(page, link)
            if label not in KINDS:
                problem(page, n, f"{ref}: the label '{label}' is not one of {', '.join(KINDS)}")
                continue
            if not os.path.isfile(path(source)):
                problem(page, n, f"{ref}: the file {source} does not exist")
                continue
            self.right_file(page, n, ref, label, source)
            self.used.add(source)
            end = os.path.splitext(source)[1]
            if board and label in BOARD_FILES:
                target = f"{inside}{file_name(base + ' - ' + stuff)}/{BOARD_FILES[label]}{end}"
            else:
                target = f"{inside}{file_name(base)}{' - DRAWING' if label == 'drawing' else ''}{end}"
            with open(path(source), "rb") as f:
                data = f.read()
            if self.zips[z].get(target, data) != data:
                problem(page, n, f"two files would have the name {target}")
            self.zips[z][target] = data
        more = [f"{k}: {plain(v)}" for k, v in row.items() if k not in ("", "Ref", "Qty", "Part", "Board", "Material", "Settings", "Files", "Each") and plain(v) not in ("", "-")]
        self.lines[z].append((sub, f"{ref}  x {qty}  {name}. {stuff}." + ("\n        " + "\n        ".join(more) if more else "")))
        self.need.setdefault(ref, int(qty))
        counts = [self.in_folder[z, sub]]
        if not NOT_COUNTED.match(sub) and not (sub.startswith("CHOOSE ONE") and counts[0][0]):
            counts.append(self.count[z])
            self.quantity[z][ref] = int(qty)
        for c in counts:
            c[0] += 1
            c[1] += int(qty)
            c[2] += int(qty) * (to_number(row.get("Each", "")) or 0)

    def right_file(self, page, n, ref, label, source):
        """the file is the one of this Ref, and it is what the label says"""
        name, (end, *words) = os.path.basename(source), KINDS[label]
        if not name.lower().endswith(end) or words and not any(w in name.lower() for w in words):
            problem(page, n, f"{ref}: the label says '{label}', the file is {name}")
        if label in ("STEP", "STL", "drawing") and not name.startswith(ref + " ") or ref.startswith("PCB") and f"/{ref}-" not in source:
            problem(page, n, f"{ref}: this file is of another part: {source}")

    def rules(self, page, n, ref):
        kit = re.match(r"(PW|SD|QT|HM|CW|PB)\b", ref)
        if self.folder == "mount" and kit:
            problem(page, n, f"{ref} belongs to an upgrade: it must not be on an order page of the mount")
        if self.folder != "mount" and re.fullmatch(r"[AB]\d+b?", ref):
            problem(page, n, f"{ref} is a part of the mount, not of this upgrade")

    def shop(self, page, shop, rows):
        for n, row in rows:
            link = re.search(r"\]\((https?://[^)\s]+)\)", row.get("Link", ""))
            self.shopping.append([shop, *(plain(row.get(k, "")) for k in ("Ref", "Buy", "Need", "What", "Select this", "Each")), link[1] if link else plain(row.get("Link", ""))])
            self.rules(page, n, plain(row.get("Ref", "")))
            buy, need = self.shopping[-1][2:4]
            if buy.isdigit() and need.isdigit() and int(buy) >= int(need) > 0:
                self.need[self.shopping[-1][1]] = int(need)
            else:
                problem(page, n, f"{plain(row.get('What', ''))}: Buy '{buy}', Need '{need}'. Write two whole numbers, and never buy less than you need")

    def files(self):
        """name of each download: its content (bytes, or a table of files for a zip)"""
        out = {}
        for z, content in sorted(self.zips.items()):
            models, pieces, _ = self.count[z]
            count = f"{models} model{'s' * (models != 1)}, {pieces} piece{'s' * (pieces != 1)}, options not counted."
            text = [self.title, "This file holds only options. Make only what the customer names." if z.endswith("options") else count, ""]
            for t in self.texts[z]:
                text += [t, ""]
            group = None
            for sub, line in self.lines[z]:
                if sub != group:
                    text += ["", f"--- {sub} ---"] if sub else []
                    group = sub
                text.append(line)
            out[f"{self.name}_{z}.zip"] = {**content, "0 - ORDER TEXT.txt": ("\r\n".join("\n".join(text).split("\n")) + "\r\n").encode("utf-8-sig")}
        if self.shopping:
            f = io.StringIO(newline="")
            csv.writer(f).writerows([["Shop", "Ref", "Buy", "Need", "What", "Select this", "Price each", "Link"], *self.shopping])
            out[f"{self.name}_4-shopping-list.csv"] = f.getvalue().encode("utf-8-sig")
        if self.folder == "mount":
            out[f"{self.name}_5-firmware.zip"] = {f[len("mount/firmware/"):]: open(path(f), "rb").read() for f in FILES if f.startswith(tuple(d + "/" for d in FIRMWARE)) and "/.git" not in f}
        return out


def write_zip(target, content):
    with zipfile.ZipFile(target, "w") as z:
        for name in sorted(content):
            info = zipfile.ZipInfo(name, DATE)
            info.compress_type = zipfile.ZIP_STORED if name.endswith(".zip") else zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, content[name], compresslevel=9)


def same_as_disk(target, content):
    if not os.path.exists(target):
        return False
    if isinstance(content, bytes):
        with open(target, "rb") as f:
            return f.read() == content
    with zipfile.ZipFile(target) as z:
        return sorted(z.namelist()) == sorted(content) and all(z.read(n) == content[n] for n in content)


def downloads(check):
    used = set()
    for folder in PRODUCTS:
        p = Product(folder)
        used |= p.used
        made = p.files()
        out = path(folder, "downloads")
        old = set(os.listdir(out)) if os.path.isdir(out) else set()
        for name in sorted(old - set(made)):
            problem(f"{folder}/downloads/{name}", 0, "no page makes this file any more: delete it")
        for name, content in made.items():
            target = os.path.join(out, name)
            if same_as_disk(target, content):
                continue
            if check:
                problem(f"{folder}/downloads/{name}", 0, "it does not match its page: run python3 tools/make_downloads.py")
                continue
            os.makedirs(out, exist_ok=True)
            if isinstance(content, bytes):
                with open(target, "wb") as f:
                    f.write(content)
            else:
                write_zip(target, content)
            print("written ", f"{folder}/downloads/{name}")
        if not check:
            for z, (models, pieces, dollars) in sorted(p.count.items()):
                print(f"          {p.name} {z}: {models} models, {pieces} pieces" + (f", ${dollars:g}" if dollars else ""))
        totals(folder, p)
        if folder == "mount":
            money(p)
            quantities(p)
    for f in FILES:
        if re.match(r"(mount|upgrades/[\w-]+)/(step|stl|drawings)/", f) and f not in used and not NOT_ORDERED.search(f):
            problem(f, 0, "this file is on no order page")


def totals(folder, p):
    """the numbers written in the text must be the sums of the tables"""
    pages = [f for f in FILES if f.startswith(folder + "/") and f.endswith("order.md")]
    if folder == "mount":
        pages = [f for f in FILES if re.fullmatch(r"mount/order/[^/]+\.md", f)] + ["README.md"]
    for page in pages:
        for n, line in enumerate(read(page).split("\n"), 1):
            z = re.search(r"(\d-[a-z]+)\.(?:zip|md)", line)
            if z and z[1] in p.count:
                sub = re.search(r"folder `([^`]+)`", line)
                numbers(page, n, line, p, z[1], sub and sub[1])
    for z, texts in p.texts.items():
        for text in texts:
            numbers(f"{folder}, text for the shop {z}", 0, text, p, z)
            for m in re.finditer(r'[Ff]older "([^"]+)": (\d+) models', text):
                if int(m[2]) != p.in_folder[z, m[1]][0]:
                    problem(folder, 0, f"'{m[0]}' is in the text {z}, the table has {p.in_folder[z, m[1]][0]}")


def numbers(page, n, text, p, z, sub=None):
    """'12 models, 16 pieces' and '2 for A07 and A08' in a text about the zip z"""
    models, pieces, _ = p.in_folder[z, sub] if sub else p.count[z]
    found = [(m[0], m[1], m[2]) for m in re.finditer(r"(\d+) (?:models?|designs?), (\d+) (?:aluminium )?(?:pieces?|parts?)\b(?! of each)", text)]
    found += [(m[0], m[2], m[1]) for m in re.finditer(r"(\d+) aluminium parts \((\d+) models\)", text)]
    for words, a, b in found:
        if (int(a), int(b)) != (models, pieces):
            problem(page, n, f"'{words}' is written, the table has {models} models and {pieces} pieces")
    for m in re.finditer(r"(?<![\d$])([2-9]) (?:pieces of|for) ((?:(?:[A-Z]{2}-)?[A-Z]?\d+[A-Zb]?(?:, | and )?)+)", text):
        table = {ref for ref, q in p.quantity[z].items() if q == int(m[1])}
        if set(re.split(r", | and ", m[2])) != table:
            problem(page, n, f"'{m[0]}' is written, the table says {m[1]} for {', '.join(sorted(table)) or 'nothing'}")


def money(p):
    """prices of the mount: the sums written in the text, against the column Each. Rounded to a dollar or two"""
    shop, home, before = "mount/order/4-shopping.md", ("mount/order/README.md", "README.md"), "mount/order/{}.md"
    low = high = rest = 0
    for z in ("1-machining", "2-printing", "3-boards"):
        price = p.count[z][2]
        rest += price
        for f in (before.format(z), *home):
            if not re.search(rf"\${price:g}(?!\.?\d)", read(f)):
                problem(f, 0, f"the price ${price:g} of the table of {z} is not written here")
    for part in re.split(r"(?m)^## ", read(shop))[1:]:
        title, sure, unsure = part.split("\n")[0], 0, 0
        for name, *_, need, _, _, price, _ in [r for r in p.shopping if f"<!-- csv: {r[0]} -->" in part and not r[0].startswith("Option")]:
            cost = int(need) * (to_number(price) or 0)
            sure, unsure = (sure, unsure + cost) if price.startswith("<") else (sure + cost, unsure)
        for words, sum_ in (("About", sure), ("at most", unsure)):
            m = re.search(words + r" \$(\d+)", part)
            if sum_ and not (m and abs(int(m[1]) - sum_) <= 1):
                problem(shop, 0, f"{title}: '{words} ${sum_:.0f}' is expected, the table adds up to it")
        low, high = low + sure, high + sure + unsure
    for f in (shop, *home):
        for m in re.finditer(r"\$(\d+) to \$(\d+)", read(f)):
            a, b = min(((low, high), (low + rest, high + rest)), key=lambda x: abs(x[0] - int(m[1])))
            if abs(a - int(m[1])) > 3 or abs(b - int(m[2])) > 3:
                problem(f, 0, f"'{m[0]}' is written, the tables give ${a:.0f} to ${b:.0f}")


# ---- checks of the pages

def without_code(text):
    return re.sub(r"(?ms)^(```|~~~).*?^\1[^\n]*", lambda m: "\n" * m[0].count("\n"), text)


def anchors(page, cache={}):
    if page not in cache:
        text = without_code(read(page))
        found, number = set(re.findall(r'(?:id|name)="([^"]+)"', text)), Counter()
        for title in re.findall(r"(?m)^#{1,6}\s+(.*?)\s*#*$", text):
            title = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", re.sub(r"<[^>]+>", "", title)).replace("`", "").replace("*", "")
            a = re.sub(r"[^\w\- ]", "", title.strip().lower()).replace(" ", "-")
            found.add(a + (f"-{number[a]}" if number[a] else ""))
            number[a] += 1
        cache[page] = found
    return cache[page]


def links():
    total = 0
    for page in PAGES:
        for n, line in enumerate(without_code(read(page)).split("\n"), 1):
            found = re.findall(r"\]\((<[^>]*>|[^)\s]+)(?:\s+\"[^\"]*\")?\)", line) + re.findall(r'(?:src|href)="([^"]*)"', line) + re.findall(r"^\s*\[[^\]]+\]:\s*(\S+)", line)
            for link in found:
                link = link.strip("<>")
                if re.match(r"[a-z]+:|//", link) or not link:
                    continue
                total += 1
                file, _, anchor = link.partition("#")
                target = link_target(page, file) if file else page
                if not os.path.exists(path(target)):
                    problem(page, n, f"dead link: {link}")
                elif anchor and target.endswith(".md") and urllib.parse.unquote(anchor).lower() not in anchors(target):
                    problem(page, n, f"no such section: {link}")
    return total


def sentences():
    """the safety sentences are the same everywhere, and no page of an upgrade hides that nobody has built it"""
    texts = defaultdict(dict)
    for page in PAGES:
        body = read(page)
        for m in re.finditer(r"<!--\s*same:\s*([\w-]+)\s*-->((?:[ \t>]*\n)*[^\n]*)", body):
            if not page.endswith(".fr.md"):
                text = plain(re.sub(r"^[\s>*-]*(?:\[!\w+\][\s>]*)?", "", m[2]))
                texts[m[1]].setdefault(text, []).append(page)
        if page.startswith("upgrades/") and not any(x in page for x in INNER) and not re.search(r"<!--\s*same:\s*untested", body[:2500]):
            problem(page, 0, "the sentence 'untested' is missing at the top of the page")
    for mark, found in texts.items():
        if len(found) > 1:
            best = max(found, key=lambda t: len(found[t]))
            for text, pages in found.items():
                if text != best:
                    problem(pages[0], 0, f"the sentence '{mark}' is not the same as on the other pages: {text[:90]}")


def french():
    for f in FILES:
        if ".fr." in f and f not in FRENCH_PAGES and not f.startswith("archive/"):
            problem(f, 0, "French file outside the list of tools/make_downloads.py")


def quantities(p):
    """the parts of the steps of the assembly guide, in both languages, add up to the order pages"""
    for guide in ("mount/assembly.md", "mount/assembly.fr.md"):
        steps = Counter()
        for m in re.finditer(r"(?m)^\|\s*((?:[ABCES]|PCB)\d+b?)\s*\|[^|\n]*\|\s*(\d+)[^|\n]*\|", read(guide)):
            steps[m[1]] += int(m[2])
        for ref in sorted((set(p.need) | set(steps)) - {"-", "S21", "A05b"}):   # S21: "up to 4". A05b: in place of A05
            if ref.startswith("E") and ref not in steps:   # small parts that you solder before the steps
                continue
            if p.need.get(ref) != steps.get(ref):
                problem(guide, 0, f"{ref}: {steps[ref]} in the steps of this guide, {p.need.get(ref, 0)} on the order pages")
    sums = Counter()
    for shop, ref, _, n, what, *_ in p.shopping:
        if ref.startswith("S") and n.isdigit():
            sums["nuts" if "nut" in what.lower() else "washers" if "washer" in what.lower() else "screws"] += int(n)
    nuts, page = sums["nuts"] - p.need.get("S21", 0), "mount/order/4-shopping.md"
    line = next(iter(re.findall(r"(?m)^.*\d screws.*\d nuts.*\d washers.*$", read(page))), "")
    if not {sums["screws"], nuts, sums["nuts"], sums["washers"]} <= {int(x) for x in re.findall(r"\d+", line)}:
        problem(page, 0, f"the tables add up to {sums['screws']} screws, {sums['nuts']} nuts ({nuts} without S21) and {sums['washers']} washers, options included: these numbers must be on the page")


def main():
    global FILES, PAGES
    check = "--check" in sys.argv
    FILES = tracked()
    PAGES = [f for f in FILES if f.endswith(".md") and not f.startswith(SKIP)]
    downloads(check)
    FILES = tracked()
    n = links()
    sentences()
    french()
    for p in problems:
        print("PROBLEM ", p)
    print(f"{len(PAGES)} pages, {n} links, {len(problems)} problem{'s' * (len(problems) != 1)}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
