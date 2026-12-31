from pathlib import Path
import numpy as np, sys
def records():
 shots=[];poses=[];lens=[];plates={};talk=[]
 for line in Path('work/negative').read_text().splitlines():
  row=line.split();k=row[0]
  if k=='S':talk.append(list(map(int,row[1:])))
  if k=='F':
   n,r,*cam=map(int,row[1:]);assert n==len(shots)
   shots.append(r);lens.append(cam);poses.append({})
  if k=='T':poses[-1][int(row[1])]=list(map(int,row[2:]))
  if k=='D' and int(row[1])>0:plates[n]=int(row[2])
 return shots,poses,lens,plates,talk
def main():
 shots,poses,lens,plates,talk=records()
 effects=[list(map(int,row.split()[1:])) for row in Path('work/cues').read_text().splitlines()]
 assert sorted(talk)==sorted(q for q in effects if q[0]==1)
 assert all(0<=t and t+length<=180*24000 and length>0 for id,t,a,b,length,pan in effects)
 print(f'{len(effects)} sound events inside 4,320,000 sample frames')
 voices={20:0,40:0,60:0}
 for k,t,hz,end,d,pan in talk:
  i=t//2000
  j=20 if hz<400 else 40 if hz<600 else 60
  voices[j]+=1
  assert 0<=t%2000==0
  assert any(poses[y][j][3]>0 for y in (i+1,i+2)),(t,hz,j)
  assert i not in plates
 print('Matched onsets to lower bill action within two exposures',voices)
 for start,f in zip([348,708,1152,1651,2021],[396,809,1308,1896,2066]):
  states=[5-sum(x in p for x in range(74,79)) for p in poses[start:f+1]]
  assert sorted(set(states))==list(range(6)) and states==sorted(states,reverse=True)
  assert shots[f] in (9,21,36,51,55) and plates[f+1]==f
  assert all(lens[i]==lens[f] for i,v in plates.items() if v==f)
  assert (3,f*2000,191,10552) in [tuple(row[:4]) for row in effects]
  assert [2,start*2000,1975,6331,1530,188] in effects
  if start!=2021:assert abs(poses[start][54][4]+915)<=100
  print('Camera %4d -> %4d  |  lamps 5 4 3 2 1 0  |  sample %d  |  print %d'%(start,f,f*2000,f+1))
 print('PASS camera lamp sequences, press and shutter sound anchors, lens and print pointers')
if __name__=='__main__':main()
