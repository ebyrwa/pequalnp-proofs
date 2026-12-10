"""Count small scalar cuts by exact pair enumeration and by the closed formula."""
from collections import Counter,defaultdict
from itertools import combinations,product
from math import comb
B=[(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)==3]
EDGES=list(combinations(range(6),2))
V=[tuple(-(x[i]+x[j])%3 for x in B)for i,j in EDGES]

def counts(n):
    det=Counter({4**n:15**n});zero=Counter()
    for s in range(n+1):
        for r in range(n-s+1):
            j=s+r//2;k=s+(r+1)//2
            pairs=15**n*comb(n,s)*comb(n-s,r)*8**s*6**r
            if j:
                assert pairs%2==0
                det[2*4**n-4**(n-j)]+=pairs//2
            if k:
                m={(1,0):4,(0,1):3,(0,2):3}.get((s,r),1)
                assert pairs%m==0
                zero[2*4**n-2*4**(n-k)]+=pairs//m
    return det,zero

def brute(n):
    prods=[]
    for ix in product(range(15),repeat=n):
        v=tuple(__import__('math').prod(z)%3 for z in product(*(V[i]for i in ix)))
        prods.append((ix,v))
    det=defaultdict(Counter);zero=defaultdict(Counter)
    for idx,(i,P) in enumerate(prods):
      for j,Q in prods[idx+1:]:
        s=sum(x!=y and bool(set(EDGES[x])&set(EDGES[y]))for x,y in zip(i,j))
        r=sum(x!=y and not (set(EDGES[x])&set(EDGES[y]))for x,y in zip(i,j))
        pos=bytes((-(x+y))%3 for x,y in zip(P,Q))
        if sum(map(bool,pos))>4**n:det[pos][s,r]+=1
        minus=bytes((x-y)%3 for x,y in zip(P,Q))
        neg=bytes((-x)%3 for x in minus)
        zero[minus][s,r]+=1;zero[neg][s,r]+=1
    assert all(sum(v.values())==1 for v in det.values())
    for v in zero.values():
        assert len(v)==1
        (s,r),c=next(iter(v.items()))
        assert c=={(1,0):4,(0,1):3,(0,2):3}.get((s,r),1)
    a=Counter({4**n:15**n});a.update(sum(map(bool,w)) for w in det)
    b=Counter(sum(map(bool,w))for w in zero)
    assert counts(n)==(a,b)

if __name__=="__main__":
    for n in [1,2]:
        brute(n)
        print(n,"boards checked by direct enumeration.")
    for n in [1,2,3]:
        d,z=counts(n)
        print(n,"boards, target 1",dict(sorted(d.items())),"target 0",dict(sorted(z.items())))
