"""Check the local cuts, five-board precision bounds, and same-support example."""

import json
from itertools import combinations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SIGNS = [(1,) + t for t in product((1, -1), repeat=5) if t.count(-1) % 2]
BALANCED = [c for c in SIGNS if sum(c) == 0]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def basis(rows):
    """Row echelon basis over the field with three elements."""
    pivots = {}
    for row in rows:
        v = [x % 3 for x in row]
        for j in range(len(v)):
            x = v[j]
            if not x:
                continue
            if j not in pivots:
                pivots[j] = [(x*b) % 3 for b in v]
                break
            v = [(a-x*b) % 3 for a, b in zip(v, pivots[j])]
    return list(pivots.values())


def cut_bounds():
    cuts = {}
    for f in json.loads((ROOT / 'cuts.json').read_text()):
        values = tuple(dot(f, c) for c in SIGNS)
        cuts[frozenset(i for i, v in enumerate(values) if v)] = (f, values)
        assert sum(f) % 3 and all(v == 0 or abs(v) in (1, 2, 4, 8) for v in values)
    residues = {tuple(y * pow(sum(f) % 3, -1, 3) % 3 for y in f)
                for f in json.loads((ROOT / 'cuts.json').read_text())}
    assert len(residues) == 243
    minimal = [s for s in cuts if not any(t < s for t in cuts)]
    assert len(minimal) == 96
    for s in minimal:
        f, values = cuts[s]
        weights = {abs(values[i]) for i in s}
        assert abs(sum(f)) == 2 and max(weights) <= 2*min(weights)
    print('Minimal cuts with weight ratio at most two:', len(minimal))
    for k, expected in [(181, 12), (182, 23), (183, 35)]:
        cutoff = 1
        for m in range(180, k):
            bound = 32 + 1024*m
            for d in range(1, k-m+1):
                h = 1
                while 3**(2*h) <= d**d * bound**(2*d):
                    h += 1
                cutoff = max(cutoff, h)
        print(f'At most {k} words: test modulus 3^{cutoff}')
        assert cutoff == expected


def example():
    terms = [tuple(map(int, line.split())) for line in (ROOT / 'example.txt').read_text().splitlines()]
    assert all(0 < c < 9 for _, _, c in terms)
    assert len({(i, j) for i, j, _ in terms}) == len(terms) == 19
    words = [[a*b for a, b in product(BALANCED[i], BALANCED[j])] for i, j, _ in terms]
    cols = list(zip(*words))
    coef = [c for _, _, c in terms]
    assert all(dot(v, coef) % 9 == 3 for v in cols)
    target = [1]*36
    assert (len(basis(words)), len(basis(words+[target]))) == (18, 19)
    cubic = [sum(coef[i]*coef[j]*coef[k]*v[i]*v[j]*v[k]
                 for i, j, k in combinations(range(len(terms)), 3)) % 3 for v in cols]
    assert len(basis(words+[cubic, target])) == len(basis(words+[cubic])) == 19
    print('19 distinct words: all 36 residues are 3 modulo 9; ranks of M, [M,u], [M,C,u] are 18,19,19.')


if __name__ == '__main__':
    cut_bounds()
    example()

