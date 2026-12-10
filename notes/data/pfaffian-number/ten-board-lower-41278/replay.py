"""Verify the parity obstruction at five boards and the higher-board consequences."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from margins import canonical, local_margins, symmetries
from pairs import PLANES, equal_pair
from design import BLOCKS, degrees, fiber_exists

def check_five():
    assert len(set(BLOCKS)) == 16
    assert all(block.bit_count() == 6 for block in BLOCKS)
    assert all((a & b).bit_count() == 2 for a,b in combinations(BLOCKS,2))
    assert all(sum(b>>i & 1 for b in BLOCKS)==6 for i in range(16))
    for low in range(16):
        root=[b for b in BLOCKS if b>>low & 1]
        other=[b for b in BLOCKS if not (b>>low & 1)]
        edges={j:tuple(v for v,b in enumerate(root) if b>>j&1) for j in range(16) if j!=low}
        assert len(set(edges.values()))==15 and all(len(e)==2 for e in edges.values())
        # The ten remaining design blocks are the ten partitions into two triangles.
        triangles=set()
        for A in combinations(range(6),3):
            mask=sum(1<<j for j,(i,k) in edges.items() if (i in A)==(k in A))
            triangles.add(mask)
        assert triangles==set(other)
    # In the 113-term restriction the heavy label count across six cuts is
    # either 2 or 6 at the opposite low label and 0 or 4 elsewhere.
    options=lambda y: {(z,4*z+2*y-42) for z in range(19) if 0<=4*z+2*y-42<=6}
    assert options(18)=={(2,2),(3,6)} and options(19)=={(1,0),(2,4)}
    # Check the final hand argument separately by enumerating all parities
    # compatible with a raw margin of 114 having at most two odd entries.
    tested=0
    for nr in [0,2]:
        rsets=[sum(1<<i for i in sub)for sub in combinations(range(16),nr)]
        for s in combinations(range(16),(18-nr)//2):
            S=sum(1<<i for i in s)
            deficient=[(block,6-2*(S&block).bit_count())for block in BLOCKS if (S&block).bit_count()<3]
            assert deficient
            if all(n<=nr for _,n in deficient):
                assert not any(all((R&block).bit_count()>=n for block,n in deficient) for R in rsets)
            tested+=len(rsets)
    assert tested==1555840
    print('At length 114 all',tested,'margins with at most two odd entries fail the block minimum 42.')
    print('An assumed length-303 five-board formula forces such a margin. Five boards require at least 304.')

@lru_cache(maxsize=None)
def feasible(x,y,q):
    return fiber_exists(x,y,q)

def excluded_pair_stage(K,Q,R,base,planes,sym,expected):
    floor=(6*Q-2*K+3)//4
    margins=set()
    for low in range(floor,K//16+1):
        margins.update(local_margins(K,Q,low))
    orbits=canonical(margins,sym)
    active=[]
    for i,j in combinations_with_replacement(range(len(orbits)),2):
        a,b=orbits[i],orbits[j]
        if all(feasible(a,y,R) for y in set(b)) and all(feasible(b,y,R) for y in set(a)):
            active.append((i,j))
    visits=0
    for i,j in active:
        ok,n=equal_pair(orbits[i],orbits[j],tight=Q,grand=R,base=base,plane_list=planes)
        assert ok is False
        visits+=n
    stats=(len(margins),len(orbits),len(active),visits)
    print('Two-axis input',K,'rooted margins, classes, eligible pairs, search nodes',*stats,flush=True)
    if expected is not None:
        assert stats==expected
    return stats

def bound(q):
    k=(16*q+5)//6
    while 16*((6*q-2*k+3)//4)>k:
        k+=1
    return k

def main():
    # Translate any proposed six-board two-axis table of total 815 down
    # by two in every cell. The earlier parity obstruction uses precisely
    # its one-axis and two-axis design bounds, 113 and 42.
    check_five()
    assert bound(305)==815
    assert (6*305-2*815+3)//4==50
    low_at=50
    assert 4*low_at+2*815==6*305
    # Six blocks through a low point have mass 305. Every block avoiding
    # it has even mass by the K6 triangle representation of the design.
    assert (6*815-6*305)==10*306
    normal=(2*305+4*306-2*815)//4
    assert normal==51
    assert min((6*114-2*m+3)//4 for m in (305,306))==18
    assert (6*18-2*normal+3)//4==2
    assert (815-256*2,305-96*2,114-36*2)==(303,113,42)
    assert bound(816)==2176
    assert bound(2176)==5804
    assert bound(5804)==15478
    assert bound(15478)==41276
    # A tight 15478-child has six large labels. The only possible sets
    # meet every block at least twice, hence form one of the 16 blocks.
    assert (6*5804-2*15478+3)//4==967
    assert 15478-(5*5804+1)//2==968
    assert 15478-16*967==6 and 5804-6*967==2
    arbitrary_six=[sum(1<<i for i in t) for t in combinations(range(16),6)]
    assert {s for s in arbitrary_six if all((s&b).bit_count()>=2 for b in BLOCKS)}==set(BLOCKS)
    sym=symmetries()
    excluded_pair_stage(41276,15478,5804,967,BLOCKS,sym,(70,3,1,89))
    excluded_pair_stage(41277,15478,5804,967,BLOCKS,sym,(1050,7,3,268))
    print('PASS: from five-board 305, boards six through ten need at least 816, 2176, 5804, 15478, 41278 terms.')
if __name__=='__main__':main()
