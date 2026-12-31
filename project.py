from reels import *
import sys,subprocess as sp,time
a,b,w,o=sys.argv[1:5];w=int(w);h=w*9//16
r=Roll();r.prepare(w,h,2560)
if 'test' not in o:from finish import Finish;finish=Finish(r,w,h)
p=sp.Popen(f'ffmpeg -loglevel error -y -f rawvideo -pixel_format rgb24 -video_size {w}x{h} -framerate 12 -i - -filter_threads 2 -vf scale=1920:1080:flags=lanczos:out_color_matrix=bt709,format=yuv420p,fps=24 -c:v libx264 -preset veryfast -threads 3 -crf 15 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart {o}'.split(),stdin=sp.PIPE)
t=time.monotonic()
with open(o+'.ref','wb') as log:
 for i in range(int(a),int(b)):
  im=r.photo(i) if 'test' in o else finish(i)
  log.write(im.resize((160,90),Image.Resampling.BOX).convert('L').tobytes())
  p.stdin.write(im.tobytes())
  if (i+1)%48==0 or i+1==int(b):print(i+1,round(time.monotonic()-t,2),round((time.monotonic()-t)/(i+1-int(a)),4),flush=True)
p.stdin.close();assert not p.wait()
