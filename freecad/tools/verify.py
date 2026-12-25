"""Compare a saved part with the published STEP file. FILE=<fcstd> freecadcmd verify.py"""
import sys, os
if not os.environ.get('VERIFY_DONE'):
    os.environ['VERIFY_DONE']='1'; sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
    import FreeCAD as App, build as B, codes
    f=os.environ['FILE']; n=codes.anglais('parts/mount/'+os.path.basename(f)); d=App.openDocument(f); b=next(o for o in d.Objects if o.TypeId=='PartDesign::Body'); sk=[o for o in d.Objects if o.TypeId.startswith('Sketcher')]
    err=[o.Label for o in d.Objects if 'Invalid' in o.State or 'Error' in o.State]; free=[o.Label for o in sk if o.solve() or o.DoF]
    feats=[o for o in d.Objects if o.TypeId.startswith('PartDesign::') and o is not b]; r=B.compare(b,os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/mount/step/HEMY2 - %s.step'%n,100 if n=='Lateral B' else 0)
    print(f'FINAL {n:28} valide {b.Shape.isValid()} erreurs {err} esquisses {len(sk)} libres {free} fonctions {len(feats)} faces {r["faces"]} vol {r["volume"]}/{r["volume_step"]} exces {r["exces"]} manque {r["manque"]} bbox {r["encombrement_ecart"]}',flush=True); os._exit(0)
