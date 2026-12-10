"""Bound each scaled real coefficient from the checkpoint margins."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache, reduce
from itertools import combinations, product
from math import prod
from operator import or_
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
C = [(1,) + v for v in product((1, -1), repeat=5) if v.count(-1) % 2]
S = sum(1 << i for i, v in enumerate(C) if sum(v))


def entries(m):
    return [i for i in range(16) if m >> i & 1]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def mask(v):
    return sum(1 << i for i, a in enumerate(C) if dot(a, v))


def smooth(limit):
    result = set()
    a = 1
    while a <= limit:
        b = a
        while b <= limit:
            result.add(b)
            b *= 3
        a *= 2
    return result


def cuts():
    ordinary = [
        mask(tuple(1 - 2 * (j in pair) for j in range(6)))
        for pair in combinations(range(6), 2)
    ]
    return ordinary


def dual(free, i):
    a = C[i]
    others = entries(free ^ (1 << i))
    if not others:
        return tuple(Fraction(x, 6) for x in a)
    assert len(others) == 1
    b = C[others[0]]
    s = dot(a, b)
    z = tuple(6 * x - s * y for x, y in zip(a, b))
    return tuple(Fraction(v, dot(z, a)) for v in z)


def axis_profile(x, free, i, universe, paircap):
    w = dual(free, i)
    assert dot(w, C[i]) == 1 and all(
        dot(w, C[k]) == 0 for k in entries(free ^ (1 << i))
    )
    d = Counter()
    for j in entries(universe):
        d[abs(dot(w, C[j]))] += x[j]
    assert all(v < 1 for v in d if v != 1)
    assert all(abs(dot(w, a)) < 1 for j, a in enumerate(C) if j != i)
    d[1] -= 1
    levels = sorted(v for v, n in d.items() if v and n)
    if 1 not in levels:
        levels.append(Fraction(1))
    caps = []
    for t, v in enumerate(levels):
        delta = v - (levels[t - 1] if t else 0)
        cnt = sum(n for y, n in d.items() if y >= v)
        caps.append((delta, cnt, paircap if v == 1 else -1))
    return tuple(caps)


@lru_cache(None)
def layer(axes, limit):
    total = 0
    for q in product(*axes):
        cap = min(limit, *(n for d, n, s in q))
        same = [s for d, n, s in q if s >= 0]
        if len(same) == 2:
            cap = min(cap, *same)
        if len(same) == 3:
            cap = 0
        total += prod(d for d, n, s in q) * cap
    return total


@lru_cache(None)
def bound(axes):
    targets, all_labels, unc = zip(*axes)
    return (
        8 * prod(targets)
        + 2 * layer(tuple(sorted(all_labels)), 40)
        + 7 * layer(tuple(sorted(unc)), 40)
        + 9 * layer(tuple(sorted(unc)), 7)
    )


def main():
    # No determinant in the Cramer bound has a row of length above sqrt(41).
    vals = smooth(8 * 41**21)
    pairs = sorted((a, b) for a in vals for b in (a + 1, a + 2) if b in vals)
    assert pairs == [
        (1, 2),
        (1, 3),
        (2, 3),
        (2, 4),
        (3, 4),
        (4, 6),
        (6, 8),
        (8, 9),
        (16, 18),
    ]
    print("Positive 3-smooth neighbors at distance one or two:", pairs)
    D = json.loads((ROOT / "cases.json").read_text())
    X = {int(i): x for i, x in D["margins"].items()}
    ordinary = cuts()
    P = {}
    sizes = Counter()
    others = {mask(w) for w in product(range(-3, 4), repeat=6) if sum(w)}
    cert = []
    for m in sorted(others, key=lambda z: (z.bit_count(), z)):
        if not any(m & b == b for b in cert):
            cert.append(m)
    assert len(cert) == 127
    for i, x in X.items():
        assert min(x) < 2

        def mass(m):
            return sum(x[j] for j in entries(m))

        used = sum(1 << j for j, v in enumerate(x) if v)
        untight = used & ~reduce(or_, (b for b in ordinary if mass(b) == 13), 0)
        free = untight & ~reduce(or_, (b for b in ordinary if mass(b) == 14), 0)
        sizes[free.bit_count()] += 1
        assert free.bit_count() <= 2

        def cap(j):
            return min(x[j] - 1, min(mass(m) for m in cert if m >> j & 1) - 12)

        if free:
            P[i] = tuple(
                (
                    abs(sum(dual(free, j))),
                    axis_profile(x, free, j, 65535, cap(j)),
                    axis_profile(x, free, j, untight, cap(j)),
                )
                for j in entries(free)
            )
    best = 0
    for hist, axes in D["cases"]:
        options = [{v for i in ids if i in P for v in P[i]} for ids in axes]
        for z in product(*options):
            best = max(best, bound(tuple(sorted(z))))
    print("Margins by number of free labels:", dict(sorted(sizes.items())))
    print("Maximum rational bound using incident cut capacities:", best)
    possible = sorted(smooth(int(best)))
    assert possible[-1] == 72
    print("The 18 possible absolute values of 8c:", possible)
    print("PASS")


if __name__ == "__main__":
    main()
