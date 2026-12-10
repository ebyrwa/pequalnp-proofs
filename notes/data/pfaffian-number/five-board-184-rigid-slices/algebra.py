"""Exact F3 vector arithmetic and the full one-board projective signing dictionary."""
from itertools import permutations,product
from pathlib import Path
import numpy as np
D=Path(__file__).resolve().parent
A=np.array([(1,)+r for r in product((1,-1),repeat=5)if r.count(-1)%2],dtype=np.int16)
SITES=np.array(list(product(range(6),repeat=4)))
PAIR=(A[:,None,:,None]*A[None,:,None,:]).reshape(256,36)
def quotient(rows,values):
    m=rows.copy()%3
    r=values.copy()%3
    n=0
    for j in range(m.shape[1]):
        nz=np.flatnonzero(m[n:,j])
        if not len(nz):
            continue
        t=n+int(nz[0])
        m[[n,t]]=m[[t,n]]
        m[n]=m[n]*m[n,j]%3
        m[n+1:]=(m[n+1:]-m[n+1:,j,None]*m[n])%3
        r=(r-r[:,j,None]*m[n])%3
        n+=1
    return n,r

def projective_classes(flattening):
    r,values=quotient(flattening.T,PAIR)
    multipliers=values[np.arange(256),np.argmax(values!=0,axis=1)]
    normalized=values*multipliers[:,None]%3
    classes={}
    for i,row in enumerate(normalized):
        classes.setdefault(tuple(row),[]).append(i)
    inside=classes.pop((0,)*36,[])
    return r,inside,list(classes.values())


def terms(k):
    lookup={tuple(row):j for j,row in enumerate(A)}
    def signing(mask):
        values=[]
        for p in permutations(range(3)):
            inversions=sum(p[i]>p[j]for i in range(3)for j in range(i+1,3))
            exponent=inversions+sum((mask>>(3*i+p[i]))&1 for i in range(3))
            values.append((-1)**exponent)
        return lookup[tuple(values[0]*v for v in values)],values[0]
    words=[];coef=[]
    for line in (D/f'five184-{k}.txt').read_text().splitlines():
        if not line or line.startswith('#'):continue
        w,c=zip(*(signing(int(s))for s in line.split()));words.append(w);coef.append(np.prod(c))
    assert len(set(words))==184
    return np.array(words),np.array(coef,dtype=np.int16)
