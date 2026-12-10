"""Finite checks of the matching construction and the two-slot obstruction."""

from itertools import combinations, combinations_with_replacement, permutations, product


def normalized_signings():
    matchings = list(permutations(range(3)))
    labels = set()
    for edges in range(512):
        signs = []
        for perm in matchings:
            parity = sum(perm[i] > perm[j] for i, j in combinations(range(3), 2))
            parity += sum((edges >> (3 * i + j)) & 1 for i, j in enumerate(perm))
            signs.append(parity % 2)
        labels.add(tuple(bit ^ signs[0] for bit in signs))
    assert len(labels) == 16
    return labels


def check_witness(n, labels):
    terms = 2 * n + 2
    one = (1 << terms) - 1
    plus = (1 << (n + 2)) - 1

    def weight(mask):
        return 2 * (mask & plus).bit_count() - mask.bit_count()

    def lift(mask):
        return mask ^ one if (weight(mask) // 2) % 2 else mask

    boards = []
    prefix = 0
    for i in range(n):
        pair = 3 << (2 * i)
        dual = prefix ^ (1 << (2 * i + 1)) ^ (1 << (2 * n))
        x, y = lift(pair), lift(dual)
        masks = (0, x, y, x ^ y ^ one, 0, 0)
        for j in range(terms):
            assert tuple((mask >> j) & 1 for mask in masks) in labels
        boards.append(masks)
        prefix ^= pair

    for choices in product(*boards):
        negative = 0
        for mask in choices:
            negative ^= mask
        coefficient = weight(one) - 2 * weight(negative)
        assert coefficient % 8 == 2
        for height in range(3, 11):
            assert (coefficient * (1 << (height - 3))) % (1 << height) == 1 << (height - 2)
        # In Z/8 × Z/2, (2,1) has order four and lies outside 2R.
        correction_sign = -1 if negative & 1 else 1
        assert (coefficient % 8, correction_sign % 2) == (2, 1)


def span(masks):
    values = {0}
    for mask in masks:
        values |= {v ^ mask for v in values}
    return values


def check_family(boards, one):
    possible = {0}
    for masks in boards:
        # Each tuple can use zero, so one mask alone is also a legal difference.
        differences = {x ^ y for x in masks for y in masks}
        possible = {x ^ y for x in possible for y in differences}
    if one not in possible:
        dimension = len(span(x for masks in boards for x in masks)).bit_length() - 1
        assert dimension >= 2 * len(boards) + 1


def check_obstruction():
    checked = 0
    for dimension in range(1, 4):
        one = (1 << dimension) - 1
        families = []
        for size in range(1, one + 1):
            for subset in combinations(range(1, one + 1), size):
                if one in span(subset):
                    families.append((0, *subset))
        for size in (1, 2):
            for family in combinations_with_replacement(families, size):
                check_family(family, one)
                checked += 1
    for dimension in (4, 5):
        one = (1 << dimension) - 1
        triples = [(0, a, b, c) for a, b, c in combinations(range(1, one), 3)
                   if a ^ b ^ c == one]
        for family in combinations_with_replacement(triples, 2):
            check_family(family, one)
            checked += 1
    return checked


if __name__ == '__main__':
    admissible = normalized_signings()
    for size in range(1, 6):
        check_witness(size, admissible)
    print('Verified construction through five boards, binary heights 3–10, and Z/8 × Z/2.')
    print(f'Checked the two-slot rank bound on {check_obstruction()} small mask families.')
