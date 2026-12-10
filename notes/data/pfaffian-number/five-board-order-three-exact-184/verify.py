"""Verify that 183 terms cannot realize the scaled five-board matching target."""
import argparse
from collections import Counter
from itertools import combinations
from pathlib import Path
import os
import shutil
import subprocess
import tempfile
import zipfile
import numpy as np
from sympy import Matrix

import balanced as pure
import mixed as mixed

ROOT=Path(__file__).resolve().parent
P,F,H=mixed.P,mixed.F,mixed.B
BAL=np.flatnonzero(~mixed.single)


def kernel(matrix):
    a=matrix.copy()%3
    piv=[]
    for j in range(a.shape[1]):
        k=len(piv)
        ids=np.flatnonzero(a[k:,j])
        if not len(ids):continue
        i=k+ids[0]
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
    return b


def leading(x,protected,collect):
    c=np.flatnonzero((x>0)&~np.any(F[list(protected)]!=0,axis=0))
    k=kernel(F[list(collect)][:,c])
    return len(k),mixed.rank(k@P[c]),list(c[np.any(k,axis=0)])


def small_dependencies():
    for cols in combinations(range(16),5):
        basis=P[list(cols)]
        r=mixed.rank(basis)
        if r<5:
            assert r==4 and any(mixed.rank(P[list(s)])<4 for s in combinations(cols,4))
    for cols in combinations(range(16),4):
        assert mixed.rank(P[list(cols)])>=3
    assert all(mixed.rank(P[list(cols)])>=4 for cols in combinations(range(16),6))
    print('One-axis ranks checked for all four-, five-, and six-label subsets.')


def mixed_cases(xs):
    profiles=Counter()
    special=[]
    for x in xs:
        ans=mixed.analyze(x)
        if ans is None:
            continue
        eligible,d,even,splits=ans
        s=int(x[mixed.single].sum())
        profiles[bool(s),d]+=1
        if d!=1:
            continue
        assert len(eligible)==1
        h=eligible[0]
        if not s:
            sizes=H@x
            p=set(np.flatnonzero(sizes==70))|even
            eq=set(np.flatnonzero((sizes==71)|(sizes==72)))|splits
            assert leading(x,p,eq)==(1,1,[h])
            assert sorted(x[BAL]) in ([18]*9+[21],[18]*8+[19,20])
            ordinary=mixed.ordinary@x
            omitted=ordinary[mixed.ordinary[:,h]==0]
            assert sorted(omitted) in ([72]*9,[72]*5+[73]*4)
            for j in np.flatnonzero((mixed.ordinary[:,h]==0)):
                assert any(np.array_equal(mixed.ordinary[j],H[k]) for k in even|splits)
        special.append((x,h,s))
    assert profiles=={(True,0):9119,(True,4):320,(False,0):7,(True,1):6,(False,4):2,(False,1):2}
    assert sorted(s for x,h,s in special)==[0,0,18,18,19,22,23,23]
    capmax=0
    for x,h,s in special:
        for y,k,t in special:
            if mixed.single[h] or mixed.single[k]:
                cap=min(x[h] if mixed.single[h] else 183,y[k] if mixed.single[k] else 183)
            else:
                outside=sum(max(0,(168-2*int(z)+3)//4) for a,z in zip(mixed.ordinary,mixed.ordinary@x) if not a[h])
                cap=y[k]-(outside+3)//4
            capmax=max(capmax,cap)
    assert capmax==8
    print('Scalar-code profiles (mixed, distance bound):',sorted(profiles.items()))
    print('Eight distance-one profiles, six mixed ones with at least 18 singletons; their pair-cell ceiling is 8.')


def all_balanced(xs):
    exact=np.where(pure.T==2,-1,pure.T)
    for q in combinations(range(len(exact)),3):
        if not np.any(exact[list(q)].sum(0)%3):
            assert not np.any(exact[list(q)].sum(0))
    allowed=[]
    patterns=0
    for x in xs:
        if x[mixed.single].sum():
            continue
        opts=pure.cand(x[BAL])
        if not opts:continue
        ids,sizes,centers=opts
        patterns+=len(centers)
        for pat in centers:
            prot=[j for j in range(len(ids)) if sizes[j]==70 or (sizes[j]==72 and pat[j])]
            eq=[j for j in range(len(ids)) if sizes[j]<=72 or pat[j]]
            c=np.flatnonzero(~np.any(pure.B[ids[prot]],axis=0))
            k=kernel(pure.T[ids[eq]][:,c])
            d,r=len(k),mixed.rank(k@P[BAL[c]])
            if r:
                allowed.append((x.copy(),d,r))
    assert patterns==11 and len(allowed)==2
    assert sorted(sorted(x[BAL]) for x,d,r in allowed)==sorted([[18]*9+[21],[18]*8+[19,20]])
    assert all((d,r)==(1,1) for x,d,r in allowed)
    print('Eleven balanced cut assignments; both with a nonzero matching image have injective leading codes.')


def heavy():
    z=pure.B
    for h in range(10):
        oth=[j for j in range(10) if j!=h]
        omit=z[z[:,h]==0][:,oth]
        through=z[z[:,h]!=0][:,oth]
        assert np.all(omit.sum(0)==4)
        inverse=Matrix(omit.tolist()).inv()
        for k in range(9):
            other=inverse*Matrix([6+2*int(i==k) for i in range(9)])
            assert max(Matrix(through.tolist())*other)>=6
    print('The distinguished pair on any two localized pure axes has at most six terms.')


def rebuild(xs):
    def mask(v):
        return sum(int(a)<<i for i,a in enumerate(v))
    with tempfile.TemporaryDirectory(dir=ROOT) as wd:
        path=Path(wd)
        wsl=os.name=='nt' and shutil.which('g++') is None
        prefix=['wsl'] if wsl else []
        def native(p):
            return '/mnt/'+p.drive[0].lower()+p.as_posix()[2:] if wsl else str(p)
        exe={}
        for name in ('Screen','Margins'):
            p=path/(name+('.exe' if os.name=='nt' and not wsl else ''))
            subprocess.run(prefix+['g++','-O3','-std=c++20',native(ROOT/(name+'.cpp')),'-o',native(p)],check=True)
            exe[name]=native(p)
        with (path/'raw.txt').open('w') as f:
            subprocess.run(prefix+[exe['Margins'],'183','70'],stdout=f,check=True,cwd=path)
        hist=pure.hist(ROOT/'signed-overlap.txt')
        with (path/'geometry.in').open('w') as f:
            print(len(F),file=f)
            for v in F:print(mask(v==1),mask(v==2),file=f)
            print(mask(mixed.single),len(hist),file=f)
            for row in hist:print(*row,file=f)
        subprocess.run(prefix+[exe['Screen'],'raw.txt','passed.txt'],check=True,cwd=path)
        assert np.array_equal(xs,np.loadtxt(path/'passed.txt',dtype=int))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--rebuild',action='store_true')
    args=p.parse_args()
    with zipfile.ZipFile(ROOT/'qualified.zip') as z:
        with z.open('qualified183.txt') as f:
            xs=np.loadtxt(f,dtype=int)
    assert xs.shape==(11874,16) and max(xs[:,mixed.single].sum(1))==43
    if args.rebuild:rebuild(xs)
    small_dependencies()
    mixed_cases(xs)
    all_balanced(xs)
    heavy()
    print('All checks passed.')
