"""Builds the assemblies from the same description as the FreeCAD ones (freecad/tools/monture.py): python3 assemble.py <v20|kits|light|all|sealed|v21|v21base> [sub-assembly ...]
v21 = HEMY v2.1; v21base = HEMY v2.1 on the Polar Base Light: from hemy-v2.1.json, and they write only the files of v2.1. sealed = the first sealed body, "HEMY v2.0 in the sealed body": from sealed.json, which no longer changes.
A sub-assembly is a file of its own, all its parts fixed. The complete mount links the sub-assemblies and gives them their joints.
The files keep links, not copies: change a part, open the assembly again, it follows."""
import json, re, sys, os, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.normpath(os.path.join(HERE,'..')); CLI=os.environ.get('SOLIDCRAFT','solidcraft-cli')
from properties import values, opened, is21
sys.path.insert(1,os.path.join(HERE,'..','..','freecad','tools')); import monture as m
S=m.se(); I=[[1,0,0,0],[0,1,0,0],[0,0,1,0]]
FILES=json.load(open(os.path.join(HERE,'bought.json')))   # written by bought.py: part of a FreeCAD library -> file
def part(k):
    """key of monture.py -> file of the part"""
    f,n=m.fichier(k)
    if n is None: return os.path.join(ROOT,f+'.scprt')
    return os.path.join(ROOT,'parts',FILES[f+'#'+n])
base=lambda p:os.path.basename(p).rsplit('.',1)[0]
def ortho(M):
    """the rotation of the drawing, made exactly square"""
    X=[[M[i][j] for i in range(3)] for j in range(3)]; dot=lambda a,b:sum(p*q for p,q in zip(a,b)); u=lambda a:[p/dot(a,a)**.5 for p in a]
    x=u(X[0]); y=[p-dot(X[1],x)*q for p,q in zip(X[1],x)]; y=u(y); z=[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]]; return [[x[i],y[i],z[i],M[i][3]] for i in range(3)]
POSE=m.pose27(48,0) if m.L27 else {}      # the Polar Base Light at latitude 48 deg, azimuth 0
TARGET=sys.argv[1] if len(sys.argv)>1 else ''; NEW=TARGET in ('v21','v21base')
if NEW or TARGET=='sealed':                  # a description of its own, written by fc_sealed.py from freecad/tools/sealed_body_assembly.py
    J=json.load(open(os.path.join(HERE,'hemy-v2.1.json' if NEW else 'sealed.json'))); S.update({k:v for k,v in J['groups'].items() if NEW or k not in S}); m.HAUT.update({k:tuple(v) for k,v in J['tops'].items()} if NEW else dict(sealed=(J['name'],J['lines']))); _file=m.fichier; m.fichier=lambda k:tuple(J['files'][k]) if k in J['files'] else _file(k)
    if NEW: POSE=J['pose']                   # with the controller ERB and the cables of the base
HIDDEN=('q8a','q8b')                          # the threaded rods for the other latitudes: each has its file, none is in the complete base at 48 deg
class Asm:
    def __init__(s): s.cmd=[]; s.n={}; s.comp={}; s.g={}
    def run(s,c,**p): s.cmd.append(dict(command=c,params=p))
    def occ(s,name): s.n[name]=s.n.get(name,0)+1; return f'{name}:{s.n[name]}'
    def insert(s,path,name,M,parent=None,**k):
        """one placement of a file. The first one names the component; the next ones use it again"""
        name=s.comp.setdefault(path,name); s.run('component.insert_design',path=path,name=name,matrix=[x for r in ortho(M) for x in r],reuse=True,**(dict(parent=parent) if parent else {}),**k); o=s.occ(name); s.run('occurrence.ground',occurrence=o,grounded=True); return o
    def group(s,name,parent=None):
        s.g[name]=s.g.get(name,0)+1; name+=f' [{s.g[name]}]' if s.g[name]>1 else ''   # two groups never share a name
        s.run('component.create',name=name,activate=False,**(dict(parent=parent) if parent else {})); s.run('occurrence.ground',occurrence=s.occ(name),grounded=True); return name
def write(a,out,tmp,text=''):
    if os.path.exists(out) and NEW and not is21(os.path.relpath(out,ROOT)): return f'USED {os.path.basename(out)}: a file of the mount v2.0, of a kit or of the base, v2.1 never writes it'
    if os.path.exists(out) and not os.environ.get('FORCE'): return f'KEPT {os.path.basename(out)}: it is there already. FORCE=1 makes it again, and loses what was changed in SolidCraft'
    if opened(out): return f'BAD  {os.path.basename(out)}: it is open in SolidCraft, close it there first'
    os.makedirs(os.path.dirname(out),exist_ok=True); a.run('document.metadata.set',values=values(out,text)); a.run('file.save_as',path=out,linked_bodies=False); js=os.path.join(tmp,os.path.basename(out)+'.json'); res=js[:-5]+'.result.json'; json.dump(dict(commands=a.cmd),open(js,'w'),ensure_ascii=False)
    if os.path.exists(res): os.remove(res)
    r=subprocess.run([CLI,'run',js,'--results','--quiet','--allow-errors','--json-out',res],capture_output=True,text=True); R=json.load(open(res)) if os.path.exists(res) else dict(error=r.stderr[:600]); e=R.get('error') if isinstance(R,dict) else None
    return (f"BAD  {os.path.basename(out)}\n  {str(e)[:900]} {json.dumps(a.cmd[e['step']-1],ensure_ascii=False)[:400] if isinstance(e,dict) else ''}" if e else f"OK   {os.path.basename(out)}  {len(a.cmd)} commands, {os.path.getsize(out)/1e3:.0f} kB")+(('\n  '+r.stderr[:500]) if r.stderr.strip() and not e else '')
def path(k): return os.path.join(ROOT,*map(m.codes.simple,S[k]['file'].split('/')))+'.scasm'
def sub(k,tmp):
    q=S[k]; a=Asm()
    for key,M in q['sub']: a.insert(path(key),S[key]['label'],M[0] if len(M)!=3 else M,structure=True)
    for key,lab,M in q['parts']:
        if len(M)==1: a.insert(part(key),lab,M[0])
        else: g=a.group(lab); [a.insert(part(key),base(part(key)),x,g) for x in M]
    if q['vis']:
        top=a.group('Screws - '+q['label'])
        for key,lab,M in q['vis']: g=a.group(lab,top); [a.insert(part(key),base(part(key)),x,g) for x in M]
    return write(a,path(k),tmp,q['note'])
def line(h,q): return os.path.join(ROOT,'assemblies',m.codes.simple(m.HAUT[h][0]),m.codes.simple(re.sub(r' \(.*\)$','',q[0]))+'.scasm')
def body(h,q,tmp):
    """a line of the tree made of several sub-assemblies: a file of its own, so that it turns in one piece"""
    a=Asm(); [a.insert(path(k),S[k]['label'],POSE.get(k,I),structure=True) for k in q[1] if k not in HIDDEN]
    return write(a,line(h,q),tmp,q[2])
def top(h,tmp):
    """the complete mount: one rigid sub-assembly per line of the tree, and the two axes"""
    name,L=m.HAUT[h]; a=Asm(); role={}; F=ortho(POSE['mount']) if any(q[3]=='base' for q in L) else I
    for q in L:
        p=path(q[1][0]) if len(q[1])==1 else line(h,q); a.run('component.insert_design',path=p,name=q[0],matrix=[x for r in ((ortho(POSE.get(q[1][0],I)) if len(q[1])==1 else I) if q[3]=='base' else F) for x in r],structure=True); o=a.occ(q[0]); role.setdefault(q[3],[]).append(o)
        a.run('occurrence.ground',occurrence=o,grounded=q[3] in('ground','base'))
    first=lambda r:role[r][0]; turn=lambda v:[sum(F[i][j]*v[j] for j in range(3)) for i in range(3)]; at=lambda v:[x+F[i][3] for i,x in enumerate(turn(v))]
    for r in ('RA','DEC'):
        if len(role.get(r,[]))>1: a.run('joint.rigid_group',occurrences=role[r])
    if 'RA' in role: a.run('joint.as_built',type='revolute',a=first('ground'),b=first('RA'),at=dict(occurrence=first('RA'),frame=dict(origin=at([0,0,0]),z=turn([0,0,1]),x=turn([1,0,0]))),name='RA',limits=[[-105,90]])
    if 'DEC' in role: a.run('joint.as_built',type='revolute',a=first('RA'),b=first('DEC'),at=dict(occurrence=first('DEC'),frame=dict(origin=at([0,0,70]),z=turn([1,0,0]),x=turn([0,1,0]))),name='DEC',limits=[[-180,180]])
    a.run('joint.list'); return write(a,os.path.join(ROOT,m.codes.simple(name)+'.scasm'),tmp,LIRE[h])
LIRE=dict(v21='NOT BUILT: HEMY v2.1, drawn and checked in 3D, nobody has built or tested it. Home position. RA = Z, DEC = X at 70 mm; RA stops at -105 and +90 deg. The cables are drawn at the home position: when an axis turns, the wires in its shaft do not twist. To see the inside, hide the two lines v2.1 - door. The counterweight has a line of its own too.',
 v21base='NOT BUILT: HEMY v2.1 on the Polar Base Light with its motors, at latitude 48 deg and azimuth 0, with the controller ERB V2.0 in its box on the east cheek, the cable of the mount and the leads of both motors. RA and DEC turn; the base does not move in this file. To see the inside, hide the two lines v2.1 - door.',
 sealed='NOT BUILT: the mount v2.0 in the sealed metal body, with the saddle of the Saddle kit and the flange of the Power kit, each with a collar for its V-ring. A study: drawn and checked in 3D, nobody has built or tested it. The cables are not drawn. To see the inside, hide a line Sealed body - door.',
 light='NOT BUILT: the Polar Base Light with its motors, drawn at latitude 48 deg and azimuth 0. Nothing moves in this file: to set another latitude, use the FreeCAD file.',
 all='NOT BUILT: the mount with the five upgrade kits, on the Polar Base Light at latitude 48 deg. RA and DEC turn; the base does not move in this file.',
 kits='NOT BUILT: the mount with the five upgrade kits. The kits are designed and calculated, nobody has built them. The three lines Mount v2.0 hold the parts of v2.0 that stay.',v20='The mount alone, without any kit. It has been built. Home position: telescope at the pole. RA = Z, DEC = X at 70 mm. RA limits of the firmware: -105 to +90 deg.')
if __name__=='__main__':
    H=sys.argv[1]; tmp=os.environ.get('TMP') or tempfile.mkdtemp(); os.makedirs(tmp,exist_ok=True); K=[k for k,_ in m.cles(H)]; inner=list(dict.fromkeys(x for k in K for x,_ in S[k]['sub'])); W=sys.argv[2:]
    with ThreadPoolExecutor(int(os.environ.get('JOBS',6))) as ex:
        for L in (inner,K):
            for t in ex.map(lambda k:sub(k,tmp),[k for k in L if not W or k in W]): print(t,flush=True)
    if not W or 'top' in W: [print(body(H,q,tmp)) for q in m.HAUT[H][1] if len(q[1])>1]; print(top(H,tmp))
