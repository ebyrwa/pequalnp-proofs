"""Rational checks for the finite part of the eight-point Walsh cost bound."""
from fractions import Fraction as Q
from math import comb

def f(x):
    return 4*x*x-3*x-30

lo,hi=Q(3139168,1000000),Q(3139169,1000000)
assert f(lo)<0<f(hi)
clo,chi=6/hi,6/lo
assert Q(19,10)<clo<chi<2
root_c=Q(13826,10000)
inverse_root_eight=Q(35356,100000)
assert root_c**2>chi and 8*inverse_root_eight**2>1
assert root_c*(1/lo+inverse_root_eight)<Q(93,100)
assert Q(93,100)**20<Q(1,4)

def check(n,e):
    lower,upper=clo**n/2**e,chi**n/2**e
    if upper<=Q(1,2) or lower>=1:
        return None
    q=(clo-1)*lower/(chi-lower)
    charge=Q(0)
    for t in range(n+1):
        for u in range(n-t+1):
            exponent=e-3*t-u
            if exponent>0:
                charge+=comb(n,t)*comb(n-t,u)*(lo-2)**t*(2**exponent-1)
    bound=q+charge/hi**n
    assert bound>1,(n,e,bound)
    return bound

values=[v for n in range(1,20) for e in range(3*n+1) if (v:=check(n,e)) is not None]
assert len(values)==19 and min(values)>Q(1229,1000)
print('All 19 finite exceptions passed by rational arithmetic; smallest margin exceeds 0.229.')
print('The overlap factor is less than 0.93 and its twentieth power is less than 1/4.')
