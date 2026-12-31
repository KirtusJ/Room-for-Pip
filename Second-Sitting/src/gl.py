"""Headless renderer. No film timeline. Draws a static packet and one supplied pose."""
import os,sys,json,math
from pathlib import Path
import numpy as np
import moderngl as gl
D=Path(__file__).resolve().parent
def unit(v):return v/np.linalg.norm(v)
def view(cam,tgt):
 d=unit(np.asarray(tgt)-cam);a=unit(np.cross(d,[0,0,1.]));b=np.cross(a,d)
 out=np.eye(4);out[:3,:3]=[a,b,-d];out[:3,3]=-out[:3,:3]@cam
 return out
def perspective(lens,aspect,near):
 r=lens/18.;far=100.
 return np.array([[r,0,0,0],[0,r*aspect,0,0],[0,0,-(far+near)/(far-near),-2*near*far/(far-near)],[0,0,-1,0]])
def mat(t):
 x,y,z,rx,ry,rz,sx,sy,sz=t
 a,b,c=math.sin(rx),math.sin(ry),math.sin(rz);u,v,w=math.cos(rx),math.cos(ry),math.cos(rz)
 return np.array([[v*w*sx,(a*b*w-u*c)*sy,(u*b*w+a*c)*sz,x],[v*c*sx,(a*b*c+u*w)*sy,(u*b*c-a*w)*sz,y],[-b*sx,a*v*sy,u*v*sz,z],[0,0,0,1.]])
def primitive(k):
 if k=='box':
  v=[];n=[];f=[]
  for axis in range(3):
   for side in (-1,1):
    i=len(v)
    for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]:
     v.append(np.roll([a,b,side],axis));n.append(np.roll([0,0,side],axis))
    f.extend([[i,i+1,i+2],[i,i+2,i+3]])
  return np.array(v),np.array(n),np.array(f)
 if k.startswith('ring'):
  t=float(k[4:])/100
  m,n=10,48
  r=np.linspace(0,math.tau,m+1);q=[(1+t*math.cos(a),t*math.sin(a),math.cos(a),math.sin(a)) for a in r]
 elif k.startswith('cyl') or k.startswith('cone'):
  n=int(k[3:]) if k.startswith('cyl') and len(k)>3 else 44
  top=float(k[4:])/100 if k.startswith('cone') else 1.
  q=[(0,-1,0,-1),(.956,-1,0,-1),(1,-.937,1,0),(top,.937,1,0),(.956*top,1,0,1),(0,1,0,1)]
 else:
  n=int(k[4:]) if len(k)>4 else 24
  q=[(math.cos(a),math.sin(a),math.cos(a),math.sin(a))for a in np.linspace(-math.pi/2,math.pi/2,n//2+1)]
 a=np.arange(n)*math.tau/n;cs=np.cos(a);ss=np.sin(a)
 points=[];norms=[]
 for r,z,x,y in q:
  points.append(np.stack([cs*r,ss*r,np.full(n,z)],1));norms.append(np.stack([cs*x,ss*x,np.full(n,y)],1))
 i=np.arange((len(q)-1)*n);j=i//n*n+(i+1)%n
 return np.vstack(points),np.vstack(norms),np.stack([i,j,i+n,j,j+n,i+n],1).reshape(-1,3)
SCALE=np.array([.001]*3+[math.pi/1800]*3+[.001]*3)
def conversion(q):return np.array(q,float)*SCALE
class Rig:
 def __init__(self,commands,W,H,sh=1536):
  self.w=W;self.h=H;self.ctx=g=gl.create_standalone_context(backend='egl',require=430)
  src=np.load(D/'royal.npz')
  self.bones={int(r[0]):(int(r[1]),r[2:]) for r in src['bones']}
  v=[src['v']];f=[src['i']];cursor=len(v[0]);cache={}
  m=np.zeros((2,256,4),'f')
  for j,(color,metal,rough,em) in enumerate(json.loads(str(src['mat'])).values()):
   m[0,j]=[*color,metal];m[1,j]=rough,em,0,0
  for line in commands:
   p=line.split();op=p.pop(0)
   if op=='P':
    i=int(p[0]);m[0,i,:3]=(np.array(list(bytes.fromhex(p[1])))/255.)**2.2
    m[0,i,3]=float(p[2])/1000;m[1,i,:3]=float(p[3])/1000,float(p[4])/1000,int(p[5])
   if op=='B':self.bones[int(p[0])]=(int(p[1]),conversion(p[2:]))
   if op=='M':
    node,k,mi=p[:3];trans=mat(conversion(p[3:6]+p[9:12]+p[6:9]))
    if k not in cache:cache[k]=primitive(k)
    pos,norm,ix=cache[k];R=trans[:3,:3]
    ns=norm@np.linalg.inv(R);ns/=np.maximum(1e-7,np.linalg.norm(ns,axis=1,keepdims=True))
    v.append(np.column_stack([pos@R.T+trans[:3,3],ns,np.full(len(pos),int(node)),np.full(len(pos),int(mi))]))
    f.append(ix+cursor);cursor+=len(pos)
  self.vbo=g.buffer(np.vstack(v).astype('f'));self.ibo=g.buffer(np.vstack(f).astype('i'))
  self.poses=g.buffer(reserve=256*16*4*2);self.poses.bind_to_storage_buffer(0);self.paints=g.buffer(m);self.paints.bind_to_storage_buffer(1)
  self.ztex=z=g.depth_texture((sh,sh));z.repeat_x=z.repeat_y=False;z.compare_func='<=';z.filter=(gl.LINEAR,gl.LINEAR)
  self.sf=g.framebuffer(depth_attachment=z)
  self.ct=g.texture((W,H),4);self.dt=g.depth_texture((W,H));self.dt.compare_func=''
  for tt in [self.ct,self.dt]:tt.repeat_x=False;tt.repeat_y=False
  self.fbo=g.framebuffer([self.ct],self.dt)
  self.final=g.simple_framebuffer((W,H),components=4)
  self.finish=g.program(vertex_shader='#version 430\nout vec2 uv;void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(2.*uv-1.,0.,1.);}',fragment_shader=(D/'optics.glsl').read_text())
  self.tri=g.vertex_array(self.finish,[])
  self.finish['plate'].value=1;self.finish['depths'].value=2
  self.finish['pixel'].value=(1/W,1/H)
  self.prog=g.program(vertex_shader=(D/'vertex.glsl').read_text(),fragment_shader=(D/'look.glsl').read_text())
  self.depth=g.program(vertex_shader=(D/'shadow.glsl').read_text(),fragment_shader='#version 430\nvoid main(){}')
  self.vao=g.vertex_array(self.prog,[(self.vbo,'3f 3f f f','in_pos','in_norm','bone','mat')],self.ibo)
  self.vaoz=g.vertex_array(self.depth,[(self.vbo,'3f 12x f 4x','in_pos','bone')],self.ibo)
  focus=np.array([0.,-3.5,1.5]);v=view(focus+np.array([-8.4,-12.8,20]),focus)
  ortho=np.diag([1/12,1/12,-1/35,1]);ortho[2,3]=-26/35
  self.sun=(ortho@v).T.astype('f').copy();self.depth['VP'].write(self.sun);self.prog['sun'].write(self.sun)
  self.prog['screen'].value=W,H
  self.prog['sm'].value=0
  g.enable(gl.DEPTH_TEST)
  self.base=np.zeros((2,256,4,4),'f')
  self.base[:]=np.eye(4)
  self.parents=sorted(self.bones)
  for i in self.parents:assert self.bones[i][0]<i
 def draw(self,changes,cam,light=1.):
  data=self.base
  for j in self.parents:
   parent,v=self.bones[j]
   if j in changes:
    q=changes[j];v=v.copy();v[:6]+=q[:6];v[6:]*=q[6:]
   data[0,j]=data[0,parent]@mat(v)
  data[1,:,:3,:3]=data[0,:,:3,:3]/np.maximum(1e-12,np.sum(data[0,:,:3,:3]**2,axis=1,keepdims=True))
  self.poses.write(data.transpose((0,1,3,2)).copy())
  self.sf.use();self.sf.clear(depth=1.);self.vaoz.render()
  self.fbo.use();self.fbo.clear(.025,.043,.049,1);self.ztex.use(0)
  eye=np.array(cam[:3])*.001;target=np.array(cam[3:6])*.001
  proj=perspective(cam[6]*.1,self.w/self.h,cam[7]*.001)
  self.prog['VP'].write((proj@view(eye,target)).T.astype('f').copy())
  self.prog['eye'].value=tuple(eye)
  self.prog['light'].value=light
  self.prog['contacts'].value=[(*data[0,k,:2,3],sz) if k in self.bones else (200.,200.,1.) for k,sz in [(10,1.25),(30,1.19),(50,.8),(70,1.2),(90,.42)]]
  self.vao.render()
  self.final.use();self.final.clear(depth=1.);self.dt.use(2);self.ct.use(1)
  self.finish['near'].value=cam[7]*.001;self.finish['focus'].value=np.linalg.norm(eye-target)
  self.finish['aperture'].value=cam[8]*.001 if len(cam)>8 else .005
  self.tri.render(vertices=3)
  return self.final.read(components=3,alignment=1)
