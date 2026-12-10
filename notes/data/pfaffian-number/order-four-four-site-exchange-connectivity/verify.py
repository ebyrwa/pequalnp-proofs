"""Generate the graph of minimum supports under four-site exchanges."""
from collections import Counter, deque
from itertools import combinations
from math import comb, factorial, prod


def check_support(points, n):
    rows = [sum(((p >> i) & 1) << j for j, p in enumerate(points)) for i in range(2*n)]
    assert all(x.bit_count() % 2 == 0 for x in rows)
    assert all((x & y).bit_count() % 2 == ((i ^ 1) == j)
               for i, x in enumerate(rows) for j, y in enumerate(rows))


def neighbors(points):
    current = frozenset(points)
    for four in combinations(points, 4):
        a, b, c, d = four
        direction = a ^ b ^ c ^ d
        added = frozenset(p ^ direction for p in four)
        assert len(added) == 4 and current.isdisjoint(added)
        yield tuple(sorted((current - set(four)) | added))


def check_bridges(points, n, bridge_types):
    # A change to one repeated coordinate can involve any of the three masks.
    for i in range(n):
        projection = [(p >> (2*i)) & 3 for p in points]
        for choice in (1, 2, 3):
            if sum((x & choice).bit_count() % 2 == 0 for x in projection) == 2:
                bridge_types.add((i, choice))


def main():
    # One simplex consists of zero, the other consists of the following
    # symplectic-frame columns, constructed by successive orthogonal pairs.
    for n in (1, 2, 3):
        m = 2*n + 2
        remaining = [1 | (1 << j) for j in range(1, m-1)]
        rows = []
        while remaining:
            x = remaining.pop()
            y = remaining.pop(next(i for i, z in enumerate(remaining)
                                   if (x & z).bit_count() % 2))
            rows.extend([x, y])
            remaining = [z ^ (x if (z & y).bit_count() % 2 else 0)
                         ^ (y if (z & x).bit_count() % 2 else 0) for z in remaining]
        start = tuple(sorted(sum(((r >> j) & 1) << i for i, r in enumerate(rows))
                             for j in range(m)))
        distance = {start: 0}
        queue = deque([start])
        bridges = set()
        while queue:
            points = queue.popleft()
            check_support(points, n)
            check_bridges(points, n, bridges)
            if n == 1:
                continue
            adjacent = set(neighbors(points))
            assert len(adjacent) == comb(m, 4)
            for following in adjacent:
                if following not in distance:
                    distance[following] = distance[points] + 1
                    queue.append(following)
        sp = 2**(n*n) * prod(4**j-1 for j in range(1, n+1))
        assert len(distance)*factorial(m) == 2**(m-2)*sp
        assert len(bridges) == 3*n and max(distance.values()) <= n*n
        if n == 2:
            assert all(len(set(p) ^ set(q)) == 8 for p, q in combinations(distance, 2))
        print(n, "board(s), supports by exchange distance:", dict(sorted(Counter(distance.values()).items())))


if __name__ == '__main__':
    main()
