"""Exact constants for a fixed layer of contractions. Python standard library."""
from fractions import Fraction as F
from math import comb


def squared_limit(a, boards, lower, precision):
    base = lower*(2*(1-a)/5)**boards*(15*a/(1-a))**(precision-1)
    return base**2*5/(6*(1-a))


def finite_check(n, t, boards, lower, precision, numerator, denominator):
    m, j = n-boards, t-precision
    k = 6*j
    assert 0 <= k <= m
    # Compare the fixed-layer lower count with the uniform all-joint upper bound.
    left = lower*comb(m,j)*15**(m-j)*3**n
    right = comb(k,j)*5**(k-j)*6**(m-k)*8**n
    assert denominator*left > numerator*right
    assert denominator*left < (numerator+1)*right
    print(f"At n={n}, t={t} the certified ratio exceeds {numerator}/{denominator}.")


def main():
    critical = squared_limit(F(1,16),10,41046,36)
    assert F(212817,100000)**2 < critical < F(212818,100000)**2
    earlier = squared_limit(F(49,800),4,113,30)
    assert F(113351,100000)**2 < earlier < F(113352,100000)**2
    for m in range(1,75):
        for j in range(1,m//6+1):
            hits = [comb(k,j)*5**(k-j)*6**(m-k) for k in range(j,m+1)]
            assert max(hits)==hits[5*j]==hits[5*j-1]
    finite_check(16384,1024,4,113,30,132167,100000)
    finite_check(65536,4096,4,113,30,187653,100000)
    finite_check(100000,6250,5,303,31,195432,100000)
    print("Verified the critical lower ratio exceeds 2.12817 and the ratio at slope 49/800 exceeds 1.13351.")


if __name__=="__main__":
    main()
