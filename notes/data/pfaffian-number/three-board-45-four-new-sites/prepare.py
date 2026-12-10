"""Build the Z/9 residuals outside the given support."""
from itertools import product
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent

def prepare(dest):
    labels=np.array([(1,)+v for v in product((1,-1),repeat=5)if v.count(-1)%2],dtype=np.int16)
    mat=np.kron(np.kron(labels.T,labels.T),labels.T)%9
    rows=np.loadtxt(ROOT/"formula45.txt",dtype=int)
    old=np.array([256*i+16*j+k for i,j,k in rows[:,:3]])
    coeff=rows[:,3]%9
    assert len(set(old))==45 and all(coeff) and coeff.sum()%3
    assert np.all((mat[:,old]@coeff-coeff.sum())%9==0)
    for i,j in enumerate(old):
        pivot=i+int(np.flatnonzero(mat[i:,j]%3)[0])
        mat[[i,pivot]]=mat[[pivot,i]]
        mat[i]=mat[i]*pow(int(mat[i,j]),-1,9)%9
        factors=mat[:,j].copy();factors[i]=0
        mat=(mat-factors[:,None]*mat[i])%9
    assert np.array_equal(mat[:45,old],np.eye(45,dtype=int)) and not np.any(mat[45:,old])
    new=sorted(set(range(4096))-set(old))
    with dest.open("wb") as out:
        out.write(coeff.astype('u1').tobytes())
        out.write(mat[:,new].T.astype('u1').tobytes())
    return old,new,coeff
