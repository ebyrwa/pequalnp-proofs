"""Exact rank-three cut-cover vertices from the grouped-dimension certificate."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

POINTS = list(product(range(3),repeat=2))
LABELS = [(1,j,k) for j,k in POINTS] + [(0,1,k) for k in range(3)]
HITS = [tuple(int((x*a+y*b+c)%3!=0) for a,b,c in LABELS) for x,y in POINTS]
LINES = [tuple(i for i in range(9) if not HITS[i][j]) for j in range(12)]
def symmetry():
    group = []
    for a,b,c,d in product(range(3),repeat=4):
        if (a*d-b*c)%3:
            for u,v in POINTS:
                image = [3*((a*x+b*y+u)%3)+(c*x+d*y+v)%3 for x,y in POINTS]
                group.append(tuple(LINES.index(tuple(sorted(image[i] for i in line))) for line in LINES))
    assert len(set(group)) == 432
    return group


def solve(matrix):
    # Fraction-free elimination. The last column is the right-hand side.
    m = [list(row)+[1] for row in matrix]
    n = len(m)
    for i in range(n):
        k = next((k for k in range(i,n) if m[k][i]),None)
        if k is None:
            return None
        m[i],m[k] = m[k],m[i]
        for k in range(i+1,n):
            if m[k][i]:
                a,b = m[i][i],m[k][i]
                g = gcd(a,b)
                m[k] = [(a//g)*x-(b//g)*y for x,y in zip(m[k],m[i])]
    x = [F(0)]*n
    for i in reversed(range(n)):
        x[i] = F(m[i][-1]-sum(m[i][j]*x[j] for j in range(i+1,n)),m[i][i])
        if x[i] <= 0:
            return None
    return x


def vertices(group):
    all_vertices = set()
    seen = set()
    for size in range(1,10):
        for support in combinations(range(12),size):
            if support in seen:
                continue
            seen.update(tuple(sorted(g[j] for j in support)) for g in group)
            restricted = [tuple(row[j] for j in support) for row in HITS]
            for tight in combinations(sorted(set(restricted)),size):
                x = solve(tight)
                if x is None or any(sum(v*z for v,z in zip(row,x)) < 1 for row in restricted):
                    continue
                v = [F(0)]*12
                for j,z in zip(support,x):
                    v[j] = z
                all_vertices.update(tuple(v[j] for j in g) for g in group)
    assert len(all_vertices) == 385
    representatives = []
    while all_vertices:
        v = min(all_vertices)
        orbit = {tuple(v[j] for j in g) for g in group}
        representatives.append((v,len(orbit)))
        all_vertices -= orbit
    return representatives
