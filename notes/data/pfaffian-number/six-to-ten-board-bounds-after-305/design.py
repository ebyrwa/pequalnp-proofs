"""Integral incidence certificates for unrestricted signed-determinant formulas."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from operator import xor
from functools import reduce

LABELS = [(1,)+v for v in product((1,-1), repeat=5) if v.count(-1)%2]
FUNCTIONALS = [(1,)*6] + [tuple(-1 if i in minus else 1 for i in range(6))
                          for minus in combinations(range(6),2)]
BLOCKS = [sum(1<<i for i,v in enumerate(LABELS) if sum(a*b for a,b in zip(v,w)))
          for w in FUNCTIONALS]
FULL = (1<<16)-1

def degrees(x):
    return [sum(x[i] for i in range(16) if mask>>i&1) for mask in BLOCKS]

def plus(state, low, high):
    a,b = state
    return a^low, b^high^(a&low)

def negative(state):
    a,b = state
    return a,b^a

def complement(goal, state):
    return plus(goal,*negative(state))

def times(mask,n):
    return (mask if n&1 else 0, mask if n&2 else 0)

def range_vectors(spec):
    vals=[(0,(0,0))]
    for b,lo,hi in spec:
        vals=[(s+k, plus(v,*times(b,k))) for s,v in vals for k in range(lo,hi+1)]
    return vals

def fiber_exists(x, y, child_lower):
    # f_b is the multiplicity of a fixed opposite label in restriction b.
    # Every block of restriction b has at least child_lower terms.
    base = (6*child_lower-2*min(degrees(x))+3)//4
    spec=[]
    for b,m in zip(BLOCKS,degrees(x)):
        lower=(6*child_lower-2*m+3)//4
        upper=m-(5*child_lower+1)//2
        spec.append((b,lower-base,upper-base))
    halves=[[],[]]
    costs=[1,1]
    for b,lo,hi in sorted(spec,key=lambda v:v[2]-v[1],reverse=True):
        k=int(costs[1]<costs[0])
        halves[k].append((b,lo,hi))
        costs[k]*=hi-lo+1
    want_sum=6*y-16*base
    want_residue=times(FULL,2*y-6*base)
    keys=set(range_vectors(halves[0]))
    for s,r in range_vectors(halves[1]):
        if (want_sum-s,complement(want_residue,r)) in keys:
            return True
    return False

