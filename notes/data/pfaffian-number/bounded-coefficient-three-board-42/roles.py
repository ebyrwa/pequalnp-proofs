from collections import defaultdict, Counter
from itertools import product, permutations
from operator import itemgetter
from functools import lru_cache
from pathlib import Path
import sys

from itertools import product

COLS = [(1,) + z for z in product((1, -1), repeat=5) if z.count(-1) % 2]
S = 33047
where = {tuple(s * v for v in a): i for i, a in enumerate(COLS) for s in [-1, 1]}
PS = [
    itemgetter(*(where[tuple(a[j] for j in p)] for a in COLS))
    for p in permutations(range(6))
]


@lru_cache(None)
def norm(left, right):
    return min((g(left), g(right)) for g in PS)


rows = defaultdict(lambda: defaultdict(set))
T = [{}, {}]


def register(t, z):
    w = T[t]
    if z not in w:
        w[z] = len(w)
    return w[z]


L = Path("partitions.log").read_text().splitlines()
assert sum(l.startswith("complete ") for l in L) == 3 * len(
    Path("cases.txt").read_text().splitlines()
)
P = defaultdict(set)
for l in L:
    if l.startswith("split "):
        k, a, j, *n = map(int, l.split()[1:])
        P[k, a].add(tuple(n[:64]))
cases = [
    tuple(map(int, line.split())) for line in Path("cases.txt").read_text().splitlines()
]
for k in range(len(cases)):
    if any(not P[k, a] for a in range(3)):
        continue
    for a in range(3):
        for data in P[k, a]:
            groups = [tuple(data[j : j + 16]) for j in range(0, 64, 16)]
            r = []
            for c in range(3):
                if a == c:
                    r.extend((-1, -1))
                    continue
                b = 1 << (1 - [j for j in range(3) if j != a].index(c))
                for t in range(2):
                    gg = [v for i, v in enumerate(groups) if bool(i & b) == bool(t)]
                    r.append(register(t, norm(*gg)))
            rows[k][a].add(tuple(r))
for t, name in enumerate(["roles.in", "sroles.in"]):
    tests = set()
    for k, D in rows.items():
        if t:
            h = cases[k][:8]
            e = cases[k][8:]
            if h[7] + e[7] > 27:
                continue
            assert not any(e[1:7])
        for c in range(3):
            a, b = [j for j in range(3) if j != c]
            for u, v in product(D[a], D[b]):
                pq = tuple(sorted([u[2 * c + t], v[2 * c + t]]))
                tests.add((k, *pq) if t else pq)
    with open(name, "w") as f:
        print(len(T[t]), file=f)
        for z, j in sorted(T[t].items(), key=lambda q: q[1]):
            print(*z[0], *z[1], file=f)
        print(len(tests), file=f)
        for v in sorted(tests):
            print(*v, file=f)
    print(
        "Stage 4, projection",
        t,
        ":",
        len(T[t]),
        "role states and",
        len(tests),
        "tests.",
        flush=True,
    )
with open("bothroles.in", "w") as f:
    for k, D in sorted(rows.items()):
        for a, z in sorted(D.items()):
            for u in sorted(z):
                print(k, a, *u, file=f)
