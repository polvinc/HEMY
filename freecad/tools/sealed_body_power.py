"""Power board of HEMY v2.1 in the cradle SB-17: the shapes come from the STEP file of the KiCad board, hemy-v2.1/boards/power/power.step. Never made, never tested.

It takes the place of the fuse board of the Power kit: same outline 42 x 39, same screws, fuse holders and 12 V wires at the same places. Used by sealed_body.py (bought parts) and sealed_body_assembly.py (colours). It writes nothing.
u = to the right, w = up, z = above the back of the board, seen from the parts side. u, w = 0 at the corner FB of the cradle."""
import os
import FreeCAD as App, Part
V = App.Vector; HERE = os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); STEP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(HERE))), 'hemy-v2.1/boards/power/power.step')
BOARD, BLACK, METAL, BRASS, TAN, HOLDER, RED, VIOLET = (.07, .30, .17), (.13, .13, .14), (.74, .75, .77), (.80, .66, .32), (.76, .64, .46), (.16, .16, .17), (.80, .13, .11), (.59, .24, .67)
TOP = 1.56      # parts side of the board in the STEP file: 1.6 on the real board
PINS = {'IN +': (3.25, 18.40), 'IN -': (3.25, 14.80), 'SADDLE -': (3.25, 11.70), 'SADDLE +': (3.25, 8.10), 'MOUNT +': (2.90, 26.05), 'MOUNT -': (2.90, 22.75), 'L+': (2.60, 28.70), 'L-': (4.85, 28.70), 'C': (7.10, 28.70), 'G': (9.35, 28.70)}      # holes of the wires, all soldered from the back
_cache = {}
def solids():
    """{name of the part: [(solid, colour)]}"""
    if _cache: return _cache
    s = Part.Shape(); s.read(STEP); O = {'board': [], 'F1': [], 'F2': []}
    for q in s.Solids:
        b = q.BoundBox; v = q.Volume; dx, dy = b.XLength, b.YLength
        if b.XLength > 41:      # the file has 1.44 without the copper: drawn up to the parts
            f = next(f for f in q.Faces if abs(f.BoundBox.ZMax - b.ZMin) < 1e-6); O['board'].insert(0, (f.extrude(V(0, 0, TOP)).Solids[0], BOARD)); continue
        if b.YMax < 9: O['F1' if b.XMax < 21 else 'F2'].append((q, RED if b.XMax < 21 else VIOLET)); continue      # the two fuses
        O['board'].append((q, HOLDER if v > 900 else BRASS if b.ZMin < 0 else METAL if abs(v - 11.7) < .1 or .6 < v < .7 or 1.55 < v < 1.65 else TAN if abs(v - 2.89) < .02 or abs(v - 7.59) < .02 else BLACK))
    assert len(O['F1']) == len(O['F2']) == 1 and all(len(q.Solids) == 1 and q.isValid() for L in O.values() for q, _ in L), 'power.step has changed: look at sealed_body_power.py'
    _cache.update(O); return O
PARTS = {'SB Power board': ('board', 'Power board of HEMY v2.1, hemy-v2.1/boards/power: protection against a supply turned round, two MINI fuses, soft start by the push button. 42 x 39 x 1.6, copper 2 oz. All wires leave over the left edge. Tails and pins cut at 1.7 under the board'),
         'SB Fuse F1, MINI 10 A': ('F1', 'Saddle. Red'), 'SB Fuse F2, MINI 3 A': ('F2', 'Mount. Violet. Never 5 A or more: the next short circuit could destroy Q2')}
def pin(n, z=TOP, fb=(-14.0, -49.5, 98.0)): u, w = PINS[n]; return (fb[0] + u, fb[1] + w, fb[2] + 3.2 + z)      # hole of a wire, in the axes of the mount
def colours(name): return [[len(s.Faces), list(c)] for s, c in solids()[PARTS[name][0]]]
def bought(fb):
    """as achetes() of sealed_body.py. fb = corner of the cradle"""
    p = App.Placement(V(fb[0], fb[1], fb[2] + 3.2), App.Rotation())
    return [(n, Part.makeCompound([s for s, _ in solids()[k]]), note, solids()[k][0][1], [('body', p)]) for n, (k, note) in PARTS.items()]
