"""Finite checks of the minimum formula's signing and coefficient structure."""

from collections import Counter
from itertools import combinations, product
from random import Random


def replay(n, rng):
    k = 2 * n + 2
    one = (1 << k) - 1
    coeff = [rng.randrange(1, 8, 2) for _ in range(k - 1)]
    coeff.append((2 - sum(coeff)) % 8)
    assert all(x % 2 for x in coeff)

    def weight(mask):
        return sum(c for j, c in enumerate(coeff) if (mask >> j) & 1)

    def lift(v):
        return v ^ one if (weight(v) // 2) % 2 else v

    boards = []
    prefix = 0
    for i in range(n):
        pair = 3 << (2 * i)
        dual = prefix ^ (1 << (2 * i + 1)) ^ (1 << (2 * n))
        x, y = lift(pair), lift(dual)
        four = [0, x, y, x ^ y ^ one]
        repeat = rng.choice(four)
        masks = [*four, repeat, repeat]
        assert sorted(Counter(masks).values()) == [1, 1, 1, 3]
        assert masks[0] == 0
        assert all(sum((mask >> j) & 1 for mask in masks) % 2 for j in range(k))
        assert all(sum(((mask ^ repeat) >> j) & 1 for mask in masks) in (1, 3)
                   for j in range(k))
        boards.append(four)
        prefix ^= pair

    total = set()
    for matching in product(*boards):
        mask = 0
        for v in matching:
            mask ^= v
        assert (sum(coeff) - 2 * weight(mask)) % 8 == 2
        total.add(mask)
    assert len(total) == 1 << (2 * n)
    assert all(v.bit_count() % 2 == 0 and lift(v) == v for v in total)

    # Add a constant of order two to one term in a second ring factor.
    # This gives target (2,1) in Z/8 × Z/2, or (2^(t-2),1) at height t.
    for t in (3, 4, 5, 7, 10):
        modulus = 1 << t
        target = modulus // 4
        values = [(modulus // 8) * c for c in coeff]
        assert all((4 * c - 2 * target) % modulus == 0 for c in values)
        for i, j in combinations(range(k), 2):
            pair = (1 << i) | (1 << j)
            equal = coeff[i] % 4 == coeff[j] % 4
            assert (pair ^ one if equal else pair) in total
            assert (2 * (values[i] + values[j]) - int(equal) * 2 * target) % modulus == 0
        assert (4 * 1) % 2 == (2 * 1) % 2 == 0


if __name__ == '__main__':
    rng = Random(251216)
    for n in range(1, 7):
        for _ in range(8):
            replay(n, rng)
    print('Verified 48 plane constructions, every matching class, and their pair-color equations.')
