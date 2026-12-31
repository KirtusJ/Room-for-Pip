from pathlib import Path
import subprocess as sp,os
H=os.environ.get('HUMBOLDT','./Humboldt/humboldt')
original=Path('work/negative').read_bytes()
def test(payload,verdict):
 r=sp.run([H,'run','work/exam.hb','-'],input=payload,capture_output=True)
 assert r.returncode==verdict,(r.returncode,r.stdout,r.stderr)
 print((r.stdout if verdict==0 else r.stderr).decode().replace('\n',' ')[:135])
test(original,0)
for name,from_,to in [
 ('drop last',b'F 2159 ',b''),('frame repeated',b'F 210 ',b'F 209 '),
 ('misplaced plate',b'D 3 1308 ',b'D 3 1307 '),('missing wing',b'T 54 ',b'T 63 '),
 ('zero scale',b'T 10 -2310 0 46 0 0 65 1000',b'T 10 -2310 0 46 0 0 65 0'),
 ('missed detent',b'T 73 -97',b'T 73 -87'),('extra joint',b'T 56 ',b'T 55 '),
 ('skipped shot',b'F 2067 56 ',b'F 2067 57 '),('wild gain',b'D 0 0 0 0 0 ',b'D 0 0 0 0 1001 '),
 ('subframe voice',b'S 1 356000 ',b'S 1 356007 '),('invalid lens',b'497 120 5 1000',b'0 120 5 1000')]:
 assert from_ in original
 payload=original[:original.index(from_)] if name=='drop last' else original.replace(from_,to,1)
 print('Rejected',name,'|',end=' ')
 test(payload,1)
for name,i,record,idx,value in [('frozen selector',718,b'T 80 ',6,b'660'),('spring stuck',1954,b'T 80 ',6,b'-660'),('empty wall',1896,b'F 1896 ',6,b'30000')]:
 start=original.index(record,original.index(('F %s '%i).encode()))
 end=original.index(b'\n',start)
 row=original[start:end].split(b' ')
 row[idx]=value
 print('Rejected',name,'|',end=' ')
 test(original[:start]+b' '.join(row)+original[end:],1)
