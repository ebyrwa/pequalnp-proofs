"""Generate unlabeled design margins for the eight-board equality test."""
from collections import defaultdict
from functools import reduce
from itertools import combinations_with_replacement, permutations, product
from replay import LABELS, BLOCKS, FULL, times, plus, complement


def symmetries():
    index = {tuple(s*v for v in col): i for i,col in enumerate(LABELS) for s in (-1,1)}
    actions=set()
    for p in permutations(range(6)):
        g=tuple(index[tuple(v[j] for j in p)] for v in LABELS)
        for k in range(16):
            actions.add(tuple(i^k for i in g))
    for g in actions:
        assert {sum(1<<g[i] for i in range(16) if b>>i&1) for b in BLOCKS} == set(BLOCKS)
    assert len(actions)==11520
    return actions


def local_margins(K,Q,low):
    # Fix the low label at zero by transitivity of XOR translations.
    on=[i for i,b in enumerate(BLOCKS) if b&1]
    off=[i for i,b in enumerate(BLOCKS) if not b&1]
    sum_on=4*low+2*K-6*Q
    sum_off=6*K-16*Q-sum_on
    def half(indices):
        for vals in product(range(4), repeat=len(indices)):
            ss=sum(vals)
            if ss>sum_off:
                continue
            key=(0,0)
            for j,d in zip(indices,vals):
                key=plus(key,*times(BLOCKS[j],d))
            yield key,ss,vals
    a=defaultdict(list)
    for key,ss,vals in half(off[:5]):
        a[key].append((ss,vals))
    c=list(half(off[5:]))
    target=times(FULL,2*K-6*Q)
    result=set()
    for js in combinations_with_replacement(on,sum_on):
        top=[0]*16
        effect=(0,0)
        for j in js:
            top[j]+=1
            effect=plus(effect,BLOCKS[j],0)
        left=complement(target,effect)
        for key,sc,vc in c:
            for sa,va in a.get(complement(left,key),[]):
                spare=sum_off-sa-sc
                if spare<0 or spare%4:
                    continue
                for extra in combinations_with_replacement(off,spare//4):
                    slacks=top.copy()
                    for j,v in zip(off,va+vc):
                        slacks[j]=v
                    for j in extra:
                        slacks[j]+=4
                    x=[]
                    for i in range(16):
                        z=6*Q-2*K+sum(v for b,v in zip(BLOCKS,slacks) if b>>i&1)
                        assert z%4==0
                        x.append(z//4)
                    assert x[0]==low and sum(x)==K
                    if min(x)>=low:
                        result.add(tuple(x))
    return result


def canonical(rows,actions):
    pool=set(rows)
    reps=[]
    while pool:
        x=min(pool)
        reps.append(x)
        pool-={tuple(x[i] for i in g) for g in actions}
    return sorted(reps)


if __name__=='__main__':
    actions=symmetries()
    x=local_margins(5773,2164,360)
    reps=canonical(x,actions)
    print(len(x),len(reps))
    for r in reps:
        print(*r)

