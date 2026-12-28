"""Step 3 of make.sh: background, cut faces, labels, sizes. python3 layout.py <folder> <result folder> [names]. Needs Pillow and numpy. Page (lines, labels, numbers) comes from ../weather-pictures/layout.py."""
import importlib.util, json, math, os, sys
import numpy as np
_f = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'weather-pictures', 'layout.py'); _s = importlib.util.spec_from_file_location('weather_layout', _f); sys.dont_write_bytecode = True; wl = importlib.util.module_from_spec(_s); _s.loader.exec_module(wl)
from PIL import Image
Page, IN, K, INK, KIT, GREY, STOP = wl.Page, wl.IN, wl.K, wl.INK, wl.KIT, wl.GREY, wl.STOP
back = lambda f: json.load(open(IN + f + '.json'))['back']
def paste(p, f, x, y, w, h, scale=1., **o):
    """a render of w x h pixels at full size, whatever the size of the trial -> its points on the page"""
    J = p.paste(f, x, y, (round(w * scale), round(h * scale)), **o); J['q'] = {k: (x + a * scale, y + b * scale) for k, (a, b) in J['points'].items()}; return J
def title(p, x, y, t, u=None): p.text(x, y, t, 46); u and p.text(x, y + 52, u, 30, GREY, bold=False)
def name(p, x, y, t, to, code=None, side='r', sub=None, size=30): p.label(x, y, t, *(to if isinstance(to, list) else [to]), code=code, side=side, sub=sub, size=size)

def dim(p, a, b, ea, eb, t, dx, dy, anchor):
    """a size: two thin lines from the part, a line with two arrows, the figure"""
    for e, q in ((ea, a), (eb, b)): u = np.subtract(q, e); u = u / np.hypot(*u); p.line([tuple(np.add(e, u * 6)), tuple(np.add(q, u * 9))], INK, 1.6, 0)
    p.line([a, b], KIT, 3, 0); u = np.subtract(b, a); u = u / np.hypot(*u); n = np.array((-u[1], u[0]))
    for e, s in ((a, 1), (b, -1)): e = np.array(e); p.d.polygon([tuple(q * K) for q in (e, e + s * u * 22 + n * 7, e + s * u * 22 - n * 7)], fill=KIT)
    p.text((a[0] + b[0]) / 2 + dx, (a[1] + b[1]) / 2 + dy, t, 36, KIT, anchor, halo=3)

def closed():
    p = Page(1920, 1200, back('closed')); q = paste(p, 'closed', 0, 0, 1920, 1200)['q']; n, x, y = 640, 1216, 400; paste(p, 'closed~saddle', x, y, 700, 700, n / 700, circle=True, edge=9)
    title(p, 60, 66, 'HEMY v2.0 in the sealed body', 'Closed, seen from the rear'); p.text(x + n / 2, y - 84, 'The saddle side', 34, INK, 'mm'); p.text(x + n / 2, y - 42, 'Drawer: USB-C, two 12 V jacks, XT60. Blue: cap of fuse F3', 24, GREY, 'mm', False)
    name(p, 380, 236, 'GPS window', (424, 306), 'SB-09'); name(p, 236, 420, 'Wi-Fi', q['wifi']); name(p, 950, 1030, 'Door, two identical', (880, 770), 'SB-05', 'l'); name(p, 950, 1100, '12 V: XT60 in the flange', q['xt'], side='l'); name(p, 400, 1010, 'USB-C, power switch', [q['usb'], q['switch']])
    name(p, 800, 145, 'Handle, 96 mm between holes', (712, 236), side='l'); p.save('closed')
def open_():
    p = Page(1920, 1200, back('open')); q = paste(p, 'open', 0, 0, 1920, 1200)['q']; title(p, 60, 66, 'Open: one door off, rear plate turned', 'The rear plate comes off after both doors: their screws hold it too')
    def head(x, c, t, u): w, v = p.width(c + '  ', 34), p.width(t, 34); p.text(x - (w + v) / 2, 262, c, 34, KIT); p.text(x - (w + v) / 2 + w, 262, t, 34); p.text(x, 306, u, 26, GREY, 'mm', False)
    head(270, 'SB-05', 'Door', 'Its O-ring lies in a groove'); head(1592, 'SB-04', 'Rear plate', 'Main board and connectors stay on it')
    name(p, 1330, 1050, 'Motors, belts, brake: those of v2.0', [q['motor'], (1170, 700)], side='l'); name(p, 330, 1010, 'Reducers of v2.0', q['ra']); name(p, 760, 190, 'Fuse board and its plugs', [q['f1'], q['plug']], 'SB-17'); name(p, 1330, 985, 'Plug to the rear plate', q['mount'], side='l'); p.save('open')
def exploded():
    p = Page(1920, 1200, back('exploded')); q = paste(p, 'exploded', 0, 0, 1920, 1200)['q']; L = lambda x, y, t, k, c=None, s=None: name(p, x, y, t, q[k] if isinstance(k, str) else k, c, sub=s); Rr = lambda x, y, t, k, c=None, s=None: name(p, x, y, t, q[k] if isinstance(k, str) else k, c, 'l', s)
    L(560, 70, 'DEC plate', 'SB-02', 'SB-02'); L(560, 140, 'Cable tube', 'tube', 'SB-18'); L(330, 290, 'Saddle', 'SB-10', 'SB-10'); L(330, 400, 'Drawer', 'drawer', None, '12 V, USB-C'); L(330, 570, 'V-ring', 'vdec'); L(330, 740, 'Door', 'SB-05m', 'SB-05', '16 screws M3x10')
    L(800, 70, 'Handle', 'handle'); Rr(1270, 52, 'GPS window', 'SB-09', 'SB-09'); Rr(1270, 107, 'O-ring 38 x 2', 'ogps'); Rr(1270, 162, 'Top plate', 'SB-03', 'SB-03'); Rr(1270, 217, 'Fuse board', 'fuses', 'SB-17')
    Rr(1600, 330, 'O-ring 140 x 2', (1421, 396)); Rr(1600, 460, 'Door', 'SB-05p', 'SB-05', 'The same part, turned'); Rr(1600, 640, 'Rear plate', 'SB-04', 'SB-04', 'Board inside'); Rr(1600, 800, 'USB-C, power switch', [q['usb'], q['sw']])
    Rr(1340, 890, 'RA plate', (1206, 786), 'SB-01'); Rr(1340, 955, 'Vent, two drains', 'vent'); Rr(1340, 1020, 'V-ring', (1131, 944)); Rr(1340, 1085, '12 V inlet, XT60', 'xt'); Rr(1340, 1150, 'Output flange', (1070, 1090), 'SB-11'); L(860, 1010, 'Cap of the fuse F3', 'cap', 'SB-16')
    p.text(60, 1070, 'New metal parts in natural aluminium', 34); p.text(60, 1116, 'Red: seals. Sand: 3D prints. Grey: what stays from v2.0', 28, GREY, bold=False); p.save('exploded')
LIST = ('USB-C: sealed lead with a cap', 'Power switch: sealed push button', 'Wi-Fi antenna of v2.0, on an O-ring', 'Counterweight bar: four blind M6 threads', 'USB-C socket of the main board, bent plug', '12 V socket of the main board, bent plug', 'Plug MOUNT: 12 V from the fuse board, by F2', 'Motor terminals: short leads with plugs', 'USB adapter of v2.0, for the USB of the saddle', '12 V inlet: XT60 plug in the flange', 'Fuse F3, 15 A, behind the blue cap', 'Membrane vent M12, looks down', 'Two drains, in the rear corners')
def connections():
    p = Page(1920, 1200, ('#FFFFFF', '#FFFFFF')); V = {}
    for f, x, y, w, h, t in (('conn~out', 0, 0, 960, 700, 'Outside'), ('conn~in', 960, 0, 960, 700, 'Inside'), ('conn~under', 0, 700, 960, 500, 'Below')):
        b = Page(w, h, back(f)); p.im.paste(b.im, (x, y)); V[f] = paste(p, f, x, y, w, h)['q']; p.text(x + 36, y + 44, t, 36); t == 'Inside' and p.text(x + 36, y + 86, 'Rear plate off', 26, GREY, bold=False)
    p.line([(960, 0), (960, 1200)], 'white', 6, 0); p.line([(0, 700), (1920, 700)], 'white', 6, 0)
    def ball(q, n, dx, dy): c = (q[0] + dx, q[1] + dy); p.line([c, q], KIT, 3, 6); p.dot(q, KIT, 6); p.number(*c, n, 23)
    o, i, u = V['conn~out'], V['conn~in'], V['conn~under']
    for k, n, dx, dy in (('usb', 1, -150, 60), ('switch', 2, -112, 112), ('wifi', 3, -120, -50), ('cw', 4, 130, -110), ('xt60', 10, 150, 60)): ball(o[k], n, dx, dy)
    for k, n, dx, dy in (('usb', 1, 60, 100), ('switch', 2, -100, 100), ('cn2', 5, 210, -30), ('dc1', 6, 40, 160), ('mount', 7, -150, -60), ('ma', 8, 250, -40), ('mb', 8, -205, -62), ('pcb09', 9, -230, 40)): ball(i[k], n, dx, dy)
    for k, n, dx, dy in (('xt60', 10, -190, -50), ('f3', 11, 130, 90), ('vent', 12, -130, 70), ('d1', 13, -120, -30), ('d2', 13, -150, 0)): ball(u[k], n, dx, dy)
    for j, t in enumerate(LIST): p.number(1010, 732 + 33.5 * j, j + 1, 15.5); p.text(1044, 731 + 33.5 * j, t, 26, bold=False)
    p.text(990, 1170, '3D view, not built yet. Simple shapes for the connectors, wires drawn by hand.', 24, GREY, bold=False); p.save('connections', False)
def before_after():
    p = Page(1920, 1200, back('size~old'))
    for i, (w, t, u) in enumerate((('old', 'HEMY v2.0', '3D view. This mount has been built'), ('new', 'In the sealed body', '3D view, not built yet'))):
        J = paste(p, 'size~' + w, 960 * i, 130, 960, 1000); q = J['q']; b = J['sizes']['box']; s = [round(b[k + 3] - b[k]) for k in range(3)]
        dim(p, q['X0'], q['X1'], q['x0'], q['x1'], str(s[0]), -26, 34, 'rm'); dim(p, q['Y0'], q['Y1'], q['y0'], q['y1'], str(s[1]), 22, 36, 'lm'); dim(p, q['Z0'], q['Z1'], q['z0'], q['z1'], str(s[2]), 20, 0, 'lm'); p.text(960 * i + 60, 66, t, 46); p.text(960 * i + 60, 118, u, 30, GREY, bold=False)
    p.line([(960, 40), (960, 1110)], 'white', 4, 0); p.text(60, 1166, 'Same scale. Sizes of the box in mm, without saddle, foot, handle, connectors and door screws.', 28, INK, bold=False); p.save('before-after', False)
def joint():
    p = Page(1920, 1200, ('#FFFFFF', '#FFFFFF')); g, y, x1, x2 = 580, 250, 660, 1300
    def cut(f, x, y, k, clip, line=2.): J = json.load(open(IN + f + '.json')); p.cut(J, k, x, y, clip, line); p.flat(); q, h = {a: (x + k * b[0], y + k * b[1]) for a, b in J['points'].items()}, 'y' if f == 'rim' else 'x'; return lambda u, z: (q['o'][0] + (q[h][0] - q['o'][0]) * u / 100, q['o'][1] + (q['z'][1] - q['o'][1]) * z / 100)      # mm of the section -> page
    paste(p, 'dec', 40, 170, 560, 760); A = cut('dec', 40, 170, 1., ('r', 40, 170, 600, 930), 1.6); c = A(-58, 112.5); r = 12.5 * 560 / 84
    p.d.ellipse([(c[0] - r) * K, (c[1] - r) * K, (c[0] + r) * K, (c[1] + r) * K], outline=INK, width=3 * K); m = (x1 + g / 2, y + g / 2); e = np.subtract(m, c); l = math.hypot(*e); s = (g / 2 - r) / l; w = math.atan2(e[1], e[0])
    n = w - math.pi / 2 - math.asin(s); n = np.array((math.cos(n), math.sin(n))); p.line([tuple(c + n * r), tuple(m + n * g / 2)], INK, 2.4)      # the upper line that touches both circles
    p.flat(); paste(p, 'dec~zoom', x1, y, 1000, 1000, g / 1000, circle=True, edge=7); Z = cut('dec~zoom', x1, y, g / 1000, ('o', x1, y, x1 + g, y + g)); paste(p, 'rim', x2, y, 1000, 1000, g / 1000, circle=True, edge=7); G = cut('rim', x2, y, g / 1000, ('o', x2, y, x2 + g, y + g))
    title(p, 60, 66, 'Two joints, cut through', 'Red: seals. Blue: what turns or opens')
    for x, t, u in ((x1 + g / 2, 'DEC joint', 'The V-ring turns with the saddle'), (x2 + g / 2, 'Edge of a door', 'Cut through a screw')): p.text(x, 168, t, 38, INK, 'mm'); p.text(x, 212, u, 28, GREY, 'mm', False)
    for q, t, z, k in ((Z(-67.5, 109), 'SB-10', 28, INK), (Z(-67.5, 107.5), 'Saddle', 28, INK), (Z(-60.6, 114.3), 'V-ring', 25, 'white'), (Z(-49.9, 116.2), 'SB-02', 28, INK), (Z(-49.9, 114.7), 'DEC plate', 28, INK), (Z(-58.0, 101.0), 'Output ring', 22, INK), (G(39.6, 127.2), 'SB-03', 28, INK), (G(39.6, 125.7), 'Top plate', 28, INK), (G(42, 115.5), 'Inside', 30, GREY), (G(47.5, 130.6), 'Outside', 30, GREY)): p.text(*q, t, z, k, 'mm')
    d = G(54.75, 110.6); name(p, d[0] - 96, d[1], 'Door', d, 'SB-05', size=28)
    def mark(q, n, dx, dy): o = (q[0] + dx, q[1] + dy); p.line([o, q], KIT, 3, 6); p.dot(q, KIT, 5); p.number(*o, n, 21)
    mark(Z(-54.15, 116.0), 1, 24, -92); mark(Z(-62.5, 101.3), 2, -86, 22); mark(Z(-53.3, 107.0), 3, 46, 84)
    mark(G(52.8, 121.9), 4, -92, 62); mark(G(52.0, 120.0), 5, -70, 128); mark(G(47.0, 125.6), 6, -118, 60)
    for x, L in ((x1, ('The lip rubs on the smooth face of SB-02', 'Sealant between the saddle and the output ring', 'Long screw from inside, sealant on its tip')), (x2, ('O-ring 2 mm thick, squeezed by 25 %', 'Metal on metal on both sides of the groove', 'Blind thread, outside the seal'))):
        for j, t in enumerate(L): n = j + 1 + (3 if x == x2 else 0); p.number(x + 18, 912 + 56 * j, n, 19); p.text(x + 50, 911 + 56 * j, t, 27, bold=False)
    p.text(40, 968, 'DEC joint, cut through its axis', 27, GREY, bold=False); p.save('joint')
SCENES = {'closed': closed, 'open': open_, 'exploded': exploded, 'connections': connections, 'joint': joint, 'before-after': before_after}
if __name__ == '__main__':
    for k in sys.argv[3:] or SCENES: SCENES[k]()
