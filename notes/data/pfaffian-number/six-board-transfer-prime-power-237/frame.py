"""Exact dyadic coordinates and balanced first-carry coefficients for a six-board substitution."""
from fractions import Fraction
from functools import reduce,cache
from itertools import combinations,permutations,product
from math import lcm,prod
from collections import Counter
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent
B=np.array([(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)==3],dtype=np.int64)
U=np.ones(6,dtype=np.int64)
def Z(j):
    return np.array([1-2*int(k==j) for k in range(6)])
@cache
def inverse(ids,j):
    basis=np.array([B[i] for i in ids]+[Z(j)])
    a=[[Fraction(int(e)) for e in row]+[Fraction(int(k==i)) for k in range(6)]for i,row in enumerate(basis.T)]
    for col in range(6):
        pivot=next((k for k in range(col,6) if a[k][col]),None)
        if pivot is None:return
        a[pivot],a[col]=a[col],a[pivot];v=a[col][col];a[col]=[e/v for e in a[col]]
        for k in range(6):
            if k==col:continue
            v=a[k][col];a[k]=[e-v*t for e,t in zip(a[k],a[col])]
    den=lcm(*(e.denominator for row in a for e in row[6:]))
    if den & (den-1):return
    inv=np.array([[int(e*den) for e in row[6:]]for row in a],dtype=np.int64)
    assert np.array_equal(inv@basis.T,den*np.eye(6,dtype=int))
    return inv,den
@cache
def factor(mask):
    sign=[]
    for p in permutations(range(3)):
        n=sum(p[i]>p[j] for i,j in combinations(range(3),2))+sum((mask>>(3*i+k))&1 for i,k in enumerate(p))
        sign.append((-1)**n)
    return next(i for i,b in enumerate(B) if np.array_equal(b,np.array(sign)*sign[0])),sign[0]
def source(path,axis):
    rows=np.zeros((10,6**5),dtype=np.int64);count=np.zeros(10,dtype=int)
    for line in path.read_text().splitlines():
        if not line or line.startswith('#'):continue
        data=[factor(int(s)) for s in line.split()];word=[i for i,c in data]
        out=word[:axis]+word[axis+1:]
        rows[word[axis]]+=prod(c for i,c in data)*reduce(np.kron,(B[j]for j in out))
        count[word[axis]]+=1
    assert np.all(count==46)
    return rows
F=(2,5,7,8,9)
def balanced_defect(rows,in_z,out_z):
    inv,den=inverse(F,in_z);coef=inv@B.T
    assert np.all(coef[-1]==0) and np.array_equal(den*rows,coef[:5].T@rows[list(F)])
    t=((inv@U)[:5]@rows[list(F)]).reshape((6,)*5)
    # The denominator of the result is den*32; t already has denominator den.
    v=[2*U-3*Z(j) for j in out_z]
    defect=den*reduce(np.kron,v).reshape((6,)*5)-32*t
    assert np.all(defect%3==0) and all(np.all(defect.sum(axis=a)==0) for a in range(5))
    return defect,32*den
def transform(a,mat,axis):
    return np.moveaxis(np.tensordot(mat,a,axes=(1,axis)),0,axis)
def coordinates(defect,den,frames,out_z):
    for i,(f,j) in enumerate(zip(frames,out_z)):
        inv,d=inverse(tuple(f),j);den*=d;defect=transform(defect,inv[:5],i)
    assert den>0 and not den&(den-1) and np.all(defect%3==0)
    return defect,den
def distribution(coeffs):
    c=Counter()
    for n in coeffs.flat:
        if not n:continue
        e=0
        while n%3==0:n//=3;e+=1
        c[e]+=1
    return dict(sorted(c.items()))
if __name__=='__main__':
    import sys
    work=ROOT.parent/'exact-audit'
    for path in sorted(work.glob('six460-*.txt')):
        for t in (0,2):
            rows=source(path,t)
            for j in range(6):
                C,d=balanced_defect(rows,j,[5]*5)
                a,den=coordinates(C,d,[F]*5,[5]*5)
                print(path.name,t,j,distribution(a),flush=True)
