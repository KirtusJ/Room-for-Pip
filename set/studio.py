"""Blender 4.3.2. Assemble an editable working set from the locked Humboldt shoot."""
import bpy as b,numpy as np, math, os
from mathutils import Vector
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True)
scene=b.context.scene
scene.name='Room for Pip • The portrait room'
scene.render.engine='CYCLES';scene.cycles.samples=96;scene.cycles.use_denoising=False;scene.cycles.use_preview_denoising=False
scene.render.resolution_x=1920; scene.render.resolution_y=1080
scene.render.resolution_percentage=100;scene.render.fps=24;scene.frame_start=1;scene.frame_end=4320
scene.view_settings.look='AgX - Medium High Contrast'
scene.world=b.data.worlds.new('Teal ambience')
scene.world.use_nodes=True
scene.world.node_tree.nodes.get('Background').inputs[0].default_value=(.054,.104,.17,1)
scene.world.node_tree.nodes.get('Background').inputs[1].default_value=.38
def group(label):
 c=b.data.collections.new(label);scene.collection.children.link(c);return c
theatre=group('01   /   Drawing room')
regent=group('02   /   Regent')
emp=group('03   /   The Empress')
pip=group('04   /   Pip')
props=group('05   /   Pip’s camera')
unit=group('06   /   Photography')
light=group('07   /   Studio lights')
def place(n,label,data,c):
 o=b.data.objects.new(label,data)
 c.objects.link(o)
 if data is None:o.empty_display_size=.18
 if n!=-1:o['Humboldt joint']=int(n)
 return o
def fc(block,prop,values):
 vals=np.asarray(values)
 if vals.ndim==1:vals=vals[:,None]
 scalar=vals.shape[1]==1
 if scalar:setattr(block,prop,float(vals[0,0]))
 else:setattr(block,prop,vals[0])
 for dim in range(vals.shape[1]):
  a=vals[:,dim]; keys=np.r_[0,np.flatnonzero(a[1:]!=a[:-1])+1]
  if len(keys)==1:continue
  ad=block.animation_data_create()
  if not ad.action:ad.action=b.data.actions.new('On twos   /   '+block.name)
  curve=ad.action.fcurves.new(prop,index=dim)
  curve.keyframe_points.add(len(keys))
  curve.keyframe_points.foreach_set('co',np.column_stack((2*keys+1,a[keys])).astype('f').ravel())
  for point in curve.keyframe_points:point.interpolation='CONSTANT'
  curve.update()
z=np.load('work/set.npz')
v=z['v'];tri=z['f'];paints=z['m'];poses=z['pose'];links=z['links']
mats={}
colorNames='Amethyst|Catchlight|Mandarin|Honey|Old gold|Champagne|Lilac|Lagoon|Porcelain|Pilot light|Midnight|Sapphire|Brass|Obsidian|Moonstone|Tourmaline|Black cherry|Cranberry|Rose gold|Coral|Damson|Unused|Velvet|Damask|Walnut|Cherrywood|Chased brass|Gilt edge|Claret|Red silk|Oxblood|Navy wool|Teal wool|Embroidery|Rug hem|Dark teal|Lamp|Light|Frame|Night|Vermilion|Amber|Peacock|Oxford|Shutter|Cream|Orange|Sienna|Lens|Glass|Counter|Flash|Bellows|Sepia|Ink|Release|Panel|Signal'.split('|')
for j in np.unique(v[:,7].astype(int)):
 m=b.data.materials.new(colorNames[j]);m.use_nodes=True
 bs=m.node_tree.nodes['Principled BSDF'];rgba=tuple(paints[0,j,:3])+(1.,)
 m.diffuse_color=rgba;bs.inputs['Base Color'].default_value=rgba
 metal,rough,lum=paints[0,j,3],paints[1,j,0],paints[1,j,1]
 m.metallic=float(metal);m.roughness=max(.075,rough)
 bs.inputs['Metallic'].default_value=metal;bs.inputs['Roughness'].default_value=max(.075,rough)
 bs.inputs['Coat Weight'].default_value=.24 if rough<.45 else .05
 if lum>0:
  bs.inputs['Emission Color'].default_value=rgba;bs.inputs['Emission Strength'].default_value=lum
 mats[j]=m
def info(j):
 royal=['Root','Escapement','Head','Left flipper','Right flipper','Key','Left eye','Right eye','Left slipper','Right slipper','Lower bill','Pointer','Crown']
 if 10<=j<=22:return regent,'Regent  /  '+royal[j-10]
 if 30<=j<=42:return emp,'Empress  /  '+royal[j-30]
 if 50<=j<=61:return pip,'Pip  /  '+['Root','Breast','Head','Left wing','Right wing','Left eye','Right eye','Left foot','Right foot','Key','Lower bill','Cap'][j-50]
 if 70<=j<=78:return props,'Photo  /  '+['Tripod & box','Bellows','Bulb','Button','Lamp I','Lamp II','Lamp III','Lamp IV','Lamp V'][j-70]
 return theatre,{0:'Inlaid floor & carpet',95:'Sunburst clock',96:'Minute hand',100:'Stage wall',101:'Opposite wall',102:'Side wall A',103:'Side wall B'}.get(j,'Wall lamp '+str(j))
nodes={}
boneids=v[:,6].astype(int)
assert np.all(boneids[tri]==boneids[tri[:,0:1]])
for idx,(j,parent) in enumerate(links):
 c,title=info(j)
 ids=np.flatnonzero(boneids==j);me=None
 if ids.size:
  loc=v[ids,:3];norm=v[ids,3:6]
  f=np.searchsorted(ids,tri[boneids[tri[:,0]]==j])
  n=np.cross(loc[f[:,1]]-loc[f[:,0]],loc[f[:,2]]-loc[f[:,0]])
  flip=(n*norm[f].mean(axis=1)).sum(axis=1)<0
  f[flip]=f[flip,::-1]
  me=b.data.meshes.new(title);me.from_pydata(loc.tolist(),[],f.tolist());me.update()
  codes=v[ids,7].astype(int)[f[:,0]]
  palette=np.unique(codes)
  for k in palette:me.materials.append(mats[k])
  me.polygons.foreach_set('material_index',np.searchsorted(palette,codes).astype('i'))
  me.polygons.foreach_set('use_smooth',np.ones(len(f),dtype=bool))
  me.normals_split_custom_set_from_vertices(norm.tolist())
 o=place(j,title,me,c);nodes[j]=o
 p=poses[idx]
 fc(o,'location',p[:,:3]);fc(o,'rotation_euler',p[:,3:6]);fc(o,'scale',p[:,6:])
for j,parent in links:
 if parent>0:nodes[j].parent=nodes[parent]
camera=b.data.cameras.new('36 mm gate')
cam=place(-1,'Episode 01   /   Taking lens',camera,unit)
camera.sensor_width=36;camera.sensor_fit='HORIZONTAL';camera.clip_end=100
camera.passepartout_alpha=1;camera.show_passepartout=True
scene.camera=cam
q=z['cam']
fc(cam,'location',q[:,:3]*.001)
cam.rotation_mode='QUATERNION'
fc(cam,'rotation_quaternion',np.array([tuple(Vector(t[3:6]-t[:3]).to_track_quat('-Z','Y')) for t in q]))
fc(camera,'lens',q[:,6]/10)
fc(camera,'clip_start',q[:,7]*.001)
def lamp(name,p,point,color,power,w):
 data=b.data.lights.new(name,'AREA');o=place(-1,name,data,light)
 o.location=p;o.rotation_euler=(Vector(point)-Vector(p)).to_track_quat('-Z','Y').to_euler()
 data.energy=power;data.color=color;data.shape='DISK';data.size=w
lamp('Warm key',(-4,-5,7),(0,-1,1.7),(1,.79,.59),1110,5.8)
lamp('Sky',(4,-3,6),(0,0,1.5),(.58,.78,1),680,4)
lamp('Footlights',(-1,-8,4),(0,-3,1.9),(1,.87,.77),496,4.1)
lamp('Copper rim',(1,2,6),(0,0,2),(1,.65,.32),920,3.2)
lamp('Pip’s pool',(0,-4,4.5),(1,-7.5,1.2),(1,.84,.74),473,3.5)
names='Overture|The sitters|Pip|Across the room|Crown|Her verdict|Release|Five lights|Hold|Print I|An imitation|Alone|The mark|Invitation|Who, me?|Yes|Another go|Run|Losing steam|One light|Too far|Print II|An idea|Stalled|Help arrives|Winding|Just one more|Spring|Back to the rug|Ready|Tension|Go|Skid|Rebound|Look up|Inverted|Print III|The landing|Regroup|A sigh|The Empress|A quiet plan|Back to work|Once again|Running down|Not quite|Time left|Leave the marks|Look both ways|Straighten up|Together|Print IV|A little joy|Again?|Caught|Print V'.split('|')
assert len(names)==56
for i,s in enumerate(z['shots']):
 if i==0 or s!=z['shots'][i-1]:scene.timeline_markers.new(f'{s:02}   {names[s-1]}',frame=i*2+1)
scene.render.filepath='//renders/Room-'
scene.frame_set(3793)
note=b.data.texts.new('READ ME • The portrait room')
note.write('''ROOM FOR PIP    /    Episode 01 of The Clockwork Court

Press Home in the Timeline to fit all 56 shot markers. Frame 3793 is the fourth sitting.
Space plays the physical performances. Each exposure holds for two frames at 24 fps.
Use Numpad 0 to leave the taking lens and orbit the set. The apparatus facing the birds
is a prop. The moving taking lens is the camera in collection 06.

Humboldt authored the stage, Pip, the apparatus, poses and camera. This file carries
those transforms as constant Blender keys. The five print inserts hold the source pose.
The MP4 adds the optical printer, type, shader finish, score and sound effects.
This editable scene has a separate Cycles light rig and simplified materials.
It is silent. No add-ons, scripts or external files are required.
''')
for screen in b.data.screens:
 for a in screen.areas:
  if a.type=='VIEW_3D':
   sp=a.spaces.active;sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=12
   sp.overlay.show_overlays=False;sp.shading.type='SOLID';sp.shading.color_type='MATERIAL'
   sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD'
   sp.shading.show_specular_highlight=True
b.context.view_layer.update()
b.ops.wm.save_as_mainfile(filepath=str(Path('out/Portrait-Room.blend').resolve()),compress=True)
print('LOCKED',len(nodes),len(b.data.actions),len(scene.timeline_markers))
