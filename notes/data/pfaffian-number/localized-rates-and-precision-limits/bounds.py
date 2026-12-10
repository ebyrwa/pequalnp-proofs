"""Exact size comparisons and a small instance of the characteristic-three specialization."""
from fractions import Fraction
from itertools import product
from math import comb

def exponent(odd_prime,s):
    # Smallest t with p^t > s^(s/2) / 2^(s-1).
    lo,hi=0,1
    bound=s**s
    def enough(t):return odd_prime**(2*t)*4**(s-1)>bound
    while not enough(hi):hi*=2
    while hi-lo>1:
        mid=(hi+lo)//2
        if enough(mid):hi=mid
        else:lo=mid
    assert enough(hi) and not enough(hi-1)
    return hi

def examples():
    B=[(1,)+s for s in product((1,-1),repeat=5) if s.count(-1)==3]
    gram=[[sum(b[i]*b[j] for b in B) for j in range(6)] for i in range(6)]
    assert all(gram[i][j]==12*(i==j)-2 for i in range(6) for j in range(6))
    assert all(sum(b)==0 for b in B)
    print("The ten balanced diagonal terms give the two-board target modulo three.")
    for n,L,U in [(4,113,154),(5,303,534),(6,811,1810)]:
        print(f"{n} boards: real lower {L} transfers at t={exponent(3,L)}; full 3-integral minimum stabilizes by t={exponent(3,U)}.")
    b=Fraction(75509293248,4115708239)
    assert b<Fraction(8,3)**3 and (8*Fraction(157,50)-3)**2>489
    print("Confirmed the separated limiting rates and the explicit high-precision diagonal base 3.14.")

if __name__=="__main__":examples()
