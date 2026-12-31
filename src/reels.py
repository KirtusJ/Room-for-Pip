import numpy as np
from pathlib import Path
from gl import Rig,conversion
from PIL import Image
class Roll:
 def __init__(self,file='work/negative'):
  self.set=[];self.frames=[];self.shots={};self.sounds=[]
  for line in Path(file).read_text().splitlines():
   op=line[:1]
   if op in 'MPB':self.set.append(line);continue
   if not op:continue
   if op=='S':self.sounds.append(line.split()[1:]);continue
   q=list(map(int,line.split()[1:]))
   if op=='F':
    i,s,*cam=q;assert i==len(self.frames) and len(cam)==10,(i,s,cam)
    pose={};effects=[];self.frames.append((s,cam,pose,effects))
    self.shots.setdefault(s,[]).append(i)
   elif op=='T':
    j=q[0];assert j not in pose,(i,j)
    pose[j]=conversion(q[1:])
   else:effects.append((op,q))
  assert len(self.frames)==2160
 def prepare(self,w=960,h=540,sh=1536):
  self.r=Rig(self.set,w,h,sh)
 def photo(self,i):
  shot,cam,pose,fx=self.frames[i]
  buf=self.r.draw(pose,cam[:9],cam[-1]/1000)
  return Image.frombytes('RGB',(self.r.w,self.r.h),buf).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
