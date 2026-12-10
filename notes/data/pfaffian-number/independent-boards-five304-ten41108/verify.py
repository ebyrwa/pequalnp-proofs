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

def main():
    check_five()
    # At 811 on six boards, all labels would occur at least 51 times.
    assert (16*304+5)//6==811 and (6*304-2*811+3)//4==51
    assert 16*51>811
    assert (16*812+5)//6==2166
    # At 2166 on seven boards the six more frequent labels form one block.
    heavy6=[sum(1<<i for i in sub)for sub in combinations(range(16),6)]
    assert {s for s in heavy6 if all((s&b).bit_count()>=2 for b in BLOCKS)}==set(BLOCKS)
    for K in [5776,5777]:
        assert (6*2166-2*K+3)//4==361 and 0<=K-16*361<=1
    print('At 5776 and 5777, the six-unit excess has squared incidence sum 144 but at most 120.')
    assert 4*(6*6)==144>2*6**2+4*12==120
    sym=symmetries()
    excluded_pair_stage(5778,2166,812,135,BLOCKS,sym,(505,9,2,5))
    stage=excluded_pair_stage(5779,2166,812,135,BLOCKS,sym,None)
    assert stage[:3]==(6515,28,101)
    assert (16*5780+5)//6==15414
    # At nine-board equality the six exceptional labels are one design block.
    assert (6*5780-2*15414+3)//4==963 and 15414-(5*5780+1)//2==964
    assert 15414-16*963==6 and 5780-6*963==2
    # Recheck the translated ten-board cases directly with the very same
    # lookup. The joint table entries are larger by 138 at every cell.
    for k,stats in [(41104,(1,1,0,0)),(41105,(15,1,0,0)),
                    (41106,(505,9,2,5)),(41107,stage)]:
        excluded_pair_stage(k,15414,5780,963,BLOCKS,sym,stats)
    print('Boards 5 through 10: 304, 812, 2166, 5780, 15414, 41108.')
    print('PASS: all incidence and two-axis exclusions.')
if __name__=='__main__':
    main()
