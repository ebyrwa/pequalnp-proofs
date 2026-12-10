"""Verify the smallest binary supports without third-party packages."""
from collections import Counter, defaultdict
from itertools import combinations, product
from functools import reduce
from operator import xor

from binary import COLS, PL, V, cuts, margins12, mask, perms, select, supports, u
from check32 import REPS, T, tensor
from match32 import admissible, matrix


def transform_group():
    # An independent ordered basis selected greedily from the signing columns.
    basis = []
    span = {0}
    for i, v in enumerate(V):
        if v not in span:
            basis.append(i)
            span |= {w ^ v for w in span}
    assert len(basis) == 6
    coefficients = list(range(64))
    values = [reduce(xor, (V[basis[j]] for j in range(6) if m >> j & 1), 0)
              for m in coefficients]
    lookup = {v: m for m, v in enumerate(values)}
    relevant = [lookup[v] for v in [*V, u]]
    for p in perms:
        image = [0]
        for j in basis:
            image += [w ^ V[p[j]] for w in image]
        assert [image[k] for k in relevant] == [*(V[j] for j in p), u]
    image_planes = {mask(p[i] for i in select(PL[0])) for p in perms}
    assert image_planes == set(PL)
    print('11520 dictionary symmetries fix the target and act transitively on 80 planes.')


def verify_design():
    assert all(v & 1 for v in V) and len({(v >> 1) & 15 for v in V}) == 16
    assert Counter(m.bit_count() for m in supports) == {6:16, 10:16}
    assert all(sum(m >> i & 1 for m in cuts) == 6 for i in range(16))
    assert all(sum((m >> i) & (m >> j) & 1 for m in cuts) == 2
               for i, j in combinations(range(16), 2))
    assert all((a & b).bit_count() == 2 for a, b in combinations(cuts, 2))


def enumerate_twelve(margin):
    live = {i for i in range(16) if margin[i]}
    tight = [tuple(i for i in select(block) if i in live) for block in cuts
             if sum(margin[i] for i in select(block)) == 4]
    # Every active row is covered for the two actual margin types.
    assert set().union(*map(set, tight)) == live
    extensions = defaultdict(list)
    for p in PL:
        s = p
        while True:
            extensions[s].append(p)
            if not s:
                break
            s = (s - 1) & p
    rows = {}
    outputs = set()

    def visit():
        best = None
        for block in tight:
            fixed = 0
            unknown = []
            for i in block:
                if i in rows:
                    if rows[i] & fixed:
                        return
                    fixed |= rows[i]
                else:
                    unknown.append(i)
            options = extensions[fixed]
            if not options:
                return
            if unknown and (best is None or len(options) < len(best[0])):
                best = options, unknown, fixed
        if best is None:
            value = 0
            for i, m in rows.items():
                for j in select(m):
                    value ^= sum(V[j] << (6*k) for k in range(6) if V[i] >> k & 1)
            if value == 1 << 35:
                outputs.add(tuple(rows.get(i, 0) for i in range(16)))
            return
        options, unknown, fixed = best
        def fill(k, rest):
            if k == len(unknown):
                assert rest == 0
                visit()
                return
            i = unknown[k]
            for indices in combinations(select(rest), margin[i]):
                m = mask(indices)
                rows[i] = m
                fill(k + 1, rest ^ m)
            del rows[i]
        for p in options if rows else [PL[0]]:
            fill(0, p ^ fixed)
    visit()
    return outputs


def two_boards():
    margins, reps = margins12()
    assert len(margins) == 180 and len(reps) == 2
    for x in margins:
        repeated = mask(i for i,n in enumerate(x) if n == 2)
        if repeated:
            through = [c for c in cuts if c & repeated == repeated]
            assert len(through) == 2 and repeated.bit_count() == 2
            assert tuple(sum(c >> j & 1 for c in through) for j in range(16)) == x
        else:
            assert sorted(x) == [0]*4+[1]*12
    for k, x in enumerate(reps):
        sols = enumerate_twelve(x)
        assert len(sols) == [1152, 2304][k]
        squares = 0
        for rows in sols:
            y = tuple(sum(m >> j & 1 for m in rows) for j in range(16))
            assert y in margins
            if max(x) == max(y) == 2:
                doubled = mask(j for j in range(16) if y[j] == 2)
                assert all(rows[i] == doubled for i in range(16) if x[i] == 2)
                squares += 1
        assert squares == [288, 0][k]
        print('Two-board margin', k, 'fixed-plane solutions', len(sols), 'two-sided square cases', squares)
    # The representatives used above need not have a nonempty first row.
    edges = [(i,j) for i,m in enumerate(min(sols)) for j in select(m)]
    print('12-term example', edges)


def matchings():
    all_count = 0
    survivors = set()
    for M in admissible():
        all_count += 1
        if matrix(M):
            survivors.add(tuple(sorted(q for q,_ in M)))
    assert all_count == 16065 and len(survivors) == 105
    reps = []
    while survivors:
        mk = min(survivors)
        reps.append(mk)
        orbit = {tuple(sorted(mask(g[j] for j in select(c)) for c in mk)) for g in perms}
        assert orbit <= survivors
        survivors -= orbit
    assert reps == REPS
    print('Pairings: 16065 cover every cut once, 105 share cut profiles, 2 orbit types.')


def witness(rep):
    for flags in product(range(2), repeat=8):
        edges = []
        for i,m in enumerate(rep):
            labels = select(m)
            for a,b in product(range(2), repeat=2):
                edges.append((labels[a], labels[b], labels[a ^ b ^ flags[i]]))
        if reduce(xor, (T[a][b][c] for a,b,c in edges)) == 1 << 215:
            assert len(set(edges)) == 32
            return flags, edges
    raise AssertionError('No witness')


if __name__ == '__main__':
    verify_design()
    transform_group()
    two_boards()
    matchings()
    for k, rep in enumerate(REPS):
        flags, edges = witness(rep)
        print('32-term example, local type', k, 'cube parity bits', flags)
    print('PASS')

