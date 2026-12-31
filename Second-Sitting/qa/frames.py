"""Index-by-index release review. Coarse image comparison, not a pixel identity test."""
from pathlib import Path
import numpy as np, json, subprocess as sp,sys
def open_movie(name):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_chapters','-show_format','-of','json',name]))
def read_all(name):
 info=open_movie(name);v=info['streams'][0]
 assert (v['codec_name'],v['width'],v['height'],v['avg_frame_rate'],v['color_space'])==('h264',1920,1080,'24/1','bt709')
 pts=sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts','-of','csv=p=0',name])
 pts=np.sort(np.array([int(i.split(b',')[0]) for i in pts.splitlines() if i]))
 num,den=map(int,v['time_base'].split('/'))
 assert np.array_equal(pts*num*24,np.arange(len(pts))*den),(name,pts[:5],pts[-5:])
 raw=sp.check_output(['ffmpeg','-nostdin','-xerror','-v','error','-threads','3','-i',name,'-map','0:v:0','-an','-sn','-filter_threads','1','-vf','scale=160:90:flags=area:in_color_matrix=bt709,format=rgb24,format=gray','-fps_mode','passthrough','-f','rawvideo','-'])
 grey=np.frombuffer(raw,'uint8').reshape((-1,90,160))
 assert len(grey)==int(v['nb_frames'])==len(pts)
 return grey
def mae(a,b):return np.abs(a.astype('i2')-b).mean(axis=(1,2))
def compare(a,b):
 assert len(a)==2*len(b)
 errors=np.stack([mae(a[::2],b),mae(a[1::2],b)],axis=1)
 holds=mae(a[::2],a[1::2])
 x={'decoded_frames':len(a),'exposures':len(b),'mean_abs':float(errors.mean()),'max_abs_mean':float(errors.max()),'worst_index':int(errors.argmax()),'hold_mean':float(holds.mean()),'hold_max':float(holds.max())}
 print(json.dumps(x),flush=True)
 return x,errors,holds
def ref(n):return np.fromfile('out/reel%d.mp4.ref'%n,'u1').reshape((-1,90,160))
def verify(name,expected,out):
 a=read_all(name)
 x,err,diff=compare(a,expected)
 out=Path(out)
 np.save(str(out)+'.npy',a)
 out.with_suffix('.json').write_text(json.dumps(x,indent=2))
 np.savetxt(out.with_suffix('.csv'),np.column_stack((np.arange(len(expected)),err,diff)),fmt=['%d','%.5f','%.5f','%.5f'],delimiter=',',header='exposure,first_MAE,second_MAE,pair_MAE',comments='')
 assert x['max_abs_mean']<4.0 and x['hold_max']<1.5
 return a
if __name__=='__main__':
 for label in sys.argv[1:]:
  if label.isdigit():
   j=int(label);verify('out/reel%d.mp4'%j,ref(j),'work/reel%d'%j)
  else:
   b=np.concatenate([ref(j) for j in range(1,6)])
   assert len(b)==2160
   a=verify(label,b,'qa/release')
   assert np.array_equal(np.concatenate([np.load('work/reel%d.npy'%j) for j in range(1,6)]),a)
   for cut in [72,130,193,230,316,352,397,442,527,710,786,810,848,1026,1154,1309,1352,1653,1897,1949,1968,2067]:
    wrong=mae(a[cut*2:cut*2+1],b[cut-1:cut])[0]
    assert wrong>=4,(cut,wrong)
   print('All five decoded reels match the release at review size. Detected displaced pictures at 22 cuts.')
