import subprocess as sp,tempfile
from pathlib import Path
root=Path.cwd()
program=Path(__file__).resolve().parent/'blocking.hum'
sp.run(['./Humboldt/humboldt','make',program,'work/blocking.hb'],check=True)
original=Path('work/negative').read_bytes().splitlines(True)
def tryit(mode):
 lines=[];i=-1;count=0
 for line in original:
  if line.startswith(b'F '):i=int(line.split()[1])
  new=line
  if mode=='lens' and 1896<=i<1968 and line.startswith(b'F '):
   a=line.split();a[6]=b'30000';new=b' '.join(a)+b'\n'
  if mode=='stay' and i>=1740 and line.startswith((b'T 10 ',b'T 30 ')):
   a=line.split();a[2:4]=[b'-2310' if a[1]==b'10' else b'2310',b'0'];new=b' '.join(a)+b' \n'
  if mode=='upright' and i==1308 and line.startswith(b'T 50 '):new=line.replace(b' 1800 ',b' 3600 ')
  if mode=='no press' and i in [348,708,1152,1651] and line.startswith(b'T 54 '):
   a=line.split();a[6]=b'0';new=b' '.join(a)+b' \n'
  if mode=='nudge' and i==1896 and line.startswith(b'T 50 '):new=line.replace(b'T 50 0 ',b'T 50 50 ')
  if mode=='gone' and i==1896 and line.startswith(b'T 50 '):new=line.replace(b'T 50 0 ',b'T 50 30000 ')
  count+=new!=line;lines.append(new)
 payload=b''.join(lines)
 if mode!='control':assert count>0
 h=sp.run(['./Humboldt/humboldt','run','work/blocking.hb','-'],input=payload,capture_output=True)
 r=sp.run(['./Humboldt/humboldt','run','work/exam.hb','-'],input=payload,capture_output=True)
 with tempfile.TemporaryDirectory() as d:
  p=Path(d)/'work';p.mkdir();(p/'cues').symlink_to(root/'work/cues');(p/'negative').write_bytes(payload)
  k=sp.run(['python',root/'qa/continuity.py'],cwd=d,capture_output=True)
 print(mode, count, "changed | original, continuity, new",r.returncode,k.returncode,h.returncode)
 assert r.returncode==0 and k.returncode==int(mode=="no press")
 assert h.returncode==int(mode not in ("control","nudge","lens"))
for mode in ('control','nudge','no press','stay','upright','gone','lens'):tryit(mode)
