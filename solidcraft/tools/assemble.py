"""Builds the assemblies from the same description as the FreeCAD ones (freecad/tools/monture.py): python3 assemble.py <v20|kits|base|v21|v21base> [sub-assembly ...]
v21 = HEMY v2.1; v21base = HEMY v2.1 on the Polar Base: from hemy-v2.1.json, and they write only the files of v2.1. Run kits and base first: v2.1 uses some of their groups.
A sub-assembly is a file of its own, all its parts fixed. The complete mount links the sub-assemblies and gives them their joints.
The files keep links, not copies: change a part, open the assembly again, it follows."""
import json, math, re, sys, os, subprocess, tempfile, zipfile
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.normpath(os.path.join(HERE,'..')); CLI=os.environ.get('SOLIDCRAFT','solidcraft-cli')
from properties import values, opened, is21, home
sys.path.insert(1,os.path.join(HERE,'..','..','freecad','tools')); import monture as m
S=m.se(); I=[[1,0,0,0],[0,1,0,0],[0,0,1,0]]
FILES=json.load(open(os.path.join(HERE,'bought.json')))   # written by bought.py: part of a FreeCAD library -> file
def part(k):
    """key of monture.py -> file of the part"""
    f,n=m.fichier(k); f=home(f)
    if n is None: return os.path.join(ROOT,f+'.scprt')
    return os.path.join(ROOT,'parts',FILES[f+'#'+n])
base=lambda p:os.path.basename(p).rsplit('.',1)[0]
def ortho(M):
    """the rotation of the drawing, made exactly square"""
    X=[[M[i][j] for i in range(3)] for j in range(3)]; dot=lambda a,b:sum(p*q for p,q in zip(a,b)); u=lambda a:[p/dot(a,a)**.5 for p in a]
    x=u(X[0]); y=[p-dot(X[1],x)*q for p,q in zip(X[1],x)]; y=u(y); z=[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]]; return [[x[i],y[i],z[i],M[i][3]] for i in range(3)]
POSE=m.pose27(48,0) if m.L27 else {}      # the Polar Base at latitude 48 deg, azimuth 0
TARGET=sys.argv[1] if len(sys.argv)>1 else ''; NEW=TARGET in ('v21','v21base')
if NEW:                                      # a description of its own, written by fc_sealed.py from freecad/tools/sealed_body_assembly.py
    J=json.load(open(os.path.join(HERE,'hemy-v2.1.json'))); S.update(J['groups']); m.HAUT.update({k:tuple(v) for k,v in J['tops'].items()}); _file=m.fichier; m.fichier=lambda k:tuple(J['files'][k]) if k in J['files'] else _file(k)
    POSE=J['pose']                           # with the cable of the base
LAT=48.0
# The Polar Base in a complete file: one line = one rigid body, and joints between them. (name, groups, note, role)
BODIES=[('Polar Base - fixed parts',('q1','qm0'),'Fixed: tripod plate, flag of the azimuth home sensor with its scale','fixed'),
 ('Polar Base - azimuth plate, cheeks, azimuth motor and electronics box',('q3','qm2','qm3'),'Turns in azimuth, with the box on the east cheek and both home sensors: joint Azimuth, + toward the east, stops at 6.5 deg to each side','az'),
 ('Polar Base - motor hood',('qm5',),'Turns with the azimuth plate. Hide it to see the motors, the belts and the pulleys','hood'),
 ('Polar Base - azimuth nut',('q2',),'Turns a little in the tongue of the tripod plate when the azimuth moves','nut'),
 ('Polar Base - azimuth screw and its wheel',('q4','qm6'),'Turns a little in the west cheek and slides through the nut: in reality it is screwed in it, 1.25 mm per turn','screw'),
 ('Polar Base - yoke, altitude wheel and altitude motor',('q6','q7','qm1'),'Leans between the two cheeks when the latitude changes','yoke'),
 ('Polar Base - altitude bar with rod 104',('q8','q8c'),'With the latitude scale. Turns in the ears of the tilt plate, and slides through the yoke: in reality the wheel is its nut, 1 mm per turn. Rod 104 is for 36.1 to 52.5 deg, all of France','bar'),
 ('Polar Base - rod 111, for 30.5 to 47.8 deg',('q8b',),'Hidden. Moves with the altitude bar. For the far south: show it, the rod 104 is then too short','rod'),
 ('Polar Base - rod 91, for 46.4 to 60.5 deg',('q8a',),'Hidden. Moves with the altitude bar. For the far north: show it, the rod 104 is then too long','rod'),
 ('Polar Base - tilt plate',('q5','q5r','qm7'),'Carries the mount and the flag of the altitude home sensor: joint Latitude, 30.5 to 60.5 deg','tilt'),
 ('Polar Base - motor leads, drawn at 48 deg of latitude',('qm4',),'They turn with the azimuth plate. In reality the lead of the altitude motor bends a little when the latitude changes, here it does not: hide this line then','hood'),
 ('Polar Base - cable of the mount, drawn at 48 deg only',('v_cab_base',),'From the flange to the electronics box. It does not bend in this file: hide this line to move the base','leads')]
PIVOT,AXIS_YOKE,NUT=(0,9,47),(0,-73,38),(2.5,-61.65,20.3)      # altitude pivot, cone screws of the yoke, azimuth nut: params.py of the base
def split(L):
    """lines of monture.py -> the Polar Base line by line, one for each body that moves"""
    have={k for q in L if q[3]=='base' for k in q[1]}; B=[[n,[k for k in g if k in have or k in('q8a','q8b')],t,r] for n,g,t,r in BODIES]; B=[q for q in B if q[1]]; known={k for q in B for k in q[1]}; assert all(set(q[1])<=known or not set(q[1])&known for q in L if q[3]=='base')
    return B+[q for q in L if q[3]!='base' or not set(q[1])&known] if have else L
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
    for key,lab,M in q['parts']:
        if len(M)==1: a.insert(part(key),lab,M[0])
        else: g=a.group(lab); [a.insert(part(key),base(part(key)),x,g) for x in M]
    if q['vis']:
        top=a.group('Screws - '+q['label'])
        for key,lab,M in q['vis']: g=a.group(lab,top); [a.insert(part(key),base(part(key)),x,g) for x in M]
    for key,M in q['sub']: a.insert(path(key),S[key]['label'],M[0] if len(M)!=3 else M,structure=True)      # last: a screw that is also in a sub-assembly keeps its own number here
    return write(a,path(k),tmp,q['note'])
def line(h,q): return os.path.join(ROOT,'assemblies',m.codes.simple(m.HAUT[h][0]),m.codes.simple(re.sub(r' \(.*\)$','',q[0]))+'.scasm')
def body(h,q,tmp):
    """a line of the tree made of several sub-assemblies: a file of its own, so that it turns in one piece"""
    a=Asm(); [a.insert(path(k),S[k]['label'],POSE.get(k,I),structure=True) for k in q[1]]
    return write(a,line(h,q),tmp,q[2])
def top(h,tmp):
    """the complete mount: one rigid sub-assembly per line of the tree, the two axes, and the joints of the Polar Base"""
    name,L=m.HAUT[h]; L=split(L); a=Asm(); role={}; off=[]; onbase=any(q[3]=='tilt' for q in L); F=ortho(POSE['mount']) if onbase else I; own={q[3] for q in L}-{'ground','RA','DEC'}
    for q in L:
        p=path(q[1][0]) if len(q[1])==1 else line(h,q); a.run('component.insert_design',path=p,name=q[0],matrix=[x for r in ((ortho(POSE.get(q[1][0],I)) if len(q[1])==1 else I) if q[3] in own else F) for x in r],structure=True); o=a.occ(q[0]); role.setdefault(q[3],[]).append(o); off+=[o] if 'v_clear' in q[1] else []      # the clear doors: an option, hidden
        a.run('occurrence.ground',occurrence=o,grounded=q[3] in('fixed','leads','base') or q[3]=='ground' and not onbase)
    first=lambda r:role[r][0]; turn=lambda v:[sum(F[i][j]*v[j] for j in range(3)) for i in range(3)]; at=lambda v:[x+F[i][3] for i,x in enumerate(turn(v))]
    if onbase: joints(a,role)
    for r in ('RA','DEC'):
        if len(role.get(r,[]))>1: a.run('joint.rigid_group',occurrences=role[r])
    if 'RA' in role: a.run('joint.as_built',type='revolute',a=first('ground'),b=first('RA'),at=dict(occurrence=first('RA'),frame=dict(origin=at([0,0,0]),z=turn([0,0,1]),x=turn([1,0,0]))),name='RA',limits=[[-105,90]])
    if 'DEC' in role: a.run('joint.as_built',type='revolute',a=first('RA'),b=first('DEC'),at=dict(occurrence=first('DEC'),frame=dict(origin=at([0,0,70]),z=turn([1,0,0]),x=turn([0,1,0]))),name='DEC',limits=[[-180,180]])
    a.run('joint.list'); out=os.path.join(ROOT,m.codes.simple(name)+'.scasm'); t=write(a,out,tmp,LIRE[h]); off+=role.get('rod',[]); return t+(hide(out,off,tmp) if off and t.startswith('OK') else '')
def hide(out,O,tmp):
    """hides these lines of the tree in a file that is just written: the command wants their numbers"""
    d=json.loads(zipfile.ZipFile(out).read('document.json')); names={c['id']:c['name'] for c in d['components']}; P=[[o['id']] for o in d['occurrences'] if o['parent']==0 and names[o['component']]+':1' in O]; js=os.path.join(tmp,'hide.json'); assert len(P)==len(O),O
    json.dump(dict(commands=[dict(command='browser.visibility',params=dict(paths=P,visible=False)),dict(command='file.save_as',params=dict(path=out,linked_bodies=False))]),open(js,'w')); r=subprocess.run([CLI,'run',js,'--in',out,'--quiet'],capture_output=True,text=True); return f', {len(P)} line hidden' if r.returncode==0 else '\nBAD  hidden line: '+r.stderr[:400]
def joints(a,role):
    """the joints of the Polar Base. Two loops: altitude (cheeks, tilt plate, bar, yoke) and azimuth (tripod plate, azimuth plate, screw, nut). Drive Latitude and Azimuth, the others follow"""
    first=lambda r:role[r][0]; X=[1,0,0]; col=lambda k,j:[POSE[k][i][j] for i in range(3)]; t=math.radians(LAT); fr=lambda o,z,x:dict(origin=list(o),z=z,x=x)
    for r,L in (('az',role['az']+role['hood']),('bar',role['bar']+role['rod']),('tilt',role['tilt']+role.get('ground',[]))):
        if len(L)>1: a.run('joint.rigid_group',occurrences=L)
    def built(kind,p,q,o,z,x,name,**k): a.run('joint.as_built',type=kind,a=first(p),b=first(q),at=dict(occurrence=first(q),frame=fr(o,z,x)),name=name,**k)
    built('revolute','fixed','az',(0,0,0),[0,0,-1],X,'Azimuth',limits=[[-6.5,6.5]])
    a.run('joint.create',type='revolute',name='Latitude',flip=True,values=[LAT],limits=[[30.5,60.5]],a=dict(occurrence=first('az'),frame=fr(PIVOT,X,[0,1,0])),b=dict(occurrence=first('tilt'),frame=fr(PIVOT,X,[0,math.cos(t),math.sin(t)])))      # its value is the latitude
    built('revolute','az','yoke',AXIS_YOKE,X,[0,1,0],'Yoke in the cheeks'); built('revolute','tilt','bar',col('q8',3),X,[0,1,0],'Bar in the ears of the tilt plate'); built('slider','yoke','bar',AXIS_YOKE,col('q8',2),X,'Rod through the yoke')
    built('revolute','fixed','nut',NUT,[0,0,1],X,'Nut in the tripod plate'); built('revolute','az','screw',col('q4',3),[0,0,1],X,'Screw in the west cheek'); built('slider','nut','screw',NUT,col('q4',0),[0,0,1],'Screw through the nut')
MOVE='The base moves: in Assemble mode, drag the tilt plate for the latitude (30.5 to 60.5 deg) or a cheek for the azimuth (6.5 deg to each side), or give a value to the joints Latitude and Azimuth. The yoke, the bar with its rod, the nut and the screw follow. The wheels, the pulleys and the belts do not turn. First hide the lines that say drawn at 48 deg: the cables do not bend. The rod 104 is for 36.1 to 52.5 deg: below and above, show the line of the rod 111 or of the rod 91.'
LIRE=dict(v21='NOT BUILT: HEMY v2.1, drawn and checked in 3D, nobody has built or tested it. Home position. RA = Z, DEC = X at 70 mm; RA stops at -105 and +90 deg. The cables are drawn at the home position: when an axis turns, the wires in its shaft do not twist. To see the inside, hide the two lines v2.1 - door. Option: clear doors SB-31, show their line and hide the two lines v2.1 - door. The counterweight has a line of its own too.',
 v21base='NOT BUILT: HEMY v2.1 on the Polar Base with its motors, at latitude 48 deg and azimuth 0, with the electronics box on the east cheek and the hood over the motors, the cable of the mount and the leads of both motors. RA and DEC turn. '+MOVE+' To see the inside, hide the two lines v2.1 - door. Option: clear doors SB-31, show their line and hide the two lines v2.1 - door.',
 base='NOT BUILT: the Polar Base with its motors, their hood, its electronics box and its two home sensors, drawn at latitude 48 deg and azimuth 0. '+MOVE,
 kits='NOT BUILT: the mount with the four upgrade kits. The kits are designed and calculated, nobody has built them. The three lines Mount v2.0 hold the parts of v2.0 that stay.',v20='The mount alone, without any kit. It has been built. Home position: telescope at the pole. RA = Z, DEC = X at 70 mm. RA limits of the firmware: -105 to +90 deg.')
if __name__=='__main__':
    H=sys.argv[1]; tmp=os.environ.get('TMP') or tempfile.mkdtemp(); os.makedirs(tmp,exist_ok=True); K=[k for k,_ in m.cles(H)]+(['q5r'] if H=='base' else []); inner=list(dict.fromkeys(x for k in K for x,_ in S[k]['sub'])); W=sys.argv[2:]
    with ThreadPoolExecutor(int(os.environ.get('JOBS',6))) as ex:
        for L in (inner,K):
            for t in ex.map(lambda k:sub(k,tmp),[k for k in L if not W or k in W]): print(t,flush=True)
    if not W or 'top' in W: [print(body(H,q,tmp)) for q in split(m.HAUT[H][1]) if len(q[1])>1]; print(top(H,tmp))
