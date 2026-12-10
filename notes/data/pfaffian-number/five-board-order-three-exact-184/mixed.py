"""Replay the singleton exclusion for a least-singleton five-board formula of length 183."""
from collections import Counter, deque
from functools import cache
from itertools import combinations, product
from pathlib import Path
import os
import subprocess
import tempfile
import numpy as np

ROOT=Path(__file__).resolve().parent
P=np.array([(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)%2],dtype=int)
single=P.sum(1)!=0
F=(np.array([v for v in product(range(3),repeat=6) if sum(v)%3==1])@P.T%3).astype(np.int16)
B=(F!=0).astype(np.int16)
lookup={tuple(f):j for j,f in enumerate(F)}
third=np.array([[lookup[tuple((-f-g)%3)] for g in F] for f in F])
ordinary=(np.array([[-1 if j in p else 1 for j in range(6)] for p in combinations(range(6),2)])@P.T%3!=0).astype(int)

def mask(v):
    return sum(int(a)<<i for i,a in enumerate(v))

def rank(m):
    mat=np.array(m,dtype=np.int16,copy=True)%3
    k=0
    for j in range(mat.shape[1]):
        on=np.flatnonzero(mat[k:,j])
        if not len(on):continue
        h=k+on[0];mat[[k,h]]=mat[[h,k]]
        mat[k]=mat[k]*mat[k,j]%3
        v=mat[:,j].copy();v[k]=0
        mat=(mat-v[:,None]*mat[k])%3;k+=1
        if k==len(mat):break
    return k

@cache
def distance(active,eq):
    if not active:return 0
    mat=F[list(eq)][:,list(active)]
    if rank(mat)==len(active):return 0
    if np.any(~np.any(mat,axis=0)):return 1
    # Rank deficiency on at most three selected columns is equivalent to a word of weight at most three.
    for n in (2,3):
        for q in combinations(range(len(active)),n):
            if rank(mat[:,q])<n:return n
    return 4  # A lower bound suffices.

def small_child(rows):
    hist=Counter()
    for x in rows:
        eligible=np.flatnonzero((x>0)&~np.any(B[B@x<=29],axis=0))
        if len(eligible):
            assert len(eligible)==1
            h=eligible[0]
            hist[(int(x[single].sum()),bool(single[h]),int(x[h]))]+=1
        else:hist[None]+=1
    assert hist=={None:66,(3,True,3):1,(2,True,2):1,(1,False,9):1,
                  (0,False,10):1,(0,False,9):1,(3,True,2):1}

def analyze(x):
    sizes=B@x
    short=np.flatnonzero(sizes<=72).tolist();indices=set(short);even=set()
    for i,j in combinations(short,2):
        k=int(third[i,j])
        if k<=j or k not in indices:continue
        if not any(((a*b!=0)&(a!=b))@x>8 for a,b in combinations(F[[i,j,k]],2)):continue
        if min(sizes[[i,j,k]])<72:return None
        even.update((i,j,k))
    near=np.flatnonzero(sizes<=71)
    if any(((F[i]*F[j]!=0)&(F[i]!=F[j]))@x>=35 for i in near for j in np.flatnonzero(sizes==72)):return None
    if any((B[i]*B[j])@x>=35 for j in even for i in near):return None
    if not x[single].sum() and sorted(x[~single])==[18]*9+[21]:
        assert len({tuple(F[j,~single]) for j in even})==9
        pass
    split={i for i in np.flatnonzero(sizes==73) if any((B[i]*B[j])@x>=36 for j in even)}
    forbidden=list(set(near)|even|split)
    active=tuple(np.flatnonzero((x>0)&~np.any(B[forbidden],axis=0)))
    eq=tuple(np.flatnonzero((sizes==72)|(sizes==73)))
    return active,distance(active,eq),even,split



