"""Direct finite checks of shortest formula and support counts. Python 3.10+."""

from collections import Counter
from functools import cache
from itertools import combinations, permutations, product
from math import factorial, prod


def order_sp(n):
    return (1 << (n * n)) * prod(4 ** i - 1 for i in range(1, n + 1))


def count(n, torsion=2, divisible_torsion=2):
    k = 2 * n + 2
    numerator = (divisible_torsion // 2) * (2 * torsion) ** (k - 1) * 20 ** n * order_sp(n)
    result, remainder = divmod(numerator, factorial(k))
    assert not remainder
    return result


def direct_one_board():
    matchings = list(permutations(range(3)))
    labels = set()
    for edges in range(512):
        signs = []
        for p in matchings:
            parity = sum(p[i] > p[j] for i, j in combinations(range(3), 2))
            parity += sum((edges >> (3 * i + j)) & 1 for i, j in enumerate(p))
            signs.append(1 if parity % 2 == 0 else -1)
        labels.add(tuple(s * signs[0] for s in signs))
    assert len(labels) == 16

    # Allow all nonzero coefficients; the lower-bound statement is not needed here.
    distributions = Counter()
    vectors = [(*prefix, (2 - sum(prefix)) % 8) for prefix in product(range(1, 8), repeat=3)
               if (2 - sum(prefix)) % 8]
    for support in combinations(sorted(labels), 4):
        columns = [tuple(signs[i] for signs in support) for i in range(1, 6)]
        hits = 0
        for c in vectors:
            if all(sum(a * b for a, b in zip(c, row)) % 8 == 2 for row in columns):
                hits += 1
                assert all(x % 2 == 1 for x in c)
        if hits:
            distributions[hits] += 1
    assert distributions == {16: 20}
    return sum(k * v for k, v in distributions.items())


def ordered_planes(n):
    even_bit_positions = sum(1 << (2 * i) for i in range(n))

    def pair(x, y):
        switched = ((x & even_bit_positions) << 1) | ((x >> 1) & even_bit_positions)
        return (switched & y).bit_count() % 2

    @cache
    def rec(space):
        if len(space) == 1:
            return 1
        planes = {tuple(sorted((x, y, x ^ y))) for x, y in combinations(space, 2) if pair(x, y)}
        total = 0
        for x, y, _ in planes:
            complement = tuple(z for z in space if not pair(x, z) and not pair(y, z))
            total += rec(complement)
        return total

    return rec(tuple(range(1 << (2 * n))))


def finite_ring_coefficients(moduli, target):
    """Count one-board coefficient vectors admitted by the arbitrary-ring equations."""
    ring = list(product(*(range(m) for m in moduli)))
    twice = {x: tuple(2 * a % m for a, m in zip(x, moduli)) for x in ring}
    negative = {x: tuple(-a % m for a, m in zip(x, moduli)) for x in ring}
    zero = tuple(0 for _ in moduli)
    torsion = sum(y == zero for y in twice.values())
    divisible_torsion = sum(twice[y] == zero for y in set(twice.values()))
    hits = 0
    for first in product(ring, repeat=3):
        d = twice[first[0]]
        if twice[d] != twice[target]:
            continue
        last = tuple((t - a - b - c) % m for t, a, b, c, m in zip(target, *first, moduli))
        if all(twice[v] in (d, negative[d]) for v in (*first[1:], last)):
            hits += 1
    assert hits == divisible_torsion // 2 * (2 * torsion) ** 3
    return count(1, torsion, divisible_torsion)


if __name__ == '__main__':
    assert direct_one_board() == count(1) == 320
    print('Direct one-board matching equations: 20 supports, each with 16 assignments, 320 formulas.')
    for n in (1, 2, 3):
        assert ordered_planes(n) == order_sp(n) // (6 ** n)
    assert [count(n) for n in range(1, 6)] == [
        320, 409600, 4718592000, 547608330240000, 695331153405542400000]
    assert count(2) // 64 == 6400
    assert finite_ring_coefficients((8, 2), (2, 1)) == 2560
    assert finite_ring_coefficients((8, 4), (2, 0)) == 5120
    print('Verified all plane decompositions through three boards and two noncyclic-ring counts.')
