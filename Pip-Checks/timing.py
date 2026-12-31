import statistics as st, subprocess as sp,time
from pathlib import Path
h='./Humboldt/humboldt'
for task,gold in [('make work/studio.txt work/five/test.hb','picture.hb'),('code work/picture.hb work/five/test.eh','picture.eh'),('run work/picture.hb','negative'),('run work/cues.hb work/negative','cues'),('run work/press.hb --steps 5000000000 work/cues','sound.raw'),('run work/exam.hb work/negative',None)]:
 times=[]
 for _ in range(7):
  t=time.perf_counter()
  r=sp.check_output([h]+task.split())
  times.append(1000*(time.perf_counter()-t))
  if gold:
   if not task.startswith("run"):r=Path(task.split()[-1]).read_bytes()
   assert r==Path('work/'+gold).read_bytes()
 print(task,*[round(x,2) for x in [min(times),st.median(times),max(times)]],flush=True)
