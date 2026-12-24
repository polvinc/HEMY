"""HEMY v2.4 alt/az base: the cutting pattern of the PTFE sheet H03 on paper, at 1:1, as PDF and SVG (A4).

    python sliding_sheet.py [folder]      # writes v2.4-sliding-sheet.pdf and .svg

The outline is read from model.film(), the same shape as the STEP file "Sliding sheet (cutting pattern)".
"""

import math
import sys
from pathlib import Path

import build123d as bd

import model
from latitude_scale import Page, arc

MIDDLE = 105.0, 150.0  # axis of the azimuth on the page, mm


def on_page(v):
    """seen from above: X to the east (right), Y to the north (up)"""
    return MIDDLE[0] + v.X, MIDDLE[1] - v.Y


def outline(page, wire, width):
    edges = wire.order_edges()
    parts = [("M", *on_page(edges[0] @ 0))]
    for i, e in enumerate(edges):
        a, b = e @ 0, e @ 1
        last = parts[-1][-2:]
        if math.dist(last, on_page(a)) > math.dist(last, on_page(b)) and not e.is_closed:
            a, b = b, a
        if e.geom_type == bd.GeomType.LINE:
            parts.append(("L", *on_page(b)))
            continue
        c, r = on_page(e.arc_center), e.radius
        turn = lambda v: math.degrees(math.atan2(on_page(v)[1] - c[1], on_page(v)[0] - c[0]))
        a0 = turn(a)
        if e.is_closed:
            parts += arc(c, r, a0, a0 + 360)
            continue
        there, middle = (turn(b) - a0) % 360, (turn(e @ 0.5) - a0) % 360
        parts += arc(c, r, a0, a0 + (there if middle < there else there - 360))
    page.path([*parts, ("Z",)], width)


def write(folder):
    q = Page("HEMY v2.4 cutting pattern of the PTFE sheet")
    q.text(15, 20, "HEMY v2.4 – PTFE sheet H03, cutting pattern / feuille de PTFE H03, gabarit de découpe", 4.6)
    for y, words in (
        (27, "Designed and calculated only, never built or tested. / Conçue et calculée seulement, jamais construite ni essayée."),
        (31.5, "A qualified person must check the base before anybody makes or uses it."),
        (36, "Une personne qualifiée doit contrôler la base avant toute fabrication ou utilisation."),
    ):
        q.text(15, y, words, 3.2)
    q.line((15, 47), (115, 47), 0.25)
    for i in range(11):
        q.line((15 + 10 * i, 47 - (3 if i % 5 == 0 else 2)), (15 + 10 * i, 47), 0.2)
    q.text(119, 45, "Print at 100 %. This line must be 100 mm long.")
    q.text(119, 50, "Imprimer à 100 %. Ce trait doit mesurer 100 mm.")

    top = model.film().faces().filter_by(bd.Axis.Z).sort_by(bd.Axis.Z)[-1]
    for wire in top.wires():
        outline(q, wire, 0.15)
    x, y = MIDDLE
    q.line((x - 4, y), (x + 4, y), 0.12)
    q.line((x, y - 4), (x, y + 4), 0.12)
    q.text(x - 14, y - 26, "north / nord", 3.2)
    q.text(x - 12, y + 30, "south / sud", 3.2)
    y = 222
    for words in (
        "1. Print this sheet at 100 %. Check the 100 mm line with a ruler.",
        "2. Tape the PTFE sheet (0.5 mm) on it. Cut along all the lines, on a soft board, with a new blade.",
        "3. No fold, no scratch, no grease, no glue. The large hole, 88 mm, stays empty.",
        "4. Lay the sheet dry on the tripod plate B01: its four small holes stand over the four arc slots.",
        "",
        "1. Imprimer cette feuille à 100 %. Vérifier le trait de 100 mm avec un réglet.",
        "2. Fixer la feuille de PTFE (0,5 mm) dessus avec du ruban. Couper sur tous les traits, sur une planche tendre, lame neuve.",
        "3. Pas de pli, pas de rayure, pas de graisse, pas de colle. Le grand trou, 88 mm, reste vide.",
        "4. Poser la feuille à sec sur la plaque de trépied B01 : ses quatre petits trous sont au-dessus des quatre lumières en arc.",
    ):
        q.text(15, y, words, 3.2)
        y += 5.2
    for kind, save in (("svg", q.write_svg), ("pdf", q.write_pdf)):
        save(Path(folder) / f"v2.4-sliding-sheet.{kind}")
        print(f"written v2.4-sliding-sheet.{kind}")


if __name__ == "__main__":
    write(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[3] / "docs/kits/pictures")
