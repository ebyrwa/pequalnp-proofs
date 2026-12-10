from pathlib import Path
from itertools import product, permutations, combinations
from collections import Counter
from functools import reduce
from operator import xor

LABELS = [(1,) + v for v in product((1, -1), repeat=5) if v.count(-1) % 2]
S = {i for i, v in enumerate(LABELS) if sum(v)}
B = set(range(16)) - S


def signs(i):
    v = LABELS[i]
    if i in B:
        return tuple(-a for a in v)
    orientation = 1 if sum(v) > 0 else -1
    return tuple(2 if a * orientation < 0 else 0 for a in v)


def marker(i):
    return signs(i).index(2)


def balanced_products(mark):
    out = set()
    for triple in combinations(B, 3):
        sign = [a * b * c for a, b, c in zip(*(signs(j) for j in triple))]
        p = marker(mark)
        if all(sign[j] == -sign[p] for j in range(6) if j != p):
            out.add(triple)
    return out


def check_local():
    p = min(S)
    triples = balanced_products(p)
    assert len(triples) == 10
    balanced = sorted(B)
    uniq = {tuple(s * v for v in signs(j)): j for j in B for s in [-1, 1]}
    base = min(triples)
    pure = set()
    for g in permutations(range(6)):
        if g[marker(p)] != marker(p):
            continue
        pure.add(tuple(uniq[tuple(signs(j)[k] for k in g)] for j in base))
    assert pure == set(v for u in triples for v in permutations(u))
    # Independent row and column permutations put the two ordered triples
    # in the same canonical order. Signs absorbed into the three coefficients.
    fixed = tuple((signs(j), signs(j)) for j in base)
    count = Counter()
    for j, k in product(balanced, repeat=2):
        entries = (*fixed, (signs(p), signs(j)), (signs(k), signs(p)))
        for w in product((-1, 1), (-1, 1), (-1, 1), (-1, 0, 1), (-1, 0, 1)):
            size = sum(
                anyval % 3 != 0
                for anyval in (
                    sum(t * a[i] * b[h] for t, (a, b) in zip(w, entries))
                    for i, h in product(range(6), repeat=2)
                )
            )
            count[size] += 1
    assert sum(count.values()) == 7200 and min(count) == 23 and count[23] == 14
    print(
        "Three balanced terms: 7200 modular templates; minimum 23 positions, attained 14 times."
    )


if __name__ == "__main__":
    check_local()
