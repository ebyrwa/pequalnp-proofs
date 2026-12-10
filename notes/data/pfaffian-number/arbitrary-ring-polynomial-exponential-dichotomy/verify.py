"""Finite checks for the general scalar existence and growth theorem."""
from itertools import combinations,product,permutations
from math import gcd
from fractions import Fraction as F


def formulas(mod,r,n):
    """Build a formula in a cyclic ring using only the stated ideal preimages."""
    terms={(0,)*n:r}
    for j in range(1,n+1):
        if (2**j*r)%mod==0:
            continue
        v=next((a for a in range(mod) if (4**j*a-2**j*r)%mod==0),None)
        if v is None:
            return None
        for subset in combinations(range(n),j):
            for replacements in product(range(4),repeat=j):
                word=[0]*n;c=v
                for i,k in zip(subset,replacements):
                    word[i]=k
                    if k in (0,3):c=-c
                key=tuple(word);terms[key]=(terms.get(key,0)+c)%mod
    return {w:c for w,c in terms.items() if c%mod}

def main():
    words=[(1,)+x for x in product((1,-1),repeat=5) if x.count(-1)%2]
    forms=[tuple(-1 if i in ab else 1 for i in range(6)) for ab in combinations(range(6),2)]
    for w in words:
        v=[sum(a*b for a,b in zip(w,f))for f in forms]
        assert set(v)<={-4,0,4} and 5<=sum(z!=0 for z in v)<=6
    assert all(sum(f)==2 for f in forms)
    for a,b,c,d,e,f,g,h,i in product((0,1),repeat=9):
        det=a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
        assert det%2==0 or abs(det)==1
    assert all(4*F(5,2)**(n-1)>=2*n+2 for n in range(1,100))
    signs=[tuple(1-2*int(i in sel) for i in range(6))for sel in ((1,),(2,),(3,),(1,2,3))]
    checked=0
    for mod in (4,6,8,9,12,16,24,27,32):
        for r in range(1,mod):
            for n in (1,2,3):
                good=all((2**j*r)%gcd(4**j,mod)==0 for j in range(1,n+1))
                terms=formulas(mod,r,n)
                assert (terms is not None)==good
                if terms is None:continue
                for m in product(range(6),repeat=n):
                    total=0
                    for w,c in terms.items():
                        v=c
                        for a,b in zip(w,m):v*=signs[a][b]
                        total+=v
                    assert (total-r)%mod==0
                checked+=1
    print("Verified all local cut incidences and all 512 binary determinants.")
    print(checked,"cyclic-ring formulas checked at every matching.")
    # An order-two scalar in Z/2 x Z/4 with no half still has a one-term formula.
    assert all((s%2,(2*s)%4)==(1,2) for s in (-1,1))


if __name__=="__main__":
    main()
