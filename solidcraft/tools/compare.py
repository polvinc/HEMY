"""Compares a complete SolidCraft assembly with the FreeCAD one, part by part: same parts, same places.  python3 compare.py <json of fc_places.py> <assembly.scasm>
The shape of each part is compared by convert.py and bought.py; here only its place is."""
import json, sys, os, math, subprocess, tempfile, zipfile, collections
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.normpath(os.path.join(HERE,'..')); FILES={k:'parts/'+v for k,v in json.load(open(os.path.join(HERE,'bought.json'))).items()}
I=[[1,0,0,0],[0,1,0,0],[0,0,1,0]]
def mul(a,b): return [[sum(a[i][k]*b[k][j] for k in range(3))+(a[i][3] if j==3 else 0) for j in range(4)] for i in range(3)]
def doc(p): return json.loads(zipfile.ZipFile(p).read('document.json'))
def rows(t): return [[t[j][i] for j in range(4)] for i in range(3)]
def places(p,M=I,top=True):
    """every part file below an assembly file, with its place, read from the links of each file"""
    d=doc(p); L={int(k):l for k,l in d['links'].items()}; out=[]
    def go(cid,M):
        for o in d['occurrences']:
            if o['parent']!=cid: continue
            Q=mul(M,rows(o['transform'])); k=o['component']
            if k in L:
                f=os.path.normpath(os.path.join(os.path.dirname(p),L[k]['path'])); out.extend(places(f,Q) if f.endswith('.scasm') else [(os.path.relpath(f,ROOT),Q)])
            else: go(o['component'],Q)
    go(0,M); return out
if __name__=='__main__':
    A=collections.defaultdict(list); B=collections.defaultdict(list); J=json.load(open(sys.argv[1]))
    for f,n,M in J: A[FILES[f+'#'+n] if n else f+'.scprt'].append(M)
    S=places(sys.argv[2])
    for f,M in S: B[f].append(M)
    worst=0; bad=[]
    for f in sorted(set(A)|set(B)):
        a,b=A[f],list(B[f])
        if len(a)!=len(b): bad.append(f'{f}: {len(b)} in SolidCraft, {len(a)} in FreeCAD')
        for m in a:
            if not b: break
            far=lambda n:max(math.dist([m[i][3] for i in range(3)],[n[i][3] for i in range(3)]),50*max(abs(m[i][j]-n[i][j]) for i in range(3) for j in range(3))); k=min(b,key=far); b.remove(k); w=far(k); worst=max(worst,w)
            if w>.001: bad.append(f'{f}: {w:.4f} mm away')
    print(f'{os.path.basename(sys.argv[2])}: {len(S)} parts, FreeCAD {len(J)}; {len(B)} files; largest difference of place {worst:.6f} mm; {len(bad)} problems'); [print('  ',x) for x in bad[:12]]
