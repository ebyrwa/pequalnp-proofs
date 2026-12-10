"""Check exact two-site degrees and mask frequencies on small board counts."""
from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import combinations, product
from math import comb


def menus():
    for triple in combinations(range(6), 3):
        singles = sorted(set(range(6)) - set(triple))
        masks = [sum(1 << i for i in singles)] + [1 << i for i in singles]
        yield [x ^ 63 if x & 1 else x for x in masks]


def two_boards():
    supports = []
    predicted = []
    all_menus = list(menus())
    for left,right in product(all_menus,repeat=2):
        for a,b in product(range(4),repeat=2):
            sites = []
            for i,j in product(range(4),repeat=2):
                if (a==i) ^ (b==j):
                    sites.append(64*left[i]+right[j])
            supports.append(tuple(sorted(sites)))
            # On each axis only the singleton-centered case has two masks of weight two.
            predicted.append(6*(int(a!=0)+int(b!=0)))
    assert len(supports) == len(set(supports)) == 6400
    counts = defaultdict(set)
    for i,sites in enumerate(supports):
        for retained in combinations(sites,4):
            counts[retained].add(i)
    histogram = Counter()
    for i,sites in enumerate(supports):
        near = set().union(*(counts[keep] for keep in combinations(sites,4)))
        near.discard(i)
        assert len(near) == predicted[i]
        assert all(len(set(sites).intersection(supports[j])) == 4 for j in near)
        histogram[len(near)] += 1
    print("Two boards, exact degrees and labeled counts:", sorted(histogram.items()))


def three_boards():
    n = 3
    m = 8
    # A symplectic basis for the even space of the first seven positions.
    basis = [1 ^ (1 << j) for j in range(1,7)]
    rows = []
    while basis:
        x = basis.pop()
        y = basis.pop(next(i for i,z in enumerate(basis) if (x & z).bit_count() % 2))
        rows.extend((x,y))
        basis = [z ^ (x if (z & y).bit_count() % 2 else 0)
                 ^ (y if (z & x).bit_count() % 2 else 0) for z in basis]
    start = tuple(sorted(sum(((r >> j) & 1) << i for i,r in enumerate(rows)) for j in range(m)))
    reached = {start}
    queue = deque([start])
    histogram = Counter()
    while queue:
        sites = queue.popleft()
        degree = 0
        for i in range(n):
            vals = [p >> (2*i) & 3 for p in sites]
            for test in (1,2,3):
                if sum((p & test).bit_count() % 2 == 0 for p in vals) == 2:
                    degree += 3
        histogram[degree] += 1
        for four in combinations(sites,4):
            a,b,c,d = four
            direction = a ^ b ^ c ^ d
            new = tuple(sorted((set(sites)-set(four)) | {p ^ direction for p in four}))
            assert len(new) == m
            if new not in reached:
                reached.add(new)
                queue.append(new)
    assert len(reached) == 2304
    assert histogram == {0:234,3:666,6:756,9:324,12:162,15:162}
    mean = Fraction(sum(d*c for d,c in histogram.items()), len(reached))
    assert mean == Fraction(9*n*comb(m,2),2**(m-1)-2)
    print("Three boards, degrees and fixed-menu counts:", sorted(histogram.items()))


if __name__ == '__main__':
    two_boards()
    three_boards()
