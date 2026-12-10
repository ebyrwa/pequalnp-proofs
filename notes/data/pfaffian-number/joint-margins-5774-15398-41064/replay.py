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

def multisets4():
    for js in combinations_with_replacement(range(16),4):
        r = (0,0)
        for j in js:
            r = plus(r,BLOCKS[j],0)
        yield js,r

def margins_5772():
    half = list(multisets4())
    lookup = defaultdict(list)
    for js, r in half:
        lookup[r].append(js)
    found=set()
    for a,r in half:
        for b in lookup[negative(r)]:
            if a[-1] > b[0]:
                continue
            s=a+b
            extra=[sum(BLOCKS[j]>>i&1 for j in s) for i in range(16)]
            assert all(v%4==0 for v in extra)
            x=tuple(360+v//4 for v in extra)
            desired = Counter(s)
            assert degrees(x)==[2164+desired[j] for j in range(16)] and sum(x)==5772
            found.add(x)
    return found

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

def check():
    assert len(set(BLOCKS))==16 and all(b.bit_count()==6 for b in BLOCKS)
    assert all(sum(b>>i&1 for b in BLOCKS)==6 for i in range(16))
    assert all(sum((b>>i)&(b>>j)&1 for b in BLOCKS)==2 for i,j in combinations(range(16),2))
    # Each set of three labels misses a block.
    assert all(any(all(not b>>j&1 for j in s) for b in BLOCKS)
               for s in combinations(range(16),3))
    x8=margins_5772()
    print('Eight boards, labeled margins:',len(x8))
    assert x8 and all(min(x)==360 for x in x8)
    for x in x8:
        assert not fiber_exists(x,360,811)
    print('Eight boards: all 360-occurrence fibers excluded. Lower bound 5773.')
    # At 15,395 on nine boards, each label has degree at least 962.
    # At least a fourth unit above 16*962 is needed to meet every design block.
    assert (6*5773-2*15395+3)//4==962 and 15395-16*962==3 and 5773==6*962+1
    print('Nine-board lower bound 15396.')
    x10=[[2566]*16]+[[2566+(i==j) for i in range(16)] for j in range(16)]
    for x in x10:
        assert min(x)==2566
        assert (6*15396-2*sum(x)+3)//4==2566
        assert not fiber_exists(x,2566,5773)
    print('Ten boards: the 1+16 margins at 41056 and 41057 all fail. Lower bound 41058.')
    print('PASS')

if __name__=='__main__':
    check()

