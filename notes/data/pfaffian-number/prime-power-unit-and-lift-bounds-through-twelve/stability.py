"""Test every change introducing at most two sites into the 45-term three-board support."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import numpy as np

ROOT=Path(__file__).resolve().parent
labels=np.array([(1,)+w for w in product((1,-1),repeat=5) if w.count(-1)%2],dtype=np.int16)
sites=list(product(range(16),repeat=3))
matrix=np.kron(np.kron(labels.T,labels.T),labels.T)%9
formula=np.loadtxt(ROOT/"formula45.txt",dtype=int)
old=[sites.index(tuple(q[:3])) for q in formula]
coeff=formula[:,3]%9
assert len(set(old))==45 and np.all(coeff!=0) and coeff.sum()%3!=0
assert np.all((matrix[:,old]@coeff-coeff.sum())%9==0)
reduced=matrix.copy()
for i,j in enumerate(old):
    row=i+int(np.flatnonzero(reduced[i:,j]%3)[0])
    reduced[[i,row]]=reduced[[row,i]]
    reduced[i]=(reduced[i]*pow(int(reduced[i,j]),-1,9))%9
    factors=reduced[:,j].copy()
    factors[i]=0
    reduced=(reduced-factors[:,None]*reduced[i:i+1])%9
assert np.array_equal(reduced[:45,old],np.eye(45,dtype=np.int16))
assert not np.any(reduced[45:,old])
groups=defaultdict(list)
for j in sorted(set(range(len(sites)))-set(old)):
    for v in range(1,9):
        key=(reduced[45:,j]*v%9).astype(np.int8).tobytes()
        assert any(key)
        groups[key].append((j,v))
tested=0
for key,choices in groups.items():
    opposite=(-np.frombuffer(key,dtype=np.int8)%9).tobytes()
    if key>=opposite:
        continue
    for i,u in choices:
        for j,v in groups.get(opposite,()):
            if i==j:
                continue
            remaining=(coeff-u*reduced[:45,i]-v*reduced[:45,j])%9
            assert 2+np.count_nonzero(remaining)>=45
            tested+=1
assert tested==336
print("All 45 pivot columns are independent modulo three.")
print("No one-site change survives. All 336 two-site assignments require at least 45 terms.")
