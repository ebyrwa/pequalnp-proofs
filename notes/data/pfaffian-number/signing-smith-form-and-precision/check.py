from itertools import permutations,product
from math import comb,prod
from collections import Counter
from pathlib import Path
import json

def dot(x,y):return sum(a*b for a,b in zip(x,y))
COL=[(1,)+w for w in product((1,-1),repeat=5) if w.count(-1)%2]
def row_transform():
    eye=[tuple(int(i==j) for j in range(6)) for i in range(6)]
    rows=[eye[0]]+[tuple(x-y for x,y in zip(eye[i],eye[0])) for i in range(1,5)]+[(-3,1,1,1,1,1)]
    assert abs(sum((-1)**sum(p[i]>p[j] for i in range(6) for j in range(i+1,6))
                   *prod(r[q] for r,q in zip(rows,p)) for p in permutations(range(6))))==1
    assert all(dot(r,c)%2**v==0 for r,v in zip(rows,(0,1,1,1,1,2)) for c in COL)
    assert [sum(r) for r in rows]==[1,0,0,0,0,2]

def v2_bounds(n,s):
    costs=sorted(sum(xs) for xs in product((0,1,1,1,1,2),repeat=n))
    assert 1<=s<=len(costs)
    pure=sum(costs[:s])
    aug=[]
    for h in range(n+1):
        a=costs.copy();a.remove(2*h)
        aug.append(h+sum(a[:s-1]))
    return pure,min(aug)

def strict_threshold(n,k,p=3):
    # Largest tested augmented minor has size k+1. Compare with exact squares.
    specs=[(s,v2_bounds(n,s)[1]) for s in range(1,min(k+1,6**n)+1)]
    def enough(t):return all(p**(2*t)*4**e > s**s for s,e in specs)
    t=0
    while not enough(t):t+=1
    return t

def check_cuts():
    rows=json.loads((Path(__file__).resolve().parent/"covectors.json").read_text())
    assert len(rows)==127
    for m,q in rows.items():
        assert sum(1<<i for i,a in enumerate(COL) if dot(a,q))==int(m)
        assert sum(q)%9
    assert sum(sum(v)%3!=0 for v in rows.values())==96
    assert sum(int(m).bit_count()==6 for m in rows)==16 and "27030" in rows
    return rows

if __name__=="__main__":
    row_transform();check_cuts()
    for n,k in [(2,12),(3,40),(3,41),(3,42)]:
        print(n,k,strict_threshold(n,k))
    assert strict_threshold(2,12)==6 and strict_threshold(3,42)==29
    assert v2_bounds(3,43)==(72,71)
    assert sum(1 for _ in check_cuts())==127
    print("Checked 127 low-loss cut supports and the 30, 31 and 32 digit transfers.")
