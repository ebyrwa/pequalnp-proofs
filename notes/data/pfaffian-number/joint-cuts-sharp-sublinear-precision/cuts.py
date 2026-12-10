"""Exact lower and upper certificates for the joint-cut covering LP at fixed precision."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, prod
C=[(1,)+w for w in product((1,-1),repeat=5) if w.count(-1)%2]
B=[c for c in C if sum(c)==0]
S=[c for c in C if sum(c)!=0]
U=(1,)*6
Z=(1,1,1,1,1,-1)

def dot(a,b):return sum(i*j for i,j in zip(a,b))

def local():
    from itertools import permutations
    basis=[B[j] for j in (2,5,7,8,9)]+[Z]
    det=sum((-1)**sum(p[i]>p[j] for i in range(6) for j in range(i+1,6))
            *prod(basis[i][p[i]] for i in range(6)) for p in permutations(range(6)))
    assert abs(det)>0 and not abs(det)&(abs(det)-1)
    profiles=Counter()
    for q in product(range(3),repeat=6):
        if not any(q):continue
        b=sum(dot(q,c)%3!=0 for c in B)
        s=sum(dot(q,c)%3!=0 for c in S)
        profiles[b,s]+=1
        assert (b,s)==(0,6) or (b>=4 and s>=2) or (b,s)==(10,1)
        assert (b==0)==(len(set(q))==1)
    assert len(B)==10 and len(S)==6 and len(profiles)>1
    blocks=[f for f in product((1,-1),repeat=6) if f.count(-1) in (0,2)]
    ordinary=[f for f in blocks if f!=U]
    assert len(ordinary)==15
    assert all(sum(dot(f,c)!=0 for c in B)==4 and sum(dot(f,c)!=0 for c in S)==2 for f in ordinary)
    assert all(sum(dot(f,c)!=0 for f in ordinary)==(6 if c in B else 5) for c in C)
    print("Checked all 728 nonzero ternary covectors and all 16 product-cut types.")

def lower(n,r):
    assert 0<=r<=n
    m=max(comb(k,r)*5**(k-r)*6**(n-k) for k in range(r,n+1))
    return Fraction(comb(n,r)*15**(n-r),m)

def sphere_table(n,k):
    # d[m][l] lower-bounds the support with exactly l singletons, when all-balanced support is nonempty.
    d=[[0]*(k+1) for _ in range(n+1)]
    d[0][0]=1
    for m in range(1,n+1):
        for l in range(min(k,m)+1):
            b=d[m-1][l];a=d[m-1][l-1] if l else 0
            d[m][l]=min(4*b+2*a,10*b+a)
            assert 4**(m-l)*comb(m,l)<=d[m][l]<=4**(m-l)*2**l*comb(m,l)
            assert d[m][l]*m**2 >= 4**(m-l)*2**l*comb(m,l)*max(0,m-4*l)**2
    return d

def bounds(n,r,k):
    assert 0<=r<=k<=n
    d=sphere_table(n,k)
    guaranteed=min(6**s*d[n-s][k-s] for s in range(r+1))
    return lower(n,r),Fraction(comb(n,k)*6**k*10**(n-k),guaranteed)

def product_optimum(n,r):
    if r==0:return Fraction(5,2)**n
    k=6*r-1
    assert n>=3*k
    # Coverage of a fixed row with j all-ones cuts among uniform sphere-k labels.
    p=[Fraction(comb(n-j,k-j)*6**j*2**(k-j)*4**(n-k),comb(n,k)*6**k*10**(n-k)) for j in range(r+1)]
    assert p[-1]==min(p)
    value=lower(n,r)
    assert value*p[-1]==1
    return value

if __name__=="__main__":
    local()
    for n,r in [(40,1),(250,1),(1000,1),(90,2),(300,2),(200,3)]:
        k=6*r-1
        lo,hi=bounds(n,r,k)
        assert product_optimum(n,r)==lo<=hi
        if n>4*k:
            assert hi*(n-4*k)**2<=lo*n**2
        if 16*r<=n:
            v=Fraction(15*r,n-r)
            tilt=((15+v)/6)**n/v**r
            assert 5*tilt**2<=6*lo**2
        print(f"n={n}, r={r}, all-joint upper / product lower <= {float(hi/lo):.7f}")
    assert Fraction(2,5)/(6*Fraction(5,6)**5)==Fraction(1,15)*Fraction(6,5)**5
