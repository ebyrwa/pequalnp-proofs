from pathlib import Path
from itertools import product, permutations, combinations
from collections import Counter
from functools import reduce
from operator import xor

LABELS=[(1,)+v for v in product((1,-1),repeat=5)if v.count(-1)%2]
S={i for i,v in enumerate(LABELS)if sum(v)}
B=set(range(16))-S
def signs(i):
    v=LABELS[i]
    if i in B:return tuple(-a for a in v)
    orientation=1 if sum(v)>0 else -1
    return tuple(2 if a*orientation<0 else 0 for a in v)
def marker(i):return signs(i).index(2)

def balanced_products(mark):
    out=set()
    for triple in combinations(B,3):
        sign=[a*b*c for a,b,c in zip(*(signs(j)for j in triple))]
        p=marker(mark)
        if all(sign[j]==-sign[p]for j in range(6)if j!=p):out.add(triple)
    return out

def check_local():
    p=min(S)
    triples=balanced_products(p)
    assert len(triples)==10
    balanced=sorted(B)
    uniq={tuple(s*v for v in signs(j)):j for j in B for s in [-1,1]}
    base=min(triples)
    pure=set()
    for g in permutations(range(6)):
        if g[marker(p)]!=marker(p):continue
        pure.add(tuple(uniq[tuple(signs(j)[k] for k in g)]for j in base))
    assert pure==set(v for u in triples for v in permutations(u))
    # Independent row and column permutations put the two ordered triples
    # in the same canonical order. Signs absorbed into the three coefficients.
    fixed=tuple((signs(j),signs(j))for j in base)
    count=Counter()
    for j,k in product(balanced,repeat=2):
        entries=(*fixed,(signs(p),signs(j)),(signs(k),signs(p)))
        for w in product((-1,1),(-1,1),(-1,1),(-1,0,1),(-1,0,1)):
            size=sum(anyval%3!=0 for anyval in
                     (sum(t*a[i]*b[h]for t,(a,b)in zip(w,entries))
                      for i,h in product(range(6),repeat=2)))
            count[size]+=1
    assert sum(count.values())==7200 and min(count)==23 and count[23]==14
    print('Three balanced terms: 7200 modular templates; minimum 23 positions, attained 14 times.')

def designs():
    blocks=[]
    for minus in combinations(range(6),2):
        w=[1-2*(i in minus)for i in range(6)]
        b=sum(1<<j for j,v in enumerate(LABELS)if sum(a*c for a,c in zip(w,v)))
        blocks.append(b)
    return blocks

def state(x,blocks):
    def size(b):return sum(n for i,n in enumerate(x)if b>>i&1)
    tight=[b for b in blocks if size(b)==13]
    near=[b for b in blocks if size(b)==14]
    used=reduce(int.__or__,tight,0)
    badB=[i for i in B if x[i]and not used>>i&1]
    badS=[i for i in S if x[i]and not used>>i&1]
    goodS=[i for i in S if x[i]and used>>i&1]
    two=any(all(not (b>>i)&(b>>j)&1 for b in near) for i,j in product(badB,repeat=2))
    return len(goodS)>=2,two,bool(badB),bool(badS)

def reductions(H,X):
    import math
    geom=designs()
    states={i:state(x,geom) for i,x in X.items()}
    old=new=core=core_old=0
    for h,axes in H:
        src=[]
        for c in range(3):
            b=1<<(2-c)
            if h[7]<=22 and h[b]==3 and all(h[b|1<<(2-k)]==1 for k in range(3)if k!=c):
                src.append(c)
        counts=[Counter(states[i] for i in ids)for ids in axes]
        for pieces in product(*(v.items() for v in counts)):
            desc=[v for v,n in pieces]
            n=math.prod(t for v,t in pieces)
            old+=n
            iscore=h==(7,3,3,1,3,1,1,22)
            core_old+=n*iscore
            required=[c for c in src if all(desc[j][0]for j in range(3)if j!=c)]
            if any(not desc[c][3] or any(not desc[j][2]for j in range(3)if j!=c)for c in required):continue
            if any(len(set(required)-{j})>=2 and not desc[j][1]for j in range(3)):continue
            new+=n;core+=n*iscore
    return old,new,core_old,core

if __name__=='__main__':
    import json
    root=Path(__file__).resolve().parent
    data=json.loads((root/'cases.json').read_text())
    H=[(tuple(h),ax)for h,ax in data['cases']]
    X={int(i):tuple(x)for i,x in data['margins'].items()}
    check_local()
    print('Checkpoints (all before, all after, dense before, dense after):',reductions(H,X))

