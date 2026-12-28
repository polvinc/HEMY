"""Step 2 of make.sh, in Blender without a window: one scene = one picture without labels, and a small .json with the points of the labels in pixels.
  OUT=<folder> [Q=.5 (size)] [SPP=24] Blender -b -P scenes.py -- closed open exploded connections joint before-after
Materials, lights, camera and sections: ../weather-pictures/scenes.py. Axes of the mount: RA = Z, DEC = X at z = 70, saddle at -X, rear plate at +X."""
import importlib.util, json, math, os, re, sys
import numpy as np
_f = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'weather-pictures', 'scenes.py'); _s = importlib.util.spec_from_file_location('weather_scenes', _f); sys.dont_write_bytecode = True; ws = importlib.util.module_from_spec(_s); _s.loader.exec_module(ws)
globals().update({k: v for k, v in vars(ws).items() if not k.startswith('__')})      # studio, light, camera, put, mesh, seen, pixel, section...
SIZE = json.load(open(OUT + 'sizes.json'))
# ---- materials: the new metal parts in natural aluminium, matte; 3D prints sand, as in the FreeCAD file; seals red; connectors black, XT60 family yellow; fuses in the colour of their value
NAT = ('natural anodised', (.80, .82, .84), .85, .45); SEAL = ('seal red', (.85, .12, .10), 0., .5); POLY = ('window', (.93, .93, .91), 0., .45); MOVE = ('blue grey', (.42, .50, .62), .5, .45); MOTOR = ('motor', (.12, .12, .13), .2, .5); PCB = ('board', (.10, .34, .22), .1, .5); STAY = ('stays, grey', (.40, .43, .47), .2, .5); DARK = ('stays, dark grey', (.22, .24, .27), .2, .5)
RED_W = ('red wire', (.80, .10, .08), 0., .5); BLACK_W = ('black wire', (.05, .05, .06), 0., .5); GREY_W = ('grey cable', (.35, .37, .40), 0., .5); LED = ('led', (.15, .55, .95), 0., .3, 0., 2.)
PRINT = ('3D print', (.80, .70, .52), 0., .6); YELLOW = ('yellow connector', (.95, .76, .12), 0., .45); CAP = ('blue cap', (.10, .30, .80), 0., .5); SHEET = ('clear sheet', (.90, .93, .95), 0., .3); FUSE = dict(f1=('fuse 10 A', (.80, .10, .10), 0., .35), f2=('fuse 5 A', (.72, .52, .32), 0., .35), f3=('fuse 15 A', (.12, .35, .85), 0., .35))
def body(i):
    """colours of the picture for one part"""
    k = i['key']
    if re.search('O-ring|V-ring|Sealing washer|Silicone', k): return SEAL
    if re.search('connector|Bent plug|MOUNT plug|Vent', k): return BLACK
    if k == 'SB-09': return POLY
    if k == 'SB-16': return CAP
    if re.match('SB-1[3-8]', k) or k in ('passe', 'tiroir', 'tiroir_c'): return PRINT
    if k == 'SB Insulating sheet': return SHEET
    if k in ('xt60', 'fiche', 'mr30', 'xt30'): return YELLOW
    if k in FUSE: return FUSE[k]
    if k in ('cfus', 'cf3', 'c12v', 'cusb'): return PCB
    if k == 'pcb09': return ('adapter', (.30, .62, .42), .1, .5)      # lighter: it stands in front of the main board
    if k == 'arret': return NAT
    if re.match(r'SB[-_][A\d]', k): return NAT
    if k.startswith('SB'): return STEEL
    if k == 'pcb01': return PCB
    if k in ('A07', 'A08', 'A12'): return MOVE
    if k in ('moteur', 'frein') or 'courroie' in k: return MOTOR
    if re.match(r'c1\d$', k) or k == 'sma': return BRASS
    return real(i)
def quiet(i):
    """what stays from the mount v2.0 in grey, so that the new parts stand out"""
    if i['key'].startswith('SB') or i['se'] in ('sb_inlet', 'sb_power', 'sb_saddle'): return body(i)      # the kits too: they are not in the mount v2.0
    return DARK if re.match(r's\d|c\d|moteur|frein|courroie|molette|wifi|sma|pcb|gps', i['key']) else STAY
def sockets(i):
    """the two small boards of the drawer: green board, one yellow XT60, two black jacks, steel USB-C"""
    k = i['key']
    if k + '*' not in _me:
        d = np.load(OUT + f'mesh/{k}.npz'); c = d['v'][d['t']].mean(1); g = (c[:, 2] < 7.2) & (c[:, 1] > -46) if k == 'c12v' else c[:, 2] < 20.05; _me[k + '*'] = build(k, d['v'], d['t'], [mat(*PCB), mat(*(YELLOW if k == 'c12v' else STEEL)), mat(*BLACK)], np.where(g, 0, np.where((k == 'c12v') & (c[:, 0] > XT_END), 2, 1)))
    return _me[k + '*']
def place(root, paint=body, move=lambda i: None, which='new', without=lambda i: False):
    """every part at its place. move(item) = displacement in mm or a matrix, None = not moved"""
    L = []
    for i in ITEMS:
        if i['of'] != which or i['key'].startswith('20:') or without(i): continue
        d = move(i); d = d if d is None or isinstance(d, Matrix) else T(*d); o = put(sockets(i) if i['key'] in ('c12v', 'cusb') else mesh(i['key'], paint(i)), root, (d or Matrix()) @ M4(i['M']), i['label']); L.append(o)
    if 'clear sheet' in bpy.data.materials: bpy.data.materials['clear sheet'].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .3
    return L
at = lambda i: [r[3] for r in i['M']]
XT_END = -6.      # the XT60 of the drawer is on this side of it, in the axes of the board
REAR = lambda i: i['key'] in ('SB-04', 'pcb01', 'sma', 'wifi') or i['se'] in ('sb_conn', 'sm_usb')      # all that comes with the rear plate
def ring_screw(i): return 0 if i['se'] != 'sb_ring' or i['key'] != 'SB Screw M4x12' else 1 if at(i)[0] > 0 else -1      # +1 = in the rear plate, -1 = in the DEC plate
lamp = lambda root: primitive('rod', (78, 26, 26), (78.5, 26, 26), 7.4, spec=LED, parent=root)      # light of the push button
def lamps(c=(15, 0, 65), left=0, k=1.):
    light('AREA', (500, -600, 900), 500, 260 * k, at=c); light('AREA', (700, 700, 300), 600, 150 * k, at=c); light('AREA', (-700, 300, 500), 600, 130 * k, at=c)
    if left: light('AREA', (-900, -500, 300), 600, left * k, at=c)

def closed():
    root = studio(1920, 1200, spp=96); place(root); lamp(root); lamps(); ground(-49.5); camera((12, 0, 60), 38, 20, 1500, lens=118, shift=(.175, 0))
    shoot('closed', seen({'rear': 'SB-04', 'door': 'SB-05', 'handle': 'SB Handle', 'gps': 'SB-09', 'wifi': 'C19', 'top': 'SB-03', 'flange': 'SB-11'}, 5) | dict(usb=pixel((87, -20, 25)), xt=pixel((0, 45, -19.7)), cw=pixel((76, 36, 92.5)), switch=pixel((79, 26, 26))))
    root = studio(700, 700, spp=96); place(root); lamps(left=160); ground(-49.5); camera((-4, 0, 60), 214, 18, 1500, lens=205)
    shoot('closed~saddle', seen({'saddle': 'SB-10', 'vring': 'SB V-ring V-80A DEC'}, 3) | dict(xt=pixel((-73, -50, 52)), jack=pixel((-73, -50, 80)), usb=pixel((-83, -49, 70)), cap=pixel((-45, -10.7, -22))))
def open_():
    root = studio(1920, 1200, spp=96); swing = T(112, 6, 0) @ R(80, (0, 0, 1), (70, 0, 0)); off = T(-66, -34, 0) @ R(-152, (0, 0, 1), (-54, -54, 0))
    def move(i): return swing if REAR(i) else off if i['se'] == 'sb_door_m' and 'Screw' not in i['key'] else None
    # the screws of the plates that are off are not drawn: six in the ring, four of the other door, sixteen of this one
    place(root, move=move, without=lambda i: ring_screw(i) > 0 or (i['se'] == 'sb_door_m' and 'Screw' in i['key']) or (i['se'] == 'sb_door_p' and 'Screw' in i['key'] and at(i)[0] > 70))
    lamps(); light('AREA', (100, -900, 200), 500, 170, at=(20, 0, 65)); ground(-49.5); camera((-8, -14, 56), -62, 15, 1500, lens=97); w = swing.to_4x4()
    shoot('open', seen({'door': 'SB-05 Door, side -Y', 'oring': 'SB O-ring 140 x 2 - door -Y', 'motor': 'C07 RA', 'dec': 'C06 DEC reducer, body', 'pcb': 'PCB01', 'rear': 'SB-04', 'brake': 'C15', 'handle': 'SB Handle', 'ra': 'C06 RA reducer, body'}, 5) | dict(f1=pixel((10, -49.3, 106)), f2=pixel((28, -49.3, 106)), plug=pixel((-5, -45, 78)), mount=pixel((50, 35, 74)), usb=pixel(tuple(w @ V((50, -20, 25)))), sw=pixel(tuple(w @ V((51, 26, 26)))), post=pixel(tuple(w @ V((64, 30, 80))))))
def exploded():
    root = studio(1920, 1200, back=TECH, sky=.8, exposure=.45)
    def move(i):
        k, se = i['key'], i['se']; s = 'Screw' in k or 'asher' in k
        if se == 'sb_door_m': return (0, -170 - (22 if s else -34 if 'O-ring' in k else 0), 0)
        if se == 'sb_door_p': return (0, 170 + (22 if s else -34 if 'O-ring' in k else 0), 0)
        if REAR(i): return (165, 0, 0)
        if ring_screw(i): return (192, 0, 0) if ring_screw(i) > 0 else (-124, 0, 0)
        if se == 'sb_top': return (0, 0, {'SB-09': 182, 'SB O-ring 38 x 2': 156, 'SB Handle 96': 142, 'SB Screw M3x8': 200, 'SB Washer M3': 200}.get(k, 104))
        if k == 'SB-03' or k in ('gps', 'B03'): return (0, 0, 128)
        if i['role'] == 'DEC': return (-104, 0, 0) if k == 'red_sortie' else (-190, 0, 0) if 'V-ring' in k else (-262, 0, 0)
        if i['role'] == 'ground': return (0, 0, -48) if k == 'red_sortie' else (0, 0, -122) if 'V-ring' in k else (0, 0, -168)
        if se == 'sb_power' and k not in ('mr30', 'xt30', 'SB MOUNT plug'): return (0, 0, 76)
        if re.search('Vent|Drain', k): return (0, 0, -61)
        if k == 'SB_A02' or se == 'sm_dec' or (k == 'SB Screw M3x35 cut to 32' and at(i)[2] > 60): return (-104, 0, 0)
        return (0, 0, -48)
    place(root, quiet, move); softbox(); camera((-25, -28, 52), -50, 24, 4000, ortho=880)
    q = seen({'SB-01': 'SB-01', 'SB-02': 'SB-02', 'SB-03': 'SB-03', 'SB-04': 'SB-04', 'SB-05m': 'SB-05 Door, side -Y', 'SB-05p': 'SB-05 Door, side \\+Y', 'SB-09': 'SB-09', 'SB-10': 'SB-10', 'SB-11': 'SB-11', 'handle': 'SB Handle', 'vdec': 'SB V-ring V-80A DEC', 'vra': 'SB V-ring V-80A RA', 'om': 'SB O-ring 140 x 2 - door -Y', 'op': 'SB O-ring 140 x 2 - door \\+Y', 'ogps': 'SB O-ring 38', 'vent': 'SB Vent', 'drain': 'SB Drain', 'usb': 'SB USB-C', 'fuses': 'PW Fuse board', 'drawer': 'SD-05', 'cap': 'SB-16', 'xt': 'PW XT60 plug', 'tube': 'SB-18', 'sw': 'SB Power', 'dec': 'C07 DEC motor', 'ra': 'C07 RA motor'}, 4); shoot('exploded', q)
def connections():
    root = studio(960, 700, spp=96); place(root); lamp(root); lamps(); ground(-49.5); camera((20, 0, 54), 24, 9, 1500, lens=168)
    shoot('conn~out', {k: pixel(p) for k, p in {'usb': (87, -20, 25), 'switch': (79, 26, 26), 'wifi': (88, -34, 122), 'cw': (76, 36, 92.5), 'xt60': (0, 45, -19.7)}.items()})
    root = studio(960, 700, spp=96); place(root, without=lambda i: not REAR(i)); lamps((70, 0, 65)); light('AREA', (-700, -200, 300), 500, 190, at=(70, 0, 65)); light('AREA', (-600, 400, -100), 500, 60, at=(70, 0, 65))
    # wires drawn by hand, to show what goes where: half of the plug MOUNT (the other half hangs from the fuse board, which stays in the body), + through the push button, - straight to the bent plug, USB
    primitive('box', (47, 35, 62, 57, 45, 74), spec=BLACK, parent=root)
    wire([(50, 38, 63), (48, 38, 52), (44, 36, 40), (44, 30, 30), (51, 28, 28)], 2., RED_W, root); wire([(51, 23, 24), (42, 20, 22), (40, 14, 26), (48, 12, 33), (60, 11, 36.5)], 2., RED_W, root); wire([(54, 42, 63), (50, 43, 50), (44, 34, 44), (46, 22, 38), (52, 17, 34), (60, 15, 36.5)], 2., BLACK_W, root); wire([(50, -20, 25), (40, -20, 24), (36, -28, 30), (46, -30, 42), (56, -24, 46), (61, -20, 46)], 3.4, GREY_W, root)
    camera((66, 0, 61), 203, 16, 1500, lens=258, shift=(-.05, 0)); shoot('conn~in', {k: pixel(p) for k, p in {'usb': (50, -20, 25), 'switch': (51, 26, 26), 'cn2': (61, -20, 48), 'dc1': (55, 12.5, 42), 'mount': (47, 40, 68), 'ma': (57, -14, 106), 'mb': (57, 13, 110.3), 'pcb09': (53.3, 5, 104.5)}.items()})
    root = studio(960, 500, spp=96); place(root); lamp(root); lamps(); light('AREA', (100, 500, -700), 700, 190, at=(0, 0, 0)); camera((4, 4, -12), 122, -56, 1500, lens=214, shift=(-.012, 0))
    shoot('conn~under', {k: pixel(p) for k, p in {'xt60': (-2, 37, -24.3), 'f3': (-42, -4, -31.6), 'vent': (56, 20, -6), 'd1': (60.5, 37, -5), 'd2': (60.5, -37, -5)}.items()} | {'t_' + k: v for k, v in seen({'d1': 'SB Drain', 'vent': 'SB Vent', 'cap': 'SB-16', 'xt': 'PW XT60 plug'}, 3).items()})
def paint_cut(i):
    k = i['key']
    if re.search('O-ring|V-ring|Sealing|Silicone', k): return C_('seal', '#F0A39C', '#D8342A')
    if k in ('SB-05', 'SB-10', 'SB-11', 'SB-18', 'tiroir', 'tiroir_c'): return C_('opens or turns', '#C6D6EA', '#7FA3CC')
    if k == 'SB_A02' or k.startswith('SB-0'): return C_('ring', '#D3D9E0', '#A9B4C2')
    if k.startswith('SB Screw'): return C_('screw', '#8E98A5', '#5F6B7A')
    if k == 'red_sortie': return C_('output ring', '#F3E3B8', '#D9B85C')
    if k in ('A10', 'molette', 'c22'): return C_('clamp', '#DDE2E8', '#C9D0D8')
    return C_('inside', '#DFE3E8', '#CBD1D9')
def joint():
    P = dict(o=(0, 0, 0), x=(100, 0, 0), y=(0, 100, 0), z=(0, 0, 100))
    section('dec', 560, 760, (-38, 0, 78), 84, paint_cut, P); section('dec~zoom', 1000, 1000, (-58.0, 0, 112.5), 25, paint_cut, P); section('rim', 1000, 1000, (24.5, 47.6, 119.4), 25, paint_cut, dict(P, o=(24.5, 0, 0), y=(24.5, 100, 0), z=(24.5, 0, 100)))
def before_after():
    for w, shift in (('old', 0), ('new', 0)):
        x0, y0, z0, x1, y1, z1 = SIZE[w]['box']; root = studio(960, 1000, back=TECH, sky=.8, exposure=.35 if w == 'old' else .15, spp=96); place(root, real if w == 'old' else body, which=w); softbox()
        if w == 'new': lamp(root)
        camera((-9 if w == 'old' else 3, 0, 62), -42, 22, 4000, ortho=270)      # 270 mm on 960 pixels for both
        g = 16; shoot('size~' + w, {k: pixel(p) for k, p in dict(x0=(x0, y0, z0), x1=(x1, y0, z0), y0=(x1, y0, z0), y1=(x1, y1, z0), z0=(x1, y1, z0), z1=(x1, y1, z1), X0=(x0, y0 - g, z0), X1=(x1, y0 - g, z0), Y0=(x1 + g, y0, z0), Y1=(x1 + g, y1, z0), Z0=(x1, y1 + g, z0), Z1=(x1, y1 + g, z1)).items()}, dict(sizes=SIZE[w]))
SCENES = {'closed': closed, 'open': open_, 'exploded': exploded, 'connections': connections, 'joint': joint, 'before-after': before_after}
for s in sys.argv[sys.argv.index('--') + 1:]: SCENES[s]()
