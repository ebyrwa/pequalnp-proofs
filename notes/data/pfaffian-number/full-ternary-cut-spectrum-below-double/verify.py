from itertools import product,combinations
from collections import Counter
from math import prod
from pathlib import Path
C=[(1,)+v for v in product((1,-1),repeat=5)if v.count(-1)%2]
U=(1,)*6
def dot(p,x):return sum(a*b for a,b in zip(p,x))%3
def canonical(x):
    z=next((v for v in x if v),1)
    return tuple(z*v%3 for v in x)
def rank(rows):
    pivots={}
    for row in rows:
        v=[z%3 for z in row]
        for i,b in sorted(pivots.items()):
            if v[i]:v=[(x-v[i]*y)%3 for x,y in zip(v,b)]
        i=next((i for i,x in enumerate(v)if x),None)
        if i is not None:pivots[i]=tuple(x*v[i]%3 for x in v)
    return len(pivots)
def polars():
    return [p for p in product(range(3),repeat=6)if next((x for x in p if x),0)==1]
def main():
    axes=polars();words={q:tuple(dot(q,x)for x in C)for q in axes}
    local=Counter((sum(map(bool,v)),bool(dot(q,U)))for q,v in words.items())
    low={k:(local[k,False],local[k,True])for k in (6,8,10,11)}
    assert low=={6:(1,15),8:(15,15),10:(45,75),11:(30,66)}
    minima=[q for q in axes if sum(map(bool,words[q]))==6]
    pairs=set()
    for p,q in combinations(minima,2):
        ratios={a*b%3 for a,b in zip(words[p],words[q])if a and b}
        assert len(ratios)==1
        assert sum(bool(a and b)for a,b in zip(words[p],words[q]))==2
        for s in (1,-1):pairs.add(canonical(tuple((x+s*y)%3 for x,y in zip(p,q))))
    assert pairs=={q for q,v in words.items()if sum(map(bool,v))in(8,10)}
    planes={};small=Counter()
    for i,p in enumerate(axes):
        for q in axes[i+1:]:
            h=tuple(sorted((p,q,canonical(tuple((x+y)%3 for x,y in zip(p,q))),canonical(tuple((x-y)%3 for x,y in zip(p,q))))))
            if h in planes:continue
            w=[sum(map(bool,words[v])) for v in h];size=sum(w)//3
            planes[h]=size
            if size<12:
                dirs=tuple(sorted(size-z for z in w))
                small[size,dirs]+=1
    assert len(planes)==11011 and small=={(10,(0,2,4,4)):120}
    assert all(rank([C[i]for i in ix])>=4 for ix in combinations(range(16),5))
    q=U;p=(-1,-1,1,1,1,1)
    evaluation=lambda x,y:(dot(q,x)*dot(q,y)+dot(p,x)*(dot(p,y)-dot(q,y)))%3
    assert sum(bool(evaluation(x,y))for x,y in product(C,repeat=2))==68
    assert evaluation(U,U)==1
    # Both local spans have only the two indicated minimum projective directions.
    lowlines=[q,p,tuple((x+y)%3 for x,y in zip(q,p)),tuple((x-y)%3 for x,y in zip(q,p))]
    assert [sum(bool(dot(x,a))for a in C)for x in lowlines]==[6,6,10,8]
    print("Local projective counts (target zero, detecting):",low)
    print("Two-dimensional spaces on fewer than 12 labels:",dict(small))
    print("The exceptional two-board cut has 68 hits and target value 1.")
if __name__=="__main__":main()
