"""Check how many axes can use singleton labels in a shortest five-board formula."""
from __future__ import annotations
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import cache
from heapq import heappop, heappush
from itertools import combinations, combinations_with_replacement, product
from math import gcd, prod
from pathlib import Path
import argparse
import platform
import subprocess
import numpy as np
from filter182 import A, F, support, single, run as filter_signed_optima
from balanced_pair import check_geometry, rejects_every_three_mixed
from uniform import check_two_mixed, check_five_point_geometry

ROOT = Path(__file__).resolve().parent
INFINITY = 1000


def kernel(matrix):
    """Rows of the returned matrix form a basis for the right kernel over F3."""
    m = matrix.copy() % 3
    pivots = []
    for j in range(m.shape[1]):
        k = len(pivots)
        rows = np.flatnonzero(m[k:, j])
        if len(rows) == 0:
            continue
        r = k + rows[0]
        m[[k, r]] = m[[r, k]]
        m[k] = m[k] * m[k, j] % 3
        factors = m[:, j].copy()
        factors[k] = 0
        m = (m - factors[:, None] * m[k]) % 3
        pivots.append(j)
    free = [j for j in range(m.shape[1]) if j not in pivots]
    basis = np.zeros((len(free), m.shape[1]), dtype=int)
    for i, j in enumerate(free):
        basis[i, j] = 1
        basis[i, pivots] = -m[:len(pivots), j] % 3
    assert not np.any(matrix @ basis.T % 3)
    return basis


def raw_code(x):
    sizes = support @ x
    active = np.flatnonzero((x > 0) & ~np.any(F[sizes <= 71], axis=0))
    return active, kernel(F[sizes == 72][:, active])


def check_group_costs():
    steps = [v for v in product((1, -1), repeat=6) if v.count(-1) % 2]
    queue = [(0, 0, (0,) * 6)]
    costs = {}
    while queue:
        length, singles, v = heappop(queue)
        if v in costs:
            continue
        costs[v] = (length, singles)
        for a in steps:
            w = tuple((b+c) % 3 for b, c in zip(v, a))
            if w not in costs:
                heappush(queue, (length+1, singles+(sum(a) != 0), w))
    assert len(costs) == 729
    assert max(h for k,h in costs.values()) == 2
    assert all(h == 0 for v,(_,h) in costs.items() if sum(v) % 3 == 0)
    print("Checked all 729 local costs. Balanced groups need zero singletons. Other groups need at most two.")


def calculate_distance(basis):
    if len(basis) == 0:
        return INFINITY
    coeffs = np.array(list(product(range(3), repeat=len(basis))), dtype=int)
    words = coeffs[1:] @ basis % 3
    return int(np.min(np.count_nonzero(words, axis=1)))


@dataclass(frozen=True, order=True)
class Axis:
    singles: int
    distance: int
    true_distance: int
    single_capacity: int
    balanced_capacity: int
    line_capacity: int
    block_size: int
    site_capacity: int


def profile(x):
    active, code = raw_code(x)
    classes = defaultdict(list)
    for j, label in enumerate(active):
        col = code[:,j]
        nonzero = np.flatnonzero(col)
        if len(nonzero):
            point = tuple(col * col[nonzero[0]] % 3)
            classes[point].append(label)
    usable = [i for indices in classes.values() for i in indices]
    sc = sum(int(x[i]) for i in usable if single[i])
    bc = sum(int(x[i]) for i in usable if not single[i])
    order = np.argsort(x[active])
    basis_cols = []
    for j in order:
        trial = basis_cols + [j]
        if not len(kernel(code[:,trial])):
            basis_cols = trial
    line_capacity = sum(int(x[active[j]]) for j in basis_cols)
    unit, sites = 0, 0
    for indices in classes.values():
        unit = gcd(unit, len(indices))
        sites += len(indices) * min(int(x[i]) for i in indices)
    t = calculate_distance(kernel(A[active].T))
    return Axis(int(x[single].sum()), calculate_distance(code), t, sc, bc, line_capacity, unit, sites)


@cache
def pair_fits(a, b):
    # Bounds on the size of the intersection of the two raw singleton sets.
    lower = max(a.singles - b.balanced_capacity, b.singles - a.balanced_capacity, 0)
    return lower <= min(a.singles, b.singles, a.single_capacity, b.single_capacity)


def union_fits(axes):
    for i, a in enumerate(axes):
        others = axes[:i] + axes[i+1:]
        disjoint = sum(b.singles for b in others if b.single_capacity == 0)
        rest = max((b.singles for b in others if b.single_capacity != 0), default=0)
        if disjoint > a.balanced_capacity or disjoint + rest > a.single_capacity + a.balanced_capacity:
            return False
    return True


def joint_fits(axes):
    for i, a in enumerate(axes):
        if a.singles == 0:
            continue
        others = axes[:i] + axes[i+1:]
        distances = [prod(c.distance for j,c in enumerate(others) if j != k) for k in range(4)]
        lower = max((a.singles+1)//2, min(b.true_distance * d for b,d in zip(others, distances)))
        unit = prod(b.block_size for b in others)
        upper = min([a.singles] + [b.site_capacity for b in others])
        if unit == 0 or (lower+unit-1)//unit * unit > upper:
            return False
        if any(d > b.line_capacity for b,d in zip(others, distances)):
            return False
    return True


def check_axes(xs,small_margins):
    check_five_point_geometry(kernel,xs)
    profiles = defaultdict(list)
    for x in xs:
        profiles[profile(x)].append(tuple(map(int,x)))
    types = sorted({(a.singles > 0, a.distance, a.true_distance) for a in profiles})
    groups = {t:[a for a in profiles if (a.singles > 0, a.distance, a.true_distance) == t] for t in types}
    stats = Counter()
    cell_rejections = 0
    two_mixed = Counter()
    survivors = defaultdict(set)
    for typeset in combinations_with_replacement(types, 5):
        count = sum(t[0] for t in typeset)
        if count < 2:
            continue
        candidate = []
        for i, t in enumerate(typeset):
            rem = typeset[:i] + typeset[i+1:]
            distances = [prod(c[1] for j,c in enumerate(rem) if j!=k) for k in range(4)]
            threshold = min(c[2]*d for c,d in zip(rem,distances)) if t[0] else 0
            lines = max((d for c,d in zip(rem, distances) if c[0]), default=0)
            candidate.append([a for a in groups[t] if a.singles >= threshold and a.line_capacity >= lines])
        if not all(candidate):
            continue
        def complete(axes):
            nonlocal cell_rejections
            j = len(axes)
            if j == 5:
                if joint_fits(axes):
                    stats[count] += 1
                    if count == 2:
                        two_mixed[check_two_mixed(axes,profiles,raw_code,small_margins)] += 1
                    if count == 3:
                        for a in axes:
                            if a.singles:
                                continue
                            for x in profiles[a]:
                                degree = tuple(sorted(x[i] for i in range(16) if not single[i]))
                                assert degree in {(18,)*9+(20,), (18,)*8+(19,19)}
                        assert rejects_every_three_mixed(axes)
                        cell_rejections += 1
                    for a in axes:
                        survivors[count,a.singles > 0].update(profiles[a])
                return
            for a in candidate[j]:
                if j and typeset[j]==typeset[j-1] and a < axes[-1]:
                    continue
                if all(pair_fits(a,b) for b in axes) and union_fits(axes+[a]):
                    complete(axes+[a])
        complete([])
    print("Mixed boards / surviving signature multisets / mixed margins / balanced margins")
    for n in range(2,6):
        print(n, stats[n], len(survivors[n,True]), len(survivors[n,False]))
    assert stats == {2:15693,3:3837}
    balanced = {tuple(sorted(x[i] for i in range(16) if not single[i])) for x in survivors[3,False]}
    assert balanced == {(18,)*9+(20,), (18,)*8+(19,19)}
    assert cell_rejections == 3837
    print("Two-mixed signature categories",dict(two_mixed))
    print("All 3,837 three-mixed signatures fail the balanced pair-cell test. At least three of five boards are balanced.")


def wpath(path):
    absolute = path.resolve().as_posix()
    return "/mnt/" + absolute[0].lower() + absolute[2:]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work",type=Path,default=ROOT/"work")
    work = parser.parse_args().work.resolve()
    work.mkdir(parents=True,exist_ok=True)
    output = work/"degrees.txt"
    if platform.system() == "Windows":
        binary = wpath(work/"Margins")
        subprocess.run(["wsl","g++","-std=c++20","-O3",wpath(ROOT/"Margins.cpp"),"-o",binary],check=True)
        command = ["wsl",binary]
    else:
        binary = str(work/"Margins")
        subprocess.run(["g++","-std=c++20","-O3",str(ROOT/"Margins.cpp"),"-o",binary],check=True)
        command = [binary]
    with output.open("wb") as f:
        subprocess.run(command,stdout=f,check=True)
    xs = np.loadtxt(output,dtype=np.int16)
    assert xs.shape == (151759,16)
    check_group_costs()
    check_geometry(kernel)
    remaining = []
    for x in xs:
        if 0 < np.count_nonzero(x[single]) < 5:
            continue
        active, code = raw_code(x)
        if len(code):
            remaining.append(x)
    assert len(remaining) == 1787
    np.savetxt(work/"shortlist.txt",remaining,fmt="%d")
    filter_signed_optima(work/"shortlist.txt",ROOT/"signed-overlap.txt",work/"screened.txt")
    screened = np.loadtxt(work/"screened.txt",dtype=int)
    assert screened.shape == (110,16)
    small_margins = {}
    for n in range(70,75):
        fname = work/f"four-{n}.txt"
        with fname.open("wb") as f:
            subprocess.run(command+[str(n),"28"],stdout=f,check=True)
        data = np.loadtxt(fname,dtype=int,ndmin=2)
        small_margins[n] = {tuple(sorted(int(a) for a in x[single])) for x in data}
        if n == 74:
            exceptional = data[np.all(data[:,single]==3,axis=1)]
            assert len(exceptional)==1 and max(exceptional[0][~single])==6
    check_axes(screened,small_margins)
    print("With exactly two mixed boards, every balanced board has degrees (18 x 9,20) or (18 x 8,19,19).")


if __name__ == "__main__":
    main()


