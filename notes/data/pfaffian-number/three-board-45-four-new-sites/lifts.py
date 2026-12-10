"""Lift ternary coefficients on each classified support and check the integer tensor."""
from itertools import product
from collections import Counter
import numpy as np
from prepare import ROOT

def assess(candidates,matrix,old,new,coeff):
    reduced=np.fromfile(matrix,dtype='u1',offset=45).reshape(4051,216).astype('i2')
    rows=np.loadtxt(ROOT/'formula45.txt',dtype=int)
    denominator=int(rows[:,-1].sum())
    assert denominator==8
    labels=np.array([(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)%2],dtype='i2')
    physical=np.kron(np.kron(labels.T,labels.T),labels.T)
    assert np.all(physical[:,old]@rows[:,3]==denominator)
    seen=set()
    counts=Counter()
    formulas=[]
    for row in candidates.read_text().splitlines():
        k,*data=map(int,row.split())
        ids=data[::2]
        residues=data[1::2]
        assert len(ids)==k and ids==sorted(set(ids))
        assert all(v in (1,2) for v in residues)
        key=tuple(data)
        assert key not in seen
        seen.add(key)
        sites=[new[i] for i in ids]
        tab=reduced[ids]
        solutions=0
        for add in product(*(range(v,9,3) for v in residues)):
            z=np.array(add,dtype='i2')@tab
            if np.any(z[45:]%9):
                continue
            remaining=(coeff-z[:45])%9
            if np.count_nonzero(remaining)!=45-k:
                continue
            solutions+=1
            allsites=np.r_[old,sites]
            weights=(np.r_[remaining,add]+4)%9-4
            assert np.all(physical[:,allsites]@weights==denominator)
            formulas.append(sorted((int(j),int(w)) for j,w in zip(allsites,weights) if w))
        assert solutions==1,(ids,solutions)
        counts[k]+=1
    assert counts=={2:24,3:36,4:270}
    return formulas
