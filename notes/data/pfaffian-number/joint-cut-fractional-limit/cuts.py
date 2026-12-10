"""Verify the one-board inputs to the weighted joint-cut bound. Standard Python."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb


def columns():
    perms=list(permutations(range(3)))
    vals=set()
    for mask in range(512):
        v=[(-1)**(sum(p[i]>p[j] for i,j in combinations(range(3),2))+
                  sum((mask>>(3*i+p[i]))&1 for i in range(3))) for p in perms]
        vals.add(tuple(v[0]*x for x in v))
    assert vals=={(1,)+t for t in product((-1,1),repeat=5) if t.count(-1)%2}
    return sorted(vals)


C=columns()
BAL=[sum(c)==0 for c in C]
dot=lambda x,y:sum(a*b for a,b in zip(x,y))


def det(rows):
    a=[list(v) for v in rows]
    sign,prev=1,1
    for j in range(len(a)-1):
        pivot=next((i for i in range(j,len(a)) if a[i][j]),None)
        if pivot is None:return 0
        if pivot!=j:
            a[pivot],a[j]=a[j],a[pivot]
            sign=-sign
        for i in range(j+1,len(a)):
            for k in range(j+1,len(a)):
                v=a[j][j]*a[i][k]-a[i][j]*a[j][k]
                q,r=divmod(v,prev)
                assert r==0
                a[i][k]=q
        prev=a[j][j]
    return sign*a[-1][-1]


def input_check():
    support=[]
    for g in product(range(3),repeat=6):
        if not any(g):continue
        hits=[i for i,c in enumerate(C) if dot(g,c)%3]
        assert len(hits)>=6
        if sum(g)%3:
            assert sum(BAL[i] for i in hits)>=4
        support.append(len(hits))
    assert min(support)==6
    cuts=[tuple(-1 if i in e else 1 for i in range(6))
          for e in list(combinations(range(6),2))+[()]]
    sets=[{i for i,c in enumerate(C) if dot(g,c)} for g in cuts]
    assert all(len(s)==6 for s in sets) and len(set(map(frozenset,sets)))==16
    assert all(sum(i in s for s in sets)==6 for i in range(16))
    assert all(sum(i in s and j in s for s in sets)==2 for i,j in combinations(range(16),2))
    assert all(sum(BAL[i] for i in s)==4 for s in sets[:-1])
    assert all(abs(dot(g,c)) in (0,4) for g in cuts for c in C)
    # All full-rank determinants are units after inverting two. Eleven columns
    # always span. A ten-set spans unless it is the complement of a design row.
    base={}
    for ids in combinations(range(16),6):
        base[sum(1<<i for i in ids)]=abs(det([C[i] for i in ids]))
    assert Counter(base.values())=={64:4032,0:3960,128:16}
    span={m for m,d in base.items() if d}
    for size in range(7,12):
        span={a|(1<<i) for a in span for i in range(16) if not a&(1<<i)}
        if size==10:
            missing={sum(1<<i for i in v) for v in combinations(range(16),10)}-span
            assert missing=={65535-sum(1<<i for i in s) for s in sets}
    assert len(span)==comb(16,11)
    print("512 edge signings; 728 nonzero ternary covectors; 8,008 six-column minors.")
    print("Minimum full support 6, minimum target-detecting balanced support 4 modulo 3.")
    print("Exactly sixteen six-entry minimum supports over every field of odd or zero characteristic.")


def bounds(n,t):
    r=min(t-1,n)
    lower=Fraction(sum(comb(n,j)*15**(n-j) for j in range(r+1)),6**n)
    if r==0:return lower,lower
    v=min(Fraction(1), Fraction(15*r,n-r)) if r<n else Fraction(1)
    return lower,((15+v)/6)**n/v**r


if __name__=="__main__":
    input_check()
    for n,t in [(8,1),(8,2),(8,9),(32,2),(40,3)]:
        l,u=bounds(n,t)
        assert l<=u<=(n+1)*l
        print(f"{n} boards modulo 3^{t}: log-free finite comparisons passed.")
