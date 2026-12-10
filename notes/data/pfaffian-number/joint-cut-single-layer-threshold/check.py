"""Exact certificates for the single-layer threshold and its subcritical error."""
from fractions import Fraction as F
from math import comb


def threshold(r):
    k = 6*r-1
    n = max(k, 12*r-2)
    while comb(n, r) < 3**r * comb(k, r):
        n += 1
    assert n <= 3*k
    return n


def cap(n, j, k):
    return comb(k, j)*5**(k-j)*6**(n-k) if k >= j else 0


def bounds(n, r):
    assert r >= 1 and n >= 16*r
    k = 6*r-1
    nrows = lambda j: comb(n, j)*15**(n-j)
    p = F(nrows(r), cap(n, r, k))
    hit = [p*cap(n, j, k)/nrows(j) for j in range(r+1)]
    assert hit[-1] == 1
    assert min(hit) == min(hit[0], hit[-1])
    assert (min(hit) >= 1) == (comb(n, r) >= 3**r*comb(k, r))
    q = next((j for j in range(r-1, -1, -1) if hit[j] < 1), None)
    if q is None:
        return p, p
    if q == 0:
        extra = F(5, 2)**n
    else:
        v = F(15*q, n-q)
        assert 0 < v < 1
        extra = ((15+v)/6)**n / v**q
    assert q < max(0, (3*k-n+1)//2)
    return p, p+extra


if __name__ == "__main__":
    for r in (1, 2, 3, 4, 5, 10, 25, 50, 100):
        n = threshold(r)
        assert comb(n-1, r) < 3**r*comb(6*r-1, r)
        print(f"r={r}: the single-layer answer begins at {n} boards")
    for n, r in ((100, 6), (850, 50), (1700, 100), (1000, 50), (640, 40)):
        p, u = bounds(n, r)
        excess = (u-p)/p
        print(f"n={n}, r={r}: relative excess at most {float(excess):.7g}, from exact rational bounds")
