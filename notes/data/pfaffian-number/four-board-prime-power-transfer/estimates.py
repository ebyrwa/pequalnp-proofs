"""Count marked paths exactly and bound the growth at positive 3-adic precision slopes."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
import json
from certificate import BI,ZI,COL,U,HERE,BOUND,WEIGHT,make,profile,v3

def starters(check=False):
    rows=json.loads((HERE/"seeds.json").read_text())
    starts={}
    for item in rows:
        n,d=item["boards"],item["den"]
        terms=item["terms"]
        if check:
            assert d>0 and not d&(d-1)
            assert len({tuple(row[:-1]) for row in terms})==len(terms)
            for site in product(range(6),repeat=n):
                assert sum(row[-1]*prod(COL[j][s] for j,s in zip(row[:-1],site)) for row in terms)==d
        where=BI+[ZI]
        starts[n]=Counter((where.index(w[-2]),v3(w[-1])) for w in terms)
    return starts

def mat(mark,scheme):
    return [[sum(freq*mark**a for a,freq in p.items()) for p in row] for row in scheme]
def times(m,vec):
    return [sum(a*b for a,b in zip(row,vec)) for row in m]

def blocks(t,scheme):
    # Reverse recurrence: continuation starting with one unit of each label and precision.
    return [[sum(count for v,count in scheme[i][j].items() if d==v) if d>=0 else 0
             for b in range(1,t+1) for j in range(11) for d in [a-b]] for a in range(1,t+1) for i in range(11)]
def start_count(start,t,vec):
    return sum(freq*vec[(t-k-1)*11+j] for (j,k),freq in start.items() if k<t)
def threshold(t,scheme,starts):
    K=blocks(t,scheme)
    v=[1]*len(K)
    values={}
    steps=None
    for k in range(750):
        for n,z in starts.items():
            total_n=3*k+n
            count=start_count(z,t,v)
            values[total_n]=min(values.get(total_n,count),count)
        nxt=times(K,v)
        if steps is None and all(27*a<=512*b for a,b in zip(nxt,v)):
            steps=k
        v=nxt
        if steps is not None and 3*k>200 and all(3**(j-6)*values[j]<806*8**(j-6) for j in range(3*k-2,3*k+1)):
            if k>steps+2:break
    assert steps is not None and k<749 and k>steps+2
    failures=[n for n,count in values.items() if n>=6 and count*3**(n-6)>=806*8**(n-6)]
    print("precision exponent",t,"strict integer comparison for all boards from",max(failures,default=5)+1,"recurrence decreases ratio from step",steps)
    return max(failures,default=5)+1,steps

