"""final clearances: every exported wire against the parts, the moving parts and all the other wires"""
import json,sys,io,contextlib; from cab import *; from scipy.interpolate import CubicSpline
h=sys.argv[1]; D=json.load(open(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/json/cables.json'))['parts/cables/Cables '+('v2.0' if h=='v20' else 'with the kits')]
if h=='v20':
    with contextlib.redirect_stdout(io.StringIO()): from v20 import scene; s=scene('v20',('C17 Antenne',))
else: s=Scene(h,sans=('C17 Antenne','rake wires'))
bad=np.array([n.endswith(('C15 Brake SWB-003 #16','C15 Brake SWB-003 #18')) for n in s.N]); m=~bad[s.K]; s.Q,s.K=s.Q[m],s.K[m]; s.t=cKDTree(s.Q); W=[]
for c in D:
    for w in c.get('fils',[]): P=np.array(w['points']); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; W.append((c['cle'],w['nom'],CubicSpline(t,P)(np.linspace(0,t[-1],int(t[-1]/.25))),w['d']/2))
n=0; mob={}
for a,(c,l,Q,r) in enumerate(W):
    d,i=s.t.query(Q); k0=min(20,len(Q)//4); k=slice(k0,len(Q)-k0); j=int(np.argmin(d[k]))+k0; g=d[j]-r; dm=s.tm.query(Q)[0].min()-r; mob[l]=round(float(dm),1); n+=1
    if g<0.05: print(f'{h} {l:42s} clearance {g:5.2f} {tuple(int(x) for x in Q[j])} {s.N[s.K[i[j]]].split("|")[-1]}')
    for c2,l2,Q2,r2 in W[a+1:]:
        if c==c2=='cab_usb_p': continue
        e=cKDTree(Q2).query(Q)[0]; q=e.argmin()
        if e[q]-r-r2<-.06: print(f'{h} {l:42s} / {l2} {e[q]-r-r2:5.2f} en {tuple(int(x) for x in Q[q])}')
print(h,n,'wires. Smallest clearances to the parts that turn:',sorted(mob.items(),key=lambda t:t[1])[:7])
