"""Verify shortest supports using their binary symplectic coordinates."""
from collections import deque
from itertools import combinations, product
from math import factorial, prod


def parity(x):
    return x.bit_count() % 2


def rows_from_points(points, n):
    return [sum(((point >> i) & 1) << j for j, point in enumerate(points))
            for i in range(2 * n)]


def support_test(rows):
    return (all(parity(x) == 0 for x in rows)
            and all(parity(x & y) == (i ^ 1 == j)
                    for i, x in enumerate(rows) for j, y in enumerate(rows)))


def simplex_seed(a, b):
    # In each part the coordinate sum is zero. Start from a basis of this space.
    basis = [1 | (1 << j) for j in range(1, a)]
    basis += [(1 | (1 << j)) << a for j in range(1, b)]
    rows = []
    while basis:
        x = basis.pop()
        y = basis.pop(next(i for i, u in enumerate(basis) if parity(x & u)))
        rows.extend((x, y))
        basis = [u ^ (x if parity(u & y) else 0) ^ (y if parity(u & x) else 0)
                 for u in basis]
    assert support_test(rows)
    points = tuple(sorted(sum(((x >> j) & 1) << i for i, x in enumerate(rows))
                          for j in range(a + b)))
    assert len(set(points)) == a + b
    return points


def matching_check(points, n):
    rows = rows_from_points(points, n)
    assert support_test(rows)
    m = len(points)
    ones = (1 << m) - 1
    basis = [ones, *rows]
    # Solve for the low two coefficient bits. The target quadratic value is
    # one on the reference vector and on every coordinate row.
    k = next(k for k in range(1 << m)
             if all((x.bit_count() // 2 + parity(x & k)) % 2 == 1 for x in basis))
    coeff = [1 + 2 * ((k >> j) & 1) for j in range(m)]
    coeff[0] += (2 - sum(coeff)) % 8
    assert all(c % 2 for c in coeff)
    menus = [(0, ones ^ x, ones ^ y, ones ^ x ^ y)
             for x, y in zip(rows[::2], rows[1::2])]
    for local in product(*menus):
        negative = 0
        for mask in local:
            negative ^= mask
        actual = sum(-c if (negative >> j) & 1 else c for j, c in enumerate(coeff))
        assert actual % 8 == 2


def sp_order(n):
    return 2 ** (n * n) * prod(4**j - 1 for j in range(1, n + 1))


def orbit(seed, n):
    size = 1 << (2 * n)
    low = (size - 1) // 3
    moves = []
    for v in range(1, size):
        swap = ((v & low) << 1) | ((v >> 1) & low)
        moves.append([p ^ v if parity(p & swap) else p for p in range(size)])
    reached = {seed}
    queue = deque(reached)
    while queue:
        points = queue.popleft()
        for move in moves:
            following = tuple(sorted(move[p] for p in points))
            if following not in reached:
                reached.add(following)
                queue.append(following)
    return reached


def main():
    for n in range(1, 4):
        m = 2 * n + 2
        total = set()
        for a in range(1, m // 2 + 1, 2):
            b = m - a
            found = orbit(simplex_seed(a, b), n)
            assert len(found) == sp_order(n) // (factorial(a) * factorial(b) * (1 + (a == b)))
            assert total.isdisjoint(found)
            for points in found:
                assert (0 in points) == (a == 1)
                matching_check(points, n)
            total.update(found)
            print(f"{n} board(s), block sizes {a} and {b}: {len(found)} supports")
        assert len(total) * factorial(m) == (1 << (m - 2)) * sp_order(n)
        assert sum(0 in points for points in total) * (1 << (m - 2)) == m * len(total)
        if n == 2:
            brute = {points for points in combinations(range(16), m)
                     if support_test(rows_from_points(points, n))}
            assert brute == total
    print("All matrix, orbit, coefficient and matching checks passed.")


if __name__ == "__main__":
    main()
