"""PLAN='v20:A01,A02' gui.sh fais.py : makes these drawings (macro for a FreeCAD window)"""
import sys, os, traceback, time
ICI=os.environ['HEMY_PLANS']; sys.path.insert(0,ICI); sys.dont_write_bytecode=True
from PySide import QtCore
J=open(os.environ['JOURNAL'],'w',encoding='utf-8')
def go():
    import FreeCAD as A
    for lot in os.environ['PLAN'].split(';'):
        m,l=lot.split(':'); 
        try: M=__import__(m)
        except BaseException: print('ERREUR',m,traceback.format_exc()[-1500:],file=J,flush=True); continue
        for r in (list(M.P) if l=='*' else l.split(',')):
            t=time.time()
            try:
                if os.environ.get('PROFIL'):
                    import cProfile,pstats,io; z=cProfile.Profile(); z.enable(); p=M.plan(r); L=p.fin(); z.disable(); b=io.StringIO(); pstats.Stats(z,stream=b).sort_stats('tottime').print_stats(14); print(b.getvalue()[:3500],file=J,flush=True)
                else: p=M.plan(r); L=p.fin()
                print('FAIT',r,p.out,'|'.join(L),'%.0f s'%(time.time()-t),'propre' if not p.pb else f'{len(p.pb)} remarques',file=J,flush=True)
                for q in p.pb: print('   ',r,q,file=J,flush=True)
            except BaseException: print('ERREUR',r,traceback.format_exc()[-1500:],file=J,flush=True)
            if lot==os.environ['PLAN'].split(';')[-1] and r==(list(M.P) if l=='*' else l.split(','))[-1]: J.close(); os._exit(0)      # FreeCAD can hang for minutes when it closes a big drawing
            for d in list(A.listDocuments()):
                try: A.closeDocument(d)
                except BaseException: pass
    J.close(); os._exit(0)
QtCore.QTimer.singleShot(1200,go)
