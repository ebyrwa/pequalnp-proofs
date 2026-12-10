"""Exact rank-three cut-cover vertices and their target-spanning packings."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, permutations, product
from math import gcd

POINTS = list(product(range(3),repeat=2))
LABELS = [(1,j,k) for j,k in POINTS] + [(0,1,k) for k in range(3)]
HITS = [tuple(int((x*a+y*b+c)%3!=0) for a,b,c in LABELS) for x,y in POINTS]
LINES = [tuple(i for i in range(9) if not HITS[i][j]) for j in range(12)]
PACKINGS = [
    [(10,11,1)],
    [(9,10,'1/4'),(9,11,'1/4'),(10,11,'1/4')],
    [(10,11,'1/4'),(5,8,10,'1/4'),(5,8,11,'1/4')],
    [(5,8,11,1)],
    [(4,5,'1/5'),(7,8,'1/5'),(9,10,'1/5'),(5,7,10,'1/5')],
    [(10,11,'5/16'),(2,5,10,'1/16'),(2,5,11,'1/16'),
     (2,8,10,'1/8'),(5,8,11,'1/8')],
    [(2,5,11,'1/4'),(2,8,11,'1/4'),(5,8,11,'1/4')],
    [(1,2,'1/5'),(4,5,'1/5'),(7,8,'1/5'),(10,11,'1/5')]]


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


def subset_spans(indices):
    return all(any(row[i] for i in indices) for row in HITS)


def main():
    reps = vertices(symmetry())
    assert len(reps) == len(PACKINGS)
    for (vertex,n),packing in zip(reps,PACKINGS):
        charges = [F(0)]*12
        total = F(0)
        for *indices,weight in packing:
            weight = F(weight)
            assert subset_spans(indices) and weight > 0
            for j in indices:
                charges[j] += weight
            total += weight
        assert all(a<=b for a,b in zip(charges,vertex))
        print("Orbit size",n,"packing",total,"vertex",','.join(str(z) for z in vertex))
    v = reps[5][0]
    costs = [F(1)]*12
    for j in (2,5,8):
        costs[j] = F(1,4)
    for j in (10,11):
        costs[j] = F(1,2)
    assert all(sum(costs[j] for j in ix)>=1 for k in (2,3) for ix in combinations(range(12),k) if subset_spans(ix))
    assert sum(a*b for a,b in zip(v,costs))==F(11,16)
    for i,j in combinations((2,5,8),2):
        assert subset_spans((i,j,10)) and subset_spans((i,j,11))
    assert subset_spans((10,11))
    patterns = [(a,d) for a in combinations_with_replacement(range(1,30),3)
                for d in combinations_with_replacement(range(1,15),2)
                if sum(a)+2*sum(d)<30 and sum(d)>=10 and a[0]+a[1]+d[0]>=10]
    assert patterns == [((1,4,4),(5,5)),((2,3,3),(5,5)),((2,3,4),(5,5)),
                        ((3,3,3),(4,6)),((3,3,3),(5,5))]
    balanced = [(1,)+v for v in product((1,-1),repeat=5) if v.count(-1)==3]
    fixed = Counter(sum(tuple(col[i]*col[p[0]] for i in p)==col for col in balanced)
                    for p in permutations(range(6)))
    assert fixed == {0:234,1:320,2:135,4:30,10:1}
    print("The exceptional integer cost patterns below 15/2 are",patterns)
    print("Fixed balanced signing labels on the 720 graph symmetries:",dict(sorted(fixed.items())))
    print("All 385 fractional vertices passed. The general packing constant is 11/16.")


if __name__ == "__main__":
    main()
