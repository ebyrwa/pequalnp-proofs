"""Enumerate all three-board minimum supports with three fixed repeated matchings."""

from collections import Counter, deque
from itertools import combinations, product
from pathlib import Path
import json


def dot(a, b):
    return (a & b).bit_count() % 2


def plane_decompositions():
    # Represent E/<11111111> by the representative with top bit zero.
    vectors = [v for v in range(1, 128) if v.bit_count() % 2 == 0]
    planes = sorted({tuple(sorted((a, b, a ^ b))) for a, b in combinations(vectors, 2) if dot(a, b)})
    orthogonal = []
    for i, a in enumerate(planes):
        orthogonal.append({j for j, b in enumerate(planes) if j > i and
                           all(dot(x, y) == 0 for x in a[:2] for y in b[:2])})
    decompositions = [(planes[i], planes[j], planes[k]) for i, later in enumerate(orthogonal)
                      for j in later for k in later & orthogonal[j]]
    assert len(planes) == 336 and len(decompositions) == 1120
    return decompositions


def site(triple):
    a, b, c = triple
    return 16 * a + 4 * b + c


def digits(v):
    return (v // 16, v // 4 % 4, v % 4)


def actions():
    # On each board permute labels 0,1,2 (the singleton negatives). Label 3 is fixed.
    permutations = []
    for axis in range(3):
        for first in (0, 1):
            table = []
            for v in range(64):
                d = list(digits(v))
                if d[axis] in (first, first + 1):
                    d[axis] = 2 * first + 1 - d[axis]
                table.append(site(d))
            permutations.append(table)
    for first in (0, 1):
        table = []
        for v in range(64):
            d = list(digits(v))
            d[first], d[first + 1] = d[first + 1], d[first]
            table.append(site(d))
        permutations.append(table)
    return permutations


def construct(decomposition, minus):
    all_ones = 255
    negative = (1 << minus) - 1

    def lift(v):
        weight = v.bit_count() - 2 * (v & negative).bit_count()
        return v ^ all_ones if (weight // 2) % 2 else v

    axes = []
    for plane in decomposition:
        masks = tuple(lift(v) for v in plane)
        axis = []
        for j in range(8):
            word = sum(((v >> j) & 1) << i for i, v in enumerate(masks))
            axis.append({1: 0, 2: 1, 4: 2, 7: 3}[word])
        axes.append(axis)
    coefficients = [(-1 if j < minus else 1) % 8 for j in range(8)]
    coefficients[0] = (coefficients[0] + 2 - sum(coefficients)) % 8
    witness = sorted(zip((site(d) for d in zip(*axes)), coefficients))
    key = tuple(v for v, _ in witness)
    assert len(set(key)) == 8 and all(c % 2 for _, c in witness)
    return key, tuple(c for _, c in witness)


def orbit(seed, coeffs, maps):
    known = {seed: coeffs}
    queue = deque([seed])
    while queue:
        key = queue.popleft()
        for op in maps:
            transformed = sorted((op[v], c) for v, c in zip(key, known[key]))
            new = tuple(v for v, _ in transformed)
            if new not in known:
                known[new] = tuple(c for _, c in transformed)
                queue.append(new)
    return known


def sign_tables():
    # Four distinct matching rows: reference (=three repeated rows), then three active rows.
    tables = []
    for match in product(range(4), repeat=3):
        table = []
        for label in range(64):
            odd = sum(row != 0 and (local == 3 or local == row - 1)
                      for row, local in zip(match, digits(label)))
            table.append(-1 if odd % 2 else 1)
        tables.append(table)
    return tables


def payload():
    decompositions = plane_decompositions()
    maps = actions()
    tables = sign_tables()
    seen = set()
    records = []
    for minus in (1, 3):
        for decomposition in decompositions:
            key, coefficients = construct(decomposition, minus)
            if key in seen:
                continue
            images = orbit(key, coefficients, maps)
            assert seen.isdisjoint(images)
            for support, weights in images.items():
                assert all(sum(c * row[j] for j, c in zip(support, weights)) % 8 == 2 for row in tables)
            seen.update(images)
            rep = min(images)
            records.append({'sites': [''.join(map(str, digits(v))) for v in rep],
                            'coefficients': list(images[rep]), 'orbit_size': len(images),
                            'stabilizer_size': 1296 // len(images)})
    assert len(seen) == 2304 and all(1296 % r['orbit_size'] == 0 for r in records)
    records.sort(key=lambda r: r['sites'])
    return records


if __name__ == '__main__':
    records = payload()
    certificate = Path(__file__).with_name('representatives.json')
    data = json.dumps(records, indent=2) + '\n'
    import sys
    if '--write' in sys.argv:
        certificate.write_text(data, encoding='utf-8')
    else:
        supplied = json.loads(certificate.read_text(encoding='utf-8'))
        assert supplied == records
    print(f'2304 checked supports in {len(records)} orbits; group order 1296.')
    print('Orbit-size counts:', sorted(Counter(r['orbit_size'] for r in records).items()))
