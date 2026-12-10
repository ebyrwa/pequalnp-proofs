"""Matching signs and exact ternary linear algebra."""
from itertools import permutations,product
from math import prod
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
C=np.array([(1,)+v for v in product((1,-1),repeat=5)if v.count(-1)%2],dtype=np.int16)
SITES=np.array(list(product(range(6),repeat=5)),dtype=int)


def source(number):
    lookup={tuple(c):i for i,c in enumerate(C)}
    def atom(mask):
        z=[]
        for pi in permutations(range(3)):
            k=sum(pi[i]>pi[j] for i in range(3)for j in range(i+1,3))
            k+=sum((mask>>(3*i+pi[i]))&1 for i in range(3))
            z.append(1-2*(k%2))
        return lookup[tuple(z[0]*v for v in z)],z[0]
    out=[];coef=[]
    for line in (HERE/f'five184-{number}.txt').read_text().splitlines():
        if line and not line.startswith('#'):
            labels,signs=zip(*(atom(int(k))for k in line.split()))
            out.append(labels);coef.append(prod(signs))
    return np.array(out),np.array(coef,dtype=np.int16)


def words(labels):
    return np.prod(C[labels[:,None,:],SITES[None,:,:]],axis=2,dtype=np.int16)


def pivots(matrix):
    a=matrix.copy()%3
    n=0;selected=[]
    for j in range(a.shape[1]):
        hit=np.flatnonzero(a[n:,j])
        if len(hit):
            i=n+hit[0]
            a[[n,i]]=a[[i,n]]
            a[n]=(a[n]*a[n,j])%3
            a[n+1:]=(a[n+1:]-a[n+1:,j,None]*a[n])%3
            selected.append(j);n+=1
            if n==len(a):break
    return selected


def inverse(matrix):
    n=len(matrix)
    a=np.column_stack((matrix,np.eye(n,dtype=np.int16)))%3
    for j in range(n):
        i=j+np.flatnonzero(a[j:,j])[0]
        a[[j,i]]=a[[i,j]]
        a[j]=(a[j]*a[j,j])%3
        scale=a[:,j].copy()
        scale[j]=0
        a=(a-scale[:,None]*a[j])%3
    assert np.array_equal(a[:,:n],np.eye(n))
    return a[:,n:]
