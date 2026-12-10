"""Exact binomial upper and lower certificates for the fractional optimum near n/16."""
from fractions import Fraction as F
from math import comb,isqrt


def mass(n,u,v,j):
    if j<0 or j>n:
        return F(0)
    return F(comb(n,j)*u**j*(v-u)**(n-j),v**n)


def cdf(n,u,v,j):
    if j<0:
        return F(0)
    if j>=n:
        return F(1)
    # Numerators for k+1 follow from an exact integer recurrence.
    term=(v-u)**n
    ans=term
    for k in range(j):
        term=term*(n-k)*u//((k+1)*(v-u))
        ans+=term
    return F(ans,v**n)


def upper(n,r):
    k=6*r-1
    assert 0<r and 2*k<=n
    ratio=mass(n,1,16,r)/mass(k,1,6,r)
    clipped=cdf(n,3,8,k)+ratio*(1-cdf(n-r,1,3,k-r))
    return clipped,ratio


def dual_two(n,r):
    # Choose rows near 0 and -2*sigma in standardized coordinates.
    # Only nonnegative rational trial multipliers enter the finite certificate.
    gap=max(1,isqrt(5*n//24))
    j=r-gap
    assert 0<=j<r
    ratio=F(7,20)
    loc=range(max(0,6*j-1),min(n,6*r)+1)
    # Outside this interval both binomial atoms are monotone towards it.
    peak=max(mass(k,1,6,r)+ratio*mass(k,1,6,j) for k in loc)
    return (mass(n,1,16,r)+ratio*mass(n,1,16,j))/peak


def exp_interval(x, terms=28):
    assert 0<=x<=2
    term=F(1)
    val=term
    for k in range(1,terms+1):
        term*=x/k
        val+=term
    first=term*x/(terms+1)
    return val,val+first/(1-x/(terms+2))


if __name__=="__main__":
    for n in (256,1024,4096):
        h,p=upper(n,n//16)
        lo=dual_two(n,n//16)
        assert p<=lo<=h<1
        print(f"n={n}: {float(lo):.8f} <= normalized optimum <= {float(h):.8f}")
    # h=1/18 in the Gaussian two-atom certificate. Both exponents are positive.
    h=F(1,18)
    small=2*h*h
    other=2*(1-h)**2-F(16,9)
    a=exp_interval(small)[0]
    b=exp_interval(other)[0]
    assert F(8,9)*((1-h)*a+h*b)**2>F(94864,100000)**2
    assert F(8,9)<(2*F(971405,1000000)-1)**2
    print("The limiting central interval is strictly inside (0.94864, 0.971405).")
