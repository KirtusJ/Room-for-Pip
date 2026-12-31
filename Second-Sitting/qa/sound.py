from pathlib import Path
import numpy as np, subprocess as sp, json,re,sys,wave
from frames import open_movie
movie=sys.argv[1]
info=open_movie(movie);v,a,s=info['streams'][:3]
assert int(v['nb_frames'])==4320 and v['codec_name']=='h264'
assert a['codec_name']=='aac' and int(a['sample_rate'])==48000 and a['channels']==2
assert v['start_time']==a['start_time']=='0.000000'
assert float(a['duration'])==float(v['duration'])==float(info['format']['duration'])==180
assert s['codec_name']=='mov_text' and s['disposition']['default']==0 and s['tags']['language']=='eng'
chapters=info['chapters']
assert len(chapters)==5 and [float(c['start_time']) for c in chapters]==[0,36.833,70.667,112.667,162.417]
assert float(chapters[-1]['end_time'])==180
print('PASS 180 seconds. H.264 24 fps, AAC stereo at 48 kHz, captions off by default, five chapters.')
def cues(b):return [l.strip() for l in b.decode().splitlines() if '-->' in l or '[' in l or (l.strip() and not l.strip().isdecimal())]
subs=sp.check_output(['ffmpeg','-loglevel','error','-i',movie,'-map','0:s:0','-f','srt','-'])
assert cues(subs)==cues(Path('access/Room-for-Pip.en.srt').read_bytes())
print('PASS',subs.count(b'-->'),'captions and timings round tripped.')
cmd=['ffmpeg','-v','error','-xerror','-i',movie,'-map','0:a:0','-f','f32le','-']
samples=np.frombuffer(sp.check_output(cmd),'f').reshape((-1,2))
print('Decoded sample frames including potential codec padding',len(samples))
assert 8640000<=len(samples)<8641024
y=samples[:8640000]
assert abs(y).max()<1
if Path('work/mix.wav').exists():
 with wave.open('work/mix.wav') as f:src=np.frombuffer(f.readframes(8640000),'<i2').astype('f').reshape((-1,2))/32768
 # Check sample alignment near each shutter by comparing 41 offsets to the unencoded print master.
 for t in [396,809,1308,1896,2066]:
  k=t*4000;ref=src[k-3200:k+4500]
  e=[np.mean((y[k-3200+i:k+4500+i]-ref)**2) for i in range(-20,21)]
  assert np.argmin(e)==20
  print('shutter',t,'best offset 0 samples')
 norm=float((src*y).sum()/np.sqrt(np.square(src).sum()*np.square(y).sum()))
 print('Full-length stereo cosine similarity',norm)
 assert norm>.985
levels=sp.run(['ffmpeg','-nostats','-hide_banner','-i',movie,'-map','0:a:0','-af','ebur128=peak=true','-f','null','-'],stderr=sp.PIPE,check=True).stderr.decode().split('Summary:')[-1]
loud=float(re.search(r'I:\s+(-?[\d.]+) LUFS',levels)[1]);peak=float(re.search(r'Peak:\s+(-?[\d.]+) dBFS',levels)[1])
print('Integrated',loud,'LUFS. Peak',peak,'dBTP.')
assert -19<=loud<=-15 and peak<=-1
