"""Verify each matching coefficient of a signed determinant formula over F3."""
from itertools import permutations,product
from pathlib import Path
from collections import Counter
import sys

def verify(path):
    signed=[]
    for mask in range(512):
        values=[]
        for p in permutations(range(3)):
            inv=sum(p[a]>p[b]for a in range(3)for b in range(a+1,3))
            flips=sum((mask>>(3*a+p[a]))&1 for a in range(3))
            values.append(1-2*((inv+flips)%2))
        signed.append(values)
    rows=[list(map(int,line.split()))for line in path.read_text().splitlines()if line and not line.startswith('#')]
    assert len(rows)==len(set(map(tuple,rows)))==184
    totals=[0]*(6**5)
    for row in rows:
        assert len(row)==5 and all(0<=i<512 for i in row)
        v=[1]
        for mask in row:
            v=[t*z for t in v for z in signed[mask]]
        for i,z in enumerate(v):totals[i]+=z
    assert all(t%3==1 for t in totals)
    print(path.name, '184 distinct terms, all 7,776 coefficients equal one in F3.')
    print('Integer coefficient histogram',sorted(Counter(totals).items()))
if __name__=='__main__':
    for arg in sys.argv[1:]:verify(Path(arg))
