"""Tests the table "Réglages" of a mount with the base (HAUT=base|tout): every value of latitude and azimuth must give the poses of monture.pose24, the mount must follow, and AD must still turn. Run with freecadcmd."""
import os,sys,math,traceback
if not os.environ.get('R24DONE'):
    os.environ['R24DONE']='1'; sys.stdout.reconfigure(encoding='utf-8'); sys.dont_write_bytecode=True
    O=os.environ.get('HEMY_OUTILS') or os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,O); import monture as m, FreeCAD as App
    sys.path.append(App.getHomePath()+'Mod/Assembly'); import JointObject
    V=App.Vector; mat=lambda r:App.Placement(App.Matrix(*[x for l in r for x in l],0,0,0,1)); h=os.environ['HAUT']
    try:
        App.ParamGet('User parameter:BaseApp/Preferences/Document').SetBool('NoPartialLoading',True); d=App.openDocument(m.RACINE+m.HAUT[h][0]+'.FCStd',True); asm=d.getObject('Assemblage'); R=d.getObject('Reglages'); G=[k for k,_ in m.HAUT[h][2]]; ob={k:d.getObject('SE_'+k) for k in G}
        def pl(k): b=ob[k].getParentGeoFeatureGroup(); return ob[k].Placement if b is None or b==asm else b.Placement*ob[k].Placement   # a sub-assembly in a block moves with it
        ec=lambda A,B:(A.Base-B.Base).Length+math.degrees(min((A.inverse()*B).Rotation.Angle,2*math.pi-(A.inverse()*B).Rotation.Angle)); P0=m.pose24(48,0); nom={k:mat(m.inv(P0[k] if k in P0 else P0['monture']))*pl(k) for k in G}
        for lat,az in((48,0),(20,0),(65,0),(35,-8),(55,8),(15,-20),(80,20),(48,0)):
            R.Latitude=lat; R.Azimut=az; d.recompute(); r=asm.solve(); d.recompute(); la,a=min(max(lat,19.7),65.3),min(max(az,-8.29),8.29); P=m.pose24(la,a); e=max((ec(pl(k),mat(P[k] if k in P else P['monture'])*nom[k]),k) for k in G if k not in('b6','b3v','bk2'))
            print(f'demandé {lat} / {az} | obtenu {R.lat.Value:.2f} / {R.az.Value:.2f} | volants {R.tours_altitude:.3f} et {R.tours_azimut:.3f} tours | solve {r} | plus grand écart {e[0]:.1e} ({e[1]})')
        if h=='tout':
            for lat,az,ad,dec in((48,0,40,0),(20,8,-105,90),(65,-8,90,-120),(35,3,200,30),(48,0,0,0)):
                R.Latitude=lat; R.Azimut=az; R.AD=ad; R.DEC=dec; d.recompute(); r=asm.solve(); d.recompute(); F=m.pose24(lat,az)['monture']; A=m.mul(F,m.autour((0,0,0),(0,0,1),min(max(ad,-105),90))); D=m.mul(A,m.autour((0,0,70),(1,0,0),dec)); H=dict(m.HAUT[h][2])
                e=max((ec(pl(k),mat(F if k=='pied24' else D if H[k]=='DEC' else A)),k) for k in G if k[0]!='b' or k=='butyle'); print(f'lat {lat} az {az} AD {ad} DEC {dec} | solve {r} | monture, plus grand écart {e[0]:.1e} ({e[1]})')
    except Exception: traceback.print_exc(file=sys.stdout)
