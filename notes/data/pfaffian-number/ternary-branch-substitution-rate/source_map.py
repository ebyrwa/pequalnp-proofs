"""Source map checker adapted from the cited 184-term certificate."""
from itertools import permutations, product
from fractions import Fraction
from math import prod
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
B = [(1,) + v for v in product((1, -1), repeat=5) if v.count(-1) == 3]
MATCH = list(permutations(range(3)))
SITES = list(product(range(6), repeat=4))

def profile(mask):
    values = []
    for perm in MATCH:
        n = sum(perm[i] > perm[j] for i in range(3) for j in range(i+1, 3))
        n += sum((mask >> (3*i+perm[i])) & 1 for i in range(3))
        values.append((-1)**n)
    return values

def rank(rows):
    pivots = {}
    for row in rows:
        v = [a % 3 for a in row]
        for j, w in sorted(pivots.items()):
            if v[j]:
                u = v[j]
                v = [(a-u*b) % 3 for a,b in zip(v,w)]
        i = next((i for i,a in enumerate(v) if a), None)
        if i is not None:
            pivots[i] = [(v[i]*a) % 3 for a in v]
    return len(pivots)

def recover_terms(path):
    terms = []
    for line in path.read_text().splitlines():
        if not line or line.startswith('#'):
            continue
        unsigned = [profile(int(s)) for s in line.split()]
        labels = [B.index(tuple(v[0]*z for z in v)) for v in unsigned]
        terms.append((labels,prod(v[0] for v in unsigned)))
    assert len(terms) == 184
    return terms

def prove_map(terms, axis):
    outputs = [[0]*1296 for _ in B]
    for term, coefficient in terms:
        target = outputs[term[axis]]
        other = term[:axis] + term[axis+1:]
        table = [coefficient]
        for e in other:
            table = [x*b for x in table for b in B[e]]
        for i,x in enumerate(table):
            target[i] += x
    rows = [list(b)+t for b,t in zip(B,outputs)]
    assert rank(B) == rank(rows) == rank(rows+[[1]*(6+1296)]) == 5

