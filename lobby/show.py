from reels import *
from finish import Finish
from PIL import Image,ImageDraw
import sys
w=int(sys.argv[1]);h=w*3//2
lines=Path('work/still').read_text().splitlines()
r=object.__new__(Roll)
r.set=[s for s in lines if s[0] in 'MPB']
cam=next(list(map(int,s.split()[3:])) for s in lines if s.startswith('F '))
pose={int(s.split()[1]):conversion(s.split()[2:]) for s in lines if s.startswith('T ')}
r.frames=[(0,cam,pose,[])]
r.prepare(w,h,min(4096,w*2))
im=r.photo(0)
im.save('work/still.png')
art=Finish(r,w,h);k=art.k
d=ImageDraw.Draw(im)
warm='#ffedc9';gold='#efbe6b'
for margin,weight in ((36,4),(49,1)):
 d.rectangle((k(margin),k(margin),w-k(margin),h-k(margin)),outline=gold,width=max(1,k(weight)))
for x in (42,1878):
 for y in (42,2838):
  d.polygon([(k(x+i),k(y+j)) for i,j in [(0,24),(-24,0),(0,-24),(24,0)]],gold)
  d.ellipse((k(x-6),k(y-6),k(x+6),k(y+6)),fill='#58252b')
art.text(im,(960,149),'THE CLOCKWORK COURT','Jost',38,gold,12)
art.text(im,(960,333),'Room for Pip','BodoniModa',234,warm,shadow=12)
art.motif(im,960,511,357)
art.text(im,(960,2665),'REGENT   •   THE EMPRESS   •   PIP','Jost',42,warm,7)
art.text(im,(960,2754),'A WIND-UP SHORT    /    HUMBOLDT + EMPEROR','Jost',27,gold,6)
im.save('out/Room-for-Pip.png',dpi=(300,300))
