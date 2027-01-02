"""meshes of the Polar Base for the guide: names = labels of the build123d model. base_mesh.py [lat]"""
import sys, collections
sys.path.insert(0, 'HEMY_REPO/polar-base/cad')
import numpy as np, build123d as bd, model as m, motors as k, electronics_box as e, hood as h, sensors as o
lat = float(sys.argv[1]) if len(sys.argv) > 1 else 48.
P, T, K, N, C, np0 = [], [], [], [], [], 0
def items():
    for f in (m.assembly(lat, 0), k.assembly(lat, 0), e.assembly(lat, 0), h.assembly(lat, 0), o.assembly(lat, 0)):
        for x in f: yield x[0]
    for q, n in e.bought():
        if n in ('neck of the main switch', 'USB plug'): continue
        q = e.place() * q; own = {'solder under the board', 'USB-C socket', 'green socket', 'heat sink', 'pin rows', 'three-pin sockets', 'three capacitors', 'pins and jumpers'}
        q.label = 'PL-E01 ERB board' if n == 'ERB board' or n in own else 'PL-E02 Main switch' if 'switch' in n else 'Box: ' + n
        q.color = bd.Color({'ERB board': '#0d4028', 'heat sink': '#80858c', 'green socket': '#1a8c40', 'green plug': '#1a8c40', 'USB-C socket': '#c0c0c2', 'pin rows': '#1f1f21', 'three-pin sockets': '#edebdb', 'three capacitors': '#b3b3b8', 'pins and jumpers': '#1f1f21'}.get(n, '#9aa0a6')); yield q
for g, s in enumerate(items()):
    sol = s.solids() or [s]; col = [(tuple(s.color)[:3] if s.color else (-1, -1, -1))]
    for i, q in enumerate(sol):
        try: v, t = q.tessellate(.05, .25)
        except Exception as x: print('no mesh', s.label, x); continue
        P.append(np.array([tuple(a) for a in v], 'f4')); T.append(np.array(t, 'i4') + np0); np0 += len(v); K.append(np.full(len(t), len(N))); N.append(f'{s.label}|{g}|{i}'); c = q.color or s.color; C.append(tuple(c)[:3] if c else (-1, -1, -1))
np.savez(sys.argv[2] if len(sys.argv) > 2 else 'HEMY_WORK/guide/base.npz', P=np.concatenate(P), T=np.concatenate(T), K=np.concatenate(K), N=np.array(N), C=np.array(C, 'f4'))
print(len(N), sum(map(len, T))); print('\n'.join(sorted(set(n.split('|')[0] for n in N))))
