"""Exact finite checks for the modulo-sixteen theorem. Uses Python 3.10+."""

from itertools import combinations, permutations, product


def matching_signs():
    """Build the normalized six-sign words from all 512 edge signings."""
    matches = list(permutations(range(3)))
    words = set()
    for signing in range(1 << 9):
        word = []
        for perm in matches:
            inversions = sum(perm[i] > perm[j] for i, j in combinations(range(3), 2))
            flipped = sum((signing >> (3 * i + j)) & 1 for i, j in enumerate(perm))
            word.append((inversions + flipped) % 2)
        words.add(tuple(bit ^ word[0] for bit in word))
    assert len(words) == 16
    assert all(word[0] == 0 and sum(word) % 2 == 1 for word in words)
    return words


def cube_check():
    """Check the alternating cubic on affine-linear functions on F₂³."""
    one = 255
    basis = [sum(1 << v for v in range(8) if (v >> i) & 1) for i in range(3)]
    linear = {0}
    for coordinate in basis:
        linear |= {mask ^ coordinate for mask in linear}
    affine = linear | {mask ^ one for mask in linear}
    assert len(affine) == 16
    for x, y in product(affine, repeat=2):
        assert (x & y).bit_count() % 2 == 0
    for x, y, z in product(linear, repeat=3):
        triple = (x & y & z).bit_count() % 2
        independent = len({0, x, y, z, x ^ y, x ^ z, y ^ z, x ^ y ^ z}) == 8
        assert triple == independent
        assert ((x ^ one) & y & z).bit_count() % 2 == triple


def check_formula(n, words, full=False):
    terms = 2 * n + 2
    one = (1 << terms) - 1
    plus = (1 << (n + 2)) - 1

    def signed_weight(mask):
        return 2 * (mask & plus).bit_count() - mask.bit_count()

    def zero_lift(mask):
        assert mask.bit_count() % 2 == 0
        return mask ^ one if (signed_weight(mask) // 2) % 2 else mask

    prefix = 0
    boards = []
    for i in range(n):
        pair = 3 << (2 * i)
        dual = prefix ^ (1 << (2 * i + 1)) ^ (1 << (2 * n))
        x = zero_lift(pair)
        y = zero_lift(dual)
        masks = (0, x, y, x ^ y ^ one, 0, 0)
        assert all(signed_weight(b) % 4 == 0 for b in masks)
        assert all(tuple((b >> j) & 1 for b in masks) in words for j in range(terms))
        for previous in boards:
            assert all(signed_weight(a & b) % 2 == 0 for a in masks for b in previous)
        boards.append(masks)
        prefix ^= pair

    assert 2 * signed_weight(one) == 4
    if full:
        for choices in product(*boards):
            negative = 0
            for b in choices:
                negative ^= b
            assert (2 * signed_weight(one) - 4 * signed_weight(negative)) % 16 == 4


if __name__ == '__main__':
    admissible = matching_signs()
    cube_check()
    print('Verified the 16 admissible normalized labels and the alternating cubic on F2^3.')
    for size in range(1, 41):
        check_formula(size, admissible, full=(size <= 6))
    print('Verified every matching tuple through six boards and the construction conditions through forty.')
