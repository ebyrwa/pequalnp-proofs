"""Classify short supports via integer minors and enumerate ternary two-plane profiles."""
from collections import Counter
from fractions import Fraction as F
from functools import reduce
from itertools import combinations,product
from math import gcd

C=[(1,)+a for a in product((1,-1),repeat=5) if a.count(-1)%2]
U=(1,)*6


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def determinant(matrix):
    a=[list(row) for row in matrix]
    d,sign=1,1
    for k in range(len(a)-1):
        p=next((i for i in range(k,len(a)) if a[i][k]),None)
        if p is None:
            return 0
        if p!=k:
            a[k],a[p]=a[p],a[k]
            sign=-sign
        pivot=a[k][k]
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                a[i][j]=(a[i][j]*pivot-a[i][k]*a[k][j])//d
        d=pivot
    return sign*a[-1][-1]


def small_hyperplanes():
    design=[a for a in product((1,-1),repeat=6) if a.count(-1) in (0,2)]
    pairs=[tuple((i==u)+s*(i==v) for i in range(6))
           for u,v in combinations(range(6),2) for s in (1,-1)]
    masks={tuple(i for i,c in enumerate(C) if dot(q,c)==0):q for q in design+pairs}
    assert Counter(map(len,masks))=={10:16,8:30}
    assert all(max(abs(dot(q,c)) for c in C) in (2,4) for q in masks.values())
    minors={s:abs(determinant([C[i] for i in s])) for s in combinations(range(16),6)}
    five={}
    for s in combinations(range(16),5):
        five[s]=reduce(gcd,(determinant([[C[i][j] for j in idx] for i in s])
                            for idx in combinations(range(6),5)),0)
    gcds=Counter()
    ranks=Counter()
    for seven in combinations(range(16),7):
        g=reduce(gcd,(minors[t] for t in combinations(seven,6)),0)
        gcds[g]+=1
        contains=[q for t,q in masks.items() if set(seven)<=set(t)]
        if g:
            assert not contains
            ranks[6]+=1
        else:
            assert len(contains)==1
            h=reduce(gcd,(five[t] for t in combinations(seven,5)),0)
            assert h and h&(h-1)==0
            ranks[5]+=1
    assert gcds == {0:2160,64:9280}
    assert ranks == {5:2160,6:9280}
    print("Full-minor gcds on seven-label sets",dict(sorted(gcds.items())))
    print("Ranks over the rationals",ranks)
    return gcds


def ternary_planes():
    axes=[]
    for q in product(range(3),repeat=6):
        if next((d for d in q if d),0)==1:
            axes.append(q)
    words={q:tuple(dot(q,c)%3 for c in C) for q in axes}
    def direction(q):
        u=next(d for d in q if d)
        return tuple(d*u%3 for d in q)
    profiles=Counter()
    seen=set()
    for i,v in enumerate(axes):
        for w in axes[i+1:]:
            if (v,w) in seen:
                continue
            plane=sorted((v,w,direction(tuple((a+b)%3 for a,b in zip(v,w))),
                           direction(tuple((a-b)%3 for a,b in zip(v,w)))))
            seen.update(combinations(plane,2))
            wt=[sum(bool(a) for a in words[p]) for p in plane]
            size=sum(wt)//3
            assert sum(wt)==size*3
            profiles[tuple(sorted((size-w for w in wt),reverse=True))]+=1
    assert sum(profiles.values())==11011
    ranked=[(sum(a)*sum(b)-dot(a,b),a,b) for a in profiles for b in profiles]
    minimum=min(cost for cost,a,b in ranked)
    assert minimum==64
    print("Ternary rank-two minimum",minimum,
          [(a,b) for cost,a,b in ranked if cost==minimum])
    print("One-board oriented projective weights", sorted(Counter(sum(bool(x) for x in v) for v in words.values()).items()))


if __name__=="__main__":
    q,p=U,(-1,-1,1,1,1,1)
    active=[(dot(q,c),dot(p,c)) for c in C]
    assert sum(bool(a*c-b*d) for a,b in active for c,d in active)==64
    assert dot(q,U)**2-dot(p,U)**2==32
    assert all(sum(dot(v,c)!=0 for c in C)==k for v,k in [(p,6),((1,1,0,0,0,0),8),((1,1,1,1,0,0),10)])
    small_hyperplanes()
    ternary_planes()
