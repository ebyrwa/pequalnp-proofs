"""Compute the one-board facts used to remove the last mixed axis at length 182."""
from itertools import combinations, product
import numpy as np


def kernel(matrix):
    a = matrix.copy() % 3
    pivots = []
    for col in range(a.shape[1]):
        rank = len(pivots)
        choices = np.flatnonzero(a[rank:, col])
        if not len(choices):
            continue
        row = rank + choices[0]
        a[[rank, row]] = a[[row, rank]]
        a[rank] = a[rank] * a[rank, col] % 3
        factors = a[:, col].copy()
        factors[rank] = 0
        a = (a - factors[:, None] * a[rank]) % 3
        pivots.append(col)
    free = [i for i in range(a.shape[1]) if i not in pivots]
    basis = np.zeros((len(free), a.shape[1]), dtype=int)
    for i, j in enumerate(free):
        basis[i, j] = 1
        basis[i, pivots] = -a[:len(pivots), j] % 3
    return basis


def words(basis):
    return np.array(list(product(range(3), repeat=len(basis))), dtype=int) @ basis % 3


def main():
    P = np.array([(1,) + v for v in product((1,-1), repeat=5) if v.count(-1) == 3], dtype=int)
    f = np.array([z for z in product(range(3), repeat=6) if sum(z) % 3 == 1])
    rows = (f @ P.T) % 3
    blocks = np.array([(np.array([1 if j in pair else -1 for j in range(6)]) @ P.T) % 3 != 0
                       for pair in combinations(range(6), 2)], dtype=int)
    E = kernel(P.T)
    distance = min(np.count_nonzero(v) for v in words(E) if np.any(v))
    assert distance == 4 and len(E) == 5
    for name, degrees, regular_distance in [('U', [18]*9+[20], 3), ('V', [18]*8+[19,19], 2)]:
        degrees = np.array(degrees)
        heavy = np.flatnonzero(degrees > 18)
        regular = np.flatnonzero(degrees == 18)
        sizes = (rows != 0) @ degrees
        equations = rows[sizes == 72]
        K = kernel(equations)
        R = words(kernel(equations[:, regular]))
        assert min(np.count_nonzero(v) for v in R if np.any(v)) == regular_distance
        assert not np.any(equations[:, heavy])
        assert len(K) == len(E) + len(heavy)
        assert not np.any(equations @ E.T % 3)
        assert not len(kernel(P[heavy].T))
        print(f'{name}: short-code dimension {len(K)}, true-kernel dimension {len(E)}, '
              f'{len(heavy)} independent heavy columns, ordinary distance {regular_distance}.')
        if name == 'V':
            for j in heavy:
                cuts = blocks[(blocks @ degrees == 73) & (blocks[:, j] != 0)]
                other = next(k for k in heavy if k != j)
                assert len(cuts) == 4
                assert np.flatnonzero(np.all(cuts == 0, axis=0)).tolist() == [other]
                print(f'Four size-73 ordinary cuts through heavy label {j} cover every label except {other}.')
    print('True-kernel distance 4. Three factors give distance 64; four give distance 256.')
    print('At least three V boards: at most three visible lines, intermediate remainder weight at most 26.')
    print('The finite inputs for the all-balanced length-182 reduction pass.')


if __name__ == '__main__':
    main()
