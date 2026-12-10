"""Smith-normalized signing columns in characteristic two."""
from itertools import combinations,combinations_with_replacement,product,permutations
from functools import reduce
from operator import xor
from collections import Counter,defaultdict
from pathlib import Path

COLS=[(1,)+c for c in product((1,-1),repeat=5) if c.count(-1)%2]
def select(bits):return [i for i in range(16) if bits>>i&1]
def mask(ids):return sum(1<<i for i in ids)
# Local row map U, followed by division of its rows by (1,2,2,2,2,4).
def transformed(c):
    return (c[0],)+tuple((c[i]-c[0])//2 for i in range(1,5))+((sum(c)-4*c[0])//4,)
def bitvec(v):return sum((a%2)<<i for i,a in enumerate(v))
V=[bitvec(transformed(c))for c in COLS];u=1<<5
supports=[mask(i for i,v in enumerate(V)if (w&v).bit_count()%2)for w in range(32,64)]
cuts=[s for s in supports if s.bit_count()==6]
assert len(set(supports))==32 and len(cuts)==16
PL=[mask(sub)for sub in combinations(range(16),4)if reduce(xor,(V[i]for i in sub))==u]
assert len(PL)==80
# Affine translations on the four visible linear coordinates compose with
# all permutations of the six matching coefficients.
coord={v>>1&15:i for i,v in enumerate(V)}
trans=[[coord[(a>>1&15)^k]for a in V]for k in range(16)]
where={tuple(s*x for x in v):i for i,v in enumerate(COLS)for s in [-1,1]}
perms=[]
for p in permutations(range(6)):
    g=[where[tuple(c[k]for k in p)]for c in COLS]
    perms.extend(tuple(t[j]for j in g)for t in trans)
assert len(set(perms))==11520

def margins12():
    rows=set()
    for e in combinations_with_replacement(cuts,4):
        if reduce(xor,e):continue
        x=tuple(sum(b>>i&1 for b in e)//2 for i in range(16))
        if all(sum(x[j]for j in select(b))>=4 for b in supports):rows.add(x)
    check=set(rows);reps=[]
    while check:
        x=min(check);orb={tuple(x[j]for j in p)for p in perms}
        assert orb<=rows
        check-=orb;reps.append(x)
    return rows,reps

def main():
    rows,reps=margins12()
    print('Columns',V,'planes',len(PL),'margins',len(rows),'orbits',len(reps))
    for x in reps:
        k=Counter(sum(x[i]for i in select(m))for m in cuts)
        print(x,k)
    with open('binary.in','w')as f:
        print(len(PL),len(cuts),len(reps),file=f)
        print(*V,file=f);print(*PL,file=f);print(*cuts,file=f)
        for row in reps:print(*row,file=f)

if __name__=='__main__':main()
