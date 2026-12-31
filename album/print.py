from reels import Roll
from PIL import Image
from pathlib import Path
r=Roll();r.prepare(2688,1512,2560)
index={}
for i,(s,cam,pose,effects) in enumerate(r.frames):
 for op,data in effects:
  if op=='D' and data[0]>0:index[data[0]]=data[1]
assert len(index)==5
for j,i in index.items():
 im=r.photo(i)
 im.save('album/Print-%02d.png'%j,dpi=(300,300))
 im.resize((880,495),Image.Resampling.LANCZOS).save('album/card%d.jpg'%j,quality=94)
 print('Print',j,'from',i,'shot',r.frames[i][0])
for label,t in [('lens',175),('tip',347),('ratchet',1000),('empty',545),('regent',251),('empress',575),('pip',633),('dash',1201),('last',1806),('clock',28)]:
 im=r.photo(t)
 im.resize((1200,675),Image.Resampling.LANCZOS).save('album/'+label+'.jpg',quality=92)
