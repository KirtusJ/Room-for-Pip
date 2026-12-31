# Pass the exact indexed studio geometry and cue list to Blender, without GL dependencies inside Blender.
from reels import Roll
import numpy as np
r=Roll()
r.prepare(64,36,64)
rig=r.r
v=np.frombuffer(rig.vbo.read(),np.float32).reshape(-1,8)
tri=np.frombuffer(rig.ibo.read(),np.int32).reshape(-1,3)
paints=np.frombuffer(rig.paints.read(),np.float32).reshape(2,256,4)
b={0:(-1,np.array((0,0,0,0,0,0,1,1,1.))),**rig.bones}
pose=np.zeros((len(b),len(r.frames),9),float)
camera=[];shots=[];order=[]
for i,(s,lens,change,fx) in enumerate(r.frames):
 # During print inserts expose the underlying shutter tableau.
 use=fx[0][1][1] if fx and fx[0][1][0] else i
 _,lens,change,_=r.frames[use];order.append(use)
 camera.append(lens); shots.append(s)
 for ix,(j,(parent,rest)) in enumerate(b.items()):
  p=pose[ix,i];p[:]=rest
  if j in change:
   p[:6]+=change[j][:6];p[6:]*=change[j][6:]
np.savez('work/set.npz',v=v,f=tri,m=paints,links=[(k,p) for k,(p,_) in b.items()],pose=pose,cam=camera,shots=shots,source=order)
print('bones',len(b),'vertices',len(v),'triangles',len(tri),'exposures',len(shots))
