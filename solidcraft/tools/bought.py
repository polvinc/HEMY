"""Makes the SolidCraft files of the bought parts and of the cables.
python3 bought.py <folder of bought.sh> [text in the name ...]        TMP=<folder> keeps the command scripts
Bought parts: the solids of the published STEP files. Cables and spring: drawn again from freecad/tools/json/cables.json, with paths that can be edited in SolidCraft.
The volume of every solid is compared with FreeCAD, except in the parts of SLOW, where SolidCraft needs minutes to measure (ALL=1 measures them too)."""
import json, math, sys, os, subprocess, glob, tempfile
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); PARTS=os.path.join(HERE,'..','parts'); CLI=os.environ.get('SOLIDCRAFT','solidcraft-cli')
from properties import values
sys.path.insert(1,os.path.join(HERE,'..','..','freecad','tools')); import monture as m
SLOW=('red_sortie','red_corps')
hexa=lambda c:'#%02x%02x%02x'%tuple(round(255*x) for x in c)
CAB={(f,c['cle']):c for f,L in m._cb.items() for c in L}
def place(J):
    """file of a bought part, from the folder solidcraft/parts"""
    f=J['file'].split('parts/')[1]; n=m.codes.simple(J['label'])
    return ('cables/' if f.startswith('cables') else 'bought/Mechanics/' if f=='bought/Spring' else f+'/')+('With the kits - ' if f.endswith('with the kits') else '')+n+'.scprt'
def bend(P):
    """the sharpest inner point of a path"""
    def turn(i):
        a=[P[i][k]-P[i-1][k] for k in range(3)]; b=[P[i+1][k]-P[i][k] for k in range(3)]; return sum(x*y for x,y in zip(a,b))/math.hypot(*a)/math.hypot(*b)
    return min(range(1,len(P)-1),key=turn)
def make(f,tmp,out_points={},native=True):
    J=json.load(open(f)); lab=J['label']; key=J['key'].split(':')[-1]; c=CAB.get((J['file'],J['object'])) if native else None; cmd=[]; run=lambda k,**p:cmd.append(dict(command=k,params=p)); src=f[:-5]+'.step'; N=[]
    if c and 'fils' in c:
        for i,w in enumerate(c['fils']):
            P=list(w['points']); [P.pop(bend(P)) for _ in range(out_points.get(i,0))]
            n=w['nom'][0].upper()+w['nom'][1:]; N.append(n); p='Path - '+w['nom']; run('sketch.create3d',name=p); run('sketch.spline3d',points=P); run('sketch.finish')
            run('solid.pipe',diameter=f"{w['d']} mm",path_sketch=p,path=['w1'],name='Wire - '+w['nom'],body_name=n);
        run('browser.visibility',folder='sketches',visible=False); src=None
    elif c and 'spires' in c:
        run('parameters.add',name='compressed_length',expression=f"{c['haut']} mm"); N=[lab]
        run('solid.coil',diameter=f"{2*c['r']} mm",section_size=f"{c['d']} mm",height='compressed_length',revolutions=str(c['spires']),name='Coil',body_name=lab); src=None
    else: b=m.codes.simple(lab); N=[b]+[f'{b} ({i+2})' for i in range(len(J['solids'])-1)]
    col={}
    for n,s in zip(N,J['solids']): col.setdefault(hexa(s['color']),[]).append(n)
    for h,L in col.items(): run('appearance.assign',bodies=L,color=h)
    q=m.codes.coupe(lab)[1]; mat='Steel' if (any(x in lab for x in('Screw','Washer','Handle','Drain')) if lab.startswith('SB ') else lab[0]=='S') or key=='c22' else 'Brass' if q.startswith('Spacer') else 'Copper' if 0 else None
    if mat: run('material.assign',bodies=N,material=mat)
    num=m.codes.coupe(lab)[0]; v=dict(description=(J['note']+'. ' if J['note'] else '')+'Bought part'+('' if J['file'].startswith('parts/cables') else ', shape from the maker or from Onshape')); v.update(part_number=num) if num else None
    out=os.path.normpath(os.path.join(PARTS,place(J))); run('document.metadata.set',values=values(out,v.pop('description'),**v)); slow=key in SLOW and not os.environ.get('ALL')
    if not slow: run('inspect.measure')
    out=os.path.normpath(os.path.join(PARTS,place(J))); os.makedirs(os.path.dirname(out),exist_ok=True)
    if os.path.exists(out) and not os.environ.get('FORCE') and native and not out_points: return lab,False,['  the file is there already: FORCE=1 makes it again, and loses what was changed in SolidCraft']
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
        for b,s in zip(B,J['solids']):
            w=b.get('volume_mm3')
            if w is None: log.append(f"  {b['name']}: SolidCraft cannot measure it ({s['volume']:.1f} mm3 in FreeCAD)"); ok=ok and s['volume']<5
            elif abs(w-s['volume'])>tol*s['volume']+.01: log.append(f"  {b['name']}: {w:.2f} mm3, FreeCAD {s['volume']:.2f}"); ok=False
    return lab,ok,log+[f"  {len(J['solids'])} solids, {os.path.getsize(out)/1e6:.2f} MB"]
if __name__=='__main__':
    D=sys.argv[1]; W=sys.argv[2:]; F=[f for f in sorted(glob.glob(D+'/*/*.json')) if not W or any(w in os.path.basename(f) for w in W)]; tmp=os.environ.get('TMP') or tempfile.mkdtemp(); os.makedirs(tmp,exist_ok=True); good=0
    with ThreadPoolExecutor(6) as ex:
        for n,ok,log in ex.map(lambda f:make(f,tmp),F): good+=ok; print(('OK   ' if ok else 'BAD  ')+n,*log,sep='\n',flush=True)
    X=os.path.join(HERE,'bought.json'); T=json.load(open(X)) if os.path.exists(X) else {}
    for f in F: J=json.load(open(f)); T[J['file']+'#'+J['object']]=place(J)
    json.dump(dict(sorted(T.items())),open(X,'w'),ensure_ascii=False,indent=0)
    print(f'{good} of {len(F)} files made and checked')
