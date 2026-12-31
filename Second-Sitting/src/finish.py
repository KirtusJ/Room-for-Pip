"""Optical printer. All operations are driven by D records."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
from functools import lru_cache
import numpy as np
ink=(13,31,41);ivory=(255,244,209);gold=(245,186,93);red=(183,62,40)
@lru_cache(None)
def font(name,size):
 return ImageFont.truetype('fonts/'+name+'_700Bold.ttf',size)
class Finish:
 def __init__(self,r,w,h):
  self.r=r; self.w=w;self.h=h; self.size=w,h; self.scale=w/1920;self.black=Image.new('RGB',self.size,(9,14,20));self.white=Image.new('RGB',self.size,(255,246,211))
 def k(self,x):return round(self.scale*x)
 def text(self,im,xy,msg,face,size,fill=ivory,space=0,shadow=0):
  d=ImageDraw.Draw(im);font1=font(face,self.k(size))
  x,y=map(self.k,xy)
  if not space:
   if shadow:d.text((x,y+self.k(shadow)),msg,font=font1,anchor='mm',fill=(5,15,22))
   d.text((x,y),msg,font=font1,anchor='mm',fill=fill)
   return
  lengths=[d.textlength(ch,font=font1)+self.k(space) for ch in msg]
  x-=(sum(lengths)-self.k(space))/2
  for ch,dx in zip(msg,lengths):
   d.text((x,y),ch,font=font1,anchor='lm',fill=fill);x+=dx
 def motif(self,im,x,y,w):
  d=ImageDraw.Draw(im)
  for sign in [-1,1]:
   d.line(tuple(map(self.k,[x+sign*40,y,x+sign*w,y])),fill=gold,width=max(1,self.k(2)))
   for j in range(2):
    cx=x+sign*(w+12+j*15)
    d.ellipse(tuple(map(self.k,[cx-4,y-4,cx+4,y+4])),fill=gold)
  d.polygon([(self.k(x+i),self.k(y+j)) for i,j in [(0,-15),(13,0),(0,15),(-13,0)]],gold)
 def title(self,r,opacity):
  if not opacity:return r
  panel=Image.blend(r,Image.new('RGB',self.size,(4,25,32)),.70)
  self.text(panel,(960,307),'THE CLOCKWORK COURT','Jost',37,gold,10)
  self.text(panel,(960,519),'Room for Pip','BodoniModa',202,ivory,shadow=9)
  self.motif(panel,960,714,276)
  self.text(panel,(960,817),'A WIND-UP FILM','Jost',30,ivory,8)
  return Image.blend(r,panel,opacity/1000)
 @lru_cache(1)
 def plate(self,j,source):
  k=self.k; original=self.r.photo(source)
  bg=original.resize((192,108)).filter(ImageFilter.GaussianBlur(6)).resize(self.size)
  bg=Image.blend(bg,Image.new('RGB',self.size,(6,23,33)),.64)
  rng=np.random.default_rng(642+j)
  width=k(1360 if j!=5 else 1008);height=round(width*9/16);margin=k(34 if j!=5 else 26)
  ph=ImageEnhance.Color(original.resize((width,height),Image.Resampling.LANCZOS)).enhance(.86)
  ph=Image.blend(ph,Image.new('RGB',ph.size,(255,214,143)),.051)
  w=width+2*margin;h=height+margin*4
  grain=rng.normal(0,2.3,(h,w,1)).astype(np.int16)
  card=Image.fromarray(np.clip(np.array([251,239,210],dtype=np.int16)+grain,0,255).astype('uint8'))
  card.paste(ph,(margin,margin))
  self.text(card,(w/self.scale/2,(height+margin*2.35)/self.scale),['','The royal portrait','Almost...','Hold still, Pip!','All three of us','One more!'][j],'Caveat',68 if j<5 else 53,ink)
  self.text(card,((w-margin*2.25)/self.scale,(height+margin*2.58)/self.scale),f'0{j}','Jost',26 if j<5 else 20,red,3)
  card=card.convert('RGBA').rotate([0,1.9,-2.45,3,-1.55,4][j],Image.Resampling.BICUBIC,expand=True)
  x=(k(960 if j<5 else 604)-card.width//2);y=(self.h-card.height)//2
  mask=Image.new('L',self.size,0);mask.paste(card.getchannel('A'),(x+k(11),y+k(21)))
  bg.paste((0,5,12),(0,0,*self.size),mask.filter(ImageFilter.GaussianBlur(k(25))))
  bg.paste(card,(x,y),card.getchannel('A'))
  both=bg.copy()
  if j==5:
   m=1525
   self.text(both,(m,313),'The End','BodoniModa',124,ivory,shadow=5)
   self.motif(both,m,448,163)
   self.text(both,(m,550),'REGENT  &  THE EMPRESS','Jost',30,ivory,3)
   self.text(both,(m,620),'and Pip, photographer','Caveat',52,gold)
   self.text(both,(m,758),'ANIMATED WITH','Jost',22,gold,5)
   self.text(both,(m,817),'Humboldt + Emperor','BodoniModa',46,ivory)
  return bg,both
 def __call__(self,i):
  fx=self.r.frames[i][3]
  if not fx:return self.r.photo(i)
  op,(j,source,slide,wash,typein,fade,drift)=fx[0]
  assert op=='D'
  if j==0:r=self.title(self.r.photo(i),typein)
  else:
   bg,both=self.plate(j,source)
   r=both if j<5 or typein==1000 else Image.blend(bg,both,typein/1000)
   if slide or drift:
    a=round(self.w*(.013*drift-.048*slide)/1000)
    dy=round(self.h*.18*slide/1000)
    r=r.transform(self.size,Image.Transform.EXTENT,(a,-dy+round(a*9/16),self.w-a,self.h-dy-round(a*9/16)),Image.Resampling.BILINEAR,fillcolor=ink)
   if wash:r=Image.blend(r,self.white,.93*wash/1000)
  if fade!=1000:r=Image.blend(self.black,r,fade/1000)
  return r
