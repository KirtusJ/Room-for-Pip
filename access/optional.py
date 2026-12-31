"""Keep the first timed-text track optional on MP4 muxers which re-enable it."""
import sys,struct,os
path=sys.argv[1]
def boxes(start,end):
 while start<end:
  f.seek(start);size,name=struct.unpack('>I4s',f.read(8))
  assert 8<=size<=end-start
  yield name,start+8,start+size
  start+=size
def child(start,end,name):
 return next((a,b) for tag,a,b in boxes(start,end) if tag==name)
with open(path,'r+b') as f:
 moov=child(0,os.stat(path).st_size,b'moov')
 found=0
 for name,a,b in boxes(*moov):
  if name!=b'trak':continue
  h,_=child(*child(a,b,b'mdia'),b'hdlr')
  f.seek(h+8);kind=f.read(4)
  if kind not in (b'sbtl',b'subt',b'text'):continue
  desc,_=child(*child(*child(*child(a,b,b'mdia'),b'minf'),b'stbl'),b'stsd')
  f.seek(desc+12)
  if f.read(4)!=b'tx3g':continue
  header,_=child(a,b,b'tkhd')
  f.seek(header+3);flags=f.read(1)[0]
  f.seek(header+3);f.write(bytes([flags&~1]))
  found+=1
 assert found==1
