import sys,pickle; from cab import *; k,h=sys.argv[1:]; F=pickle.load(open(S+f'F{k}.pkl','rb')); s=Scene(h,sans=('C17 Antenne','Fils du frein','C15 Frein SWB-003 #16','Connecteur JST')+(('Fils',) if k in('k_p','k_b','k_bm') else ()))
if h=='v20':
    import io,contextlib
    with contextlib.redirect_stdout(io.StringIO()): from v20 import scene; s=scene('v20',('C17 Antenne',))
st={'C15 Frein SWB-003 #16','C15 Frein SWB-003 #18'}; bad=np.array([any(n.endswith(x) for x in st) for n in s.N]); m=~bad[s.K]; s.Q,s.K=s.Q[m],s.K[m]; s.t=cKDTree(s.Q)
for f in F:
    if f.nom=='frein': f.ign=tuple(t for t in f.ign if t!='S04')
finit(s,F); pickle.dump(F,open(S+f'G{k}.pkl','wb'))
