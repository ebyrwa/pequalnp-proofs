from collections import defaultdict
from pathlib import Path
import json
cases=json.loads(Path('ref.json').read_text())[0]
W=[1,2,3,4,6,8,9,12,16,18,24,27,32,36,48,54,64,72];odd=sum(1<<i for i,n in enumerate(W)if n%2)
with open('signedtests.in')as f:
 n=int(f.readline());keys={tuple(map(int,f.readline().split())):j for j in range(n)}
P=defaultdict(set)
for l in Path('localbound.log').read_text().splitlines():
 q,*records=map(int,l.split());ids=tuple(records[:3]);m=records[3:];k,h,e=cases[q]
 ty=[]
 for c in range(3):
  z=1<<(2-c);a,b=[j for j in range(3)if j!=c];s=z|(1<<(2-a));t=z|(1<<(2-b))
  if e[z]or e[s]or e[t]:ty.append(-1);continue
  ty.append(keys[(m[z]&odd|1,m[s]&odd|1,m[t]&odd|1,m[7]|3,h[7],e[7])])
 P[(q,*ty)].add(ids)
with open('virtual.in','w')as f:
 print(len(P),file=f)
 for t,rows in sorted(P.items()):
  print(*t,len(rows),file=f)
  for row in sorted(rows):print(*row,file=f)
print('virtual cases',len(P))
