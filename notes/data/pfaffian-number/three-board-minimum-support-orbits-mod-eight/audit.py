"""Check only the published representatives, without using the plane-generation code."""

from itertools import permutations, product
from pathlib import Path
import json


def main():
    data = json.loads(Path(__file__).with_name('representatives.json').read_text(encoding='utf-8'))
    local = list(permutations('012'))
    boards = list(permutations(range(3)))
    all_images = set()
    for entry in data:
        sites = entry['sites']
        assert len(set(sites)) == len(sites) == 8
        assert all(len(x) == 3 and all(ch in '0123' for ch in x) for x in sites)
        coefficients = entry['coefficients']
        assert len(coefficients) == 8 and all(c in (1, 3, 5, 7) for c in coefficients)
        # Use all six original matching rows on all three boards, including the three repeated rows.
        for matchings in product(range(6), repeat=3):
            value = 0
            for word, c in zip(sites, coefficients):
                signs = [1 if row < 3 or label not in ('3', str(row - 3)) else -1
                         for row, label in zip(matchings, word)]
                value += c * signs[0] * signs[1] * signs[2]
            assert value % 8 == 2
        images = set()
        for p in product(local, repeat=3):
            relabeled = [tuple('3' if ch == '3' else p[i][int(ch)] for i, ch in enumerate(x))
                         for x in sites]
            for permutation in boards:
                image = tuple(sorted(''.join(x[i] for i in permutation) for x in relabeled))
                images.add(image)
        assert min(images) == tuple(sites) and len(images) == entry['orbit_size']
        assert len(images) * entry['stabilizer_size'] == 1296
        assert all_images.isdisjoint(images)
        all_images.update(images)
    assert len(data) == 14 and len(all_images) == 2304
    assert sum('333' in x for x in all_images) == 288
    print('Independent audit: 14 disjoint orbits, 2304 supports, 288 containing the all-triple-negative site.')


if __name__ == '__main__':
    main()
