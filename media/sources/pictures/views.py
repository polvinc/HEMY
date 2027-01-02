"""Exploded views with the place of every part number. Q=.5 SPP=24 Blender -b -P views.py -- <spec> <id> ...
Writes out/<id>~.png, out/<id>-key~.png (where it is in the whole) and out/<id>.json: for each part number, a point of the part that the eye really sees."""
import sys, os, json, re, math
ARGS=sys.argv[sys.argv.index('--')+1:]
_s=open(os.path.dirname(os.path.abspath(__file__))+'/rp.py').read(); _s=_s[:_s.index("if __name__=='__main__':")]; exec(compile(_s,'rp2','exec')); HERE=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,HERE); OUT='HEMY_WORK/views/out/'; os.makedirs(OUT,exist_ok=True); import importlib; from mathutils import Vector
SPEC=importlib.import_module(ARGS[0]); LISTS=[q for q in SPEC.VIEWS if len(ARGS)<2 or q['id'] in ARGS[1:]]; MESH=getattr(SPEC,'MESH',None)
if MESH: zb=np.load(MESH)
MACHINED,PRINTED,BELT_,PCB_=('machined',(.13,.34,.62),.55,.38),('printed',(.93,.42,.06),0.,.55),('belt v',(.05,.05,.055),0.,.7),('pcb v',(.03,.30,.16),0.,.4)
kind=getattr(SPEC,'kind',lambda n:'made' if n.startswith('PL-B') else 'printed' if n.startswith('PL-P') else 'bought')
_old=paint if getattr(SPEC,'PAINT','')=='mount' else paintb
def paintb(n,s,c):
    k=kind(n); q=MACHINED if k=='made' else PRINTED if k=='printed' else _old(n,s,c); return ('steel v',(.50,.53,.57),.85,.36) if q[0]=='steel' else ('wheel v',(.40,.43,.47),.8,.4) if q[0]=='wheel alu' else ('motor v',(.17,.18,.20),.2,.5) if q[0]=='motor' else q
def pale(name='pale'):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m=mat(name,(.80,.83,.86),0.,.7); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Alpha'].default_value=.22; return m
def solids(z,f,sel,cut):
    """like parts(), but every solid of a set for which cut() is true becomes an object of its own: (name, mesh, middle)"""
    P,T_,K,N,C=(z[k] for k in 'PTKNC'); k0=np.searchsorted(K,np.arange(len(N)+1))
    for i,n in enumerate(N):
        l,p,q=str(n).rsplit('|',2)
        if '@' in l or not sel(l) or not cut(l): continue
        t=T_[k0[i]:k0[i+1]]; u,inv=np.unique(t,return_inverse=True); X=P[u]; yield l,build(l,X,inv.reshape(-1,3),[mat(*f(l,int(q),C[i]))],np.zeros(len(t),int)),(X.min(0)+X.max(0))/2
def find(n,L):
    for q in L:
        if re.search(q[0],n): return q[1]
def view(v):
    az,el=v['cam']; r=studio(1000,1000,('#FFFFFF','#FFFFFF'),sky=.8); O={}; ghost=v.get('ghost',[])
    for n,me in parts(zb,paintb,lambda n:(find(n,v['moves']) is not None and not callable(find(n,v['moves']))) or find(n,ghost) is not None):
        g=find(n,ghost)
        if find(n,v['moves']) is None: me.materials.clear(); me.materials.append(pale()); o=put(me,r,T(*g),n); o['ghost']=1; continue
        o=put(me,r,T(*find(n,v['moves'])),n); O.setdefault(getattr(SPEC,'ref',lambda n:n.split(' ')[0])(n),[]).append(o)
    for n,me,c in solids(zb,paintb,lambda n:callable(find(n,v['moves'])),lambda n:True):       # sets whose solids do not all move the same way
        g=find(n,v['moves'])(*c)
        if g is not None: o=put(me,r,T(*g),n); O.setdefault(getattr(SPEC,'ref',lambda n:n.split(' ')[0])(n),[]).append(o)
    bpy.context.view_layer.update(); e_,a_=math.radians(el),math.radians(az); D=Vector((math.cos(e_)*math.cos(a_),math.cos(e_)*math.sin(a_),math.sin(e_))); X=Vector((-math.sin(a_),math.cos(a_),0)); Y=D.cross(X); u=[];t=[]
    for L in O.values():
        for o in L:
            p=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',p); p=p.reshape(-1,3)@np.array(o.matrix_basis.to_3x3()).T+np.array(o.matrix_basis.translation); u+=[(p@np.array(X)).min(),(p@np.array(X)).max()]; t+=[(p@np.array(Y)).min(),(p@np.array(Y)).max()]
    m=v.get('margin',7); U0,U1,V0,V1=min(u)-m,max(u)+m,min(t)-m,max(t)+m; k=min(v.get('long',1500)/max(U1-U0,V1-V0),v.get('ppm',6.)); w,h=round((U1-U0)*k/2)*2,round((V1-V0)*k/2)*2; at=X*((U0+U1)/2)+Y*((V0+V1)/2); sc=bpy.context.scene; sc.render.resolution_x,sc.render.resolution_y=int(w*Q),int(h*Q)
    lamps(at,az,2.1); camera(at,az,el,1500,ortho=U1-U0); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); P={}; ray=-D
    from bpy_extras.object_utils import world_to_camera_view as w2c
    for ref,L in O.items():
        best=[]
        for o in L:
            me=o.data; k=len(me.polygons); step=max(1,k//260); seen=[]
            for i in range(0,k,step):
                p=me.polygons[i]; q=o.matrix_world@p.center; hit,loc,_,_,ob,_=sc.ray_cast(dg,q-ray*20,ray,distance=60)
                if hit and ob==o and (loc-q).length<.02: c=w2c(sc,sc.camera,q); seen.append((c.x*w,(1-c.y)*h,p.area))
            if seen: a=np.array(seen); m=np.average(a[:,:2],axis=0,weights=a[:,2]+1e-9); j=int(np.argmin(np.hypot(*(a[:,:2]-m).T))); best.append((len(seen)/max(1,k/step),a[j,:2].round(1).tolist(),o.name))
            else: best.append((0,None,o.name))
        P[ref]=best
    json.dump(dict(size=[w,h],points=P),open(OUT+v['id']+'.json','w')); bad=[r_ for r_,b in P.items() if not any(q[1] for q in b)]; out=[(r_,q[1]) for r_,b in P.items() for q in b if q[1] and not(0<q[1][0]<w and 0<q[1][1]<h)]
    print('VIEW',v['id'],'numbers',len(P),'not visible',bad,'outside',out,'missing',[q[0] for q in v['parts'] if q[0] not in P],flush=True); shoot(v['id']+'-p')
def key(v):
    """where it is: the parts of the view in colour, the shell of the whole very pale round them"""
    k={**getattr(SPEC,'KEY',dict(size=(620,560),at=(-4,-22,18),dist=1100,lens=106,el=20)),**v.get('key',{})}; at=k['at']; r=studio(*k['size'],('#FFFFFF','#FFFFFF'),sky=.8); az=k.get('az',v['cam'][0]); drop=k.get('drop',getattr(SPEC,'KEYDROP',DROP+'|^Lead of|^Cable of|^Box:')); shell=getattr(SPEC,'KEYSHELL','.'); L=v['moves']
    for n,me in parts(zb,paintb,lambda n:not re.search(drop,n)):
        q=find(n,L); inside=q is not None and not callable(q)
        if not inside and (re.search(getattr(SPEC,'KEYHIDE','PL-P19'),n) or not re.search(shell,n)): continue
        if not inside: me.materials.clear(); me.materials.append(pale())
        put(me,r,None,n)
    for n,me,c in solids(zb,paintb,lambda n:callable(find(n,L)) and not re.search(drop,n),lambda n:True):
        if find(n,L)(*c) is not None: put(me,r,None,n)
    lamps(at,az,2.6); camera(at,az,k['el'],k['dist'],lens=k['lens']); shoot(v['id']+'-key')
for v in LISTS:
    if not os.environ.get('KEYONLY'): view(v)
    if not os.environ.get('NOKEY'): key(v)
