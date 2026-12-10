from pathlib import Path
from collections import defaultdict,Counter
from itertools import product
import json,sys
scope='all'
p=Path(scope+'-rec.in');rmap=defaultdict(set)
for line in p.read_text().splitlines():
 i,*r=map(int,line.split());rmap[i].add(tuple(r))
R=defaultdict(set)
cases=json.loads(Path('ref.json').read_text())[0]
for q,a,i,us in json.loads(Path('live.json').read_text()):
 if not any(rmap[u]for u in us):continue
 for u in us:R[q,a,i].update(rmap[u])
T=defaultdict(set)
for(k,a,i),v in R.items():T[k,a].update(v)
tests=[set(),set()];ns=Counter()
for k,_ in sorted(T):
 if (k,0)not in T or (k,1)not in T or(k,2)not in T:continue
 if k in ns:continue
 for c in range(3):
  a,b=[j for j in range(3)if c!=j]
  for t in range(2):
   def roles(ax):
    pos=[j for j in range(3)if j!=ax].index(c)
    return {r[2*pos+t]for r in T[k,ax]}
   ps=[roles(z)for z in [a,b]]
   ns[k]+=len(ps[0])*len(ps[1])
   tests[t].update(tuple(sorted((i,j)))for i,j in product(*ps))
print('unique projection tests',list(map(len,tests)),'max',ns.most_common(3))
for c,z in enumerate(tests):
 with open(f'{scope}-pair{c}.in','w')as f:
   print(len(z),file=f)
   for a,b in sorted(z):print(a,b,file=f)
with open(scope+'-records.txt','w')as f:
 for (q,a,i),rs in R.items():
  for r in sorted(rs):print(q,a,i,*r,file=f)
