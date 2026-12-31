"""Look for separation of entire drawn meshes, including triangle interiors."""
from reels import Roll
from gl import mat
import numpy as np
r=Roll()
r.prepare(64,36,64)
rig=r.r
v=np.frombuffer(rig.vbo.read(),np.float32).reshape(-1,8)
xyz={k:v[v[:,6]==k,:3] for k in (53,54,73)}
def points(k):
 if k==0:return np.eye(4)
 parent,t=rig.bones[k]
 if k in changes:
  t=t.copy()
  t[:6]+=changes[k][:6]
  t[6:]*=changes[k][6:]
 return (points(parent)@mat(t)).astype('f')
def world(k):
 m=points(k)
 return xyz[k]@m[:3,:3].T+m[:3,3]
def gap(a,b):
 return max(np.max(a.min(0)-b.max(0)),np.max(b.min(0)-a.max(0)))
dist=[]
for i,(_,_,changes,_) in enumerate(r.frames):
 b=world(73)
 for k in [53,54]:
  a=world(k)
  d=gap(a,b)
  if d<=0:
   # Search for a separating direction. Only measured extrema decide.
   w=a.mean(0)-b.mean(0)
   for attempt in range(256):
    axis=w/max(np.linalg.norm(w),1.e-12)
    u=a@axis
    v2=b@axis
    d=u.min()-v2.max()
    if d>0.00001:break
    delta=a[u.argmin()]-b[v2.argmax()]-w
    w+=delta*np.clip(-w.dot(delta)/max(delta.dot(delta),1.e-12),0.,1.)
   print('Oblique',i,k,axis,float(d))
  if k==54 and i in [348,708,1152,1651]:
   print('Press',i,float(d))
   assert 0.0001<d<0.002
  dist.append((float(d),i,k))
bad=[x for x in dist if x[0]<0.00001]
print('Pairs',len(dist),'Minimum',min(dist),'Unresolved',len(bad),bad[:5])
assert not bad
