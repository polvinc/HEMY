"""small pictures of parts for the lists: Blender -b -P part_pictures.py -- <out folder> <colour: alu|print> <az> <el> file.stl ..."""
import bpy, sys, math, os, re
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]; out,col,az,el=A[0],A[1],math.radians(float(A[2])),math.radians(float(A[3]))
for f in A[4:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=48; sc.cycles.use_denoising=True; sc.render.resolution_x,sc.render.resolution_y=660,480; sc.view_settings.view_transform='Standard'
    bpy.ops.wm.stl_import(filepath=f); o=bpy.context.selected_objects[0]; o.data.shade_flat(); m=bpy.data.materials.new('m'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.86,.36,.08,1) if col=='print' else (.55,.60,.66,1); b.inputs['Roughness'].default_value=.55; b.inputs['Metallic'].default_value=0. if col=='print' else .35; o.data.materials.append(m)
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55; sc.render.film_transparent=True
    P=[o.matrix_world@v.co for v in o.data.vertices]; c=sum(P,Vector())/len(P); lo=Vector([min(p[i] for p in P) for i in range(3)]); hi=Vector([max(p[i] for p in P) for i in range(3)]); c=(lo+hi)/2; d=Vector((math.cos(el)*math.cos(az),math.cos(el)*math.sin(az),math.sin(el))); q=d.to_track_quat('Z','Y'); X,Y=q@Vector((1,0,0)),q@Vector((0,1,0)); L=(hi-lo).length
    u=[(p-c).dot(X) for p in P]; t=[(p-c).dot(Y) for p in P]; c=c+X*(max(u)+min(u))/2+Y*(max(t)+min(t))/2; s=max(max(u)-min(u),(max(t)-min(t))*660/480)*1.14
    cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.type='ORTHO'; cam.ortho_scale=s; co.location=c+d*L*4; co.rotation_euler=q.to_euler(); cam.clip_end=L*20
    for a,e,p in ((az+.9,.9,3.),(az-1.1,.5,1.2)): l=bpy.data.lights.new('l','SUN'); l.energy=p; l.angle=.3; lo_=bpy.data.objects.new('l',l); sc.collection.objects.link(lo_); lo_.rotation_euler=Vector((math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e))).to_track_quat('Z','Y').to_euler()
    sc.render.filepath=out+'/'+(re.sub(r'^(made|printed) ','',os.path.basename(f))[:6].split('.')[0].strip())+'~.png'; bpy.ops.render.render(write_still=True)
