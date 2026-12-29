"""beautiful pictures of HEMY v2.1: Q=.4 SPP=32 Blender -b -P hero.py -- night portrait mount back"""
import sys
_s=open('HEMY_WORK/scope/rig.py').read(); exec(compile(_s[:_s.index("if __name__=='__main__':")].replace("for n,c in (json.load(open(S+'mesh/cables.json')).items() if gear else ()): line(c['line'],c['d'],F['DEC'],X('lead'))","pass"),'rig','exec'))
OUT=S+'hero/'; os.makedirs(OUT,exist_ok=True)
# finish chosen for the pictures: graphite and red metal, natural doors, black prints
GRAYA=('graphite',(.36,.375,.40),.8,.34); REDA=('red hero',(.74,.045,.06),.75,.30); NAT=('doors',(.80,.81,.83),1.,.33); PA=('print black',(.16,.16,.175),0.,.58); PURPLE=PA; TEAL=('base metal',(.50,.52,.55),.9,.30); TEAL2=('print base',(.17,.17,.185),0.,.55)
def world(kind):
    sc=bpy.context.scene; nt=sc.world.node_tree; N,L=nt.nodes,nt.links; bg=N['Background']
    if kind=='studio': bg.inputs[1].default_value=.16; return
    N.clear(); out=N.new('ShaderNodeOutputWorld'); bg=N.new('ShaderNodeBackground'); L.new(bg.outputs[0],out.inputs[0]); tc=N.new('ShaderNodeTexCoord'); g=tc.outputs['Generated']
    def M(op,a,b=None,c=None):
        n=N.new('ShaderNodeMath'); n.operation=op
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if isinstance(v,(int,float)): n.inputs[i].default_value=v
            else: L.new(v,n.inputs[i])
        return n.outputs[0]
    sp=N.new('ShaderNodeSeparateXYZ'); L.new(g,sp.inputs[0]); zz=M('MAXIMUM',sp.outputs[2],0.)
    dt=N.new('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; L.new(g,dt.inputs[0]); dt.inputs[1].default_value=GLOW; gl=M('MULTIPLY_ADD',M('POWER',M('MAXIMUM',dt.outputs['Value'],0.),5.),.92,.08); ex=lambda w:M('EXPONENT',M('MULTIPLY',zz,-1./w)); e1,e2,e3=M('MULTIPLY',ex(.030),gl),M('MULTIPLY',ex(.075),gl),ex(.22)
    cc=N.new('ShaderNodeCombineColor')
    for i,(k1,k2,k3,k0) in enumerate(((.80,.16,.030,.0016),(.27,.055,.050,.0034),(.07,.085,.115,.0105))): L.new(M('ADD',M('ADD',M('MULTIPLY',e1,k1),M('MULTIPLY',e2,k2)),M('MULTIPLY_ADD',e3,k3,k0)),cc.inputs[i])
    # stars, more of them and a haze along the Milky Way
    mw=N.new('ShaderNodeVectorMath'); mw.operation='DOT_PRODUCT'; L.new(g,mw.inputs[0]); mw.inputs[1].default_value=MILKY; band=M('EXPONENT',M('MULTIPLY',M('MULTIPLY',mw.outputs['Value'],mw.outputs['Value']),-26.)); tot=None
    for sc_,rad,s0,seed in ((95.,.034,9.,0.),(210.,.058,4.2,3.),(380.,.095,2.,7.)):
        mp=N.new('ShaderNodeMapping'); mp.inputs['Location'].default_value=(seed,seed*.7,seed*.3); L.new(g,mp.inputs[0]); v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=sc_; L.new(mp.outputs[0],v.inputs['Vector']); cs=N.new('ShaderNodeSeparateColor'); L.new(v.outputs['Color'],cs.inputs[0]); keep=M('GREATER_THAN',cs.outputs[0],M('MULTIPLY_ADD',band,-.35 if seed else -.1,.86)); q=M('MULTIPLY',M('MULTIPLY',M('LESS_THAN',v.outputs['Distance'],rad),keep),M('MULTIPLY',M('POWER',cs.outputs[1],3.),s0)); tot=q if tot is None else M('ADD',tot,q)
    ns=N.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=5.; ns.inputs['Detail'].default_value=9.; ns.inputs['Roughness'].default_value=.62; L.new(g,ns.inputs['Vector']); hz=M('MULTIPLY',M('MULTIPLY',band,M('POWER',ns.outputs['Fac'],3.2)),.55); up=M('MINIMUM',M('MAXIMUM',M('MULTIPLY',M('SUBTRACT',sp.outputs[2],.05),4.),0.),1.)
    st=N.new('ShaderNodeCombineColor'); tt=M('MULTIPLY',up,M('ADD',tot,hz)); [L.new(M('MULTIPLY',tt,k),st.inputs[i]) for i,k in enumerate((.82,.90,1.12))]; ad=N.new('ShaderNodeMix'); ad.data_type='RGBA'; ad.blend_type='ADD'; ad.inputs['Factor'].default_value=1.; L.new(cc.outputs[0],ad.inputs['A']); L.new(st.outputs[0],ad.inputs['B']); L.new(ad.outputs['Result'],bg.inputs[0]); bg.inputs[1].default_value=SKY
GLOW,MILKY,SKY=(-.75,.66,0),(.80,.35,-.48),1.
def rock(z,az):
    """stony ground with relief, and two lines of hills"""
    n=420; u=np.linspace(-1,1,n); u=np.sign(u)*np.abs(u)**2.2*26000; X_,Y_=np.meshgrid(u,u); rg=np.random.default_rng(3); H=np.zeros_like(X_)
    for k in range(46): f=10**rg.uniform(-3.9,-1.9); a=rg.uniform(0,2*np.pi); H+=np.sin(X_*f*np.cos(a)*6.28+Y_*f*np.sin(a)*6.28+rg.uniform(0,6.28))*.55/f**.72*.02
    d=np.hypot(X_,Y_); H*=np.clip((d-450)/1600,.06,1); P=np.stack([X_,Y_,H*1.1+z],-1).reshape(-1,3); i=np.arange(n*n).reshape(n,n); a,b,c,e=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel(); m=mat('ground',(.20,.185,.17),0,.95); T3=np.concatenate([np.stack([a,b,c],1),np.stack([a,c,e],1)])
    N,L=m.node_tree.nodes,m.node_tree.links; tc=N.new('ShaderNodeTexCoord'); b_=N['Principled BSDF']; mu=N.new('ShaderNodeTexNoise'); mu.inputs['Scale'].default_value=.9; mu.inputs['Detail'].default_value=14; mu.inputs['Roughness'].default_value=.68; vo=N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=2.6; vo.feature='SMOOTH_F1'; L.new(tc.outputs['Object'],mu.inputs['Vector']); L.new(tc.outputs['Object'],vo.inputs['Vector']); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.01,.01,.01); L.new(tc.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],mu.inputs['Vector']); L.new(mp.outputs[0],vo.inputs['Vector'])
    s=N.new('ShaderNodeMath'); s.operation='MULTIPLY_ADD'; s.inputs[1].default_value=-.45; L.new(vo.outputs['Distance'],s.inputs[0]); L.new(mu.outputs['Fac'],s.inputs[2]); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.9; bp.inputs['Distance'].default_value=.35; L.new(s.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b_.inputs['Normal']); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(.018,.017,.016,1); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].color=(.10,.088,.075,1); r.color_ramp.elements[1].position=.75; L.new(mu.outputs['Fac'],r.inputs[0]); L.new(r.outputs[0],b_.inputs['Base Color'])
    root=bpy.data.objects['ROOT']; put(build('ground',P,T3,[m],None,180),root)
    for D_,h0,col,sd in ((90000,5200,(.050,.055,.085),1),(46000,1700,(.016,.018,.028),5)):
        rg=np.random.default_rng(sd); k=1400; a=np.linspace(0,2*np.pi,k); h=sum(rg.uniform(.3,1)/f**.95*np.sin(a*f+rg.uniform(0,6.28)) for f in range(3,190)); h=(h-h.min())/(h.max()-h.min())*h0+h0*.25; p=np.concatenate([np.stack([D_*np.cos(a),D_*np.sin(a),np.full(k,z-3000.)],1),np.stack([D_*np.cos(a),D_*np.sin(a),z+h],1)]); j=np.arange(k-1); t=np.concatenate([np.stack([j,j+1,j+1+k],1),np.stack([j,j+1+k,j+k],1)]); hm=bpy.data.materials.new('hill%d'%sd); hm.use_nodes=True; q=hm.node_tree; q.nodes.clear(); em=q.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(*col,1); o_=q.nodes.new('ShaderNodeOutputMaterial'); q.links.new(em.outputs[0],o_.inputs[0]); put(build('hill',p,t,[hm]),root)
def floor(z,col=(.05,.05,.055),rough=.32): o=primitive('box',(-30000,-30000,z-10,30000,30000,z),spec=('floor d',col,0.,rough),parent=bpy.data.objects['ROOT']); o.modifiers.clear(); return o
def wall(az,d,z,c0,c1,at,size=2600.,pw=1.):
    """backdrop: a soft round glow behind the mount"""
    a=math.radians(az+180); me=bpy.data.meshes.new('wall'); s=16000; me.from_pydata([(-s,-s,0),(s,-s,0),(s,s,0),(-s,s,0)],[],[(0,1,2,3)]); m=bpy.data.materials.new('wall'); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; N.clear(); tc=N.new('ShaderNodeTexCoord'); vm=N.new('ShaderNodeVectorMath'); vm.operation='LENGTH'; L.new(tc.outputs['Object'],vm.inputs[0]); mr=N.new('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHERSTEP'; mr.inputs[1].default_value=0; mr.inputs[2].default_value=size; L.new(vm.outputs['Value'],mr.inputs[0]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color=(*lin(c0),1); r.color_ramp.elements[1].color=(*lin(c1),1); L.new(mr.outputs[0],r.inputs[0]); e=N.new('ShaderNodeEmission'); L.new(r.outputs[0],e.inputs[0]); e.inputs[1].default_value=pw; o=N.new('ShaderNodeOutputMaterial'); L.new(e.outputs[0],o.inputs[0]); me.materials.append(m)
    ob=put(me,bpy.data.objects['ROOT']); n=Vector((-math.cos(a),-math.sin(a),0)); ob.matrix_basis=Matrix.Translation((at[0]+d*math.cos(a),at[1]+d*math.sin(a),z))@n.to_track_quat('Z','Y').to_matrix().to_4x4(); ob.visible_glossy=False; ob.visible_diffuse=False; return ob
def strip(at,az,el,d,w,h,p,col=(1,1,1)):
    a,e=math.radians(az),math.radians(el); o=light('AREA',(d*math.cos(a)*math.cos(e),d*math.sin(a)*math.cos(e),d*math.sin(e)),w,p,col,at=at); o.data.shape='RECTANGLE'; o.data.size=w*U; o.data.size_y=h*U; return o
def dof(at,f): c=bpy.context.scene.camera; c.data.dof.use_dof=True; bpy.context.view_layer.update(); c.data.dof.focus_distance=(c.matrix_world.translation-Vector(at)*U).length; c.data.dof.aperture_fstop=f
from mathutils import Vector
def begin(w,h,kind,look='AgX - Medium High Contrast',exp=0.,**k):
    r0=studio(w,h,sky=.3); sc=bpy.context.scene; sc.render.film_transparent=False; sc.view_settings.view_transform='AgX'; sc.view_settings.look=look; sc.view_settings.exposure=exp; sc.cycles.max_bounces=6; world(kind); r,F=rig(**k); r.parent=r0; bpy.context.view_layer.update(); return r,F
def tail(F):
    """the 12 V cable of the mount goes on down behind the tripod"""
    for c in CAB:
        if c['key']!='supply': continue
        for w in c['wires']:
            a,b=np.array(w['points'][-2],float),np.array(w['points'][-1],float); m=np.linalg.inv(MB); g=(MB@np.r_[b,1])[:3]; d=(b-a)/np.linalg.norm(b-a); P=[b]+[(m@np.r_[g+np.array(q),1])[:3] for q in((2,3,-40),(-6,6,-130),(-10,4,-260),(-4,0,-420),(0,0,-700))]; u=np.linspace(0,len(P)-1,90); line(cr(np.array(P),u).tolist(),w['d'],F['fix'],mat('wire '+w['colour'],W[w['colour']],0.,.42))
def night():
    r,F=begin(1920,2400,'night',exp=.65,ra=-38,dec=30,pier=True); at=(-25,30,-105); az=-52; camera(at,az,-2.5,3700,lens=78); rock(-800,az) if not os.environ.get('SKY') else None; C=(0,0,60)
    strip(C,az+58,30,2600,1100,1100,2600,(.80,.88,1)); strip(C,az-62,10,2600,700,1500,1100,(.72,.83,1)); strip(C,az+150,14,2800,500,1700,3600,(1,.62,.36)); strip(C,az-140,40,2600,500,1400,2200,(.62,.78,1)); strip((0,3500,-800),az+180,75,5200,7000,5000,2600,(.52,.60,.95)); dof((0,-60,60),1.2); shoot('night')
def portrait():
    r,F=begin(2400,1800,'studio',exp=.2,ra=-30,dec=18,pier=True); at=(-38,20,75); az=-42; camera(at,az,9,1900,lens=112); wall(az,3200,at[2]+60,(.30,.345,.41),(.030,.034,.042),at,1500); C=(0,20,70)
    strip(C,az+38,48,1100,520,520,330,(1,.985,.96)); strip(C,az-118,18,1100,170,1200,420,(.80,.89,1)); strip(C,az+122,24,1100,170,1200,520,(1,.90,.78)); strip(C,az-48,2,1200,500,900,170,(.90,.95,1)); dof((25,-45,75),2.2); shoot('portrait')
def mount_only():
    r,F=begin(2400,2000,'studio',exp=.2,ra=0,dec=0,scope=False,tripod='ZWO_PE200_pier_extension',pier=False); at=(40,35,92); az=-36; camera(at,az,13,1700,lens=112); wall(az,3200,at[2]+60,(.34,.38,.44),(.036,.040,.048),at,1500); C=(20,30,90)
    strip(C,az+40,50,1000,520,520,290,(1,.985,.96)); strip(C,az-118,18,1000,170,1200,390,(.80,.89,1)); strip(C,az+122,24,1000,170,1200,470,(1,.90,.78)); strip(C,az-50,0,1200,500,900,150,(.90,.95,1)); dof((40,-20,90),3.5); shoot('mount')
def top():
    r,F=begin(2400,1800,'studio',exp=.2,ra=-22,dec=22,pier=True); at=(-120,50,190); az=-142; camera(at,az,17,2300,lens=88); wall(az,3400,at[2]+60,(.30,.345,.41),(.030,.034,.042),at,1700); C=(-90,40,170)
    strip(C,az+42,48,1300,600,600,240,(1,.985,.96)); strip(C,az-118,18,1300,200,1300,280,(.80,.89,1)); strip(C,az+122,24,1300,200,1300,330,(1,.90,.78)); strip(C,az-45,6,1400,420,700,60,(.90,.95,1)); dof((-190,20,170),2.5); shoot('top')
def rear():
    r,F=begin(2400,1900,'studio',exp=.2,ra=-30,dec=18,pier=True); at=(-5,25,72); az=12; camera(at,az,15,2000,lens=100); wall(az,3200,at[2]+60,(.34,.38,.44),(.036,.040,.048),at,1700); C=(0,25,90)
    strip(C,az+40,50,1100,520,520,330,(1,.985,.96)); strip(C,az-118,18,1100,170,1200,420,(.80,.89,1)); strip(C,az+122,24,1100,170,1200,520,(1,.90,.78)); strip(C,az-45,2,1300,500,900,190,(.90,.95,1)); dof((40,-10,90),2.2); shoot('rear')
def body():
    r,F=begin(2400,1800,'studio',exp=.2,ra=0,dec=0,scope=False,pier=True); tail(F); at=(20,92,58); az=30; camera(at,az,15,1700,lens=100); wall(az,3200,at[2]+60,(.34,.38,.44),(.036,.040,.048),at,1500); C=(20,30,90)
    strip(C,az+40,50,1000,520,520,290,(1,.985,.96)); strip(C,az-118,18,1000,170,1200,390,(.80,.89,1)); strip(C,az+122,24,1000,170,1200,470,(1,.90,.78)); strip(C,az-45,0,1200,500,900,170,(.90,.95,1)); dof((60,10,90),3.2); shoot('body')
def gear():
    r,F=begin(2400,1900,'studio',exp=.2,ra=-30,dec=18,pier=True); at=(-120,-30,175); az=-88; camera(at,az,16,2100,lens=88); wall(az,3200,at[2]+60,(.34,.38,.44),(.036,.040,.048),at,1700); C=(-60,0,150)
    strip(C,az+40,50,1100,520,520,330,(1,.985,.96)); strip(C,az-118,18,1100,170,1200,420,(.80,.89,1)); strip(C,az+122,24,1100,170,1200,520,(1,.90,.78)); strip(C,az-45,2,1300,500,900,190,(.90,.95,1)); dof((-150,-40,170),2.5); shoot('gear')
def turnround():
    for scope,L in ((True,(-95,-10,25,70,125,195)),(False,(-80,30,70,130,200,250))):
        for az in L:
            r,F=begin(1500,1300,'studio',exp=.2,ra=-30 if scope else 0,dec=18 if scope else 0,pier=scope,scope=scope,**({} if scope else dict(tripod='ZWO_PE200_pier_extension'))); at=(-10,25,110); camera(at,az,14,2100,lens=80 if scope else 105); wall(az,3200,at[2]+60,(.34,.38,.44),(.036,.040,.048),at,1700); C=(0,25,100)
            strip(C,az+40,50,1100,520,520,330,(1,.985,.96)); strip(C,az-118,18,1100,170,1200,420,(.80,.89,1)); strip(C,az+122,24,1100,170,1200,520,(1,.90,.78)); strip(C,az-50,0,1300,500,900,170,(.90,.95,1)); shoot('t%d_%d'%(scope,az))
for a in sys.argv[sys.argv.index('--')+1:]: dict(turnround=turnround,rear=rear,body=body,gear=gear,night=night,portrait=portrait,mount=mount_only,top=top)[a]()
