"""Exact checks for the denominator of 8c on the supplied real length-41 checkpoint."""

from collections import Counter, defaultdict
from functools import lru_cache, reduce
from itertools import combinations, product
from math import gcd, prod
from operator import xor, or_
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
COL = [(1,) + c for c in product((1, -1), repeat=5) if c.count(-1) % 2]
S = sum(1 << i for i, c in enumerate(COL) if sum(c))
V = [
    (c[0], *((c[j] - c[0]) // 2 for j in range(1, 5)), (sum(c) - 4 * c[0]) // 4)
    for c in COL
]
V2 = [sum((a % 2) << j for j, a in enumerate(v)) for v in V]


def labels(m):
    return [i for i in range(16) if m >> i & 1]


def mask(ids):
    return sum(1 << i for i in ids)


def rank2(m):
    basis = {}
    for i in labels(m):
        q = V2[i]
        while q:
            j = q.bit_length()
            if j not in basis:
                basis[j] = q
                break
            q ^= basis[j]
    return len(basis)


def determinant(a):
    if not a:
        return 1
    if len(a) == 1:
        return a[0][0]
    return sum(
        (-1) ** j * n * determinant([v[:j] + v[j + 1 :] for v in a[1:]])
        for j, n in enumerate(a[0])
        if n
    )


@lru_cache(None)
def minor_gcd(m):
    ids = labels(m)
    if len(ids) > 6:
        return 0
    d = 0
    for rows in combinations(range(6), len(ids)):
        d = gcd(d, determinant([tuple(V[i][j] for i in ids) for j in rows]))
        if d == 1:
            break
    return d


def cut_from(w):
    return mask(i for i, c in enumerate(COL) if sum(a * b for a, b in zip(c, w)))


def geometry():
    ordinary = [
        cut_from(tuple(1 - 2 * (j in pair) for j in range(6)))
        for pair in combinations(range(6), 2)
    ]
    blocks = ordinary + [S]
    assert len(set(blocks)) == 16 and all(b.bit_count() == 6 for b in blocks)
    assert all(
        sum((m >> i) & (m >> j) & 1 for m in blocks) == (6 if i == j else 2)
        for i, j in product(range(16), repeat=2)
    )
    assert all(rank2(m) == 5 for m in blocks)
    bad = set()
    for size in range(1, 7):
        for subset in combinations(range(16), size):
            m = mask(subset)
            d = minor_gcd(m)
            if d not in (0, 1):
                assert size == 6 and d == 2
                assert all(minor_gcd(m ^ (1 << i)) == 1 for i in subset)
                bad.add(m)
    assert bad == set(blocks)
    # The signed covectors below also suffice for the maximum repeated degree.
    actual = set()
    for w in product(range(-3, 4), repeat=6):
        if sum(w):
            actual.add(cut_from(w))
    cut = []
    for m in sorted(actual, key=lambda q: (q.bit_count(), q)):
        if not any(m & b == b for b in cut):
            cut.append(m)
    assert len(cut) == 127
    possible = Counter()
    for size in range(1, 5):
        for subset in combinations(range(16), size):
            m = mask(subset)
            if all(m & b for b in cut):
                possible[size, (m & S).bit_count()] += 1
    assert possible == {(4, 3): 20}
    print(
        "One-axis minors: the only nonsaturated independent subsets are the 16 size-six blocks, each of index two."
    )
    print("Four-term cuts: all 20 candidate supports have three singleton occurrences.")
    return ordinary, cut


def components(t, near):
    rest = t
    parts = []
    while rest:
        a = rest & -rest
        while True:
            old = a
            for b in near:
                if b & a:
                    a |= b & t
            if old == a:
                break
        parts.append(tuple(labels(a)))
        rest ^= a
    return tuple(p for p in parts if len(p) > 1), tuple(
        p[0] for p in parts if len(p) == 1
    )


def build_options(x, ordinary, cuts):
    def mass(m):
        return sum(x[i] for i in labels(m))

    assert max(x) <= 7
    for i, z in enumerate(x):
        if z >= 6:
            assert min(mass(b) for b in cuts if b >> i & 1) <= 16
    used = mask(i for i, n in enumerate(x) if n)
    tight = reduce(or_, (b for b in ordinary if mass(b) == 13), 0)
    near = [b for b in ordinary if mass(b) == 14]
    free = used & ~tight
    out = []
    t = free
    while t:
        if (
            t.bit_count() >= 4
            and rank2(t) < t.bit_count()
            and all((t & b).bit_count() in (0, 2) for b in near)
        ):
            tied, loose = components(t, near)
            if all(len(group) <= 5 and minor_gcd(mask(group)) for group in tied):
                n = t.bit_count()
                maxmass = sum(map(len, tied)) + sum(x[i] for i in loose)
                marks = (
                    n,
                    maxmass,
                    sum(map(len, tied)),
                    max((x[i] for i in loose), default=0),
                    max(map(len, tied), default=0),
                )
                out.append((tied, loose, marks))
        t = (t - 1) & free
    return out


def fits(q):
    minimum = max(max(p[0] for p in q), sum(p[2] for p in q))
    if minimum > min(p[1] for p in q):
        return False
    return all(
        p[4] <= min(q[j][3] for j in range(3) if i != j) for i, p in enumerate(q)
    )


def regular(tied, loose):
    ids = tuple(tied) + tuple(loose)
    m = mask(ids)
    # A dependence on the grouped axis modulo p must meet every tied label.
    # In these cases all proper independent subsets are primitive.
    if minor_gcd(m):
        assert len(ids) == 6 and minor_gcd(m) == 2
        return False
    # It suffices to find any rank-(n-1) minor after deleting a loose label.
    assert any(minor_gcd(m ^ (1 << v)) == 1 for v in loose)
    # A missing coefficient on a tied label makes the proposed residue impossible.
    # Its absence on a free label merely shortens the reduced group column.
    return True


def cube_minors():
    # Incidence columns after eliminating scalar factors; one or two adjacent vertices.
    vertices = list(product(range(2), repeat=3))
    options = []
    for axis in range(3):
        pairs = []
        for point in vertices:
            if point[axis]:
                continue
            other = list(point)
            other[axis] = 1
            pairs.append(tuple(int(p in (point, tuple(other))) for p in vertices))
        options.append(pairs)
    for lines in product(*options):
        for k in [1, 2, 3]:
            for selected in combinations(lines, k):
                for rows in combinations(range(8), k):
                    assert (
                        abs(determinant([tuple(a[v] for a in selected) for v in rows]))
                        <= 1
                    )
    print(
        "All square minors on the three variable edge columns of the bipartite cube are 0 or ±1."
    )


def tensor(a, b, c):
    return sum(
        1 << (36 * i + 6 * j + k)
        for i, j, k in product(range(6), repeat=3)
        if V2[a] >> i & V2[b] >> j & V2[c] >> k & 1
    )


def exceptional(h, axes, options):
    # All cases here have one index-two six-block. Only p=2 can change its rank.
    tied = [o[0][0] for o in options]
    free = [o[1] for o in options]
    units = list(product(*free))
    anchors = []
    for a in range(3):
        other = [j for j in range(3) if j != a]
        raw = []
        for b, c in product(*(free[j] for j in other)):
            line = []
            for v in tied[a]:
                row = [None] * 3
                row[a] = v
                row[other[0]] = b
                row[other[1]] = c
                line.append(tuple(row))
            raw.append(line)
        anchors.append(raw)
    valid = 0
    for lines in product(*anchors):
        fixed = sum((list(line) for line in lines), [])
        for subset in range(1 << len(units)):
            terms = fixed + [row for j, row in enumerate(units) if subset >> j & 1]
            assert len(set(terms)) == len(terms)
            if any(
                set(row[a] for row in terms) != set(tied[a]) | set(free[a])
                for a in range(3)
            ):
                continue
            if any(
                n > axes[a][i]
                for a in range(3)
                for i, n in Counter(row[a] for row in terms).items()
            ):
                continue
            colors = Counter(
                sum(((S >> v) & 1) << (2 - j) for j, v in enumerate(row))
                for row in terms
            )
            if any(n > h[i] for i, n in colors.items()):
                continue
            valid += 1
            assert reduce(xor, (tensor(*r) for r in terms), 0) != 0
    return valid


def main():
    ordinary, cuts = geometry()
    cube_minors()
    data = json.loads((ROOT / "cases.json").read_text())
    X = {int(i): v for i, v in data["margins"].items()}
    Q = {i: build_options(x, ordinary, cuts) for i, x in X.items()}
    assert len(X) == 314 and len(data["cases"]) == 57
    total = roots = 0
    shapes = Counter()
    outer = exceptions = 0
    valid = 0
    for h, axes in data["cases"]:
        total += prod(map(len, axes))
        for raw in product(*[[i for i in q if Q[i]] for q in axes]):
            seen = False
            for options in product(*(Q[i] for i in raw)):
                if not fits([o[2] for o in options]):
                    continue
                seen = True
                outer += 1
                assert all(len(o[0]) == 1 and len(o[1]) in (1, 2) for o in options)
                shape = tuple(sorted((len(o[0][0]), len(o[1])) for o in options))
                shapes[shape] += 1
                if not all(regular(o[0][0], o[1]) for o in options):
                    exceptions += 1
                    assert raw == (290356, 289972, 289972) and h == [
                        7,
                        3,
                        3,
                        1,
                        4,
                        1,
                        1,
                        21,
                    ]
                    valid += exceptional(h, [X[i] for i in raw], options)
            roots += seen
    assert (total, roots, outer, exceptions) == (587980, 282, 6359, 6)
    print("Input: 57 histograms, 314 margins and", total, "rooted triples.")
    print("Possible fractional roots:", roots, "and detailed configurations:", outer)
    print("Shapes:", dict(sorted(shapes.items())))
    print(
        "Index-two exceptions:",
        exceptions,
        "raw residue supports meeting the count bounds:",
        valid,
        "binary dependencies: 0.",
    )
    print(
        "PASS: all scaled weights 8c must be integers on a minimal real support in the supplied checkpoint."
    )


if __name__ == "__main__":
    main()
