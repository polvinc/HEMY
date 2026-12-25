"""Every solid of a mount file that has the base (HAUT=base|tout), against the STEP groups of the base placed with poses.json at 48 degrees. Run with freecadcmd (HEMY_BASE, see base_commerce.py)."""
import os,sys,json,traceback
if not os.environ.get('P24DONE'):
    os.environ['P24DONE']='1'; sys.stdout.reconfigure(encoding='utf-8'); sys.dont_write_bytecode=True
    O=os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,O); import monture as m, Part, Import, FreeCAD as App
    try:
        SRC=os.environ.get('HEMY_BASE',O+'/../../.claude/worktrees/v2.4-altaz-base/wip-v2.4/pour-freecad')+'/'; h=os.environ['HAUT']
        App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True); d=App.openDocument(m.RACINE+m.HAUT[h][0]+'.FCStd',True); asm=d.getObject('Assemblage'); R=[]
        def va(o,ch):
            t=o.getLinkedObject(True)
            if o.TypeId=='Assembly::AssemblyLink' or t.TypeId=='App::Part':
                for c in (o if o.TypeId=='Assembly::AssemblyLink' else t).Group:
                    if hasattr(c,'Placement') and c.TypeId!='App::Origin': va(c,ch+c.Name+'.')
            else: R.extend((o.Label,x.Volume,x.CenterOfMass,x.optimalBoundingBox(False,False)) for x in Part.getShape(asm,ch,needSubElement=False).Solids)
        for o in asm.Group:
            if o.Name.startswith('SE_b') and o.Name!='SE_butyle': va(o,o.Name+'.')
        G=next(q for q in json.load(open(SRC+'poses.json'))['poses'] if q['latitude']==48 and q['azimut']==0)['matrices']; pire=0; n=0; loin=[]; pris=set()
        for f in sorted(os.listdir(SRC+'groupes, avec moteurs')):
            g=App.newDocument('g'); Import.insert(SRC+'groupes, avec moteurs/'+f,g.Name); P=App.Placement(App.Matrix(*[x for l in G[f[:-5]] for x in l],0,0,0,1))
            for o in g.Objects:
                if o.TypeId!='Part::Feature' or o.Shape.isNull(): continue
                s=o.Shape.copy(); s.Placement=P*o.getGlobalPlacement(); c=s.CenterOfMass; b=s.optimalBoundingBox(False,False); k=min((i for i in range(len(R)) if i not in pris and abs(R[i][1]-s.Volume)<max(.05,2e-3*s.Volume)),key=lambda i:(R[i][2]-c).Length,default=None)
                if k is None: loin.append((o.Label,None)); continue
                e=max((R[k][2]-c).Length,max(abs(getattr(R[k][3],q)-getattr(b,q)) for q in('XMin','XMax','YMin','YMax','ZMin','ZMax')))
                if e<.02: pris.add(k); n+=1; pire=max(pire,e)
                else: loin.append((o.Label,round(e,3)))
            App.closeDocument(g.Name)
        print(h,'solides de la base retrouvés',n,'écart max',f'{pire:.4f} mm | non retrouvés',loin,'| en trop',[R[i][0] for i in range(len(R)) if i not in pris])
    except Exception: traceback.print_exc(file=sys.stdout)
