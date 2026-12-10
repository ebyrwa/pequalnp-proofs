from collections import defaultdict
from pathlib import Path
from itertools import product
from functools import lru_cache
import json

data=defaultdict(set)
for l in Path('full-rec.in').read_text().splitlines():
 u,*r=map(int,l.split()); data[u].add(tuple(r))
R={}
for q,a,i,J in json.loads(Path('fullrefs.json').read_text()):
 R[q,a,i]=set.union(*(data[u]for u in J)) if J else set()
with open('full-records.txt','w')as f:
 for (q,a,i),r in sorted(R.items()):
  for s in sorted(r):print(q,a,i,*s,file=f)
ok=[{tuple(map(int,l.split()))for l in Path(f'pass{t}.in').read_text().splitlines()}for t in range(2)]
passed={tuple(map(int,l.split()))for l in Path('signedpass.in').read_text().splitlines()}
with open('signedtests.in')as f:
 known={tuple(map(int,f.readline().split())):k for k in range(int(f.readline()))}
W=[1,2,3,4,6,8,9,12,16,18,24,27,32,36,48,54,64,72];odd=sum(1<<i for i,w in enumerate(W)if w%2)
cs=json.loads(Path('ref.json').read_text())[0]
domain={tuple(int(z)for z in s.split()[:4]):list(map(int,s.split()[4:]))for s in Path('localbound.log').read_text().splitlines()}
ssPairs=set();bbPairs=set();groups=defaultdict(set);types={}
@lru_cache(None)
def roles(q,a,i,c):
 pos=4*[j for j in range(3)if j!=a].index(c)
 return {r[pos:pos+4] for r in R[q,a,i]}
for line in Path('signedtuples.in').read_text().splitlines():
 q,*ids=map(int,line.split()); k,h,e=cs[q]; mm=domain[q,*ids];form=[];sst=[]
 for c in range(3):
  a,b=[j for j in range(3) if j!=c];base=1<<(2-c)
  cells=[base,base|(1<<(2-a)),base|(1<<(2-b)),7]
  osig=(mm[cells[0]]&odd|1,mm[cells[1]]&odd|1,mm[cells[2]]&odd|1,mm[7]|3,h[7],e[7])
  old=-1 if any(e[z]for z in cells[:3])else known[osig]
  full=tuple(mm[z]|3 for z in cells)+(h[7],e[7])
  kind=types.setdefault(full,len(types));form.append(old);sst.append(kind)
  for l,r in product(roles(q,a,ids[a],c),roles(q,b,ids[b],c)):
   if tuple(sorted((l[0],r[0])))not in ok[0]or tuple(sorted((l[1],r[1])))not in ok[1]:continue
   if old>=0 and (old,l[1],r[1])not in passed:continue
   bbPairs.add(tuple(sorted((l[2],r[2]))));ssPairs.add((kind,l[3],r[3]))
 groups[q,*form,*sst].add(tuple(ids))
with open('fullvirtual.in','w')as f:
 print(len(groups),file=f)
 for k,rows in sorted(groups.items()):
  print(*k,len(rows),file=f)
  for r in sorted(rows):print(*r,file=f)
with open('tights.in','w')as f:
 print(len(bbPairs),file=f)
 for r in sorted(bbPairs):print(*r,file=f)
with open('fulltests.in','w')as f:
 print(len(types),file=f)
 for k,t in types.items():print(*k,file=f)
 print(len(ssPairs),file=f)
 for r in sorted(ssPairs):print(*r,file=f)
print('B and S pairs',len(bbPairs),len(ssPairs),'signed region types',len(types),'virtual groups',len(groups))
