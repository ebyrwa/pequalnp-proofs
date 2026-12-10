"""Exact obstruction for three type-4 axes of a raw 2,882-term formula.

Python 3 standard library. All counts and linear operations use integers.
"""
from itertools import combinations, permutations, product
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
I = range(10)
ONES = (1,) * 10
LABEL = [(1,) + tail for tail in product((1, -1), repeat=5) if tail.count(-1) == 3]
CUT = [tuple(int(sum((-1 if i in edge else 1) * col[i] for i in range(6)) % 3 != 0)
             for col in LABEL) for edge in combinations(range(6), 2)]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def transpose(m):
    return tuple(zip(*m))


def row_sums(m):
    return tuple(map(sum, m))


def action(m, p, q):
    return tuple(tuple(m[i][j] for j in q) for i in p)


def symmetry_data(margins):
    group = set()
    for p in permutations(range(6)):
        a = tuple(LABEL.index(tuple(col[j] * col[p[0]] for j in p)) for col in LABEL)
        if tuple(margins[j] for j in a) == margins:
            group.add(a)
    return sorted(group)


def representatives(tables, group):
    ix = {m:i for i,m in enumerate(tables)}
    act = [[[ix[action(m, p, q)] for m in tables] for q in group] for p in group]
    tr = [ix[transpose(m)] for m in tables]
    rr = range(len(group))
    seen = set()
    for p,q,r in product(range(len(tables)), repeat=3):
        if (p,q,r) in seen:
            continue
        yield p,q,r
        for a,b,c in ((p,q,r), (q,p,tr[r]), (tr[p],r,q), (r,tr[p],tr[q]),
                      (tr[q],tr[r],p), (tr[r],tr[q],tr[p])):
            seen.update((act[i][j][a], act[i][k][b], act[j][k][c])
                        for i,j,k in product(rr, repeat=3))
    assert len(seen) == len(tables)**3


# Row i gives the six coefficients for projecting twice the i-th unit vector
# onto the span of the known planes. The remainder uses four free positions.
TWICE_RIGHT_INVERSE = (
    (0, 1, 1,-1,-1, 0), (0, 1, 0, 0, 1,-1), (0, 0, 0, 0, 0, 0),
    (0, 0,-1, 1, 0, 1), (0, 0, 1, 1, 0,-1), (0, 0, 0, 0, 0, 0),
    (0,-1, 0, 0, 1, 1), (0, 0, 0, 0, 0, 0), (2,-1,-1,-1,-1, 0),
    (0, 0, 0, 0, 0, 0))
FREE = (2,5,7,9)


def decompose(f, w):
    twice = tuple(2*t for t in f)
    a = tuple(dot(f, col) for col in transpose(TWICE_RIGHT_INVERSE))
    rest = tuple(n - dot(a, col) for n, col in zip(twice, transpose(w)))
    assert all(rest[i] == 0 for i in I if i not in FREE)
    return twice, a, rest


def planes(ab, ac, bc, tight):
    result = []
    for u,v,m in ((ab,ac,bc),(transpose(ab),bc,ac),(transpose(ac),transpose(bc),ab)):
        z = [m]
        for cut in tight:
            left = [dot(cut,col) for col in transpose(u)]
            right = [dot(cut,col) for col in transpose(v)]
            assert sorted(left) == sorted(right) == [114]*4 + [116]*6
            local = tuple(tuple(11 + int(i==j) for j in right) for i in left)
            assert row_sums(local) == tuple(left) and row_sums(transpose(local)) == tuple(right)
            z.append(local)
        result.append(z)
    return result


def contract(coef, planes, left, right):
    return sum(a * dot(left,[dot(row,right) for row in m])
               for a,m in zip(coef,planes) if a)


def main():
    seed = []
    for line in (HERE/'pair-tables.dat').read_text().splitlines():
        v = list(map(int,line.split()))
        assert len(v) == 100
        seed.append(tuple(tuple(v[10*i:10*i+10]) for i in I))
    assert len(seed) == 2
    x = row_sums(seed[0])
    assert sorted(x) == [288]*8+[289]*2
    group = symmetry_data(x)
    tables = sorted({action(m,g,h) for m in seed for g in group for h in group})
    assert len(group) == 16 and len(tables) == 32
    assert all(row_sums(m) == x and row_sums(transpose(m)) == x for m in tables)
    reps = list(representatives(tables,group))
    cases = json.loads((HERE/'loose-triples.json').read_text())
    assert len(cases) == len(reps) == 16
    tight = [f for f in CUT if dot(f,x) == 1152]
    loose = [f for f in CUT if dot(f,x) > 1152]
    assert len(tight) == 5 and len(loose) == 10 and all(sum(f)==4 for f in CUT)
    w = [ONES] + tight
    ds = [decompose(f,w) for f in loose]
    for rep,(certrep,terms,gap) in zip(reps,cases):
        assert rep == tuple(certrep)
        z0,z1,z2 = planes(*(tables[i] for i in rep), tight)
        coeff = [0]*64
        total = 0
        for fi,gi,hi in terms:
            assert all(0 <= j < 10 for j in (fi,gi,hi))
            f,fa,fr = ds[fi]
            g,ga,gr = ds[gi]
            h,ha,hr = ds[hi]
            # Expand 8(f*C*g*h) one axis at a time, retaining only the
            # residual on indices FREE cubed after all known plane counts.
            total += contract(fa,z0,g,h) + contract(ga,z1,fr,h) + contract(ha,z2,fr,gr)
            for j,(a,b,c) in enumerate(product(FREE,repeat=3)):
                coeff[j] += fr[a]*gr[b]*hr[c]
        assert not any(coeff) and total % 8 == 0
        actual = total//8
        required = 184*len(terms)
        assert required - actual == gap and gap > 0
        print(rep, len(terms), actual, required, gap)
    print('Verified every one of the 32^3 labelled choices through 16 symmetry classes.')


if __name__ == '__main__':
    main()
