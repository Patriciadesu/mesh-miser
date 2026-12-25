"""Picture sheet of a GLB: blender -b --factory-startup --python sheet.py -- final.glb views.json sheet.jpg
views.json: up to 6 of [[camera x,y,z],[target x,y,z],fov degrees], Z up."""
import bpy,sys,json,math,os,tempfile
import numpy as np
from mathutils import Vector
glb,vj,out=sys.argv[sys.argv.index('--')+1:];V=json.load(open(vj))[:6]
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=glb)
s=bpy.context.scene;s.render.engine='BLENDER_EEVEE';s.eevee.taa_render_samples=16;s.view_settings.view_transform='Standard'
s.render.threads_mode='FIXED';s.render.threads=4;W,H=520,500;s.render.resolution_x,s.render.resolution_y=W,H
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'].inputs;b[0].default_value=(.62,.7,.8,1);b[1].default_value=.75
L=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN'));s.collection.objects.link(L);L.data.energy=2.6;L.data.angle=.05
c=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));s.collection.objects.link(c);s.camera=c;c.data.clip_start=.02;c.data.clip_end=500
T=[]
with tempfile.TemporaryDirectory() as t:
    for i,(p,q,f) in enumerate(V):
        p,q=Vector(p),Vector(q);d=q-p;c.location=p;c.rotation_euler=d.to_track_quat('-Z','Y').to_euler();c.data.angle=math.radians(f)
        a=math.atan2(d.y,d.x)-.7;L.rotation_euler=Vector((math.cos(a),math.sin(a),-1.0)).to_track_quat('-Z','Y').to_euler()
        s.render.filepath=os.path.join(t,f'{i}.png');bpy.ops.render.render(write_still=True)
        m=bpy.data.images.load(s.render.filepath);T.append(np.array(m.pixels[:],np.float32).reshape(H,W,4))
n=3 if len(T)>4 else 2 if len(T)>1 else 1
while len(T)%n: T.append(np.ones((H,W,4),np.float32))
S=np.concatenate([np.concatenate(T[i:i+n],1) for i in range(0,len(T),n)][::-1],0)
m=bpy.data.images.new('s',S.shape[1],S.shape[0]);m.pixels.foreach_set(S.ravel());m.filepath_raw=out;m.file_format='JPEG';m.save()
