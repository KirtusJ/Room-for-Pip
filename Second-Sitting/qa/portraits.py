"""Re-rasterize visible joint IDs with the shutter camera and depth buffer."""
from pathlib import Path
import numpy as np
from reels import Roll
r=Roll()
r.prepare(640,360,512)
g=r.r.ctx
vs=Path('src/shadow.glsl').read_text().replace('void main(){','flat out int id;void main(){id=int(bone);')
p=g.program(vertex_shader=vs,fragment_shader="""#version 430
flat in int id;out vec4 col;
void main(){col=vec4(float(id)/255.,0.,0.,1.);}""")
vao=g.vertex_array(p,[(r.r.vbo,'3f 12x f 4x','in_pos','bone')],r.r.ibo)
def counts(i):
 r.photo(i)
 p['VP'].write(r.r.prog['VP'].read())
 f=r.r.fbo
 f.use()
 f.clear(0,0,0,1,depth=1.)
 vao.render()
 a=np.frombuffer(f.read(components=1,alignment=1),np.uint8)
 return [int(((a>=lo)&(a<=hi)).sum()) for lo,hi in [(10,22),(30,42),(50,61)]]
def good(i,n):
 return min(n[:2])>12000 and (n[2]==0 if i==396 else n[2]>9000)
for i in [396,809,1308,1896,2066]:
 n=counts(i)
 print(i,n,flush=True)
 assert good(i,n)
r.frames[1896][1][3]=30000
n=counts(1896)
print('empty wall control',n)
assert not good(1896,n)
