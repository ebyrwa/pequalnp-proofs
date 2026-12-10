"""Exact covering numbers for the sixteen determinant cuts (Python 3.10+)."""
from functools import cache
from itertools import combinations, combinations_with_replacement, product


COLS = [(1,) + tail for tail in product((1, -1), repeat=5)
        if tail.count(-1) % 2 == 1]
ROWS = [tuple(-1 if j in edge else 1 for j in range(6))
        for edge in combinations(range(6), 2)] + [(1,) * 6]
A = [tuple(int(sum(u*v for u, v in zip(row, col)) != 0) for col in COLS)
     for row in ROWS]
MASKS = [sum(v << i for i, v in enumerate(row)) for row in A]
SINGLE = A[-1]


def audit_design():
    for i, j in product(range(6), repeat=2):
        assert sum(col[i]*col[j] for col in COLS) == 16*(i == j)
    assert 2*(10*7**47 + 2**128)**2 * 3**192 < 8**192
    for mat in (A, list(zip(*A))):
        for i, row in enumerate(mat):
            assert sum(row) == 6
            for j, other in enumerate(mat):
                assert sum(u*v for u, v in zip(row, other)) == 2 + 4*(i == j)
    for row in A:
        expected = 6 if row == SINGLE else 2
        assert sum(u*v for u, v in zip(row, SINGLE)) == expected


# Each key stores sixteen residues modulo four in two sixteen-bit planes.
def encode(values):
    return (sum((v & 1) << i for i, v in enumerate(values)),
            sum(((v >> 1) & 1) << i for i, v in enumerate(values)))


@cache
def residues(n):
    found = {}
    for parts in combinations_with_replacement(range(16), n):
        low = high = 0
        for part in parts:
            mask = MASKS[part]
            high ^= low & mask
            low ^= mask
        found.setdefault((low, high), parts)
    return found


def slack_witness(total, strong, weak):
    d = (strong,) * 15 + (weak,)
    excess = 6 * total - sum(d)
    if excess < 0:
        return None
    rhs = [2*total - sum(row[i]*demand for row, demand in zip(A, d))
           for i in range(16)]
    goal_low, goal_high = encode(rhs)
    second = residues((excess + 1) // 2)
    for (low, high), first_parts in residues(excess // 2).items():
        # Binary subtraction modulo four. A low-bit borrow toggles the high bit.
        rest = (goal_low ^ low, goal_high ^ high ^ (~goal_low & low))
        tail = second.get(rest)
        if tail is None:
            continue
        parts = first_parts + tail
        counts = [v + parts.count(b) for b, v in enumerate(d)]
        four_x = [sum(w*row[i] for row, w in zip(A, counts)) - 2*total
                  for i in range(16)]
        assert all(v % 4 == 0 for v in four_x)
        x = [v//4 for v in four_x]
        assert sum(x) == total
        assert [sum(u*v for u, v in zip(row, x)) for row in A] == counts
        return x
    return None


@cache
def residue_case(strong, weak):
    total = (15*strong + weak + 5) // 6
    while True:
        x = slack_witness(total, strong, weak)
        if x is not None:
            return total, x
        total += 1


def cover(strong, weak):
    singleton_shift, s = divmod(weak, 6)
    balanced_shift, t = divmod(strong - 2*singleton_shift, 4)
    total, residual = residue_case(t, s)
    x = [v + (singleton_shift if is_single else balanced_shift)
         for v, is_single in zip(residual, SINGLE)]
    assert total + 6*singleton_shift + 10*balanced_shift == sum(x)
    return sum(x), x


if __name__ == "__main__":
    audit_design()
    for t in range(4):
        print("ordinary residue", t, [residue_case(t, s)[0] for s in range(6)])
    for a, b in [(41, 41), (109, 70), (111, 109), (111, 111),
                 (286, 180), (298, 286), (298, 298), (182, 0), (456, 0)]:
        k, x = cover(a, b)
        print(f"demands {a:3} {b:3}    minimum integer sum {k:4}    least entry {min(x)}")
