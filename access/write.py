from pathlib import Path
def time(t):
 n=round(1000*float(t));m,s=divmod(n,60000)
 return f'00:{m:02}:{s//1000:02},{s%1000:03}'
srt=[];end=0
for i,line in enumerate(Path('access/hearing.txt').read_text().splitlines(),1):
 a,b,text=line.split('|');a,b=float(a),float(b)
 assert end<=a<b<=180
 end=b
 if len(text)>42:
  k=min((j for j,c in enumerate(text) if c==' '),key=lambda j:abs(j-len(text)/2))
  text=text[:k]+'\n'+text[k+1:]
 srt.append(f'{i}\n{time(a)} --> {time(b)}\n{text}\n')
Path('access/Room-for-Pip.en.srt').write_text('\n'.join(srt))
