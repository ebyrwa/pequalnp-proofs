"""Additional pair-cell conditions for a formula with two mixed boards."""
from itertools import combinations, product
from functools import cache
import numpy as np
from filter182 import A, F, support, single

C = np.flatnonzero(~single)
PAIRS = list(combinations(range(6),2))
Q = np.array([[1 if i in ab else -1 for i in range(6)] for ab in PAIRS])
BLOCKS = Q @ A.T % 3 != 0
SPECIAL = {(18,)*9+(20,), (18,)*8+(19,19)}


def balanced_shape(x):
    return tuple(sorted(int(x[i]) for i in C))


def check_five_point_geometry(kernel, xs):
    p = A[C].T
    circuits = [list(s) for s in combinations(range(10),4) if len(kernel(p[:,s]))]
    for s in combinations(range(10),5):
        k = kernel(p[:,s])
        assert len(k)==0 or (len(k)==1 and np.count_nonzero(k[0])==4)
    for c in circuits:
        absent = BLOCKS[:, C][:,c].sum(1)==0
        twice = BLOCKS[absent][:,C].sum(0)
        assert np.all(twice == np.array([0 if i in c else 2 for i in range(10)]))
    balanced = [x for x in xs if not any(x[single])]
    assert len(balanced) == 12
    assert max(max(x[C]) for x in balanced) == 20
    assert min(sum(x[C][c]) for x in balanced for c in circuits) == 66
    print("All 12 possible balanced margins have degree at most 20 and total at least 66 on each four-label circuit.")


def check_two_mixed(axes, profiles, raw_code, small_margins):
    balanced = [a for a in axes if not a.singles]
    mixed = [a for a in axes if a.singles]
    options = [[x for x in profiles[a] if balanced_shape(x) not in SPECIAL] for a in balanced]
    if not any(options):
        return "uniform"
    # Every choice with a nonuniform balanced board must fail. When a profile
    # represents both kinds, apply the check with that board as the marked one.
    for r, candidates in enumerate(options):
        if not candidates:
            continue
        e = balanced[r]
        for i, d in enumerate(mixed):
            b = mixed[1-i]
            site = e.distance * d.distance
            true_site = min(e.true_distance*d.distance, d.true_distance*e.distance)
            if site > 6 or (site >= 4 and true_site>6 and b.singles<6*site):
                break
        else:
            for x0, y0 in product(profiles[mixed[0]], profiles[mixed[1]]):
                x, y = np.array(x0), np.array(y0)
                lead = []
                for parent, child in ((x,y), (y,x)):
                    ind, k = raw_code(parent)
                    usable = ind[np.any(k,axis=0)]
                    assert len(usable) == 1 and not single[usable[0]]
                    lead.append(usable[0])
                    h = tuple(sorted(child[single]))
                    counts = set((support @ parent)[support[:,usable[0]] != 0])
                    if any(h not in small_margins[n] for n in counts if n in small_margins):
                        break
                else:
                    # The indivisible remaining case has the same profile on
                    # both boards, possibly after independent label permutations.
                    for parent, i in zip((x,y),lead):
                        assert all(parent[single]==3) and sum(parent[single])==18
                        assert parent[i]==20 and all(parent[j]==16 for j in C if j!=i)
                        cuts = BLOCKS[BLOCKS[:,i]]
                        assert len(cuts)==6 and np.all(cuts @ parent==74)
                        assert np.all(cuts[:,single].sum(1)==2)
                        assert np.all(cuts[:,C].sum(0)>0)
    return "rejected"
