"""Check the modifications needed for a three-torsion target over arbitrary rings."""
from collections import Counter
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import argparse
import json
import io
import zipfile
import numpy as np

HERE = Path(__file__).resolve().parent
A = np.array([(1,) + v for v in product((1, -1), repeat=5) if v.count(-1) % 2])
BALANCED = np.flatnonzero(A.sum(axis=1) == 0)
SINGLE = np.flatnonzero(A.sum(axis=1) != 0)


def cut_profiles():
    vectors = np.array([v for v in product(range(3), repeat=6) if sum(v) % 3 == 1])
    lifts = np.array(json.loads((HERE / 'integer-lifts.json').read_text()))
    assert vectors.shape == lifts.shape == (243, 6)
    totals = lifts.sum(axis=1)
    assert set(abs(totals)) <= {1, 2, 4}
    assert np.array_equal((lifts * totals[:, None]) % 3, vectors)
    values = lifts @ A.T
    profiles = (vectors @ A.T) % 3
    assert np.array_equal(values == 0, profiles == 0)
    assert set(abs(values.flatten())) == {0, 1, 2, 4, 8}
    print('243 exact lifts. All nonzero target and signing evaluations are signed powers of two.')
    return profiles


def signed_filter(shapes, cuts, histogram):
    lengths = shapes @ (cuts != 0).T
    assert np.min(lengths) >= 70
    a, b = np.array(histogram).T
    sum_sizes = 140 - a - 2*b
    diff_sizes = 140 - 2*a - b
    identical = (a == 70) & (b == 0)

    @cache
    def pair_masks(i, j):
        v, w = cuts[i], cuts[j]
        return np.array([(v != 0) & (v == w), (v*w != 0) & (v != w),
                         (v+w) % 3 != 0, (v-w) % 3 != 0], dtype=int)

    @cache
    def options(pos, neg, raw_sum, raw_diff, e, f):
        lost = 2*(e+f)
        extra = int(e == f == 1)
        feasible = ((a >= pos-lost) & (b >= neg-lost) & (a+b >= pos+neg-lost)
                    & (sum_sizes <= raw_sum+extra) & (diff_sizes <= raw_diff+extra))
        return np.any(feasible & ~identical), np.any(feasible & identical)

    def passes(index):
        x = shapes[index]
        if sum(x[SINGLE]) == 1:
            return False
        ids = np.flatnonzero(lengths[index] <= 71)
        parents = {k: k for k in ids}
        unequal = []

        def root(i):
            while parents[i] != i:
                i = parents[i]
            return i

        for i, j in combinations(ids, 2):
            counts = pair_masks(i, j) @ x
            other, same = options(*counts, lengths[index, i]-70, lengths[index, j]-70)
            if not (other or same):
                return False
            if not same:
                unequal.append((i, j))
            if not other:
                parents[root(i)] = root(j)
        return all(root(i) != root(j) for i, j in unequal)

    return lengths, [i for i in range(len(shapes)) if passes(i)]


def check_axis_pairs(shapes, cuts, lengths, survivors):
    support = cuts != 0
    info = {}
    for i in survivors:
        tight = support[lengths[i] <= 71]
        free = np.flatnonzero(np.all(~tight, axis=0) & (shapes[i] != 0))
        info[i] = free, sum(shapes[i, SINGLE]), sum(shapes[i, free])

    def compatible(i, j):
        for a, b in ((i, j), (j, i)):
            free, _, capacity = info[a]
            _, needed, _ = info[b]
            if capacity < needed:
                return False
            if len(free) == 1 and capacity == needed:
                for v, k in zip(support[lengths[b] <= 71], lengths[b, lengths[b] <= 71]):
                    allowed = {0} if free[0] in SINGLE else ({7, 8} if k == 71 else {7})
                    if shapes[b, SINGLE] @ v[SINGLE] not in allowed:
                        return False
        return True

    ordinary = [i for i in survivors if info[i][1] == 0]
    others = [i for i in survivors if info[i][1] != 0]
    assert len(ordinary) == 1 and sorted(shapes[ordinary[0], BALANCED]) == [18]*9+[19]
    assert min(info[i][1] for i in others) == 5
    edges = [(i, j) for i, j in combinations_with_replacement(others, 2) if compatible(i, j)]
    assert len(edges) == 1 and edges[0][0] == edges[0][1]
    i = edges[0][0]
    free, singles, capacity = info[i]
    assert len(free) == 1 and free[0] in BALANCED and singles == 18 and capacity == 19
    tight = support[lengths[i] == 70]
    assert len(tight) == 9 and np.all(tight[:, SINGLE] @ shapes[i, SINGLE] == 6)
    assert not np.any(np.all(tight, axis=0))
    print('One balanced type N. The only exceptional pair fails the nine-cut intersection.')


def check_rectangles(text):
    blocks = []
    for i, j in combinations(range(6), 2):
        v = np.ones(6, dtype=int)
        v[[i, j]] = -1
        blocks.append(((A[BALANCED] @ v) % 3 != 0).astype(int))
    blocks = np.array(blocks)
    # Four-board 71-term descent uses every ordinary label cooccurring with a block avoiding zero.
    assert np.all(blocks[blocks[:, 0] == 0].sum(axis=0)[1:] == 4)
    mats = []
    for line in text.splitlines():
        if line.startswith('table '):
            rows = list(map(int, line.split()[1:]))
            mats.append(np.array([[(r >> (4*(9-j))) & 15 for j in range(10)] for r in rows]))
    assert len(mats) == 128
    for m in mats:
        assert list(m.sum(axis=0)) == list(m.sum(axis=1)) == [19]+[18]*9
        tight = (blocks @ m @ blocks.T == 28).astype(int)
        uncovered = (m > 0) & (blocks.T @ tight @ blocks == 0)
        assert not np.any(uncovered[1:, :]) and not np.any(uncovered[:, 1:])
        assert m[0, 0] <= 4
    print('All 128 pair types cover every occupied cell except possibly (0,0) by tight rectangles.')


def main(archive):
    if archive is None:
        with zipfile.ZipFile(HERE / 'replay-inputs.zip') as bundle:
            inputs = {name: bundle.read(name).decode('utf8') for name in bundle.namelist()}
        read = inputs.__getitem__
    else:
        read = lambda name: (archive / name).read_text(encoding='utf8')
    shapes = np.loadtxt(io.StringIO(read('degrees181.txt')), dtype=int)
    assert shapes.shape == (25967, 16)
    hist = []
    for line in read('five182-final/previous/near/signed-overlap.txt').splitlines():
        if line.startswith('overlap '):
            total, neg = map(int, line.split()[1:4:2])
            hist.append((total-neg, neg))
    cuts = cut_profiles()
    lengths, survivors = signed_filter(shapes, cuts, hist)
    assert len(survivors) == 116
    reference = json.loads(read('near181-ids.json'))
    assert survivors == reference
    print('25,967 initial degree vectors. The relaxed signed test returns the original 116.')
    check_axis_pairs(shapes, cuts, lengths, survivors)
    check_rectangles(read('five182-final/margins/pair-enumeration.txt'))
    print('The scaled five-board target requires at least 182 terms.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path, nargs='?')
    main(parser.parse_args().archive)
