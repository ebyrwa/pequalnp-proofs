from itertools import product,combinations,permutations
from pathlib import Path
from collections import Counter
A=[(1,)+v for v in product((1,-1),repeat=5)if v.count(-1)%2]
B=[i for i,v in enumerate(A)if v.count(-1)==3]
design={sum(1<<j for j,c in enumerate(B)if sum(A[c][i]*(1 if i not in (a,b)else -1)for i in range(6))%3)for a,b in combinations(range(6),2)}
group={tuple(B.index(A.index(tuple(A[a][p[0]]*A[a][j]for j in p)))for a in B)for p in permutations(range(6))}
small=[c for c in design if not c&1]
assert len(small)==9 and all(any(c>>i&c>>j&1 for c in small)for i,j in combinations(range(1,10),2))
opts=[{()}]
for k in range(1,5):
    opts.append({v for c in design for v in combinations([j for j in range(10)if c>>j&1],k)})
def automorphisms():
    def search(line):
        if len(line)==10:yield (next(iter(set(range(10))-set(line[1:]))),*line[1:]);return
        for q in range(10):
            if q in line:continue
            new=line+[q];k=len(line)
            if all(tuple(sorted(new[j]for j in range(1,k+1)if c>>j&1))in opts[(c&((1<<(k+1))-1)).bit_count()]for c in small if c>>k&1):
                yield from search(new)
    yield from search([-1])
def rank(rows):
    p={}
    for v in rows:
        x=[a%3 for a in v]
        for i,z in sorted(p.items()):
            if x[i]:x=[(a-x[i]*b)%3 for a,b in zip(x,z)]
        j=next((i for i,c in enumerate(x)if c),None)
        if j is not None:p[j]=[x[j]*a%3 for a in x]
    return len(p)
if __name__=='__main__':
    maps=set(automorphisms());print('permutations preserving the nine blocks',len(maps),'full automorphisms',len(group),'additional',len(maps-group))
    from math import prod
    unexpected=Counter()
    for g in maps:
        terms=[(i,g[i])for i in range(10)]
        if g[0]!=0:terms.append((0,0))
        M=[[A[B[a]][i]*A[B[b]][j]for a,b in terms]for i,j in product(range(6),repeat=2)]
        r=rank(M);r2=rank([row+[1]for row in M])
        unexpected[(g in group,g[0]==0,r,r2)]+=1
    print('rank of the 10 or 11 columns and augmented target',unexpected)
