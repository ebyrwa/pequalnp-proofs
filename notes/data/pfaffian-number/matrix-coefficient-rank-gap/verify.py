"""Check the two cut configurations, their orbits, and the exact rational bounds."""
from fractions import Fraction
from itertools import combinations, permutations, product

columns = [(1,) + v for v in product((1, -1), repeat=5) if v.count(-1) % 2]
target = (1,) * 6


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def support(f):
    return {c for c in columns if dot(f, c)}


def normalize(c):
    return tuple(c[0]*a for a in c)


def check_configuration(c, f, g, h, sizes):
    assert all(abs(dot(q, t)) in (0, 2, 4) for q in (f, g, h) for t in columns)
    assert tuple(dot(q, target) for q in (f, g, h)) == sizes
    hits_f, hits_g, hits_h = map(support, (f, g, h))
    assert c in hits_f & hits_g
    assert hits_h <= (hits_f | hits_g) - {c}
    assert all(len(hits) == 6 for hits in (hits_f, hits_g))
    for cov, hits in ((f, hits_f), (g, hits_g)):
        assert sum(sum(t) == 0 for t in hits) == (0 if cov == target else 4)
    orbit = {normalize(tuple(c[i] for i in p)) for p in permutations(range(6))}
    assert orbit == {t for t in columns if abs(sum(t)) == abs(sum(c))}
    return orbit


def main():
    a = check_configuration((1,1,1,-1,-1,-1), (1,1,1,1,-1,-1),
                            (1,-1,-1,1,1,1), (1,0,0,1,0,0), (2,2,2))
    b = check_configuration((1,1,1,1,1,-1), target,
                            (1,1,1,1,-1,-1), (0,0,0,0,1,1), (6,2,2))
    assert a | b == set(columns) and len(a) == 10 and len(b) == 6
    u, v = Fraction(46,33), Fraction(2,33)
    assert (7*u+4*v, 4*u+7*v, 2*u+2*v) == (10, 6, Fraction(32,11))
    assert 4*Fraction(10,7) <= 6
    # Establish the ternary upper at d=2 and exclude supports smaller than four.
    for size in range(1,5):
        witness = next(((xs, k) for xs in combinations(columns, size)
                        for k in product((1,-1), repeat=size)
                        if all(sum(s*c[j] for s,c in zip(k,xs)) % 3 == 1 for j in range(6))), None)
        assert bool(witness) == (size == 4)
    print("Verified 10 balanced and 6 singleton configurations, both dual bounds, and the four-term scalar witness.")


if __name__ == "__main__":
    main()
