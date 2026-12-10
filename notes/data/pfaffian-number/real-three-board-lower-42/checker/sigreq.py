from collections import defaultdict,Counter
from itertools import product
from functools import lru_cache
from pathlib import Path
import json
cases=json.loads(Path('ref.json').read_text())[0]
W=[1,2,3,4,6,8,9,12,16,18,24,27,32,36,48,54,64,72]
odd=sum(1<<i for i,w in enumerate(W)if w%2)
R=defaultdict(set)
for line in Path('all-records.txt').read_text().splitlines():
 q,a,i,*v=map(int,line.split());R[q,a,i].add(tuple(v))
ok=[{tuple(map(int,l.split()))for l in Path(f'pass{c}.in').read_text().splitlines()}for c in range(2)]
@lru_cache(None)
def pairs(q,a,b,c,i,j):
 pa=2*[d for d in range(3)if d!=a].index(c);pb=2*[d for d in range(3)if d!=b].index(c)
 va={u[pa:pa+2]for u in R[q,a,i]};vb={v[pb:pb+2]for v in R[q,b,j]}
 return {(s,t)for (v,s),(w,t)in product(va,vb)if tuple(sorted((v,w)))in ok[0]and tuple(sorted((s,t)))in ok[1]}
tests=set();typ={};sample=Counter()
def key(c,a,b,mask,h,e):
 u,v,w=[mask[n] for n in (1<<(2-c),(1<<(2-c))|(1<<(2-a)),(1<<(2-c))|(1<<(2-b)))]
 return (u&odd|1,v&odd|1,w&odd|1,mask[7]|3,h[7],e[7])
for l in Path('localbound.log').read_text().splitlines():
 q,*r=map(int,l.split());ids=r[:3];m=r[3:];k,h,e=cases[q]
 for c in range(3):
  src=1<<(2-c);a,b=[j for j in range(3)if c!=j]
  if e[src] or e[src|(1<<(2-a))]or e[src|(1<<(2-b))]:continue
  code=key(c,a,b,m,h,e)
  if code not in typ:typ[code]=len(typ)
  z=typ[code]
  ps=pairs(q,a,b,c,ids[a],ids[b]);tests.update((z,i,j)for i,j in ps)
print('numerator types',len(typ),'signed tests',len(tests),flush=True)
with open('signedtests.in','w')as f:
 print(len(typ),file=f)
 for z,j in sorted(typ.items(),key=lambda p:p[1]):print(*z,file=f)
 print(len(tests),file=f)
 for z in sorted(tests):print(*z,file=f)
