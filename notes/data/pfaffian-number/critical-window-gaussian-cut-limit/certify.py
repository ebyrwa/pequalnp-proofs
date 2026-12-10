"""Bound the Gaussian variational constant by rational interval arithmetic."""
from fractions import Fraction as F

SCALE=10**40
SIGMA2=F(8,9)
STEP=F(1,1000)
P=[(F("-0.108398247964"),F("0.948899958196")),
   (F("-2.339400731672"),F("0.003478863317"))]
D=[(F(0),F("0.907032962120")),
   (F("-2.447798979636"),F("0.045345859392"))]


def ceildiv(a,b):
    return -((-a)//b)


def exp_interval(z):
    # Compute exp(abs(z)/64) by Taylor bounds, then square the interval six times.
    x=abs(z)/64
    assert 0<=x<=1
    p,q=x.numerator,x.denominator
    lo=hi=term_lo=term_hi=SCALE
    for k in range(1,33):
        term_lo=term_lo*p//(q*k)
        term_hi=ceildiv(term_hi*p,q*k)
        lo+=term_lo
        hi+=term_hi
    hi+=2*ceildiv(term_hi*p,33*q)
    for _ in range(6):
        lo=lo*lo//SCALE
        hi=ceildiv(hi*hi,SCALE)
    if z<0:
        lo,hi=SCALE*SCALE//hi,ceildiv(SCALE*SCALE,lo)
    return F(lo,SCALE),F(hi,SCALE)


def exponent(x,m):
    return x*x/2-(x-m)**2/(2*SIGMA2)


def main():
    # Endpoints of primal log-sum intervals. Its second derivative is <= 2.
    # For the dual log-sum it is >= -9/8, so an endpoint maximum bounds each cell.
    assert (P[0][0]-P[1][0])**2/(4*SIGMA2**2)-(1/SIGMA2-1)<2
    minimum=min(sum(v*exp_interval(exponent(i*STEP,m))[0] for m,v in P)
                for i in range(-8000,1))
    maximum=max(sum(v*exp_interval(exponent(x,i*STEP))[1] for x,v in D)
                for i in range(-2448,1))
    assert -2448*STEP<=D[1][0]<0
    # P and D use the kernel without its constant 1/sigma.
    factor_lo=exp_interval(-2*STEP**2/8)[0]
    factor_hi=exp_interval(F(9,8)*STEP**2/8)[1]
    primal_raw=minimum*factor_lo
    dual_raw=maximum*factor_hi
    a,b=F("0.952378"),F("0.952380")
    primal_total=sum(v for m,v in P)
    dual_total=sum(v for x,v in D)
    # The proof adds a feasible left tail of cost exp(-32).
    tail=exp_interval(F(-32))[1]
    assert dual_total**2*SIGMA2>a*a*dual_raw**2
    assert primal_total**2*SIGMA2<(b-tail)**2*primal_raw**2
    print("The central limiting value lies strictly between 0.952378 and 0.952380.")
    print("All 8,001 primal endpoints and 2,449 dual endpoints passed rational interval checks.")


if __name__=="__main__":
    main()
