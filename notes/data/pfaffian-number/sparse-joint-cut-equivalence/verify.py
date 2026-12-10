"""Check sparse and tapered fractional weights for independent signed K3,3 boards."""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, prod


def local():
    columns = [(1,) + tail for tail in product((1, -1), repeat=5) if tail.count(-1) % 2]
    balanced = [a for a in columns if not sum(a)]
    singleton = [a for a in columns if sum(a)]
    z = (1, 1, 1, 1, 1, -1)
    basis = [balanced[j] for j in (2, 5, 7, 8, 9)] + [z]
    determinant = sum((-1)**sum(p[i] > p[j] for i in range(6) for j in range(i+1, 6))
                      * prod(basis[i][p[i]] for i in range(6)) for p in permutations(range(6)))
    assert determinant % 3
    dot = lambda a, b: sum(x*y for x, y in zip(a, b))
    for f in product(range(3), repeat=6):
        if not any(f):
            continue
        b = sum(bool(dot(f, c) % 3) for c in balanced)
        s = sum(bool(dot(f, c) % 3) for c in singleton)
        assert (b, s) == (0, 6) or (b >= 4 and s >= 2) or (b, s) == (10, 1)
        assert (b == 0) == (len(set(f)) == 1)
    ordinary = [f for f in product((1, -1), repeat=6) if f.count(-1) == 2]
    assert all(sum(bool(dot(f, a)) for a in balanced) == 4 for f in ordinary)
    assert all(sum(bool(dot(f, a)) for a in singleton) == 2 for f in ordinary)
    assert all(sum(bool(dot(f, a)) for f in ordinary) == (6 if a in balanced else 5) for a in columns)
    print("Verified all one-board support profiles and the balanced basis.")


def row(n, j, weights):
    return sum(comb(n-j, l-j)*6**j*2**(l-j)*4**(n-l)*weights[l]
               for l in range(j, len(weights)))


def total(n, weights):
    return sum(comb(n, l)*6**l*10**(n-l)*v for l, v in enumerate(weights))


def capacity(n, r, l):
    return comb(l, r)*5**(l-r)*6**(n-l) if l >= r else 0


def check_pairs():
    for p in range(4, 11):
        for q in range(4, 11):
            for a in range(16, p*q+1):
                assert 16*(p+q) - 2*a >= 96
    for n in range(1, 41):
        for k in range(n//2+1):
            # Directed placements of k singleton labels, one on each paired position.
            assert F(16**k*4**(n-2*k)*comb(n, k), 2**k) == comb(n, k)*4**(n-k)*2**k
    print("Checked the mixed-pair count and sparse-layer averaging identities.")


def check_nine(n):
    a = F(6, 5)
    base = F(5, 2)**n
    k = min(n//3, 5)
    y = [F(0)]*(n+1)
    if n >= 15:
        y[5] = F(n, 15)
    else:
        h = F(n, 3) - k
        y[k] = 1-h
        if h:
            y[k+1] = h
    intercept = a**k*(1-F(k, 5))
    slope = a**k/5
    assert intercept >= 0 and slope > 0
    assert all(intercept+slope*l <= a**l for l in range(n+1))
    weights = [base*a**l*v/(comb(n, l)*6**l*10**(n-l)) for l, v in enumerate(y)]
    assert min(row(n, j, weights) for j in (0, 1)) >= 1
    assert (all(not v or 2*l <= n for l, v in enumerate(weights))
            or all(v <= 6*u for u, v in zip(weights, weights[1:])))
    assert total(n, weights) == base*(intercept+slope*F(n, 3))
    return total(n, weights)


if __name__ == "__main__":
    local()
    check_pairs()
    for r in range(1, 9):
        n = 12*r-2
        for j in range(r+1):
            assert all(capacity(n, j, l) <= capacity(n, j, 6*r-1) for l in range(6*r, n+1))
    values = [check_nine(n) for n in range(1, 101)]
    assert values[:3] == [F(8, 3), F(85, 12), F(75, 4)]
    print("Replayed the modulo-nine primal and dual certificates on 1 through 100 boards.")
    for n in (1, 2, 3, 9, 15, 30):
        print(f"n={n}: {values[n-1]}")
