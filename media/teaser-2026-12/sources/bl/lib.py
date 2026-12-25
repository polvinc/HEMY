"""Blender helpers: library of meshes, materials, wires, mounts. 1 unit = 100 mm."""
import bpy,json,math,os,sys,glob
import numpy as np
from mathutils import Matrix,Vector
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
SC=json.load(open(S+'mesh/scene.json')); CAB=json.load(open(S+'../../../freecad/tools/json/cables.json'))
sys.path.insert(0,S+'../../../freecad/tools')
U=.01
def srgb(c): return tuple(((x/12.92) if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c[:3])
_m={}
def mat(name,col,metal=0.,rough=.5,emit=0.,coat=0.):
    if name in _m: return _m[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; c=(*srgb(col),1)
    b.inputs['Base Color'].default_value=c; b.inputs['Metallic'].default_value=metal; b.inputs['Roughness'].default_value=rough
    if coat: b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.15
    if emit: b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=emit
    m.diffuse_color=c; _m[name]=m; return m
FIN=dict(alu=((.80,.81,.83),1.,.36),noir=((.27,.28,.31),.65,.40),gris=((.36,.38,.42),.85,.40),acier=((.72,.73,.75),1.,.26),laiton=((.88,.68,.30),1.,.28))
def fin(n): return mat('F_'+n,*FIN[n])
KITC=dict(v21=(.86,.10,.13),v21c=(.98,.42,.36),v22=(.10,.33,.92),v22c=(.40,.66,1.),v23=(.10,.68,.33),v23c=(.42,.86,.54),v24=(.02,.56,.60),v24c=(.36,.88,.86),v25=(.52,.22,.82),v25c=(.77,.58,.97),v26=(1.,.66,.04),v26c=(1.,.84,.40))
def xray(col=(.30,.55,1.),k=.40,p=2.6,name='xray'):
    if name in _m: return _m[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); mx=N.new('ShaderNodeMixShader'); tr=N.new('ShaderNodeBsdfTransparent'); em=N.new('ShaderNodeEmission'); lw=N.new('ShaderNodeLayerWeight'); pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=p; mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY_ADD'; mu.inputs[1].default_value=k; mu.inputs[2].default_value=.010
    lw.inputs[0].default_value=.35; em.inputs[0].default_value=(*srgb(col),1); em.inputs[1].default_value=.8; L.new(lw.outputs['Facing'],pw.inputs[0]); L.new(pw.outputs[0],mu.inputs[0]); L.new(mu.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(em.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],o.inputs[0]); m.surface_render_method='BLENDED'; _m[name]=m; return m
def kitm(k): return mat('K_'+k,KITC[k],.0 if k.endswith('c') else .55,.5 if k.endswith('c') else .34)
import monture as mt
OVER={'A01':'alu','A02':'alu','A03':'noir','A04':'noir','A05':'noir','A06':'noir','A07':'gris','A08':'gris','A09':'noir','A10':'gris','A11':'gris','A12':'alu','A13':'gris','C10':'noir','cube_m3':'noir','vixen':'noir','B02':'noir','red_corps':'acier'}
INV={tuple(round(x,3) for x in v):k for k,v in mt.C.items()}
def matcol(c):
    k=INV.get(tuple(round(float(x),3) for x in c))
    if k in KITC: return kitm(k)
    if k in('acier','acier_fonce'): return mat('C_'+k,c,1.,.3)
    if k=='visserie': return mat('C_vis',(.62,.63,.66),1.,.28)
    if k in('laiton','bronze'): return mat('C_'+k,(.88,.68,.30) if k=='laiton' else (.80,.58,.36),1.,.3)
    if k in('moteur','noir','courroie'): return mat('C_'+k,(.10,.10,.11),0.,.5)
    if k: return mat('C_'+k,c,0.,.45)
    q=tuple(round(float(x)*16)/16 for x in c); g=max(q)-min(q)<.07 and .4<q[0]<.9
    return mat('X_%g_%g_%g'%q,q,.8 if g else 0.,.35 if g else .5)
_me={}
def fn(k): return S+'mesh/'+k.replace(':','_')+('_up' if k in('B01','B02','B03') else '')+'.npz'
def newmesh(name,v,t,c,force=None,p=None,smooth=30):
    me=bpy.data.meshes.new(name); n=len(t); me.vertices.add(len(v)); me.vertices.foreach_set('co',np.asarray(v,'f4').ravel()); me.loops.add(3*n); me.loops.foreach_set('vertex_index',np.asarray(t,'i4').ravel()); me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(0,3*n,3,dtype='i4'))
    if force: me.materials.append(force)
    else:
        q=np.round(c,3); uc,inv=np.unique(q,axis=0,return_inverse=True); mi=[]; ms=[]
        for x in uc:
            m=matcol(x)
            if m not in ms: ms.append(m)
            mi.append(ms.index(m))
        for m in ms: me.materials.append(m)
        me.polygons.foreach_set('material_index',np.array(mi,'i4')[inv.reshape(-1)])
    me.update(calc_edges=True); me.validate(); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.set_sharp_from_angle(angle=math.radians(smooth)); return me
def savedec(k,me,dk,d):
    os.makedirs(os.path.dirname(dk),exist_ok=True); n=len(me.polygons); v=np.empty(3*len(me.vertices),'f4'); me.vertices.foreach_get('co',v); t=np.empty(len(me.loops),'i4'); me.loops.foreach_get('vertex_index',t); mi=np.empty(n,'i4'); me.polygons.foreach_get('material_index',mi)
    if len(t)!=3*n: print('pas des triangles',k); return
    q=np.round(d['c'],3); uc=np.unique(q,axis=0); ms=[m.name for m in me.materials]; first={}
    for x in uc: first.setdefault(matcol(x).name,x)
    C=np.array([first.get(m,uc[0]) for m in ms],'f4'); np.savez(dk,v=v.reshape(-1,3),t=t.reshape(-1,3),c=C[mi])
DECI={'red_sortie':.12,'red_onde':.14,'red_corps':.2,'pcb01':.4,'c22':.12,'moteur':.3,'moteur23':.3,'fils_in':.4,'fils_platine':.4,'fils_saddle':.4,'fils_bride':.4,'frein':.3,'cheminee':.3,'poids':.6}|{k:.35 for k in 's04 s05 s06 s08 s10 s11 s12 s13 s14 s15 s16 s17 s18 s18a s19 s23 s07'.split()}
def mesh(k,force=None):
    kk=(k,force.name if force else None)
    if kk in _me: return _me[kk]
    dk=S+'mesh/dec/'+os.path.basename(fn(k)); pre=k in DECI and os.path.exists(dk); d=np.load(dk if pre else fn(k)); f=force or (fin(OVER[k]) if k in OVER else None); me=newmesh(k,d['v'],d['t'],d['c'],f)
    if k in DECI and not pre:
        o=bpy.data.objects.new('tmp',me); bpy.context.scene.collection.objects.link(o); md=o.modifiers.new('d','DECIMATE'); md.ratio=DECI[k]; dg=bpy.context.evaluated_depsgraph_get(); m2=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); me=m2; me.name=k; savedec(k,me,dk,d)
    _me[kk]=me; return me
def M4(r): return Matrix([list(r[0]),list(r[1]),list(r[2]),[0,0,0,1]])
def link(o,parent=None,col=None):
    (col or bpy.context.scene.collection).objects.link(o)
    if parent: o.parent=parent
    return o
def empty(n,parent=None,m=None):
    o=bpy.data.objects.new(n,None); o.empty_display_size=.01; link(o,parent)
    if m is not None: o.matrix_basis=m
    return o
# ---- wires
def spline(P,n=9):
    """natural cubic spline through the points, chord length"""
    P=np.array(P,float); N=len(P)
    if N<3: return P
    h=np.sqrt(np.linalg.norm(np.diff(P,axis=0),axis=1)); h[h<1e-6]=1e-6; A=np.zeros((N,N)); B=np.zeros((N,3)); A[0,0]=A[-1,-1]=1
    for i in range(1,N-1): A[i,i-1:i+2]=h[i-1],2*(h[i-1]+h[i]),h[i]; B[i]=6*((P[i+1]-P[i])/h[i]-(P[i]-P[i-1])/h[i-1])
    m=np.linalg.solve(A,B); out=[]
    for i in range(N-1):
        for q in range(n):
            u=q/n*h[i]; a=(h[i]-u); out.append(m[i]*a**3/(6*h[i])+m[i+1]*u**3/(6*h[i])+(P[i]/h[i]-m[i]*h[i]/6)*a+(P[i+1]/h[i]-m[i+1]*h[i]/6)*u)
    out.append(P[-1]); return np.array(out)
WC=dict(bleu=(.10,.35,1.),rouge=(.95,.06,.08),vert=(.08,.72,.26),jaune=(1.,.82,.04),blanc=(.95,.95,.93),gris=(.62,.64,.68),noir=(.09,.09,.10),beige=(.80,.66,.45),acier=(.7,.7,.72))
def wire(name,P,d,colr,parent,closed=False,res=2):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; sp=cu.splines.new('POLY'); Q=np.asarray(P); sp.points.add(len(Q)-1); sp.points.foreach_set('co',np.hstack([Q,np.ones((len(Q),1))]).astype('f4').ravel()); sp.use_cyclic_u=closed; sp.use_smooth=True
    cu.bevel_depth=d/2; cu.bevel_resolution=res; cu.use_fill_caps=True; cu.materials.append(mat('W_'+colr,WC[colr],0.,.42)); o=bpy.data.objects.new(name,cu); return link(o,parent)
def cable(key,parent):
    """one cable of json/cables.json: key '20:cab_x' or '2k:cab_x'"""
    f='parts/cables/Cables v2.0' if key.startswith('20:') else 'parts/cables/Cables kits'; c=next(x for x in CAB[f] if x['cle']==key[3:]); out=[]
    if 'fils' in c:
        for w in c['fils']: out.append(wire(key+'|'+w['nom'],spline(w['points']),w['d'],w['couleur'],parent))
    elif 'contour' in c:
        P=[(x,y,c['z']+c['b']/2) for x,y in c['contour']]; o=wire(key,P,1.6,'noir',parent,True,1); out.append(o)
    for o in out: o['key']=key; o['se']=parent.name; o['home']=list(o.location)
    return out
class Obj(dict):
    __getattr__=dict.__getitem__
def group(se,parent,m=None,only=None,skip=(),vis=True,name=None,force=None):
    """sub-assembly: an empty and its parts. Returns {key:[objects]}"""
    s=SC['se'][se]; e=empty(name or se,parent,m); R=Obj(e=e,P=Obj(),V=Obj()); L=[(k,l,M,0) for k,l,M in s['parts']]+([(k,l,M,1) for k,l,M in s['vis']] if vis else [])
    for sub,pl in s['sub']:
        if sub in skip: continue
        q=SC['se'][sub]; L+=[(k,l,[mt.mul(pl,x) for x in M],0) for k,l,M in q['parts']]+([(k,l,[mt.mul(pl,x) for x in M],1) for k,l,M in q['vis']] if vis else [])
    for k,l,Ms,v in L:
        if (only and k not in only) or k in skip: continue
        if se=='pied' and 's08v' in skip and k=='s08': continue
        if k[:3] in('20:','2k:'): R.P.setdefault(k,[]).extend(cable(k,e)); continue
        if not os.path.exists(fn(k)): print('ABSENT',k); continue
        me=mesh(k,force)
        for x in Ms:
            o=bpy.data.objects.new(f'{se}.{k}',me); link(o,e); o.matrix_basis=M4(x); o['key']=k; o['label']=l; R[('P','V')[v]].setdefault(k,[]).append(o); o['home']=list(o.location)
    return R
def mount(kind='v20',parent=None,base=False,m=None,skipse=(),skip=()):
    """complete mount. kind v20|kits. Returns groups and the axes RA and DEC (empties, rotate .rotation_euler[2] and [0])"""
    root=empty('MOUNT_'+kind,parent,m); fx=empty('FIX',root); ra=empty('RA',root); dec=empty('DEC',ra,Matrix.Translation((0,0,70))); dz=empty('DECo',dec,Matrix.Translation((0,0,-70))); G=Obj(root=root,ra=ra,dec=dec,g=Obj())
    for k in SC['haut'][kind]:
        if k in skipse: continue
        par=fx if k.startswith('pied') else dz if k in('platine','plat22') else ra; kk='pied24' if (base and k=='pied21') else k; G.g[k]=group(kk,par,skip=skip)
    return G
def asm(npz,parent=None,name='asm',colmap=None,drop=None,smooth=30,m=None):
    """a whole STEP assembly as one object per colour set"""
    d=np.load(S+'mesh/'+npz+'.npz'); t,c=d['t'],d['c'].copy(); n=[str(x) for x in d['n']]; keep=np.ones(len(t),bool)
    if drop:
        bad=np.array([drop(x) for x in n]); keep=~bad[d['p']]
    if colmap: c=colmap(c,d['p'],n)
    # weld the vertices of each part
    me=newmesh(name,d['v'],t[keep],c[keep],smooth=smooth); o=bpy.data.objects.new(name,me); link(o,parent)
    if m is not None: o.matrix_basis=m
    return o
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear(); _me.clear(); return bpy.context.scene
def ease(x): x=min(1,max(0,x)); return x*x*x*(x*(6*x-15)+10)
def eo(x,p=3): x=min(1,max(0,x)); return 1-(1-x)**p
def ramp(t,a,b): return (t-a)/(b-a) if b>a else float(t>=a)
