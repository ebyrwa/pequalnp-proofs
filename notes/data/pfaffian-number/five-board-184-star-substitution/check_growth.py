"""Verify the marked four-board substitution and its exact growth bound from edge masks."""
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

def prove_rate(terms, data):
    axis, other = data['source'], data['marked']
    g = list(permutations(range(6)))[data['permutation_index']]
    old_for_new = [B.index(tuple(v[j]*v[g[0]] for j in g)) for v in B]
    assert old_for_new == data['permutation']
    base = [[0]*10 for _ in B]
    for t,c in terms:
        base[t[axis]][t[other]] += 1
    matrix = [[row[old] for old in old_for_new] for row in base]
    assert matrix == data['matrix']
    weights = data['weight']
    assert all(v>0 for v in weights)
    image = [sum(a*b for a,b in zip(row,weights)) for row in matrix]
    bound = max(Fraction(a,b) for a,b in zip(image,weights))
    assert str(bound) == data['bound'] and bound**2 < 343
    print('Marked transition upper bound',bound)
    print('Rate at most the cube root of this bound, approximately',float(bound)**(1/3))

if __name__ == '__main__':
    data = json.loads((HERE/'lift-best.json').read_text())
    for index in (0,12):
        terms = recover_terms(HERE/f'five184-{index}.txt')
        for j in range(5):
            prove_map(terms,j)
        print('All five axes extend linearly and send the target to its fourth tensor power, witness',index)
        if index == data['formula']:
            prove_rate(terms,data)
