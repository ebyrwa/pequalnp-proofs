"""Check all matching coefficients in an integer list of determinant products.

Run: python check_witness.py witness-4-164-16.txt [additional files ...]
The filename gives board count, term count and the common denominator.
Only Python's standard library is required.
"""
from collections import defaultdict
from itertools import combinations, permutations, product
from pathlib import Path
import sys

def edge_signings():
    perm = list(permutations(range(3)))
    match = [sum(1 << (3*i+j) for i,j in enumerate(p)) for p in perm]
    parity = [sum(i>j for i,j in combinations(p,2)) % 2 for p in perm]
    realized = {}
    for mask in range(512):
        col = tuple((-1)**(par+(mask & m).bit_count()) for par,m in zip(parity,match))
        if col[0] == 1:
            realized.setdefault(col,mask)
    cols = [(1,)+s for s in product((1,-1),repeat=5) if s.count(-1)%2]
    assert len(cols)==16 and set(realized)==set(cols)
    return [[parity[j] ^ ((realized[col] & match[j]).bit_count() % 2)
             for j in range(6)] for col in cols]

def check(path):
    path = Path(path)
    n,size,den = map(int,path.stem.split('-')[1:])
    rows = [tuple(map(int,s.split())) for s in path.read_text().splitlines()]
    assert n>0 and den>0 and len(rows)==size and len({r[:-1] for r in rows})==size
    assert all(len(r)==n+1 and all(0<=j<16 for j in r[:-1]) and r[-1] for r in rows)
    signs=edge_signings()
    masks=[[sum(1<<j for j,row in enumerate(rows) if signs[row[t]][p])
            for p in range(6)] for t in range(n)]
    buckets=defaultdict(int)
    for j,row in enumerate(rows):
        buckets[row[-1]] |= 1<<j
    total=sum(r[-1] for r in rows)
    assert total==den
    def all_signs(part):
        out=[0]
        for mask in part:out=[before^choice for before in out for choice in mask]
        return out
    left=all_signs(masks[:n//2]);right=all_signs(masks[n//2:])
    assert len(left)*len(right)==6**n
    for l in left:
        for r in right:
            neg=l^r
            assert total-2*sum(k*(neg & bucket).bit_count() for k,bucket in buckets.items())==den
    print(f'{path.name}: {size} distinct terms, {6**n} matching coefficients each equal {den}/{den}.')

if __name__=='__main__':
    for filename in sys.argv[1:]:check(filename)
