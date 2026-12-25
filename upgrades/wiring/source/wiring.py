#!/usr/bin/env python3
"""HEMY wiring: one data table, its checks, and the drawings and pages made from it.

Every length, pin and rating of the drawings, of the cutting list, of the pin tables and of the
multimeter table comes from the table below, in both languages.
Only the curves of the four length drawings (SHAPES and CURVES, at the end of the table) were calculated
elsewhere. They do not follow when a length changes: the checks then refuse to write anything.
A text is either one string, or a pair (French, English).
Decimals are written with a dot here; the generator writes a comma in French.

  python3 upgrades/wiring/source/wiring.py          checks, then writes everything
  python3 upgrades/wiring/source/wiring.py --check  checks only

The checks also make every likely mistake on paper (a wire missing, two wires swapped, a wire on an
empty contact) and refuse a multimeter table that would not show it.
"""
import html
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))      # upgrades/wiring
ROOT = os.path.dirname(os.path.dirname(OUT))
PICS = os.path.join(OUT, "pictures")

TBC = ("à confirmer", "to be confirmed")

# ---------------------------------------------------------------- the one switch
# Sensor cables of the Homing kit: one more drawing and one more section of the page, and nothing else.
# False: they are not drawn and the page has no link to the Homing kit. True: only once upgrades/homing/README.md is published.
KIT_HOMING = True

# ---------------------------------------------------------------- configurations
# A = v2.0 alone, B = Power kit with the v2.0 saddle, C = Saddle kit without the Power kit, D = both kits
CONFIGS = {
    "A": ("Monture v2.0 seule", "v2.0 mount alone"),
    "B": ("Kit Alimentation avec la platine v2.0", "Power kit with the v2.0 saddle"),
    "C": ("Kit Platine sans le kit Alimentation", "Saddle kit without the Power kit"),
    "D": ("Kits Alimentation et Platine ensemble", "The Power and Saddle kits together"),
}

# Fuse ratings in A, per configuration
FUSES = {
    "F0": {"A": 5, "B": 15, "C": 5, "D": 15},
    "F1": {"A": 3, "B": 3, "C": 3, "D": 10},
    "F2": {"B": 5, "D": 5},
    "F3": {"B": 15, "D": 15},
}
JACK_FUSE = 5            # A, one soldered fuse for each jack of the new saddle: F4 for J3, F5 for J4
# Highest continuous current, in A
AMPS = {
    "saddle": {"A": 2.4, "B": 2.4, "C": 2.4, "D": 7.5},
    "mount": {"A": 3, "B": 3, "C": 3, "D": 3},
}


def total(cfg):
    return round(AMPS["saddle"][cfg] + AMPS["mount"][cfg], 1)


# ---------------------------------------------------------------- lengths to keep on the bench (mm)
# mark: middle of the tape. cut: end of the bare wire. Both are measured from the end of the tube, wires straight.
# tie: place of a zip tie, from the pad of the board or from the end of the tube. *_ok: lowest and highest accepted value.
# USB cable: tie, loop and up go to the upper long tie. below: from the middle of this tie down to the middle of the lower one.
BENCH = {
    "flange": dict(wires=(5, 6), cfg="BD", mark=40, mark_ok=(39, 41), cut=85, cut_ok=(84, 86), tape="white"),
    "saddle": dict(wires=(13, 14), cfg="D", mark=43, mark_ok=(42, 44), cut=85, cut_ok=(84, 86), tape="yellow"),
    "alone": dict(wires=(13, 14), cfg="C", mark=65, cut=110, tape="yellow"),
    "old": dict(wires=(35, 36), cfg="B", mark=47, cut=90, tape="yellow"),        # from the face of the DEC pulley: no tube
    "in": dict(wires=(7, 8), cfg="BD", tie=62, seen=37, cut=107, cut_ok=(104, 110)),
    "sad": dict(wires=(9, 10), cfg="BD", tie=59, seen=29, cut=92, cut_ok=(90, 93)),
    "in1": dict(wires=(11, 12), cfg="BD", cut=100),
    "usb": dict(wires=(15, 16, 17, 18, 19), cfg="CD", tie=24, loop=52, up=44, up_ok=(44, 45), below=6, below_ok=(5, 7), bare=10, cut=130),
}
TUBE = {"RA": dict(long=66.5, out=16.0, bore=13.2), "DEC": dict(long=66.0, out=16.4, bore=14.0)}
SLEEVE = 20              # the braided sleeve goes from 20 mm before to 20 mm after the end of a tube
DOOR = 60                # top plate open like a door, hinge on the saddle side: travel of its other edge with everything connected
LIFT = 60                # opening of the top plate, like a door, in the guides of the Power, Saddle and Homing kits
GAP = dict(pulley=3.4, plate=0.7, disc=3.1)      # smallest calculated distances


def span(v):
    """'84 à 86 mm', '84 to 86 mm'."""
    return "%d à %d mm" % v, "%d to %d mm" % v


def bench(fr, en):
    """A sentence in both languages, with the values of the table: %(flange.mark)s, %(flange.mark_ok)s."""
    v = [{}, {}]
    for k, d in BENCH.items():
        for a, x in d.items():
            for i in (0, 1):
                v[i]["%s.%s" % (k, a)] = span(x)[i] if a.endswith("_ok") else x
    return fr % v[0], en % v[1]


# Wire: AWG -> (section mm2, outside diameter mm or None, amperes with 105 degC insulation, amperes with 200 degC insulation).
# Amperes: 33 CFR 183.425, table 5. No value for 28 AWG in this table.
AWG = {
    14: (2.08, 3.5, 35, 45),
    16: (1.31, 3.0, 25, 35),
    18: (0.82, 2.3, 20, 25),
    28: (0.08, None, None, None),
}
INSULATION = 200         # degC: rating to ask for when you buy the silicone wire
# Number of wires that run together. Inside the mount, 8 wires pass at the foot of the guard (P5): the
# same number is taken everywhere inside. The supply cable has 2.
TOGETHER = {"supply": 2}


def allowed(w):
    """Amperes allowed in a wire with 105 and with 200 degC insulation. Same text, note 2, for the wires that run together."""
    n = TOGETHER.get(w["group"], 8)
    f = 1 if n < 3 else 0.7 if n == 3 else 0.6 if n < 7 else 0.5
    return tuple(v and v * f for v in AWG[w["awg"]][2:])


# ---------------------------------------------------------------- connectors
# id -> name, type, view, rating in A (None = not known), pins {pin: (printed name, signal, net)}
C = {}


def con(cid, name, kind, view, pins, rating=None, board=None):
    C[cid] = dict(name=name, kind=kind, view=view, pins=pins, rating=rating, board=board)


V_PIC = ("comme sur le plan de la carte : bornes des moteurs à gauche, interrupteur en bas à droite",
         "as on the map of the board: motor terminals on the left, power switch at the bottom right")
V_FACE = ("face où entre l'autre moitié", "face where the other half goes in")

con("bat", ("Batterie ou alimentation 12 V", "Battery or 12 V supply"), ("borne selon la batterie : à confirmer", "terminal of your battery: to be confirmed"), None,
    {"+": ("+", "+12 V", "BAT"), "-": ("−", ("masse", "ground"), "GND")})
con("f0", ("Porte-fusible F0", "F0 fuse holder"), ("en ligne, fusible MINI, fils 14 AWG", "in line, MINI fuse, 14 AWG wires"), None,
    {"1": ("1", ("côté batterie", "battery side"), "BAT"), "2": ("2", ("côté monture", "mount side"), "VIN")}, 20)
con("xt60c", ("Fiche du câble d'alimentation", "Supply cable plug"), ("XT60H-F, femelle : le côté sous tension", "XT60H-F, female: the live side"), V_FACE,
    {"+": (("bout carré", "square end"), "+12 V", "VIN"), "-": (("bout biseauté", "chamfered end"), ("masse", "ground"), "GND")}, 35)
con("xt60i", ("Prise de la bride", "Flange inlet"), ("XT60E1-M, mâle", "XT60E1-M, male"),
    ("de l'extérieur, monture au-dessus de la bride", "from outside, mount above the flange"),
    {"+": (("bout carré, vers le centre de la bride", "square end, towards the centre of the flange"), "+12 V", "VIN"), "-": (("bout biseauté, vers l'extérieur", "chamfered end, towards the outside"), ("masse", "ground"), "GND")}, 20)
con("f3b", ("Carte du fusible d'entrée F3", "Inlet fuse board F3"), ("trous de 2.0 mm, fils soudés", "2.0 mm holes, soldered wires"),
    ("côté des composants, marque IN en haut à gauche", "parts side, IN mark at the top left"),
    {"W1": ("IN", ("+ venant de la XT60", "+ from the XT60"), "VIN"), "F3.1": (("F3, gauche", "F3, left"), ("contact d'entrée", "input contact"), "VIN"),
     "F3.2": (("F3, droite", "F3, right"), ("contact de sortie", "output contact"), "VRAW"), "W2": ("OUT", ("+ vers le tube AD", "+ to the RA tube"), "VRAW")}, 30)
con("inf", ("ENTRÉE, moitié de la bride", "INPUT, flange half"), ("MR30-FB, femelle : le côté sous tension", "MR30-FB, female: the live side"), V_FACE,
    {"1": (("1, seul, après l'étranglement", "1, alone, beyond the groove"), "+12 V", "VRAW"), "2": (("2, au milieu", "2, in the middle"), ("vide", "empty"), None),
     "3": (("3, à l'autre bout", "3, at the other end"), ("masse", "ground"), "GND")}, 15)
con("inm", ("ENTRÉE, moitié de la carte à fusibles", "INPUT, fuse board half"), ("MR30-M, mâle", "MR30-M, male"), V_FACE,
    {"1": (("1, seul, après l'étranglement", "1, alone, beyond the groove"), "+12 V", "VRAW"), "2": (("2, au milieu", "2, in the middle"), ("vide", "empty"), None),
     "3": (("3, à l'autre bout", "3, at the other end"), ("masse", "ground"), "GND")}, 15)
con("fb", ("Carte à fusibles", "Fuse board"), ("trous de 2.0 mm (SADDLE, IN) et de 1.5 mm (IN1), fils soudés", "2.0 mm holes (SADDLE, IN) and 1.5 mm holes (IN1), soldered wires"),
    ("composants vers vous, fusibles en bas, les six pastilles sur le bord gauche", "parts towards you, fuses at the bottom, the six pads on the left edge"),
    {"SADDLE+": ("SADDLE +", ("+ de la platine, après F1", "+ of the saddle, after F1"), "VSAD"), "SADDLE-": ("SADDLE −", ("masse", "ground"), "GND"),
     "IN-": ("IN −", ("masse", "ground"), "GND"), "IN+": ("IN +", ("+ venant de la bride", "+ from the flange"), "VRAW"),
     "IN1-": ("IN1 −", ("masse", "ground"), "GND"), "IN1+": ("IN1 +", ("+ de la monture, après F2", "+ of the mount, after F2"), "VMNT"),
     "F1L": (("F1, gauche", "F1, left"), ("sortie vers SADDLE +", "output to SADDLE +"), "VSAD"), "F1R": (("F1, droite", "F1, right"), ("arrivée du courant", "power arrives here"), "VSTAR"),
     "F2L": (("F2, gauche", "F2, left"), ("sortie vers IN1 +", "output to IN1 +"), "VMNT"), "F2R": (("F2, droite", "F2, right"), ("arrivée du courant", "power arrives here"), "VSTAR")}, 20)
con("xtf", ("PLATINE, moitié alimentation", "SADDLE, supply half"), ("XT30U-F, femelle : le côté sous tension", "XT30U-F, female: the live side"), V_FACE,
    {"+": (("bout carré, + moulé", "square end, moulded +"), "+12 V", "VSAD"), "-": (("bout biseauté", "chamfered end"), ("masse", "ground"), "GND")}, 15)
con("xtm", ("PLATINE, moitié platine", "SADDLE, saddle half"), ("XT30U-M, mâle", "XT30U-M, male"), V_FACE,
    {"+": (("bout carré", "square end"), "+12 V", "VSAD"), "-": (("bout biseauté", "chamfered end"), ("masse", "ground"), "GND")}, 15)
con("plug", ("Fiche de IN1", "IN1 plug"), ("2 broches mâles nues, pas de 2.54 mm", "2 bare male pins, 2.54 mm pitch"), None,
    {"2": ("2", "+12 V", "VMNT"), "1": ("1", ("masse", "ground"), "GND")})
con("in1", ("IN1, carte principale", "IN1, main board"), ("femelle, 2 contacts, pas de 2.54 mm, sans détrompeur", "female, 2 contacts, 2.54 mm pitch, no key"), V_PIC,
    {"2": (("2, à gauche", "2, on the left"), "+12 V", "VMNT"), "1": (("1, à droite, pastille carrée, côté interrupteur", "1, on the right, square pad, switch side"), ("masse", "ground"), "GND")})
con("dc1", ("DC1, prise jack de la carte principale", "DC1, jack of the main board"), ("5.5 × 2.1 mm, en parallèle avec IN1", "5.5 × 2.1 mm, in parallel with IN1"), None,
    {"1": (("centre", "centre"), "+12 V", "VMNT"), "2": (("corps", "sleeve"), ("masse", "ground"), "GND")}, 5)
con("s12", ("Carte 12 V de la nouvelle platine", "12 V board of the new saddle"), ("trous de 2.0 mm, fils soudés", "2.0 mm holes, soldered wires"),
    ("dessus, bord avant (prises) vers vous", "top face, front edge (outlets) towards you"),
    {"W1": (("W1, à gauche", "W1, on the left"), "+12 V", "VSAD"), "W2": (("W2, à droite", "W2, on the right"), ("masse", "ground"), "GND")}, 20)
con("o60", ("Sortie XT60 de la nouvelle platine (J2)", "XT60 outlet of the new saddle (J2)"), ("XT60PW-F, femelle", "XT60PW-F, female"), ("de l'extérieur", "from outside"),
    {"+": (("bout carré, à gauche", "square end, on the left"), "+12 V", "VSAD"), "-": (("bout arrondi, à droite", "rounded end, on the right"), ("masse", "ground"), "GND")}, 45)
con("j3", ("Jack J3 de la nouvelle platine", "Jack J3 of the new saddle"), ("5.5 × 2.1 mm, 4 A au plus", "5.5 × 2.1 mm, 4 A at most"), ("de l'extérieur, à côté de la XT60", "from outside, next to the XT60"),
    {"1": (("centre", "centre"), "+12 V", "J3P"), "2": (("corps", "sleeve"), ("masse", "ground"), "GND")}, 8)
con("j4", ("Jack J4 de la nouvelle platine", "Jack J4 of the new saddle"), ("5.5 × 2.1 mm, 4 A au plus", "5.5 × 2.1 mm, 4 A at most"), ("de l'extérieur, au bout à droite", "from outside, at the right end"),
    {"1": (("centre", "centre"), "+12 V", "J4P"), "2": (("corps", "sleeve"), ("masse", "ground"), "GND")}, 8)
con("usbb", ("Carte USB de la nouvelle platine", "USB board of the new saddle"), ("trous de 0.9 mm, au pas de 2.0 mm, fils soudés", "0.9 mm holes, 2.0 mm pitch, soldered wires"),
    ("composants vers vous, prise USB-C devant, rangée de pastilles à gauche", "parts side, USB-C at the front, row of pads on the left"),
    {"P1": ("BRAID", ("blindage", "shield"), "BRAID"), "P2": ("GND", ("masse USB", "USB ground"), "UGND"), "P3": ("D+", "D+", "DP"),
     "P4": ("D-", "D−", "DM"), "P5": ("+5V", "+5 V", "5V"),
     "SH": (("coque métallique de la prise USB-C", "metal shell of the USB-C socket"), ("masse USB", "USB ground"), "UGND")})
con("adp", ("Adaptateur USB PCB09, pastilles du câble", "USB adapter PCB09, cable pads"), ("4 trous de 1.1 mm (USB2), fils soudés", "4 holes of 1.1 mm (USB2), soldered wires"),
    ("face marquée USB2, texte à l'endroit : GND est en bas à gauche, carrée", "face marked USB2, text the right way up: GND is at the bottom left, square"),
    {"1": ("GND", ("masse USB", "USB ground"), "UGND"), "2": ("D+", "D+", "DP"), "3": ("V.USB", "+5 V", "5V"), "4": ("D-", "D−", "DM")})
con("adpp", ("Adaptateur USB PCB09, broches vers U13", "USB adapter PCB09, pins to U13"), ("4 broches mâles (H1), au dos, pas de 2.54 mm. Leurs numéros ne sont pas ceux de U13", "4 male pins (H1), on the back, 2.54 mm pitch. Their numbers are not those of U13"),
    ("au dos, face marquée H1, texte à l'endroit", "from the back, face marked H1, text the right way up"),
    {"3": (("3, ronde, en bas à droite, au bout de la carte", "3, round, bottom right, at the end of the board"), ("masse USB", "USB ground"), "UGND"), "4": (("4, en haut à droite", "4, top right"), "D+", "DP"),
     "1": (("1, **carrée**, en bas à gauche", "1, **square**, bottom left"), "+5 V", "5V"), "2": (("2, en haut à gauche", "2, top left"), "D−", "DM")})
con("u13", ("U13, carte principale", "U13, main board"), ("femelle, 2 × 2 contacts, pas de 2.54 mm", "female, 2 × 2 contacts, 2.54 mm pitch"), V_PIC,
    {"1": (("1, en haut à gauche", "1, top left"), ("masse", "ground"), "GND"), "2": (("2, en haut à droite", "2, top right"), "D+", "DP"),
     "3": (("3, en bas à gauche", "3, bottom left"), "+5 V", "5V"), "4": (("4, en bas à droite", "4, bottom right"), "D−", "DM")})
for _m, _c, _k in (("1", ("AD", "RA"), "RA"), ("2", ("DEC", "DEC"), "DEC")):
    con("mot" + _m, ("MOT%s (%s), carte principale" % (_m, _c[0]), "MOT%s (%s), main board" % (_m, _c[1])),
        ("bornier à vis, 4 contacts, pas de 2.54 mm, fil de 18 à 26 AWG", "screw terminal, 4 ways, 2.54 mm pitch, 18 to 26 AWG wire"), V_PIC,
        {"4": (("4, en haut", "4, at the top"), "A− (1B)", "M%s_1B" % _m), "3": ("3", "A+ (1A)", "M%s_1A" % _m),
         "2": ("2", "B+ (2A)", "M%s_2A" % _m), "1": (("1, en bas, pastille carrée", "1, at the bottom, square pad"), "B− (2B)", "M%s_2B" % _m)}, 8)
    con("m" + _m, ("Moteur " + _c[0], _c[1] + " motor"), "17HM15-0904S", None,
        {"4": (("vert", "green"), "A−", "M%s_1B" % _m), "3": (("noir", "black"), "A+", "M%s_1A" % _m),
         "2": (("rouge", "red"), "B+", "M%s_2A" % _m), "1": (("bleu", "blue"), "B−", "M%s_2B" % _m)})
con("p3", ("P3, carte Brake Driver 1.1", "P3, Brake Driver 1.1 board"), ("bornier à vis, 2 contacts, pas de 2.54 mm, fil de 18 à 24 AWG", "screw terminal, 2 ways, 2.54 mm pitch, 18 to 24 AWG wire"), V_PIC,
    {"2": (("2, à gauche", "2, on the left"), ("sortie commandée", "switched output"), "BRK2"), "1": (("1, à droite", "1, on the right"), ("environ 23 V", "about 23 V"), "BRK1")}, 6)
con("brk", ("Frein AD", "RA brake"), "SWB-003, 24 V", None, {"1": (("jaune", "yellow"), ("bobine", "coil"), "BRK1"), "2": (("jaune", "yellow"), ("bobine", "coil"), "BRK2")})
con("jp1", ("JP1, carte principale", "JP1, main board"), "U.FL", None, {"c": (("centre et masse", "centre and ground"), ("antenne GPS", "GPS antenna"), "GPS")})
con("gps", ("Antenne GPS", "GPS antenna"), "TE 2108852-1", None, {"c": ("U.FL", ("antenne GPS", "GPS antenna"), "GPS")})
con("wifi", ("Module Wi-Fi", "Wi-Fi module"), ("U.FL, sur le module", "U.FL, on the module"), None, {"c": (("centre et masse", "centre and ground"), ("antenne Wi-Fi", "Wi-Fi antenna"), "WIFI")})
con("sma", ("Prise d'antenne Wi-Fi", "Wi-Fi antenna socket"), ("SMA, plaque supérieure", "SMA, top plate"), None, {"c": ("SMA", ("antenne Wi-Fi", "Wi-Fi antenna"), "WIFI")})
con("f1l", ("Porte-fusible F1 en ligne", "In-line F1 fuse holder"), ("fusible MINI, sans le kit Alimentation seulement", "MINI fuse, only without the Power kit"), None,
    {"1": ("1", ("côté IN1", "IN1 side"), "VMNT"), "2": ("2", ("côté platine", "saddle side"), "VSAD")}, 20)
con("h1s", ("Ancienne platine v2.0 (PCB07), H1", "Old v2.0 saddle (PCB07), H1"), ("2 × 3 trous, pas de 2.54 mm, au dos de la carte", "2 × 3 holes, 2.54 mm pitch, on the back of the board"),
    ("dos de la carte, prises vers le bas", "back of the board, sockets at the bottom"),
    {"1": (("1, en haut à gauche, pastille carrée", "1, top left, square pad"), ("masse", "ground"), "GND"), "2": (("2, en haut à droite", "2, top right"), ("masse", "ground"), "GND"),
     "3": (("3, au milieu à gauche", "3, middle left"), "D+", "DP"), "4": (("4, au milieu à droite", "4, middle right"), "+12 V", "VSAD"),
     "5": (("5, en bas à gauche", "5, bottom left"), "+5 V", "5V"), "6": (("6, en bas à droite", "6, bottom right"), "D−", "DM")})
con("js", ("Jack de l'ancienne platine v2.0", "Jack of the old v2.0 saddle"), ("5.5 × 2.1 mm", "5.5 × 2.1 mm"), None,
    {"1": (("centre", "centre"), "+12 V", "VSAD"), "2": (("corps", "sleeve"), ("masse", "ground"), "GND")}, 5)

# Pins joined by the copper of a board
COPPER = [
    (("f3b", "W1"), ("f3b", "F3.1")), (("f3b", "W2"), ("f3b", "F3.2")),
    (("fb", "IN-"), ("fb", "SADDLE-")), (("fb", "IN-"), ("fb", "IN1-")), (("fb", "F1R"), ("fb", "F2R")),
    (("fb", "F1L"), ("fb", "SADDLE+")), (("fb", "F2L"), ("fb", "IN1+")),
    (("in1", "2"), ("dc1", "1")), (("in1", "1"), ("dc1", "2")), (("in1", "1"), ("u13", "1")),
    (("usbb", "P2"), ("usbb", "SH")),
    (("s12", "W1"), ("o60", "+")), (("s12", "W2"), ("o60", "-")), (("s12", "W2"), ("j3", "2")), (("s12", "W2"), ("j4", "2")),
    (("adp", "1"), ("adpp", "3")), (("adp", "2"), ("adpp", "4")), (("adp", "3"), ("adpp", "1")), (("adp", "4"), ("adpp", "2")),
    (("h1s", "1"), ("h1s", "2")), (("h1s", "1"), ("js", "2")), (("h1s", "4"), ("js", "1")),
]
# Pins joined by a fuse, once it is in place
FUSED = {
    "F0": (("f0", "1"), ("f0", "2")), "F3": (("f3b", "F3.1"), ("f3b", "F3.2")),
    "F1": (("fb", "F1L"), ("fb", "F1R")), "F2": (("fb", "F2L"), ("fb", "F2R")), "F1i": (("f1l", "1"), ("f1l", "2")),
    "F4": (("s12", "W1"), ("j3", "1")), "F5": (("s12", "W1"), ("j4", "1")),
}
# The two halves of a connector pair, pin by pin
MATES = {
    "XT60": ("xt60c", "xt60i", {"+": "+", "-": "-"}),
    "INPUT": ("inf", "inm", {"1": "1", "2": "2", "3": "3"}),
    "SADDLE": ("xtf", "xtm", {"+": "+", "-": "-"}),
    "IN1": ("plug", "in1", {"1": "1", "2": "2"}),
    "U13": ("adpp", "u13", {"3": "1", "4": "2", "1": "3", "2": "4"}),
}
# These nets meet the ground, on purpose: the USB ground on the main board, the shield on the adapter
ALIAS = {"UGND": "GND", "BRAID": "GND"}

# ---------------------------------------------------------------- wires
COLOURS = {   # key: (name, fill, needs a dark outline)
    "red": (("rouge", "red"), "#d8232a"), "black": (("noir", "black"), "#111111"), "blue": (("bleu", "blue"), "#1f5fd0"),
    "green": (("vert", "green"), "#1f9d4d"), "yellow": (("jaune", "yellow"), "#ffd400"), "white": (("blanc", "white"), "#ffffff"),
    "braid": (("tresse", "braid"), "#b9bec4"), "coax": (("coaxial", "coaxial"), "#8a6f5a"), "?": (TBC, "#cfcfcf"),
}
W = {}


def wire(n, group, a, b, net, col, awg, cfg, load, prot, cut=None, cut_note=None, need=None, end_a=None, end_b=None, shrink=None, about=False, why=None, alt=None, alt_cut=None):
    """cut and need are in mm. load: which current. prot: fuses that protect the wire, or None with the reason in why.
    alt, alt_cut: another end b, another length, in some configurations."""
    W[n] = dict(n=n, group=group, a=a, b=b, net=net, col=col, awg=awg, cfg=cfg, load=load, prot=prot, cut=cut, cut_note=cut_note,
                need=need, end_a=end_a, end_b=end_b, shrink=shrink, about=about, why=why, alt=alt or {}, alt_cut=alt_cut or {})


S4 = ("dénuder 4 mm", "strip 4 mm")
S5 = ("dénuder environ 5 mm, plier à 90°", "strip about 5 mm, bend by 90°")
CUP = ("fût à souder, dénuder selon sa profondeur", "solder in the cup, strip to its depth")
ONE = ("1 morceau, côté connecteur", "1 piece, connector end")
TRIM = bench("puis ruban **blanc** à **%(flange.mark)s mm** du bout du tube AD (%(flange.mark_ok)s), et couper à **%(flange.cut)s mm** (%(flange.cut_ok)s)",
             "then **white** tape **%(flange.mark)s mm** from the end of the RA tube (%(flange.mark_ok)s), and cut at **%(flange.cut)s mm** (%(flange.cut_ok)s)")

wire(1, "supply", ("bat", "+"), ("f0", "1"), "BAT", "red", 14, "BD", "total", None, 200, ("au plus, le plus court possible", "at most, as short as possible"),
     end_a=TBC, end_b=("selon le porte-fusible", "as the holder needs"), shrink=("1 morceau par soudure, plus un manchon sur toute la longueur", "1 piece per joint, plus a sleeve over the whole length"),
     why=("rien ne le protège : il est avant F0", "nothing protects it: it is before F0"))
wire(2, "supply", ("f0", "2"), ("xt60c", "+"), "VIN", "red", 14, "BD", "total", ["F0"], 1500, ("au plus, fil 1 compris", "at most, wire 1 included"), end_a=("selon le porte-fusible", "as the holder needs"), end_b=CUP, shrink=("1 morceau par soudure", "1 piece per joint"))
wire(3, "supply", ("bat", "-"), ("xt60c", "-"), "GND", "black", 14, "BD", "total", ["F0"], 1500, ("au plus", "at most"), end_a=TBC, end_b=CUP, shrink=("1 morceau par soudure", "1 piece per joint"))

wire(4, "flange", ("xt60i", "+"), ("f3b", "W1"), "VIN", "red", 16, "BD", "total", ["F0"], 42, ("34 mm entre les bouts nus. Marge calculée : 1 mm au plus. Essayer d'abord avec un bout du même fil ; 44 mm s'il tire", "34 mm between the bare ends. Calculated margin: 1 mm at most. Try first with a scrap of the same wire; 44 mm if it pulls"), need=41,
     end_a=("dénuder 4 mm, souder dans l'axe de la broche", "strip 4 mm, solder in line with the pin"), end_b=("dénuder 4 mm, entrer par le dos", "strip 4 mm, enter from the back"), shrink=("1 morceau, côté XT60", "1 piece, XT60 end"))
wire(5, "flange", ("f3b", "W2"), ("inf", "1"), "VRAW", "red", 16, "BD", "total", ["F3", "F0"], 260, TRIM, need=236.5,
     end_a=("dénuder 4 mm, entrer par le dos", "strip 4 mm, enter from the back"), end_b=S4, shrink=ONE)
wire(6, "flange", ("xt60i", "-"), ("inf", "3"), "GND", "black", 16, "BD", "total", ["F3", "F0"], 240, TRIM, need=208.5,
     end_a=("souder le long de la broche, pas dans son axe ; longueur à dénuder : à confirmer", "solder along the pin, not in line with it; length to strip: to be confirmed"), end_b=S4, shrink=("1 morceau à chaque bout", "1 piece at each end"))

_INL = bench("%(in.cut_ok)s acceptés. Plier **vers le haut** d'environ 30°, au ras du capuchon de ENTRÉE", "%(in.cut_ok)s accepted. Bend **up** by about 30°, right at the cap of INPUT")
_INS = ("1 morceau, côté connecteur : les 10 premiers mm du fil", "1 piece, connector end: the first 10 mm of the wire")
_SDL = bench("%(sad.cut_ok)s acceptés", "%(sad.cut_ok)s accepted")
wire(7, "fuse", ("inm", "1"), ("fb", "IN+"), "VRAW", "red", 16, "BD", "total", ["F3", "F0"], BENCH["in"]["cut"], _INL, need=107, end_a=CUP, end_b=S5, shrink=_INS)
wire(8, "fuse", ("inm", "3"), ("fb", "IN-"), "GND", "black", 16, "BD", "total", ["F3", "F0"], BENCH["in"]["cut"], _INL, need=107, end_a=CUP, end_b=S5, shrink=_INS)
wire(9, "fuse", ("fb", "SADDLE+"), ("xtf", "+"), "VSAD", "red", 16, "BD", "saddle", ["F1"], BENCH["sad"]["cut"], _SDL, need=92, end_a=S5, end_b=CUP, shrink=ONE)
wire(10, "fuse", ("fb", "SADDLE-"), ("xtf", "-"), "GND", "black", 16, "BD", "saddle", ["F1"], BENCH["sad"]["cut"], _SDL, need=92, end_a=S5, end_b=CUP, shrink=ONE)
_CAP = ("souder sur la fiche, avec les deux condensateurs ; longueur à dénuder : à confirmer", "solder to the plug, with the two capacitors; length to strip: to be confirmed")
_SLK = ("plaque supérieure ouverte de %d mm au plus, comme une porte" % DOOR, "top plate open by %d mm at most, like a door" % DOOR)
wire(11, "fuse", ("fb", "IN1+"), ("plug", "2"), "VMNT", "red", 18, "BD", "mount", ["F2"], BENCH["in1"]["cut"], _SLK, need=84, end_a=S5, end_b=_CAP, shrink=ONE)
wire(12, "fuse", ("fb", "IN1-"), ("plug", "1"), "GND", "black", 18, "BD", "mount", ["F2"], BENCH["in1"]["cut"], _SLK, need=84, end_a=S5, end_b=_CAP, shrink=ONE)

_SAD = bench("puis, avec le kit Alimentation, ruban **jaune** à **%(saddle.mark)s mm** du bout du tube DEC (%(saddle.mark_ok)s), et couper à **%(saddle.cut)s mm** (%(saddle.cut_ok)s). Sans ce kit : partir de 0.35 m, ruban à %(alone.mark)s mm, couper à %(alone.cut)s mm",
             "then, with the Power kit, **yellow** tape **%(saddle.mark)s mm** from the end of the DEC tube (%(saddle.mark_ok)s), and cut at **%(saddle.cut)s mm** (%(saddle.cut_ok)s). Without this kit: start from 0.35 m, tape at %(alone.mark)s mm, cut at %(alone.cut)s mm")
_W12 = ("dénuder 3 mm, entrer par-dessous, souder dessus, 1.4 mm au plus au-dessus de la carte", "strip 3 mm, enter from below, solder on top, 1.4 mm at most above the board")
wire(13, "saddle", ("xtm", "+"), ("s12", "W1"), "VSAD", "red", 16, "CD", "saddle", ["F1"], 300, _SAD, need=186, end_a=CUP, end_b=_W12, shrink=ONE, alt_cut={"C": 350})
wire(14, "saddle", ("xtm", "-"), ("s12", "W2"), "GND", "black", 16, "CD", "saddle", ["F1"], 300, _SAD, need=186, end_a=CUP, end_b=_W12, shrink=ONE, alt_cut={"C": 350})
_USB = bench("un seul câble blindé, 28AWG/1P + 28AWG/2C, 4.7 mm de diamètre au plus. Le passer dans le tube DEC, puis le couper à **%(usb.cut)s mm** du bout du tube, dont %(usb.bare)s mm dénudés",
             "one shielded cable, 28AWG/1P + 28AWG/2C, 4.7 mm in diameter at most. Pass it through the DEC tube, then cut it **%(usb.cut)s mm** from the end of the tube, %(usb.bare)s mm of it stripped")
_UW = ("pas de fusible : seul l'ordinateur limite le courant", "no fuse: only the computer limits the current")
_ST = ("longueur à dénuder : à confirmer", "length to strip: to be confirmed")
_SU = bench("dénuder %(usb.bare)s mm", "strip %(usb.bare)s mm")
_UG = ("pas de fusible : si le fil 14 casse, le courant de la platine peut passer par ici", "no fuse: if wire 14 breaks, the current of the saddle can go through here")
_UE = ("couper à ras sous la carte", "cut flush under the board")
wire(15, "usb", ("usbb", "P1"), ("adp", "1"), "BRAID", "braid", 28, "CD", "usb", None, 300, _USB, need=241, end_a=_UE, end_b=("sur la même pastille que le fil 16", "on the same pad as wire 16"), shrink=("1 morceau sur la tresse, à chaque bout", "1 piece over the braid, at each end"), why=("aucun courant en usage normal", "no current in normal use"))
wire(16, "usb", ("usbb", "P2"), ("adp", "1"), "UGND", "black", 28, "CD", "usb", None, 300, _USB, need=241, end_a=_UE, end_b=_SU, shrink=TBC, why=_UG)
wire(17, "usb", ("usbb", "P3"), ("adp", "2"), "DP", "green", 28, "CD", "usb", None, 300, _USB, need=241, end_a=_UE, end_b=_SU, shrink=TBC, why=("signal", "signal"))
wire(18, "usb", ("usbb", "P4"), ("adp", "4"), "DM", "white", 28, "CD", "usb", None, 300, _USB, need=241, end_a=_UE, end_b=_SU, shrink=TBC, why=("signal", "signal"))
wire(19, "usb", ("usbb", "P5"), ("adp", "3"), "5V", "red", 28, "CD", "usb", None, 300, _USB, need=241, end_a=_UE, end_b=_SU, shrink=TBC, why=_UW)

_ML = ("fil fourni avec le moteur (300 mm selon les vendeurs). 150 mm suffisent, plaque levée de 100 mm (calculé). Pour la poser à côté de la monture, il en faut plus (non calculé)", "wire supplied with the motor (300 mm according to sellers). 150 mm is enough with the plate lifted by 100 mm (calculated). To rest it beside the mount, you need more (not calculated)")
_BRK = (120, 135)        # wire of the brake needed to open the top plate by DOOR, then to pull the cradle out by 35 mm with this plate closed
for _i, (_m, _need) in enumerate((("1", 65), ("2", 58))):
    for _j, (_p, _s, _col) in enumerate((("1", "2B", "blue"), ("2", "2A", "red"), ("3", "1A", "black"), ("4", "1B", "green"))):
        wire(20 + 4 * _i + _j, "motor", ("m" + _m, _p), ("mot" + _m, _p), "M%s_%s" % (_m, _s), _col, None, "ABCD", "motor", None, 150, _ML, need=_need, about=True,
             end_a=("sort du moteur", "comes out of the motor"), end_b=("vis du bornier ; longueur à dénuder : à confirmer", "terminal screw; length to strip: to be confirmed"), shrink=("aucun", "none"),
             why=("limité par la carte TMC5160", "limited by the TMC5160 driver"))
_BL = ("fil fourni avec le frein : ne pas le raccourcir. %d mm au moins pour ouvrir la plaque de %d mm comme une porte, %d mm pour sortir le berceau de 35 mm, plaque fermée (calculé)" % (_BRK[0], DOOR, _BRK[1]),
       "wire supplied with the brake: do not shorten it. %d mm at least to open the plate by %d mm like a door, %d mm to pull the cradle out by 35 mm with the plate closed (calculated)" % (_BRK[0], DOOR, _BRK[1]))
for _i, _p in enumerate(("1", "2")):
    wire(28 + _i, "motor", ("brk", _p), ("p3", _p), "BRK" + _p, "yellow", None, "ABCD", "brake", None, None, _BL, need=79,
         end_a=("sort du frein", "comes out of the brake"), end_b=("vis du bornier, sens indifférent", "terminal screw, either way round"), shrink=("1 morceau de 15 mm sur les deux fils ensemble, à la sortie du frein. Dans une monture assemblée : gaine souple, sans chauffer", "1 piece of 15 mm over both wires together, where they leave the brake. In an assembled mount: soft sleeve, no heat") if _i == 0 else ("le même que pour le fil 28", "the same as for wire 28"), why=("limité par la carte du frein", "limited by the brake driver"))
wire(30, "motor", ("gps", "c"), ("jp1", "c"), "GPS", "coax", None, "ABCD", "signal", None, None, ("câble de l'antenne : 100 mm selon le distributeur", "cable of the antenna: 100 mm according to the distributor"), need=75,
     end_a=("fixé à l'antenne", "fixed to the antenna"), end_b=("clipser U.FL avant le module Wi-Fi", "clip the U.FL before the Wi-Fi module"), shrink=("aucun", "none"), why=("signal", "signal"))
wire(31, "motor", ("sma", "c"), ("wifi", "c"), "WIFI", "coax", None, "ABCD", "signal", None, None, ("câble C16 : 150 mm, tout fait", "cable C16: 150 mm, ready made"), need=130,
     end_a=("écrou SMA", "SMA nut"), end_b=("clipser U.FL sur le module, pas sur JP1", "clip the U.FL on the module, not on JP1"), shrink=("aucun", "none"), why=("signal", "signal"))

_LEAD = ("à mesurer : juste assez long pour brancher IN1, plaque supérieure ouverte à côté de la monture", "to be measured: just long enough to plug IN1 in with the top plate open beside the mount")
wire(32, "lead", ("plug", "2"), ("f1l", "1"), "VMNT", "red", 18, "C", "saddle", ["F0"], None, ("à confirmer : F1 le plus près possible de la fiche", "to be confirmed: F1 as close to the plug as possible"), end_a=_ST, end_b=("selon le porte-fusible", "as the holder needs"), shrink=("1 morceau par soudure", "1 piece per joint"))
wire(33, "lead", ("f1l", "2"), ("xtf", "+"), "VSAD", "red", 18, "C", "saddle", ["F1"], None, _LEAD, end_a=("selon le porte-fusible", "as the holder needs"), end_b=CUP, shrink=("1 morceau par soudure", "1 piece per joint"))
wire(34, "lead", ("plug", "1"), ("xtf", "-"), "GND", "black", 18, "C", "saddle", ["F1"], None, _LEAD, end_a=_ST, end_b=CUP, shrink=("1 morceau par soudure", "1 piece per joint"))

_OLD = ("existant, à mesurer", "existing, to be measured")
_OLDB = bench("existant. Avec le kit Alimentation : ruban jaune à **%(old.mark)s mm** de la face de la poulie DEC, couper à **%(old.cut)s mm**. Voir l'avertissement sous le tableau",
              "existing. With the Power kit: yellow tape **%(old.mark)s mm** from the face of the DEC pulley, cut at **%(old.cut)s mm**. See the warning below the table")
wire(35, "old", ("h1s", "4"), ("plug", "2"), "VSAD", "?", None, "AB", "saddle", ["F1"], None, _OLDB, alt={"B": ("xtm", "+")})
wire(36, "old", ("h1s", "1"), ("plug", "1"), "GND", "?", None, "AB", "saddle", ["F1"], None, _OLDB, alt={"B": ("xtm", "-")})
wire(37, "old", ("h1s", "2"), ("adp", "1"), "UGND", "?", None, "AB", "usb", None, None, _OLD, why=("pas de fusible : si le fil 36 casse, le courant de la platine passe par ici", "no fuse: if wire 36 breaks, the current of the saddle goes through here"))
wire(38, "old", ("h1s", "3"), ("adp", "2"), "DP", "blue", None, "AB", "usb", None, None, _OLD, why=("signal", "signal"))
wire(39, "old", ("h1s", "6"), ("adp", "4"), "DM", "yellow", None, "AB", "usb", None, None, _OLD, why=("signal", "signal"))
wire(40, "old", ("h1s", "5"), ("adp", "3"), "5V", "?", None, "AB", "usb", None, None, _OLD, why=_UW)

if KIT_HOMING:              # sensor cables of the Homing kit: two ready-made cables, one plug cut off each
    con("h1", ("H1, carte principale", "H1, main board"), ("8 pastilles à souder, entre les bornes des deux moteurs", "8 pads to solder, between the terminals of both motors"), V_PIC,
        {"1": (("1, la seule carrée", "1, the only square one"), ("masse", "ground"), "GND"), "2": ("2", ("masse", "ground"), "GND"), "3": ("3", ("signal, capteur AD", "signal, RA sensor"), "SRA"), "4": ("4", ("signal, capteur DEC", "signal, DEC sensor"), "SDE"),
         "5": ("5", ("vide", "empty"), None), "6": ("6", ("vide", "empty"), None), "7": ("7", "+5 V", "5VB"), "8": ("8", "+5 V", "5VB")})
    for _id, _n, _net in (("sra", ("Carte capteur AD, J1", "RA sensor board, J1"), "SRA"), ("sde", ("Carte capteur DEC, J1", "DEC sensor board, J1"), "SDE")):
        con(_id, _n, ("JST SH, 4 contacts, pas de 1.0 mm", "JST SH, 4 contacts, 1.0 mm pitch"), ("côté des composants, contact 1 du côté du bout de la carte", "parts side, contact 1 next to the end of the board"),
            {"1": ("1", ("masse", "ground"), "GND"), "2": ("2", "+5 V", "5VB"), "3": ("3", ("vide", "empty"), None), "4": ("4", "signal", _net)})
    COPPER += [(("h1", "1"), ("h1", "2")), (("h1", "7"), ("h1", "8")), (("h1", "1"), ("in1", "1"))]
    _W5 = ("5 V de la carte principale", "5 V of the main board")
    _K = [("câble à fiche JST SH coupé à %d mm" % v, "cable with a JST SH plug, cut to %d mm" % v) for v in (250, 200)]
    for _i, (_c, _pins) in enumerate((("sra", ("1", "7", "3")), ("sde", ("2", "8", "4")))):
        for _j, (_col, _p, _net) in enumerate((("black", "1", "GND"), ("red", "2", "5VB"), ("yellow", "4", ("SRA", "SDE")[_i]))):
            wire(41 + 3 * _i + _j, "home", (_c, _p), ("h1", _pins[_j]), _net, _col, None, "D", "usb", None, (250, 200)[_i], _K[_i], end_a=("fiche déjà montée", "plug already fitted"),
                 end_b=("souder", "solder"), shrink=("1 morceau de 1 mm", "1 piece of 1 mm"), why=_W5)

GROUPS = [
    ("supply", ("Câble d'alimentation (kit Alimentation)", "Supply cable (Power kit)")),
    ("flange", ("Bride (kit Alimentation)", "Flange (Power kit)")),
    ("fuse", ("Carte à fusibles (kit Alimentation)", "Fuse board (Power kit)")),
    ("saddle", ("Platine, 12 V (kit Platine)", "Saddle, 12 V (Saddle kit)")),
    ("usb", ("Platine, USB (kit Platine)", "Saddle, USB (Saddle kit)")),
    ("motor", ("Moteurs, frein et antennes (toutes les montures)", "Motors, brake and antennas (all mounts)")),
    ("lead", ("Câble de IN1 vers la XT30 (kit Platine sans le kit Alimentation)", "Lead from IN1 to the XT30 (Saddle kit without the Power kit)")),
    ("old", ("Faisceau de la platine v2.0", "Harness of the v2.0 saddle")),
] + [("home", ("Capteurs de position home (kit Home, facultatif)", "Home sensors (Homing kit, optional)"))] * KIT_HOMING
# Wire 35 of the old harness: the 3 A in-line fuse sits in this wire, close to the plug.
# In configuration B, F1 is on the fuse board instead.
INLINE = {(35, "A")}


def ends(w, cfg):
    return w["a"], w["alt"].get(cfg, w["b"])


def amps(w, cfg):
    k = w["load"]
    if k == "total":
        return total(cfg)
    return AMPS[k][cfg] if k in AMPS else None


# ---------------------------------------------------------------- lengths along the path (mm)
# Each path: wires, list of (place, length, place kind). Kind: "" plain, "tube" fixed tube in a hollow shaft, "free" free arc.
PATHS = [
    ((5,), "BD", ("+ de la bride", "+ of the flange"), [(("F3 → rainure", "F3 → groove"), 61, ""), (("rainure", "groove"), 24, ""), (("tube AD", "RA tube"), 66.5, "tube"), (("libre", "free"), 40, "free"), (("fente 3 → ENTRÉE", "slot 3 → INPUT"), 45, "")]),
    ((6,), "BD", ("− de la bride", "− of the flange"), [(("XT60", "XT60"), 33, ""), (("rainure", "groove"), 24, ""), (("tube AD", "RA tube"), 66.5, "tube"), (("libre", "free"), 40, "free"), (("fente 3 → ENTRÉE", "slot 3 → INPUT"), 45, "")]),
    ((7, 8), "BD", ("ENTRÉE → carte à fusibles", "INPUT → fuse board"), [(("carte → fente 2", "board → slot 2"), 62, ""), (("fente 2 → ENTRÉE", "slot 2 → INPUT"), 45, "")]),
    ((9, 10), "BD", ("carte à fusibles → PLATINE", "fuse board → SADDLE"), [(("carte → fente 2", "board → slot 2"), 59, ""), (("→ PLATINE", "→ SADDLE"), 33, "")]),
    ((11, 12), "BD", ("carte à fusibles → IN1", "fuse board → IN1"), [(("plaque ouverte de %d mm, attache" % DOOR, "plate open by %d mm, clip" % DOOR), 84, "")]),
    ((13, 14), "D", ("12 V, avec le kit Alimentation", "12 V, with the Power kit"), [(("platine", "saddle"), 35, ""), (("tube DEC", "DEC tube"), 66, "tube"), (("libre", "free"), 43, "free"), (("fente 3 → PLATINE", "slot 3 → SADDLE"), 42, "")]),
    ((13, 14), "C", ("12 V, sans le kit Alimentation", "12 V, without the Power kit"), [(("platine", "saddle"), 35, ""), (("tube DEC", "DEC tube"), 66, "tube"), (("libre", "free"), 65, "free"), (("entretoise → XT30", "spacer → XT30"), 45, "")]),
    ((15, 16, 17, 18, 19), "CD", ("câble USB", "USB cable"), [(("platine", "saddle"), 45, ""), (("tube DEC", "DEC tube"), 66, "tube"), (("→ collier", "→ tie"), 24, "free"), (("boucle", "loop"), 52, "free"), (("→ adaptateur", "→ adapter"), 54, "")]),
]
for _ws, _c, _t, _segs in PATHS:
    for _n in _ws:       # the free length is the mark, what comes after the tube is the cut
        _p, _say = sum(x[1] for x in _segs), "wire %d, configuration %s: PATHS and %%s do not agree" % (_n, _c)
        assert _c == "C" or _p == W[_n]["need"], _say % "need"
        assert _p <= W[_n]["alt_cut"].get(_c, W[_n]["cut"]), _say % "the first cut"
        for _b in BENCH.values():
            if _n in _b["wires"] and _b["cfg"] == _c and _n not in (11, 12):
                _k = [x[2] for x in _segs].index("tube") + 1 if "tube" in [x[2] for x in _segs] else 0
                assert sum(x[1] for x in _segs[_k:]) == _b["cut"], _say % "the cut of BENCH"
                assert _segs[_k][1] == _b.get("mark", _b.get("tie")), _say % "the mark of BENCH"

PASSAGES = [
    ("P1", ("Bec du boîtier du fusible F3", "Spout of the F3 fuse box"), ("5.4 × 7.1 mm", "5.4 × 7.1 mm"), ("2 fils de 3.0 mm, l'un sur l'autre", "2 wires of 3.0 mm, one above the other")),
    ("P2", ("Rainure de la bride, sous le pied du tube AD", "Groove of the flange, under the foot of the RA tube"), ("7.6 × 5.9 mm", "7.6 × 5.9 mm"), ("2 fils de 3.0 mm, côte à côte", "2 wires of 3.0 mm, side by side")),
    ("P3", ("Tube AD, fixe, long de 66.5 mm", "RA tube, fixed, 66.5 mm long"), ("Ø 13.2 mm", "Ø 13.2 mm"), ("2 fils ; passer le tube et le capuchon noir avant de souder la MR30", "2 wires; put the tube and the black cap on before you solder the MR30")),
    ("P4", ("Arbre AD, tourne autour du tube", "RA shaft, turns round the tube"), ("Ø 19 mm", "Ø 19 mm"), ("la MR30 y passe, avec environ 7 mm de reste", "the MR30 goes through, with about 7 mm to spare")),
    ("P5", ("Entre le moteur AD et le pied de l'écran", "Between the RA motor and the foot of the guard"), ("10.2 × 15 mm", "10.2 × 15 mm"), ("8 fils de 3.0 mm : ils en remplissent un peu plus du tiers", "8 wires of 3.0 mm: they fill a little more than one third of it")),
    ("P6", ("Tunnel de la platine, au-dessus du tube DEC", "Tunnel in the saddle, above the DEC tube"), ("24 × 5.0 mm", "24 × 5.0 mm"), ("câble USB de 4.7 mm au plus", "USB cable of 4.7 mm at most")),
    ("P7", ("Tube DEC, fixé à la platine, long de 66 mm", "DEC tube, fixed to the saddle, 66 mm long"), ("Ø 14.0 mm", "Ø 14.0 mm"), ("13.0 mm sur les 15 premiers mm, côté platine. 2 fils de 3.0 mm et le câble USB ; les passer avant de souder leur second bout. Pour retirer le tube : d'abord par-dessus la XT30, puis par-dessus l'adaptateur",
        "13.0 mm over the first 15 mm, saddle side. 2 wires of 3.0 mm and the USB cable; pass them before you solder their second end. To take the tube off: past the XT30 first, then past the adapter")),
    ("P8", ("Arbre DEC, tourne autour du tube", "DEC shaft, turns round the tube"), ("Ø 19 mm", "Ø 19 mm"), ("l'adaptateur USB, puis la XT30, l'un après l'autre", "the USB adapter, then the XT30, one at a time")),
]
# Letters A to D: the ties of the wire guard, as in the Power kit guide. The guides give no letter to the other ones: they have a name here. Third item: size of the tie.
TIES = [
    ("A", ("Fente 2 de l'écran", "Slot 2 of the guard"), ("2.5 × 100 mm", "2.5 × 100 mm"), bench("sur l'établi, serré sur les quatre fils de la carte à fusibles (7 à 10). Il reste %(in.seen)s mm de fil visible jusqu'à ENTRÉE, %(sad.seen)s mm jusqu'à PLATINE",
        "on the bench, tight round the four leads of the fuse board (7 to 10). %(in.seen)s mm of visible wire is left to INPUT, %(sad.seen)s mm to SADDLE")),
    ("B", ("Fente 3 de l'écran", "Slot 3 of the guard"), ("2.5 × 150 mm", "2.5 × 150 mm"), ("berceau sorti de 10 mm, les deux rubans à la fente : serré sur les **huit** fils, tête en bas", "cradle 10 mm out, both tapes at the slot: tight round all **eight** wires, head down")),
    ("C", ("Fente 4 de l'écran", "Slot 4 of the guard"), ("2.5 × 150 mm", "2.5 × 150 mm"), ("lâche (1 mm de jeu), autour des deux paires ENTRÉE et PLATINE seulement, tête en haut, côté moteur AD. Jamais dessous : la courroie AD y tourne", "loose (1 mm of slack), round the two pairs INPUT and SADDLE only, head up, on the RA motor side. Never below: the RA belt turns there")),
    ("D", ("Entretoise en laiton du moteur AD", "Brass spacer of the RA motor"), ("2.5 × 100 mm", "2.5 × 100 mm"), ("berceau à fond : les deux fils de la bride (5 et 6), juste avant ENTRÉE, au-dessus de la courroie", "cradle fully in: the two flange wires (5 and 6), just before INPUT, above the belt")),
    (("Frein", "Brake"), ("Devant la jambe du berceau", "Front of the cradle leg"), ("2.5 × 100 mm", "2.5 × 100 mm"), ("les deux fils du frein (28 et 29), à plat. Ils passent par la fenêtre du berceau", "the two brake wires (28 and 29), flat. They go through the window of the cradle")),
    ("USB", ("Corps du moteur AD, l'un sous l'autre", "Body of the RA motor, one below the other"), ("3.6 × 300 mm", "3.6 × 300 mm"),
     bench("**deux** colliers longs : les deux brins du câble USB. À poser **avant** le berceau, l'un à mi-hauteur du moteur, l'autre %(usb.below_ok)s plus bas, têtes dans le coin entre la plaque inférieure et la plaque latérale A. Serrer d'abord celui du haut",
           "**two** long ties: both legs of the USB cable. Fit them **before** the cradle, one at mid height of the motor, the other %(usb.below_ok)s lower, heads in the corner between the bottom plate and lateral plate A. Tighten the upper one first")),
    (("Moteurs", "Motors"), ("Au-dessus du moteur AD, sous le Teensy", "Above the RA motor, under the Teensy"), ("2.5 × 100 mm", "2.5 × 100 mm"),
     ("le mou des câbles des moteurs (20 à 27), replié à plat, tête sur le côté. À fermer une fois la plaque supérieure vissée, à couper avant de la rouvrir. Un autre collier tient ces câbles à l'entretoise de l'adaptateur USB",
      "the slack of the motor cables (20 to 27), folded flat, head on the side. Close it once the top plate is screwed on, cut it before you open this plate again. Another tie holds these cables to the spacer of the USB adapter")),
    (("Tiroir", "Drawer"), ("Sous la tablette du tiroir de la platine", "Under the shelf of the saddle drawer"), ("2.5 × 100 mm", "2.5 × 100 mm"), ("la gaine du câble USB seule, serrée. Les fils 12 V passent en boucle, 5 mm au moins sous la tablette ; un second collier, lâche, les relie au câble USB", "the jacket of the USB cable alone, tight. The 12 V wires pass in a loop, at least 5 mm below the shelf; a second tie, loose, links them to the USB cable")),
    (("Bras", "Arm"), ("Bras de la bride", "Arm of the flange"), ("4 mm au plus", "4 mm at most"), ("câble d'alimentation : le collier retient le câble, pas la prise", "supply cable: the tie takes the pull, not the inlet")),
    (("Sans le kit", "No Power kit"), ("Entretoise avant du frein, en laiton", "Front brass spacer of the brake"), ("2.5 × 100 mm", "2.5 × 100 mm"),
     ("seulement sans le kit Alimentation : la paire 12 V (13 et 14), à son ruban jaune, au-dessus de la courroie. Des deux entretoises avant, c'est **la plus proche du moteur AD**",
      "only without the Power kit: the 12 V pair (13 and 14), at its yellow tape, above the belt. Of the two front spacers, it is **the one nearest to the RA motor**")),
]

# ---------------------------------------------------------------- multimeter table
# title, state of the harness, configuration, wires present, pairs plugged, fuses in place, list of (A, B, note), note under the table
_F = [4, 5, 6]
_B = [7, 8, 9, 10, 11, 12]
_S = [13, 14, 15, 16, 17, 18, 19]
_L = [32, 33, 34]
_O = [35, 36, 37, 38, 39, 40]
METAL = ("metal", "mount")
METAL_F = ("metal", "flange")      # the flange alone, on the bench
UNSURE = ("un bip est possible : la masse de la carte principale touche peut-être le métal", "a beep is possible: the ground of the main board may touch the metal")
_CAPN = ("un bip très court est normal : les condensateurs se chargent", "a very short beep is normal: the capacitors charge")
_MOD = ("et pas 0 Ω : sinon le module Pololu est à l'envers", "and not 0 Ω: otherwise the Pololu module is the wrong way round")
_USBSEP = ("ici, les deux masses sont séparées", "here, the two grounds are separate")
_PCB = ("aucun bip : adaptateur sans masse, voir le piège de PCB09", "no beep: adapter without ground, see the PCB09 trap")
_CUTF = ("sans le fusible, le bip doit cesser", "without the fuse, the beep must stop")
_N12 = ("un bip : du 12 V irait dans le Teensy, ne pas brancher", "a beep: 12 V would go into the Teensy, do not plug it in")


def _no12(plus):
    """12 V against the four contacts of the USB adapter."""
    return [(plus, ("adp", p), _N12 if p == "3" else None) for p in ("3", "2", "4", "1")]


_SHORTS = [(("adp", "3"), ("adp", "1"), None), (("adp", "2"), ("adp", "4"), None), (("adp", "2"), ("adp", "1"), None),
           (("adp", "4"), ("adp", "1"), None), (("adp", "3"), ("adp", "2"), None), (("adp", "3"), ("adp", "4"), None)]
TESTS = [
    (("Câble d'alimentation", "Supply cable"), ("Batterie débranchée, F0 en place.", "Battery unplugged, F0 in place."), "D", [1, 2, 3], [], ["F0"], [
        (("bat", "+"), ("xt60c", "+"), _CUTF), (("bat", "-"), ("xt60c", "-"), None), (("bat", "+"), ("xt60c", "-"), None), (("xt60c", "+"), ("xt60c", "-"), None)],
     ("Batterie : touchez la borne ou la fiche du câble, jamais la batterie elle-même.", "Battery: touch the terminal or the plug of the cable, never the battery itself.")),
    (("Bride sur l'établi, sans F3", "Flange on the bench, without F3"), ("F3 est retiré.", "F3 is out."), "D", _F, [], [], [
        (("xt60i", "+"), ("inf", "1"), ("un bip : F3 est contourné, ne pas continuer", "a beep: F3 is bypassed, do not go on")),
        (("xt60i", "-"), ("inf", "3"), None), (("xt60i", "+"), ("xt60i", "-"), None),
        (("inf", "2"), ("inf", "1"), None), (("inf", "2"), ("inf", "3"), None),
        (("f3b", "F3.1"), METAL_F, ("toucher la bride dans un trou taraudé M5", "touch the flange inside a threaded M5 hole")), (("f3b", "F3.2"), METAL_F, None), (("xt60i", "-"), METAL_F, None)], None),
    (("Bride sur l'établi, avec F3", "Flange on the bench, with F3"), ("F3 est en place.", "F3 is in place."), "D", _F, [], ["F3"], [(("xt60i", "+"), ("inf", "1"), None)], None),
    (("Carte à fusibles et ses câbles, sans F1 ni F2", "Fuse board and its leads, without F1 and F2"), ("Rien n'est branché, F1 et F2 sont retirés.", "Nothing is plugged in, F1 and F2 are out."), "D", _B, [], [], [
        (("inm", "1"), ("fb", "IN+"), None), (("inm", "3"), ("fb", "IN-"), None), (("inm", "2"), ("inm", "1"), None), (("inm", "2"), ("inm", "3"), None),
        (("inm", "1"), ("inm", "3"), None), (("inm", "1"), ("fb", "F1R"), _MOD), (("inm", "3"), ("xtf", "-"), None), (("inm", "3"), ("plug", "1"), None),
        (("fb", "F1L"), ("xtf", "+"), None), (("fb", "F2L"), ("plug", "2"), None), (("fb", "F1L"), ("fb", "F1R"), None), (("fb", "F2L"), ("fb", "F2R"), None),
        (("xtf", "+"), ("xtf", "-"), None), (("plug", "2"), ("plug", "1"), _CAPN)],
     ("Puis, multimètre sur « diode » : pointe rouge sur `IN` +, pointe noire sur le contact de droite de F1. Attendu : environ 0.4 à 0.7 V, et rien avec les pointes inversées. Cela prouve que le module Pololu est dans le bon sens.",
      "Then set the multimeter to \"diode\": red lead on `IN` +, black lead on the right-hand contact of F1. Expected: about 0.4 to 0.7 V, and nothing with the leads swapped. This proves that the Pololu module is the right way round.")),
    (("Nouvelle platine, fils USB", "new saddle, USB wires"), ("Tiroir encore ouvert, adaptateur soudé, rien n'est branché. Ce sont les seuls contrôles qui montrent deux fils USB échangés.", "Drawer still open, adapter soldered, nothing plugged in. These are the only checks that show two swapped USB wires."), "D", _S, [], ["F4", "F5"], [
        (("usbb", "P2"), ("adp", "1"), None), (("usbb", "P3"), ("adp", "2"), None), (("usbb", "P4"), ("adp", "4"), None), (("usbb", "P5"), ("adp", "3"), None), (("usbb", "P1"), ("adp", "1"), None),
        (("adp", "1"), ("adpp", "3"), _PCB)] + _SHORTS,
     ("La tresse et le fil noir relient les mêmes pastilles : le multimètre ne voit pas si l'un des deux est coupé. Tirez doucement sur chacun.",
      "The braid and the black wire join the same pads: the multimeter does not show if one of the two is cut. Pull gently on each.")),
    (("Nouvelle platine, 12 V", "new saddle, 12 V"), ("Tiroir fermé, adaptateur soudé, rien n'est branché.", "Drawer closed, adapter soldered, nothing plugged in."), "D", _S, [], ["F4", "F5"], [
        (("xtm", "+"), ("o60", "+"), None), (("xtm", "+"), ("j3", "1"), None), (("xtm", "+"), ("j4", "1"), None),
        (("xtm", "-"), ("o60", "-"), None), (("xtm", "-"), ("j3", "2"), None), (("xtm", "-"), ("j4", "2"), None), (("xtm", "+"), ("xtm", "-"), None),
        (("usbb", "SH"), ("adp", "1"), None)] + _no12(("xtm", "+")) + [(("xtm", "-"), ("adp", "1"), _USBSEP)], None),
    (("Câble de IN1 vers la XT30 (kit Platine sans le kit Alimentation)", "Lead from IN1 to the XT30 (Saddle kit without the Power kit)"), ("Rien n'est branché, fusible de 3 A en place.", "Nothing is plugged in, 3 A fuse in place."), "C", _L, [], ["F1i"], [
        (("plug", "2"), ("xtf", "+"), _CUTF), (("plug", "1"), ("xtf", "-"), None), (("plug", "2"), ("plug", "1"), None)],
     ("Puis branchez la XT30 et la fiche de IN1, sans l'adaptateur USB. Le centre de la prise jack `DC1` doit biper avec le + de la sortie XT60 de la platine, et son corps avec le −. Ce centre ne doit biper avec aucune pastille de l'adaptateur.",
      "Then plug in the XT30 and the IN1 plug, without the USB adapter. The centre of the `DC1` jack must beep with the + of the XT60 outlet of the saddle, and its sleeve with the −. This centre must beep with no pad of the adapter.")),
    (("Platine v2.0 avec sa nouvelle XT30 (kit Alimentation sans le kit Platine)", "v2.0 saddle with its new XT30 (Power kit without the Saddle kit)"), ("Rien n'est branché. Pour la monture v2.0 seule, voir le [guide de câblage v2.0](../../mount/wiring.md#saddle-harness) (en anglais).", "Nothing is plugged in. For the v2.0 mount alone, see the [v2.0 wiring guide](../../mount/wiring.md#saddle-harness)."), "B", _O, [], [], [
        (("xtm", "+"), ("js", "1"), None), (("xtm", "-"), ("js", "2"), None), (("xtm", "+"), ("xtm", "-"), None)] + _no12(("xtm", "+")) + [
        (("adp", "1"), ("js", "2"), ("ici, les deux masses sont reliées", "here, the two grounds are joined")), (("h1s", "3"), ("adp", "2"), None), (("h1s", "5"), ("adp", "3"), None), (("h1s", "6"), ("adp", "4"), None),
        (("adp", "1"), ("adpp", "3"), _PCB)] + _SHORTS, None),
    (("Faisceau complet, kits Alimentation et Platine", "Whole harness, the Power and Saddle kits"),
     ("F1, F2 et F3 sont en place. Tout est branché, sauf l'adaptateur USB, qui reste hors de U13. L'alimentation reste débranchée. À refaire après avoir tourné DEC de −180° à +180°, et juste avant de brancher l'adaptateur : dans le guide du kit Platine, entre les étapes 29 et 30.",
      "F1, F2 and F3 are in place. Everything is plugged in, except the USB adapter, which stays out of U13. The supply stays unplugged. Do it again after you turn DEC from −180° to +180°, and just before you plug the adapter in: in the Saddle kit guide, between steps 29 and 30."),
     "D", _F + _B + _S, ["INPUT", "SADDLE", "IN1"], ["F1", "F2", "F3", "F4", "F5"], [
        (("xt60i", "-"), ("o60", "-"), None), (("fb", "F1R"), ("o60", "+"), None), (("fb", "F2R"), ("dc1", "1"), None),
        (("xt60i", "+"), ("o60", "+"), ("normal : le module Pololu est entre les deux", "normal: the Pololu module is between them")),
        (("xt60i", "+"), ("xt60i", "-"), None), (("fb", "F1R"), ("xt60i", "-"), _CAPN)] + _no12(("fb", "F1R")) + [(("xt60i", "-"), ("adp", "1"), _USBSEP),
        (("xt60i", "+"), METAL, ("toucher une entretoise en laiton ou un trou taraudé", "touch a brass spacer or a threaded hole")), (("fb", "F1R"), METAL, None), (("xt60i", "-"), METAL, UNSURE)],
     ("Avec la platine v2.0, faites les mêmes contrôles sur son jack. Une seule réponse change : le − de la prise bipe avec `GND` de l'adaptateur.",
      "With the v2.0 saddle, do the same checks on its jack. Only one answer changes: the − of the inlet beeps with `GND` of the adapter.")),
]

_H = [41, 42, 43, 44, 45, 46] if KIT_HOMING else []
if KIT_HOMING:
    TESTS.append((("Capteurs du kit Home", "Sensors of the Homing kit"),
                  ("Alimentation débranchée. Chaque câble est soudé sur H1 et enfiché dans sa carte capteur. Touchez les pattes de `J1`, sur la carte capteur.", "Supply unplugged. Each cable is soldered to H1 and plugged into its sensor board. Touch the tails of `J1`, on the sensor board."), "D", _H, [], [],
                  [(("sra", "1"), ("h1", "1"), None), (("sra", "2"), ("h1", "7"), None), (("sra", "3"), ("h1", "1"), None), (("sra", "3"), ("h1", "7"), None), (("sra", "3"), ("h1", "3"), None), (("sra", "4"), ("h1", "3"), None),
                   (("sde", "1"), ("h1", "2"), None), (("sde", "2"), ("h1", "8"), None), (("sde", "3"), ("h1", "2"), None), (("sde", "3"), ("h1", "8"), None), (("sde", "3"), ("h1", "4"), None), (("sde", "4"), ("h1", "4"), None)]
                  + [(("h1", a), ("h1", b), n) for a, b, n in (("1", "2", ("normal : les deux sont la masse", "normal: both are ground")), ("7", "8", ("normal : les deux sont le +5 V", "normal: both are +5 V")), ("1", "7", None), ("1", "3", None), ("3", "4", None),
                                                               ("3", "5", None), ("2", "4", None), ("4", "6", None), ("5", "7", None), ("6", "8", None))],
                  ("Si un contact ne bipe pas avec la pastille prévue, les couleurs de ce câble sont différentes : fiez-vous aux contacts, pas aux couleurs.", "If a contact does not beep with its pad, the colours of this cable are different: trust the contacts, not the colours.")))


# ---------------------------------------------------------------- shapes for the four length drawings, in 0.1 mm
# Axes of the mount: x towards the bottom plate, y towards lateral plate B, z up along RA; DEC axis at z 700.
# SHAPES: outlines of the parts cut or seen in one view, read in the 3D models of the kits. fix: v2.0 mount, pul: pulleys, cr: cradle and guard.
# CURVES: centre lines of the wires, calculated with the lengths of BENCH (wire with stiffness, weight and contact with the parts).
# closed: cradle 10 mm out. home: cradle fully in. usb.long: 10 mm too much between the upper long tie and the adapter. The lower long tie closes on the cable where it lies: same curves.
# SHAPES_FOR: (mark or tie, cut) used in this calculation. --check refuses another length: the drawings would show wrong wires.
SHAPES_FOR = {"flange": (40, 85), "saddle": (43, 85), "in": (62, 107), "sad": (59, 92), "usb": (24, 130)}
SHAPES = {
    "side": {
        "pul": [
            "-160,390 -160,425 -95,425 -94,390",
            "95,390 94,390 95,425 220,425 220,390",
            "-160,472 -160,606 -115,605 -115,480 -120,480 -130,472",
            "-160,794 -160,910 -115,910 -115,795",
        ],
        "cr": [
            "390,390 388,390 388,435 430,478 433,475 433,420 435,410 455,430 455,490 460,492 495,492 497,485 497,390 431,390 430,405 415,390",
            "80,565 76,570 76,610 76,715 80,720 385,722 386,720 386,635 390,632 391,635 391,775 392,780 395,785 395,910 419,910 419,790 415,785 419,780 420,725 418,710 432,710 432,720 435,725 435,730 440,735 445,735 446,710 435,709 432,705 434,635 430,631 415,632 412,630 412,595 405,593 390,593 386,590 386,565",
            "101,600 105,597 130,597 133,600 133,610 130,615 105,615 101,610",
            "161,600 165,597 190,597 193,600 193,610 190,615 165,615 161,610",
            "221,600 225,597 250,597 253,600 253,610 250,615 225,615 221,610",
            "281,600 285,597 310,597 313,600 313,610 310,615 285,615 281,610",
            "282,645 310,644 313,650 312,660 310,662 285,662 282,660 281,650",
            "101,695 105,690 130,690 133,695 133,705 130,708 105,708 101,705",
            "161,695 165,690 190,690 193,695 193,705 190,708 165,708 161,705",
            "221,695 225,690 250,690 253,695 253,705 250,708 225,708 221,705",
            "435,812 432,830 433,910 493,910 493,820 490,815 440,815",
        ],
    },
    "plate": {
        "fix": [
            "-265,390 -267,390 -267,505 -270,510 -270,920 -35,920 -30,915 -30,535 -35,530 -80,530 -85,525 -85,390 -141,390 -141,505 -145,510 -210,510 -215,510 -219,505 -219,390",
            "140,390 137,390 137,505 135,510 136,585 140,590 185,590 190,588 191,565 195,560 260,560 260,579 253,585 252,600 255,603 285,603 290,600 290,590 289,585 282,580 281,565 285,560 310,560 310,485 280,485 275,483 250,485 249,490 245,495 220,495 219,505 215,510 190,510 190,390",
            "295,720 44,760 40,761 36,765 7,805 6,810 35,990 310,990 310,717",
            "-205,953 -207,965 -210,966 -225,966 -228,965 -227,960 -230,958 -235,960 -236,965 -240,966 -242,965 -245,959 -250,957 -270,957 -270,978 -220,978 -215,980 -215,990 -135,990 -140,973 -145,971 -160,971 -165,966 -172,965 -175,952 -180,955 -181,965 -185,966 -198,965 -200,954",
        ],
        "cr": [
            "35,390 32,390 31,720 35,725 45,725 45,735 50,740 50,780 35,791 35,810 31,815 31,910 35,915 40,915 40,945 35,946 35,950 35,957 40,960 40,985 35,990 50,990 50,915 55,911 60,913 60,990 310,990 310,885 305,890 300,885 305,880 300,875 300,865 305,860 310,865 310,875 310,390",
            "48,480 50,478 119,480 135,498 140,500 136,560 137,590 135,593 130,590 130,565 60,564 54,570 54,630 50,632",
            "55,730 60,725 100,725 100,730 105,735 120,735 120,784 100,783 95,785 90,783 75,785 65,783 60,790 60,812 55,814 50,810 50,735",
        ],
    },
    "top": {
        "fix": [
            "45,-170 41,-170 60,-44 62,-40 105,-9 440,-58 445,-60 478,-105 469,-170",
        ],
        "pul": [
            "-160,-170 -160,190 -115,190 -115,-170",
        ],
        "cr": [
            "455,32 452,35 452,45 455,48 495,48 497,45 497,35 495,33",
            "370,54 360,57 350,56 346,60 346,110 340,114 85,114 80,115 76,120 77,130 80,133 85,134 380,134 385,132 387,140 387,160 415,188 420,190 454,190 453,140 455,137 460,137 462,140 461,190 497,190 497,135 495,132 415,132 412,130 411,120 415,115 426,115 429,110 429,100 440,98 442,95 441,70 430,68 428,55 425,53",
        ],
    },
    "usb": {
        "fix": [
            "-400,390 -401,525 -405,530 -430,530 -433,535 -433,915 -430,920 -425,920 -400,920 -390,914 -355,914 -350,919 -345,920 -25,920 -20,915 -20,820 -45,820 -46,815 -46,615 -45,610 -20,610 -20,534 -25,530 -340,530 -345,525 -345,390",
            "265,724 44,760 40,761 36,765 7,805 6,810 37,1000 270,1000 270,724",
        ],
    },
    "usbtop": {
        "fix": [
            "-160,-510 -160,-490 -25,-490 -25,-445 -15,-440 -5,-440 5,-445 5,-490 165,-490 165,-510",
            "210,-510 210,-490 250,-490 250,-510",
            "235,-455 80,-431 60,-412 46,-395 29,-370 16,-345 15,-340 54,-80 75,-58 100,-38 125,-23 145,-14 250,-30 250,-458",
            "50,230 -5,230 -9,245 -10,270 250,270 250,230",
        ],
        "pul": [
            "-160,-228 -160,-90 -150,-90 -145,-95 -140,-90 -120,-90 -115,-95 -115,-220 -120,-220 -130,-228",
            "-160,90 -160,220 -115,220 -115,95 -120,90 -140,90 -145,95 -150,90",
            "-160,231 -160,247 -130,248 -125,245 -125,235 -130,231",
        ],
    },
}
CURVES = {
    "closed": {
        "5": "-42,25,360 -30,33,397 -12,39,433 12,43,465 50,42,502 82,37,526 114,32,549 161,27,575 197,24,592 235,23,606 260,25,615 285,29,621 324,39,627 337,39,627 350,36,626 374,25,622 419,-1,610 455,-15,599 493,-23,587 531,-22,573 553,-16,560 562,-11,551 568,-5,541 572,2,531 571,9,520 567,16,510 559,22,501 548,27,496 536,29,492 509,29,492",
        "6": "-5,3,369 8,7,434 26,12,485 38,15,508 53,19,530 80,25,559 101,29,575 136,32,596 160,31,607 221,23,633 260,25,645 285,29,651 311,36,655 337,39,657 362,31,655 385,18,650 418,-3,640 452,-23,629 487,-38,615 522,-47,596 542,-49,579 551,-49,568 562,-47,544 564,-46,531 562,-45,518 557,-43,507 548,-42,498 536,-41,492 509,-41,492",
        "13": "-188,-47,729 -97,-46,723 -19,-37,716 57,-22,709 221,20,693 311,37,686 350,38,686 389,34,691 415,30,691 428,28,690 454,26,683 489,27,665 519,31,640 536,38,621 543,43,611 552,54,589 555,66,566 552,72,555 547,77,544 539,81,535 529,84,528 517,85,524 490,85,524",
        "14": "-188,15,734 -111,30,741 -34,45,744 43,58,742 108,67,737 159,71,729 211,73,719 261,73,706 324,70,688 350,68,685 390,64,688 415,58,683 426,54,677 446,46,661 473,39,632 506,40,590 520,43,567 532,48,544 540,57,520 541,63,509 540,70,497 536,76,487 528,82,479 517,85,474 490,85,474",
    },
    "home": {
        "5": "-50,-10,369 -51,8,419 -49,15,445 -44,21,470 -36,24,495 -30,25,507 -15,25,529 14,22,555 37,19,570 60,16,581 110,15,599 161,22,613 199,33,622 224,39,626 237,39,627 250,36,627 285,18,621 319,-1,612 343,-11,605 380,-21,593 418,-22,578 442,-18,567 461,-10,552 468,-4,542 472,3,531 471,10,520 467,17,510 459,23,501 448,27,495 436,29,492 409,29,492",
        "6": "-26,-28,373 -40,-23,424 -44,-19,450 -45,-14,477 -43,-8,503 -37,-1,528 -26,6,551 -18,9,562 0,16,580 10,19,588 45,25,606 71,26,615 121,24,632 147,24,639 173,27,646 211,36,654 237,39,657 263,32,656 286,19,651 320,-1,641 356,-18,631 392,-31,618 426,-41,599 445,-44,581 453,-45,570 463,-45,545 464,-44,532 462,-43,519 457,-42,507 448,-41,498 436,-41,492 409,-41,492",
        "13": "-183,2,755 -160,-10,754 -138,-23,749 -117,-35,739 -98,-46,726 -70,-60,702 -42,-70,676 -22,-72,660 -11,-72,653 12,-67,642 36,-59,636 47,-53,634 70,-41,636 101,-19,645 152,14,669 175,25,677 199,33,682 224,38,685 237,39,686 276,34,689 315,27,691 341,25,687 366,26,679 399,29,658 427,34,631 442,42,611 448,47,600 454,59,578 452,72,555 447,77,545 439,81,535 429,84,528 417,85,524 390,85,524",
        "14": "-181,-49,699 -158,-40,707 -127,-18,717 -94,20,728 -70,51,733 -52,70,735 -21,93,735 15,108,735 54,111,734 92,107,729 129,98,720 200,77,694 224,71,688 250,67,685 290,62,687 315,56,683 327,53,678 348,45,663 376,39,635 393,39,614 408,40,592 421,43,569 432,48,545 440,57,521 441,63,509 440,69,498 436,76,487 428,82,479 417,85,474 390,85,474",
        "7": "451,60,873 460,49,870 466,32,866 472,20,858 478,12,847 483,7,834 485,5,819 486,7,788 485,12,742 479,13,712 474,11,698 467,9,685 448,5,661 437,4,650 412,3,632 386,7,617 372,10,611 344,19,603 330,25,601 316,31,600 289,44,605 251,65,622 237,69,627 222,71,629 177,69,627 162,66,628 118,53,634 87,51,636 72,51,634 58,51,629 45,52,621 34,52,610 28,52,597 25,51,582 28,49,567 35,47,554 45,44,543 57,41,535 71,38,528 130,30,513 144,29,508 171,29,492",
        "8": "451,60,909 459,49,903 463,31,899 467,18,892 470,5,884 474,-5,873 477,-13,860 479,-19,846 482,-24,815 481,-24,799 477,-19,769 469,-12,740 463,-9,726 445,-4,700 412,-2,668 386,3,650 373,7,643 346,19,633 318,32,630 290,46,635 251,65,652 237,69,657 207,72,659 177,69,657 162,66,658 148,60,659 121,45,661 96,27,656 84,19,650 73,11,642 64,4,632 57,-2,620 51,-6,606 48,-9,592 47,-12,577 49,-14,561 54,-16,547 62,-19,534 72,-22,524 85,-26,517 130,-39,512 144,-41,508 171,-41,492",
        "9": "451,60,806 448,21,786 444,-2,769 443,-21,747 443,-28,734 446,-33,706 447,-33,677 443,-28,648 433,-18,622 426,-12,612 408,4,595 397,12,590 374,28,585 361,37,586 337,52,591 264,90,620 251,95,624 237,99,627 222,100,628 177,99,627 148,100,621 107,103,607 94,101,601 82,97,594 73,91,584 68,84,573 68,76,561 73,70,549 81,65,539 93,63,531 106,65,526 133,75,523 160,85,524 190,85,524",
        "10": "451,60,842 455,49,837 457,31,833 455,4,824 453,-22,810 453,-43,791 451,-58,767 449,-62,753 446,-64,739 441,-63,725 436,-60,712 429,-55,701 421,-48,691 401,-34,676 366,-11,665 333,17,660 314,39,658 288,73,658 264,90,658 237,99,657 207,100,658 177,99,657 149,93,651 137,88,645 126,84,637 116,79,626 109,76,614 104,75,601 101,76,587 98,80,573 98,89,545 101,92,531 106,93,517 113,93,504 123,91,493 134,89,484 146,86,478 160,85,474 190,85,474",
    },
    "usb": {
        "ok": "-178,46,706 -148,44,715 -119,39,725 -90,31,735 -63,18,745 -38,1,753 -16,-20,758 1,-46,757 8,-60,754 14,-74,750 20,-102,738 22,-115,730 21,-140,710 16,-171,675 0,-217,612 -7,-236,589 -16,-271,558 -19,-299,544 -21,-329,536 -20,-345,535 -18,-360,537 -16,-375,542 -12,-389,549 -8,-400,558 -3,-410,569 2,-418,582 7,-423,596 11,-426,610 18,-424,641 20,-414,671 19,-407,685 13,-390,710 8,-380,721 -4,-358,740 -15,-333,755 -24,-305,766 -35,-261,779 -42,-216,792 -44,-173,810 -43,-146,827 -41,-123,848 -40,-114,860 -38,-98,887 -36,-89,917 -35,-86,933 -35,-85,964",
        "long": "-177,46,706 -132,41,720 -104,34,731 -76,23,742 -51,8,752 -27,-12,759 -8,-36,762 7,-63,759 12,-77,754 19,-105,741 21,-117,732 21,-140,710 17,-166,671 6,-202,601 0,-218,575 -6,-238,552 -11,-263,533 -16,-292,522 -17,-308,520 -18,-323,520 -18,-338,523 -18,-353,529 -17,-366,537 -15,-378,548 -13,-388,560 -7,-401,588 0,-405,618 7,-403,649 12,-397,679 13,-390,710 12,-388,725 4,-384,756 -9,-379,784 -27,-371,808 -48,-357,827 -69,-338,839 -78,-326,843 -87,-313,845 -99,-284,845 -105,-254,842 -104,-223,838 -98,-192,836 -87,-163,839 -74,-136,848 -67,-124,856 -53,-105,876 -47,-98,889 -39,-88,917 -36,-86,933 -35,-85,964",
    },
}


# ---------------------------------------------------------------- checks
class Net:
    """Groups of pins joined together (union-find)."""

    def __init__(self):
        self.p = {}

    def find(self, x):
        self.p.setdefault(x, x)
        while self.p[x] != x:
            x = self.p[x]
        return x

    def join(self, a, b):
        self.p[self.find(a)] = self.find(b)

    def same(self, a, b):
        return self.find(a) == self.find(b)


def build(wires, mates, fuses, cfg="D", change=None):
    """change: wires connected in another way, for the mistakes of faults(). None = the wire is missing."""
    n = Net()
    for a, b in COPPER:
        n.join(a, b)
    for w in wires:
        if (w, cfg) not in INLINE:
            e = (change or {}).get(w, ends(W[w], cfg))
            if e:
                n.join(*e)
    for m in mates:
        x, y, pins = MATES[m]
        for i, j in pins.items():
            n.join((x, i), (y, j))
    for f in fuses:
        n.join(*FUSED[f])
    return n


def results():
    """The multimeter table: the expected answers are computed from the wires, not typed."""
    out = []
    for title, state, cfg, wires, mates, fuses, pairs, foot in TESTS:
        n = build(wires, mates, fuses, cfg)
        out.append((title, state, [(a, b, None if note == UNSURE else n.same(a, b), note) for a, b, note in pairs], foot))
    return out


def faults(cfg, wires):
    """Likely mistakes: a wire missing or broken, a wire on an empty contact, two wires swapped on one connector."""
    for i, n in enumerate(wires):
        e = ends(W[n], cfg)
        yield "wire %d missing" % n, {n: None}
        for k in (0, 1):
            c = e[k][0]
            for p, v in C[c]["pins"].items():
                if v[2] is None:
                    yield "wire %d on the empty contact %s of %s" % (n, p, c), {n: ((c, p), e[1 - k])}
            for m in wires[i + 1:]:
                g = ends(W[m], cfg)
                for q in (0, 1):
                    if g[q][0] == c:
                        yield "wires %d and %d swapped at %s" % (n, m, c), {n: (g[q], e[1 - k]), m: (e[k], g[1 - q])}


def unseen():
    """Mistakes that no multimeter table would show. Two wires on the same copper (braid 15 and wire 16) may be swapped, or one may be cut: no table can show it, the page says so."""
    pins = [(c, p) for c in C for p in C[c]["pins"]]
    out = []
    for cfg, wires in (("D", [1, 2, 3] + _F + _B + _S + _H), ("C", _L), ("B", _O)):
        def answers(change):
            return [build(w, m, f, c, change).same(a, b) for _, _, c, w, m, f, pairs, _ in TESTS if c == cfg for a, b, note in pairs if note != UNSURE]

        def groups(change):
            n, g = build(wires, [], list(FUSED), cfg, change), {}
            for x in pins:
                g.setdefault(n.find(x), []).append(x)
            return sorted(map(sorted, g.values()))
        good, same = answers({}), groups({})
        for name, change in faults(cfg, wires):
            if groups(change) != same and answers(change) == good:
                out.append("configuration %s: no multimeter check shows this mistake: %s" % (cfg, name))
    return out


def check():
    err = []
    for w in W.values():
        for c, p in [w["a"], w["b"]] + list(w["alt"].values()):
            if c not in C or p not in C[c]["pins"]:
                err.append("wire %s: end without a known pin: %s %s" % (w["n"], c, p))
            elif C[c]["pins"][p][2] is None:
                err.append("wire %s ends on %s %s, which must stay empty" % (w["n"], c, p))
    if err:
        return err
    for cfg in CONFIGS:
        wires = [n for n, w in W.items() if cfg in w["cfg"]]
        mates = [m for m, (x, y, _) in MATES.items() if m in ("IN1", "U13", "SADDLE") or cfg in "BD"]
        net = build(wires, mates, [], cfg)
        names = {}
        for c, d in C.items():
            for p, (_, _, nn) in d["pins"].items():
                if nn:
                    names.setdefault(net.find((c, p)), {}).setdefault(ALIAS.get(nn, nn), []).append("%s.%s" % (c, p))
        for n in wires:
            nn = ALIAS.get(W[n]["net"], W[n]["net"])
            if (n, cfg) not in INLINE:
                names.setdefault(net.find(W[n]["a"]), {}).setdefault(nn, []).append("wire %s" % n)
        for g in names.values():
            if len(g) > 1:
                err.append("configuration %s: two nets on one pin: %s" % (cfg, g))
        # wire size and connector rating against the fuse that protects them
        for n in wires:
            w = W[n]
            if w["prot"]:
                # the first fuse of the list alone must protect the wire: the other one may be missing
                a = next(FUSES[f][cfg] for f in w["prot"] if cfg in FUSES[f])
                if w["awg"]:
                    # normal current: with ordinary 105 degC insulation. Fuse: with the insulation that the page asks for
                    cool, hot = allowed(w)
                    if hot is None or a > hot:
                        err.append("configuration %s: wire %s, %s AWG, is too thin for its %s A fuse" % (cfg, n, w["awg"], a))
                    elif amps(w, cfg) > cool:
                        err.append("configuration %s: wire %s, %s AWG, is too thin for its %s A" % (cfg, n, w["awg"], amps(w, cfg)))
                for c, p in ends(w, cfg):
                    r = C[c]["rating"]
                    if r and a > r:
                        err.append("configuration %s: %s is rated %s A, behind a %s A fuse" % (cfg, c, r, a))
                i = amps(w, cfg)
                if i and i > a and cfg in "BD":
                    err.append("configuration %s: wire %s carries %s A behind a %s A fuse" % (cfg, n, i, a))
            elif not w["why"]:
                err.append("wire %s has no fuse and no reason given" % n)
            if w["cut"] and w["need"] and w["need"] > w["cut"]:
                err.append("wire %s: %s mm cut, %s mm needed" % (n, w["cut"], w["need"]))
    for k, b in BENCH.items():       # the accepted ranges, and the marks before the cuts
        for a in ("mark", "cut", "up", "below"):
            if a + "_ok" in b and not b[a + "_ok"][0] <= b[a] <= b[a + "_ok"][1]:
                err.append("lengths, %s: %s %s mm is out of its range %s" % (k, a, b[a], b[a + "_ok"]))
        if b.get("mark", 0) >= b["cut"] or b.get("mark", 99) < SLEEVE:
            err.append("lengths, %s: the mark must come after the sleeve and before the cut" % k)
        for n in b["wires"]:
            if n not in W or not set(b["cfg"]) <= set(W[n]["cfg"]):
                err.append("lengths, %s: wire %s is not in configuration %s" % (k, n, b["cfg"]))
    for k, v in SHAPES_FOR.items():
        now = (BENCH[k].get("mark", BENCH[k].get("tie")), BENCH[k]["cut"])
        if now != v:
            err.append("lengths, %s: %s, but the shapes of the length drawings were calculated for %s. Calculate CURVES again, then change SHAPES_FOR" % (k, now, v))
    u = BENCH["usb"]
    if u["tie"] + u["loop"] + u["up"] + u["bare"] != u["cut"]:
        err.append("USB cable: the four parts do not make %s mm" % u["cut"])
    return err + unseen()


def totals(cfg):
    """Wire cut, in mm, from the cutting list: {(awg, colour): mm}. Wires 2 to 19; wire 1 is counted in wire 2."""
    t = {}
    for w in W.values():
        if w["n"] == 16 and cfg in w["cfg"]:
            t["usb"] = w["cut"]
        if cfg in w["cfg"] and w["awg"] in (14, 16, 18) and w["cut"] and w["n"] != 1:
            k = (w["awg"], w["col"])
            t[k] = t.get(k, 0) + w["alt_cut"].get(cfg, w["cut"])
    return t


# ================================================================ generator
FONT = "Arial, Helvetica, 'Liberation Sans', 'DejaVu Sans', sans-serif"
NB = "\u00a0"
MIN_PX = 13
PX_MM = 96 / 25.4        # px in one mm, for the drawing at true size
# Widths of the Helvetica letters, in 1/1000 of the size (same widths as Arial and Liberation Sans)
_AFM = {}
for _w, _s in ((278, " !,./:;I[]\\ft·"), (355, "\"-"), (556, "#$0123456789?_abdeghnopquL–µ«»"), (889, "%"), (667, "&ABEKPSVXY"), (333, "()`r"),
               (389, "*"), (584, "+<=>~×−±"), (722, "CDHNRUw"), (611, "FTZ"), (778, "GOQØΩ"), (500, "Jcksvxyz"), (833, "Mm"), (944, "Wœ"), (222, "ijl"),
               (260, "|"), (1015, "@"), (191, "'’"), (400, "°"), (1000, "→←…—"), (549, "≤≥≈"), (333, "²"), (334, "{}")):
    for _ch in _s:
        _AFM[_ch] = _w
_AFM["-"] = 333


def width(s, size, bold=False):
    t = 0
    for ch in unicodedata.normalize("NFC", s):
        if ch == NB:
            ch = " "
        if ch not in _AFM:
            ch = unicodedata.normalize("NFD", ch)[0]
        t += _AFM[ch]
    return t * size / 1000 * (1.08 if bold else 1.02)


def wrap(s, maxw, size, bold=False):
    rows, row = [], ""
    for word in s.split(" "):
        t = (row + " " + word).strip()
        if row and width(t, size, bold) > maxw:
            rows.append(row)
            row = word
        else:
            row = t
    return rows + [row]


UNITS = "mm²|mm|cm|m|AWG|A|V|µF|nF|Ω|W"


def typo(s, lang):
    """French decimal commas and no-break spaces."""
    if lang == 0:
        s = re.sub(r"(?<![\w.])(\d+)\.(\d+)(?=[ \u00a0]*(?:×|(?:%s)(?!\w))| (?:à|ou) \d+(?:\.\d+)?[ \u00a0]*(?:%s)(?!\w))" % (UNITS, UNITS), r"\1,\2", s)
        s = re.sub(r" (?=[:;?!»](?:[\s*|)]|$))", NB, s).replace("« ", "«" + NB)
    return re.sub(r"(?<=\d) (?=(?:%s)(?!\w))" % UNITS, NB, s)


def tr(s, lang):
    return typo(s if isinstance(s, str) else s[lang], lang)


def mm(v):
    """Length of a wire as text."""
    if v is None:
        return ""
    if v < 200:
        return "%g mm" % v
    return ("%.1f m" if v > 1000 else "%.2f m") % (math.ceil(v / (100 if v > 1000 else 10)) / (10 if v > 1000 else 100))


def cut(w):
    if w["cut"] is None:
        return ""
    return ("≈ " if w["about"] else "") + ("%d mm" % w["cut"] if w["about"] else mm(w["cut"]))


def num(v, lang):
    """A bare number: 66,5 in French."""
    return ("%g" % v).replace(".", "," if lang == 0 else ".")


def size(w):
    return "%d AWG" % w["awg"] if w["awg"] else ""


INK, GREY, BLUE, RED = "#1a1a1a", "#4a4f55", "#0b3d91", "#b3151b"
Z_FIX, Z_BODY, Z_SAD, Z_OUT = "#e9ebee", "#e6f0fb", "#fdf0dc", "#f7f7f7"
FUSE_COL = {3: "#7b3fa0", 5: "#a5702a", 10: "#c62828", 15: "#1f5fd0"}


class Dwg:
    """One drawing. It keeps the place of every text and line, to refuse overlaps."""

    def __init__(self, name, lang):
        self.name, self.lang = name, lang
        self.out, self.texts, self.segs, self.wires, self.dots, self.masks = [], [], [], [], [], []
        self.ox = self.oy = 0
        self.minsize = 99
        self.win = None          # window in use: nothing is drawn or noted outside it

    def at(self, x, y):
        self.ox, self.oy = x, y
        return self

    def raw(self, s):
        self.out.append(s)

    def text(self, x, y, s, size=14, anchor="start", bold=False, col=INK, maxw=None, italic=False):
        s = tr(s, self.lang)
        x, y = x + self.ox, y + self.oy
        w = width(s, size, bold)
        self.minsize = min(self.minsize, size)
        if maxw and w > maxw:
            self.texts.append((x, y, x, y, "TOO WIDE (%d > %d): %s" % (w, maxw, s), 0))
        x0 = {"start": x, "middle": x - w / 2, "end": x - w}[anchor]
        self.texts.append((x0, y - 0.74 * size, x0 + w, y + 0.22 * size, s, len(self.out)))
        self.raw('<text x="%g" y="%g" font-size="%g"%s%s%s fill="%s">%s</text>' % (
            round(x, 1), round(y, 1), size, "" if anchor == "start" else ' text-anchor="%s"' % anchor, ' font-weight="bold"' if bold else "",
            ' font-style="italic"' if italic else "", col, html.escape(s, quote=False)))
        return w

    def lines(self, x, y, items, size=14, lh=None, **k):
        lh = lh or round(size * 1.32)
        for i, s in enumerate(items):
            self.text(x, y + i * lh, s, size, **k)
        return y + len(items) * lh

    def para(self, x, y, s, maxw, size=14, lh=None, **k):
        """Text cut into lines that fit in maxw. Returns the y of the next line."""
        return self.lines(x, y, wrap(tr(s, self.lang), maxw, size, k.get("bold", False)), size, lh, **k)

    def _seg(self, x0, y0, x1, y1, hw, tag):
        x0, y0, x1, y1 = min(x0, x1) - hw, min(y0, y1) - hw, max(x0, x1) + hw, max(y0, y1) + hw
        if self.win:
            x0, y0, x1, y1 = max(x0, self.win[0]), max(y0, self.win[1]), min(x1, self.win[2]), min(y1, self.win[3])
            if x0 >= x1 or y0 >= y1:
                return
        self.segs.append((x0, y0, x1, y1, tag, len(self.out)))

    def rect(self, x, y, w, h, fill="#fff", stroke="#333", sw=1.4, rx=4, dash=None):
        x, y = x + self.ox, y + self.oy
        self.raw('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s"%s/>' % (
            x, y, w, h, rx, fill, "" if not stroke else ' stroke="%s" stroke-width="%g"%s' % (stroke, sw, ' stroke-dasharray="%s"' % dash if dash else "")))
        if fill != "none":
            self.masks.append((x, y, x + w, y + h, len(self.out)))
        if stroke:
            for a in ((x, y, x + w, y), (x, y + h, x + w, y + h), (x, y, x, y + h), (x + w, y, x + w, y + h)):
                self._seg(*a, sw / 2, "box")

    def circle(self, x, y, r, fill="#fff", stroke="#333", sw=1.4):
        self.raw('<circle cx="%g" cy="%g" r="%g" fill="%s" stroke="%s" stroke-width="%g"/>' % (x + self.ox, y + self.oy, r, fill, stroke, sw))

    def poly(self, pts, fill="#fff", stroke="#333", sw=1.4):
        self.raw('<path d="M%s Z" fill="%s" stroke="%s" stroke-width="%g" stroke-linejoin="round"/>' % (
            " L".join("%g %g" % (round(a + self.ox, 1), round(b + self.oy, 1)) for a, b in pts), fill, stroke, sw))

    def line(self, pts, col="#333", sw=1.4, dash=None, tag="line"):
        q = [(a + self.ox, b + self.oy) for a, b in pts]
        self.raw('<path d="M%s" fill="none" stroke="%s" stroke-width="%g"%s/>' % (" L".join("%g %g" % (round(a, 1), round(b, 1)) for a, b in q), col, sw, ' stroke-dasharray="%s"' % dash if dash else ""))
        for (a, b), (c, d) in zip(q, q[1:]):
            self._seg(a, b, c, d, sw / 2, tag)

    def wire(self, pts, col, net, sw=5, cross=False):
        """A wire: its real colour with a dark outline. cross=True: it may pass over another one."""
        q = [(a + self.ox, b + self.oy) for a, b in pts]
        d = "M" + " L".join("%g %g" % (round(a, 1), round(b, 1)) for a, b in q)
        name, fill = COLOURS[col]
        if cross:
            self.raw('<path d="%s" fill="none" stroke="#fff" stroke-width="%g"/>' % (d, sw + 6))
        self.raw('<path d="%s" fill="none" stroke="#111" stroke-width="%g" stroke-linejoin="round"/>' % (d, sw + 2))
        if col != "black":
            self.raw('<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linejoin="round"%s/>' % (d, fill, sw, ' stroke-dasharray="7 4"' if col in ("?", "braid") else ""))
        for (a, b), (c, e) in zip(q, q[1:]):
            if abs(a - c) > 0.01 and abs(b - e) > 0.01:
                self.texts.append((0, 0, 0, 0, "SLANTED WIRE %s" % net, 0))
            self._seg(a, b, c, e, sw / 2 + 1, "wire " + net)
            self.wires.append((min(a, c), min(b, e), max(a, c), max(b, e), net, cross))

    # ---- pieces of the 3D model, at scale
    def window(self, x, y, lim, k):
        """A window on the 3D model. lim: u0, u1, v0, v1 in mm, k: px in one mm. Returns the two scales."""
        w, h = (lim[1] - lim[0]) * k, (lim[3] - lim[2]) * k
        self.rect(x, y, w, h, "#fff", None, 0, 0)
        self.win = (x + self.ox, y + self.oy, x + w + self.ox, y + h + self.oy)
        n = "w%d" % len(self.out)
        self.raw('<clipPath id="%s"><rect x="%g" y="%g" width="%g" height="%g"/></clipPath><g clip-path="url(#%s)">' % (n, x + self.ox, y + self.oy, w, h, n))
        return (lambda u: x + (u - lim[0]) * k), (lambda v: y + (lim[3] - v) * k)

    def close(self):
        """End of the window, with its frame."""
        x0, y0, x1, y1 = self.win
        self.win = None
        self.raw("</g>")
        self.rect(x0 - self.ox, y0 - self.oy, x1 - x0, y1 - y0, "none", "#555", 1.4, 0)

    def _path(self, q, hw, tag):
        """Notes a line of any direction, in small pieces, for the check of the texts."""
        for (a, b), (c, e) in zip(q, q[1:]):
            n = max(1, int(max(abs(a - c), abs(b - e)) // 7))
            for i in range(n):
                self._seg(a + (c - a) * i / n, b + (e - b) * i / n, a + (c - a) * (i + 1) / n, b + (e - b) * (i + 1) / n, hw, tag)

    def shape(self, rings, U, V, fill, stroke, sw=1.0, dash=None, tag="part"):
        """Outlines with their holes."""
        d = ""
        for r in rings:
            q = [(U(a) + self.ox, V(b) + self.oy) for a, b in r]
            d += "M" + " L".join("%g %g" % (round(a, 1), round(b, 1)) for a, b in q) + " Z "
            self._path(q + q[:1], sw / 2, tag)
        self.raw('<path d="%s" fill="%s" fill-rule="evenodd" stroke="%s" stroke-width="%g" stroke-linejoin="round"%s/>' % (d.strip(), fill, stroke, sw, ' stroke-dasharray="%s"' % dash if dash else ""))

    def rope(self, pts, col, w, dash=None, tag="wire"):
        """A wire of any shape: w is its width in px."""
        q = [(a + self.ox, b + self.oy) for a, b in pts]
        d = "M" + " L".join("%g %g" % (round(a, 1), round(b, 1)) for a, b in q)
        for c, x in ((INK, w + 2), (col, w)):
            self.raw('<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linejoin="round"%s/>' % (d, c, x, ' stroke-dasharray="%s"' % dash if dash else ""))
        self._path(q, w / 2 + 1, tag)

    def lead(self, x0, y0, x1, y1, col=INK):
        """Thin line from a name to the thing, with a dot on the thing."""
        q = [(x0 + self.ox, y0 + self.oy), (x1 + self.ox, y1 + self.oy)]
        for c, w in (("#fff", 3.4), (col, 1.2)):
            self.raw('<path d="M%g %g L%g %g" fill="none" stroke="%s" stroke-width="%g"/>' % (*q[0], *q[1], c, w))
        self.circle(x1, y1, 2.6, col, "#fff", 0.8)
        self._path(q, 0.8, "leader")

    def label(self, x, y, items, anchor="start", size=13, bold=False, col=INK, to=None):
        """Name on a white patch, that may lie over a part. to: ends of the thin lines."""
        items = [tr(t, self.lang) for t in ([items] if isinstance(items, (str, tuple)) else items)]
        w, lh = max(width(t, size, bold) for t in items), round(size * 1.25)
        x0 = {"start": x, "middle": x - w / 2, "end": x - w}[anchor]
        y0, h = y - size * 0.86, lh * (len(items) - 1) + size * 1.18
        for a, b in to or ():
            px, py = min(max(a, x0), x0 + w), min(max(b, y0), y0 + h)
            self.lead(px, py, a, b, col)
        self.rect(x0 - 3, y0, w + 6, h, "#fff", None, 0, 2)
        self.lines(x, y, items, size, lh, anchor=anchor, bold=bold, col=col)

    def pill(self, x, y, s):
        """Numbers of two wires."""
        w = width(s, 13, True) + 12
        self.rect(x - w / 2, y - 10, w, 20, "#fff", INK, 1.6, 10)
        self.text(x, y + 5, s, 13, "middle", True)

    def bar(self, x, y, k, n=10):
        """Scale: n mm."""
        self.line([(x, y - 5), (x, y), (x + n * k, y), (x + n * k, y - 5)], INK, 1.8)
        self.label(x + n * k / 2, y - 7, "%d mm" % n, "middle")

    def num(self, x, y, n, r=11):
        """Number of a wire, in a disc laid on the wire."""
        self.circle(x, y, r, "#fff", INK, 1.6)
        s = str(n)
        self.raw('<text x="%g" y="%g" font-size="13" font-weight="bold" text-anchor="middle" fill="%s">%s</text>' % (x + self.ox, y + self.oy + 4.6, INK, s))
        self.dots.append((x + self.ox - r, y + self.oy - r, x + self.ox + r, y + self.oy + r, "disc " + s))

    def tag(self, x, y, s, fill="#0b3d91"):
        """Small filled box with a letter or a word: blue for a passage, brown for a tie. Returns its width."""
        s = tr(s, self.lang)
        w = max(26, round(width(s, 13, True) + 10))
        self.raw('<rect x="%g" y="%g" width="%g" height="20" rx="4" fill="%s"/>' % (x + self.ox - w / 2, y + self.oy - 10, w, fill))
        self.raw('<text x="%g" y="%g" font-size="13" font-weight="bold" text-anchor="middle" fill="#fff">%s</text>' % (x + self.ox, y + self.oy + 4.6, s))
        self.dots.append((x + self.ox - w / 2, y + self.oy - 10, x + self.ox + w / 2, y + self.oy + 10, "tag " + s))
        return w

    def pad(self, x, y, square=False, r=6):
        if square:
            self.raw('<rect x="%g" y="%g" width="%g" height="%g" fill="#ffd95a" stroke="#333" stroke-width="1.4"/>' % (x + self.ox - r, y + self.oy - r, 2 * r, 2 * r))
        else:
            self.circle(x, y, r, "#ffd95a")
        self.raw('<circle cx="%g" cy="%g" r="2.4" fill="#333"/>' % (x + self.ox, y + self.oy))
        self.dots.append((x + self.ox - r, y + self.oy - r, x + self.ox + r, y + self.oy + r, "pad"))

    def fuse(self, x, y, name, amp, w=64, h=36):
        """A fuse box, drawn on the wire, with its rating."""
        self.rect(x - w / 2, y - h / 2, w, h, "#fff", FUSE_COL[amp], 3)
        self.text(x, y - 3, name, 14, "middle", True)
        self.text(x, y + 13, "%d A" % amp, 14, "middle", True, FUSE_COL[amp])

    # -------------------------------------------------------- checks
    def check(self, w, h):
        err = []

        def hit(a, b, m=0.0):
            return a[0] < b[2] - m and b[0] < a[2] - m and a[1] < b[3] - m and b[1] < a[3] - m
        if self.minsize < MIN_PX:
            err.append("text of %s px, minimum %s" % (self.minsize, MIN_PX))
        for i, a in enumerate(self.texts):
            if a[4].startswith(("TOO WIDE", "SLANTED")):
                err.append(a[4])
            if a[0] < 4 or a[1] < 2 or a[2] > w - 4 or a[3] > h - 2:
                err.append("text out of the drawing: %r" % a[4])
            err += ["two texts overlap: %r / %r" % (a[4], b[4]) for b in self.texts[i + 1:] if hit(a, b, 0.5)]
            boxes = [m for m in self.masks if m[0] <= a[0] and m[1] <= a[1] and m[2] >= a[2] and m[3] >= a[3] and m[4] <= a[5]]
            err += ["text over a %s: %r" % (b[4], a[4]) for b in self.segs if hit(a, b, 0.3) and not any(m[4] > b[5] for m in boxes)]
            err += ["text over a %s: %r" % (b[4], a[4]) for b in self.dots if hit(a, b, 0.5)]
        for i, a in enumerate(self.dots):
            err += ["%s over %s" % (a[4], b[4]) for b in self.dots[i + 1:] if hit(a, b, 0.5)]
        for i, a in enumerate(self.wires):
            for b in self.wires[i + 1:]:
                if a[4] != b[4] and not (a[5] or b[5]) and hit((a[0] - 1, a[1] - 1, a[2] + 1, a[3] + 1), b):
                    err.append("wires cross: %s / %s near %d, %d" % (a[4], b[4], a[0], a[1]))
        return ["%s, %s: %s" % (self.name, "fr" if self.lang == 0 else "en", e) for e in dict.fromkeys(err)]

    def svg(self, w, h, title, page=None, exact=False):
        """page: None for the web, or (width, height, margin) in mm of a sheet that holds the drawing, in its middle. exact: true size on paper."""
        dim, box = 'width="%g" height="%g"' % (w, h), "0 0 %g %g" % (w, h)
        if exact:
            dim = 'width="%.4gmm" height="%.4gmm"' % (w / PX_MM, h / PX_MM)
        if page:
            pw, ph, m = page
            k = PX_MM if exact else max(w / (pw - 2 * m), h / (ph - 2 * m))        # px in one mm
            dim, box = 'width="%gmm" height="%gmm"' % page[:2], "%g %g %g %g" % ((w - pw * k) / 2, (h - ph * k) / 2, pw * k, ph * k)
        return ('<svg xmlns="http://www.w3.org/2000/svg" %s viewBox="%s" font-family="%s" role="img">\n<title>%s</title>\n'
                '<rect x="-5000" y="-5000" width="20000" height="20000" fill="#ffffff"/>\n%s\n</svg>\n' % (dim, box, FONT, html.escape(tr(title, self.lang)), "\n".join(self.out)))


# ---------------------------------------------------------------- drawing 1: the whole mount
PW = 900                 # width of a panel, in px: the width of a page on GitHub
NEVER = ("Conçu et calculé, jamais construit ni essayé.", "Designed and calculated, never built or tested.")


H1_IS = ("H1 : capteurs du kit Home, voir leur dessin.", "H1: sensors of the Homing kit, see their drawing.") if KIT_HOMING else ("H1 : vide, sauf avec le kit Home.", "H1: empty, except with the Homing kit.")


def wv(d, n, x, y0, y1, bub=None, **k):
    """Vertical wire n of the table, with its number."""
    d.wire([(x, y0), (x, y1)], W[n]["col"], str(n), **k)
    if bub:
        d.num(x, bub, n)


def spec(n, *more):
    """'16 AWG · 0.26 m' for a wire."""
    w = W[n]
    return " · ".join([t for t in (size(w), cut(w)) if t] + list(more))


def sect(n):
    a = AWG[W[n]["awg"]]
    return "%.2f mm²" % a[0] + (", Ø %.1f mm" % a[1] if a[1] else "")


X_SAD, X_IN1 = (60, 112), (322, 366)          # columns of the wires that go through both panels


def ov_top(d):
    """Saddle, DEC tube, main board, motors, brake. 900 x 905."""
    # moving part 1: the saddle
    d.rect(10, 0, 880, 246, Z_SAD, "#c9a15a", 1.2, 8)
    d.text(24, 24, ("NOUVELLE PLATINE : tourne avec l'axe DEC", "NEW SADDLE: turns with the DEC axis"), 15, bold=True)
    d.rect(22, 104, 428, 112, "#fff", "#2e7d32", 1.8)
    d.text(200, 208, ("Carte 12 V de la platine", "12 V board of the saddle"), 14, bold=True)
    for x, w, a, b in ((130, 90, ("XT60 (J2)", "XT60 (J2)"), ("sortie", "outlet")), (236, 96, ("jack J3", "jack J3"), ("4 A au plus", "4 A at most")), (346, 96, ("jack J4", "jack J4"), ("4 A au plus", "4 A at most"))):
        d.rect(x, 52, w, 52, "#fff7d6", "#a07800")
        d.text(x + w / 2, 72, a, 14, "middle", True)
        d.text(x + w / 2, 92, b, 13, "middle")
    red = COLOURS["red"][1]
    d.line([(60, 182), (60, 170), (394, 170), (394, 104)], red, 3)
    for x in (175, 284):
        d.line([(x, 170), (x, 104)], red, 3)
        d.circle(x, 170, 3.5, red, red)
    for x, f in ((284, "F4"), (394, "F5")):
        d.rect(x - 38, 126, 76, 24, "#fff", FUSE_COL[5], 2.4)
        d.text(x, 143, "%s  %d A" % (f, JACK_FUSE), 13, "middle", True, FUSE_COL[5])
    d.text(200, 190, ("F4 et F5 : soudés", "F4 and F5: soldered"), 13, maxw=240)
    # USB board
    d.rect(486, 104, 392, 112, "#fff", "#2e7d32", 1.8)
    d.rect(616, 52, 130, 52, "#fff7d6", "#a07800")
    d.text(681, 72, "USB-C (J1)", 14, "middle", True)
    d.text(681, 92, ("un seul ordinateur", "one computer only"), 13, "middle")
    d.text(682, 128, ("Carte USB de la platine", "USB board of the saddle"), 14, "middle", True)
    ux = {15: 526, 16: 592, 17: 658, 18: 724, 19: 790}
    for n, x in ux.items():
        p = W[n]["a"][1]
        d.text(x, 150, p, 13, "middle", True)
        d.text(x, 166, C["usbb"]["pins"][p][0], 13, "middle")
    # tube
    d.rect(26, 262, 848, 62, "#ffffff", "#555", 2, 10, "9 6")
    d.text(130, 284, ("TUBE DEC, dans l'arbre creux", "DEC TUBE, in the hollow shaft"), 14, bold=True)
    d.text(130, 302, ("Ø intérieur 14.0 mm, long de 66 mm.", "Inside Ø 14.0 mm, 66 mm long."), 13)
    d.text(130, 318, ("Les fils s'y tordent : DEC de −180° à +180°", "The wires twist here: DEC from −180° to +180°"), 13)
    # moving part 2: the body
    d.poly([(10, 905), (10, 348), (18, 340), (882, 340), (890, 348), (890, 905)], Z_BODY, Z_BODY, 0)
    d.line([(10, 905), (10, 348), (18, 340), (882, 340), (890, 348), (890, 905)], "#7fa6d6", 1.2)
    # wires of the saddle
    for n, x, p in ((13, 60, "+"), (14, 112, "−")):
        wv(d, n, x, 186, 905, 232)
        d.pad(x, 186)
        if n == 13:         # on the left: no doubt about which pad is the +
            d.lines(50, 186, [W[n]["b"][1], p], 13, anchor="end", bold=True)
        else:
            d.text(x + 12, 191, W[n]["b"][1] + " " + p, 13, bold=True)
    d.lines(126, 366, [spec(13) + " *", sect(13), bench("puis couper à %(saddle.cut)s mm", "then cut %(saddle.cut)s mm"), ("du bout du tube *", "past the tube *")], 13)
    for n, x in ux.items():
        wv(d, n, x, 186, 414, 232)
        d.pad(x, 186)
    d.lines(510, 366, [("Câble USB blindé, un seul :", "One shielded USB cable:"), spec(16) + " **", bench("puis à %(usb.cut)s mm du tube", "then %(usb.cut)s mm past the tube")], 13, anchor="end")
    # adapter
    d.rect(490, 404, 384, 60, "#fff", "#2e7d32", 1.8)
    d.lines(480, 424, [("Adaptateur USB PCB09", "USB adapter PCB09"), ("suivre les noms imprimés", "follow the printed names")], 13, anchor="end")
    d.line([(526, 420), (592, 420)], "#c9a400", 12, tag="pad bar")
    for x, t in ((526, None), (592, "GND"), (658, "D+"), (724, "D-"), (790, "V.USB")):
        d.pad(x, 420)
        if t:
            d.text(x + 11, 442 if t == "GND" else 425, t, 13, bold=True)
    # main board
    d.rect(290, 492, 592, 222, "#fff", "#2e7d32", 2.2)
    for x, t in ((592, "1 GND"), (658, "2 D+"), (724, "4 D−"), (790, "3 +5 V")):
        d.line([(x, 456), (x, 510)], "#555", 2.4, "3 3")
        d.pad(x, 510)
        d.text(x + 11, 515, t, 13)
    d.text(578, 515, "U13", 14, "end", True)
    d.text(302, 514, ("DC1 : sous tension,", "DC1: live,"), 13)
    d.text(302, 530, ("mettre un bouchon", "put a cap on it"), 13)
    d.text(585, 566, ("Carte principale HEMY Redux v2.6.5M", "Main board HEMY Redux v2.6.5M"), 17, "middle", True)
    d.text(585, 586, ("Elle se limite elle-même à environ 3 A (U8). " + H1_IS[0], "It limits itself to about 3 A (U8). " + H1_IS[1]), 13, "middle", maxw=560)
    # antennas
    for n, y, t, a, b in ((30, 548, "JP1", "gps", ("Antenne GPS", "GPS antenna")), (31, 612, "Wi-Fi", "sma", ("Antenne Wi-Fi", "Wi-Fi antenna"))):
        d.rect(134, y - 24, 106, 48, "#fff", "#666")
        d.text(187, y - 5, b, 13, "middle", True)
        d.text(187, y + 13, "U.FL" if n == 30 else ("SMA, 150 mm", "SMA, 150 mm"), 13, "middle")
        d.wire([(240, y), (302, y)], "coax", str(n))
        d.pad(304, y)
        d.num(265, y, n)
        d.text(316, y + 5, t, 13, bold=True)
    # connectors at the bottom of the main board
    d.rect(768, 622, 108, 84, "#eef8ee", "#2e7d32", 1.4)
    d.text(822, 640, "P3", 14, "middle", True)
    d.text(822, 656, "Brake Driver 1.1", 13, "middle", maxw=104)
    for x, t in ((344, "IN1"), (496, ("MOT1 (AD)", "MOT1 (RA)")), (670, "MOT2 (DEC)")):
        d.text(x, 648, t, 14, "middle", True)
    for x, t in ((322, "2 +"), (366, "1 GND")):
        d.pad(x, 672, square=t[0] == "1")
        d.text(x + 11, 677, t, 13)
        d.line([(x, 680), (x, 716)], "#555", 2.4, "3 3")
    mx = {}
    for m, x0 in (("1", 434), ("2", 608)):
        for i in range(4):
            mx[20 + 4 * (int(m) - 1) + i] = x0 + 41 * i
    for n, x in mx.items():
        p = W[n]["b"][1]
        d.pad(x, 672, square=p == "1")
        d.text(x + 10, 669, p, 13, bold=True)
        d.text(x + 10, 684, C[W[n]["b"][0]]["pins"][p][1].split("(")[1][:2], 13)
    for n, x, t in ((28, 800, "1"), (29, 842, "2")):
        d.pad(x, 676)
        d.text(x + 10, 681, t, 13, bold=True)
    for n, x in list(mx.items()):
        wv(d, n, x, 680, 800, 745)
        d.pad(x, 806, r=5)
    for n, x in ((28, 800), (29, 842)):
        wv(d, n, x, 684, 800, 745)
        d.pad(x, 806, r=5)
    # motors and brake
    for x, w, m, t in ((412, 174, "1", ("Moteur AD", "RA motor")), (586, 174, "2", ("Moteur DEC", "DEC motor"))):
        d.rect(x, 792, w - 6, 104, "none", "#444", 1.8)
        d.text(x + w / 2 - 3, 868, t, 15, "middle", True)
        d.text(x + w / 2 - 3, 886, ("fils ≈ 150 mm, 0.9 A", "wires ≈ 150 mm, 0.9 A"), 13, "middle")
    for n, x in mx.items():
        c = COLOURS[W[n]["col"]][0]
        d.text(x, 828, c, 13, "middle")
        d.text(x, 844, C[W[n]["a"][0]]["pins"][W[n]["a"][1]][1], 13, "middle")
    d.rect(766, 792, 110, 104, "none", "#444", 1.8)
    d.text(821, 828, ("jaune × 2", "yellow × 2"), 13, "middle")
    d.text(821, 852, ("Frein AD", "RA brake"), 15, "middle", True)
    d.text(821, 870, "SWB-003", 13, "middle")
    d.text(821, 886, "24 V", 13, "middle")
    # plug of IN1
    for n, x in ((11, 322), (12, 366)):
        wv(d, n, x, 726, 905)
    d.rect(300, 716, 88, 28, "#fff7d6", "#a07800")
    d.text(344, 735, ("fiche mâle", "male plug"), 13, "middle", True)
    d.num(322, 850, 11)
    d.num(366, 850, 12)
    d.lines(290, 728, [("Fiche nue, 2 broches", "Bare plug, 2 pins"), "2.54 mm, " + tr(("sans détrompeur", "no key"), d.lang)], 13, anchor="end")
    d.lines(310, 772, [("à la fiche, entre les fils :", "at the plug, across it:"), ("100 µF 35 V + 10 µF 50 V", "100 µF 35 V + 10 µF 50 V")], 13, anchor="end")
    d.lines(300, 846, [spec(11), sect(11)], 13, anchor="end")


def ov_bottom(d):
    """Fuse board, RA tube, flange, supply cable; legend. 900 x 1050."""
    d.poly([(10, 0), (10, 490), (18, 498), (432, 498), (440, 490), (440, 0)], Z_BODY, Z_BODY, 0)
    d.line([(10, 0), (10, 490), (18, 498), (432, 498), (440, 490), (440, 0)], "#7fa6d6", 1.2)
    d.rect(26, 514, 410, 76, "#ffffff", "#555", 2, 10, "9 6")
    d.rect(10, 606, 430, 250, Z_FIX, "#9aa1a9", 1.2, 8)
    d.rect(10, 868, 430, 178, Z_OUT, "#b5b5b5", 1.2, 8)
    # SADDLE pair
    for x, a, b in ((60, 13, 9), (112, 14, 10)):
        wv(d, a, x, 0, 34)
        wv(d, b, x, 90, 150, 112)
    d.rect(34, 34, 104, 28, "#fff7d6", "#a07800")
    d.rect(34, 62, 104, 28, "#ffe9a8", "#a07800")
    d.text(86, 53, "+ XT30U-M −", 13, "middle", True)
    d.text(86, 81, "+ XT30U-F −", 13, "middle", True)
    d.text(148, 40, ("Paire PLATINE", "SADDLE pair"), 14, bold=True)
    d.text(148, 58, ("2 contacts", "2 contacts"), 13)
    d.text(148, 82, ("femelle = alimentation", "female = supply side"), 13, maxw=160)
    d.text(130, 117, spec(9) + " · " + "Ø 3 mm", 13, maxw=182)
    # fuse board
    d.rect(22, 134, 406, 212, "#fff", "#2e7d32", 2.2)
    for n, x in ((11, 322), (12, 366)):
        wv(d, n, x, 0, 150)
    red = COLOURS["red"][1]
    d.line([(60, 156), (60, 242), (322, 242), (322, 156)], red, 3)
    d.line([(200, 242), (200, 316)], red, 3)
    d.circle(200, 242, 3.5, red, red)
    for x, t in ((60, "+"), (112, "−"), (322, "+"), (366, "−")):
        d.pad(x, 156, square=t == "−")
        d.text(x + 11, 161, t, 15, bold=True)
    d.text(140, 161, "SADDLE", 14, bold=True)
    d.text(392, 161, "IN1", 14, bold=True)
    d.fuse(60, 202, "F1", FUSES["F1"]["D"])
    d.fuse(322, 202, "F2", FUSES["F2"]["D"])
    d.text(191, 196, ("Carte à fusibles", "Fuse board"), 16, "middle", True)
    d.text(191, 214, ("F1 : 3 A avec la platine v2.0", "F1: 3 A with the v2.0 saddle"), 13, "middle", maxw=190)
    d.rect(134, 256, 132, 40, "#dff0df", "#2e7d32")
    d.text(200, 273, "Pololu 5388", 13, "middle", True)
    d.text(200, 289, ("sens unique", "one way only"), 13, "middle")
    d.line([(322, 242), (322, 256)], red, 3)
    d.rect(284, 256, 104, 40, "#eee", "#444")
    d.text(336, 273, "D1 SMBJ18A", 13, "middle", True)
    d.text(336, 289, ("vers la masse", "to ground"), 13, "middle")
    d.pad(200, 322)
    d.pad(262, 322, True)
    d.text(188, 327, "IN  +", 14, "end", True)
    d.text(274, 327, "−", 15, bold=True)
    d.text(36, 270, ("tous les − de", "all the − of"), 13)
    d.text(36, 286, ("la carte sont", "the board are"), 13)
    d.text(36, 302, ("reliés entre eux", "joined"), 13, maxw=96)
    # INPUT pair
    for n, m, x in ((7, 5, 200), (8, 6, 262)):
        wv(d, n, x, 328, 402, 370)
        wv(d, m, x, 458, 640 if m == 5 else 800, 482)
    d.text(280, 375, spec(7), 13)
    d.rect(180, 402, 102, 28, "#fff7d6", "#a07800")
    d.rect(180, 430, 102, 28, "#ffe9a8", "#a07800")
    d.text(231, 421, "1  MR30-M  3", 13, "middle", True)
    d.text(231, 449, "1  MR30-FB  3", 13, "middle", True)
    d.text(292, 408, ("Paire ENTRÉE", "INPUT pair"), 14, bold=True)
    d.text(292, 426, ("3 contacts : + sur 1,", "3 contacts: + on 1,"), 13)
    d.text(292, 442, ("− sur 3, 2 vide", "− on 3, 2 empty"), 13)
    d.text(292, 458, ("femelle = batterie", "female = battery"), 13)
    d.lines(24, 420, [("CORPS de la monture :", "BODY of the mount:"), ("tourne avec l'axe AD", "turns with the RA axis")], 13, bold=True, maxw=152)
    # RA tube
    d.lines(38, 540, [("TUBE AD, dans", "RA TUBE, in the"), ("l'arbre creux", "hollow shaft")], 14, bold=True, maxw=140)
    d.text(38, 578, ("Ø intérieur 13.2 mm", "inside Ø 13.2 mm"), 13, maxw=140)
    d.lines(278, 540, [("Les fils s'y tordent :", "The wires twist here:"), ("90° d'un côté de home,", "90° on one side of"), ("105° de l'autre", "home, 105° on the other")], 13, maxw=150)
    # flange
    d.text(424, 628, ("BRIDE : fixe", "FLANGE: fixed"), 15, "end", True)
    d.rect(104, 622, 132, 124, "#fff", "#2e7d32", 1.8)
    d.lines(20, 662, [("Carte du", "Inlet"), ("fusible", "fuse"), ("d'entrée", "board")], 14, bold=True)
    d.line([(200, 644), (200, 728)], red, 3)
    d.pad(200, 640)
    d.pad(200, 728)
    d.text(186, 645, "OUT", 14, "end", True)
    d.text(186, 733, "IN", 14, "end", True)
    d.fuse(200, 684, "F3", FUSES["F3"]["D"])
    wv(d, 4, 200, 734, 800, 770)
    d.text(182, 775, spec(4), 13, "end")
    d.lines(276, 652, [("5 : " + spec(5), "5: " + spec(5)), ("6 : " + spec(6), "6: " + spec(6)), ("puis couper les deux", "then cut both"), bench("à %(flange.cut)s mm au-dessus", "%(flange.cut)s mm above"), ("du tube", "the tube"), sect(5)], 13, maxw=160)
    d.rect(172, 796, 118, 28, "#fff7d6", "#a07800")
    d.text(231, 815, ("+  XT60E1-M  −", "+  XT60E1-M  −"), 13, "middle", True)
    d.rect(172, 824, 118, 28, "#ffe9a8", "#a07800")
    d.text(231, 843, ("+  XT60H-F  −", "+  XT60H-F  −"), 13, "middle", True)
    d.text(300, 815, ("prise de la bride", "flange inlet"), 13)
    d.text(300, 843, ("fiche du câble", "cable plug"), 13)
    # supply cable
    d.lines(24, 896, [("CÂBLE", "SUPPLY"), ("D'ALIMENTATION", "CABLE"), "14 AWG", sect(2), ("1.5 m au plus", "1.5 m at most")], 13, bold=True, maxw=136)
    wv(d, 2, 200, 852, 912, 884)
    wv(d, 3, 262, 852, 1006, 884)
    wv(d, 1, 200, 940, 1006, 976)
    d.fuse(200, 930, "F0", FUSES["F0"]["D"])
    d.lines(280, 906, [("Fil 1 : moins de 0.20 m.", "Wire 1: less than 0.20 m."), ("Rien ne le protège.", "Nothing protects it."), ("Fusible F0 obligatoire.", "Fuse F0 is not optional.")], 13, maxw=156)
    d.rect(172, 1006, 118, 34, "#fff", "#333", 2)
    d.text(231, 1028, ("+ Batterie −", "+ Battery −"), 14, "middle", True)
    d.text(300, 1028, ("12 V (11 à 15 V)", "12 V (11 to 15 V)"), 13, bold=True)
    ov_legend(d, 462)


def ov_legend(d, x):
    r = 890 - x
    d.rect(x, 0, r, 392, "#fff", "#999", 1.2, 8)
    d.text(x + 16, 28, ("Légende", "Legend"), 16, bold=True)
    y = 54
    for i, (c, t) in enumerate((("red", ("+ 12 V, et + 5 V de l'USB", "+ 12 V, and + 5 V of the USB")), ("black", ("− (masse) ; A+ d'un moteur", "− (ground); A+ of a motor")), ("blue", ("bleu", "blue")), ("green", ("vert", "green")),
                                ("yellow", ("jaune", "yellow")), ("white", ("blanc", "white")), ("braid", ("tresse de blindage", "shield braid")), ("coax", ("câble d'antenne", "antenna cable")))):
        d.wire([(x + 18, y), (x + 76, y)], c, "legend")
        d.text(x + 88, y + 5, t, 13)
        y += 22
    d.num(x + 47, y + 8, 7)
    d.text(x + 88, y + 13, ("numéro du fil dans la liste de coupe", "number of the wire in the cutting list"), 13)
    y += 32
    d.pad(x + 38, y)
    d.pad(x + 58, y, True)
    d.text(x + 88, y + 5, ("pastille ou contact (carré : comme sur la carte)", "pad or contact (square: as on the board)"), 13, maxw=334)
    y += 26
    d.rect(x + 18, y - 9, 58, 18, "#fff", "#555", 2, 8, "9 6")
    d.text(x + 88, y + 5, ("tube : l'arbre creux tourne autour", "tube: the hollow shaft turns round it"), 13)
    y += 24
    for f, t in ((Z_SAD, ("tourne avec DEC, et avec AD", "turns with DEC, and with RA")), (Z_BODY, ("tourne avec AD", "turns with RA")), (Z_FIX, ("ne tourne pas", "does not turn"))):
        d.rect(x + 18, y - 9, 58, 18, f, "#888", 1)
        d.text(x + 88, y + 5, t, 13)
        y += 22
    # fuses
    d.rect(x, 408, r, 178, "#fff", "#999", 1.2, 8)
    d.text(x + 16, 434, ("Fusibles (MINI, à lame)", "Fuses (MINI blade)"), 16, bold=True)
    for i, (f, t) in enumerate((("F0", ("à moins de 20 cm du + de la batterie", "less than 20 cm from the + of the battery")), ("F3", ("à l'entrée, sous le capot bleu", "at the inlet, under the blue cap")),
                                ("F1", ("platine ; 3 A avec la platine v2.0", "saddle; 3 A with the v2.0 saddle")), ("F2", ("monture", "mount")), ("F4", ("et F5 : jacks J3 et J4, soudés sur la nouvelle platine", "and F5: jacks J3 and J4, soldered in the new saddle")))):
        yy = 458 + 27 * i
        a = FUSES[f]["D"] if f in FUSES else JACK_FUSE
        d.rect(x + 16, yy - 12, 84, 22, "#fff", FUSE_COL[a], 2.6)
        d.text(x + 58, yy + 4, "%s  %d A" % (f, a), 14, "middle", True, FUSE_COL[a])
        d.text(x + 112, yy + 4, t, 13, maxw=310)
    # warnings
    d.rect(x, 602, r, 444, "#fff8f0", "#c26a00", 1.6, 8)
    d.text(x + 16, 628, ("À savoir avant de brancher", "Know this before you connect"), 16, bold=True)
    y = 652
    for t in ((("IN1 n'a pas de détrompeur : + à gauche, masse côté interrupteur. À l'envers, la carte principale peut être détruite.",
                "IN1 has no key: + on the left, ground on the switch side. Reversed, it can destroy the main board.")),
              (("La fiche de IN1 a deux broches nues. Avec le kit Alimentation, elles sont sous tension : ne jamais la débrancher sous tension. Elle pourrait aussi entrer dans U13 ou dans H2 : ne l'y mettez jamais.",
                "The IN1 plug has two bare pins. With the Power kit they are live: never unplug it with the supply on. It could also enter U13 or H2: never put it there.")),
              (("PCB09 : fabriqué avec le fichier d'avril 2025, sa pastille GND n'est reliée à rien. Contrôlez au multimètre, et ajoutez un fil si besoin (voir le dessin de l'adaptateur).",
                "PCB09: made from the file of April 2025, its GND pad is joined to nothing. Check it with a multimeter, and add a wire if needed (see the drawing of the adapter).")),
              (("Branchez le moteur DEC avant l'adaptateur USB : l'adaptateur couvre MOT2.", "Connect the DEC motor before the USB adapter: the adapter covers MOT2.")),
              bench("* Fils 13 et 14 : dans le tube d'abord, puis coupés à %(saddle.cut)s mm de son bout, puis la XT30. Sans le kit Alimentation : partir de 0.35 m et couper à %(alone.cut)s mm.",
                    "* Wires 13 and 14: through the tube first, then cut %(saddle.cut)s mm past its end, then the XT30. Without the Power kit: start from 0.35 m and cut at %(alone.cut)s mm."),
              ("** Et toutes les autres longueurs : voir les dessins des longueurs. Ne tirez jamais sur un fil ou sur un câble, surtout moteurs en marche.",
               "** And all the other lengths: see the drawings of the lengths. Never pull a wire or a cable, above all with the motors running.")):
        d.circle(x + 20, y - 5, 3, "#c26a00", "#c26a00")
        y = d.para(x + 32, y, t, r - 46, 14) + 12


def ov_join(d, pos):
    """In two columns, carries wires 13, 14, 11 and 12 from the foot of the first panel to the head of the second."""
    (x1, y1), (x2, y2) = pos
    foot = y1 + 905
    for i, (n, x) in enumerate(((12, 366), (11, 322), (14, 112), (13, 60))):
        g, lo, up = x1 + PW + 12 + 18 * i, foot + 14 + 18 * i, y2 - 14 - 18 * (3 - i)
        d.at(0, 0)
        d.wire([(x1 + x, foot), (x1 + x, lo), (g, lo), (g, up), (x2 + x, up), (x2 + x, y2)], W[n]["col"], str(n))
        d.num(g, foot - 120 - 40 * i, n)


# ---------------------------------------------------------------- drawings 2 and 3: the main board, the connectors
CW, CH = 288, 306
GOLD, YEL, DARK = "#e0b23c", "#f7c548", "#2b2b2b"


def colour(c, p, lang, cfg="D"):
    """Colour of the wires that end on a pin."""
    out = []
    for w in W.values():
        if cfg in w["cfg"] and (c, p) in ends(w, cfg):
            t = tr(COLOURS[w["col"]][0], lang)
            if t not in out:
                out.append(t)
    return " + ".join(out)


def sig(c, p, lang):
    return tr(C[c]["pins"][p][1], lang)


def card(d, x, cid, title=None, view=None):
    """Frame, title and point of view. Returns the panel to the origin of the card."""
    d.ox += x
    d.rect(0, 0, CW, d.card_h, "#fff", "#8b8b8b", 1.2, 8)
    y = d.para(12, 22, title or C[cid]["name"], CW - 24, 14, bold=True)
    kind = C[cid]["kind"]
    if kind and not title:
        y = d.para(12, y - 1, kind, CW - 24, 13)
    v = view or C[cid]["view"]
    y = d.para(12, y - 1, ("Vu : " + v[0], "Seen: " + v[1]), CW - 24, 13, col=BLUE)
    if y > 126:
        d.texts.append((0, 0, 0, 0, "TOO WIDE: header of card %s ends at %d" % (cid, y), 0))
    return 24 - max(0, min(48, 123 - y)) / 2


def contact(d, x, y, r, male):
    if male:
        d.circle(x, y, r * 0.72, GOLD, DARK)
        d.line([(x, y - r * 0.72), (x, y + r * 0.72)], DARK, 1.2)
    else:
        d.circle(x, y, r, GOLD, DARK)
        d.circle(x, y, r * 0.58, DARK, DARK)


def xt(d, cx, cy, s, body, pitch, male, plus_left=True, cups=False, end="cut"):
    """XT30 / XT60: square end on the + side, chamfered (or round) end on the - side."""
    w, h, ch = body[0] * s, body[1] * s, body[1] * s * 0.3
    m = 1 if plus_left else -1
    x0, x1, y0, y1 = cx - m * w / 2, cx + m * w / 2, cy - h / 2, cy + h / 2
    if end == "round":
        a, b = (x1 - m * h / 2, y0), (x1 - m * h / 2, y1)
        p = "M%g %g L%g %g A%g %g 0 0 %d %g %g L%g %g Z" % (x0 + d.ox, y0 + d.oy, a[0] + d.ox, y0 + d.oy, h / 2, h / 2, 1 if m > 0 else 0, b[0] + d.ox, y1 + d.oy, x0 + d.ox, y1 + d.oy)
        d.raw('<path d="%s" fill="%s" stroke="%s" stroke-width="1.6"/>' % (p, YEL, DARK))
    else:
        d.poly([(x0, y0), (x1 - m * ch, y0), (x1, y0 + ch), (x1, y1 - ch), (x1 - m * ch, y1), (x0, y1)], YEL, DARK, 1.6)
    for k in (-1, 1):
        x = cx + k * m * pitch * s / 2
        if cups:
            d.circle(x, cy, s * 1.7, GOLD, DARK)
            d.circle(x, cy, s * 1.05, "#fff3cf", DARK)
        else:
            contact(d, x, cy, s * 1.75, male)
    return cx - m * pitch * s / 2, cx + m * pitch * s / 2


def mr(d, cx, cy, s, male, cups=False):
    """MR30. Face: contact 1, alone beyond the groove, on the left. Solder side: mirrored, no mark."""
    w, h = 11.9 * s, 4.9 * s
    d.raw('<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s" stroke="%s" stroke-width="1.6"/>' % (cx - w / 2 + d.ox, cy - h / 2 + d.oy, w, h, h / 2, YEL, DARK))
    if not cups:
        r, fill = 1.95 * s, "#8f6a16" if male else "#ffe08a"
        x1, x2, x3 = cx - 3.5 * s, cx, cx + 3.5 * s
        o = '<path d="M%g %g A%g %g 0 1 0 %g %g L%g %g A%g %g 0 0 0 %g %g L%g %g A%g %g 0 0 0 %g %g L%g %g A%g %g 0 0 0 %g %g Z" fill="%s" stroke="%s" stroke-width="1.6"/>'
        n = 0.8 * s
        k = (r * r - n * n) ** 0.5
        a, b = x1 + k, x2 - k
        X, Y = d.ox, d.oy
        d.raw(o % (a + X, cy - n + Y, r, r, a + X, cy + n + Y, b + X, cy + n + Y, r, r, x2 + X, cy + r + Y, x3 + X, cy + r + Y, r, r, x3 + X, cy - r + Y, x2 + X, cy - r + Y, r, r, b + X, cy - n + Y, fill, DARK))
    xs = [cx + (k * 3.5 * s) * (-1 if cups else 1) for k in (-1, 0, 1)]
    for x in xs:
        if cups:
            d.circle(x, cy, 1.5 * s, GOLD, DARK)
            d.circle(x, cy, 0.95 * s, "#fff3cf", DARK)
        else:
            contact(d, x, cy, 1.45 * s, male)
    return xs


def socket(d, x, y, r=11):
    d.rect(x - r, y - r, 2 * r, 2 * r, DARK, "#777", 1, 2)
    d.rect(x - 4, y - 4, 8, 8, "#000", GOLD, 1.6, 1)


def stub(d, x0, y0, x1, y1, c, p, cfg="D"):
    """Short piece of the wire that ends on this pin."""
    for w in W.values():
        if cfg in w["cfg"] and (c, p) in ends(w, cfg):
            d.wire([(x0, y0), (x1, y1)], w["col"], "%s.%s" % (c, p))
            return


def k_in1(d):
    d.rect(34, 134, 130, 52, DARK, "#777", 1.4, 3)
    for x, p in ((66, "2"), (132, "1")):
        socket(d, x, 160)
        d.text(x + (-6 if p == "2" else 6), 206, p + " : " + sig("in1", p, 0) if d.lang == 0 else p + ": " + sig("in1", p, 1), 14, "middle", True)
        d.text(x, 224, colour("plug", p, d.lang), 13, "middle")
    d.rect(176, 126, 96, 68, "#e5484d", "#7a1015", 1.4, 3)
    d.lines(224, 156, [("interrupteur", "power"), ("(rouge)", "switch (red)")], 13, anchor="middle", col="#fff")
    d.para(12, 250, ("Aucun détrompeur. La carte est marquée + et − au-dessus de la prise.", "No key. The board is marked + and − above the socket."), CW - 24, 13, bold=True)


def k_plug(d):
    """The plug of IN1, from the side, with its two capacitors."""
    for x, n in ((100, 11), (188, 12)):
        d.line([(x, 206), (x, 232)], "#a07800", 5)
        d.wire([(x, 118), (x, 184)], W[n]["col"], "plug.%d" % n)
        d.num(x, 130, n)
    for y, t in ((152, "100 µF"), (172, "10 µF")):
        d.line([(100, y), (188, y)], "#555", 2)
        d.rect(117, y - 9, 54, 18, "#fff", "#555", 1.4, 3)
        d.text(144, y + 5, t, 13, "middle")
    d.rect(80, 184, 128, 24, DARK, "#777", 1.4, 3)
    d.text(144, 201, ("fiche", "plug"), 13, "middle", col="#fff")
    d.text(88, 226, tr(("contact 2 : +", "contact 2: +"), d.lang), 13, "end", True, maxw=84)
    d.text(200, 226, ("1 : masse", "1: ground"), 13, bold=True)
    d.lines(206, 140, [("100 µF :", "100 µF:"), ("bande du", "stripe on"), ("côté −", "the − side")], 13, lh=16)
    d.para(12, 254, ("Marquez son côté +. Broches nues, sous tension avec le kit Alimentation. Isolez les pattes des condensateurs.",
                     "Mark its + side. Bare pins, live with the Power kit. Insulate the legs of the capacitors."), CW - 24, 13)


def k_mot(m):
    def f(d):
        c = "mot" + m
        d.rect(66, 118, 44, 140, "#3fa66a", "#1d5a37", 1.6, 4)
        for i, p in enumerate(("4", "3", "2", "1")):
            y = 136 + 34 * i
            stub(d, 12, y, 66, y, c, p)
            d.circle(88, y, 11, "#dfe5e1", "#444")
            d.line([(80, y), (96, y)], "#444", 2)
            t = p + (" : " if d.lang == 0 else ": ") + sig(c, p, d.lang)
            d.text(122, y + 5, t, 14, bold=True)
            d.text(204, y + 5, colour(c, p, d.lang), 14)
    return f


def k_p3(d):
    d.rect(74, 160, 140, 44, "#3fa66a", "#1d5a37", 1.6, 4)
    for x, p in ((108, "2"), (180, "1")):
        stub(d, x, 122, x, 160, "p3", p)
        d.circle(x, 182, 12, "#dfe5e1", "#444")
        d.line([(x - 9, 182), (x + 9, 182)], "#444", 2)
        d.text(x, 222, p, 14, "middle", True)
    d.text(94, 240, sig("p3", "2", d.lang), 13, "middle", maxw=150)
    d.text(212, 240, sig("p3", "1", d.lang), 13, "middle")
    d.text(12, 260, ("Bobine simple : sens indifférent", "Simple coil: either way round"), 13, maxw=274)


def k_u13(d):
    d.rect(110, 130, 68, 68, DARK, "#777", 1.4, 3)
    for x, y, p in ((128, 148, "1"), (160, 148, "2"), (128, 180, "3"), (160, 180, "4")):
        socket(d, x, y, 12)
        t = p + (" : " if d.lang == 0 else ": ") + sig("u13", p, d.lang)
        d.text(100 if x < 140 else 188, y + 5, t, 14, "end" if x < 140 else "start", True)
    d.para(12, 226, ("L'adaptateur PCB09 s'enfiche ici. Rien d'autre : la fiche de IN1 y entrerait aussi, avec du 12 V.",
                     "The PCB09 adapter goes here. Nothing else: the IN1 plug would also go in, with 12 V."), CW - 24, 13)


def two_views(d, y=214):
    d.text(76, y, ("face avant", "front face"), 13, "middle", col=BLUE)
    d.text(212, y, ("côté soudure", "solder side"), 13, "middle", col=BLUE)


def k_xt(cid, body, pitch, s, male, end="cut", note=None):
    def f(d):
        for cx, left, cups in ((76, True, False), (212, False, True)):
            a, b = xt(d, cx, 158, s, body, pitch, male, left, cups, end)
            d.text(a, 196, "+", 17, "middle", True, "#b3151b")
            d.text(b, 196, "−", 17, "middle", True)
        two_views(d)
        d.para(12, 236, note or ("+ : rouge, bout carré. − : noir, bout biseauté.", "+: red, square end. −: black, chamfered end."), CW - 24, 13)
    return f


def k_mr(cid, male):
    def f(d):
        for cx, cups in ((76, False), (212, True)):
            xs = mr(d, cx, 154, 9.6, male, cups)
            for x, p, c in zip(xs, ("1", "2", "3"), ("#b3151b", GREY, INK)):
                d.text(x, 197, {"1": "1 +", "2": ("vide", "empty"), "3": "3 −"}[p], 13, "middle", p != "2", c)
        two_views(d)
        d.para(12, 234, ("Repère : l'étranglement, visible sur la face avant seulement. Marquez le + avant de souder.",
                         "Mark: the groove, visible on the front face only. Mark the + before you solder."), CW - 24, 13)
    return f


def k_f3(d):
    x0, y0, s = 88, 124, 8.4
    d.rect(x0, y0, 16 * s, 13.5 * s, "#e3f3e6", "#2e7d32", 1.8, 4)
    d.rect(x0, y0 + 3.4 * s, 16 * s, 6.7 * s, "#cfe0ff", FUSE_COL[15], 1.6, 2)
    d.text(x0 + 8 * s, y0 + 7.4 * s, "F3 %d A" % FUSES["F3"]["D"], 15, "middle", True, FUSE_COL[15])
    d.pad(x0 + 3.05 * s, y0 + 1.7 * s, r=8)
    d.pad(x0 + 12.95 * s, y0 + 11.8 * s, r=8)
    d.text(x0 + 5 * s, y0 + 1.7 * s + 5, "IN", 14, bold=True)
    d.text(x0 + 11.2 * s, y0 + 11.8 * s + 5, "OUT", 14, "end", True)
    d.lines(78, y0 + 12, [("fil 4, rouge", "wire 4, red"), ("vers la XT60", "to the XT60")], 13, anchor="end")
    d.lines(230, y0 + 84, [("fil 5,", "wire 5,"), ("rouge,", "red,"), ("au tube", "to tube")], 13, lh=15)
    d.text(12, 258, ("Les fils entrent par le dos", "The wires enter from the back"), 13)


def k_fb(d):
    x0 = 120
    d.rect(x0, 118, 158, 142, "#e3f3e6", "#2e7d32", 1.8, 4)
    for i, (p, n) in enumerate((("IN1+", 11), ("IN1-", 12), ("IN+", 7), ("IN-", 8), ("SADDLE-", 10), ("SADDLE+", 9))):
        y = 130 + 23.6 * i
        stub(d, 92, y, x0 + 4, y, "fb", p)
        d.pad(x0 + 10, y, "-" in p, 6)
        d.text(74, y + 5, C["fb"]["pins"][p][0], 13, "end", True)
        d.num(90, y, n, 11)
    for x, f, half in ((179, "F1", 35), (246, "F2", 26)):
        a = FUSES[f]["D"]
        d.rect(x - half, 206, 2 * half, 48, "#fff", FUSE_COL[a], 2.4, 3)
        d.text(x, 226, f, 14, "middle", True)
        d.text(x, 244, "%d A" % a if f == "F2" else tr(("%d ou %d A", "%d or %d A"), d.lang) % (FUSES[f]["B"], a), 13, "middle", True, FUSE_COL[a])
    d.lines(208, 150, [("arrivée du courant :", "power arrives on the"), ("contact de droite", "right-hand contact"), ("de chaque fusible", "of each fuse")], 13, anchor="middle")
    y = d.para(12, 278, ("F1 : %d A avec la platine v2.0, %d A seulement avec la nouvelle." % (FUSES["F1"]["B"], FUSES["F1"]["D"]), "F1: %d A with the v2.0 saddle, %d A only with the new one." % (FUSES["F1"]["B"], FUSES["F1"]["D"])), CW - 24, 13, bold=True, col="#b3151b")
    d.para(12, y + 1, ("IN : paire ENTRÉE (batterie). IN1 : vers la carte principale. SADDLE : paire PLATINE. Ne confondez pas IN et IN1.", "IN: INPUT pair (battery). IN1: to the main board. SADDLE: SADDLE pair. Do not confuse IN and IN1."), CW - 24, 13)


def k_s12(d):
    s, x0, y0 = 5.2, 20 + 23.9 * 5.2, 118
    X, Y = (lambda x: x0 + x * s), (lambda y: y0 + (-29.0 - y) * s)
    d.poly([(X(a), Y(b)) for a, b in ((-23.7, -42), (-23.7, -32), (-6.2, -32), (-6.2, -29), (11.8, -29), (11.8, -32), (23.7, -32), (23.7, -46.6), (-5.5, -46.6), (-5.5, -42))], "#e3f3e6", "#2e7d32", 1.8)
    d.rect(X(-20.7), Y(-40.6), 13.4 * s, 48, YEL, DARK, 1.4, 2)
    for x in (-1.5, 11.5):
        d.rect(X(x), Y(-40.6), 9 * s, 48, "#666", DARK, 1.4, 2)
    for x, t in ((-14, "XT60"), (3, "J3"), (16, "J4")):
        d.text(X(x), Y(-40.6) + 28, t, 14, "middle", True, INK if x < 0 else "#fff")
    for x, y, q in ((-17.6, -34.6, True), (-10.4, -34.6, False), (0.4, -31.0, False), (5.0, -31.0, False), (3, -37.6, True), (16, -37.6, True)):
        d.pad(X(x), Y(y), q, 7 if y > -36 else 5)
    d.text(X(-6.8), Y(-29.6), "W1 +", 14, "end", True)
    d.text(X(12.6), Y(-29.6), "W2 −", 14, bold=True)
    d.line([(X(-6.4), Y(-30.4)), (X(-1.2), Y(-30.4))], "#333", 1.2)
    d.line([(X(6.6), Y(-30.4)), (X(12.0), Y(-30.4))], "#333", 1.2)
    d.text(X(-17.6), Y(-38.6), "+", 15, "middle", True)
    d.text(X(-10.4), Y(-38.6), "−", 15, "middle", True)
    d.text(X(3) + 10, Y(-37.6) + 5, "+", 15, bold=True)
    d.text(X(16) + 10, Y(-37.6) + 5, "+", 15, bold=True)
    d.text(12, 258, ("W1 : rouge, à gauche. W2 : noir, à droite.", "W1: red, on the left. W2: black, on the right."), 13)


def k_out(d):
    a, b = xt(d, 72, 158, 5.6, (15.6, 8.0), 7.2, False, True, False, "round")
    d.text(a, 200, "+", 17, "middle", True, "#b3151b")
    d.text(b, 200, "−", 17, "middle", True)
    for x, t in ((172, "J3"), (240, "J4")):
        d.rect(x - 26, 132, 52, 52, "#555", DARK, 1.4, 4)
        d.circle(x, 158, 17, "#cfcfcf", DARK)
        d.circle(x, 158, 13, "#222", DARK)
        d.circle(x, 158, 5, GOLD, DARK)
        d.text(x, 200, t, 14, "middle", True)
    d.text(72, 218, "J2", 14, "middle", True)
    d.text(206, 218, ("centre +, corps −", "centre +, sleeve −"), 13, "middle")
    d.para(12, 240, ("F4 (J3) et F5 (J4) : 5 A, soudés, 4 A au plus par jack. La XT60 n'a que F1.", "F4 (J3) and F5 (J4): 5 A, soldered, 4 A at most per jack. The XT60 has only F1."), CW - 24, 13)


def k_usb(d):
    d.rect(98, 122, 178, 142, "#e3f3e6", "#2e7d32", 1.8, 4)
    for i, p in enumerate(("P5", "P4", "P3", "P2", "P1")):
        y = 135 + 22.5 * i
        stub(d, 66, y, 106, y, "usbb", p)
        d.pad(112, y, r=6)
        d.text(124, y + 5, p + " " + C["usbb"]["pins"][p][0], 13, bold=True)
        d.text(58, y + 5, colour("usbb", p, d.lang), 13, "end")
    d.rect(156, 242, 62, 32, "#d9dde1", DARK, 1.4, 5)       # in the middle of the front edge
    d.text(187, 263, "USB-C", 13, "middle", True)
    d.text(12, 270, ("avant (prise)", "front (socket)"), 13, col=BLUE)


def k_h1s(d):
    d.rect(112, 128, 68, 98, "#e3f3e6", "#2e7d32", 1.8, 4)
    for i, (a, b) in enumerate((("1", "2"), ("3", "4"), ("5", "6"))):
        y = 146 + 31 * i
        for x, p in ((130, a), (162, b)):
            d.pad(x, y, p == "1", 7)
            t = p + (" : " if d.lang == 0 else ": ") + sig("h1s", p, d.lang)
            d.text(104 if x < 140 else 188, y + 5, t, 14, "end" if x < 140 else "start", True, "#b3151b" if p == "4" else INK)
    d.para(12, 246, ("Le +12 V (4) touche presque l'USB. Fils blanc et noir : lequel est le +, à confirmer.",
                     "+12 V (4) is right beside the USB. White and black wires: which one is +, to be confirmed."), CW - 24, 13)


XT60_WAY = ("+ : rouge, bout carré, à monter vers le centre de la bride. Le logement accepte aussi la prise tournée de 180°.",
            "+: red, square end, to be fitted towards the centre of the flange. The housing also takes the inlet turned by 180°.")
XT60_, XT30_ = ((15.6, 8.0), 7.2), ((10.2, 5.2), 5.0)
CARDS_MAIN = [
    [("in1", k_in1), ("plug", k_plug), ("u13", k_u13)],
    [("mot1", k_mot("1")), ("mot2", k_mot("2")), ("p3", k_p3)],
]
CARDS = [
    [("xt60c", k_xt("xt60c", *XT60_, 6.6, False)), ("xt60i", k_xt("xt60i", *XT60_, 6.6, True, "cut", XT60_WAY)), ("f3b", k_f3)],
    [("inf", k_mr("inf", False)), ("inm", k_mr("inm", True)), ("fb", k_fb)],
    [("xtf", k_xt("xtf", *XT30_, 9.4, False)), ("xtm", k_xt("xtm", *XT30_, 9.4, True)), ("s12", k_s12)],
    [("o60", k_out), ("usbb", k_usb), ("h1s", k_h1s)],
]
CARD_HEAD = {"o60": (("Sorties de la nouvelle platine", "Outlets of the new saddle"), ("de l'extérieur. XT60PW-F femelle, deux jacks 5.5 × 2.1 mm", "from outside. XT60PW-F female, two 5.5 × 2.1 mm jacks")),
             "plug": (None, ("de côté, broches vers le bas", "from the side, pins down"))}


def mb_map(d):
    """The main board as on photo 01 of the v2 guide, at 6.9 px per mm: positions read in its Gerber files. 900 x 470."""
    k, x0, y0 = 6.9, 172, 44
    X, Y = (lambda v: x0 + v * k), (lambda v: y0 + v * k)

    def b(a, c, w, h, fill, stroke="#555", **q):
        d.rect(X(a), Y(c), w * k, h * k, fill, stroke, 1.3, 2, **q)
    d.text(14, 22, ("Plan de la carte principale, côté composants", "Map of the main board, parts side"), 17, bold=True)
    d.rect(X(0), Y(0), 57 * k, 52 * k, "#eef3ee", "#2e7d32", 2.2)
    b(0, 8.2, 6.2, 10.6, "#3fa66a")
    b(0, 33.2, 6.2, 10.6, "#3fa66a")
    b(3.5, 19.9, 3, 5.6, "#fff")
    b(0.6, 27, 5, 5.2, DARK)
    b(7.6, 1, 15, 19.4, "#dfe3e8")
    b(8.8, 26, 13.8, 19.4, "#dfe3e8")
    b(24, 2.4, 19.6, 24.4, "#f6d5d5")
    b(23, 29, 17.2, 22, "#d8ecdc")
    b(33.4, 28.6, 8.4, 6, "#3fa66a")
    b(45, 8, 16, 24.4, "#e9ebf6", dash="6 4")
    b(48.4, 1.4, 10, 7, "#c9ced4")
    b(46.4, 34.2, 15.6, 9.2, DARK)
    b(45.4, 44.8, 5.2, 3.4, DARK)
    b(52, 44.8, 10, 6.4, "#e5484d")
    b(46.6, 27.4, 6.6, 3.6, "#fff", RED, dash="4 3")
    d.circle(X(50), Y(24.8), 5, "#fff", "#8a6f5a", 2.4)
    for i in range(4):
        for y in (13.5, 38.5):
            d.circle(X(3), Y(y + (i - 1.5) * 2.54), 5, "#dfe5e1", "#444")
    for a, c in ((1.73, 28.48), (4.27, 28.48), (1.73, 31.02), (4.27, 31.02), (46.77, 46.45), (49.31, 46.45)):
        d.circle(X(a), Y(c), 4, "#000", GOLD, 1.6)
    for y, z in ((3, 3), (3, 49)):
        d.circle(X(y), Y(z), 11, "#fff", "#555")
    # the USB adapter in its place: outline of the board, its screw in the corner, its cable pads over MOT2
    d.raw('<path d="M%g %g L%g %g L%g %g L%g %g L%g %g L%g %g Z" fill="none" stroke="#0b3d91" stroke-width="2.6" stroke-dasharray="8 4"/>' % tuple(
        v + (d.ox if i % 2 == 0 else d.oy) for i, v in enumerate((X(-0.5), Y(26), X(6.5), Y(26), X(6.5), Y(46), X(8), Y(46), X(8), Y(52), X(-0.5), Y(52)))))
    # names inside
    for a, c, t in ((15.1, 11.6, ("pilote AD", "RA driver")), (15.7, 36.6, ("pilote DEC", "DEC driver")), (33.8, 15.4, "Teensy"), (53, 18.4, ("Wi-Fi", "Wi-Fi"))):
        d.text(X(a), Y(c), t, 13, "middle")
    d.lines(X(31.6), Y(41), [("carte du", "brake"), ("frein", "driver")], 13, anchor="middle")
    d.text(X(54.2), Y(39.6), "DC1", 13, "middle", True, "#fff")
    d.text(X(37.6), Y(32.3), "P3", 13, "middle", True, "#fff")
    d.lines(X(53.1), Y(5.6), ["CN2"], 13, anchor="middle")
    # names on the left, with a line
    for ty, y, a, t in ((100, 13.5, 0, (("MOT1 : moteur AD", "MOT1: RA motor"),)), (174, 22.7, 3.5, (("H1 : kit Home", "H1: Homing kit"),) if KIT_HOMING else (("H1 : vide, sauf", "H1: empty, except"), ("avec le kit Home", "with the Homing kit"))),
                        (246, 29.6, 0.6, (("U13 : adaptateur USB,", "U13: USB adapter,"), ("jamais la fiche de IN1", "never the IN1 plug"))),
                        (316, 38.5, 0, (("MOT2 : moteur DEC", "MOT2: DEC motor"),)), (376, 49, 0, (("entretoise de 11 mm", "11 mm spacer (C23)"), ("(C23), au lieu de la vis", "instead of the screw")))):
        red = "IN1" in t[-1][1]
        d.line([(154, ty - 5), (162, ty - 5), (162, Y(y)), (X(a), Y(y))], RED if red else "#555", 1.2)
        d.lines(150, ty, t, 13, anchor="end", bold=red, col=RED if red else INK)
    # names on the right
    for ty, y, a, t in ((62, 4.6, 58.4, (("CN2 : prise USB-C de la carte", "CN2: USB-C socket of the board"),)), (128, 14, 61, (("Module Wi-Fi, enfiché par-dessus", "Wi-Fi module, plugged in on top"),)),
                        (196, 24.8, 50.8, (("JP1 : antenne GPS, sous le module Wi-Fi", "JP1: GPS antenna, under the Wi-Fi module"),)),
                        (236, 29.2, 53.2, (("H2 : sous le module Wi-Fi,", "H2: under the Wi-Fi module,"), ("jamais la fiche de IN1", "never the IN1 plug"))),
                        (296, 38.8, 62, (("DC1 : prise jack 12 V, en parallèle avec IN1", "DC1: 12 V jack, in parallel with IN1"),)),
                        (350, 48, 62, (("Interrupteur (rouge)", "Power switch (red)"),)), (417, 46.6, 48, (("IN1 : 12 V, + à gauche, masse à droite.", "IN1: 12 V, + on the left, ground on the right."), ("La seule place de la fiche à deux broches", "The only place for the two-pin plug")))):
        red = "never" in t[-1][1]
        if t[0][1].startswith("IN1"):
            d.line([(X(a), Y(48.2)), (X(a), ty - 5), (608, ty - 5)], "#555", 1.2)
        else:
            d.line([(X(a), Y(y)), (604, Y(y)), (604, ty - 5), (609, ty - 5)], RED if red else "#555", 1.2)
        d.lines(612, ty, t, 13, bold=red or t[0][1].startswith("IN1"), col=RED if red else INK, maxw=284)
    d.line([(612, 452), (660, 452)], "#0b3d91", 2.6, "8 4")
    d.text(668, 457, ("adaptateur USB PCB09 en place", "USB adapter PCB09 in its place"), 13)
    d.para(14, 440, ("L'adaptateur se visse sur l'entretoise. Si son trou ne tombe pas en face, il est à l'envers : le 5 V de l'USB irait sur D+. Ne branchez rien.",
                     "The adapter is screwed to the spacer. If its hole does not face it, it is the wrong way round: the 5 V of the USB would go to D+. Connect nothing."), 580, 13, bold=True, col=RED)


def mb_adapter(d):
    """The USB adapter, both faces, at 12.6 px per mm, from its Gerber files. 900 x 322."""
    k = 12.6
    d.text(14, 22, ("Adaptateur USB PCB09, les deux faces", "USB adapter PCB09, both faces"), 17, bold=True)
    for x0, back in ((54, False), (446, True)):
        y0 = 88
        X = (lambda v, x0=x0: x0 + (26 - v) * k) if back else (lambda v, x0=x0: x0 + v * k)
        Y = lambda v, y0=y0: y0 + (-2.53 - v) * k
        d.poly([(X(a), Y(c)) for a, c in ((1, -2.53), (20, -2.53), (20, -2), (21, -1.03), (25, -1.03), (26, -2), (26, -8.5), (25, -9.5), (1, -9.5), (0, -8.5), (0, -3.53))], "#e3f3e6", "#2e7d32", 1.8)
        for a, c in ((23, -5), (8.68, -5.99)):
            d.circle(X(a), Y(c), 1.6 * k, "#fff", "#555")
        d.lines(x0 + 13 * k, 44, [("Face du câble, marquée USB2", "Cable side, marked USB2") if not back else ("Face des broches, marquée H1", "Pin side, marked H1")], 13, anchor="middle", col=BLUE)
        for p, (a, c) in {"1": (13.23, -7.27), "2": (13.23, -4.73), "3": (15.77, -7.27), "4": (15.77, -4.73)}.items():
            d.pad(X(a), Y(c), p == "1", 8 if not back else 5)
        for p, (a, c) in {"1": (5.02, -7.27), "2": (5.02, -4.73), "3": (2.48, -7.27), "4": (2.48, -4.73)}.items():
            d.pad(X(a), Y(c), p == "1", 8 if back else 5)
        sep = " : " if d.lang == 0 else ": "
        if back:
            names = [("2", 5.02, 1, "end"), ("4", 2.48, 1, "start"), ("1", 5.02, 0, "end"), ("3", 2.48, 0, "start")]
            for p, a, up, an in names:
                t = {"1": ("1, carrée", "1, square"), "3": ("3, ronde", "3, round")}.get(p, (p, p))[d.lang] + sep + sig("adpp", p, d.lang)
                d.text(X(a) + (9 if an == "end" else -9), Y(-2.53) - 9 if up else Y(-9.5) + 18, t, 13, an, True, RED if p == "1" else INK)
            d.text(X(14.5), Y(-2.53) - 9, ("dos du câble", "back of the cable"), 13, "middle", col=GREY)
        else:
            for p, a, up, an in (("2", 13.23, 1, "end"), ("4", 15.77, 1, "start"), ("1", 13.23, 0, "end"), ("3", 15.77, 0, "start")):
                t = C["adp"]["pins"][p][0] + sep + colour("adp", p, d.lang).replace(" + ", tr((" et ", " and "), d.lang))
                d.text(X(a) + (9 if an == "end" else -9), Y(-2.53) - 9 if up else Y(-9.5) + 18, t, 13, an, True)
            d.text(X(3.75), Y(-2.53) - 9, ("dos des broches", "back of the pins"), 13, "middle", col=GREY)
    y = d.para(14, 232, ("Avant de souder le câble : GND, côté câble, doit biper avec la broche 3, la ronde au bout de la carte. Aucun bip (carte faite avec le fichier du 23 avril 2025) : soudez un petit fil isolé entre les deux, puis contrôlez que GND ne bipe pas avec V.USB.",
                         "Before you solder the cable: GND, on the cable side, must beep with pin 3, the round one at the end of the board. No beep (board made from the file of 23 April 2025): solder a short insulated wire between the two, then check that GND does not beep with V.USB."), 872, 13, bold=True)
    y = d.para(14, y + 2, ("Ne soudez jamais ce fil sur la broche 1, la carrée : c'est le +5 V de l'USB. La pastille carrée n'est pas la masse sur les deux faces.",
                           "Never solder this wire to pin 1, the square one: it is the +5 V of the USB. The square pad is not the ground on both faces."), 872, 13, col=RED, bold=True)
    d.para(14, y + 2, ("Il passe à environ 0.1 mm du moteur DEC (calculé) : collez du ruban polyimide sur le moteur. S'il touche, limez le bord de la carte de 0.2 mm au plus : le cuivre est à 0.25 mm du bord.",
                       "It passes about 0.1 mm from the DEC motor (calculated): stick polyimide tape on the motor. If it touches, file the edge of the board by 0.2 mm at most: the copper is 0.25 mm from the edge."), 872, 13)


def card_row(row, h=CH):
    def f(d):
        ox, d.card_h = d.ox, h
        for i, (cid, draw) in enumerate(row):
            d.ox = ox
            dy = card(d, 8 + i * 298, cid, *CARD_HEAD.get(cid, ()))
            d.oy += dy
            draw(d)
            d.oy -= dy
        d.ox = ox
    return h, f


# ---------------------------------------------------------------- drawing 4: the four ways to feed the mount
def block(d, x0, x1, y, a, b=None, fill="#fff", stroke="#333", h=44, bold=True):
    d.rect(x0, y - h / 2, x1 - x0, h, fill, stroke, 1.8)
    c = (x0 + x1) / 2
    if b:
        d.text(c, y - 4, a, 13, "middle", bold)
        d.text(c, y + 14, b, 13, "middle")
    else:
        d.text(c, y + 5, a, 13, "middle", bold)


def tube(d, x0, x1, y, t, note):
    d.rect(x0, y - 26, x1 - x0, 52, "#fff", "#555", 2, 9, "8 5")
    d.text((x0 + x1) / 2, y - 34, t, 13, "middle", True)
    d.text((x0 + x1) / 2, y + 42, note, 13, "middle")


VAR_NOTE = {
    "A": ("F1 est à ajouter : il n'y en a pas sur les photos. À pleine charge des deux côtés (%s), F0 peut fondre : rester sous 5 A en tout.",
          "F1 must be added: there is none on the photos. At full load on both sides (%s), F0 can blow: stay below 5 A in all."),
    "B": ("F1 : 3 A, jamais plus. L'ancienne carte de la platine a des pistes de 1 mm. Total : %s en continu.", "F1: 3 A, never more. The old saddle board has 1 mm tracks. Total: %s continuous."),
    "C": ("F1 en ligne, près de la fiche de IN1. À pleine charge des deux côtés (%s), F0 peut fondre : rester sous 5 A en tout.", "F1 in line, close to the IN1 plug. At full load on both sides (%s), F0 can blow: stay below 5 A in all."),
    "D": ("F1 : 10 A seulement avec la nouvelle platine. Total : %s en continu.", "F1: 10 A only with the new saddle. Total: %s continuous."),
}


def var(cfg):
    kit21, kit22 = cfg in "BD", cfg in "CD"
    red = "red"

    def f(d):
        d.rect(8, 0, 884, 256, "#fff", "#8b8b8b", 1.2, 8)
        d.text(22, 26, CONFIGS[cfg], 17, bold=True)
        fu = {k: v[cfg] for k, v in FUSES.items() if cfg in v}
        sad = ("Nouvelle platine", "new saddle") if kit22 else ("Platine v2.0", "v2.0 saddle")
        cur = ("%s A en continu" % AMPS["saddle"][cfg], "%s A continuous" % AMPS["saddle"][cfg])
        mb, mc = ("Carte principale", "Main board"), ("%d A au plus" % AMPS["mount"][cfg], "%d A at most" % AMPS["mount"][cfg])
        if kit21:
            y, yu, yd = 136, 88, 184
            d.rect(16, 42, 288, 172, Z_FIX, None)
            d.poly([(388, 42), (694, 42), (694, 146), (884, 146), (884, 214), (388, 214)], Z_BODY, Z_BODY, 0)
            d.rect(766, 58, 118, 60, Z_SAD, None)
            d.wire([(88, y), (548, y)], red, "main")
            d.wire([(548, y), (548, yu), (780, yu)], red, "main")
            d.wire([(548, y), (548, yd), (780, yd)], red, "main")
            block(d, 22, 88, y, "12 V", ("batterie", "battery"))
            d.fuse(130, y, "F0", fu["F0"], 56, 40)
            block(d, 176, 230, y, "XT60", None, "#fff7d6", "#a07800", 32)
            d.fuse(270, y, "F3", fu["F3"], 56, 40)
            tube(d, 310, 382, y, ("tube AD", "RA tube"), ("2 fils", "2 wires"))
            d.wire([(306, y), (386, y)], red, "main")
            block(d, 396, 452, y, "MR30", None, "#fff7d6", "#a07800", 32)
            block(d, 466, 532, y, "Pololu", "5388", "#dff0df", "#2e7d32")
            d.fuse(592, yu, "F1", fu["F1"], 56, 40)
            d.fuse(592, yd, "F2", fu["F2"], 56, 40)
            block(d, 632, 686, yu, "XT30", None, "#fff7d6", "#a07800", 32)
            block(d, 632, 686, yd, "IN1", None, "#fff7d6", "#a07800", 32)
            tube(d, 698, 762, yu, ("tube DEC", "DEC tube") if kit22 else ("arbre DEC", "DEC shaft"), ("2 fils", "2 wires"))
            d.wire([(694, yu), (766, yu)], red, "main")
            block(d, 770, 882, yu, sad, cur, "#fff", "#a86a10")
            block(d, 770, 882, yd, mb, mc, "#fff", "#2e7d32")
            d.text(130, 178, size(W[2]), 13, "middle")
            d.text(270, 178, size(W[5]), 13, "middle")
            d.text(424, 178, size(W[7]), 13, "middle")
            d.text(24, 60, ("CÂBLE", "CABLE"), 13, bold=True, col=GREY)
            d.text(296, 60, ("BRIDE, fixe", "FLANGE, fixed"), 13, "end", True, col=GREY)
            d.text(396, 60, ("CORPS", "BODY"), 13, bold=True, col=GREY)
            d.text(612, 126, size(W[9]), 13, "middle")
            d.text(612, 157, size(W[11]), 13, "middle")
        else:
            y = 128
            d.rect(16, 42, 146, 172, Z_OUT, None)
            d.rect(176, 42, 490, 172, Z_BODY, None)
            d.rect(758, 90, 126, 76, Z_SAD, None)
            d.wire([(100, y), (772, y)], red, "main")
            block(d, 22, 100, y, "12 V", ("alimentation", "supply"))
            d.fuse(134, y, "F0", fu["F0"], 50, 40)
            block(d, 190, 250, y, "jack", "DC1", "#fff7d6", "#a07800")
            block(d, 264, 422, y, mb, mc, "#fff", "#2e7d32", 62)
            block(d, 436, 490, y, "IN1", None, "#fff7d6", "#a07800", 32)
            d.fuse(530, y, "F1", fu["F1"], 56, 40)
            if kit22:
                block(d, 584, 640, y, "XT30", None, "#fff7d6", "#a07800", 32)
            tube(d, 676, 748, y, ("tube DEC", "DEC tube") if kit22 else ("arbre DEC", "DEC shaft"), ("2 fils", "2 wires"))
            d.wire([(672, y), (752, y)], red, "main")
            block(d, 764, 880, y, sad, cur, "#fff", "#a86a10")
            d.text(24, 60, ("CÂBLE", "CABLE"), 13, bold=True, col=GREY)
            d.text(188, 60, ("CORPS, tourne avec AD", "BODY, turns with RA"), 13, bold=True, col=GREY)
            d.text(343, 182, ("jack et IN1 reliés sur la carte", "jack and IN1 joined on the board"), 13, "middle")
            d.text(343, 200, ("l'interrupteur ne coupe pas la platine", "the switch does not cut the saddle"), 13, "middle")
            d.text(530, 172, ("en ligne", "in line"), 13, "middle")
            d.text(89, 172, ("fil : à confirmer", "wire: to be confirmed"), 13, "middle", maxw=140)
            if kit22:
                d.text(562, 98, size(W[33]), 13, "middle")
            else:
                d.text(596, 98, ("fil : à confirmer", "wire: to be confirmed"), 13, "middle")
        t = "%s A" % total(cfg)
        d.para(22, 232, tuple(s % t for s in VAR_NOTE[cfg]), 856, 13, 17)
    return f


# ---------------------------------------------------------------- drawing 5: where the cables go
def pair(d, pts, net, usb=False):
    """Two wires together, or the USB cable."""
    q = [(a + d.ox, b + d.oy) for a, b in pts]
    path = "M" + " L".join("%g %g" % (round(a, 1), round(b, 1)) for a, b in q)
    for w, c in ((14, "#fff"), (10, "#111" if not usb else "#5b6168"), (4, COLOURS["red"][1] if not usb else "#7fd39a")):
        d.raw('<path d="%s" fill="none" stroke="%s" stroke-width="%g" stroke-linejoin="round"/>' % (path, c, w))
    for (a, b), (c, e) in zip(q, q[1:]):
        d._seg(a, b, c, e, 5, "cable " + net)


def box(d, X, Z, x0, x1, z0, z1, fill, stroke="#7c858e", dash=None, sw=1.2, rx=2):
    d.rect(X(x0), Z(z1), (x1 - x0) * X(None), (z1 - z0) * X(None), fill, stroke, sw, rx, dash)


def axes(k, x0, px, z1, py):
    return (lambda x: k if x is None else px + (x - x0) * k), (lambda z: py + (z1 - z) * k)


P_COL, C_COL = "#0b3d91", "#b3541e"


def pt_section(d):
    """Vertical section of the mount in its home position, from the 3D model. 900 x 756."""
    X, Z = axes(3.95, -95, 164, 131, 14)
    met, dk = "#d3d8dd", "#b3bbc3"
    d.rect(X(-45), Z(119), 95 * 3.95, 110 * 3.95, Z_BODY, None)
    for a in ((-48, 52, 0, 9), (-54, -45, 2, 122), (50, 52, 5, 119), (-48, 52, 119, 122)):
        box(d, X, Z, *a, dk)
    box(d, X, Z, -94.7, -62.5, 10, 130, Z_SAD, "#a86a10", None, 1.8)
    box(d, X, Z, -87, -66, 44, 96, "#fff", "#2e7d32", None, 1.4)
    box(d, X, Z, -62.5, -22, 30, 110, met)
    box(d, X, Z, -42, 42, -17, 27, met)
    box(d, X, Z, -20.5, -11.5, 48, 92, dk)
    box(d, X, Z, -22, 22, 33.5, 42.5, dk)
    box(d, X, Z, -62.5, -12, 60.5, 79.5, "#8f99a3")
    box(d, X, Z, -9.5, 9.5, -17, 43, "#8f99a3")
    box(d, X, Z, -32, 32, -30.5, -8.5, "#f3c4c1", "#a63a34", None, 1.6)
    box(d, X, Z, -40, 40, -45.5, -30.5, dk)
    box(d, X, Z, -73.5, -7.5, 61.8, 78.2, "#fff", "#1f5fd0", None, 2)
    box(d, X, Z, -8, 8, -20, 46.5, "#fff", "#1f5fd0", None, 2)
    box(d, X, Z, -51, -28.7, -27, -9, "#fff", "#444", None, 1.8)
    box(d, X, Z, 40, 49, 72.5, 111.5, "#cfead2", "#2e7d32", None, 1.6)
    box(d, X, Z, -7.5, 49.5, 112.5, 115, "#2e7d32", "#14532d")
    box(d, X, Z, -5.5, -0.5, 106, 112.5, DARK)
    box(d, X, Z, 7.6, 38.6, 58.4, 72.1, "#ffe3c7", C_COL, "6 4", 1.6)
    box(d, X, Z, 16, 42, 44.8, 55, "#ffe9a8", "#a07800", None, 1.6)
    # cables
    pair(d, [(X(-40), Z(-14.5)), (X(0), Z(-14.5)), (X(0), Z(62)), (X(9), Z(62))], "5-6")
    pair(d, [(X(-76), Z(54)), (X(-76), Z(66.5)), (X(9), Z(66.5))], "13-14")
    pair(d, [(X(-83), Z(73.8)), (X(-3), Z(73.8)), (X(-3), Z(106))], "usb", True)
    pair(d, [(X(44.5), Z(73)), (X(44.5), Z(65)), (X(38), Z(65))], "7-10")
    box(d, X, Z, 37.4, 43.6, 107.4, 112.5, DARK)
    pair(d, [(X(41.6), Z(98)), (X(36.4), Z(98)), (X(36.4), Z(102)), (X(40.5), Z(102)), (X(40.5), Z(107.4))], "11-12")
    # names
    d.lines(X(-93.5), Z(124), [("Nouvelle platine,", "new saddle,"), ("tourne avec DEC", "turns with DEC")], 13, bold=True)
    d.lines(X(-85.5), Z(91), [("cartes 12 V", "12 V and"), ("et USB", "USB boards")], 13)
    d.lines(X(-60), Z(103), [("réducteur", "DEC"), ("DEC", "reducer")], 13)
    d.text(X(-40), Z(14), ("réducteur AD", "RA reducer"), 13)
    d.text(X(12), Z(-1), ("arbre creux", "hollow shaft"), 13)
    d.text(X(3), Z(-26), ("nouvelle bride, fixe", "new flange, fixed"), 13, maxw=112)
    d.text(X(0), Z(-40), ("plaque Vixen", "Vixen plate"), 13, "middle")
    d.lines(X(29), Z(51), [("ENTRÉE,", "INPUT,"), ("PLATINE", "SADDLE")], 13, anchor="middle", bold=True)
    d.text(X(24), Z(67.5), ("écran", "guard"), 13, "middle")
    d.text(X(4), Z(108), ("adaptateur", "USB adapter"), 13)
    d.text(X(4), Z(103.4), ("USB sur U13", "on U13"), 13)
    d.text(X(34), Z(97.6), ("fiche de IN1", "IN1 plug"), 13, "end")
    # names outside, with a line
    for x, z, ty, t in ((44.5, 108, 96, (("carte à", "fuse"), ("fusibles", "board"))), (52, 85, 190, (("plaque", "bottom"), ("inférieure", "plate"))), (45, 113.6, 40, (("carte", "main"), ("principale", "board")))):
        d.line([(X(x), Z(z)), (X(58), Z(z)), (X(58), ty + 4), (X(60.5), ty + 4)], "#555", 1.2)
        d.lines(X(61.5), ty, t, 13)
    d.line([(X(42), Z(51)), (X(60.5), Z(51))], "#555", 1.2)
    d.lines(X(61.5), Z(51) - 4, [("connecteurs :", "connectors:"), ("voir le détail", "see the detail")], 13)
    d.lines(12, Z(-10), [("fusible F3,", "fuse F3,"), ("sur le côté", "on the side"), ("de la bride", "of the flange")], 13)
    d.line([(100, Z(-14)), (X(-51), Z(-14))], "#555", 1.2)
    # passages and ties
    for a, b, c, e in ((-34, -20.5, -34, -16), (-13, -21, -13, -16), (-16, -4, -8.8, -4), (-70, 82.5, -70, 75.4), (-38, 84, -38, 79.2)):
        d.line([(X(a), Z(b)), (X(c), Z(e))], P_COL, 2.2)
    for t, x, z in (("P1", -34, -20.5), ("P2", -13, -21), ("P3", 0, 4), ("P4", -16, -4), ("P6", -70, 82.5), ("P7", -38, 66.5), ("P8", -38, 84)):
        d.tag(X(x), Z(z), t, P_COL)
    d.tag(X(-76), Z(51), ("tiroir", "drawer"), C_COL)
    d.tag(X(-3), Z(88), "USB", C_COL)
    d.lines(X(2.8), Z(91.5), [("boucle devant", "loop next to"), ("le moteur AD", "the RA motor")], 13)
    w = d.tag(X(26), Z(-17), ("bras", "arm"), C_COL)
    d.line([(X(26) + w / 2, Z(-17)), (X(47), Z(-17))], C_COL, 1.6)
    d.lines(X(48.5), Z(-14), [("bras du câble, derrière", "cable arm, behind"), ("ce plan de coupe", "this section")], 13)
    # legend
    y = 742
    pair(d, [(14, y - 5), (62, y - 5)], "legend a")
    d.text(72, y, ("deux fils, + et −", "two wires, + and −"), 13)
    pair(d, [(206, y - 5), (254, y - 5)], "legend b", True)
    d.text(264, y, ("câble USB", "USB cable"), 13)
    d.tag(364, y - 5, "P1", P_COL)
    d.text(384, y, ("passage", "passage"), 13)
    d.tag(470, y - 5, "A", C_COL)
    d.text(490, y, ("collier", "zip tie"), 13)
    d.rect(560, y - 14, 48, 18, "#fff", "#1f5fd0", 2)
    d.text(616, y, ("tube : l'arbre creux tourne autour", "tube: the hollow shaft turns round it"), 13)


SLOT = {1: 11.7, 2: 17.7, 3: 23.7, 4: 29.7}       # x of the slots of the guard
FREE = bench("bride : %(flange.mark)s mm, platine : %(saddle.mark)s mm", "flange: %(flange.mark)s mm, saddle: %(saddle.mark)s mm")


def pt_detail(d):
    """The connectors under the wire guard, enlarged. 900 x 474."""
    d.text(14, 22, ("Détail : les huit fils, l'écran et les colliers A à D", "Detail: the eight wires, the guard and ties A to D"), 17, bold=True)
    d.text(14, 42, ("Dessin de principe, vu de la plaque latérale A. En vrai, ENTRÉE et PLATINE sont côte à côte ; ici, l'une est dessinée au-dessus de l'autre.",
                    "Principle, seen from lateral plate A. In reality INPUT and SADDLE lie side by side; here one is drawn above the other."), 13, col=GREY)
    X, Z = axes(11.4, -14, 62, 78, 58)
    d.rect(X(-14), Z(78), 64 * 11.4, 36 * 11.4, Z_BODY, None)
    box(d, X, Z, 50, 52, 42, 78, "#b3bbc3")
    box(d, X, Z, -14, -7.5, 61.8, 78, "#fff", "#1f5fd0", None, 2)
    box(d, X, Z, -8, 8, 42, 46.5, "#fff", "#1f5fd0", None, 2)
    box(d, X, Z, 8.6, 38.6, 57.2, 74.6, "#ffe3c7", C_COL, "6 4", 1.6)
    # saddle lead, flange lead, then the two leads of the fuse board, that pass over them
    pair(d, [(X(-14), Z(67)), (X(1.6), Z(67)), (X(1.6), Z(63.5)), (X(47.4), Z(63.5)), (X(47.4), Z(46.2)), (X(39), Z(46.2))], "13-14")
    pair(d, [(X(-3.4), Z(42)), (X(-3.4), Z(59.7)), (X(43.6), Z(59.7)), (X(43.6), Z(52.6)), (X(40.9), Z(52.6))], "5-6")
    pair(d, [(X(47.4), Z(78)), (X(47.4), Z(67.3)), (X(11), Z(67.3)), (X(11), Z(52.6)), (X(17), Z(52.6))], "7-8")
    pair(d, [(X(43.4), Z(78)), (X(43.4), Z(71.1)), (X(7), Z(71.1)), (X(7), Z(46.2)), (X(19), Z(46.2))], "9-10")
    for x0, x1, z, t, a, b in ((17.1, 40.9, 52.6, ("ENTRÉE", "INPUT"), "MR30-M", "MR30-FB"), (19, 39, 46.2, ("PLATINE", "SADDLE"), "XT30U-F", "XT30U-M")):
        m = (x0 + x1) / 2
        for p, q, n, f in ((x0, m, a, "#fff7d6" if a == "MR30-M" else "#ffe9a8"), (m, x1, b, "#ffe9a8" if a == "MR30-M" else "#fff7d6")):
            box(d, X, Z, p, q, z - 2.2, z + 2.2, f, "#a07800", None, 1.8)
            d.text((X(p) + X(q)) / 2 + (0 if q == m else 8), Z(z) - 4, t, 13, "middle", True)
            d.text((X(p) + X(q)) / 2 + (0 if q == m else 8), Z(z) + 13, n, 13, "middle")
    # ties: A round the two upper pairs, B round the four, C round the connectors, D on the flange pair
    for x, z0, z1 in ((SLOT[2], 65.9, 72.5), (SLOT[3], 58.3, 72.5), (SLOT[4], 43.4, 55.4)):
        d.rect(X(x) - 6, Z(z1), 12, (z1 - z0) * 11.4, "none", "#111", 3.4, 3)
    for t, x, z in (("A", SLOT[2] - 2.6, 69.2), ("B", SLOT[3] + 2.6, 61.6), ("C", SLOT[4], 56.1), ("D", 43.6, 56.2)):
        d.tag(X(x), Z(z), t, C_COL)
    for i, x in SLOT.items():
        d.text(X(x), Z(75.2), str(i), 14, "middle", True)
        d.line([(X(x), Z(74.6)), (X(x), Z(73.4))], "#333", 1.4)
    d.text(X(9.4), Z(75.4), ("fentes", "slots"), 13, "end", bold=True)
    for x, z, t in ((-8.6, 67, "13 14"), (-3.4, 50.2, "5 6"), (34.6, 67.3, "7 8"), (34.6, 71.1, "9 10")):
        d.pill(X(x), Z(z), t)
    d.tag(X(41), Z(65.4), "P5", P_COL)
    d.lines(12, Z(71), [("tube", "DEC"), ("DEC", "tube")], 13, bold=True)
    d.text(X(-1), Z(43.6), ("tube AD", "RA tube"), 13, bold=True)
    d.lines(X(-13.6), Z(57.4), [("fil libre du", "free wire from"), ("tube au ruban", "the tube to"), ("(fente 3) :", "the tape (slot 3):")], 13, maxw=104)
    d.lines(X(-13.6), Z(52.4), [bench("bride %(flange.mark)s mm", "flange %(flange.mark)s mm"), bench("platine %(saddle.mark)s mm", "saddle %(saddle.mark)s mm")], 13, bold=True)
    d.text(X(31), Z(75.4), ("écran des fils", "wire guard"), 13)
    d.lines(X(52) + 8, Z(62), [("plaque", "bottom"), ("inférieure", "plate")], 13)
    d.lines(X(52) + 8, Z(76), [("vers la", "to the"), ("carte à", "fuse"), ("fusibles", "board")], 13)


def pt_front(d):
    """The same place, seen from the bottom plate, from the 3D model. 900 x 440."""
    d.text(14, 22, ("De quel côté passer les fils", "On which side the wires go"), 17, bold=True)
    d.text(14, 42, ("Coupe à la fente 3, vue du côté de la plaque inférieure, ouverte. La bride est en bas.", "Section at slot 3, seen from the side of the bottom plate, open. The flange is at the bottom."), 13, col=GREY)
    k, x0, y0 = 6.3, 14, 58
    Y, Z = (lambda v: k if v is None else x0 + (v + 25) * k), (lambda v: y0 + (81 - v) * k)
    d.rect(Y(-25), Z(81), 75 * k, 54 * k, Z_BODY, None)
    box(d, Y, Z, -25, -3, 53, 81, "#c9ced4", "#555")
    box(d, Y, Z, -18, 18, 33.5, 42.5, "#b9d3a8", "#4f7a35")
    box(d, Y, Z, 5, 47, 75.5, 81, "#d3d8dd", "#7c858e")
    box(d, Y, Z, 13.5, 44.9, 51, 56, "#d3d8dd", "#7c858e")
    box(d, Y, Z, 17.5, 42, 56, 70.2, "#d9a6a6", "#7a1015")
    box(d, Y, Z, 11.4, 13.4, 56.4, 72.1, "#ffe3c7", C_COL)
    box(d, Y, Z, -14.1, -8.4, 42.5, 53, "#d9b45a", "#7a5a10")
    for a, b, z0, z1, pins in ((-6.55, 5.35, 46.8, 51.7, 3), (5.9, 11.1, 44.8, 55, 2)):
        d.rect(Y(a), Z(z1), (b - a) * k, (z1 - z0) * k, "#ffe9a8", "#a07800", 1.8, 8)
        for i in range(pins):
            t = (i - (pins - 1) / 2) * (3.5 if pins == 3 else 5)
            d.circle(Y((a + b) / 2 + (t if pins == 3 else 0)), Z((z0 + z1) / 2 + (0 if pins == 3 else t)), 5, GOLD if pins == 2 or i != 1 else "#fff", DARK)
    # places of the eight wires at slot 3: flange low, saddle above, leads of the fuse board against the guard
    for n, y, z in ((5, 3.9, 62.7), (6, 3.9, 65.7), (13, 3.9, 68.7), (14, 6.9, 68.7), (7, 6.9, 62.7), (8, 6.9, 65.7), (9, 9.9, 62.7), (10, 9.9, 65.7)):
        d.circle(Y(y), Z(z), 9, COLOURS[W[n]["col"]][1], "#111", 1.6)
        d.raw('<text x="%g" y="%g" font-size="12" font-weight="bold" text-anchor="middle" fill="#fff">%d</text>' % (Y(y) + d.ox, Z(z) + d.oy + 4.3, n))
    d.rect(Y(1.6), Z(71), 10.6 * k, 10.4 * k, "none", "#111", 3, 6)
    d.lines(Y(-24), Z(77), [("moteur", "RA"), ("AD", "motor")], 14, bold=True)
    d.text(Y(26), Z(77.5), ("moteur DEC", "DEC motor"), 13, "middle", True)
    d.lines(Y(29.7), Z(65), [("FREIN : aucun", "BRAKE: no"), ("autre fil de ce côté", "other wire on this side")], 13, anchor="middle", bold=True, col="#7a1015")
    d.text(Y(29.7), Z(52.4), ("support du frein", "brake support"), 13, "middle")
    d.text(Y(0), Z(37), ("grande poulie AD, tourne", "large RA pulley, turns"), 13, "middle", True)
    d.tag(Y(-11.25), Z(50.5), "D", C_COL)
    d.tag(Y(-1.4), Z(66.4), "B", C_COL)
    d.text(Y(-24.4), Z(48.6), ("entretoise", "spacer of"), 13)
    d.text(Y(-24.4), Z(46), ("du moteur", "the RA"), 13)
    d.text(Y(-24.4), Z(43.4), ("AD", "motor"), 13)
    d.text(Y(-0.6), Z(44.1), ("ENTRÉE", "INPUT"), 13, "middle", True)
    d.text(Y(12.2), Z(46), ("PLATINE, sur chant", "SADDLE, on its edge"), 13, bold=True)
    d.line([(Y(12.4), Z(72.1)), (Y(12.4), Z(73.6)), (Y(14.4), Z(73.6))], C_COL, 1.4)
    d.text(Y(15), Z(72.8), ("écran", "guard"), 13)
    x, y = 508, 74
    d.text(x, y, ("Règles", "Rules"), 15, bold=True)
    y += 24
    for t in (("Les fils suivent l'écran du côté du moteur AD, jamais du côté du frein.", "The wires follow the guard on the side of the RA motor, never on the side of the brake."),
              bench("Le ruban de chaque paire est à la fente 3 : blanc, %(flange.mark)s mm du tube AD ; jaune, %(saddle.mark)s mm du tube DEC. Ni plus long, ni tiré plus loin.",
                    "The tape of each pair sits at slot 3: white, %(flange.mark)s mm from the RA tube; yellow, %(saddle.mark)s mm from the DEC tube. No longer, and not pulled further."),
              ("ENTRÉE à plat, côté moteur AD. PLATINE sur chant, côté frein. ENTRÉE n'a pas de verrou : entourez la jonction de ruban polyimide.", "INPUT flat, on the RA motor side. SADDLE on its edge, on the brake side. INPUT has no lock: wrap the joint in polyimide tape."),
              ("Pliez les fils 7 et 8 vers le haut d'environ 30°, au ras du capuchon.", "Bend wires 7 and 8 up by about 30°, right at the cap."),
              ("Une bande de 1 mm passe librement entre les connecteurs et la grande poulie AD.", "A strip 1 mm thick passes freely between the connectors and the large RA pulley."),
              ("Une bande de papier glisse encore entre les fils et la plaque inférieure (%s mm calculés)." % GAP["plate"], "A strip of paper still slides between the wires and the bottom plate (%s mm calculated)." % GAP["plate"]),
              ("Fils du frein : à travers la fenêtre du berceau, puis petit collier devant sa jambe. Dévissez-les d'abord de P3, plaque supérieure ouverte.", "Brake wires: through the window of the cradle, then a small tie in front of its leg. First unscrew them from P3, with the top plate open.")):
        d.circle(x + 5, y - 5, 3, "#c26a00", "#c26a00")
        y = d.para(x + 16, y, t, 366, 13) + 8


def pt_tables(d):
    y = 22
    d.text(14, y, ("Passages", "Passages"), 17, bold=True)
    for t, name, dim, what in PASSAGES:
        y += 26
        d.tag(28, y - 5, t, P_COL)
        d.text(52, y, name, 13, maxw=330)
        d.text(394, y, dim, 13, bold=True, maxw=110)
        y = d.para(516, y, what, 374, 13) - 17


def pt_ties(d):
    """The ties, for the PDF. The page has them as a table."""
    y = 22
    d.text(14, y, ("Colliers", "Zip ties"), 17, bold=True)
    for t, name, dim, what in TIES:
        y += 27
        d.tag(52, y - 5, t, C_COL)
        d.text(98, y, name, 13, bold=True, maxw=270)
        d.text(372, y, dim, 13, maxw=96)
        y = d.para(470, y, tuple(plain(v)[0] for v in what), 420, 13) - 17


def pt_strips(d):
    y, k, x0 = 22, 2.5, 262
    d.text(14, y, ("Longueurs calculées le long de chaque chemin, en mm", "Calculated lengths along each path, in mm"), 17, bold=True)
    d.text(14, y + 20, ("Lues dans le modèle 3D, bouts à souder compris. Dans l'arbre et après, ce sont les repères et les coupes qui comptent.",
                        "Read in the 3D model, ends to solder included. In the shaft and after it, the marks and the cuts are what counts."), 13, col=GREY)
    y += 34
    for ws, cfg, t, segs in PATHS:
        w = W[ws[0]]
        n = " + ".join(map(str, ws)) if len(ws) < 3 else "%d – %d" % (ws[0], ws[-1])
        first = w["alt_cut"].get(cfg, w["cut"])
        d.text(14, y + 16, tuple(("%s : %s" if i == 0 else "%s: %s") % (n, t[i]) for i in (0, 1)), 13, bold=True, maxw=244)
        p = num(sum(v for _, v, _ in segs), d.lang)
        d.text(14, y + 34, ("chemin %s, couper d'abord %s" % (p, mm(first)), "path %s, first cut %s" % (p, mm(first))) if first >= 200 else ("chemin %s, couper %s" % (p, mm(first)), "path %s, cut %s" % (p, mm(first))), 13, maxw=244)
        x = x0
        for name, ln, kind in segs:
            d.rect(x, y + 20, ln * k, 20, {"tube": "#cfe0ff", "free": "#fff0a8"}.get(kind, "#e8ebee"), "#444", 1.2, 2)
            d.text(x + ln * k / 2, y + 35, num(ln, d.lang), 13, "middle", True)
            d.text(x + ln * k / 2, y + 14, name, 13, "middle")
            x += ln * k
        note = {11: ("Pliez le reste à plat au-dessus du moteur AD, sous le Teensy", "Fold the rest flat above the RA motor, under the Teensy")}.get(ws[0])
        if note:
            d.text(x + 8, y + 35, note, 13, bold=True, col="#b34700", maxw=888 - x - 8)
        y += 48
    y += 18
    for f, x, t in (("#cfe0ff", x0, ("dans un tube", "inside a tube")), ("#fff0a8", x0 + 140, ("fil libre", "free wire")), ("#e8ebee", x0 + 262, ("fil tenu ou guidé", "wire held or guided"))):
        d.rect(x, y - 11, 24, 14, f, "#444", 1.2, 2)
        d.text(x + 32, y, t, 13)
    y += 34
    d.text(14, y, ("Autres câbles (chemin calculé)", "Other cables (calculated path)"), 15, bold=True)
    for a, b in OTHERS:
        y += 22
        d.text(14, y, a, 13, bold=True, maxw=236)
        y = d.para(262, y, b, 626, 13) - 17


OTHERS = [
    (("20 à 23 : moteur AD → MOT1", "20 to 23: RA motor → MOT1"), ("%d mm, les fils sortant vers le moteur DEC. En garder 150 mm au moins." % W[20]["need"], "%d mm, with the wires on the DEC motor side. Keep at least 150 mm." % W[20]["need"])),
    (("24 à 27 : moteur DEC → MOT2", "24 to 27: DEC motor → MOT2"), ("%d mm, les fils sortant vers le moteur AD, attachés à l'entretoise de l'adaptateur USB. En garder 150 mm au moins." % W[24]["need"], "%d mm, with the wires on the RA motor side, tied to the spacer of the USB adapter. Keep at least 150 mm." % W[24]["need"])),
    (("28 et 29 : frein → P3", "28 and 29: brake → P3"), ("%d mm avec le kit Alimentation, à travers la fenêtre du berceau. Sans ce kit : entre les deux moteurs, vers le haut. %d mm au moins pour ouvrir la plaque de %d mm, %d mm pour sortir le berceau de 35 mm." % (W[28]["need"], _BRK[0], DOOR, _BRK[1]),
     "%d mm with the Power kit, through the window of the cradle. Without this kit: up between the two motors. At least %d mm to open the plate by %d mm, %d mm to pull the cradle out by 35 mm." % (W[28]["need"], _BRK[0], DOOR, _BRK[1]))),
    (("30 : antenne GPS → JP1", "30: GPS antenna → JP1"), ("%d mm, tout reste sur la plaque supérieure." % W[30]["need"], "%d mm, everything stays on the top plate." % W[30]["need"])),
    (("31 : antenne Wi-Fi → module", "31: Wi-Fi antenna → module"), ("%d mm au plus, sur 150, le long du châssis principal B puis entre les bornes des deux moteurs. L'attacher sous la plaque supérieure, à 8 mm au moins de la courroie DEC, qui tourne juste en dessous." % W[31]["need"],
     "%d mm at most, out of 150, along main frame B, then between the terminals of the two motors. Tie it under the top plate, at least 8 mm from the DEC belt, which turns just below." % W[31]["need"])),
]


# ---------------------------------------------------------------- the four length drawings
PAIR_COL = {"5": "#e07a2f", "6": "#e07a2f", "13": "#1d4e89", "14": "#1d4e89", "7": "#fdeab8", "8": "#fdeab8", "9": "#8fb8d8", "10": "#8fb8d8"}       # four different greys once printed
P_FIX, P_PUL, P_CR = ("#d9dcdf", "#80868c"), ("#f0b9b9", "#a02c2c"), ("#e8dff0", "#7b5a96")
CON_BOX = {"ENTRÉE": ((29, -0.6, 49.25), (11.9, 5.95, 2.45)), "PLATINE": ((29, 8.5, 49.9), (10.05, 2.6, 5.1))}      # centre and half size


def pts(t):
    """'10,-25,360 ...' in 0.1 mm -> points in mm."""
    return [tuple(int(v) / 10 for v in p.split(",")) for p in t.split()]


def rings(view, part, dx=0):
    return [[(a + dx, b) for a, b in pts(t)] for t in SHAPES[view][part]]


def block3(d, U, V, u0, u1, v0, v1, fill, stroke="#333", sw=1.2, rx=1):
    d.rect(U(u0), V(v1), U(u1) - U(u0), V(v0) - V(v1), fill, stroke, sw, rx)


def ropes(d, U, V, k, state, axes, order):
    """The wires of one state, seen along the third axis, the farthest first."""
    for n in order:
        d.rope([(U(p[axes[0]]), V(p[axes[1]])) for p in pts(CURVES[state][n])], PAIR_COL[n], 3 * k, tag="wire " + n)


def tubes_xz(d, X, Z):
    """The ends of both tubes, cut, and the pulleys, in a view with x to the right and z up."""
    for a, b, c, e in ((-8, -6.6, 38, 46.5), (6.6, 8, 38, 46.5), (-20, -7.5, 61.8, 63), (-20, -7.5, 77, 78.2)):
        block3(d, X, Z, a, b, c, e, "#fff", "#1f5fd0", 1.6)
    if KIT_HOMING:
        for a, b, c, e in ((-9.4, -8, 43.3, 46.5), (8, 9.4, 43.3, 46.5), (-12.9, -9.4, 45.6, 46.4), (9.4, 12.9, 45.6, 46.4), (-10.7, -7.5, 60.6, 61.8), (-10.7, -7.5, 78.2, 79.4), (-8.4, -7.6, 57.1, 60.6), (-8.4, -7.6, 79.4, 82.9)):
            block3(d, X, Z, a, b, c, e, "#333", "#111", 0.8, 0)


def conn_xz(d, X, Z, dx=0):
    for n, en in (("PLATINE", "SADDLE"), ("ENTRÉE", "INPUT")):
        (x, _, z), (a, _, c) = CON_BOX[n]
        block3(d, X, Z, x - a + dx, x + a + dx, z - c, z + c, "#ffe9a8" if n == "ENTRÉE" else "#fff7d6", "#a07800", 1.6, 3)


def ln_head(d, x, y, t):
    d.para(x, y, t, 432, 14, 18, bold=True)


def ln_slack(d):
    """Cradle 10 mm out, then fully in. 900 x 560."""
    k, lim = 5.68, (-16, 60, 40, 84)
    for i, (state, dx) in enumerate((("closed", 10), ("home", 0))):
        x0, y0 = 8 + i * 452, 44
        ln_head(d, x0, 14, (("1. Berceau sorti de 10 mm : serrez le collier B à la fente 3", "1. Cradle 10 mm out: tighten tie B at slot 3"), ("2. Berceau à fond : le mou forme deux arcs près des tubes", "2. Cradle fully in: the slack makes two arcs near the tubes"))[i])
        X, Z = d.window(x0, y0, lim, k)
        d.shape(rings("side", "cr", dx), X, Z, *P_CR)
        d.shape(rings("side", "pul"), X, Z, *P_PUL)
        if i:
            block3(d, X, Z, 50, 52, 38, 86, P_FIX[0], P_FIX[1], 1.2, 0)
        tubes_xz(d, X, Z)
        conn_xz(d, X, Z, dx)
        ropes(d, X, Z, k, state, (0, 2), ("14", "13", "6", "5"))
        xs = SLOT[3] + dx
        block3(d, X, Z, xs - 1.5, xs + 1.5, 61.2, 67.1, "#fff", "#111", 1.2, 0)          # white tape, flange
        block3(d, X, Z, xs - 1.5, xs + 1.5, 67.1, 70.2, "#ffd400", "#111", 1.2, 0)       # yellow tape, saddle
        d.rect(X(xs) - 13, Z(71.2), 26, (71.2 - 60) * k, "none", "#111", 3, 3)
        d.close()
        d.pill(*((X(9.5), Z(70.2)) if i == 0 else (X(-3.2), Z(76.2))), "13 14")
        d.pill(*((X(9.3), Z(55.4)) if i == 0 else (X(-4.2), Z(52))), "5 6")
        d.label(X(29 + dx), Z(49.2) + 5, ("ENTRÉE et PLATINE", "INPUT and SADDLE"), "middle", 13, True)
        d.bar(X(-7), Z(80.2), k)
        if i == 0:
            d.label(X(50), Z(80.4), ("collier B", "tie B"), "start", 13, True, to=[(X(xs) + 13, Z(69.6))])
            d.label(X(5), Z(80.4), ("ruban jaune : platine", "yellow tape: saddle"), "start", 13, to=[(X(xs) - 4, Z(68.7))])
            d.label(X(12.4), Z(51.4), [("ruban blanc :", "white tape:"), ("bride", "flange")], "start", 13, to=[(X(xs) - 3, Z(62.2))])
            d.label(X(-14.8), Z(54), [("poulie", "DEC"), ("DEC", "pulley")], "start", 13, col=P_PUL[1])
        else:
            d.label(X(9.8), Z(41.6), ("tube AD", "RA tube"), "start", 13)
            d.label(X(-14.8), Z(65.6), ("tube DEC", "DEC tube"), "start", 13)
            d.label(X(59.2), Z(45), [("plaque", "bottom"), ("inférieure", "plate")], "end", 13)
            d.label(X(26), Z(80.4), ("berceau et écran", "cradle and guard"), "start", 13, col=P_CR[1])
        for j, xx in SLOT.items():
            d.label(X(xx + dx), Z(73.6), str(j), "middle", 13, True)
        d.para(x0, y0 + 44 * k + 18, (("Le berceau s'appuie sur les deux cales : son trait « 10 mm » est au ras de la plaque latérale. Amenez doucement chaque ruban à la fente 3, puis serrez.",
                                       "The cradle rests on the two spacers: its \"10 mm\" line is flush with the lateral plate. Bring each tape gently to slot 3, then tighten."),
                                      ("Plus petite distance aux poulies et aux courroies : %s mm, sur toute la course des deux axes (calculé)." % GAP["pulley"],
                                       "Smallest distance to the pulleys and belts: %s mm, over the full travel of both axes (calculated)." % GAP["pulley"]))[i], 432, 13)
    y = 384
    for t in (bench("**Fils de la bride (5 et 6) :** ruban blanc à %(flange.mark)s mm du bout du tube AD, accepté de %(flange.mark_ok)s. **Fils de la platine (13 et 14) :** ruban jaune à %(saddle.mark)s mm du bout du tube DEC, accepté de %(saddle.mark_ok)s. C'est le milieu du ruban qui compte, sur les fils bien droits.",
                    "**Flange wires (5 and 6):** white tape %(flange.mark)s mm from the end of the RA tube, accepted from %(flange.mark_ok)s. **Saddle wires (13 and 14):** yellow tape %(saddle.mark)s mm from the end of the DEC tube, accepted from %(saddle.mark_ok)s. The middle of the tape counts, with the wires straight."),
              ("**Deux repères, pas un :** à 42 mm, le fil de la bride passerait à 2.0 mm du disque DEC du kit Home. À 41 mm, la paire de la platine n'atteint pas la fente 3. Sans le kit Home, les mêmes longueurs conviennent.",
               "**Two marks, not one:** at 42 mm, the flange wire would pass 2.0 mm from the DEC disc of the Homing kit. At 41 mm, the saddle pair does not reach slot 3. Without the Homing kit, the same lengths are good."),
              ("**Comptez les fentes à partir des arbres :** la fente 1 est la plus proche des arbres et reste vide. Les numéros sont gravés sur l'écran.",
               "**Count the slots from the shafts:** slot 1 is the nearest to the shafts and stays empty. The numbers are engraved on the guard."),
              ("**Un ruban n'arrive pas à la fente ?** Ne tirez pas dessus : contrôlez les 10 mm du berceau et la place du ruban.",
               "**A tape does not reach the slot?** Do not pull on it: check the 10 mm of the cradle and the place of the tape.")):
        d.circle(14, y - 5, 3, "#c26a00", "#c26a00")
        y = d.para(26, y, tuple(plain(v)[0] for v in t), 860, 14) + 7


def ln_final(d):
    """The eight wires in place, three views. 900 x 830."""
    k = 6.7
    # from lateral plate A
    lim, x0, y0 = (-16, 54, 40, 95), 8, 26
    d.text(x0, 14, ("Vu de la plaque latérale A (moteur AD enlevé du dessin)", "Seen from lateral plate A (RA motor left out)"), 14, bold=True)
    X, Z = d.window(x0, y0, lim, k)
    d.shape(rings("side", "cr"), X, Z, *P_CR)
    d.shape(rings("side", "pul"), X, Z, *P_PUL)
    block3(d, X, Z, 50, 52, 38, 97, P_FIX[0], P_FIX[1], 1.2, 0)
    tubes_xz(d, X, Z)
    conn_xz(d, X, Z)
    tie = lambda n, z0, z1: d.rect(X(SLOT[n]) - 8.4, Z(z1), 16.8, (z1 - z0) * k, "none", "#111", 3, 3)
    ropes(d, X, Z, k, "home", (0, 2), ("10", "9", "8", "7"))
    tie(2, 60.4, 71)          # behind the four other wires
    ropes(d, X, Z, k, "home", (0, 2), ("14", "13", "6", "5"))
    tie(3, 60.2, 71)
    tie(4, 44, 56.3)
    d.close()
    d.bar(X(-8), Z(91), k)
    for t, x, z in (("A", SLOT[2] - 0.2, 72.9), ("B", SLOT[3] + 0.2, 72.9), ("C", SLOT[4], 58)):
        d.tag(X(x), Z(z), t, C_COL)
    d.text(X(SLOT[2]), Z(75.8), ("derrière", "behind"), 13, "middle")
    d.label(X(27.4), Z(49.2) + 5, ("ENTRÉE", "INPUT"), "end", 13, True)
    d.label(X(32.2), Z(49.2) + 5, ("PLATINE", "SADDLE"), "start", 13, True)
    d.pill(X(-7), Z(68), "13 14")
    d.pill(X(-3.6), Z(51.6), "5 6")
    d.pill(X(47), Z(74.6), "7 8")
    d.pill(X(41.6), Z(83.4), "9 10")
    d.label(X(-15), Z(55.6), ("poulie DEC", "DEC pulley"), "start", 13, col=P_PUL[1])
    d.label(X(9.8), Z(41), ("poulie AD", "RA pulley"), "start", 13, col=P_PUL[1])
    d.label(X(53.2), Z(48), [("plaque", "bottom"), ("inférieure", "plate")], "end", 13)
    # from the bottom plate
    lim, x0 = (-26, 30, 40, 95), 8 + 70 * k + 14
    d.text(x0, 14, ("Vu de la plaque inférieure", "Seen from the bottom plate"), 14, bold=True)
    Y, Z = d.window(x0, y0, lim, 0.99 * k)
    q = 0.99 * k
    d.shape(rings("plate", "fix"), Y, Z, *P_FIX)
    d.shape(rings("plate", "cr"), Y, Z, *P_CR)
    block3(d, Y, Z, -14.1, -8.4, 41.5, 52.8, "#d9b45a", "#7a5a10")
    for n in ("10", "9", "8", "7", "14", "13", "6", "5"):
        d.rope([(Y(p[1]), Z(p[2])) for p in pts(CURVES["home"][n])], PAIR_COL[n], 3 * q, tag="wire " + n)
    for n in ("ENTRÉE", "PLATINE"):
        (_, y, z), (_, b, c) = CON_BOX[n]
        block3(d, Y, Z, y - b, y + b, z - c, z + c, "#ffe9a8" if n == "ENTRÉE" else "#fff7d6", "#a07800", 1.6, 3)
    d.close()
    d.bar(Y(17), Z(90.8), q)
    d.text(Y(-24.6), Z(86), ("moteur AD", "RA motor"), 13)
    d.label(Y(29), Z(80), ("berceau", "cradle"), "end", 13, col=P_CR[1])
    d.label(Y(-24.8), Z(58), [("D : entretoise", "D: spacer of"), ("du moteur AD", "the RA motor")], "start", 13, to=[(Y(-11.4), Z(50))])
    d.label(Y(-23), Z(43), ("ENTRÉE, à plat", "INPUT, flat"), "start", 13, True, to=[(Y(-4.6), Z(47.6))])
    d.label(Y(29.4), Z(56), [("PLATINE,", "SADDLE,"), ("sur chant", "on its edge")], "end", 13, True, to=[(Y(10.4), Z(52))])
    # from above
    lim, x0, y0 = (-16, 54, -17, 18.5), 8, 26 + 55 * k + 40
    d.text(x0, y0 - 12, ("Vu de dessus, à la hauteur des fentes", "Seen from above, at the height of the slots"), 14, bold=True)
    X, Y = d.window(x0, y0, lim, k)
    d.shape(rings("top", "fix"), X, Y, *P_FIX)
    d.shape(rings("top", "pul"), X, Y, *P_PUL)
    d.shape(rings("top", "cr"), X, Y, *P_CR)
    for a, b in ((-8.2, -7), (7, 8.2)):
        block3(d, X, Y, -20, -7.5, a, b, "#fff", "#1f5fd0", 1.6)
    block3(d, X, Y, 50, 52, -20, 20, P_FIX[0], P_FIX[1], 1.2, 0)
    tie = lambda n, a, b: d.rect(X(SLOT[n]) - 8.4, Y(b), 16.8, (b - a) * k, "none", "#111", 3, 3)
    ropes(d, X, Y, k, "home", (0, 1), ("5", "6", "7", "9", "8", "10"))
    tie(2, 5, 14.6)
    ropes(d, X, Y, k, "home", (0, 1), ("13", "14"))
    tie(3, 1.6, 14.6)
    d.close()
    d.bar(X(38.5), Y(-15.4), k)
    d.tag(X(SLOT[2]), Y(16.4), "A", C_COL)
    d.tag(X(SLOT[3]), Y(16.4), "B", C_COL)
    d.label(X(14), Y(-13), ("moteur AD", "RA motor"), "start", 13)
    d.label(X(9), Y(15.6), ("écran", "guard"), "end", 13, col=P_CR[1], to=[(X(10.4), Y(12.4))])
    d.label(X(-15), Y(15.4), ("poulie DEC", "DEC pulley"), "start", 13, col=P_PUL[1])
    # names of the wires, distances
    x, y = 8 + 70 * k + 14, y0 + 2
    d.text(x, y, ("Les quatre paires", "The four pairs"), 14, bold=True)
    for a, b, t in (("5", "5 6", ("bride, du tube AD à ENTRÉE", "flange, from the RA tube to INPUT")), ("13", "13 14", ("platine, du tube DEC à PLATINE", "saddle, from the DEC tube to SADDLE")),
                    ("7", "7 8", ("carte à fusibles, à ENTRÉE", "fuse board, to INPUT")), ("9", "9 10", ("carte à fusibles, à PLATINE", "fuse board, to SADDLE"))):
        y += 26
        d.rope([(x + 2, y - 5), (x + 56, y - 5)], PAIR_COL[a], 15)
        d.pill(x + 29, y - 5, b)
        d.text(x + 68, y, t, 13)
    y += 34
    d.text(x, y, ("Plus petites distances calculées", "Smallest calculated distances"), 14, bold=True)
    rows = [("%s mm" % GAP["pulley"], ("aux poulies et aux courroies, axes à toutes leurs positions", "to the pulleys and belts, over the full travel of both axes")),
            ("%s mm" % GAP["plate"], ("à la plaque inférieure. Glissez une bande de papier avant de la fermer", "to the bottom plate. Slide a strip of paper before you close it"))]
    if KIT_HOMING:
        rows.insert(1, ("%s mm" % GAP["disc"], ("au disque DEC du kit Home (2.5 mm si l'on pousse le fil)", "to the DEC disc of the Homing kit (2.5 mm if the wire is pushed)")))
    for a, t in rows:
        y += 22
        d.text(x, y, a, 14, bold=True)
        y = d.para(x + 60, y, t, 900 - x - 72, 13) - 17
    y += 28
    d.para(x, y, ("Un calcul parmi d'autres : vos fils prendront une forme un peu différente. Gaines tressées non dessinées." + (" En noir : les disques du kit Home." if KIT_HOMING else ""),
                 "One calculation among others: your wires will take a slightly different shape. Braided sleeves not drawn." + (" In black: the discs of the Homing kit." if KIT_HOMING else "")), 900 - x - 8, 13, col=GREY)


def ln_cut(d):
    """Marks and cuts at true size. 900 x 640."""
    k, x0, tl = PX_MM, 284, 24
    X = lambda v: x0 + v * k
    red, blk, mid = COLOURS["red"][1], "#222", "#4d545b"

    def dim(a, b, y, t):
        d.line([(X(a), y), (X(b), y)], INK, 1.1)
        for v, e in ((a, 1), (b, -1)):
            d.line([(X(v), y - 5), (X(v), y + 5)], INK, 1.1)
            d.poly([(X(v), y), (X(v) + 6 * e, y - 2.6), (X(v) + 6 * e, y + 2.6)], INK, INK, 0.5)
        d.label((X(a) + X(b)) / 2, y + 4.6, t, "middle", 13, True)

    def tape(v, y, col):
        d.rect(X(v - 1.5), y - 16, 3 * k, 32, col, "#111", 1.4, 0)

    def tube_(y, fill="#e6f0fb"):
        d.rect(X(-tl), y - 8.1 * k, tl * k, 16.2 * k, fill, "#1f5fd0", 1.6, 0)
        d.rect(X(-tl), y - 6.8 * k, tl * k, 13.6 * k, "#fff", None, 0, 0)

    def two(a, b, y, w=3.0):
        for q, c in ((-1.6, red), (1.6, blk)):
            d.rect(X(a), y + (q - w / 2) * k, (b - a) * k, w * k, c, "#111", 0.8, 0)

    def names(y, a, b):
        d.text(X(-tl) - 10, y - 5, a, 13, "end", True)
        d.text(X(-tl) - 10, y + 12, b, 13, "end")

    def sleeve(y, a, b):
        d.rect(X(a), y - 3.7 * k, (b - a) * k, 7.4 * k, "none", mid, 1.8, 3, "3 2")
    dim(0, 100, 14, ("trait de contrôle : 100 mm sur le papier", "check line: 100 mm on paper"))
    y = 74
    sep = lambda yy: d.line([(8, yy), (892, yy)], "#c9ced3", 1)
    for key, a, b, end, tp in (("flange", ("Tube AD", "RA tube"), ("fils 5 et 6 de la bride", "wires 5 and 6, flange"), ("ENTRÉE (MR30)", "INPUT (MR30)"), ("ruban blanc", "white tape")),
                               ("saddle", ("Tube DEC, avec kit Alim.", "DEC tube, Power kit"), ("fils 13 et 14, platine", "wires 13 and 14, saddle"), ("PLATINE (XT30)", "SADDLE (XT30)"), ("ruban jaune", "yellow tape")),
                               ("alone", ("Tube DEC, sans kit Alim.", "DEC tube, no Power kit"), ("fils 13 et 14, platine", "wires 13 and 14, saddle"), ("PLATINE (XT30)", "SADDLE (XT30)"), ("ruban jaune", "yellow tape")),
                               ("old", ("Platine v2.0, kit Alim.", "v2.0 saddle, Power kit"), ("fils 35 et 36, sans tube", "wires 35 and 36, no tube"), ("PLATINE (XT30)", "SADDLE (XT30)"), ("ruban jaune", "yellow tape"))):
        q = BENCH[key]
        names(y, a, b)
        if key == "old":
            d.rect(X(-tl), y - 8.1 * k, tl * k, 16.2 * k, P_PUL[0], P_PUL[1], 1.4, 0)
        else:
            tube_(y)
        two(-tl, q["cut"], y)
        if key == "old":
            sleeve(y, -tl, SLEEVE)
            d.label(X(-tl / 2), y - 20, ("poulie DEC", "DEC pulley"), "middle", 13, col=P_PUL[1])
        else:
            sleeve(y, -SLEEVE, SLEEVE)
        tape(q["mark"], y, "#fff" if q["tape"] == "white" else "#ffd400")
        dim(0, q["mark"], y + 27, "%d mm" % q["mark"])
        dim(0, q["cut"], y - 25, "%d mm" % q["cut"])
        d.text(X(q["cut"]) + 10, y - (16 if key == "alone" else 3), end, 13, bold=True)
        if key == "old":
            d.lines(X(q["cut"]) + 10, y + 14, [("les fils frottent sur la poulie,", "the wires rub on the pulley,"), ("à toutes les longueurs", "at every length")], 13, bold=True, col=RED)
        elif key == "alone":
            d.lines(X(q["cut"]) + 10, y + 1, [("collier à l'entretoise avant", "tie at the front spacer of"), ("du frein, la plus proche", "the brake, the one nearest"), ("du moteur AD", "to the RA motor")], 13, 16)
        else:
            d.text(X(q["cut"]) + 10, y + 14, ("repère %d à %d, coupe %d à %d mm" % (*q["mark_ok"], *q["cut_ok"]), "mark %d to %d, cut %d to %d mm" % (*q["mark_ok"], *q["cut_ok"])), 13)
        d.label(X(q["mark"]) + 14, y + 32, tp, "start", 13)
        y += 80
        sep(y - 40)
    q = BENCH["usb"]
    names(y, ("Tube DEC", "DEC tube"), ("câble USB, 15 à 19", "USB cable, 15 to 19"))
    tube_(y)
    end = q["cut"] - q["bare"]
    d.rect(X(-tl), y - 2.35 * k, (tl + end) * k, 4.7 * k, "#6b727a", "#111", 0.8, 0)
    d.rect(X(end), y - 0.8 * k, q["bare"] * k, 1.6 * k, GOLD, "#111", 0.8, 0)
    tape(end - q["up"], y, "#fff")
    d.tag(X(end - q["up"]) + 30, y, "USB", C_COL)
    dim(0, q["cut"], y - 25, "%d mm" % q["cut"])
    dim(0, end - q["up"], y + 27, "%d mm" % (end - q["up"]))
    dim(end - q["up"], end, y + 27, "%d mm" % q["up"])
    d.lines(X(q["cut"]) + 10, y - 8, [("adaptateur", "PCB09"), "PCB09"] if d.lang == 0 else [("", "PCB09"), ("", "adapter")], 13, bold=True)
    d.lines(X(q["cut"]) + 10, y + 26, [("%d mm nus" % q["bare"], "%d mm bare" % q["bare"])], 13)
    y += 74
    sep(y - 32)
    for key, a, b, end, w in (("in", ("Carte à fusibles, IN", "Fuse board, IN"), ("fils 7 et 8", "wires 7 and 8"), ("ENTRÉE (MR30)", "INPUT (MR30)"), 3.0),
                              ("sad", ("Carte à fusibles, SADDLE", "Fuse board, SADDLE"), ("fils 9 et 10", "wires 9 and 10"), ("PLATINE (XT30)", "SADDLE (XT30)"), 3.0),
                              ("in1", ("Carte à fusibles, IN1", "Fuse board, IN1"), ("fils 11 et 12, 18 AWG", "wires 11 and 12, 18 AWG"), ("fiche de IN1", "IN1 plug"), 2.3)):
        q = BENCH[key]
        d.text(X(-6) - 10, y - 3, a, 13, "end", True)
        d.text(X(-6) - 10, y + 14, b, 13, "end")
        d.rect(X(-6), y - 5 * k, 6 * k, 10 * k, "#2e7d32", "#14532d", 1.2, 0)
        two(0, q["cut"], y, w)
        dim(0, q["cut"], y - 23, "%d mm" % q["cut"])
        d.text(X(q["cut"]) + 10, y - 3, end, 13, bold=True)
        if "tie" in q:
            d.rect(X(q["tie"] - 1.25), y - 15, 2.5 * k, 30, "#111", "#111", 1, 1)
            d.tag(X(q["tie"]) - 22, y + 24, "A", C_COL)
            dim(q["tie"], q["cut"], y + 24, "%d mm" % (q["cut"] - q["tie"]))
            d.text(X(q["cut"]) + 10, y + 14, ("accepté : %d à %d mm" % q["cut_ok"], "accepted: %d to %d mm" % q["cut_ok"]), 13)
        y += 66
    y -= 22
    d.rect(14, y - 11, 34, 14, "none", mid, 1.8, 3, "3 2")
    d.text(56, y, ("gaine tressée, de %d mm avant à %d mm après le bout du tube" % (SLEEVE, SLEEVE), "braided sleeve, from %d mm before to %d mm after the end of the tube" % (SLEEVE, SLEEVE)), 13)
    d.text(500, y, ("Bouts à dénuder compris. Fils bien droits.", "Ends to strip included. Wires straight."), 13)


def ln_usb(d):
    """The loop of the USB cable. 900 x 610."""
    q, k = BENCH["usb"], 5.8
    ok, bad = pts(CURVES["usb"]["ok"]), pts(CURVES["usb"]["long"])
    lim, x0, y0 = (-50, 25, 42, 100), 8, 30
    d.text(x0, 16, ("Vu de la plaque inférieure, à travers le moteur AD", "Seen from the bottom plate, through the RA motor"), 14, bold=True)
    Y, Z = d.window(x0, y0, lim, k)
    d.circle(Y(0), Z(70), 22.4 * k, "#f8dede", P_PUL[1], 1.4)
    d.shape(rings("usb", "fix"), Y, Z, "rgba(190,195,200,0.35)", P_FIX[1])
    d.circle(Y(0), Z(70), 8.2 * k, "#fff", "#1f5fd0", 1.8)
    block3(d, Y, Z, -51, -46, 40, 102, P_FIX[0], P_FIX[1])
    d.rope([(Y(p[1]), Z(p[2])) for p in bad if p[0] > -7.5], "#c9ced3", 4.7 * k * 0.55, "8 5", "usb long")
    d.rope([(Y(p[1]), Z(p[2])) for p in ok if p[0] > -7.5], "#5b636b", 4.7 * k, None, "usb")
    for z in (72.8, 72.8 - q["below"]):          # the two long ties, 3.6 mm wide
        d.rect(Y(-45), Z(z), 44 * k, 3.6 * k, "#111", "#fff", 1.2, 2)
    d.close()
    d.bar(Y(12), Z(44), k)
    d.tag(Y(-24.5), Z(71 - q["below"] / 2), "USB", C_COL)
    d.label(Y(-43), Z(97), [("du collier du haut à la fin", "from the upper tie to the end"), bench("de la gaine : %(usb.up)s mm", "of the jacket: %(usb.up)s mm")], "start", 13, True, to=[(Y(-28), Z(78))])
    d.label(Y(-43), Z(45.6), bench("boucle : environ %(usb.loop)s mm", "loop: about %(usb.loop)s mm"), "start", 13, True, to=[(Y(-33), Z(53.6))])
    d.label(Y(1.6), Z(58.6), [("du tube au collier", "from the tube to"), bench("du haut : %(usb.tie)s mm", "the upper tie: %(usb.tie)s mm")], "start", 13, True, to=[(Y(-9), Z(74.6))])
    d.label(Y(1.6), Z(87.6), ("poulie DEC, derrière", "DEC pulley, behind"), "start", 13, col=P_PUL[1])
    d.label(Y(0.4), Z(97.4), ("adaptateur sur U13", "adapter on U13"), "start", 13, to=[(Y(-6.8), Z(95.4))])
    d.label(Y(-41), Z(88), ("moteur AD", "RA motor"), "start", 13)
    # from above
    lim, x0 = (-16, 24.5, -50, 25), 8 + 75 * k + 16
    k2 = 58 * k / 75
    d.text(x0, 16, ("Vu de dessus", "Seen from above"), 14, bold=True)
    X, Y = d.window(x0, y0, lim, k2)
    d.shape(rings("usbtop", "pul"), X, Y, *P_PUL)
    d.shape(rings("usbtop", "fix"), X, Y, *P_FIX)
    for a, b in ((-8.2, -7), (7, 8.2)):
        block3(d, X, Y, -20, -7.5, a, b, "#fff", "#1f5fd0", 1.6)
    d.rope([(X(p[0]), Y(p[1])) for p in bad], "#c9ced3", 4.7 * k2 * 0.55, "8 5", "usb long")
    d.rope([(X(p[0]), Y(p[1])) for p in ok], "#5b636b", 4.7 * k2, None, "usb")
    d.close()
    d.bar(X(12), Y(18), k2)
    d.label(X(9), Y(-24), ("moteur AD", "RA motor"), "start", 13)
    d.label(X(-15.4), Y(-28), [("poulie", "DEC"), ("DEC", "pulley")], "start", 13, col=P_PUL[1], to=[(X(-13.6), Y(-20))])
    d.label(X(-15.2), Y(-41), ("plaque latérale A", "lateral plate A"), "start", 13, to=[(X(-6), Y(-46.4))])
    x, w = x0 + 40.5 * k2 + 16, 900 - (x0 + 40.5 * k2 + 16) - 6
    y = d.para(x, 42, ("Sur l'établi", "On the bench"), w, 14, bold=True)
    y = d.para(x, y, bench("Coupez à %(usb.cut)s mm du bout du tube DEC et dénudez %(usb.bare)s mm. Soudez l'adaptateur.", "Cut %(usb.cut)s mm from the end of the DEC tube and strip %(usb.bare)s mm. Solder the adapter."), w, 13) + 10
    y = d.para(x, y, ("Dans la monture", "In the mount"), w, 14, bold=True)
    y = d.para(x, y, ("Posez les deux colliers longs avant le berceau. Tout le mou va dans la boucle, sous le collier du haut.", "Fit the two long ties before the cradle. All the slack goes into the loop, below the upper tie."), w, 13) + 10
    y = d.para(x, y, ("Pour retirer le tube DEC", "To take the DEC tube off"), w, 14, bold=True)
    d.para(x, y, ("Passez-le d'abord par-dessus la XT30, puis par-dessus l'adaptateur. À côté des fils 12 V, l'adaptateur ne passe que s'il a 8.2 mm de haut au plus.",
                  "Slide it past the XT30 first, then past the adapter. Beside the 12 V wires, the adapter passes only if it is 8.2 mm high at most."), w, 13)
    y0 = 30 + 58 * k + 26
    y = y0
    for t in (bench("**Du collier du haut à la fin de la gaine : %(usb.up_ok)s,** sans mou. Moins de %(usb.up)s mm : le câble tire sur l'adaptateur. À 46 mm, il ne reste parfois que 1.2 mm jusqu'à la poulie DEC. À 54 mm (en tireté clair), le câble la touche (calculé).",
                    "**From the upper tie to the end of the jacket: %(usb.up_ok)s,** with no slack. Less than %(usb.up)s mm: the cable pulls on the adapter. At 46 mm, sometimes only 1.2 mm is left to the DEC pulley. At 54 mm (light dashes), the cable touches it (calculated)."),
              bench("**Deux colliers longs (USB),** 3.6 × 300 mm, autour du corps du moteur AD : le premier à mi-hauteur, le second %(usb.below_ok)s plus bas, têtes dans le coin entre la plaque inférieure et la plaque latérale A. Réglez et serrez celui du haut. Fermez ensuite celui du bas sur le câble là où il passe, sans le redresser ni écraser la gaine.",
                    "**Two long ties (USB),** 3.6 × 300 mm, round the body of the RA motor: the first at mid height, the second %(usb.below_ok)s lower, heads in the corner between the bottom plate and lateral plate A. Set and tighten the upper one. Then close the lower one on the cable where it lies, without straightening it or crushing the jacket."),
              ("**Pas de gaine tressée** sur ce câble. Rayon le plus serré : 6 à 8 mm (calculé). Sa durée de vie en torsion n'est pas connue.", "**No braided sleeve** on this cable. Tightest bend: 6 to 8 mm radius (calculated). How long it lasts when twisted is not known."),
              ("**Contrôle, alimentation débranchée :** tournez DEC de −180° à +180° à la main, 20 fois. Le câble ne doit jamais passer à moins de 2 mm de la poulie.", "**Check, supply unplugged:** turn DEC from −180° to +180° by hand, 20 times. The cable must never come closer than 2 mm to the pulley.")):
        d.circle(14, y - 5, 3, "#c26a00", "#c26a00")
        y = d.para(26, y, tuple(plain(v)[0] for v in t), 860, 14) + 7


# ---------------------------------------------------------------- sensor cables of the Homing kit (KIT_HOMING)
def hm_pads(d):
    """H1 and the two cables. 900 x 330."""
    d.text(14, 18, ("Pastilles H1 de la carte principale, vues comme sur le plan de la carte", "Pads H1 of the main board, seen as on the map of the board"), 17, bold=True)
    d.rect(330, 36, 240, 262, "#eef3ec", "#2e7d32", 2)
    d.rect(352, 44, 196, 28, "#3fa66a", "#444", 1.2, 2)
    d.text(450, 63, ("MOT1 : moteur AD", "MOT1: RA motor"), 13, "middle", True, "#fff")
    d.rect(352, 262, 196, 28, "#222", "#444", 1.2, 2)
    d.text(450, 281, ("U13 (USB) : pas ici", "U13 (USB): not here"), 13, "middle", True, "#fff")
    for r, (a, b) in enumerate((("8", "7"), ("6", "5"), ("4", "3"), ("2", "1"))):
        y = 100 + 44 * r
        for p, x, side in ((a, 420, -1), (b, 480, 1)):
            w = next((w for w in W.values() if w["b"] == ("h1", p)), None)
            sig = C["h1"]["pins"][p][1]
            if w:
                d.wire([(x, y), (x + side * 190, y)], w["col"], "net %d" % w["n"])
                d.num(x + side * 130, y, w["n"])
                d.text(x + side * 200, y - 2, COLOURS[w["col"]][0], 14, "start" if side > 0 else "end", True)
                d.text(x + side * 200, y + 15, sig, 13, "start" if side > 0 else "end")
            else:
                d.text(x + side * 18, y + 5, ("vide", "empty"), 13, "start" if side > 0 else "end", col=GREY)
            d.pad(x, y, p == "1", 9)
            d.text(x - side * 17, y + 5, p, 14, "middle", True)
    d.text(290, 60, ("Câble DEC, 200 mm", "DEC cable, 200 mm"), 15, "end", True)
    d.text(610, 60, ("Câble AD, 250 mm", "RA cable, 250 mm"), 15, bold=True)
    d.text(450, 318, ("La pastille 1 est la seule carrée, en bas à droite. 1 et 2 sont reliées, 7 et 8 aussi.", "Pad 1 is the only square one, at the bottom right. 1 and 2 are joined, and so are 7 and 8."), 13, "middle", maxw=860)


def hm_board(d):
    """The sensor board, with J1. 900 x 290."""
    d.text(14, 18, ("Carte capteur, côté des composants : la même pour AD et DEC", "Sensor board, parts side: the same for RA and DEC"), 17, bold=True)
    d.rect(40, 66, 520, 186, "#e3f3e6", "#2e7d32", 2, 3)
    for x in (75, 350):
        d.circle(x, 130, 24, "#fff", "#444")
        d.text(x, 135, "M2", 13, "middle")
    d.rect(200, 118, 104, 122, "#333", "#111", 1.4, 3)
    d.lines(252, 174, [("capteur :", "sensor:"), ("fente vers", "slot to"), ("l'axe", "the axis")], 13, anchor="middle", col="#fff", bold=True)
    d.rect(52, 214, 88, 26, "#b3151b", "#111", 1.2, 3)
    d.text(96, 232, ("LED rouge", "red LED"), 13, "middle", True, "#fff")
    d.rect(408, 128, 136, 86, "#f4f4f4", "#444", 1.6, 3)
    d.text(476, 160, "J1", 15, "middle", True)
    y = 100
    for p in "1234":
        x = 539 - 27 * int(p)
        w = next((w for w in W.values() if w["a"] == ("sra", p)), None)
        col = w["col"] if w else "blue"
        d.wire([(x, 128), (x, 40 if w else 92)], col, "net j%s" % p)
        d.rect(x - 6, 214, 12, 26, GOLD, DARK, 1.2, 1)
        d.text(x, 206, p, 14, "middle", True)
        d.wire([(590, y - 5), (640, y - 5)], col, "legend")
        t = [COLOURS[col][0], C["sra"]["pins"][p][1] if w else ("ne sert pas", "not used")]
        d.text(654, y, tuple("%s : %s, %s" % (p, *(v if isinstance(v, str) else v[k] for v in t)) if k == 0 else "%s: %s, %s" % (p, *(v if isinstance(v, str) else v[k] for v in t)) for k in (0, 1)), 14, bold=bool(w))
        y += 28
    d.text(590, 52, ("le câble sort de ce côté", "the cable leaves this way"), 13)
    d.text(590, 236, ("pattes de J1 : à toucher au multimètre", "tails of J1: touch them with the multimeter"), 13)
    d.line([(524, 246), (524, 262), (584, 262), (584, 232)], "#555", 1.2)
    d.text(300, 276, ("bord du côté de la poulie", "edge on the side of the pulley"), 13, "middle", True)


def hm_rules(d):
    """900 x 330."""
    d.text(14, 18, ("Passer les deux câbles", "Where both cables go"), 17, bold=True)
    y = 46
    for t in (("Câble AD : à poser avant de remettre le berceau. Il monte le long du bout intérieur de l'écran des fils, à plat sous le moteur DEC, tenu par du ruban polyimide, puis entre les deux moteurs. Les fils de PLATINE passent dessous.",
               "RA cable: lay it before the cradle goes back. It goes up along the inner end of the wire guard, flat under the DEC motor, held by polyimide tape, then between the two motors. The SADDLE wires pass below it."),
              ("Entre les deux moteurs, il n'y a que 2 mm : posez les fils côte à côte. Jamais entre le moteur DEC et la plaque latérale B.", "Between the two motors there are only 2 mm: lay the wires side by side. Never between the DEC motor and lateral plate B."),
              ("Câble DEC : un tour de ruban polyimide le tient sur le bras de son support. De la fiche au ruban : 25 à 30 mm. Il va ensuite vers le haut, loin des courroies et des poulies.",
               "DEC cable: a turn of polyimide tape holds it on the arm of its bracket. From the plug to the tape: 25 to 30 mm. Then it goes up, away from the belts and the pulleys."),
              ("Attachez les deux câbles avec ceux des moteurs, à l'entretoise de l'adaptateur USB, la plaque supérieure ouverte de %d mm comme une porte. Pas au câble USB. Du ruban au collier : 65 à 70 mm pour AD, 40 à 45 mm pour DEC. À 75 mm, le câble AD peut toucher la poulie DEC (calculé)." % LIFT, "Tie both cables together with the motor cables, to the spacer of the USB adapter, with the top plate open by %d mm like a door. Not to the USB cable. From the tape to the tie: 65 to 70 mm for RA, 40 to 45 mm for DEC. At 75 mm, the RA cable can touch the DEC pulley (calculated)." % LIFT),
              bench("Les disques du kit tournent près des fils. Il reste %s mm entre le disque DEC et le fil de la bride (calculé), avec le ruban blanc à %%(flange.mark)s mm. La gaine tressée est obligatoire aux bouts des deux tubes." % GAP["disc"],
                    "The discs of the kit turn close to the wires. %s mm are left between the DEC disc and the flange wire (calculated), with the white tape at %%(flange.mark)s mm. The braided sleeve is compulsory at the ends of both tubes." % GAP["disc"]),
              ("Ces câbles portent du 5 V. N'y branchez jamais un module « Qwiic » de 3.3 V.", "These cables carry 5 V. Never plug a 3.3 V \"Qwiic\" module into them.")):
        d.circle(20, y - 5, 3, "#c26a00", "#c26a00")
        y = d.para(32, y, t, 850, 14) + 8


def homing_text(lang):
    """Text of the section, under its drawing."""
    t = lambda fr, en: tr((fr, en), lang)
    return [t("Ces deux câbles ne servent qu'avec le [kit Home](../homing/README.fr.md). Sans lui, laissez H1 vide : rien d'autre ne change sur cette page.", "These two cables are only for the [Homing kit](../homing/README.md). Without it, leave H1 empty: nothing else changes on this page."), "",
            "> [!CAUTION]",
            t("> **Ces câbles portent du 5 V.** N'y branchez jamais un module « Qwiic » de 3.3 V. Fiez-vous aux contacts, pas aux couleurs : certains câbles en ont d'autres.", "> **These cables carry 5 V.** Never plug a 3.3 V \"Qwiic\" module into them. Trust the contacts, not the colours: some cables use other colours."), ""]


FINAL_H = 752 if KIT_HOMING else 704        # one more distance to give with the Homing kit
SHEETS = {
    "wiring-overview": dict(
        title=("Schéma de câblage HEMY v2 avec les kits Alimentation et Platine", "HEMY v2 wiring diagram with the Power and Saddle kits"),
        sub=(NEVER[0] + " Schéma de principe, pas à l'échelle. Les réglages du kit Silence ne changent aucun fil.",
             NEVER[1] + " Principle only, not to scale. The settings of the Quiet kit change no wire."),
        panels=[(905, ov_top), (1050, ov_bottom)], cols=2, flow=ov_join, gap=92, top=74, foot=80),
    "wiring-main-board": dict(
        title=("Carte principale et adaptateur USB", "Main board and USB adapter"),
        sub=(NEVER[0] + " Places lues dans les fichiers de fabrication des cartes. Couleurs des kits Alimentation et Platine.", NEVER[1] + " Places read in the production files of the boards. Colours of the Power and Saddle kits."),
        panels=[(470, mb_map), (362, mb_adapter)] + [card_row(r) for r in CARDS_MAIN], cols=2, place=[0, 0, 1, 1]),
    "wiring-connectors": dict(
        title=("Connecteurs des kits et des platines : broches, signaux et couleurs", "Connectors of the kits and of the saddles: pins, signals and colours"),
        sub=(NEVER[0] + " Les dessins ne sont pas à l'échelle. Couleurs des kits Alimentation et Platine.", NEVER[1] + " The drawings are not to scale. Colours of the Power and Saddle kits."),
        panels=[card_row(CARDS[0]), card_row(CARDS[1], 372), card_row(CARDS[2]), card_row(CARDS[3], 330)], cols=2),
    "wiring-power-variants": dict(
        title=("Alimentation : les quatre montages possibles", "Power: the four possible arrangements"),
        sub=(NEVER[0][:-1] + " (sauf la monture v2.0 seule). Un trait représente les deux fils, + et −.", NEVER[1][:-1] + " (except the v2.0 mount alone). One line stands for both wires, + and −."),
        panels=[(256, var(c)) for c in "ABCD"], cols=2),
    "wiring-paths": dict(
        title=("Passage des câbles dans la monture", "Where the cables go in the mount"),
        sub=(NEVER[0] + " Coupe simplifiée du modèle 3D, position home, kits Alimentation et Platine.", NEVER[1] + " Simplified section of the 3D model, home position, the Power and Saddle kits."),
        panels=[(756, pt_section), (474, pt_detail), (440, pt_front), (300, pt_tables), (640, pt_strips)], cols=2, place=[0, 1, 1, 1, 0]),
    "wiring-lengths-1": dict(
        title=("Longueurs 1 : le mou des fils et le collier B", "Lengths 1: the slack of the wires and tie B"),
        sub=(NEVER[0] + " Vu de la plaque latérale A, à l'échelle. Formes calculées pour des fils de 3 mm, kits Alimentation et Platine.", NEVER[1] + " Seen from lateral plate A, to scale. Shapes calculated for 3 mm wires, the Power and Saddle kits."),
        panels=[(504, ln_slack)], cols=1, pdf=False),
    "wiring-lengths-2": dict(
        title=("Longueurs 2 : les huit fils en place", "Lengths 2: the eight wires in place"),
        sub=(NEVER[0] + " Berceau à fond, axes en position home. À l'échelle, formes calculées, kits Alimentation et Platine.", NEVER[1] + " Cradle fully in, axes in the home position. To scale, calculated shapes, the Power and Saddle kits."),
        panels=[(FINAL_H, ln_final)], cols=1, pdf=False),
    "wiring-lengths-3": dict(
        title=("Longueurs 3 : repères et coupes, à la taille réelle", "Lengths 3: marks and cuts, at true size"),
        sub=(NEVER[0] + " Imprimez à 100 %, sans ajuster à la page. Mesurez à partir du bout du tube.", NEVER[1] + " Print at 100 %, do not fit to the page. Measure from the end of the tube."),
        panels=[(640, ln_cut)], cols=1, exact=True),
    "wiring-lengths-4": dict(
        title=("Longueurs 4 : la boucle du câble USB", "Lengths 4: the loop of the USB cable"),
        sub=(NEVER[0] + " À l'échelle, forme calculée pour un câble de 4.7 mm.", NEVER[1] + " To scale, shape calculated for a cable of 4.7 mm."),
        panels=[(530, ln_usb)], cols=1, pdf=False),
    "wiring-lengths": dict(
        title=("Longueurs et colliers : le mou, les huit fils en place, la boucle USB", "Lengths and ties: the slack, the eight wires in place, the USB loop"),
        sub=(NEVER[0] + " À l'échelle de la barre de 10 mm. Formes calculées, kits Alimentation et Platine.", NEVER[1] + " To the scale of the 10 mm bar. Calculated shapes, the Power and Saddle kits."),
        panels=[(516, ln_slack), (530, ln_usb), (FINAL_H, ln_final), (552, pt_ties)], cols=2, place=[0, 0, 1, 1], web=False),
}
if KIT_HOMING:
    SHEETS["wiring-homing"] = dict(
        title=("Capteurs du kit Home (facultatif)", "Sensors of the Homing kit (optional)"),
        sub=(NEVER[0] + " Seulement avec le kit Home. Les dessins ne sont pas à l'échelle.", NEVER[1] + " Only with the Homing kit. The drawings are not to scale."),
        panels=[(334, hm_pads), (290, hm_board), (280, hm_rules)], cols=2, place=[0, 0, 1])


# ---------------------------------------------------------------- the two pages
def pin_name(c, p, lang):
    return tr(C[c]["pins"][p][0], lang)


SHORT = {   # shorter names for the tables
    "bat": ("batterie", "battery"), "f0": ("porte-fusible F0", "F0 holder"), "xt60c": ("fiche XT60H-F", "XT60H-F plug"), "xt60i": ("prise XT60E1-M", "XT60E1-M inlet"),
    "f3b": ("carte F3", "F3 board"), "inf": ("ENTRÉE, MR30-FB", "INPUT, MR30-FB"), "inm": ("ENTRÉE, MR30-M", "INPUT, MR30-M"), "fb": ("carte à fusibles", "fuse board"),
    "xtf": ("PLATINE, XT30U-F", "SADDLE, XT30U-F"), "xtm": ("PLATINE, XT30U-M", "SADDLE, XT30U-M"), "plug": ("fiche de IN1", "IN1 plug"), "s12": ("carte 12 V", "12 V board"),
    "usbb": ("carte USB", "USB board"), "adp": ("adaptateur PCB09", "PCB09 adapter"), "m1": ("moteur AD", "RA motor"), "m2": ("moteur DEC", "DEC motor"), "mot1": "MOT1", "mot2": "MOT2",
    "brk": ("frein", "brake"), "p3": "P3", "gps": ("antenne GPS", "GPS antenna"), "jp1": "JP1", "sma": ("prise SMA", "SMA socket"), "wifi": ("module Wi-Fi", "Wi-Fi module"),
    "f1l": ("porte-fusible F1", "F1 holder"), "h1s": ("ancienne platine, H1", "old saddle, H1"), "in1": "IN1", "dc1": "DC1", "o60": ("sortie XT60", "XT60 outlet"), "j3": "jack J3", "j4": "jack J4",
    "h1": ("H1, carte principale", "H1, main board"), "sra": ("capteur AD, J1", "RA sensor, J1"), "sde": ("capteur DEC, J1", "DEC sensor, J1"),
    "adpp": ("adaptateur PCB09, au dos", "PCB09 adapter, back side"), "u13": "U13", "js": ("ancien jack", "old jack"),
}
SIGN = {"+": "+", "-": "−"}


def spot(c, p, lang):
    """Short name of a connector and its pin, for the tables."""
    if c == "metal":
        return tr({"mount": ("métal nu de la monture", "bare metal of the mount"), "flange": ("métal nu de la bride", "bare metal of the flange")}[p], lang)
    if c in ("gps", "jp1", "sma", "wifi"):
        return tr(SHORT[c], lang)
    n = SIGN.get(p) or {"inf": p, "inm": p}.get(c) or pin_name(c, p, lang).split(",")[0]
    if p == "SH":
        return tr(("coque de la prise USB-C de la platine", "shell of the USB-C socket of the saddle"), lang)
    if c in ("fb", "f3b") and p.startswith("F"):
        n = pin_name(c, p, lang).replace(",", tr((", contact de", ","), lang)) + tr(("", " contact"), lang)
        return n
    if c in ("mot1", "mot2", "brk", "p3", "h1s", "plug", "in1", "adpp", "u13", "f0", "f1l", "inf", "inm", "h1", "sra", "sde"):
        n = tr(("contact ", "contact "), lang) + p
    if c == "adp":
        n = "`%s`" % n
    if c == "s12":
        n = p
    if c == "usbb":
        n = "%s `%s`" % (p, n)
    if c == "fb":
        n = "`%s`\u00a0%s" % tuple(n.split())
    if c in ("j3", "j4", "dc1", "js"):
        n = tr({"1": ("centre", "centre"), "2": ("corps", "sleeve")}[p], lang)
    if c in ("m1", "m2"):
        n = tr(C[c]["pins"][p][1], lang)
    return "%s, %s" % (tr(SHORT[c], lang), n)


def table(head, rows):
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(r) + " |" for r in rows] + [""]


def cut_text(w, lang):
    c, n = cut(w), tr(w["cut_note"], lang) if w["cut_note"] else ""
    if c:
        c = "**%s**" % tr(c, lang)
    return " : ".join(x for x in (c, n) if x) if lang == 0 else ": ".join(x for x in (c, n) if x)


def fuse_text(w, lang):
    if w["prot"]:
        return " ".join(w["prot"][:1])
    return tr(w["why"], lang)


def test_tables(lang):
    """The multimeter tables as text, for the page and for the PDF."""
    head = [tr(x, lang) for x in (("Entre", "Between"), ("et", "and"), ("Attendu", "Expected"), ("Remarque", "Remark"))]
    for title, state, rows, foot in results():
        yield (tr(title, lang), tr(state, lang), head,
               [[spot(*a, lang), spot(*b, lang), tr(TBC if r is None else ("**bip**", "**beep**") if r else ("aucun bip", "no beep"), lang), tr(n, lang) if n else ""] for a, b, r, n in rows],
               tr(foot, lang) if foot else None)


CUT_HEAD = (("N°", "No."), ("Fil", "Wire"), ("De", "From"), ("À", "To"), ("Couper à", "Cut to"), ("Gaine thermo", "Heat-shrink"), ("Fusible", "Fuse"))


def group_rows(g, lang):
    rows = []
    for w in W.values():
        if w["group"] != g:
            continue
        ends = []
        for k in ("a", "b"):
            e, c = w["end_" + k], w[k]
            ends.append(spot(*c, lang) + ((" : " if lang == 0 else ": ") + tr(e, lang) if e else ""))
        col = tr(COLOURS[w["col"]][0], lang) if w["col"] != "?" else tr(("couleur à confirmer", "colour to be confirmed"), lang)
        gauge = size(w) if w["awg"] else tr(("taille à confirmer", "size to be confirmed") if w["col"] != "coax" else ("fourni", "supplied"), lang)
        rows.append(["%d" % w["n"], "%s, %s" % (col, tr(gauge, lang)), *ends, cut_text(w, lang), tr(w["shrink"], lang) if w["shrink"] else "–", fuse_text(w, lang)])
    if g == "usb":       # one cable: the length is given once
        for r in rows[1:]:
            r[4] = tr(("même câble", "same cable"), lang)
    if g == "motor":     # the same remark for the four wires of a motor
        for r in rows:
            if int(r[0]) in (21, 22, 23, 24, 25, 26, 27, 29):
                r[4] = tr(("comme le fil 20", "as wire 20") if int(r[0]) < 28 else ("comme le fil 28", "as wire 28"), lang)
    if g == "old":
        for r in rows:
            if int(r[0]) == 35:
                r[6] = tr(("F1, en ligne, à ajouter", "F1, in line, to be added"), lang)
    return rows


def group_table(g, lang):
    return table([tr(x, lang) for x in CUT_HEAD], group_rows(g, lang))


def pin_table(cid, lang):
    rows = []
    for p in C[cid]["pins"]:
        c, q = cid, p         # IN1 and U13 receive a plug: show the wires of this plug
        if c == "in1":
            c = "plug"
        if c == "u13":
            c, q = "adpp", {b: a for a, b in MATES["U13"][2].items()}[p]
        if c == "adpp":
            c, q = next(a for a, b in COPPER if b == ("adpp", q))
        ws = [w for w in W.values() if (c, q) in (w["a"], w["b"])]
        ws = [w for w in ws if w["group"] != "old"] or ws
        txt = []
        for w in ws:
            txt.append("%d, %s" % (w["n"], tr(COLOURS[w["col"]][0], lang) if w["col"] != "?" else tr(TBC, lang)))
        rows.append([pin_name(cid, p, lang), tr(C[cid]["pins"][p][1], lang), (" ; " if lang == 0 else "; ").join(txt) if txt else "–"])
    name = "**%s**" % tr(C[cid]["name"], lang)
    kind, view = C[cid]["kind"], C[cid]["view"]
    desc = [tr(kind, lang)] if kind else []
    if view:
        desc.append((tr("Vu : ", 0) if lang == 0 else "Seen: ") + tr(view, lang))
    return [name + ("<br>" + ". ".join(desc) + "." if desc else ""), ""] + table([tr(x, lang) for x in (("Contact", "Contact"), ("Signal", "Signal"), ("Fil", "Wire"))], rows)


UNKNOWN = [
    (("Forme des fils dans la monture", "Shape of the wires in the mount"),
     bench("Calculée pour des fils silicone de 3 mm. Les vôtres peuvent être plus raides ou plus souples. Faites les contrôles : bande de 1 mm au-dessus de la grande poulie AD, bande de papier devant la plaque inférieure, et %s mm environ entre un fil et une poulie." % GAP["pulley"],
           "Calculated for silicone wires of 3 mm. Yours may be stiffer or softer. Do the checks: strip of 1 mm above the large RA pulley, strip of paper in front of the bottom plate, and about %s mm between a wire and a pulley." % GAP["pulley"])),
    (("Fils 13 et 14 sans le kit Alimentation", "Wires 13 and 14 without the Power kit"),
     bench("Les %(alone.mark)s mm et %(alone.cut)s mm n'ont pas de plage calculée. Essayez le chemin avec une ficelle avant de couper.",
           "The %(alone.mark)s mm and %(alone.cut)s mm have no calculated range. Try the path with a string before you cut.")),
    (("Câble USB, fils 15 à 19", "USB cable, wires 15 to 19"),
     ("À lire sur la fiche du câble acheté : son diamètre (4.7 mm au plus) et la torsion de ±180° qu'il accepte. Sa durée de vie en torsion n'est pas connue : regardez-le chaque année.",
      "To read in the data sheet of the cable you buy: its diameter (4.7 mm at most) and the twist of ±180° that it accepts. How long it lasts when twisted is not known: look at it every year.")),
    (("Fils 11 et 12", "Wires 11 and 12"),
     bench("Leur chemin est calculé, pas leur forme : %(in1.cut)s mm de fil sous tension, avec les condensateurs. Vérifiez qu'ils restent loin de la courroie DEC, plaque supérieure fermée.",
           "Their path is calculated, not their shape: %(in1.cut)s mm of live wire, with the capacitors. Check that they stay away from the DEC belt with the top plate closed.")),
    (("IN1 et sa fiche", "IN1 and its plug"), ("Référence et courant admis. Ils portent jusqu'à 3 A derrière un fusible de 5 A. Mesurez leur température après une heure à 3 A.", "Reference and allowed current. They carry up to 3 A behind a 5 A fuse. Measure their temperature after one hour at 3 A.")),
    (("Marques + et − des XT60 et XT30", "+ and − marks of the XT60 and XT30"), ("Un + moulé n'a été vu que sur la XT30U-F. Sur les autres, contrôlez au multimètre, les deux moitiés branchées.", "A moulded + was seen only on the XT30U-F. On the others, check with a multimeter, both halves joined.")),
    (("MR30", "MR30"), ("Amass ne marque aucune polarité : + sur le contact seul est un choix de ce projet. Sur une vraie paire, vérifiez que l'étranglement est en face du même contact sur les deux moitiés, et qu'un fil 16 AWG entre dans les fûts à souder.",
                        "Amass marks no polarity: + on the contact alone is a choice of this project. On a real pair, check that the groove faces the same contact on both halves, and that a 16 AWG wire enters the cup.")),
    (("Longueurs à dénuder et gaines", "Lengths to strip and heat-shrink"), ("Marquées « à confirmer » dans la liste. Le diamètre de la gaine dépend des fûts à souder : essayez sur la pièce avant de souder.", "Marked \"to be confirmed\" in the list. The diameter of the heat-shrink depends on the cups: try it on the part before you solder.")),
    (("Diamètre des fils 14 et 18 AWG", "Diameter of the 14 and 18 AWG wires"), ("3.5 mm et 2.3 mm sont supposés. Mesurez vos fils.", "3.5 mm and 2.3 mm are assumed. Measure your wires.")),
    (("Fils des moteurs et du frein", "Wires of the motors and of the brake"), ("Section et longueur réelles, et résistance de la bobine du frein (entre les deux fils jaunes).",
                                                                                "Real size and length, and resistance of the brake coil (between the two yellow wires).")),
    (("Faisceau de la platine v2.0, fils 35 à 40", "Harness of the v2.0 saddle, wires 35 to 40"), ("Section, longueur, et lequel des fils blanc et noir est le +. Mesurez de la fiche de IN1 au centre du jack de la platine.", "Size, length, and which of the white and black wires is +. Measure from the IN1 plug to the centre of the saddle jack.")),
    (("Câble de IN1 vers la XT30, fils 32 à 34", "Lead from IN1 to the XT30, wires 32 to 34"), ("Longueur : à mesurer dans la monture. La taille (18 AWG) et les couleurs sont le choix de ce schéma : deux fils 16 AWG (3.0 mm) sont trop gros pour une fiche au pas de 2.54 mm.", "Length: to be measured in the mount. The size (18 AWG) and the colours are the choice of this diagram: two 16 AWG wires (3.0 mm) are too thick for a plug with a 2.54 mm pitch.")),
    (("Câble d'alimentation à fiche jack, et adaptateur vers la XT60", "Supply cable with a jack plug, and adapter to the XT60"), ("Section du fil : aucun guide ne la donne. Le fil doit supporter plus que son fusible de 5 A.", "Wire size: no guide gives it. The wire must bear more than its 5 A fuse.")),
    (("Ancienne bride v2.0 (PCB08)", "Old v2.0 flange (PCB08)"), ("Son câble vers la carte principale n'est documenté nulle part. Le kit Alimentation le supprime.", "Its cable to the main board is documented nowhere. The Power kit removes it.")),
    (("Masse et métal de la monture", "Ground and metal of the mount"), ("La masse de la carte principale touche peut-être le métal par ses vis. Mesurez entre la broche 1 de IN1 et du métal nu, alimentation débranchée.", "The ground of the main board may touch the metal through its screws. Measure between pin 1 of IN1 and bare metal, supply unplugged.")),
    (("Fil 16, masse USB", "Wire 16, USB ground"), ("Aucun fusible ne le protège si le fil 14 casse : le courant de la platine peut alors passer par ce fil fin. Le guide du kit Platine donne le contrôle à refaire chaque année.", "No fuse protects it if wire 14 breaks: the current of the saddle can then go through this thin wire. The Saddle kit guide gives the check to repeat every year.")),
    (("Courbes serrées", "Tight bends"), ("Rayons calculés : environ 4 mm pour le fil 6 derrière la prise XT60 (pliez-le avant de le souder, ne tirez plus dessus ensuite), 7 mm pour le fil 4, 6 à 8 mm pour le câble USB dans sa boucle. Aux bouts de ENTRÉE et de PLATINE, les fils tournent plus court que 4 fois leur diamètre : gardez les gaines courtes, et vérifiez que la plaque inférieure n'appuie pas dessus.",
      "Calculated radii: about 4 mm for wire 6 behind the XT60 inlet (bend it before you solder it, and do not pull it afterwards), 7 mm for wire 4, 6 to 8 mm for the USB cable in its loop. At the ends of INPUT and SADDLE, the wires turn tighter than 4 times their diameter: keep the heat-shrink short, and check that the bottom plate does not press on them.")),
]
ALT = {
    "wiring-overview": ("Schéma de câblage complet : la platine en haut, la carte principale et la carte à fusibles au milieu, la bride et le câble d'alimentation en bas, avec le numéro, la couleur, la taille et la longueur de chaque fil",
                        "Complete wiring diagram: saddle at the top, main board and fuse board in the middle, flange and supply cable at the bottom, with the number, colour, size and length of each wire"),
    "wiring-main-board": ("Plan de la carte principale avec la place de chaque connecteur et de l'adaptateur USB, les deux faces de cet adaptateur, et les broches de IN1, U13, MOT1, MOT2 et P3", "Map of the main board with the place of each connector and of the USB adapter, both faces of this adapter, and the pins of IN1, U13, MOT1, MOT2 and P3"),
    "wiring-connectors": ("Douze connecteurs des kits et des platines, dessinés comme on les voit en les câblant, avec leurs broches, leurs signaux et leurs couleurs", "Twelve connectors of the kits and of the saddles, drawn as you see them when you wire them, with their pins, signals and colours"),
    "wiring-power-variants": ("Les quatre façons d'alimenter la monture, avec leurs fusibles et leurs courants", "The four ways to feed the mount, with their fuses and currents"),
    "wiring-paths": ("Coupe de la monture avec le chemin des câbles, les passages, les colliers et les longueurs", "Section of the mount with the path of the cables, the passages, the zip ties and the lengths"),
    "wiring-lengths-1": ("Les fils sous l'écran, vus de la plaque latérale A : à gauche, berceau sorti de 10 mm et collier B à la fente 3 ; à droite, berceau à fond", "The wires under the guard, seen from lateral plate A: on the left, cradle 10 mm out and tie B at slot 3; on the right, cradle fully in"),
    "wiring-lengths-2": ("Les huit fils en place, vus de la plaque latérale A, de la plaque inférieure et de dessus, avec les colliers et les connecteurs", "The eight wires in place, seen from lateral plate A, from the bottom plate and from above, with the ties and the connectors"),
    "wiring-lengths-3": bench("Repères et coupes de chaque fil : bride %(flange.mark)s et %(flange.cut)s mm, platine %(saddle.mark)s et %(saddle.cut)s mm, câble USB %(usb.cut)s mm, fils de la carte à fusibles %(in.cut)s, %(sad.cut)s et %(in1.cut)s mm",
                              "Marks and cuts of each wire: flange %(flange.mark)s and %(flange.cut)s mm, saddle %(saddle.mark)s and %(saddle.cut)s mm, USB cable %(usb.cut)s mm, leads of the fuse board %(in.cut)s, %(sad.cut)s and %(in1.cut)s mm"),
    "wiring-lengths-4": ("Le câble USB contre le moteur AD : il sort du tube DEC, passe sous les deux colliers longs, fait une boucle en bas, repasse sous les deux colliers et monte à l'adaptateur", "The USB cable against the RA motor: it leaves the DEC tube, passes under the two long ties, makes a loop at the bottom, passes under both ties again and goes up to the adapter"),
    "wiring-homing": ("Pastilles H1 de la carte principale et carte capteur du kit Home, avec les fils des câbles AD et DEC", "Pads H1 of the main board and sensor board of the Homing kit, with the wires of the RA and DEC cables"),
}
PIN_ORDER = ["in1", "u13", "adp", "adpp", "mot1", "mot2", "p3", "xt60c", "xt60i", "f3b", "inf", "inm", "fb", "xtf", "xtm", "s12", "o60", "j3", "j4", "usbb", "h1s"] + ["h1", "sra", "sde"] * KIT_HOMING


GROUP_NOTE = {     # sentences under the tables of the cutting list
    "old": [("**Ces fils frottent** sur le bord de l'alésage de la poulie DEC, à toutes les longueurs (calculé). Nous vous conseillons le kit Platine. Sinon, mettez une gaine tressée sur les fils 35 et 36 dans tout l'arbre, et regardez-les régulièrement.",
             "**These wires rub** on the edge of the bore of the DEC pulley, at every length (calculated). We recommend the Saddle kit. If not, put a braided sleeve on wires 35 and 36 through the whole shaft, and look at them regularly."),
            ("Avec le kit Alimentation, les fils 35 et 36 ne vont plus à la fiche de IN1 : ils se terminent sur la XT30U-M de la paire PLATINE, et F1 est sur la carte à fusibles.",
             "With the Power kit, wires 35 and 36 no longer go to the IN1 plug: they end on the XT30U-M of the SADDLE pair, and F1 is on the fuse board.")],
    "home": [("Coupez la fiche à un bout de chaque câble et gardez 250 mm pour AD, 200 mm pour DEC. Le quatrième fil, souvent bleu, ne sert pas : coupez-le court et isolez-le.",
              "Cut the plug off one end of each cable and keep 250 mm for RA, 200 mm for DEC. The fourth wire, often blue, is not used: cut it short and insulate it.")],
    "motor": [("Avec le nouveau moteur AD du kit Silence, les couleurs des fils 20 à 23 peuvent être différentes. Repérez ses deux bobines au multimètre, comme dans [son guide](../quiet/README.fr.md#remplacer-le-moteur-ad) : l'une va sur les contacts 1 et 2 de MOT1, l'autre sur les contacts 3 et 4.",
               "With the new RA motor of the Quiet kit, the colours of wires 20 to 23 can differ. Find its two coils with a multimeter, as in [its guide](../quiet/README.md#replace-the-ra-motor): one goes to contacts 1 and 2 of MOT1, the other to contacts 3 and 4.")],
    "flange": [("Le fil 4 est le seul fil + derrière la prise que F3 ne protège pas : ne le faites pas plus long que 44 mm.", "Wire 4 is the only + wire behind the inlet that F3 does not protect: do not make it longer than 44 mm."),
               ("**Avant de souder la MR30,** passez les fils 5 et 6 dans le tube AD. Enfilez 40 mm de gaine tressée, la moitié dans le tube. Posez le ruban blanc, coupez les fils, puis enfilez le capuchon noir et la gaine thermorétractable. Gardez l'autre moitié de la paire branchée pendant la soudure : elle tient les contacts droits.",
                "**Before you solder the MR30,** pass wires 5 and 6 through the RA tube. Slide 40 mm of braided sleeve on, half of it inside the tube. Stick the white tape, cut the wires, then slide the black cap and the heat-shrink on. Keep the other half of the pair plugged in while you solder: it holds the contacts straight.")],
    "fuse": [("**Avant de souder la MR30,** enfilez le capuchon noir et la gaine sur les fils 7 et 8, l'autre moitié branchée. Entre les fils 11 et 12, à la fiche : 100 µF 35 V (patte rayée sur le −) et 10 µF 50 V.",
              "**Before you solder the MR30,** put the black cap and the heat-shrink on wires 7 and 8, the other half plugged in. Between wires 11 and 12, at the plug: 100 µF 35 V (striped leg on the −) and 10 µF 50 V."),
             ("Avec les fils 11 et 12 branchés, ouvrez la plaque supérieure de **%d mm** au plus, comme une porte, charnière du côté platine (calculé). Pour l'ouvrir plus, débranchez d'abord l'alimentation, sortez les fils de leur attache, sous la vis du Teensy, puis débranchez la fiche de IN1." % DOOR,
              "With wires 11 and 12 plugged in, open the top plate by **%d mm** at most, like a door with its hinge on the saddle side (calculated). To open it more, first unplug the supply, free the wires from their clip, under the screw of the Teensy, then unplug the IN1 plug." % DOOR),
             ("**Avec la [carte-fiche IN1](../power/in1-plug.fr.md)** (option, prototype), les fils 11 et 12 sont un autre câble : 20 AWG, 110 mm, sans condensateurs, car ils sont sur la carte. Suivez sa page.",
              "**With the [IN1 plug board](../power/in1-plug.md)** (option, prototype), wires 11 and 12 are another lead: 20 AWG, 110 mm, without capacitors, because they are on the board. Follow its page.")],
    "saddle": [("**Dans cet ordre :** souder les fils sur la carte 12 V, les passer dans le tube DEC, enfiler 40 mm de gaine tressée, la moitié dans le tube, poser le ruban jaune, couper les fils, enfiler la gaine thermorétractable, puis souder la XT30. Les cartes ne passent pas dans le tube.",
                "**In this order:** solder the wires to the 12 V board, pass them through the DEC tube, slide 40 mm of braided sleeve on, half of it inside the tube, stick the yellow tape, cut the wires, slide the heat-shrink on, then solder the XT30. The boards do not go through the tube."),
               ("**Avant de tirer le tiroir,** débranchez l'alimentation et libérez les fils : il faut 25 mm de course, et les fils attachés ne la donnent pas. Voir [Sortir le tiroir](../saddle/README.fr.md#sortir-le-tiroir-avec-le-kit-alimentation), dans le guide du kit Platine.",
                "**Before you pull the drawer out,** unplug the supply and free the wires: it needs 25 mm of travel, and the tied wires do not give it. See [Take the drawer out](../saddle/README.md#take-the-drawer-out-with-the-power-kit), in the Saddle kit guide.")],
    "usb": [("**Contrôlez d'abord les couleurs de votre câble au multimètre :** certains câbles ne suivent pas la norme. Passez le câble dans le tube DEC avant de souder son second bout.",
             "**First check the colours of your cable with a multimeter:** some cables do not follow the standard. Pass the cable through the DEC tube before you solder its second end."),
            ("Entre les colliers longs et l'adaptateur, le câble n'a aucun mou : coupez les deux colliers avant d'ouvrir la plaque supérieure.",
             "Between the long ties and the adapter, the cable has no slack: cut both ties before you open the top plate."),
            ("À la carte USB, retirez environ 20 mm de gaine (calculé), puis coupez chaque fil à la longueur de sa pastille. Pour le blindage, prenez le fil de drain nu s'il y en a un. Sinon, soudez un petit fil 28 AWG isolé sur la tresse : tordue, elle fait environ 1 mm, et le trou n'a que 0.9 mm. À l'adaptateur (trous de 1.1 mm), joignez-le au fil noir avant le trou.",
             "At the USB board, remove about 20 mm of jacket (calculated), then trim each wire to its pad. For the shield, use the bare drain wire if there is one. If not, solder a short insulated 28 AWG wire to the braid: twisted, it is about 1 mm thick, and the hole is only 0.9 mm. At the adapter (1.1 mm holes), join it to the black wire before the hole.")],
}


# With KIT_HOMING, one sentence at the head of the page changes. page() checks that it is there.
V25_LINE = (("Les capteurs du kit Home ne sont pas sur ce schéma.", "Les capteurs du kit Home ont leur propre dessin, [plus bas](#capteurs)."),
            ("The sensors of the Homing kit are not on this diagram.", "The sensors of the Homing kit have their own drawing, [below](#sensors)."))


def changes(lang):
    """What changes with each kit: rows of the table, one column for each arrangement."""
    rows = [
        (("Arrivée du 12 V", "12 V inlet"), ("jack `DC1` de la carte principale", "`DC1` jack of the main board"), ("XT60 de la bride, puis carte à fusibles", "XT60 of the flange, then fuse board"), ("jack `DC1` de la carte principale", "`DC1` jack of the main board"), ("XT60 de la bride, puis carte à fusibles", "XT60 of the flange, then fuse board")),
        (("Fils de la bride (5, 6)", "Flange wires (5, 6)"), "–", bench("ruban blanc à %(flange.mark)s mm du tube AD, coupe à %(flange.cut)s mm", "white tape %(flange.mark)s mm from the RA tube, cut at %(flange.cut)s mm"), "–", bench("ruban blanc à %(flange.mark)s mm du tube AD, coupe à %(flange.cut)s mm", "white tape %(flange.mark)s mm from the RA tube, cut at %(flange.cut)s mm")),
        (("Fils 12 V de la platine", "12 V wires of the saddle"), ("35 et 36, jusqu'à la fiche de IN1", "35 and 36, up to the IN1 plug"), bench("35 et 36 : ruban jaune à %(old.mark)s mm de la poulie DEC, coupe à %(old.cut)s mm", "35 and 36: yellow tape %(old.mark)s mm from the DEC pulley, cut at %(old.cut)s mm"),
         bench("13 et 14 : ruban jaune à %(alone.mark)s mm du tube DEC, coupe à %(alone.cut)s mm", "13 and 14: yellow tape %(alone.mark)s mm from the DEC tube, cut at %(alone.cut)s mm"), bench("13 et 14 : ruban jaune à %(saddle.mark)s mm du tube DEC, coupe à %(saddle.cut)s mm", "13 and 14: yellow tape %(saddle.mark)s mm from the DEC tube, cut at %(saddle.cut)s mm")),
        (("Collier de cette paire", "Tie of this pair"), ("voir le [guide v2.0](../../mount/wiring.md) (en anglais)", "see the [v2.0 guide](../../mount/wiring.md)"), ("B, fente 3 de l'écran", "B, slot 3 of the guard"), ("au ruban, à l'entretoise avant du frein, en laiton : la plus proche du moteur AD", "at the tape, on the front brass spacer of the brake: the one nearest to the RA motor"), ("B, fente 3 de l'écran", "B, slot 3 of the guard")),
        (("Son connecteur", "Its connector"), ("fiche de IN1", "IN1 plug"), ("XT30, sur chant, sous l'écran", "XT30, on its edge, under the guard"), ("XT30, à plat derrière le moteur DEC, avec le porte-fusible F1", "XT30, flat behind the DEC motor, with the F1 holder"), ("XT30, sur chant, sous l'écran", "XT30, on its edge, under the guard")),
        (("Gaine tressée", "Braided sleeve"), ("fils 35 et 36, dans tout l'arbre DEC", "wires 35 and 36, through the whole DEC shaft"), ("bout du tube AD ; fils 35 et 36, dans tout l'arbre DEC", "end of the RA tube; wires 35 and 36, through the whole DEC shaft"), ("bout du tube DEC", "end of the DEC tube"), ("bouts des deux tubes", "ends of both tubes")),
        (("Câble USB de la platine", "USB cable of the saddle"), ("faisceau v2.0, 37 à 40", "v2.0 harness, 37 to 40"), ("faisceau v2.0, 37 à 40, derrière le moteur AD", "v2.0 harness, 37 to 40, behind the RA motor"), ("15 à 19, avec sa boucle et les deux colliers longs", "15 to 19, with its loop and the two long ties"), ("15 à 19, avec sa boucle et les deux colliers longs", "15 to 19, with its loop and the two long ties")),
        (("Fils du frein (28, 29)", "Brake wires (28, 29)"), ("vers le haut, entre les deux moteurs, avec un collier fin", "up, between the two motors, with a thin tie"), ("par la fenêtre du berceau, avec un petit collier", "through the window of the cradle, with a small tie"), ("vers le haut, entre les deux moteurs, avec un collier fin", "up, between the two motors, with a thin tie"), ("par la fenêtre du berceau, avec un petit collier", "through the window of the cradle, with a small tie")),
    ]
    return table([tr(("Point", "Point"), lang)] + [tr(CONFIGS[c], lang) for c in CONFIGS], [["**%s**" % tr(r[0], lang)] + [tr(x, lang) for x in r[1:]] for r in rows])


def lengths(lang):
    """Marks, cuts and accepted ranges, from BENCH."""
    both = lambda b: ("repère %d à %d, coupe %d à %d mm" % (*b["mark_ok"], *b["cut_ok"]), "mark %d to %d, cut %d to %d mm" % (*b["mark_ok"], *b["cut_ok"]))
    no = ("pas de plage calculée", "no calculated range")
    B, F1 = BENCH, "**%s mm**"
    rows = [
        (("5 et 6, bride", "5 and 6, flange"), ("bout du tube AD", "end of the RA tube"), ("blanc, %d mm", "white, %d mm"), "flange", both(B["flange"]), ("B, fente 3", "B, slot 3")),
        (("13 et 14, nouvelle platine avec le kit Alimentation", "13 and 14, new saddle with the Power kit"), ("bout du tube DEC", "end of the DEC tube"), ("jaune, %d mm", "yellow, %d mm"), "saddle", both(B["saddle"]), ("B, fente 3", "B, slot 3")),
        (("13 et 14, nouvelle platine sans le kit Alimentation", "13 and 14, new saddle without the Power kit"), ("bout du tube DEC", "end of the DEC tube"), ("jaune, %d mm", "yellow, %d mm"), "alone", no, ("entretoise avant du frein, la plus proche du moteur AD", "front spacer of the brake, the one nearest to the RA motor")),
        (("35 et 36, platine v2.0 avec le kit Alimentation", "35 and 36, v2.0 saddle with the Power kit"), ("face de la poulie DEC", "face of the DEC pulley"), ("jaune, %d mm", "yellow, %d mm"), "old", ("les fils frottent, à toutes les longueurs", "the wires rub, at every length"), ("B, fente 3", "B, slot 3")),
        (("15 à 19, câble USB", "15 to 19, USB cable"), ("bout du tube DEC", "end of the DEC tube"), ("à %d mm du bout de la gaine du câble" % B["usb"]["up"], "%d mm from the end of the jacket" % B["usb"]["up"]), "usb", ("du collier long du haut à la fin de la gaine : %d à %d mm" % B["usb"]["up_ok"], "from the upper long tie to the end of the jacket: %d to %d mm" % B["usb"]["up_ok"]), ("deux colliers longs, autour du moteur AD", "two long ties, round the RA motor")),
        (("7 et 8, carte à fusibles vers ENTRÉE", "7 and 8, fuse board to INPUT"), ("pastille de la carte", "pad of the board"), "–", "in", tuple("%s" % x for x in span(B["in"]["cut_ok"])), ("A, fente 2 : %d mm visibles ensuite" % B["in"]["seen"], "A, slot 2: %d mm visible after it" % B["in"]["seen"])),
        (("9 et 10, carte à fusibles vers PLATINE", "9 and 10, fuse board to SADDLE"), ("pastille de la carte", "pad of the board"), "–", "sad", tuple("%s" % x for x in span(B["sad"]["cut_ok"])), ("A, fente 2 : %d mm visibles ensuite" % B["sad"]["seen"], "A, slot 2: %d mm visible after it" % B["sad"]["seen"])),
        (("11 et 12, carte à fusibles vers IN1", "11 and 12, fuse board to IN1"), ("pastille de la carte", "pad of the board"), "–", "in1", ("forme non calculée", "shape not calculated"), "–"),
    ]
    out = []
    for a, ref, tape, k, ok, tie in rows:
        tape = tr(tape, lang)
        cut_at = F1 % B[k]["cut"] + (tr((", dont %d mm dénudés" % B[k]["bare"], ", %d mm of it stripped" % B[k]["bare"]), lang) if "bare" in B[k] else "")
        out.append([tr(a, lang), tr(ref, lang), tape % B[k]["mark"] if "%" in tape else tape, cut_at, tr(ok, lang), tr(tie, lang)])
    return table([tr(x, lang) for x in (("Fils", "Wires"), ("Mesurer à partir de", "Measure from"), ("Ruban, milieu", "Tape, middle"), ("Couper à", "Cut at"), ("Accepté", "Accepted"), ("Collier", "Tie"))], out)


def page(lang):
    def t(fr, en):
        return tr((fr, en), lang)
    def v25(s):
        assert V25_LINE[lang][0] in s, "V25_LINE: this sentence is no longer on the page"
        return s.replace(*V25_LINE[lang]) if KIT_HOMING else s
    x = ".fr" if lang == 0 else ""
    o = [t("# Schéma de câblage", "# Wiring diagram"), "",
         t("*[In English](README.md) · [Tous les kits](../README.fr.md)*", "*[En français](README.fr.md) · [All kits](../README.md)*"), "",
         v25(t("Ce schéma montre tous les fils de la monture HEMY v2, avec les kits Alimentation et Platine : tailles, longueurs, broches et fusibles. Les réglages du kit Silence ne changent aucun fil. Son nouveau moteur AD peut avoir d'autres couleurs : voir la note sous le tableau des [moteurs](#moteurs). Les capteurs du kit Home ne sont pas sur ce schéma. Le montage pas à pas est dans les guides : [kit Alimentation](../power/README.fr.md), [kit Platine](../saddle/README.fr.md) et [câblage de la monture v2.0](../../mount/wiring.md) (en anglais).",
           "This diagram shows every wire of the HEMY v2 mount, with the Power and Saddle kits: sizes, lengths, pins and fuses. The settings of the Quiet kit change no wire. Its new RA motor can have other colours: see the note below the table of the [motors](#motors). The sensors of the Homing kit are not on this diagram. The step by step work is in the guides: [Power kit](../power/README.md), [Saddle kit](../saddle/README.md) and [wiring of the v2.0 mount](../../mount/wiring.md).")), "",
         t("**À imprimer pour l'atelier :** [tous les dessins, la liste de coupe et les contrôles en PDF, format A3](wiring-diagram.fr.pdf).", "**To print for the workshop:** [all the drawings, the cutting list and the checks in one A3 PDF](wiring-diagram.pdf)."), "",
         "> [!IMPORTANT]",
         t("> **Conçu et calculé, jamais construit ni essayé.** Avant de brancher, faites tous les contrôles au multimètre de cette page et des guides, et faites vérifier votre travail par une personne qualifiée. Ce qui n'est pas connu est marqué « à confirmer ».",
           "> **Designed and calculated, never built or tested.** Before you connect anything, do all the multimeter checks of this page and of the guides, and have your work checked by a qualified person. What is not known is marked \"to be confirmed\"."), ""]
    heads = {"wiring-overview": t("## Vue d'ensemble", "## Overview"), "wiring-main-board": t("## Carte principale et adaptateur USB", "## Main board and USB adapter"),
             "wiring-connectors": t("## Connecteurs des kits et des platines", "## Connectors of the kits and of the saddles"),
             "wiring-power-variants": t("## Alimentation selon les kits montés", "## Power, according to the kits fitted"), "wiring-paths": t("## Passage des câbles", "## Where the cables go"),
             "wiring-homing": '<a name="%s"></a>\n\n' % t("capteurs", "sensors") + t("## Capteurs du kit Home (facultatif)", "## Sensors of the Homing kit (optional)")}
    for n in SHEETS:
        if n.startswith("wiring-lengths"):
            continue
        o += [heads[n], "", '<img src="pictures/%s%s.svg" width="900" alt="%s">' % (n, x, tr(ALT[n], lang).replace('"', "&quot;")), ""]
        if n == "wiring-overview":
            o += ["> [!CAUTION]",
                  t("> **Piège de l'adaptateur USB PCB09.** S'il a été fabriqué avec le fichier du 23 avril 2025, sa pastille `GND` n'est reliée à rien : il manque la surface de cuivre de la masse. Le fichier de mars 2025 est bon. Contrôlez avant de souder le câble : la pastille `GND` (côté câble) doit biper avec la broche 3, au dos : la **ronde** au bout de la carte, sur la même rangée que la carrée. C'est la broche qui entre dans le contact 1 de U13. Aucun bip : soudez un fil isolé entre les deux, puis contrôlez que `GND` ne bipe pas avec `V.USB`. **Jamais sur la broche 1, la carrée : c'est le +5 V.** Cette réparation est indispensable avec la nouvelle platine, dont la masse USB est séparée de la masse du 12 V. Voir le dessin suivant et les [défauts connus des cartes](../../mount/wiring.md#known-issues-of-the-boards) (en anglais).",
                    "> **Trap of the PCB09 USB adapter.** If it was made from the file of 23 April 2025, its `GND` pad is joined to nothing: the copper area of the ground is missing. The file of March 2025 is right. Check before you solder the cable: the `GND` pad (cable side) must beep with pin 3, on the back: the **round** one at the end of the board, in the same row as the square one. It is the pin that goes into contact 1 of U13. No beep: solder an insulated wire between the two, then check that `GND` does not beep with `V.USB`. **Never on pin 1, the square one: it is the +5 V.** This repair is essential with the new saddle, because its USB ground is separate from the 12 V ground. See the next drawing and the [known issues of the boards](../../mount/wiring.md#known-issues-of-the-boards)."), "",
                  "> [!CAUTION]",
                  t("> **La fiche de IN1 a deux broches nues.** Avec le kit Alimentation, le courant arrive par elles : c'est la seule exception à la règle « le côté sous tension est femelle ». Ne la débranchez jamais sous tension. Elle a le même pas que U13 (USB) et H2 (Wi-Fi) : n'y mettez jamais cette fiche.",
                    "> **The IN1 plug has two bare pins.** With the Power kit the power arrives through them: this is the only exception to the rule \"the live side is female\". Never unplug it with the supply on. It has the same pitch as U13 (USB) and H2 (Wi-Fi): never put this plug there."), ""]
        if n == "wiring-main-board":
            o += [t("L'adaptateur entre dans `U13` dans les deux sens. Dans le bon sens, ses pastilles sont au-dessus de `MOT2` et son trou tombe en face de l'entretoise de 11 mm (C23), montée dans le coin de la carte à la place de la vis. Si le trou ne tombe pas en face, il est à l'envers : ne branchez rien. Le bord de l'adaptateur passe à environ 0.1 mm du moteur DEC (calculé) : collez du ruban polyimide sur le moteur. S'il touche, limez ce bord de 0.2 mm au plus.",
                    "The adapter goes into `U13` both ways round. The right way round, its pads are above `MOT2` and its hole faces the 11 mm spacer (C23), fitted in the corner of the board in place of the screw. If the hole does not face it, the adapter is the wrong way round: connect nothing. The edge of the adapter passes about 0.1 mm from the DEC motor (calculated): stick polyimide tape on the motor. If it touches, file this edge by 0.2 mm at most."), ""]
        if n == "wiring-connectors":
            o += [t("La liste complète des contacts est [plus bas](#%s). Attention, une pastille carrée n'a pas le même sens partout : c'est le − sur la carte à fusibles et sur IN1, mais le + sur les sorties de la platine (XT60 et jacks), et le +5 V sur les broches de l'adaptateur USB. Les fusibles `F4` et `F5` sont soudés sur la carte 12 V de la nouvelle platine : %d A chacun, `F4` pour le jack J3 et `F5` pour le jack J4.",
                    "The full list of contacts is [below](#%s). Take care, a square pad does not mean the same thing everywhere: it is − on the fuse board and on IN1, but + on the outlets of the saddle (XT60 and jacks), and +5 V on the pins of the USB adapter. Fuses `F4` and `F5` are soldered on the 12 V board of the new saddle: %d A each, `F4` for jack J3 and `F5` for jack J4.") % ("contacts", JACK_FUSE), ""]
        if n == "wiring-power-variants":
            rows = []
            for c in CONFIGS:
                def a(f):
                    v = FUSES[f].get(c)
                    return "–" if v is None else "**%d A**" % v + (t(", en ligne", ", in line") if f == "F1" and c in "AC" else "")
                rows.append([tr(CONFIGS[c], lang), a("F0"), a("F3"), a("F1"), a("F2"), tr("%s A" % AMPS["saddle"][c], lang), tr("%s A" % total(c), lang)])
            o += table([t("Montage", "Arrangement"), t("F0, câble", "F0, cable"), t("F3, entrée", "F3, inlet"), t("F1, platine", "F1, saddle"), t("F2, monture", "F2, mount"), t("Platine, en continu", "Saddle, continuous"), t("Total", "Total")], rows)
            o += [t("Sans le kit Alimentation, le total des deux dépasse les 5 A de F0 et de la prise jack : restez en dessous de 5 A en tout. Le rôle de chaque fusible est expliqué dans [la page des kits](../README.fr.md).",
                    "Without the Power kit, the total of both is above the 5 A of F0 and of the jack: stay below 5 A in all. The role of each fuse is explained on [the page of the kits](../README.md)."), "",
                  t("À pleine charge, il se perd environ 0.8 à 0.9 V entre la batterie et la platine (calculé, %s A en tout, câble de 1.5 m). Avec une alimentation de 11 V, un appareil peut tirer plus de courant : les limites du tableau restent les mêmes." % total("D"),
                    "At full load, about 0.8 to 0.9 V is lost between the battery and the saddle (calculated, %s A in all, cable of 1.5 m). With an 11 V supply, a device can draw more current: the limits of the table stay the same." % total("D")), "",
                  t("### Ce qui change avec chaque kit", "### What changes with each kit"), ""] + changes(lang)
        if n == "wiring-paths":
            o += [t("### Colliers", "### Zip ties"), "",
                  t("Les lettres A à D sont celles du [guide du kit Alimentation](../power/README.fr.md#attacher-les-fils-et-pousser-le-berceau). Les guides ne donnent pas de lettre aux autres colliers. La fente 1, la plus proche des arbres, reste vide.",
                    "Letters A to D are those of the [Power kit guide](../power/README.md#tie-the-wires-and-push-the-cradle-in). The guides give no letter to the other ties. Slot 1, the nearest to the shafts, stays empty."), ""]
            o += table([t("Collier", "Tie"), t("Place", "Place"), t("Taille", "Size"), t("Rôle", "Use")], [["**%s**" % tr(a, lang), tr(b, lang), tr(c, lang), tr(e, lang)] for a, b, c, e in TIES])
            o += [t("**Pour attacher les fils :** reliez les connecteurs avec le berceau à 35 mm au plus de sa place. Serrez B avec le berceau à **10 mm**, sur ses deux cales. **Pour démonter :** ouvrez d'abord la plaque supérieure, comme à l'étape 15 du [guide du kit Alimentation](../power/README.fr.md#préparer-les-fils-dans-la-monture) : sans cela, un tournevis n'atteint pas P3. Coupez ensuite D et le petit collier du frein, sortez le berceau de 10 mm, puis coupez B et C.",
                    "**To tie the wires:** join the connectors with the cradle 35 mm at most from its place. Tighten B with the cradle **10 mm** out, on its two spacers. **To take it apart:** first open the top plate, as in step 15 of the [Power kit guide](../power/README.md#prepare-the-wires-inside-the-mount): without this, a screwdriver does not reach P3. Then cut D and the small tie of the brake wires, pull the cradle out by 10 mm, then cut B and C."), "",
                  t("## Longueurs, repères et gaines", "## Lengths, marks and sleeves"), "",
                  t("Pour les fils qui sortent d'un tube, deux longueurs comptent : le ruban, qui va à la fente 3 de l'écran, et la coupe. Mesurez sur les fils bien droits. Les bouts à dénuder sont compris.",
                    "For the wires that come out of a tube, two lengths count: the tape, which goes to slot 3 of the guard, and the cut. Measure with the wires straight. The ends to strip are included."), ""] + lengths(lang)
            o += [t("**Gaine tressée,** PET, 6 mm : une par paire 12 V, de %d mm avant à %d mm après le bout du tube. Elle est obligatoire avec le kit Home, conseillée sans lui. N'en mettez pas sur le câble USB." % (SLEEVE, SLEEVE),
                    "**Braided sleeve,** PET, 6 mm: one for each 12 V pair, from %d mm before to %d mm after the end of the tube. It is compulsory with the Homing kit, and advised without it. Do not put one on the USB cable." % (SLEEVE, SLEEVE)), "",
                  "> [!WARNING]",
                  t("> **Avec la platine v2.0, les fils 35 et 36 frottent.** Cette platine n'a pas de tube. À toutes les longueurs calculées, ses fils s'appuient sur le bord de l'alésage de la poulie DEC, qui tourne 100 fois plus vite que l'axe. C'est déjà le cas sur la monture v2.0 d'origine. Nous vous conseillons le kit Platine. Sinon, mettez une gaine tressée sur ces fils dans tout l'arbre, et regardez-les régulièrement.",
                    "> **With the v2.0 saddle, wires 35 and 36 rub.** This saddle has no tube. At every length calculated, its wires lie on the edge of the bore of the DEC pulley, which turns 100 times faster than the axis. This is already so on the original v2.0 mount. We recommend the Saddle kit. If not, put a braided sleeve on these wires through the whole shaft, and look at them regularly."), ""]
            o += [t("Le troisième des quatre dessins suivants est à la taille réelle dans le PDF. Imprimez cette feuille à 100 %, contrôlez le trait de 100 mm avec un réglet, puis posez vos fils dessus.",
                    "The third of the next four drawings is at true size in the PDF. Print that sheet at 100 %, check the 100 mm line with a ruler, then lay your wires on it."), ""]
            for m in SHEETS:
                if m.startswith("wiring-lengths-"):
                    o += ['<img src="pictures/%s%s.svg" width="900" alt="%s">' % (m, x, tr(ALT[m], lang).replace('"', "&quot;")), ""]
        if n == "wiring-homing":
            o += homing_text(lang)
    o += [t("## Liste de coupe", "## Cutting list"), "",
          t("Les numéros sont ceux des dessins. Dénudez, enfilez la gaine, puis soudez, dans cet ordre. Fil en cuivre, à gaine silicone prévue pour %d °C, jamais en aluminium cuivré." % INSULATION,
            "The numbers are those of the drawings. Strip, slide the heat-shrink on, then solder, in this order. Copper wire with silicone insulation rated %d °C, never copper-clad aluminium." % INSULATION), "",
          t("Pourquoi %d °C : dans la monture, huit fils passent ensemble au pied de l'écran. Un fil 16 AWG ordinaire (105 °C) n'y admet que %s A, moins que F3 (%d A). En %d °C, il admet %s A ([33 CFR 183.425](https://www.law.cornell.edu/cfr/text/33/183.425), tableau 5 et note 2). F3 protège d'un court-circuit, pas d'une petite surcharge : un fusible de 15 A ne fond pas à 16.5 A. **Ne dépassez pas %s A en tout** : les pièces imprimées sont prévues pour ce courant.",
            "Why %d °C: inside the mount, eight wires pass together at the foot of the guard. There, an ordinary 16 AWG wire (105 °C) may carry only %s A, less than F3 (%d A). Rated %d °C, it may carry %s A ([33 CFR 183.425](https://www.law.cornell.edu/cfr/text/33/183.425), table 5 and note 2). F3 protects against a short circuit, not against a small overload: a 15 A fuse does not open at 16.5 A. **Never go above %s A in all**: the printed parts are made for this current.")
          % (INSULATION, *(tr("%s A" % v, lang)[:-2] for v in allowed(W[5])[:1]), FUSES["F3"]["D"], INSULATION, tr("%s A" % allowed(W[5])[1], lang)[:-2], tr("%s A" % total("D"), lang)[:-2]), ""]
    for g, title in GROUPS:
        o += ['<a name="%s"></a>' % t("moteurs", "motors"), ""] * (g == "motor") + ["### " + tr(title, lang), ""] + group_table(g, lang)
        o += [tr(x, lang) for x in GROUP_NOTE.get(g, ()) for x in (x, "")]
    bB, bC, bD = totals("B"), totals("C"), totals("D")
    rows = []
    for k in ((14, "red"), (14, "black"), (16, "red"), (16, "black"), (18, "red"), (18, "black"), "usb"):
        rows.append([t("câble USB blindé", "shielded USB cable") if k == "usb" else "%d AWG, %s" % (k[0], tr(COLOURS[k[1]][0], lang))]
                    + [(t("%s au plus", "%s at most") if k[0] == 14 else "%s") % tr(mm(v[k]), lang) if k in v else "–" for v in (bB, bC, bD)])
    o += [t("**Total des longueurs à couper,** sans réserve. Les 14 AWG sont pour le câble d'alimentation :", "**Total of the lengths to cut,** with no spare. The 14 AWG wires are for the supply cable:"), ""] + table([t("Fil", "Wire"), t("Kit Alimentation seul", "Power kit alone"), t("Kit Platine seul, sans les fils 32 à 34", "Saddle kit alone, without wires 32 to 34"), t("Alimentation + Platine", "Power + Saddle")], rows)
    o += ['<a name="contacts"></a>', "", t("## Tous les contacts", "## All the contacts"), ""]
    for c in PIN_ORDER:
        o += pin_table(c, lang)
    o += [t("## Contrôle au multimètre", "## Multimeter check"), "",
          t("Alimentation débranchée, multimètre sur « continuité ». Les réponses attendues sont calculées à partir de la liste de coupe. Les guides donnent en plus les contrôles sous tension.",
            "Supply unplugged, multimeter on \"continuity\". The expected answers are worked out from the cutting list. The guides also give the checks with the power on."), ""]
    for title, state, head, rows, foot in test_tables(lang):
        o += ["### " + title, "", state, ""] + table(head, rows) + ([foot, ""] if foot else [])
    o += [t("## Ce qui n'est pas connu", "## What is not known"), ""] + table([t("Point", "Point"), t("Ce qu'il faut mesurer ou vérifier", "What to measure or check")], [[tr(a, lang), tr(b, lang)] for a, b in UNKNOWN])
    o += [t("Les dessins et les tableaux de cette page viennent d'une seule table de données : [upgrades/wiring/source](source/README.md) (en anglais). Pour corriger une valeur, changez-la là.",
            "The drawings and the tables of this page come from one data table: [upgrades/wiring/source](source/README.md). To correct a value, change it there."), ""]
    text = re.sub(r"(\d) (?=(?:A|V|AWG|mm|m)\b)", "\\1\u00a0", "\n".join(o))
    if lang == 0:            # no-break space before these signs, also where cells were joined
        text = re.sub(r" (?=»|[:;?!](?:\s|\*|$))", "\u00a0", text)
    return text


# ---------------------------------------------------------------- assembly of the drawings
HEAD = 92


def compose(name, lang, cols):
    """One drawing, its panels on 'cols' columns. Returns the drawing and its size."""
    s = SHEETS[name]
    d = Dwg(name, lang)
    gap_x, gap_y = s.get("gap", 26), 14 if cols == 1 else 26
    top = HEAD + (s.get("top", 0) if cols > 1 else 0)
    ys, pos = [top] * cols, []
    per = -(-len(s["panels"]) // cols)
    for i, (h, f) in enumerate(s["panels"]):
        k = 0 if cols == 1 else s["place"][i] if "place" in s else i // per
        x = k * (PW + (gap_x if cols > 1 else 0))
        pos.append((x, ys[k]))
        ys[k] += h + (0 if s.get("flow") and cols == 1 else gap_y)
    w = cols * PW + (cols - 1) * gap_x
    if s.get("flow") and cols > 1:
        s["flow"](d, pos)
    for (x, y), (h, f) in zip(pos, s["panels"]):
        d.at(x, y)
        f(d)
    h = max(ys) + (s.get("foot", 0) if cols > 1 else 0) + 6
    d.at(0, 0)
    d.text(14, 34, s["title"], 23, bold=True)
    d.para(14, 58, s["sub"], w - 28, 14, col=GREY)
    return d, w, h


SHEET = (420, 297, 9)     # A3, and the margin that every printer can keep


def sheet_no(d, w, i, n):
    """Where this sheet belongs, at the top right."""
    d.at(0, 0)
    d.text(w - 14, 34, ("upgrades/wiring/README.fr.md, feuille %d sur %d" % (i, n), "upgrades/wiring/README.md, sheet %d of %d" % (i, n)), 13, "end", col=GREY)


def plain(s):
    """Text of a Markdown cell, and whether it is all bold."""
    return re.sub(r"\*\*|`", "", re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", s)), s.startswith("**") and s.endswith("**") and s.count("**") == 2


CUT_COLS = (34, 104, 172, 172, 196, 104, 104)
TEST_COLS = (270, 270, 90, 256)


def table_sheets(lang):
    """The cutting list and the multimeter tables on A3 sheets of two columns, from the same rows as the page."""
    def t(fr, en):
        return tr((fr, en), lang)
    blocks = [(t("Liste de coupe : ", "Cutting list: ") + tr(title, lang), None, [tr(x, lang) for x in CUT_HEAD], group_rows(g, lang), CUT_COLS, [tr(x, lang) for x in GROUP_NOTE.get(g, ())]) for g, title in GROUPS]
    blocks += [(t("Multimètre : ", "Multimeter: ") + title, state, head, rows, TEST_COLS, [foot] if foot else []) for title, state, head, rows, foot in test_tables(lang)]
    x0, wide, foot_y, size, lh = 10, 886, 1262, 13, 16
    names = (("Liste de coupe et contrôles au multimètre", "Cutting list and multimeter checks"),
             ("Mêmes numéros que sur les dessins. Contrôles : alimentation débranchée, multimètre sur « continuité ». Fil en cuivre, gaine silicone %d °C. Jamais plus de %s A en tout." % (INSULATION, total("D")),
              "Same numbers as on the drawings. Checks: supply unplugged, multimeter on \"continuity\". Copper wire, silicone insulation %d °C. Never more than %s A in all." % (INSULATION, total("D"))))
    sheets, st = [], {"col": 2, "y": 0}

    def new_column():
        st["col"] += 1
        if st["col"] > 1:
            d = Dwg("tables", lang)
            d.text(14, 34, names[0], 23, bold=True)
            d.para(14, 58, names[1], 1700, 14, col=GREY)
            sheets.append(d)
            st["col"] = 0
        sheets[-1].at(st["col"] * (PW + 26), 0)
        st["y"] = 96

    def row(cells, cols, head=False):
        cut_, h = [], 0
        for c, w in zip(cells, cols):
            c = tr(c, lang)
            m = re.match(r"\*\*([^*]+)\*\*[ \u00a0]?: (.+)", c)      # a length in bold, then its remark
            if m:
                cut_.append(([m.group(1)], wrap(plain(m.group(2))[0], w - 10, size)))
            else:
                s, bold = plain(c)
                ls = wrap(s, w - 10, size, bold or head)
                cut_.append((ls, []) if bold or head else ([], ls))
            h = max(h, sum(map(len, cut_[-1])) * lh + 8)
        return cut_, h

    def put(r, cols, head=False):
        d, x = sheets[-1], x0
        for (strong, ls), w in zip(r[0], cols):
            d.rect(x, st["y"], w, r[1], "#e8ebee" if head else "#fff", "#8b8b8b", 1, 0)
            y = d.lines(x + 5, st["y"] + 16, strong, size, lh, bold=True, maxw=w - 6)
            d.lines(x + 5, y, ls, size, lh, maxw=w - 6)
            x += w
        st["y"] += r[1]
    new_column()
    for title, state, head, rows, cols, notes in blocks:
        assert sum(cols) == wide
        hd, rs = row(head, cols, True), [row(r, cols) for r in rows]
        lead = 26 + (len(wrap(plain(state)[0], wide, size)) * lh + 4 if state else 0)
        tail = sum(len(wrap(plain(n)[0], wide, size)) * lh + 6 for n in notes)
        need = lead + hd[1] + (sum(r[1] for r in rs) + tail if len(rs) < 16 and sum(r[1] for r in rs) < 560 else sum(r[1] for r in rs[:3]))
        if st["y"] + need > foot_y:
            new_column()
        sheets[-1].text(x0, st["y"] + 16, title, 16, bold=True)
        if state:
            sheets[-1].para(x0, st["y"] + 38, plain(state)[0], wide, size, lh)
        st["y"] += lead
        put(hd, cols, True)
        for i, r in enumerate(rs):
            if st["y"] + r[1] + (tail if i == len(rs) - 1 else 0) > foot_y:
                new_column()
                sheets[-1].text(x0, st["y"] + 16, title + t(" (suite)", " (continued)"), 16, bold=True)
                st["y"] += 26
                put(hd, cols, True)
            put(r, cols)
        for n in notes:
            sheets[-1].para(x0, st["y"] + 17, plain(n)[0], wide, size, lh)
            st["y"] += len(wrap(plain(n)[0], wide, size)) * lh + 6
        st["y"] += 26
    return [(d, 2 * PW + 26, foot_y + 10) for d in sheets]


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("written", os.path.relpath(path, ROOT))


def main():
    err = check()
    if err:          # wrong data: no drawing is tried
        print("\n".join(err))
        sys.exit("REFUSED: %d errors, nothing written" % len(err))
    files, pages = {}, {0: [], 1: []}
    for name, s in SHEETS.items():
        for lang in (0, 1):
            if s.get("web", True):
                d, w, h = compose(name, lang, 1)
                err += d.check(w, h)
                files[os.path.join(PICS, name + (".fr.svg" if lang == 0 else ".svg"))] = d.svg(w, h, s["title"], exact=s.get("exact", False))
            if s.get("pdf", True):
                pages[lang].append(compose(name, lang, s["cols"]) + (s["title"], s.get("exact", False)))
    for lang in (0, 1):
        pages[lang] += [x + (("Liste de coupe et contrôles", "Cutting list and checks"), False) for x in table_sheets(lang)]
        for i, (d, w, h, title, exact) in enumerate(pages[lang]):
            sheet_no(d, w, i + 1, len(pages[lang]))
            err += [e + " (PDF)" for e in d.check(w, h)]
            pages[lang][i] = d.svg(w, h, title, SHEET, exact)
    if err:
        print("\n".join(err))
        sys.exit("REFUSED: %d errors, nothing written" % len(err))
    for lang in (0, 1):
        files[os.path.join(OUT, "README.fr.md" if lang == 0 else "README.md")] = page(lang)
    print("checks: %d wires, %d connectors, %d drawings: OK" % (len(W), len(C), 2 * sum(x.get("web", True) for x in SHEETS.values())))
    if "--check" in sys.argv:
        return
    for p, t in files.items():
        write(p, t)
    exe = shutil.which("rsvg-convert")
    if not exe:
        return print("rsvg-convert not found: the two PDF files are not rebuilt")
    for lang in (0, 1):
        with tempfile.TemporaryDirectory() as tmp:
            svgs = []
            for i, t in enumerate(pages[lang]):
                svgs.append(os.path.join(tmp, "%d.svg" % i))
                with open(svgs[-1], "w", encoding="utf-8") as f:
                    f.write(t)
            pdf = os.path.join(OUT, "wiring-diagram.fr.pdf" if lang == 0 else "wiring-diagram.pdf")
            subprocess.run([exe, "-f", "pdf", "-o", pdf] + svgs, check=True, env=dict(os.environ, SOURCE_DATE_EPOCH="1798070400"))
            print("written", os.path.relpath(pdf, ROOT))


if __name__ == "__main__":
    main()
