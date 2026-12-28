"""Writes the nine sets of freecad/parts/bought/Observing set.FCStd (tripod, telescope and its equipment) as STEP files, with the colour, the volume and the centre of every solid. Run with freecadcmd:
OUT=<folder> ../../freecad/tools/fc.sh $PWD/fc_observing.py      then observing.py"""
import os, sys, json
if not os.environ.get('OBSDONE'):
    os.environ['OBSDONE']='1'; sys.path.insert(0,os.environ['HEMY_OUTILS']); import monture as m, FreeCAD as App
    LIB='parts/bought/Observing set'; OUT=os.path.join(os.environ['OUT'],'Observing set'); os.makedirs(OUT,exist_ok=True); D=App.openDocument(m.RACINE+LIB+'.FCStd',True); C=json.load(open(m.ICI+'/json/couleurs/'+LIB.replace('/','__')+'.json'))
    for o in D.Objects:
        s=o.Shape; Z=s.Solids; K=C[o.Name]; L=[]; ok=len(K)==len(Z) and all(len(z.Faces)==k[0] for z,k in zip(Z,K)) and o.Placement.isIdentity() and s.Placement.isIdentity()
        for z,k in zip(Z,K): g=z.CenterOfMass; L.append(dict(volume=z.Volume,com=[g.x,g.y,g.z],color=k[1],valid=bool(z.isValid())))
        p=os.path.join(OUT,m.codes.simple(o.Label)); s.exportStep(p+'.step'); json.dump(dict(key=o.Name,file=LIB,object=o.Name,label=o.Label,note=o.Label2,solids=L),open(p+'.json','w'),ensure_ascii=False)
        print('OBS' if ok else 'OBS BAD: colours or place',o.Name,'|',o.Label,'|',len(Z),'solids',sum(not q['valid'] for q in L),'not valid',round(s.Volume,1),'mm3',flush=True)
    print('OBS end',flush=True); sys.stdout.flush(); os._exit(0)
