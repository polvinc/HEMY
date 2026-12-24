"""Robustness of a saved part: full recompute, then each main dimension changed and put back. FILE=<fcstd> [VARS=a,b] freecadcmd check.py"""
import sys, os, time
if not os.environ.get('CHECK_DONE'):
    os.environ['CHECK_DONE']='1'; sys.stdout.reconfigure(encoding='utf-8'); t=time.time()
    import FreeCAD as App
    f=os.environ['FILE']; n=os.path.basename(f)[8:-6]; d=App.openDocument(f); b=next(o for o in d.Objects if o.TypeId=='PartDesign::Body'); v=d.getObject('Cotes'); limit=float(os.environ.get('LIMIT','50'))
    sig=lambda:(round(b.Shape.Volume,2),round(b.Shape.Area,2),len(b.Shape.Faces),round(sum(b.Shape.Solids[0].MatrixOfInertia.A)/1e3,1) if b.Shape.Solids else 0)
    bad=lambda:[f'{o.Label}: {o.getStatusString()}' for o in d.Objects if 'Invalid' in o.State or 'Error' in o.State]
    s0=sig(); L=[o for o in d.Objects if o.TypeId.startswith('Sketcher')]; ddl=[(o.Label,o.DoF) for o in L if o.solve() or o.DoF]
    for o in d.Objects: o.touch()
    d.recompute(); print(f'{n} | recalcul complet','ok' if sig()==s0 and not bad() else f'ECHEC {sig()} {s0} {bad()}','| esquisses',len(L),'non contraintes',ddl)
    for p in (os.environ.get('VARS') or ','.join(v.PropertiesList)).split(','):
        if v.getGroupOfProperty(p) not in('Cotes principales','Denture GT2','Cotes') or not isinstance(getattr(v,p),(int,App.Units.Quantity)) or p in('rayon_primitif','rayon_exterieur'): continue
        if time.time()-t>limit: print(f'{n} | {p} : non testé (temps)'); continue
        x=getattr(v,p); x=x if isinstance(x,int) else x.Value; new=x+2 if isinstance(x,int) else round(x+max(.05,min(1.,x*.02)),3)
        setattr(v,p,new); d.recompute(); e=bad(); s=sig(); ok=not e and b.Shape.isValid() and len(b.Shape.Solids)==1 and s!=s0
        setattr(v,p,x); d.recompute(); back=sig()==s0 and not bad(); print(f'{n} | {p} {x:g} -> {new:g} :','ok' if ok else f'ECHEC {e[:3]} {s}','| retour','ok' if back else f'ECHEC {sig()} {bad()[:2]}')
    print(f'{n} | {time.time()-t:.0f} s',flush=True); os._exit(0)
