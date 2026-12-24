"""Drawings of the v2.5 guide: H1 and J1, and the test of the two flags. Run: python3 drawings.py"""
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../docs/kits/pictures/")
INK, GREY, PCB, GOLD = "#1d2733", "#6b7785", "#2f7d4f", "#d9b44a"
BLACK, RED, YELLOW, BLUE = "#222222", "#d0342c", "#e6b800", "#2f6fb5"

T = {
 "en": dict(h1="Main board: pads H1, seen from the side of the parts, motor terminals on the left",
            j1="Sensor board, seen from the side of the parts (24 × 8.6 mm)", mot1="MOT1 = RA motor", mot2="MOT2 = DEC motor",
            sq="pin 1 = the only square pad", u13="U13 (USB) is just below: not here", ra="RA cable", dec="DEC cable", gnd="ground", out="signal", free="stays free", cut="not used: cut it",
            tail="solder tails: test here", pulley="this edge next to the pulley", led="red LED", up="the cable leaves this way", screw="screw M2", sensor="sensor: slot towards the axis",
            title="Test of the flags. The mount is seen from behind, from the side of its base", ralab="RA: turn the mount", declab="DEC, seen from above: turn the front of the saddle", right="to the right", left="to the left",
            on="LED on", off="LED off", cmd="answer to :hD#", front="front", first="RA is the first figure", second="DEC is the second figure"),
 "fr": dict(h1="Carte mère : pastilles H1, vues du côté des composants, bornes des moteurs à gauche",
            j1="Carte capteur, vue du côté des composants (24 × 8,6 mm)", mot1="MOT1 = moteur AD", mot2="MOT2 = moteur DEC",
            sq="broche 1 = la seule pastille carrée", u13="U13 (USB) est juste dessous : pas ici", ra="Câble AD", dec="Câble DEC", gnd="masse", out="signal", free="reste libre", cut="inutilisé : à couper",
            tail="queues de soudure : tester ici", pulley="ce bord du côté de la poulie", led="LED rouge", up="le câble part de ce côté", screw="vis M2", sensor="capteur : fente vers l'axe",
            title="Contrôle des drapeaux. La monture est vue de derrière, du côté de son pied", ralab="AD : tournez la monture", declab="DEC, vu de dessus : tournez l'avant de la platine", right="vers la droite", left="vers la gauche",
            on="LED allumée", off="LED éteinte", cmd="réponse à :hD#", front="avant", first="AD est le premier chiffre", second="DEC est le second chiffre"),
}


def text(x, y, s, size=15, anchor="start", color=INK, bold=False):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{color}"{" font-weight=\"bold\"" if bold else ""}>{s}</text>'


def line(x0, y0, x1, y1, color=GREY, w=1.5, end=""):
    return f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{color}" stroke-width="{w}"{end}/>'


def rect(x, y, w, h, fill, stroke="none", rx=0, sw=1.5):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def circle(x, y, r, fill, stroke="none", sw=1.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def save(name, w, h, body, alt):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Helvetica, Arial, sans-serif" role="img">'
            f'<title>{alt}</title><defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker></defs>')
    open(os.path.join(OUT, name), "w").write(head + rect(0, 0, w, h, "#ffffff") + "\n".join(body) + "</svg>\n")


def wiring(t, name):
    b = [text(24, 34, t["h1"], 17, bold=True)]
    b.append(rect(330, 56, 360, 350, "#eef4ef", PCB, 6))
    b += [rect(346, 70, 60, 104, "#dfe5ea", GREY, 4), text(414, 92, t["mot1"], 14), rect(346, 290, 60, 104, "#dfe5ea", GREY, 4), text(414, 384, t["mot2"], 14)]
    # H1: left column 2 4 6 8 (x = -4.76), right column 1 3 5 7 (x = -3.49); pin 1 at the bottom right
    use = {1: (BLACK, "gnd"), 2: (BLACK, "gnd"), 3: (YELLOW, "out"), 4: (YELLOW, "out"), 5: (None, "free"), 6: (None, "free"), 7: (RED, None), 8: (RED, None)}
    for n in range(1, 9):
        right = n % 2; x = 545 if right else 475; y = 352 - 45 * ((n - 1) // 2) - 30
        color, label = use[n]; label = t[label] if label else "5 V"
        b.append(rect(x - 14, y - 14, 28, 28, GOLD, INK) if n == 1 else circle(x, y, 14, GOLD, INK))
        b += [circle(x, y, 6, "#ffffff", INK, 1), text(x + (21 if right else -21), y - 9, n, 13, "start" if right else "end", GREY)]
        end = 720 if right else 300
        if color: b += [line(x + (7 if right else -7), y, end, y, color, 5), text(end + (10 if right else -10), y + 5, label, 15, "start" if right else "end")]
        else: b.append(text(x + (24 if right else -24), y + 8, label, 12, "start" if right else "end", GREY))
    b += [text(730, 160, t["ra"], 17, bold=True), text(290, 160, t["dec"], 17, "end", bold=True)]
    b += [line(545, 338, 600, 356, INK, 1.2), text(604, 362, "1", 13), text(700, 362, t["sq"], 14), line(616, 358, 694, 358, INK, 1), text(510, 428, t["u13"], 14, "middle", GREY)]
    # sensor board: u to the right, v up, 24 x 8.6 mm
    k, ox, oy = 30, 130, 800
    X, Y = (lambda u: ox + k * u), (lambda v: oy - k * v)
    b += [text(24, 482, t["j1"], 17, bold=True), rect(X(0), Y(8.6), 24 * k, 8.6 * k, PCB, INK, 3)]
    for u in (1.6, 14.3): b.append(circle(X(u), Y(5.6), 1.1 * k, "#ffffff", INK))
    b += [text(X(1.6), Y(5.6) + 5, "M2", 13, "middle"), text(X(14.3), Y(5.6) + 5, "M2", 13, "middle")]
    b += [rect(X(8), Y(5.95), 4 * k, 5.5 * k, "#2b2f35", INK, 3), rect(X(8), Y(4.7), 4 * k, 3 * k, "#4a5058")]
    b += [rect(X(0.8), Y(1.35), 1.6 * k, 0.8 * k, RED, "#ffffff"), text(X(0.8), Y(1.65), t["led"], 13, color="#ffffff")]
    b += [rect(X(17), Y(5.6), 6 * k, 3.9 * k, "#f1efe8", INK, 2), text(X(20), Y(3.4), "J1", 15, "middle")]
    for n in range(1, 5):
        u = 22.5 - n; b += [rect(X(u) - 8, Y(1.7), 16, 1.1 * k, "#d8dde2", INK, 1, 1), text(X(u), Y(1.9), n, 14, "middle")]
        color = {1: BLACK, 2: RED, 3: BLUE, 4: YELLOW}[n]
        b.append(line(X(u), Y(5.7), X(u), Y(9.6), color, 5))
    b += [text(X(23.6), Y(9.1), t["up"], 14)]
    b += [text(X(10), Y(9.0), t["sensor"], 14, "middle"), line(X(10), Y(8.85), X(10), Y(6.05), INK, 1.2, ' marker-end="url(#a)"')]
    b += [text(X(8), oy + 40, "▼ " + t["pulley"] + " ▼", 15, "middle", bold=True), line(X(20), oy + 26, X(20), Y(0.4), INK, 1.2, ' marker-end="url(#a)"'), text(X(20), oy + 42, t["tail"], 14, "middle")]
    rows = [("1", t["gnd"], BLACK), ("2", "5 V", RED), ("3", t["cut"], BLUE), ("4", t["out"], YELLOW)]
    for i, (n, s, c) in enumerate(rows): b += [rect(875, 590 + 34 * i, 26, 16, c), text(912, 604 + 34 * i, f"{n}  {s}", 15)]
    save(name, 1080, 860, b, t["h1"])


def flags(t, name):
    import math
    b = [text(24, 34, t["title"], 17, bold=True)]
    for row, (lab, dec) in enumerate(((t["ralab"], False), (t["declab"], True))):
        y0 = 70 + 290 * row
        b.append(text(24, y0 + 12, lab, 16, bold=True))
        for col, (side, a) in enumerate(((t["right"], 30), (t["left"], -30))):
            cx, cy = 230 + 480 * col, y0 + 165
            r = math.radians(a); p = lambda u, v: (cx + u * math.cos(r) - v * math.sin(r), cy + u * math.sin(r) + v * math.cos(r))
            poly = lambda pts, fill: f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in (p(*q) for q in pts))}" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>'
            b.append(f'<line x1="{cx}" y1="{cy - 118}" x2="{cx}" y2="{cy + 70}" stroke="{GREY}" stroke-dasharray="5 5"/>')
            if not dec:
                b += [poly([(-52, -40), (52, -40), (52, 45), (-52, 45)], "#c9d3dc"), poly([(-30, -62), (30, -62), (30, -40), (-30, -40)], "#8b1e2d"), circle(cx, cy, 24, "#eef1f4", INK)]
            else:
                b += [circle(cx, cy, 44, "#c9d3dc", INK), poly([(-17, -80), (17, -80), (17, 60), (-17, 60)], "#8b1e2d"), poly([(-17, -80), (0, -104), (17, -80)], "#8b1e2d")]
                x, y = p(0, -116); b.append(text(x + (8 if a > 0 else -8), y, t["front"], 13, "start" if a > 0 else "end", GREY))
            on = a < 0
            b += [text(cx + 120, cy - 40, side, 15), circle(cx + 134, cy - 8, 12, RED if on else "#ffffff", INK), text(cx + 156, cy - 3, t["on"] if on else t["off"], 15, bold=True)]
            v = 1 if on else 0
            b.append(text(cx + 122, cy + 30, f":hD#  →  {f'–,{v}' if dec else f'{v},–'}", 15))
        b.append(text(24, y0 + 36, t["second"] if dec else t["first"], 13, color=GREY))
    save(name, 1000, 640, b, t["title"])


for lang, suffix in (("en", ""), ("fr", ".fr")):
    wiring(T[lang], f"v2.5-wiring{suffix}.svg"); flags(T[lang], f"v2.5-flags{suffix}.svg")
print("4 drawings written")
