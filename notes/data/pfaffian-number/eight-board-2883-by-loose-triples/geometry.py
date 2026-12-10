"""Reconstruct all pair tables from the nine tight cuts missing the heavy label."""
from itertools import combinations, permutations, product
from pathlib import Path
import numpy as np
import sys,subprocess
ROOT=Path(__file__).resolve().parent
import design as v
B=v.balanced
A=np.array(v.hit)[:,B]
edges=v.edges
heavy=0
H=v.columns[B[heavy]]
sides=[[i for i,c in enumerate(H) if c==z] for z in (1,-1)]
grid=[edges.index(tuple(sorted(p))) for p in product(*sides)]
oth=[]
for i,j in product(*sides):
    c=tuple(-z if k in (i,j) else z for k,z in enumerate(H))
    oth.append(B.index(v.columns.index(tuple(z*c[0] for z in c))))
assert len(set(oth))==9 and heavy not in oth
R=A[np.ix_(grid,oth)]
assert np.array_equal(R,np.array([[(i//3==j//3)^(i%3==j%3) for j in range(9)]for i in range(9)]))
flags=[]
for m in combinations(range(15),3):
    if len(set().union(*(set(edges[i]) for i in m)))<6:continue
    flags.append(tuple(int(all(not A[i,j] for i in m)) for j in range(10)))
assert len(set(flags))==15 and all(sum(f)==4 for f in flags)

from collections import Counter
def subcode(tight,active):
    C={0}
    for j in active:
        w=sum(int(v.hit[e][j])<<i for i,e in enumerate(tight))
        C|={a^w for a in C}
    return C
