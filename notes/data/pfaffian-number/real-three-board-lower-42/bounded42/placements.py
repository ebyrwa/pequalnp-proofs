from pathlib import Path
from collections import defaultdict
from itertools import product

S = 33047


def axis_counts(h, j):
    return sum(h[i] for i in range(8) if i >> (2 - j) & 1)


def sides(v):
    return tuple(
        tuple(n for i, n in enumerate(v) if i >> (2 - j) & 1 == s)
        for j in range(3)
        for s in range(2)
    )


def mass(x, b):
    return sum(v for i, v in enumerate(x) if b >> i & 1)


raw = {
    int(s.split()[0]): tuple(map(int, s.split()[1:]))
    for s in Path("ax.in").read_text().splitlines()[1:-2]
}
opts = defaultdict(list)
for s in Path("heavy.in").read_text().splitlines():
    j, ne, es, *o = map(int, s.split())
    x = raw[j]
    opts[mass(x, S), es, ne].append((j, tuple(o)))
H = [
    list(map(int, l.split()))
    for l in Path("directhist.in").read_text().splitlines()[1:]
]
H = [(s[:8], s[8:]) for s in H]
D = H

cutdata = Path("geometry.in").read_text().splitlines()[17:]
cuts = [int(l.split()[0]) for l in cutdata]
from functools import lru_cache

shapes = defaultdict(set)


def add(k, p, q, j):
    for a, b in [(p, q), (q, p)]:
        shapes[k].add((k - a - b + j, b - j, a - j, j))


add(13, 9, 9, 8)
for x in [(8, 10, 7), (9, 9, 8), (9, 10, 8), (10, 10, 9)]:
    add(14, *x)
for x in [
    (4, 4, 3),
    (7, 7, 6),
    (7, 9, 6),
    (7, 11, 6),
    (8, 10, 7),
    (8, 11, 7),
    (9, 9, 6),
    (9, 9, 7),
    (9, 9, 8),
    (9, 10, 7),
    (9, 10, 8),
    (9, 11, 8),
    (10, 10, 7),
    (10, 10, 8),
    (10, 10, 9),
    (10, 11, 9),
    (11, 11, 10),
]:
    add(15, *x)


@lru_cache(None)
def cutinfo(j):
    x = raw[j]
    return [(b, n, mass(x, b & S)) for b in cuts if 13 <= (n := mass(x, b)) <= 15]


@lru_cache(None)
def fits(j, B, Q):
    for b, n, ns in cutinfo(j):

        def possible(t):
            # t_c = number of raw terms of type c in this cut, s_c unknown singleton terms.
            lo = sum(max(0, u - v) for u, v in zip(t, B))
            hi = sum(min(u, v) for u, v in zip(t, Q))
            return lo <= ns <= hi

        if not any(possible(t) for t in shapes[n]):
            return False
    return True


@lru_cache(None)
def allocations(e, bins):
    if sum(e) != sum(bins):
        return ()
    if not any(bins):
        return ((tuple((0,) * 16 for _ in range(4))),)
    for pos, k in enumerate(e):
        if k:
            break
    ee = list(e)
    ee[pos] -= 1
    R = set()
    for j, k in enumerate(bins):
        if not k:
            continue
        bb = list(bins)
        bb[j] -= 1
        for z in allocations(tuple(ee), tuple(bb)):
            v = [list(a) for a in z]
            v[j][pos] += 1
            R.add(tuple(tuple(a) for a in v))
    return tuple(R)


def heavyassign(j, o, B, Q):
    x = raw[j]
    ev = [u - v for u, v in zip(x, o)]
    sb = tuple(v * (not (S >> i & 1)) for i, v in enumerate(ev))
    sq = tuple(v * (S >> i & 1) for i, v in enumerate(ev))
    for a, b in product(allocations(sb, B), allocations(sq, Q)):
        m = tuple(tuple(u + v for u, v in zip(c, d)) for c, d in zip(a, b))
        if all(
            n != 13
            or z.bit_count() != 6
            or z == S
            or all(mass(y, z) == 0 for y in m[:3])
            for z, n, ns in cutinfo(j)
        ):
            yield m


out = []
for hi, (h, e) in enumerate(D):
    R = []
    for a in range(3):
        B, Q = sides(h)[2 * a : 2 * a + 2]
        eB, eQ = sides(e)[2 * a : 2 * a + 2]
        opt = opts[sum(Q), sum(eQ), sum(e)]
        A = []
        for j, o in opt:
            if fits(j, B, Q):
                for m in heavyassign(j, o, eB, eQ):
                    A.append((j, o, m))
        R.append(A)
    if all(R):
        out.append((h, e, R))
assert len(out) == 13
print("Stage 3: 13 histogram orbits admit heavy-label placements on all three boards.")
with open("cases.txt", "w") as f:
    for h, e, R in out:
        print(*h, *e, file=f)
with open("joint.in", "w") as f:
    print(len(out), file=f)
    for h, e, R in out:
        print(*h, *e, file=f)
        for a, Z in enumerate(R):
            print(a, len(Z), file=f)
            for j, o, m in Z:
                print(j, *raw[j], *o, *(n for v in m for n in v), file=f)
