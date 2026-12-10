"""Exact local signing data and the two published sources."""
from itertools import combinations,permutations,product
from functools import reduce
from math import prod
from pathlib import Path
import json
import numpy as np

ROOT=Path(__file__).resolve().parent
labels=[(1,)+p for p in product((1,-1),repeat=5) if p.count(-1)==3]
B=np.array(labels,dtype=int)
G=[tuple(labels.index(tuple(v[p[0]]*v[i] for i in p)) for v in labels) for p in permutations(range(6))]
edges=list(combinations(range(6),2))
F=np.array([[2*sum(x*(-1 if i in e else 1) for i,x in enumerate(v))%3 for v in labels] for e in edges])
A=(F!=0).astype(int)
def rank(x):
    x=x.copy()%3;i=0
    for j in range(x.shape[1]):
        h=np.flatnonzero(x[i:,j])
        if not len(h):continue
        k=i+h[0];x[[k,i]]=x[[i,k]]
        x[i]=x[i]*x[i,j]%3
        v=x[:,j].copy();v[i]=0;x=(x-v[:,None]*x[i])%3
        i+=1
        if i==len(x):break
    return i

def at_masks(mask):
    p3=list(permutations(range(3)))
    v=tuple((-1)**(sum(p[i]>p[j] for i,j in combinations(range(3),2))
                      +sum((mask>>(3*i+p[i]))&1 for i in range(3))) for p in p3)
    return labels.index(tuple(q*v[0] for q in v)),v[0]

def five():
    out=[]
    for line in (ROOT/'five184-0.txt').read_text().splitlines():
        if line and not line.startswith('#'):
            a=[at_masks(int(t))for t in line.split()]
            out.append((tuple(k for k,s in a),prod(s for k,s in a)))
    return out

def three():
    return [[(tuple(w),1 if s==1 else -1) for w,s in zip(sites,signs)]
            for sites,signs,orbit in json.loads((ROOT/'ternary28orbits.json').read_text())]

def tensor(w):return reduce(np.kron,(B[i] for i in w))

def check_maps():
    p,q=three();s=five()
    assert len(s)==184 and len(p)==len(q)==28
    for src in (p,q,s):
        n=len(src[0][0]);rows=np.zeros((10,6**(n-1)),dtype=int)
        for w,c in src:rows[w[0]]+=c*tensor(w[1:])
        assert np.all((B.T@rows)%3==1)
        both=np.column_stack((B,rows))
        assert rank(both)==rank(np.vstack((both,np.ones(both.shape[1],dtype=int))))==5
    deg=np.bincount([w[0]for w,c in s],minlength=10)
    assert deg[0]==22 and all(deg[1:]==18)
    z=[(w[1:]+v[1:],s1*s2) for w,s1 in s for v,s2 in p if w[0]==v[0]]
    assert len(z)==len({w for w,c in z})==508
    assert np.all(sum(c*tensor(w) for w,c in z)%3==1)
    assert np.all(np.bincount([w[0] for w,c in p])==[1]+[3]*9)
    d=np.bincount([w[0] for w,c in q]);assert any(np.array_equal(d,2+2*row) for row in A)
    print('Checked both marked maps, 508 distinct six-board words and all 46,656 matching coefficients.')
