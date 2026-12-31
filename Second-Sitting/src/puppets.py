"""Blender to renderer. Bake quiet parts into nearby bone coordinates. Movie poses come from Humboldt."""
import bpy as b, numpy as np,json,math
from mathutils import Matrix
s=b.context.scene;s.frame_set(1)
data=[];mat={};verts=[];inds=[];start=0
def label(o):return o.name.split('.')[0]
def arr(seq,prop,d,t=np.float32):
 a=np.empty(len(seq)*d,t);seq.foreach_get(prop,a);return a.reshape(-1,d)
def uv(m,n):
 y,x=np.mgrid[0:m+1,0:n];x=x*(2*np.pi/n);y=y*(np.pi/m)
 p=np.stack([np.cos(x)*np.sin(y),np.sin(x)*np.sin(y),np.cos(y)],axis=2).reshape(-1,3)
 i=np.arange(n*m);j=i//n*n+(i+1)%n
 f=np.stack([i,i+n,j,j,i+n,j+n],1).reshape(-1,3)
 return p,p,f
for group,base in [('Regent',10),('Empress',30)]:
 coll=b.data.collections[group]
 bones={}
 for o in coll.objects:
  name=label(o);k={'02 | Sovereign':0,'03 | Escapement':1,'04 | Head':2,'Flipper hinge':3,'06 | Winding key':5,'Blink':6,'Slipper':8,'Lower bill':10,'Pointer axle':11,'05 | Crown':12,'05 | Rosette tiara':12}.get(name,None)
  if k is None:continue
  if k in (3,6,8) and o.location.x>0:k+=1
  bones[o]=base+k
 for o,k in sorted(bones.items(),key=lambda p:p[1]):
  pa=o.parent
  while pa and pa not in bones:pa=pa.parent
  local=pa.matrix_world.inverted()@o.matrix_world if pa else Matrix.Identity(4)
  l,r,sc=local.decompose()
  if k-base in [0,1,2,3,4,5,6,7,11]:
   r=Matrix.Identity(3).to_quaternion()
  if k-base==1:l.z=1.32
  if k-base==0:l.z=.01
  if k-base in [6,7]:r=o.rotation_euler.to_quaternion()
  data.append([k,bones.get(pa,0),*l,*r.to_euler(),*sc])
 dg=b.context.evaluated_depsgraph_get()
 for o in coll.objects:
  if o.type not in ('MESH','CURVE'):continue
  parent=o
  while parent and parent not in bones:parent=parent.parent
  if parent is None:continue
  bone=bones[parent]
  obj=o.evaluated_get(dg);me=obj.to_mesh()
  if not len(me.polygons):obj.to_mesh_clear();continue
  M=np.array(parent.matrix_world.inverted()@o.matrix_world)
  if o.type=='MESH' and o.data.name.startswith('Sphere'):
   size=max(o.scale);q=32 if size>.7 else (20 if size>.15 else 12)
   p,n,idx=uv(q//2,q)
  else:
   me.calc_loop_triangles()
   p=arr(me.vertices,'co',3);n=arr(me.vertices,'normal',3)
   idx=arr(me.loop_triangles,'vertices',3,np.int32)
  m=o.active_material
  if m.name not in mat:
   bs=m.node_tree.nodes.get('Principled BSDF')
   mat[m.name]=[list(m.diffuse_color[:3]),bs.inputs['Metallic'].default_value,bs.inputs['Roughness'].default_value,bs.inputs['Emission Strength'].default_value]
  code=list(mat).index(m.name)
  norm=n@np.linalg.inv(M[:3,:3]);norm/=np.maximum(1e-8,np.linalg.norm(norm,axis=1,keepdims=True))
  verts.append(np.column_stack((p@M[:3,:3].T+M[:3,3],norm,np.full(len(p),bone),np.full(len(p),code))))
  inds.append(idx+start);start+=len(p)
  obj.to_mesh_clear()
print('PUPPETS',start,sum(len(i) for i in inds),list(mat))
np.savez_compressed('src/royal.npz',v=np.vstack(verts).astype('f'),i=np.vstack(inds).astype('i'),bones=np.array(data),mat=json.dumps(mat))
