"""Finite one-board geometry used in the two-balanced-board cell obstruction."""
from itertools import combinations
import numpy as np
from filter182 import A, single


def check_geometry(kernel):
    p = A[~single].T
    edges = list(combinations(range(6), 2))
    forms = np.array([[1 if i in e else -1 for i in range(6)] for e in edges])
    blocks = np.array(forms @ p % 3 != 0, dtype=int)
    incidence = blocks.T @ blocks
    assert np.all(blocks.sum(1) == 4)
    assert np.all(incidence == 2+4*np.eye(10,dtype=int))
    for s in combinations(range(10),3):
        assert len(kernel(p[:,s])) == 0
    circuits = [s for s in combinations(range(10),4) if len(kernel(p[:,s]))]
    assert len(circuits) == 15
    for s in circuits:
        assert sum(np.all(blocks[:,s] == 0,axis=1)) == 3
    print("The balanced dictionary has 15 four-label circuits. Every circuit has three disjoint ordinary blocks.")


def rejects_every_three_mixed(axes):
    mixed = [a for a in axes if a.singles > 0]
    assert len(mixed) == 3
    for i, marked in enumerate(mixed):
        rem = mixed[:i] + mixed[i+1:]
        d0, d1 = (a.distance for a in rem)
        t0, t1 = (a.true_distance for a in rem)
        if d0*d1 > 7:
            return True
        if d0*d1 >= 4 and min(t0*d1,d0*t1) > 7 and marked.singles < 5*d0*d1:
            return True
    return False
