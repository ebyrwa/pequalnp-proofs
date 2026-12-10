"""Test all six orientations for linear marked substitutions over F3."""
from functools import reduce
from itertools import combinations,permutations,product
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent
B=np.array([(1,)+p for p in product((1,-1),repeat=5) if p.count(-1)==3])
def signing(mask):
    xs=[]
    for p in permutations(range(3)):
        odd=sum(p[i]>p[j] for i,j in combinations(range(3),2))
        n=sum((mask>>(3*i+j))&1 for i,j in enumerate(p))
        xs.append((-1)**(n+odd))
    return next(i for i,b in enumerate(B) if np.array_equal(b,np.array(xs)*xs[0])),xs[0]
def rank(a):
    a=a.copy()%3;r=0
    for j in range(a.shape[1]):
        nz=np.flatnonzero(a[r:,j])
        if not len(nz):continue
        k=r+nz[0];a[[k,r]]=a[[r,k]]
        a[r]=a[r]*a[r,j]%3;col=a[:,j].copy();col[r]=0;a=(a-col[:,None]*a[r])%3;r+=1
        if r==len(a):break
    return r
def formula(path):
    out=[]
    for row in path.read_text().splitlines():
        if row and not row.startswith('#'):
            factors=[signing(int(v)) for v in row.split()]
            out.append((tuple(i for i,s in factors),int(np.prod([s for i,s in factors]))))
    return out
def audit(path):
    words=formula(path)
    for t in range(6):
        rows=np.zeros((10,6**5),dtype=np.int16);tails=set()
        for w,sgn in words:
            tail=w[:t]+w[t+1:];tails.add(tail)
            rows[w[t]]+=sgn*reduce(np.kron,(B[i] for i in tail))
        assert np.all((B.T@rows)%3==1)
        both=np.c_[B,rows]
        r=rank(both); aug=rank(np.vstack((both,np.ones(both.shape[1],dtype=int))))
        assert r==aug==rank(B)==5 and len(tails)==460
        print(path.name,t,'rank',r,'augmented',aug,'tails',len(tails),flush=True)
if __name__=='__main__':
    for path in sorted(ROOT.glob('six460-*.txt')):audit(path)
