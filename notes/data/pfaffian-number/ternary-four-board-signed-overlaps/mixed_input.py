"""Write the optimum-star and all-even references in the same matching orientation."""
from itertools import product,permutations,combinations
from math import prod
from pathlib import Path
import sys
field=Path(sys.argv[1]);base=Path(__file__).resolve().parent
edges=list(combinations(range(5),2));W=[tuple(1 if i in (*e,5) else -1 for i in range(6))for e in edges]
S=[(i,)*4 for i in range(10)]
for p in permutations(range(5)):
    if sum(a>b for i,a in enumerate(p)for b in p[i+1:])%2:S.append(tuple(edges.index(tuple(sorted((p[0],j))))for j in p[1:]))
B=[(1,)+c for c in product((1,-1),repeat=5)if c.count(-1)==3]
T=[]
for line in (base/'reference72.txt').read_text().splitlines():
    *ids,c=map(int,line.split());sg=[B[i][-1]for i in ids]
    t=[W.index(tuple(h*v for v in B[i]))for h,i in zip(sg,ids)];T.append((*t,c*prod(sg)))
for terms in ([(*t,1)for t in S],T):
    assert all(sum(c*prod(W[i][k]for i,k in zip(t,m))for *t,c in terms)%3==1 for m in product(range(6),repeat=4))
assert len(set(tuple(t[:2])for t in T))==72
with (field/'mixed.in').open('w')as f:
    for g in permutations(range(6)):
        images=[];signs=[]
        for v in W:
            p=[v[i]for i in g];sg=p[-1];images.append(W.index(tuple(sg*a for a in p)));signs.append(sg)
        print(*images,*signs,file=f)
    for t in S:print(*t,file=f)
    for t in T:print(*t,file=f)
