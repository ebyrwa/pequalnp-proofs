"""Check the local Smith basis and the target update of the determinantal divisors."""
from itertools import combinations,permutations,product
from collections import Counter
from math import prod
from check import COL,v2_bounds

def det(a):
    n=len(a)
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))*
               prod(a[i][p[i]] for i in range(n)) for p in permutations(range(n)))

def verify():
    def changed(c):
        return [c[0]]+[c[j]-c[0] for j in range(1,5)]+[sum(c)-4*c[0]]
    scale=[1,2,2,2,2,4]
    reduced=[]
    for c in COL:
        a=changed(c)
        assert all(v%d==0 for v,d in zip(a,scale))
        reduced.append([v//d for v,d in zip(a,scale)])
    basis=next(ids for ids in combinations(range(16),6) if abs(det([reduced[j] for j in ids]))==1)
    print("Six signing columns forming an integral basis after scaling:",basis)
    for n in range(1,6):
        m=Counter(sum(t) for t in product((0,1,1,1,1,2),repeat=n))
        assert sum(m.values())==6**n and sum(a*c for a,c in m.items())==n*6**n
        after=m.copy()
        for j in range(1,n+1):
            after[2*j]-=1
            after[2*j-1]+=1
        assert min(after.values())>=0 and sum(a*c for a,c in after.items())==n*(6**n-1)
        if n<=3:
            p=sorted(after.elements())
            for s in range(1,6**n+1):
                assert sum(p[:s])==v2_bounds(n,s)[1]
    print("Checked the transformed target divisors on every minor size through three boards.")
    print("The ambient index is 2^(n*6^n); adjoining the target divides it by 2^n.")

if __name__=="__main__":verify()
