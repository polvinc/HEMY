"""Makes the SolidCraft files of the bought parts and of the cables.
python3 bought.py <folder of bought.sh> [text in the name ...]        TMP=<folder> keeps the command scripts
Bought parts: the solids of the published STEP files. Cables and spring: drawn again from freecad/tools/json/cables.json, with paths that can be edited in SolidCraft.
The volume of every solid is compared with FreeCAD, except in the parts of SLOW, where SolidCraft needs minutes to measure (ALL=1 measures them too)."""
import json, math, sys, os, subprocess, glob, tempfile
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); PARTS=os.path.join(HERE,'..','parts'); CLI=os.environ.get('SOLIDCRAFT','solidcraft-cli')
from properties import values, home, opened
sys.path.insert(1,os.path.join(HERE,'..','..','freecad','tools')); import monture as m
SLOW=('red_sortie','red_corps')
hexa=lambda c:'#%02x%02x%02x'%tuple(round(255*x) for x in c)
CAB={(f,c['cle']):c for f,L in m._cb.items() for c in L}
V21=os.path.join(HERE,'hemy-v2.1.json')      # written by fc_sealed.py
if os.path.exists(V21): CAB.update({('parts/cables/Cables v2.1','cable_'+c['key']):dict(fils=[dict(nom=w['name'],d=w['d'],points=w['points']) for w in c['wires']],plugs=c['plugs']) for c in json.load(open(V21))['cables']})
def place(J):
    """file of a bought part, from the folder solidcraft/parts"""
    f=home(J['file']).split('parts/')[1]; n=m.codes.simple(J['label'])
    return ('cables/' if f.startswith('cables') else 'bought/Mechanics/' if f=='bought/Spring' else f+'/')+('With the kits - ' if f.endswith('with the kits') else '')+n+'.scprt'
def bend(P):
    """the sharpest inner point of a path"""
    def turn(i):
        a=[P[i][k]-P[i-1][k] for k in range(3)]; b=[P[i+1][k]-P[i][k] for k in range(3)]; return sum(x*y for x,y in zip(a,b))/math.hypot(*a)/math.hypot(*b)
    return min(range(1,len(P)-1),key=turn)
def curve(P,power,knot):
    """a smooth curve through points, as a program draws it: function (interval, 0 to 1) -> point. FreeCAD: power 1, knot True. SolidCraft: power 0.5, knot False (found by comparing the two shapes)"""
    n=len(P); h=[math.dist(a,b)**power for a,b in zip(P,P[1:])]; s=[[(b[k]-a[k])/g for k in range(3)] for a,b,g in zip(P,P[1:],h)]; L=[0]*n; D=[0]*n; U=[0]*n; R=[None]*n
    for i in range(1,n-1): L[i],D[i],U[i]=h[i],2*(h[i-1]+h[i]),h[i-1]; R[i]=[3*(h[i]*s[i-1][k]+h[i-1]*s[i][k]) for k in range(3)]
    end=lambda a,b,p,q:[((a+2*(a+b))*b*p[k]+a*a*q[k])/(a+b) for k in range(3)]
    if knot: D[0],U[0],R[0]=h[1],h[0]+h[1],end(h[0],h[1],s[0],s[1]); D[-1],L[-1],R[-1]=h[-2],h[-1]+h[-2],end(h[-1],h[-2],s[-1],s[-2])
    else: D[0],U[0],R[0]=2,1,[3*x for x in s[0]]; D[-1],L[-1],R[-1]=2,1,[3*x for x in s[-1]]
    for i in range(1,n): w=L[i]/D[i-1]; D[i]-=w*U[i-1]; R[i]=[a-w*b for a,b in zip(R[i],R[i-1])]
    m=[None]*n; m[-1]=[x/D[-1] for x in R[-1]]
    for i in range(n-2,-1,-1): m[i]=[(a-U[i]*b)/D[i] for a,b in zip(R[i],m[i+1])]
    return lambda i,t:[(2*t**3-3*t*t+1)*P[i][k]+(t**3-2*t*t+t)*h[i]*m[i][k]+(3*t*t-2*t**3)*P[i+1][k]+(t**3-t*t)*h[i]*m[i+1][k] for k in range(3)]
def follow(P,tol=.05):
    """the points of a FreeCAD path, with more of them where SolidCraft would leave this path by more than tol"""
    if len(P)<5: return P
    F=curve(P,1,True); Q=[(i,0.) for i in range(len(P)-1)]+[(len(P)-2,1.)]; at=lambda q:F(*q)
    for _ in range(3*len(P)):
        X=[at(q) for q in Q]; G=curve(X,.5,False); worst=(0,)
        for j in range(len(Q)-1):
            i,a=Q[j]; b=Q[j+1][1] if Q[j+1][0]==i else 1.; T=[F(i,a+(b-a)*t/12) for t in range(13)]
            for t in (.3,.5,.7):      # distance of a point of the SolidCraft curve to the FreeCAD one, in the same interval
                p=G(j,t); d=min(math.dist(p,[u[k]+(v[k]-u[k])*max(0,min(1,sum((p[k]-u[k])*(v[k]-u[k]) for k in range(3))/(math.dist(u,v)**2 or 1))) for k in range(3)]) for u,v in zip(T,T[1:])); worst=max(worst,(d,j,i,(a+b)/2))
        if worst[0]<tol: break
        Q.insert(worst[1]+1,worst[2:])
    return [[round(x,3) for x in p] for p in X]
def make(f,tmp,out_points={},native=True):
    J=json.load(open(f)); lab=J['label']; key=J['key'].split(':')[-1]; c=CAB.get((J['file'],J['object'])) if native else None; cmd=[]; run=lambda k,**p:cmd.append(dict(command=k,params=p)); src=f[:-5]+'.step'; N=[]
    if c and 'fils' in c:
        P0=[]; b=m.codes.simple(lab)+'.plugs'; stem=[b]+[f'{b} ({i+2})' for i in range(sum(n for _,n in c.get('plugs',[]))-1)]      # HEMY v2.1: the solids of the plugs come from FreeCAD, they are named first
        for p,n in c.get('plugs',[]): p=p[0].upper()+p[1:]; run('body.rename',bodies=stem[:n],name=p); stem=stem[n:]; P0+=[p]+[f'{p} ({i+2})' for i in range(n-1)]
        for i,w in enumerate(c['fils']):
            P=follow(w['points']) if 'plugs' in c else list(w['points']); [P.pop(bend(P)) for _ in range(out_points.get(i,0))]
            n=w['nom'][0].upper()+w['nom'][1:]; N.append(n); p='Path - '+w['nom']; run('sketch.create3d',name=p); run('sketch.spline3d',points=P); run('sketch.finish')
            run('solid.pipe',diameter=f"{w['d']} mm",path_sketch=p,path=['w1'],name='Wire - '+w['nom'],body_name=n);
        run('browser.visibility',folder='sketches',visible=False); N+=P0; src=f[:-5]+'.plugs.step' if P0 else None
    elif c and 'spires' in c:
        run('parameters.add',name='compressed_length',expression=f"{c['haut']} mm"); N=[lab]
        run('solid.coil',diameter=f"{2*c['r']} mm",section_size=f"{c['d']} mm",height='compressed_length',revolutions=str(c['spires']),name='Coil',body_name=lab); src=None
    else: b=m.codes.simple(lab); N=[b]+[f'{b} ({i+2})' for i in range(len(J['solids'])-1)]
    col={}
    for n,s in zip(N,J['solids']): col.setdefault(hexa(s['color']),[]).append(n)
    for h,L in col.items(): run('appearance.assign',bodies=L,color=h)
    q=m.codes.coupe(lab)[1]; mat='Steel' if (any(x in lab for x in('Screw','screw','Washer','Handle','Drain')) if lab.startswith('SB ') else lab[0]=='S') or key=='c22' else ('Steel' if lab.startswith('PL-') else 'Brass') if q.startswith('Spacer') else None
    if mat: run('material.assign',bodies=N,material=mat)
    num=m.codes.coupe(lab)[0]; v=dict(description=(J['note']+'. ' if J['note'] else '')+'Bought part'+('' if J['file'].startswith('parts/cables') else ', simple shape or shape from the maker' if lab.startswith('SB ') or J['file'].endswith('PL Electronics') else ', shape from the maker or from Onshape')); v.update(part_number=num) if num else None
    out=os.path.normpath(os.path.join(PARTS,place(J))); run('document.metadata.set',values=values(out,v.pop('description'),**v)); slow=key in SLOW and not os.environ.get('ALL')
    if not slow: run('inspect.measure')
    out=os.path.normpath(os.path.join(PARTS,place(J))); os.makedirs(os.path.dirname(out),exist_ok=True)
    if os.path.exists(out) and not os.environ.get('FORCE') and native and not out_points: return lab,False,['  the file is there already: FORCE=1 makes it again, and loses what was changed in SolidCraft']
    if opened(out): return lab,False,['  the file is open in SolidCraft: close it there first']
    big=src and os.path.getsize(src)>3e6
    run('file.save_as',path=out,compression='compact',cache_level=9,**(dict(cache=False) if big else {}))
    js=os.path.join(tmp,os.path.basename(os.path.dirname(f))+'_'+key+'.json'); res=js[:-5]+'.result.json'; json.dump(dict(commands=cmd),open(js,'w'),ensure_ascii=False)
    if os.path.exists(res): os.remove(res)
    r=subprocess.run([CLI,'run',js]+(['--in',src] if src else [])+['--results','--quiet','--allow-errors','--json-out',res],capture_output=True,text=True)
    R=json.load(open(res)) if os.path.exists(res) else dict(error=r.stderr[:400]); log=[]
    if isinstance(R,dict) and R.get('error') and cmd[R['error']['step']-1]['command']=='solid.pipe' and native:   # too sharp for SolidCraft: one point less, four at most, then the solid from FreeCAD
        if sum(out_points.values())>3: n,ok,log=make(f,tmp,native=False); return n,ok,['  SolidCraft cannot draw one of these wires: solids from FreeCAD, without a path']+log
        i=sum(x['command']=='solid.pipe' for x in cmd[:R['error']['step']-1]); return make(f,tmp,{**out_points,i:out_points.get(i,0)+1})
    log+=[] if not c else [f"  {c['fils'][i]['nom']}: {k} point(s) of the path left out, too sharp a bend for SolidCraft" for i,k in out_points.items()]
    if isinstance(R,dict) and R.get('error'): return lab,False,['  '+str(R['error'])[:600]]
    T=[x.get('result',x) for x in (R if isinstance(R,list) else R['results'])]; ok=True
    if slow: log.append('  volume not measured here (minutes); ALL=1 does it')
    else:
        B=next(t for t in T if isinstance(t,dict) and t.get('bodies') and 'volume_mm3' in t['bodies'][0])['bodies']; tol=.01 if not native else .03 if out_points else .02 if c else 7e-3 if key=='courroie200' else 2e-3   # the teeth of this belt are splines, each program rounds them its own way
        if len(B)!=len(J['solids']): ok=False; log.append(f"  {len(B)} bodies, FreeCAD {len(J['solids'])}")
        if c and c.get('plugs') and native: Q={b['name']:b for b in B}; B=[Q.get(n,dict(name=n+' is missing',volume_mm3=0)) for n in N]      # the plugs come first in SolidCraft, last in FreeCAD
        for b,s in zip(B,J['solids']):
            w=b.get('volume_mm3')
            if w is None: log.append(f"  {b['name']}: SolidCraft cannot measure it ({s['volume']:.1f} mm3 in FreeCAD)"); ok=ok and s['volume']<5
            elif abs(w-s['volume'])>tol*s['volume']+.01: log.append(f"  {b['name']}: {w:.2f} mm3, FreeCAD {s['volume']:.2f}"); ok=False
    return lab,ok,log+[f"  {len(J['solids'])} solids, {os.path.getsize(out)/1e6:.2f} MB"]
if __name__=='__main__':
    D=sys.argv[1]; W=sys.argv[2:]; F=[f for f in sorted(glob.glob(D+'/*/*.json')) if not W or any(w in os.path.basename(f) for w in W)]; tmp=os.environ.get('TMP') or tempfile.mkdtemp(); os.makedirs(tmp,exist_ok=True); good=0
    with ThreadPoolExecutor(int(os.environ.get('JOBS',6))) as ex:
        for n,ok,log in ex.map(lambda f:make(f,tmp),F): good+=ok; print(('OK   ' if ok else 'BAD  ')+n,*log,sep='\n',flush=True)
    X=os.path.join(HERE,'bought.json'); T=json.load(open(X)) if os.path.exists(X) else {}
    for f in F: J=json.load(open(f)); T[home(J['file'])+'#'+J['object']]=place(J)
    json.dump(dict(sorted(T.items())),open(X,'w'),ensure_ascii=False,indent=0)
    print(f'{good} of {len(F)} files made and checked')
