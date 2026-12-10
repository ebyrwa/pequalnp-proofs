"""Construct four-row factorizations of binary orthogonal matrices."""
from itertools import combinations
from random import Random


def switch(rows, indices):
    a, b, c, d = indices
    assert len(set(indices)) == 4
    update = rows[a] ^ rows[b] ^ rows[c] ^ rows[d]
    for i in indices:
        rows[i] ^= update


def orthogonal(rows):
    return all((x & y).bit_count() % 2 == (i == j)
               for i, x in enumerate(rows) for j, y in enumerate(rows))


def sparse_zero(rows, start, k):
    """Find an odd vector on at most k+1 rows, orthogonal to the k columns."""
    pivots = {}
    top = 1 << k
    for i in range(start, len(rows)):
        value = top | ((rows[i] >> start) & (top - 1))
        support = 1 << i
        while value:
            p = value.bit_length() - 1
            if p not in pivots:
                pivots[p] = (value, support)
                break
            lead, mask = pivots[p]
            value ^= lead
            support ^= mask
    value, support = top, 0
    while value:
        lead, mask = pivots[value.bit_length() - 1]
        value ^= lead
        support ^= mask
    assert support.bit_count() % 2 and support.bit_count() <= k + 1
    return support


def unit(rows, start, end, column, stats):
    support = [i for i in range(start, end) if (rows[i] >> column) & 1]
    assert len(support) % 2 == 1
    zeros = [i for i in range(start, end) if not (rows[i] >> column) & 1]
    while len(support) > 1:
        a, b, c = (support.pop() for _ in range(3))
        d = zeros.pop()
        switch(rows, (a, b, c, d))
        zeros.extend((a, b, c))
        support.append(d)
        stats["unit"] += 1
    j = support[0]
    rows[start], rows[j] = rows[j], rows[start]
    assert rows[start] == (1 << column)


def reduce_block(rows, start, k, stats):
    end = len(rows)
    support = sparse_zero(rows, start, k)
    while support.bit_count() > 1:
        selected = [i for i in range(start, end) if (support >> i) & 1][:3]
        selected.append(next(i for i in range(start, end) if not (support >> i) & 1))
        switch(rows, selected)
        support ^= sum(1 << i for i in selected)
        stats["preparation"] += 1

    mask = (1 << k) - 1
    def pattern(row):
        return (row >> start) & mask

    assert pattern(rows[support.bit_length() - 1]) == 0
    groups = {}
    for i in range(start, end):
        groups.setdefault(pattern(rows[i]), []).append(i)
    zeros = groups.pop(0)
    for value, bucket in groups.items():
        while len(bucket) >= 3:
            a, b, c = (bucket.pop() for _ in range(3))
            d = zeros.pop()
            switch(rows, (a, b, c, d))
            assert pattern(rows[d]) == value
            zeros.extend((a, b, c))
            bucket.append(d)
            stats["compression"] += 1
    rows[start:] = sorted(rows[start:], key=lambda x: not bool(pattern(x)))
    active = sum(bool(pattern(row)) for row in rows[start:])
    assert active <= 2 * mask and start + active + k <= end
    for j in range(k):
        unit(rows, start+j, start+active+j+1, start+j, stats)


def factor(rows):
    m = len(rows)
    k = max(1, (m.bit_length()-1) // 2)
    stats = dict(preparation=0, compression=0, unit=0)
    assert orthogonal(rows)
    start = 0
    while m - start > 2**(k+1) + k:
        reduce_block(rows, start, k, stats)
        start += k
    for i in range(start, m):
        unit(rows, i, m, i, stats)
    assert rows == [1 << i for i in range(m)]
    return stats


def main():
    rng = Random(41593)
    for m in (4, 6, 8, 10, 16, 30, 32, 48, 64, 128, 256):
        rows = [1 << i for i in range(m)]
        rng.shuffle(rows)
        for _ in range(4*m*m.bit_length()):
            switch(rows, rng.sample(range(m), 4))
        stats = factor(rows)
        if m >= 16:
            assert stats["compression"] > 0
        print(m, "coordinates:", stats)
    for chosen in combinations(range(6), 4):
        rows = [1 << i for i in range(6)]
        switch(rows, chosen)
        factor(rows)
    print("Every factorization reduced its input to the exact identity.")


if __name__ == '__main__':
    main()
