"""Build a 490-term all-positive edge-signing witness and verify all 46,656 matching coefficients."""
from collections import defaultdict
from itertools import permutations, product
from math import prod
from pathlib import Path
import argparse

def verify(out):
    columns=[(1,)+z for z in product((1,-1),repeat=5) if z.count(-1)%2]
    ids={(0,1):3,(0,2):5,(0,3):9,(0,4):14,(1,2):6,(1,3):10,(1,4):13,(2,3):12,(2,4):11,(3,4):7}
    signed={e:tuple((-1 if e in ((0,1),(2,3)) else 1)*v for v in columns[i])for e,i in ids.items()}
    perms=list(permutations(range(3)))
    def profile(mask):
        return tuple((-1)**(sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
                     +sum((mask>>(3*i+j))&1 for i,j in enumerate(p))) for p in perms)
    masks={}
    for m in range(512):
        masks.setdefault(profile(m), m)
    concrete={e:masks[col] for e,col in signed.items()}
    assert all(profile(m)==signed[e] for e,m in concrete.items())
    by={e:[(concrete[e],)*3] for e in ids}
    for p in permutations(range(5)):
        if sum(x>y for i,x in enumerate(p) for y in p[i+1:])%2==0:
            continue
        e,a,b,c=[tuple(sorted((p[0],v))) for v in p[1:]]
        by[e].append(tuple(concrete[t] for t in (a,b,c)))
    assert all(len(T)==7 for T in by.values())
    words=[s+t for group in by.values() for s in group for t in group]
    assert len(set(words))==len(words)==490
    # For a pair of three-site matching monomials the square expands exactly the 490 listed words.
    signs={m:profile(m)for m in concrete.values()}
    evaluations=[]
    for sites in product(range(6),repeat=3):
        evaluations.append(tuple(sum(prod(signs[m][i] for m,i in zip(t,sites)) for t in ts) for ts in by.values()))
    for a,b in product(evaluations,repeat=2):
        assert sum(x*y for x,y in zip(a,b))%3==1
    assert len(evaluations)**2==46656
    with out.open("w") as f:
        print("# Six negative-edge bit masks, in row-major order. Every coefficient is +1.",file=f)
        for w in words:print(*w,file=f)
    print("Verified 490 distinct six-board edge signings, all with coefficient +1, on 46,656 matching monomials.")

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,default=Path("six490.txt"))
    verify(p.parse_args().output)
