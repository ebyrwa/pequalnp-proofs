"""Verify the small finite bounds used in the prime-characteristic lift."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache, reduce
from itertools import combinations,product
from math import gcd,prod
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent
C=[(1,)+c for c in product((1,-1), repeat=5) if c.count(-1)%2]
S={i for i,c in enumerate(C) if sum(c)}
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

@lru_cache(None)
def annihilator(mask):
    if not mask:
        return tuple(tuple(int(i==j) for i in range(6)) for j in range(6))
    k=mask.bit_length()-1
    basis=list(annihilator(mask^(1<<k)))
    pos=next((j for j,z in enumerate(basis) if dot(z,C[k])),None)
    if pos is None:
        return tuple(basis)
    pivot=basis.pop(pos)
    norm=dot(pivot,C[k])
    for j,b in enumerate(basis):
        val=dot(b,C[k])
        if val:
            row=tuple(norm*x-val*y for x,y in zip(b,pivot))
            g=gcd(*row)
            basis[j]=tuple(v//g for v in row)
    return tuple(basis)

def rank(rows):
    basis={}
    for z in rows:
        r=list(map(Fraction,z))
        for k,v in sorted(basis.items()):
            c=r[k]
            r=[a-c*b for a,b in zip(r,v)]
        if any(r):
            k=next(i for i,t in enumerate(r) if t)
            basis[k]=[t/r[k] for t in r]
    return len(basis)

def axis_profile(x,cov):
    valid=[(w,c,sum(x[j] for j in c)) for w,c in cov]
    dim=6-rank([w for w,c,n in valid if n<=14])
    covered=set().union(*(c for w,c,n in valid if n==13))
    active=[j for j,n in enumerate(x) if n and j not in covered]
    near=[(w,c) for w,c,n in valid if n==14]
    free=[j for j in active if all(j not in c for w,c in near)]
    limited=[j for j in active if j not in free]
    incidence=[[i for i,(w,c) in enumerate(near) if j in c] for j in limited]
    @lru_cache(None)
    def max_selected(k,cap):
        if k==len(limited):
            return 0
        choices=[]
        for a in range(1+min(x[limited[k]],*(cap[i] for i in incidence[k]))):
            left=list(cap)
            for i in incidence[k]:
                left[i]-=a
            choices.append(a+max_selected(k+1,tuple(left)))
        return max(choices)
    t=sum(x[j] for j in free)+max_selected(0,(2,)*len(near))
    if dim==2:
        assert len(free)==2
        a,b=free
        assert rank([C[a],C[b]])==2
        local=[];groups={j:{j} for j in active}
        for w,c in near:
            members=set(active)&c
            assert len(members)<=2
            if members:
                g=set.union(*(groups[j] for j in members))
                for j in g:groups[j]=g
        for group in set(tuple(sorted(u)) for u in groups.values()):
            erows=[tuple(dot(w,C[j])//4 for j in group) for w,c in near]
            assert len(group)-rank(erows)<=1
            vectors=[v for v in product((-1,0,1),repeat=len(group)) if any(v) and all(dot(v,r)==0 for r in erows)]
            for v in vectors:
                image=tuple(sum(z*C[j][k] for z,j in zip(v,group)) for k in range(6))
                allowed={tuple(sign*n for n in x) for x in (C[a],C[b],tuple(z-y for z,y in zip(C[a],C[b]))) for sign in (-1,1)}
                assert image in allowed
    return dim,t

def small_norms():
    import os, subprocess, tempfile
    with tempfile.TemporaryDirectory() as name:
        exe=Path(name)/('hyperplanes.exe' if os.name=='nt' else 'hyperplanes')
        subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++20',str(ROOT/'hyperplanes.cpp'),'-o',str(exe)],check=True)
        got=subprocess.check_output([str(exe)],text=True)
        print(got,end='')
        assert got.splitlines()==['1 3 1 2','2 15 1 4','3 795 2 11']

def main():
    norm=max(sum(map(abs,w)) for m in range(65536) for w in annihilator(m))
    assert norm==8 and norm*(18+3*41)==1128
    print('Maximum integer annihilator norm',norm,'and bridge test bound',1128)
    cov=[]
    for minus in combinations(range(6),2):
        w=tuple(-1 if j in minus else 1 for j in range(6))
        cut={j for j,c in enumerate(C) if dot(w,c)}
        assert len(cut)==6 and dot(w,(1,)*6)==2 and all(abs(dot(w,C[j]))==4 for j in cut)
        cov.append((w,cut))
    data=json.loads((ROOT/'cases.json').read_text())
    states={}
    for i,x in data['margins'].items():
        states[int(i)]=axis_profile(x,cov)
    assert Counter(d for d,k in states.values())=={0:194,1:114,2:6}
    counts=Counter();largest={}
    for h,axes in data['cases']:
        frequencies=[Counter(states[i] for i in ids) for ids in axes]
        for rows in product(*(f.items() for f in frequencies)):
            dims,upper=zip(*(pair for pair,n in rows))
            d=prod(dims);counts[d]+=prod(n for pair,n in rows)
            largest[d]=max(largest.get(d,0),min(upper))
    print('Residual dimension / triples / maximum uncovered terms')
    for d,n in sorted(counts.items()):
        print(d,n,largest[d])
    assert counts=={0:568246,1:17503,2:1823,4:378,8:30}
    assert largest=={0:6,1:11,2:10,4:10,8:10}
    small_norms()
    at_zero=max(16+4*(41-t)+4*t*(t+1) for t in range(12))
    positive=max(16+4*(41-t)+4*(t-m)*(t-m+1)+4*(m*m//4) for t in range(1,11) for m in range(1,t+1))
    assert (at_zero,positive)==(664,500)
    print('Bounds for a nonzero residual pairing:',at_zero,2*positive)
    print('PASS: the length-41 real exclusion transfers to every prime exceeding 1128.')
if __name__=='__main__':
    main()
