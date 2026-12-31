from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from continuity import records
import subprocess as sp,sys
S,P,_,D,_=records()
def collect(reel,idx,fname,width,cols,offset=0):
 h=width*9//16
 tests='+'.join('eq(n,'+str(f*2)+')' for f in idx)
 p=sp.Popen(['ffmpeg','-loglevel','error','-xerror','-threads','3','-i',reel,'-sn','-an','-filter_threads','1','-vf',f"select='{tests}',scale={width}:{h}:flags=lanczos:in_color_matrix=bt709",'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE)
 sheet=Image.new('RGB',(cols*(width+9)+9,((len(idx)+cols-1)//cols)*(h+36)+10),'#0b1a23')
 d=ImageDraw.Draw(sheet);font=ImageFont.truetype('fonts/Jost_700Bold.ttf',15)
 for i,f in enumerate(idx):
  f+=offset
  im=Image.frombytes('RGB',(width,h),p.stdout.read(width*h*3))
  x=i%cols*(width+9)+9;y=i//cols*(h+36)+10
  sheet.paste(im,(x,y));d.text((x+6,y+h+4),'%02d   /   %02d:%02d + %02d    •    %04d'%(S[f],f//720,(f//12)%60,(f%12)*2,f),fill='#f5c680',font=font)
 assert p.wait()==0;sheet.save(fname,quality=91)
if __name__=='__main__':
 if len(sys.argv)>1 and sys.argv[1]=='roll':
  for i in map(int,sys.argv[2:]):
   count=[450,407,501,610,192][i-1]
   collect(f'out/reel{i}.mp4',list(range(4,count,10)),f'work/peek{i}.jpg',240,6,[0,450,857,1358,1968][i-1])
 else:
  path='out/Room-for-Pip.mp4'
  keys=[(S.index(i)+(len(S)-S[::-1].index(i)-1))//2 for i in range(1,57)]
  for start in (0,28):collect(path,keys[start:start+28],f'qa/cuts{1+start//28}.jpg',432,4)
  tests=[175,254,348,396,549,581,654,771,809,980,1011,1080,1227,1308,1375,1491,1651,1723,1775,1802,1896,1999,2066,2112]
  collect(path,tests,'qa/sittings.jpg',512,4)
