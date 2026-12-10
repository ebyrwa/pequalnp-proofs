"""Replay the characteristic-three rate with exact integer and rational arithmetic."""
from fractions import Fraction
from itertools import permutations
from pathlib import Path
from source_map import B, recover_terms, prove_map

HERE = Path(__file__).resolve().parent
PERMS = list(permutations(range(6)))
SIDE_PERM = PERMS[72]
NEXT_PERM = PERMS[120]
W = [121342665,101864914,101864914,101864914,102529724,
     102529724,102529724,100000000,100000000,100000000]
BEFORE = Fraction(75509293248,4115708239)

def new_label(label, p):
    v = B[label]
    return B.index(tuple(v[p[0]] * v[j] for j in p))

def matrix(terms):
    # Split on board 0 of the first copy and board 1 of the second copy.
    followers = [[] for _ in B]
    for word, sign in terms:
        followers[word[1]].append((word, sign))
    rows = [[0] * 10 for _ in B]
    for word, sign in terms:
        initial = word[0]
        side = new_label(word[2], SIDE_PERM)
        tail = new_label(word[1], NEXT_PERM)
        for _ in followers[side]:
            rows[initial][tail] += 1
    return rows

def main():
    terms = recover_terms(HERE / "five184-0.txt")
    for axis in [0,1]:
        prove_map(terms, axis)
    print("Both one-to-four maps send the target to its fourth tensor power over F3.")
    rows = matrix(terms)
    q = max(Fraction(sum(c*w for c,w in zip(row,W)),s)
            for row,s in zip(rows,W))
    assert q == Fraction(784324170,2330221)
    assert q < BEFORE**2
    assert q < Fraction(2637443,1000000)**6
    print("Matrix row sums:",[sum(row) for row in rows])
    print("Exact upper bound on one seven-board substitution:",q)
    print("Strict upper bound on its per-board rate: 2.637443")
    print("Previous certified cubed rate:", BEFORE)

if __name__ == "__main__":
    main()
