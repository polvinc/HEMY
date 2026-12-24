"""HEMY v2.4 alt/az base: the latitude scale on paper, at 1:1, as PDF and SVG (A4). Standard library only.

    python3 latitude_scale.py [folder]      # writes v2.4-latitude-scale.pdf and .svg

The radii and the place of each latitude come from params.py (SCALE_R, scale_angle), like the plate P10 and the
pointer P11 of the model. The paper has the outline of the plate P10.
"""

import math
import sys
from pathlib import Path

import params as p

PAGE = 210.0, 297.0  # mm, A4. All coordinates in mm, x to the right, y DOWN
R0, R1 = p.SCALE_R
K = 72 / 25.4  # PDF points per mm


def at(centre, r, lat):
    """point at radius r in the direction of a latitude, seen from the west: the pole is on the left"""
    a = math.radians(p.scale_angle(lat))
    return centre[0] - r * math.cos(a), centre[1] - r * math.sin(a)


def arc(centre, r, a0, a1):
    """Bezier pieces of an arc from a0 to a1 (deg, on the page, clockwise), without its first point"""
    n = max(1, math.ceil(abs(a1 - a0) / 30))
    h = math.radians(a1 - a0) / n
    k = 4 / 3 * math.tan(h / 4) * r
    out = []
    for i in range(n):
        t0 = math.radians(a0) + i * h
        t1 = t0 + h
        x0, y0 = centre[0] + r * math.cos(t0), centre[1] + r * math.sin(t0)
        x1, y1 = centre[0] + r * math.cos(t1), centre[1] + r * math.sin(t1)
        out.append(
            ("C", x0 - k * math.sin(t0), y0 + k * math.cos(t0), x1 + k * math.sin(t1), y1 - k * math.cos(t1), x1, y1)
        )
    return out


class Page:
    """collects lines and text, writes them as SVG and as PDF"""

    def __init__(self, title="HEMY v2.4 latitude scale"):
        self.title = title
        self.svg, self.pdf = [], []

    def path(self, parts, width, fill=False, note=""):
        d = " ".join(q[0] + " ".join(f"{v:.4f}" for v in q[1:]) for q in parts)
        style = 'fill="black"' if fill else f'fill="none" stroke="black" stroke-width="{width}"'
        self.svg.append(f'<path d="{d}" {style}{note}/>')
        word = {"M": "m", "L": "l", "C": "c", "Z": "h"}
        points = lambda q: " ".join(f"{(PAGE[1] - v if i % 2 else v) * K:.4f}" for i, v in enumerate(q[1:]))
        d = " ".join(f"{points(q)} {word[q[0]]}" for q in parts)
        self.pdf.append(f"{width * K:.4f} w {d} {'f' if fill else 'S'}")

    def line(self, a, b, width=0.2, note=""):
        self.path([("M", *a), ("L", *b)], width, note=note)

    def circle(self, centre, r, width=0.2):
        self.path([("M", centre[0] + r, centre[1]), *arc(centre, r, 0, 360), ("Z",)], width)

    def text(self, x, y, words, size=3.4, turn=0.0):
        """size in mm, start of the base line at (x, y), turn clockwise in deg"""
        font = 'font-family="Helvetica, Arial, sans-serif"'
        safe = words.replace("&", "&amp;").replace("<", "&lt;")
        self.svg.append(
            f'<text transform="translate({x:.4f} {y:.4f}) rotate({turn:.4f})" font-size="{size}" {font}>{safe}</text>'
        )
        c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
        code = words.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
        self.pdf.append(
            f"BT /F1 {size * K:.3f} Tf {c:.6f} {-s:.6f} {s:.6f} {c:.6f} {x * K:.4f} {(PAGE[1] - y) * K:.4f} Tm ({code}) Tj ET"
        )

    def write_svg(self, path):
        w, h = PAGE
        head = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}mm" height="{h:g}mm" viewBox="0 0 {w:g} {h:g}">'
        body = [
            head,
            f"<title>{self.title}, print at 100 %</title>",
            '<rect width="100%" height="100%" fill="white"/>',
        ]
        path.write_text("\n".join([*body, *self.svg, "</svg>", ""]), encoding="utf-8")

    def write_pdf(self, path):
        stream = "\n".join(self.pdf).encode("cp1252")
        box = f"[0 0 {PAGE[0] * K:.3f} {PAGE[1] * K:.3f}]"
        objects = [
            b"<< /Type /Catalog /Pages 2 0 R /ViewerPreferences << /PrintScaling /None >> >>",
            b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
            f"<< /Type /Page /Parent 2 0 R /MediaBox {box} /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >>".encode(),
            f"<< /Length {len(stream)} >>\nstream\n".encode() + stream + b"\nendstream",
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>",
            f"<< /Title ({self.title}) >>".encode(),
        ]
        data, places = b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n", []
        for i, o in enumerate(objects, 1):
            places.append(len(data))
            data += f"{i} 0 obj\n".encode() + o + b"\nendobj\n"
        table = "".join(f"{q:010d} 00000 n \n" for q in places)
        size = len(objects) + 1
        data += f"xref\n0 {size}\n0000000000 65535 f \n{table}trailer\n<< /Size {size} /Root 1 0 R /Info 6 0 R >>\n".encode()
        path.write_bytes(data + f"startxref\n{data.rindex(b'xref')}\n%%EOF\n".encode())


def scale(page, c):
    """one scale. c = place of the pivot axis on the page"""
    lo, hi = p.LAT_MIN - 9, p.LAT_MAX + 9
    on_page = lambda lat: math.degrees(
        math.atan2(at(c, 1, lat)[1] - c[1], at(c, 1, lat)[0] - c[0])
    )  # clockwise from +x
    a, b, rm, half = on_page(lo), on_page(hi), (R0 + R1) / 2, (R1 - R0) / 2
    outline = [("M", *at(c, R1, lo)), *arc(c, R1, a, b), *arc(at(c, rm, hi), half, b, b + 180)]
    page.path([*outline, *arc(c, R0, b, a), *arc(at(c, rm, lo), half, a + 180, a + 360), ("Z",)], 0.1)
    for lat in range(int(p.LAT_MIN), int(p.LAT_MAX) + 1):
        length, width = (4.8, 0.28) if lat % 10 == 0 else (3.6, 0.2) if lat % 5 == 0 else (2.3, 0.12)
        page.line(at(c, R0, lat), at(c, R0 + length, lat), width, note=f' data-latitude="{lat}"')
        if lat % 10 == 0:
            size, turn = 3.4, on_page(lat) - 90
            x, y = at(c, R0 + 8.9, lat)
            shift = 0.556 * size  # half the width of two figures
            page.text(
                x - shift * math.cos(math.radians(turn)), y - shift * math.sin(math.radians(turn)), str(lat), size, turn
            )


def write(folder):
    q = Page()
    q.text(15, 20, "HEMY v2.4 – latitude scale / échelle de latitude", 5.6)
    q.text(
        15,
        27,
        "Designed and calculated only, never built or tested. / Conçue et calculée seulement, jamais construite ni essayée.",
        3.2,
    )
    q.text(15, 31.5, "A qualified person must check the base before anybody makes or uses it.", 3.2)
    q.text(15, 36, "Une personne qualifiée doit contrôler la base avant toute fabrication ou utilisation.", 3.2)
    q.line((15, 47), (115, 47), 0.25)
    for i in range(11):
        q.line((15 + 10 * i, 47 - (3 if i % 5 == 0 else 2)), (15 + 10 * i, 47), 0.2)
    q.text(119, 45, "Print at 100 %. This line must be 100 mm long.")
    q.text(119, 50, "Imprimer à 100 %. Ce trait doit mesurer 100 mm.")
    for x in (42, 105, 168):
        scale(q, (x, 43))
    q.text(
        15,
        85,
        "Three equal scales. Cut one out along the outer line. / Trois échelles identiques. En découper une sur le trait extérieur.",
        3.2,
    )

    # where it goes, 1:1, seen from the west
    c = (62, 122)
    q.text(15, 95, "Where it goes, 1:1, seen from the west / Sa place, 1:1, vue de l'ouest", 4.2)
    scale(q, c)
    q.circle(c, p.REC_OUT[0] / 2)
    q.circle(c, p.PIV_SCREW[1] / 2)
    q.line((c[0] - 4, c[1]), (c[0] + 4, c[1]), 0.12)
    q.line((c[0], c[1] - 4), (c[0], c[1] + 4), 0.12)
    foot = c[1] + p.Z_P - p.Z_AZ1  # top of the azimuth plate
    q.line((c[0] - 45, foot), (c[0] + 45, foot), 0.35)
    # the pointer P11: its tip reaches 0.8 mm over the inner edge of the scale
    aside = lambda r, mm: at(c, r, 48 + math.degrees(math.asin(mm / r)))
    corners = [at(c, R0 + 0.8, 48), aside(R0 - 2, 2.2), aside(13, 2.6), aside(13, -2.6), aside(R0 - 2, -2.2)]
    q.path([("M", *corners[0]), *(("L", *k) for k in corners[1:]), ("Z",)], 0.2)
    q.text(c[0] - 46, c[1] - 9, "pole / pôle", 3.2)
    q.text(c[0] + 20, c[1] - 9, "equator / équateur", 3.2)
    q.text(c[0] - 45, foot + 5, "top of the azimuth plate B02 / dessus de la plaque d'azimut B02", 3.2)
    x, y = 112, 104
    for words in (
        "Large circle: round recess of the west cheek, 36.6 mm.",
        "Small circle: head of the pivot screw.",
        "The pointer is drawn at 48°.",
        "",
        "Grand cercle : lamage rond de la joue ouest, 36,6 mm.",
        "Petit cercle : tête de la vis du pivot.",
        "L'aiguille est dessinée à 48°.",
    ):
        q.text(x, y, words, 3.2)
        y += 5

    y = 178
    for words in (
        "1. Print this sheet at 100 %. Check the 100 mm line with a ruler.",
        "2. Cut out one scale. Glue it on the printed plate P10: both have the same outline.",
        "3. Stick the plate on the outside of the west cheek with double tape: 2 mm above the azimuth plate, and 3.7 mm from",
        "    the round recess all along. The middle (42.5°) is then straight below the pivot, and 20 is on the equator side.",
        "4. Turn the altitude wheel down to the low stop (19.7°). Turn the pointer P11 on its screw head until it stands just before",
        "    the 20 line. It turns with the cradle from now on.",
        "This scale is for the first setting only, to about 1° (estimate). The polar alignment does the rest.",
        "",
        "1. Imprimer cette feuille à 100 %. Vérifier le trait de 100 mm avec un réglet.",
        "2. Découper une échelle. La coller sur la plaque imprimée P10 : les deux ont le même contour.",
        "3. Fixer la plaque sur l'extérieur de la joue ouest avec du ruban double face : à 2 mm au-dessus de la plaque d'azimut,",
        "    et à 3,7 mm du lamage rond sur toute la longueur. Le milieu (42,5°) est alors juste sous le pivot, et le 20 est côté équateur.",
        "4. Descendre avec le volant d'altitude jusqu'à la butée basse (19,7°). Tourner l'aiguille P11 sur la tête de sa vis pour qu'elle soit",
        "    juste avant le trait 20. Elle tourne ensuite avec le berceau.",
        "Cette échelle sert seulement au premier réglage, à 1° près environ (estimation). La mise en station fait le reste.",
    ):
        q.text(19 if words.startswith(" ") else 15, y, words.strip(), 3.2)
        y += 5.2
    for kind, save in (("svg", q.write_svg), ("pdf", q.write_pdf)):
        save(Path(folder) / f"v2.4-latitude-scale.{kind}")
        print(f"written v2.4-latitude-scale.{kind}")


if __name__ == "__main__":
    write(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[3] / "docs/kits/pictures")
