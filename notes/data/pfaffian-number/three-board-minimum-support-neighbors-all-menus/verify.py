"""Count three-board neighbors across all signed matching menus. Uses Python 3.10+."""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
import json
import sys


HERE = Path(__file__).resolve().parent
COORDS = [(i // 16, i // 4 % 4, i % 4) for i in range(64)]


def menu_words():
    # A negative mask with bit zero set is normalized by changing every sign.
    masks = [u for u in range(64) if not u & 1 and u.bit_count() % 2 == 1]
    def normalized(word):
        return masks.index(word ^ 63 if word & 1 else word)
    all_menus = []
    for repeated in combinations(range(6), 3):
        singletons = [1 << i for i in range(6) if i not in repeated]
        all_menus.append(tuple(normalized(s) for s in [*singletons, sum(singletons)]))
    assert len(set(all_menus)) == 20
    return all_menus


def fixed_menu_supports(representatives):
    maps = list(permutations(range(3)))
    entries = []
    for class_id, record in enumerate(representatives):
        initial = [tuple(map(int, site)) for site in record['sites']]
        images = set()
        for axes in maps:
            for locals_ in product(maps, repeat=3):
                sites = []
                for point in initial:
                    x = [3 if value == 3 else locals_[j][value] for j, value in enumerate(point)]
                    sites.append(16*x[axes[0]] + 4*x[axes[1]] + x[axes[2]])
                images.add(tuple(sorted(sites)))
        assert len(images) == record['orbit_size']
        entries.extend((s, class_id) for s in sorted(images))
    assert len(entries) == len({s for s, _ in entries}) == 2304
    return entries


def run():
    reps = json.loads((HERE / 'representatives.json').read_text(encoding='utf-8'))
    entries = fixed_menu_supports(reps)
    menus = menu_words()
    inverse = [{word: value for value, word in enumerate(menu)} for menu in menus]
    subindex = defaultdict(list)
    for index, (key, _) in enumerate(entries):
        for four in combinations(key, 4):
            subindex[four].append(index)

    @cache
    def compatible(labels):
        return [i for i, inv in enumerate(inverse) if all(x in inv for x in labels)]

    @cache
    def decode(m0, m1, m2):
        return tuple(256*menus[m0][a]+16*menus[m1][b]+menus[m2][c] for a,b,c in COORDS)

    counts = []
    for r, rep in enumerate(reps):
        source_local = [16*int(v[0]) + 4*int(v[1]) + int(v[2]) for v in rep['sites']]
        source = tuple(sorted(decode(0, 0, 0)[x] for x in source_local))
        srcset = set(source)
        neighbors = {}
        hits = Counter()
        for four in combinations(source, 4):
            physical = [(x // 256, x // 16 % 16, x % 16) for x in four]
            menu_options = [compatible(tuple(sorted({p[i] for p in physical}))) for i in range(3)]
            for m0, m1, m2 in product(*menu_options):
                key = tuple(sorted(16*inverse[m0][a]+4*inverse[m1][b]+inverse[m2][c]
                                   for a,b,c in physical))
                conversion = decode(m0, m1, m2)
                for index in subindex.get(key, ()):
                    sites, target = entries[index]
                    transformed = tuple(sorted(conversion[x] for x in sites))
                    intersection = len(srcset.intersection(transformed))
                    assert 4 <= intersection <= 8
                    identity = (8 - intersection, target, (m0, m1, m2))
                    assert neighbors.setdefault(transformed, identity) == identity
                    hits[transformed] += 1
        assert neighbors.pop(source) == (0, r, (0, 0, 0))
        assert hits.pop(source) == 70
        by_class = [[0]*len(reps) for _ in range(4)]
        same_menu = [0]*4
        for candidate, (distance, target, menu) in neighbors.items():
            assert hits[candidate] == comb(8 - distance, 4)
            by_class[distance - 1][target] += 1
            if menu == (0, 0, 0):
                same_menu[distance - 1] += 1
        assert same_menu == [0, 0, 0, 70]
        counts.append({'class': r + 1, 'orbit_size_per_menu': rep['orbit_size'],
                       'new_site_counts': [sum(row) for row in by_class],
                       'degree': len(neighbors), 'by_new_sites_and_target_class': by_class})
    for i, a in enumerate(counts):
        for j, b in enumerate(counts):
            for d in range(4):
                assert (a['orbit_size_per_menu'] * a['by_new_sites_and_target_class'][d][j] ==
                        b['orbit_size_per_menu'] * b['by_new_sites_and_target_class'][d][i])
    return counts


if __name__ == '__main__':
    rows = run()
    f = HERE / 'neighbors.json'
    if '--write' in sys.argv:
        f.write_text(json.dumps(rows, indent=2) + '\n', encoding='utf-8')
    else:
        assert json.loads(f.read_text(encoding='utf-8')) == rows
    for row in rows:
        print(row['class'], *row['new_site_counts'], row['degree'])
    print('All 784 directed symmetry tests pass; every four-subset multiplicity is correct.')
