"""Replay all source-only integer incidence tests for the three bounds."""
from itertools import combinations, combinations_with_replacement
from margins import local_margins, canonical, symmetries
from pairs import equal_pair, PLANES
from replay import BLOCKS, check

def classes(K,Q,actions):
    lower=(6*Q-2*K+3)//4
    data=set()
    for low in range(lower,K//16+1):
        data.update(local_margins(K,Q,low))
    return data,canonical(data,actions)

def compare(axes, **kwargs):
    examined=0;nodes=0
    for a,b in combinations_with_replacement(axes,2):
        result,count=equal_pair(a,b,**kwargs)
        assert result is False
        nodes+=count
        examined+=1
    return examined,nodes

if __name__=='__main__':
    check()
    actions=symmetries()
    assert all(any(g[0]==i for g in actions) for i in range(16))
    data,x8=classes(5773,2164,actions)
    assert len(data)==1050 and len(x8)==7
    result=compare(x8)
    assert result==(28,4408)
    print('Length 5773: 1050 rooted labeled margins, 7 classes, 28 pairs rejected in 4408 nodes.')
    assert (16*5774+5)//6==15398
    six={sum(1<<i for i in t) for t in combinations(range(16),6)
         if all(sum((b>>i)&1 for i in t)>=2 for b in BLOCKS)}
    assert six==set(BLOCKS)
    assert (16*15398+5)//6==41062
    for k,expected in [(41062,(10,1,1)),(41063,(150,2,3))]:
        data,axes=classes(k,15398,actions)
        tested,nodes=compare(axes,tight=15398,grand=5774,base=962,plane_list=BLOCKS)
        assert (len(data),len(axes),tested)==expected
        print('Length',k,'rooted labeled margins',len(data),'classes',len(axes),
              'incompatible pairs',tested,'search nodes',nodes)
    print('Lower bounds: 5774, 15398, 41064.')
    print('PASS')

