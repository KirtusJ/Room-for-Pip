import bpy as b, numpy as np,sys
from mathutils import Vector
from pathlib import Path
s=b.context.scene
z=np.load('work/set.npz'); poses=z['pose'];cams=z['cam'];nodes={o['Humboldt joint']:o for o in s.objects if 'Humboldt joint' in o}
assert len(nodes)==64 and len(s.timeline_markers)==56 and s.render.fps==24 and s.frame_end==4320
assert all(p.interpolation=='CONSTANT' for a in b.data.actions for f in a.fcurves for p in f.keyframe_points)
assert len(b.utils.blend_paths())==0,b.utils.blend_paths()
assert sum(len(m.polygons) for m in b.data.meshes)==273652
# Evaluate each animated channel for all display frames, including the duplicate exposure.
tests=0;worst=0
def audit(owner,prop,expected):
 global tests,worst
 if expected.ndim==1:expected=expected[:,None]
 for dim in range(expected.shape[1]):
  val=expected[:,dim];ad=owner.animation_data
  fc=ad.action.fcurves.find(prop,index=dim) if ad and ad.action else None
  if fc is None:
   p=getattr(owner,prop);diff=abs(val-(p if expected.shape[1]==1 else p[dim]))
  else:
   got=np.array([fc.evaluate(k) for k in range(1,4321)])
   diff=abs(got-np.repeat(val,2))
  assert diff.max()<1e-5,(owner,prop,dim,diff.max())
  worst=max(worst,diff.max());tests+=1
for i,(j,par) in enumerate(z['links']):
 o=nodes[j];assert o.parent==(nodes[par] if par>0 else None)
 for x,prop in enumerate(('location','rotation_euler','scale')):audit(o,prop,poses[i,:,3*x:3*x+3])
audit(s.camera,'location',cams[:,:3]*.001)
audit(s.camera.data,'lens',cams[:,6]/10)
audit(s.camera.data,'clip_start',cams[:,7]*.001)
audit(s.camera,'rotation_quaternion',np.array([tuple(Vector(t[3:6]-t[:3]).to_track_quat('-Z','Y')) for t in cams]))
print('STAGE_OK',len(nodes),'nodes',tests,'dimensions',worst,'max residual')
if '--' in sys.argv:
 s.render.resolution_percentage=32;s.cycles.samples=3;s.cycles.max_bounces=3
 for frame in sys.argv[sys.argv.index('--')+1:]:
  s.frame_set(int(frame));s.render.filepath=str(Path('work/sample'+frame+'.png').resolve());b.ops.render.render(write_still=True)
