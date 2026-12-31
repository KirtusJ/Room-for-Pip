from reels import *
from PIL import ImageDraw,ImageFont
import sys,time
a=Roll()
a.prepare(640,360,1024)
if sys.argv[1]=='all':
 ids=[v[len(v)//2] for v in a.shots.values()]
elif sys.argv[1]=='edge':
 ids=[v[k] for v in a.shots.values() for k in [0,-1]]
elif sys.argv[1]=='time':ids=[round(float(t)*12) for t in sys.argv[2:]]
else:ids=[int(t) for t in sys.argv[1:]]
t=time.time()
for k in range(0,len(ids),12):
 frames=ids[k:k+12];board=Image.new('RGB',(3*384,232*((len(frames)+2)//3)),(10,15,21))
 dr=ImageDraw.Draw(board)
 for j,f in enumerate(frames):
  img=a.photo(f);s=a.frames[f][0];x=j%3*384;y=j//3*232
  board.paste(img.resize((382,215)),(x,y))
  dr.text((x+5,y+215),f'{s:02}   {f/12:.2f}   / {f}',fill='#ffd483')
 board.save('work/b'+str(k//12)+'.jpg',quality=92)
print(len(ids),time.time()-t)
