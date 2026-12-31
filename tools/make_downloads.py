#!/usr/bin/env python3
"""Makes the files of every "downloads" folder from the tables of the order pages, and checks the pages.

    python3 tools/make_downloads.py            writes the zips and the shopping list
    python3 tools/make_downloads.py --check    writes nothing, prints what is wrong and stops with an error

The check covers: the links; the files (right part, right kind); the numbers of models and pieces, the prices and the
sums written in the text; the quantities of the assembly guide; the safety sentences; the French pages beside the English ones.

Python 3 only, nothing to install. The tables of the order pages are the only source: to change a quantity,
a material or a file, change the page, run this script, then commit the page and the zips together.

A zip for a supplier holds only the files to upload, all together, without folders and without a text file. Their
names follow the rules of the web shops (JLC3DP, JLCCNC and JLCPCB, read in December 2026): letters, digits and "_",
less than 50 characters, and the same name for a STEP file and its drawing. For a part, the quantity is in the name, and the
material if the table gives one only. A board has <Ref>_Gerber, <Ref>_Parts and <Ref>_Positions.
For printed parts there are two zips: STEP for a printing service, STL for your own printer.

The zip "5-baskets" holds one list for each shop and for 1, 2 and 5 sets: article number and quantity, ready for the import page of DigiKey
and LCSC. For HEMY v2.1 also with the Polar Base: an article of both lists is then one line. See BASKETS and baskets().

Marks in the pages (invisible for the reader):
    <!-- zip: 1-machining -->              the table below goes into the zip "1-machining"
    <!-- links: 1-machining -->            the same table, but in no zip: options, trials, "choose one". The reader takes the link
    <!-- text: 1-machining -->             the text for the supplier, checked against the table. 500 characters at most
    <!-- remarks: 1-machining -->          the same, as a table with one row for each part: Ref, then the text to copy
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
import zlib
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = (2026, 1, 1, 0, 0, 0)  # the same date in every zip: a second run gives the same files

# folder of the product: name of its files
PRODUCTS = {
    "hemy-v2.0": "HEMY-v2.0",
    "upgrades/power": "HEMY-Power-kit_NOT-TESTED",
    "upgrades/saddle": "HEMY-Saddle-kit_NOT-TESTED",
    "upgrades/homing": "HEMY-Homing-kit_NOT-TESTED",
    "polar-base": "HEMY-Polar-Base",
    "hemy-v2.1": "HEMY-v2.1",
}
FIRMWARE = ("firmware/OnStepX", "firmware/SmartWebServer")
# label of a file in the column Files: end of its name, words of which one must be in its name
KINDS = {
    "STEP": (".step",), "STL": (".stl",), "drawing": (".pdf",), "PDF": (".pdf",), "gerber": (".zip", "gerber"),
    "parts": ((".xlsx", ".csv"), "bom", "parts"), "positions": ((".xlsx", ".csv"), "pickandplace", "pos"),
}
BOARD_FILES = {"gerber": "Gerber", "parts": "Parts", "positions": "Positions"}
BOARD_FOLDERS = {"SB-power": "power", "PW-fuse": "fuse", "PW-inlet": "inlet-fuse", "PW-IN1": "in1-plug", "SD-12V": "saddle12v", "SD-USB": "saddleusb", "SD-link": "linkboard", "SB-link": "linkboard", "HM-sensor": "homesensor"}
LONGEST = 49   # characters in the name of a file, its end included. JLC3DP: "less than 50"
REMARK = 500   # characters in the box for a remark, one box for each part, at JLC3DP and JLCCNC

# part files that are on no order page, on purpose
# shops with a list in the zip "5-baskets": article number read in the link, first line of the file. The links of Bricovis end with #article
BASKETS = {
    "DigiKey": (r"keywords=([^&#]+)$", "DigiKey or Manufacturer Part Number,Quantity"), "LCSC": (r"/(C\d+)\.html", "LCSC Part Number,Quantity"),
    "Bricovis": (r"#(.+)$", "Article,Quantity,What,Link"), "123roulement": (r"/([^/]+)$", "Article,Quantity,What,Link"),
}
SETS = (1, 2, 5)
ONE_IS_ENOUGH = re.compile(r"^(LOC|TIGE)")      # threadlocker, threaded rod of 1 m: one is enough for five mounts
NOT_ORDERED = re.compile(r"complete|swept volume|without text|home-made|cutting pattern|A13 |PW-12 ")
SKIP = ("firmware/OnStepX/", "firmware/SmartWebServer/", "engineering/kstars-patches/", "archive/french-guides")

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


def file_name(ref, name, qty, stuff):
    """a name that every web shop accepts. Too long: without the words after a comma or in brackets.
    The material: the first choice, up to the comma. "PETG or ASA" is not a choice yet: no material in the name"""
    stuff = stuff.split(",")[0]
    if " or " in stuff:
        stuff = ""
    for part in (name, re.split(r",| \(", name)[0]):
        text = re.sub(r"[^A-Za-z0-9]+", "_", f"{ref} {part} QTY{qty} {stuff}").strip("_")
        if len(text) + len(".step") <= LONGEST:
            break
    return text


def link_target(page, link):
    link = urllib.parse.unquote(re.sub(r"[?#].*$", "", link))
    return os.path.normpath(os.path.join(os.path.dirname(page), link))


def tables(page):
    """every marked table of a page: (kind, name, [(line, row)])"""
    mark, head, rows, out = None, None, [], []
    for n, line in enumerate(read(page).split("\n") + [""], 1):
        m = re.match(r"\s*<!--\s*(zip|links|remarks|csv):\s*(.*?)\s*-->\s*$", line)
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


def supplier_texts(page):
    """(table, text) for each block of text to paste"""
    return re.findall(r"<!--\s*text:\s*(\S+)\s*-->\s*```\w*\n(.*?)\n```", read(page), re.S)


def to_number(text):
    m = re.search(r"\$\s*(\d+(?:\.\d+)?)", text)
    return float(m[1]) if m else None


class Product:
    def __init__(self, folder):
        self.folder, self.name = folder, PRODUCTS[folder]
        self.zips = defaultdict(dict)     # end of the name of a zip -> {name in the zip: bytes}
        self.texts = defaultdict(list)
        self.count = defaultdict(lambda: [0, 0, 0.0])   # table -> models, pieces, dollars. Tables "links" are not counted
        self.quantity = defaultdict(dict)               # table -> {Ref: quantity}, the same models as in the count
        self.need = {}                                  # Ref -> quantity for one mount, zips and shops, options too
        self.shopping = []
        self.used = set()
        seen, remarks = defaultdict(set), defaultdict(list)
        for page in [f for f in FILES if f.startswith(folder + "/") and f.endswith(".md") and not f.endswith(".fr.md") and not f.startswith(SKIP)]:
            for kind, where, rows in tables(page):
                if kind == "csv":
                    self.shop(page, where, rows)
                elif kind == "remarks":
                    for n, row in rows:
                        ref, *text = row.values()
                        if not plain(" ".join(text)):
                            problem(page, n, f"{plain(ref)}: the remark is empty")
                        remarks[where].append(plain(ref))
                        self.text(page, n, where, plain(" ".join(text)))
                else:
                    for n, row in rows:
                        self.part(page, n, where, kind == "zip", row, seen[where, kind])
            for where, text in supplier_texts(page):
                self.text(page, 0, where, text)
        for z, refs in remarks.items():
            if sorted(refs) != sorted(self.quantity[z]):
                problem(folder, 0, f"the remarks {z} must have one row for each part of the table, and no other: {', '.join(sorted(set(refs) ^ set(self.quantity[z])))}")
        for z in list(self.count):
            if not self.texts[z]:
                problem(folder, 0, f"no text for the shop: '<!-- text: {z} -->', then a block of text, is on no page")

    def text(self, page, n, z, text):
        self.texts[z].append(text)
        if len(text) > REMARK:
            problem(page, n, f"this text for {z} has {len(text)} characters. The box of the web shop takes {REMARK}: {text[:50]}...")

    def part(self, page, n, z, zipped, row, seen):
        ref, qty, name = plain(row.get("Ref", "")), plain(row.get("Qty", "")), plain(row.get("Part", row.get("Board", "")))
        board = "Settings" in row
        stuff = plain(row.get("Settings" if board else "Material", ""))
        if not (ref and name and "Files" in row):
            return problem(page, n, "a row for a zip needs Ref, Qty, Part (or Board), Material (or Settings) and Files")
        if not re.fullmatch(r"[1-9]\d*", qty):
            return problem(page, n, f"{ref}: the quantity '{qty}' is not a whole number")
        if zipped and ref in seen:
            problem(page, n, f"{ref} is twice in {z}")
        seen.add(ref)
        self.rules(page, n, ref)
        links = re.findall(r"\[([^\]]+)\]\(([^)]+)\)", row["Files"])
        if board:
            self.whole_board(page, n, ref, links, "bare board" in " ".join(row.values()).lower())
        if not links:
            problem(page, n, f"{ref}: no file")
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
            if len(os.path.basename(source)) > LONGEST or not re.fullmatch(r"[A-Za-z0-9 ()_.-]+", os.path.basename(source)):
                problem(page, n, f"web shops refuse the name of this file: {LONGEST} characters at most, and only letters, digits, spaces and ( ) _ - . : {os.path.basename(source)}")
            if not zipped:
                continue
            base = re.sub(r"[^A-Za-z0-9]+", "_", ref) + "_" + BOARD_FILES[label] if label in BOARD_FILES else file_name(ref, name, qty, stuff)
            target = base + os.path.splitext(source)[1].lower()
            if len(target) > LONGEST:
                problem(page, n, f"{target} has more than {LONGEST} characters: shorten the name of the part or its material")
            with open(path(source), "rb") as f:
                data = f.read()
            content = self.zips[f"{z}_{label}" if "printing" in z else z]
            if content.get(target, data) != data:
                problem(page, n, f"two files would have the name {target}")
            content[target] = data
        self.need.setdefault(ref, int(qty))
        if zipped:
            self.quantity[z][ref] = int(qty)
            c = self.count[z]
            c[0] += 1
            c[1] += int(qty)
            c[2] += int(qty) * (to_number(row.get("Each", "")) or 0)

    def whole_board(self, page, n, ref, links, bare):
        """a gerber, and the parts and position files if the folder of the board holds them. Not for a bare board"""
        labels = {plain(label): link_target(page, link) for label, link in links}
        if "gerber" not in labels:
            return problem(page, n, f"{ref}: no gerber")
        folder = os.path.dirname(labels["gerber"])
        for label in () if bare else ("parts", "positions"):
            end, *words = KINDS[label]
            there = [f for f in FILES if os.path.dirname(f) == folder and f.lower().endswith(end) and any(w in os.path.basename(f).lower() for w in words)]
            if there and label not in labels:
                problem(page, n, f"{ref}: the file {there[0]} is not in this row")

    def right_file(self, page, n, ref, label, source):
        """the file is the one of this Ref, and it is what the label says"""
        name, (end, *words) = os.path.basename(source), KINDS[label]
        if not name.lower().endswith(end) or words and not any(w in name.lower() for w in words):
            problem(page, n, f"{ref}: the label says '{label}', the file is {name}")
        folder = os.path.basename(os.path.dirname(source))
        if label in ("STEP", "STL", "drawing") and not name.startswith(ref + " ") or label in BOARD_FILES and not (folder.startswith(ref + "-") or folder == BOARD_FOLDERS.get(ref)):
            problem(page, n, f"{ref}: this file is of another part: {source}")

    def rules(self, page, n, ref):
        kit = re.match(r"(PW|SD|QT|HM|PL|SB)\b", ref)
        if self.folder == "hemy-v2.0" and kit:
            problem(page, n, f"{ref} belongs to an upgrade: it must not be on an order page of the mount")
        if self.folder not in ("hemy-v2.0", "hemy-v2.1") and re.fullmatch(r"[AB]\d+b?", ref):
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

    def baskets(self, base=None):
        """one list for each shop and number of sets. base: the Polar Base, to order both at once. Options are left out"""
        out = {}
        for what, products in {self.name: (self,), **({f"{self.name}_and_{base.name[5:]}": (self, base)} if base else {})}.items():
            for shop, (number, head) in BASKETS.items():
                lines = {}
                for p in products:
                    for name, _, buy, need, text, _, _, link in p.shopping:
                        if name != shop or text.startswith("Option") or not (buy.isdigit() and need.isdigit()):
                            continue
                        found = re.search(number, link)
                        if not found:
                            problem(f"{p.folder}, {shop}", 0, f"{text}: no article number in the link {link}")
                            continue
                        at = lines.setdefault(urllib.parse.unquote(found[1]), [0, 0, text.split(":")[0].replace(" · M", ""), link])
                        at[0], at[1] = max(at[0], int(buy)), at[1] + int(need)
                for sets in SETS if lines else ():
                    f = io.StringIO(newline="")
                    w = csv.writer(f)
                    w.writerow(head.split(","))
                    for article, (buy, need, text, link) in lines.items():
                        n = buy if ONE_IS_ENOUGH.match(article) else max(buy, need * sets)
                        if shop == "LCSC" and n % buy:
                            n += buy - n % buy              # sold by 5, 10, 20...
                        w.writerow([article, n, text, link][:len(head.split(","))])
                    out[f"{what}_{sets}_set{'s' * (sets > 1)}/{shop}.csv"] = f.getvalue().encode("utf-8-sig" if "What" in head else "utf-8")
        return out

    def files(self, base=None):
        """name of each download: its content (bytes, or a table of files for a zip)"""
        out = {f"{self.name}_{z}.zip": content for z, content in sorted(self.zips.items())}
        if self.shopping:
            f = io.StringIO(newline="")
            csv.writer(f).writerows([["Shop", "Ref", "Buy", "Need", "What", "Select this", "Price each", "Link"], *self.shopping])
            out[f"{self.name}_4-shopping-list.csv"] = f.getvalue().encode("utf-8-sig")
        if self.folder in ("hemy-v2.1", "polar-base"):
            out[f"{self.name}_5-baskets.zip"] = self.baskets(base)
        if self.folder == "hemy-v2.0":
            out[f"{self.name}_5-firmware.zip"] = {f[len("firmware/"):]: open(path(f), "rb").read() for f in FILES if f.startswith(tuple(d + "/" for d in FIRMWARE)) and "/.git" not in f}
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
    try:
        with zipfile.ZipFile(target) as z:
            return sorted(z.namelist()) == sorted(content) and all(z.read(n) == content[n] for n in content)
    except (zipfile.BadZipFile, zlib.error, EOFError, NotImplementedError):  # a damaged zip
        return False


def downloads(check):
    used, base = set(), None
    for folder in PRODUCTS:            # the Polar Base comes before HEMY v2.1, which needs its lists
        p = Product(folder)
        used |= p.used
        made = p.files(base if folder == "hemy-v2.1" else None)
        base = p if folder == "polar-base" else base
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
        if folder == "hemy-v2.0":
            money(p)
            quantities(p)
    for f in FILES:
        if re.match(r"(hemy-v2\.\d|polar-base|upgrades/[\w-]+)/(step|stl|drawings)/", f) and f not in used and not NOT_ORDERED.search(f):
            problem(f, 0, "this file is on no order page")


def totals(folder, p):
    """the numbers written in the text must be the sums of the tables"""
    pages = [f for f in FILES if f.startswith(folder + "/") and f.endswith(("order.md", "buy.md"))]
    if folder == "hemy-v2.0":
        pages = [f for f in FILES if re.fullmatch(r"hemy-v2.0/order/[^/]+\.md", f)] + ["README.md"]
    for page in pages:
        for n, line in enumerate(read(page).split("\n"), 1):
            z = re.search(r"(\d-[a-z-]+)(?:_STEP|_STL)?\.(?:zip|md)", line) or re.search(r"/(\d-[a-z-]+)\.md$", page)
            if z and z[1] in p.count:
                numbers(page, n, line, p, z[1])
    for z, texts in p.texts.items():
        for text in texts:
            numbers(f"{folder}, text for the shop {z}", 0, text, p, z)


def numbers(page, n, text, p, z):
    """'12 models, 16 pieces' and '2 for A07 and A08' in a text about the zip z"""
    models, pieces, _ = p.count[z]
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
    shop, home, before = "hemy-v2.0/order/4-shopping.md", ("hemy-v2.0/order/README.md",), "hemy-v2.0/order/{}.md"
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
            text = plain(re.sub(r"^[\s>*-]*(?:\[!\w+\][\s>]*)?", "", m[2]))
            texts[m[1] + (" (French)" if page.endswith(".fr.md") else "")].setdefault(text, []).append(page)
        if re.fullmatch(r"(hemy-v2\.1|polar-base|upgrades(/(power|saddle|quiet|homing))?)/README\.(fr\.)?md", page) and not re.search(r"<!--\s*same:\s*state", body[:3500]):
            problem(page, 0, "the sentence 'state' (drawn, not built yet) is missing at the top of the page")
    for mark, found in texts.items():
        if len(found) > 1:
            best = max(found, key=lambda t: len(found[t]))
            for text, pages in found.items():
                if text != best:
                    problem(pages[0], 0, f"the sentence '{mark}' is not the same as on the other pages: {text[:90]}")


def french():
    """each French page stands beside its English page, and its buying tables hold the same parts in the same quantities"""
    def parts(page):
        return Counter((plain(c[0]), plain(c[1])) for c in (line.strip().strip("|").split("|") for line in read(page).split("\n") if line.startswith("|")) if len(c) > 2 and re.fullmatch(r"[A-Z]{1,3}-?\w*\d+\w*", plain(c[0])) and re.fullmatch(r"\d+", plain(c[1])))
    for f in FILES:
        if not f.endswith(".fr.md") or f.startswith("archive/"):
            continue
        other = f[:-6] + ".md"
        if not os.path.exists(path(other)):
            if not f.startswith("engineering/"):
                problem(f, 0, "no English page beside this French page")
        elif re.search(r"/(buy|order)\.fr\.md$", f) and parts(f) != parts(other):
            problem(f, 0, "not the same parts or quantities as the English page: " + ", ".join(sorted(f"{a} x{b}" for a, b in (parts(f) - parts(other)) + (parts(other) - parts(f)))[:12]))


def quantities(p):
    """the parts of the steps of the assembly guide, in both languages, add up to the order pages"""
    for guide in ("hemy-v2.0/assembly.md", "hemy-v2.0/assembly.fr.md"):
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
    nuts, page = sums["nuts"] - p.need.get("S21", 0), "hemy-v2.0/order/4-shopping.md"
    line = next(iter(re.findall(r"(?m)^.*\d screws.*\d nuts.*\d washers.*$", read(page))), "")
    if not {sums["screws"], nuts, sums["nuts"], sums["washers"]} <= {int(x) for x in re.findall(r"\d+", line)}:
        problem(page, 0, f"the tables add up to {sums['screws']} screws, {sums['nuts']} nuts ({nuts} without S21) and {sums['washers']} washers, options included: these numbers must be on the page")


def main():
    global FILES, PAGES
    unknown = [a for a in sys.argv[1:] if a != "--check"]
    if unknown:
        sys.exit(f"Unknown option {unknown[0]}. Nothing written. Use no option to write the files, or --check to write nothing.")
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
