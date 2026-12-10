"""Verify short three-adic descent for three and four determinant boards."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import json
import numpy as np
from sympy import Matrix

ROOT=Path(__file__).resolve().parent
P=np.array([(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)%2])
F=np.array([v for v in product(range(3),repeat=6) if sum(v)%3==1])@P.T%3
H=(F!=0).astype(int)


def kernel(matrix):
    a=matrix.copy()%3
    piv=[]
    for j in range(a.shape[1]):
        k=len(piv)
        nonzero=np.flatnonzero(a[k:,j])
        if not len(nonzero):
            continue
        i=k+nonzero[0]
        a[[k,i]]=a[[i,k]]
        a[k]=a[k]*a[k,j]%3
        scalars=a[:,j].copy()
        scalars[k]=0
        a=(a-scalars[:,None]*a[k])%3
        piv.append(j)
    free=[j for j in range(a.shape[1]) if j not in piv]
    b=np.zeros((len(free),a.shape[1]),dtype=int)
    for k,j in enumerate(free):
        b[k,j]=1
        b[k,piv]=-a[:len(piv),j]%3
    assert not np.any(a@b.T%3)
    return b


def rank(a):
    return a.shape[1]-len(kernel(a))


def local():
    from itertools import permutations
    lifts=np.array(json.loads((ROOT/'cuts.json').read_text()))
    v=lifts.sum(1)
    assert set(abs(v))<={1,2,4}
    assert np.array_equal((lifts@P.T*v[:,None])%3,F)
    assert np.array_equal(lifts@P.T==0,F==0)
    assert set(np.abs(lifts@P.T).ravel())=={0,1,2,4,8}
    # Signed row reduction permits direct integer determinants on 8,008 six-sets.
    matrices=P[list(combinations(range(16),6))]
    determinants=np.zeros(len(matrices),dtype=int)
    for p in permutations(range(6)):
        neg=sum(p[i]>p[j] for i in range(6) for j in range(i+1,6))%2
        determinants+=(1-2*neg)*np.prod(matrices[:,range(6),p],axis=1)
    assert set(abs(determinants))=={0,64,128}
    for x in np.loadtxt(ROOT/'margins11.txt',dtype=int):
        s=H@x
        if x[P.sum(1)!=0].sum()==1:
            continue
        missed=np.flatnonzero((x>0)&~np.any(F[s==4]!=0,axis=0))
        assert len(missed)==1 and x[missed[0]]==2
    print('243 exact cuts; maximal one-board minors have magnitudes 0, 64, 128.')


def geometry(x,cost):
    sizes=H@x
    cols=np.flatnonzero((x>0)&~np.any(F[sizes==cost]!=0,axis=0))
    k=kernel(F[sizes==cost+1][:,cols])
    on=np.any(k!=0,axis=0)
    return x[cols[on]],P[cols[on]],k[:,on]


def scan(terms,child):
    rows=np.loadtxt(ROOT/f'margins{terms}.txt',dtype=int)
    out=[geometry(x,child) for x in rows]
    profile=Counter((len(k),rank(k@p)) for caps,p,k in out)
    print(f'{terms} terms, (code dimension, image rank) and axis orbit counts:',sorted(profile.items()))
    return profile,out


def tensor_test(data):
    n=len(data)
    enc=np.ones((1,1),dtype=int)
    image=enc.copy()
    words=enc.copy()
    for caps,p,k in data:
        enc=np.kron(enc,k)
        image=np.kron(image,k@p%3)%3
        words=np.kron(words,p)
    zero=kernel(image.T)
    count=[0,0,0]
    @cache
    def exact_dependency(support):
        v=words[list(support)]
        return Matrix(v.tolist()).rank()<len(v)
    for a in product(range(3),repeat=len(zero)):
        if not any(a) or next(c for c in a if c)!=1:
            continue
        D=(a@zero@enc%3).reshape(tuple(len(x)for x,p,k in data))
        count[0]+=1
        if any(np.any(np.count_nonzero(D,axis=tuple(j for j in range(n) if i!=j))>x)
               for i,(x,p,k) in enumerate(data)):
            continue
        count[1]+=1
        line=False
        for i,(caps,p,k) in enumerate(data):
            lines=np.moveaxis(D,i,-1).reshape(-1,len(caps))
            if np.any(np.any(lines!=0,axis=1)&~np.any(lines@p%3!=0,axis=1)):
                line=True
                break
        if line:
            continue
        count[2]+=1
        assert exact_dependency(tuple(np.flatnonzero(D.ravel())))
    return count


def main():
    local()
    profile,data=scan(29,10)
    assert profile=={(0,0):459,(1,1):44,(1,0):21,(2,0):8,(2,1):3,(5,0):1}
    ids=[i for i,(x,p,k) in enumerate(data) if len(k)>rank(k@p)>0]
    for n in (2,3):
        totals=np.zeros(3,dtype=int)
        for qs in combinations_with_replacement(ids,n):
            totals+=tensor_test([data[i]for i in qs])
        print(f'{n} exceptional axes, representations / degree survivors / exact rank checks:',tuple(map(int,totals)))
    profile,data=scan(72,28)
    assert profile=={(0,0):16,(1,1):2}
    profile,data=scan(73,28)
    assert profile=={(0,0):64,(1,1):6,(1,0):2}
    for x,p,k in data:
        if len(k):
            assert len(x)==(1 if rank(k@p) else 4)
    print('All checks passed.')


if __name__=='__main__':
    main()
