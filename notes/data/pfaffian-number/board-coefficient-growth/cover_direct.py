"""Independent integer covering audit. Python 3.10+, no dependencies."""
from functools import cache
from itertools import combinations, permutations


def design():
    # Construct columns from actual edge signs and determinant permutation signs.
    perms = list(permutations(range(3)))
    signs = [(-1) ** sum(a > b for a, b in combinations(p, 2)) for p in perms]
    columns = set()
    for mask in range(512):
        col = [s * (-1) ** sum((mask >> (3*i+j)) & 1 for i, j in enumerate(p))
               for s, p in zip(signs, perms)]
        columns.add(tuple(v*col[0] for v in col))
    assert len(columns) == 16
    cuts = list(combinations(range(6), 2)) + [()]
    columns = sorted(columns)
    rows = [tuple(j for j, c in enumerate(columns)
                  if sum(v*(-1 if i in cut else 1) for i, v in enumerate(c)))
            for cut in cuts]
    inc = [tuple(i for i, row in enumerate(rows) if j in row) for j in range(16)]
    assert all(len(s) == 6 for s in rows + inc)
    assert all(len(set(a) & set(b)) == 2 for a, b in combinations(inc, 2))
    return rows, inc


ROWS, INC = design()


def witness(a, b, k):
    demand = (a,)*15 + (b,)
    # A^T A = 4I + 2J.  Each individual multiplicity, even a signed integer
    # multiplicity, is therefore bounded below at fixed total k.
    base = [(sum(demand[i] for i in inc)-2*k+3)//4 for inc in INC]
    n = k - sum(base)
    short = tuple(max(0, q - sum(base[j] for j in row)) for q, row in zip(demand, ROWS))

    @cache
    def solve(left, need):
        if left < 0 or max(need) > left or sum(need) > 6*left:
            return None
        if max(need) == 0:
            return (0,)*left
        # At least one unused increment must hit this deficient row. Try each
        # of its labels. No branch on an unneeded label is necessary.
        row = ROWS[max(range(16), key=need.__getitem__)]
        forced = [i for i, v in enumerate(need) if v == left]
        for j in sorted(row, key=lambda j: -sum(need[i] for i in INC[j])):
            if not all(i in INC[j] for i in forced):
                continue
            nxt = list(need)
            for i in INC[j]:
                nxt[i] = max(0, nxt[i]-1)
            tail = solve(left-1, tuple(nxt))
            if tail is not None:
                return (j,) + tail
        return None

    choices = solve(n, short)
    if choices is None:
        return None
    x = [c + choices.count(j) for j, c in enumerate(base)]
    assert sum(x) == k and all(sum(x[j] for j in row) >= q for row, q in zip(ROWS, demand))
    return x


def optimum(a, b):
    k = (15*a+b+5)//6
    while True:
        x = witness(a, b, k)
        if x is not None:
            return k, x
        k += 1


if __name__ == '__main__':
    expected = [[0,1,2,2,2,2],[4,4,4,4,5,5],[6]*6,[9,10,10,10,10,10]]
    for a in range(4):
        result = [optimum(a, b)[0] for b in range(6)]
        assert result == expected[a]
        print('Ordinary demand', a, 'exceptional demands 0 through 5:', result)
    for a, b in [(41,41),(109,70),(111,109),(111,111),
                 (286,180),(286,182),(298,286),(298,298),
                 (180,0),(182,0),(456,0),(746,450),
                 (746,456),(794,746),(796,794),(796,796)]:
        k, x = optimum(a,b)
        print(f'Demands ({a}, {b}): {k}; least multiplicity {min(x)}')
