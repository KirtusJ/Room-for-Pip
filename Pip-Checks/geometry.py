import numpy as np
from gl import mat
p=np.load('work/set.npz');v=p['v'];links=p['links'];poses=p['pose']
def verts(i):
 m={-1:np.eye(4),0:np.eye(4)}
 for (k,parent),pose in zip(links,poses):m[k]=m[parent]@mat(pose[i])
 def pos(k):
  a=v[v[:,6]==k,:3]
  return a@m[k][:3,:3].T+m[k][:3,3]
 return pos
for i in (348,708,1152,1651):
 pos=verts(i);a,b=pos(54),pos(73)
 print(i,a.min(0),a.max(0),b.min(0),b.max(0),a[:,0].min()-b[:,0].max())
for anchor in (348,708,1152,1651):
 for i in range(anchor-4,anchor+5):
  pos=verts(i);a,b=pos(54),pos(73)
  cap=b[b[:,0]>b[:,0].max()-.00001];center=(cap.min(0)+cap.max(0))/2
  radial=np.linalg.norm(a[:,1:]-center[1:],axis=1)
  # cap cylinder depth .040, radius .122, use inscribed conservative radius .116
  inside=(radial<.116)&(a[:,0]<center[0])&(a[:,0]>center[0]-.04)
  print(i,round(a[:,0].min()-center[0],5),inside.sum(),round((center[0]-a[inside,0]).max(initial=0),5),np.round(radial[a[:,0].argmin()],3))
