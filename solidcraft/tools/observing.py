"""HEMY v2.1 on the Polar Base with a tripod, a telescope and its equipment, only to see how much room they need: "HEMY v2.1 with tripod and telescope - NOT BUILT.scasm".
OUT=<folder> ../../freecad/tools/fc.sh $PWD/fc_observing.py      the nine sets of freecad/parts/bought/Observing set.FCStd as STEP files
python3 observing.py <folder> [parts] [assembly]                  their files in parts/bought/Observing set, then the assembly. FORCE=1 makes files again that are there already
All the lines of the mount and of the base are links to the files of "HEMY v2.1 on the Polar Base": this script only reads them. Only the line of the saddle has a file of its own, because the clamps are open by OPEN mm for a bar of 75 mm."""
import copy, glob, json, os, subprocess, sys, tempfile
W=sys.argv[1:]; sys.argv=[sys.argv[0],'v21base']; import assemble as A
from concurrent.futures import ThreadPoolExecutor
m=A.m; NAME='HEMY v2.1 with tripod and telescope - NOT BUILT'; LIB='parts/bought/Observing set'; OPEN=2.4; H='observing'; FOLDER='assemblies/'+NAME+'/'
GROUND=['ZWO TC40 tripod','ZWO PE200 pier extension']; PIER,RISE=200.,41.2      # z = 0 on the top of the head: with the pier the tripod is this much lower, and with the riser plate PL-B08 and its columns both are RISE lower
TEL=['Sky-Watcher Esprit 100ED, with flattener','ZWO ASI2600MC Pro camera','Bar on top of the rings','StellarMate Pro','ZWO 30F4 guide scope with ASI120MM Mini','Dew heaters and temperature sensor','Cables of the telescope']
file=lambda n:os.path.join(A.ROOT,LIB,m.codes.simple(n)+'.scprt')
def make(n,D,tmp):
    """a set: the solids of the STEP file, with their colours. No material: the masses are not known part by part"""
    J=json.load(open(os.path.join(D,'Observing set',m.codes.simple(n)+'.json'))); out=file(n); b=m.codes.simple(n); N=[b]+[f'{b} ({i+2})' for i in range(len(J['solids'])-1)]; cmd=[]; run=lambda k,**p:cmd.append(dict(command=k,params=p)); col={}
    if os.path.exists(out) and not os.environ.get('FORCE'): return f'KEPT {b}: it is there already'
    if A.opened(out): return f'BAD  {b}: it is open in SolidCraft, close it there first'
    for x,s in zip(N,J['solids']): col.setdefault('#%02x%02x%02x'%tuple(round(255*c) for c in s['color']),[]).append(x)
    for h,L in col.items(): run('appearance.assign',bodies=L,color=h)
    run('document.metadata.set',values=A.values(out,'Only to see the room needed. Not made or sold by the project: simple shape, drawn from public sizes and photographs')); run('inspect.measure'); os.makedirs(os.path.dirname(out),exist_ok=True); run('file.save_as',path=out,compression='compact',cache_level=9)
    js=os.path.join(tmp,b+'.json'); res=js[:-5]+'.result.json'; json.dump(dict(commands=cmd),open(js,'w'),ensure_ascii=False); os.path.exists(res) and os.remove(res)
    r=subprocess.run([A.CLI,'run',js,'--in',os.path.join(D,'Observing set',b+'.step'),'--results','--quiet','--allow-errors','--json-out',res],capture_output=True,text=True); R=json.load(open(res)) if os.path.exists(res) else dict(error=r.stderr[:400])
    if isinstance(R,dict) and R.get('error'): return f"BAD  {b}: {str(R['error'])[:500]}"
    B=next(t for t in (x.get('result',x) for x in (R if isinstance(R,list) else R['results'])) if isinstance(t,dict) and t.get('bodies') and 'volume_mm3' in t['bodies'][0])['bodies']
    bad=[f"{b_['name']}: {b_.get('volume_mm3')} mm3, FreeCAD {s['volume']:.2f}" for b_,s in zip(B,J['solids']) if b_.get('volume_mm3') is None or abs(b_['volume_mm3']-s['volume'])>2e-3*s['volume']+.01]
    if len(B)!=len(J['solids']): bad.append(f"{len(B)} bodies, FreeCAD {len(J['solids'])}")
    return '\n  '.join([f"{'BAD ' if bad else 'OK  '} {b}: {len(B)} solids, {os.path.getsize(out)/1e6:.2f} MB"]+bad)
def assembly(tmp):
    at=lambda z:[[1,0,0,0],[0,1,0,0],[0,0,1,z]]; L=[list(q) for q in A.split(copy.deepcopy(m.HAUT['v21base'][1]))]; old={q[0]:(A.path(q[1][0]) if len(q[1])==1 else A.line('v21base',q)) for q in L}; S=A.S
    FILES.update({'obs '+n:file(n) for n in GROUND+TEL})
    S['obs_ground']=dict(file=FOLDER+'Tripod and pier extension',label='Tripod and pier extension',note='Only to see the room needed. Fixed. Pier extension on the tripod, the riser plate of the base on the pier',parts=[['obs '+n,n,[at(-RISE-(PIER if 'tripod' in n else 0))]] for n in GROUND],vis=[],sub=[])
    S['obs_tel']=dict(file=FOLDER+'Telescope and its equipment',label='Telescope and its equipment',note='Only to see the room needed. Turns in DEC with the saddle',parts=[['obs '+n,n,[at(0)]] for n in TEL],vis=[],sub=[])
    c=S['v_clamps_75']=copy.deepcopy(S['v_clamps']); c.update(file=FOLDER+'v2.1 - clamps, knobs and stops, open for 75 mm',label=c['label']+', open for 75 mm',note=f'As "v2.1 - clamps, knobs and stops", but the two clamps, their knobs and their springs are {OPEN} mm further out, for a bar of 75 mm')
    for k,_,X in c['parts']:
        if k in ('A10','molette32','c22'):
            for M in X: M[1][3]=round(M[1][3]+OPEN,3)
    for q in L:
        if 'v_clamps' in q[1]: q[1]=['v_clamps_75' if k=='v_clamps' else k for k in q[1]]; q[2]+=', clamps open for a 75 mm bar'; del old[q[0]]; own=q
    L+=[['Tripod and pier extension (fixed)',['obs_ground'],'','base'],['Telescope and its equipment (turn in DEC)',['obs_tel'],'','DEC']]
    m.HAUT[H]=(NAME,L); line=A.line; A.line=lambda h,q:old.get(q[0]) or line(h,q)
    path=A.path; A.path=lambda k:old.get(next((q[0] for q in L if q[1]==[k]),None)) or path(k)
    part=A.part; A.part=lambda k:FILES.get(k) or part(k)
    A.LIRE[H]='NOT BUILT: HEMY v2.1 on the Polar Base at latitude 48 deg, with a tripod, a telescope of 100 mm and its equipment, only to see how much room they need. None of these bought parts is made or sold by the project: simple shapes, drawn from public sizes and photographs. RA and DEC turn, and the telescope with DEC. '+A.MOVE+' To see the mount alone, hide the line Telescope and its equipment. The clamps are open for a bar of 75 mm.'
    for k in ('obs_ground','obs_tel','v_clamps_75'): print(A.sub(k,tmp),flush=True)
    print(A.body(H,own,tmp),flush=True); print(A.top(H,tmp),flush=True)
FILES={}
if __name__=='__main__':
    D=W[0]; tmp=os.environ.get('TMP') or tempfile.mkdtemp(); os.makedirs(tmp,exist_ok=True)
    if 'parts' in W or len(W)==1:
        with ThreadPoolExecutor(int(os.environ.get('JOBS',3))) as ex:
            for t in ex.map(lambda n:make(n,D,tmp),GROUND+TEL): print(t,flush=True)
    if 'assembly' in W or len(W)==1: assembly(tmp)
