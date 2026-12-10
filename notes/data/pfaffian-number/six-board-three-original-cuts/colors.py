"""Reconstruct the three colors and independently solve each marked extension."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from edge_masks import matching_vector, ROOT

def signs(records):
    initial = sum((c < 0) << i for i, (c, _) in enumerate(records))
    negative = [[sum((v[a][j] < 0) << i for i, (_, v) in enumerate(records))
                 for j in range(6)] for a in range(5)]
    return initial, negative

def negset(state, coordinates):
    neg, axes = state
    for row, j in zip(axes, coordinates):
        neg ^= row[j]
    return neg

def add(a, b):
    p, n = a
    q, m = b
    za, zb = ~(p|n), ~(q|m)
    return (za&q)|(zb&p)|(n&m), (za&m)|(zb&n)|(p&q)

def check(path):
    common, exclusive, colors = [], [], [0, 0, 0]
    child_size = [0, 0, 0]
    for s in path.read_text().splitlines():
        if not s or s.startswith("#"):
            continue
        row = [matching_vector(int(x)) for x in s.split()]
        local = row[0]
        coeff = 1 if sum(local[:3]) > 0 else -1
        local = tuple(coeff*x for x in local)
        record = (coeff, row[1:])
        if local[:3] == (1,1,1):
            assert local[3:] == (-1,-1,-1)
            common.append(record)
        else:
            assert local[:3].count(1) == 2 and local[3:].count(1) == 1
            child_size[local[:3].index(-1)] += 1
            colors[local[3:].index(1)] |= 1 << len(exclusive)
            exclusive.append(record)
    assert len(common) == 46 and len(exclusive) == 414 and child_size == [138]*3
    K, Q = signs(common), signs(exclusive)
    n = len(exclusive)
    allbits = (1 << n)-1
    pivots = {}
    for coords in product(range(6), repeat=5):
        minus = negset(Q, coords)
        kvalue = len(common)-2*negset(K, coords).bit_count()
        rhs = (2*(1+kvalue)) % 3
        plus = allbits ^ minus
        plus |= (rhs == 1) << n
        minus |= (rhs == 2) << n
        while (columns := (plus|minus)&allbits):
            bit = columns & -columns
            if minus & bit:
                plus, minus = minus, plus
            if bit not in pivots:
                pivots[bit] = (plus, minus)
                break
            a, b = pivots[bit]
            plus, minus = add((plus,minus), (b,a))
        else:
            assert (plus, minus) == (0,0)
    free = [1<<i for i in range(n) if 1<<i not in pivots]
    assert len(pivots) == 410 and len(free) == 4
    good = []
    for vals in product(range(3), repeat=4):
        x = sum(k for k,v in zip(free,vals) if v == 1)
        y = sum(k for k,v in zip(free,vals) if v == 2)
        for bit in sorted(pivots, reverse=True):
            p,m = pivots[bit]
            rhs = int(bool(p & (1<<n))) - int(bool(m & (1<<n)))
            dot = (p&x).bit_count() + (m&y).bit_count() - (p&y).bit_count() - (m&x).bit_count()
            z = (rhs-dot) % 3
            if z == 1:
                x |= bit
            elif z == 2:
                y |= bit
        if y == 0:
            good.append(x)
    assert sorted(good) == sorted(colors) and all(g.bit_count() == 138 for g in good)
    print(f"{path.name}: recovered the common 46 sites; rank 410 on 414 exclusive sites; exactly three binary color solutions, each of size 138.")

if __name__ == "__main__":
    for label in (1,45):
        check(ROOT/f"six460-triangle-{label}.txt")

