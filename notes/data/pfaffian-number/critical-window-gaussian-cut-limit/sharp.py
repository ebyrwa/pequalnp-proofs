"""Adaptive rational interval proof at the central precision."""
from fractions import Fraction as F
from functools import cache
from certify import exp_interval,exponent,SIGMA2

P=((F("-0.108398247964451"),F("0.948899958195179")),
   (F("-2.339400731671894"),F("0.003478863316731")))
D=((F(0),F("0.907032962119921")),
   (F("-2.447798979636345"),F("0.045345859391989")))
TOL=F(1,10**13)


def check(primal):
    @cache
    def endpoint(x):
        if primal:
            return sum(v*exp_interval(exponent(x,m))[0] for m,v in P)
        return sum(v*exp_interval(exponent(j,x))[1] for j,v in D)
    def cell(lo,hi):
        step=hi-lo
        if primal:
            raw=min(endpoint(lo),endpoint(hi))*exp_interval(-2*step**2/8)[0]
            accepted=raw**2>=SIGMA2*(1-TOL)**2
        else:
            raw=max(endpoint(lo),endpoint(hi))*exp_interval(F(9,8)*step**2/8)[1]
            accepted=raw**2<=SIGMA2*(1+TOL)**2
        if not accepted:
            assert step>F(1,2**36),"uncertified contact"
            middle=(lo+hi)/2
            cell(lo,middle)
            cell(middle,hi)
    left=-12 if primal else -3
    for i in range(left,0):
        cell(F(i),F(i+1))
    return endpoint.cache_info().misses


if __name__=="__main__":
    assert (P[0][0]-P[1][0])**2/(4*SIGMA2**2)-(1/SIGMA2-1)<2
    pc,dc=check(True),check(False)
    hi=sum(v for m,v in P)/(1-TOL)+exp_interval(F(-36))[1]**2
    lo=sum(v for x,v in D)/(1+TOL)
    assert F("0.9523788215118")<lo<=hi<F("0.9523788215121")
    print(f"Certified {pc} primal and {dc} dual rational endpoints.")
    print("0.9523788215118 < V(0) < 0.9523788215121")
