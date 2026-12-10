"""Original exact vertex enumeration for the ten-label covering polyhedron."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd, lcm, prod

B = [(1,) + p for p in product((1, -1), repeat=5) if p.count(-1) == 3]
GROUP = {tuple(B.index(tuple(v[p[0]] * v[i] for i in p)) for v in B)
         for p in permutations(range(6))}
assert len(GROUP) == 720

def mask(indices):
    return sum(1 << i for i in indices)

def proper_minimum(rows):
    return {x for x in rows if not any(x != y and (x & y) == y for y in rows)}

def dot(x, y):
    return sum(a*b for a,b in zip(x,y))

def solve(M, n):
    # Fraction-free forward elimination, with an exact back substitution.
    a = [[(row >> i) & 1 for i in range(n)] + [1] for row in M]
    for j in range(n):
        pivot = next((i for i in range(j,n) if a[i][j]), None)
        if pivot is None:
            return
        a[j], a[pivot] = a[pivot], a[j]
        for i in range(j+1,n):
            if a[i][j]:
                g = gcd(a[i][j], a[j][j])
                b, c = a[j][j] // g, a[i][j] // g
                a[i] = [b*s-c*t for s,t in zip(a[i],a[j])]
    x = [Fraction(0)] * n
    for j in reversed(range(n)):
        x[j] = Fraction(a[j][-1] - dot(a[j][:-1], x), a[j][j])
        if x[j] <= 0:
            return
    return x

def vertex_orbits(cuts):
    seen, vertices = set(), {}
    checked = 0
    for n in range(1,11):
        for support in combinations(range(10),n):
            if support in seen:
                continue
            seen.update(tuple(sorted(g[i] for i in support)) for g in GROUP)
            restricted = proper_minimum({
                mask(j for j,i in enumerate(support) if (row >> i) & 1) for row in cuts
            })
            if 0 in restricted:
                continue
            for tight in combinations(sorted(restricted),n):
                checked += 1
                x = solve(tight,n)
                if x is None or any(sum(t for j,t in enumerate(x) if (row >> j) & 1) < 1
                                    for row in restricted):
                    continue
                den = lcm(*(t.denominator for t in x))
                v = [0]*10
                for i,t in zip(support,x):
                    v[i] = int(den*t)
                orb = {tuple(v[i] for i in g) for g in GROUP}
                vertices[(den,min(orb))] = len(orb)
    return vertices, checked

